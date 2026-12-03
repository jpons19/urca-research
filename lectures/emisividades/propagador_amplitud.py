"""Neutron-branch Born amplitude with signed propagators before the spin trace."""
import argparse
import csv
from pathlib import Path
import sys

import numpy as np
from scipy.stats import qmc

from compare_fm79 import HERE, kf, load_state


def geometry(pn, pp, pl, samples):
    """Four-angle Fermi-surface measure used in the fixed-propagator benchmark."""
    lt = pn + pp * (2 * samples[:, 0] - 1)
    lo, hi = abs(lt - pl), np.minimum(lt + pl, 2 * pn)
    valid = hi > lo
    lt = lt[valid]
    width = (hi - lo)[valid]
    l = lo[valid] + width * samples[valid, 1]
    c = np.clip((pl**2 - l**2 - lt**2) / (2 * l * lt), -1, 1)
    s = np.sqrt(1 - c*c)
    zero = np.zeros_like(c)
    lt_axis = np.column_stack((s, zero, c))
    lt_tangent = np.column_stack((c, zero, -s))
    phi, beta = (2 * np.pi * samples[valid, 2:]).T
    c2 = l / (2 * pn)
    s2 = np.sqrt(1 - c2*c2)
    p2 = pn * np.column_stack((s2*np.cos(phi), s2*np.sin(phi), c2))
    c4 = np.clip((pn**2 - pp**2 - lt**2) / (2 * pp * lt), -1, 1)
    s4 = np.sqrt(1 - c4*c4)
    p4 = pp * (c4[:, None] * lt_axis + s4[:, None] * (
        np.cos(beta)[:, None] * lt_tangent + np.column_stack((zero, np.sin(beta), zero))))
    lv = np.column_stack((zero, zero, l))
    ltv = lt[:, None] * lt_axis
    p1, p3 = p4 + ltv, p2 - lv
    q = lv + ltv
    np.testing.assert_allclose(np.linalg.norm(q, axis=1), pl, atol=1e-8)
    return width, p1, p2, p3, p4, q


def coefficients(transfer, fp, g, neutral, meson_couplings):
    q2 = np.sum(transfer**2, axis=1)
    spin, tensor = meson_couplings(q2, g)
    unit = transfer / np.sqrt(q2[:, None])
    tensor_components = (tensor[:, None, None] * unit[:, :, None] * unit[:, None, :]).reshape(-1, 9)
    contact = np.full((len(q2), 1), fp)
    if neutral:
        return np.column_stack((contact, np.full_like(contact, g), spin, tensor_components))
    return np.column_stack((contact, spin, tensor_components))


def projected_operators(audit, ga, neutral, leg, exchange):
    axes = (2,) if neutral else (0, 1)
    sigma_tau = [[audit.sp[i] @ audit.tp[t] for t in axes] for i in range(3)]
    tensor = [sum(np.kron(left, right) for left, right in zip(sigma_tau[i], sigma_tau[j], strict=True))
              for i in range(3) for j in range(3)]
    spin = tensor[0] + tensor[4] + tensor[8]
    basis = [audit.Niso, audit.SpinSpin, spin, *tensor] if neutral else [audit.Ciso, spin, *tensor]
    axial, charge = (audit.W1, audit.Q1) if leg == 1 else (audit.W2, audit.Q2)
    currents = [charge, *(ga * current for current in axial)]
    # States in the order (n3,p4) for the direct term and (p4,n3) for exchange.
    initial = [4 * a + b for a in (1, 3) for b in (1, 3)]
    final = [4 * b + a if exchange else 4 * a + b for a in (1, 3) for b in (0, 2)]
    sign = -1 if exchange else 1

    def project(operators):
        return sign * np.array(operators)[:, :, final, :][:, :, :, initial].reshape(len(basis), 64)

    before_scattering = project([[v @ w for w in currents] for v in basis])
    after_scattering = project([[w @ v for w in currents] for v in basis])
    return before_scattering, after_scattering


def propagator(momentum, fermi, landau, mu, relativistic):
    """Return μℓ/(E(k)−μspecies), retaining its sign."""
    diff = np.sum(momentum**2, axis=1) - fermi**2
    divisor = (landau + np.sqrt(landau**2 + diff) if relativistic else 2 * landau)
    return mu * divisor / diff


def calculate(state, samples, matrices, meson, reference, ga):
    pn, pp, pl, ln, lp, mu, fp, g, relativistic = state
    width, p1, p2, p3, p4, q = geometry(pn, pp, pl, samples)
    # Before the strong collision the active neutron becomes a virtual proton.
    ap = [propagator(p - q, pp, lp, mu, relativistic) for p in (p1, p2)]
    # After the collision the outgoing proton originates from a virtual neutron.
    bn = propagator(p4 + q, pn, ln, mu, relativistic)
    assert np.all(np.array(ap) > 0) and np.all(bn < 0)
    fixed, amp_a, amp_b = (np.zeros((len(width), 64), complex) for _ in range(3))
    for transfer, neutral, leg, exchange in (
        (p1 - p3, True, 2, False), (p2 - p4, False, 1, False),
        (p2 - p3, True, 1, True), (p1 - p4, False, 2, True),
    ):
        c = coefficients(transfer, fp, g, neutral, meson)
        v_w, w_v = matrices[neutral, leg, exchange]
        a, b = c @ v_w, c @ w_v
        # Both signed factors share an overall minus sign relative to μℓG.
        fixed += a - b
        amp_a += ap[leg - 1][:, None] * a
        amp_b += bn[:, None] * b

    def inner(left, right):
        # The reference trace divides the explicit spin/isospin sum by 16.
        return np.dot(width, np.sum((left.conj() * right).real, axis=1)) / (32 * pl * len(samples))

    fixed_trace = inner(fixed, fixed)
    _, h = meson(pn**2, g)
    triangular = ga**2 * (12 * (fp - g)**2 + 21 / 4 * h**2)
    expected = reference(pn, pp, pl, fp, g, ga, meson, samples=samples) * triangular
    np.testing.assert_allclose(fixed_trace, expected, rtol=2e-12)
    aa, bb, ab = inner(amp_a, amp_a), inner(amp_b, amp_b), 2 * inner(amp_a, amp_b)
    total = inner(amp_a + amp_b, amp_a + amp_b)
    np.testing.assert_allclose(total, aa + bb + ab, rtol=2e-12)
    return np.array([aa, bb, ab, total]) / fixed_trace, fixed_trace


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("urca_dd2_repo", type=Path)
    parser.add_argument("--trajectory-dir", type=Path, default=HERE.parent / "eos/data")
    parser.add_argument("--output", type=Path, default=HERE / "propagador-amplitud.csv")
    args = parser.parse_args()
    sys.path.insert(0, str(args.urca_dd2_repo.resolve()))
    from numerics import validation_bottaro_spin_isospin as audit
    from numerics.bottaro_angular import angular_ratio
    from numerics.prescriptions import GA, ME, MMU, bottaro_landau, bottaro_meson_couplings

    keys = ((True, 2, False), (False, 1, False), (True, 1, True), (False, 2, True))
    matrices = {key: projected_operators(audit, GA, *key) for key in keys}
    samples = qmc.Sobol(d=4, scramble=True, seed=42).random_base2(15)
    independent = qmc.Sobol(d=4, scramble=True, seed=91).random_base2(15)
    rows = []
    for model, file, relativistic in (
        ("BCP", "bcp-beta.csv", True),
        ("RG(SLy4)", "rg-sly4-beta.csv", False),
        ("LS220", "ls220-beta.csv", False),
    ):
        interpolate = load_state(args.trajectory_dir / file, relativistic)
        for n in (0.2, 0.3, 0.38):
            yp, ye, ymu, ln, lp, gap_e, gap_mu = interpolate(n)
            pn, pp = kf(n, 1 - yp), kf(n, yp)
            fp, g = bottaro_landau(pn)
            for channel, fraction, mass, gap in (("e", ye, ME, gap_e), ("mu", ymu, MMU, gap_mu)):
                if not (fraction > 0 and gap > 0):
                    raise ValueError(f"{model} at {n} fm^-3 is outside the subthreshold domain for {channel}")
                pl = kf(n, fraction)
                state = (pn, pp, pl, ln, lp, np.hypot(pl, mass), fp, g, relativistic)
                coarse, fine, repeat = (calculate(state, size, matrices, bottaro_meson_couplings, angular_ratio, GA)[0]
                                for size in (samples[:2**13], samples, independent))
                refinement = abs(fine[-1] / coarse[-1] - 1)
                scramble = abs(fine[-1] / repeat[-1] - 1)
                np.testing.assert_array_less([refinement, scramble], [0.01, 0.01])
                rows.append([model, n, channel, gap, *fine, refinement, scramble])

    with args.output.open("w", newline="") as output:
        writer = csv.writer(output, lineterminator="\n")
        writer.writerow(["EOS", "nB_fm-3", "lepton", "delta_p_MeV_c", "AA_over_fixed", "BB_over_fixed",
                         "AB_over_fixed", "total_over_fixed", "total_relative_change_QMC",
                         "total_relative_change_scramble"])
        writer.writerows([*row[:3], *(f"{value:.8g}" for value in row[3:])] for row in rows)


if __name__ == "__main__":
    main()
