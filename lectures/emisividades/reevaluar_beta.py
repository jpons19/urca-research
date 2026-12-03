"""Reevaluate the FM79 radial cutoff in the explicit neutron-branch amplitude."""
import argparse
import csv
from pathlib import Path
import sys

import numpy as np
from scipy.integrate import quad
from scipy.special import spherical_jn
from scipy.stats import qmc

from compare_fm79 import HBARC, HERE, kf, load_state
from propagador_amplitud import calculate, projected_operators


def correlated_pion(q2, cutoff_fm, pion_mass, coupling):
    """FM79 Eq. (14) in the spin–spin and longitudinal spin basis."""
    q = np.sqrt(q2)
    d = cutoff_fm / HBARC
    x = q * d
    z = pion_mass * d
    bessel_ratio = np.full_like(x, 1 / 3)
    np.divide(spherical_jn(1, x), x, out=bessel_ratio, where=x != 0)
    weight = coupling**2 * np.exp(-z)
    spin = weight * (1 + z) / pion_mass**2 * bessel_ratio
    longitudinal = weight * (np.cos(x) + z * np.sinc(x / np.pi)) / (q2 + pion_mass**2) - 3 * spin
    return spin, longitudinal


def check_radial_transform(mass, coupling):
    """Check Eq. (14) against the truncated coordinate-space Yukawa derivatives."""
    scale = coupling**2 / (3 * mass**2)
    for d in (0.55, 0.70, 0.85):
        for q in (0., 80., 330., 650.):
            angular = q / mass
            lower = mass * d / HBARC
            central = scale * quad(lambda u: u * np.exp(-u) * spherical_jn(0, angular*u),
                                   lower, np.inf, epsabs=1e-11)[0]
            tensor = -scale * quad(lambda u: (u + 3 + 3/u) * np.exp(-u) * spherical_jn(2, angular*u),
                                    lower, np.inf, epsabs=1e-11)[0]
            np.testing.assert_allclose(correlated_pion(np.array(q*q), d, mass, coupling),
                                       [central-tensor, 3*tensor], atol=1e-14)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("urca_dd2_repo", type=Path)
    parser.add_argument("--trajectory-dir", type=Path, default=HERE.parent / "eos/data")
    parser.add_argument("--output", type=Path, default=HERE / "beta-correlaciones.csv")
    args = parser.parse_args()
    sys.path.insert(0, str(args.urca_dd2_repo.resolve()))
    from numerics import validation_bottaro_spin_isospin as audit
    from numerics.bottaro_angular import angular_ratio
    from numerics.prescriptions import GA, ME, MMU, MPI, FPI, bottaro_landau, bottaro_meson_couplings

    def pion(q2, g):
        return np.full_like(q2, g), -(FPI / MPI)**2 * q2 / (q2 + MPI**2)

    def cut_interaction(base, cutoff):
        def interaction(q2, g):
            spin, tensor = base(q2, g)
            cut_spin, cut_tensor = correlated_pion(q2, cutoff, MPI, FPI)
            return spin + cut_spin, tensor + cut_tensor - pion(q2, g)[1]
        return interaction

    check_radial_transform(MPI, FPI)
    q2 = np.array([0., MPI**2, 1e5])
    spin, tensor = correlated_pion(q2, 1e-8, MPI, FPI)
    np.testing.assert_allclose(tensor, pion(q2, 0)[1], atol=1e-14)
    np.testing.assert_allclose(spin, FPI**2 / (3 * MPI**2), rtol=1e-8)

    keys = ((True, 2, False), (False, 1, False), (True, 1, True), (False, 2, True))
    matrices = {key: projected_operators(audit, GA, *key) for key in keys}
    samples = qmc.Sobol(d=4, scramble=True, seed=42).random_base2(14)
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

                def strengths(interaction, size):
                    ratios, fixed = calculate(state, size, matrices, interaction, angular_ratio, GA)
                    return np.array([fixed, fixed * ratios[-1]])

                for name, base in (("OPE+contactos", pion), ("OPE+rho+contactos", bottaro_meson_couplings)):
                    grids = (samples, samples[:2**12])
                    references = [strengths(base, size) for size in grids]
                    for cutoff in (0.55, 0.70, 0.85):
                        interaction = cut_interaction(base, cutoff)
                        fine, coarse = (strengths(interaction, size) / ref
                                        for size, ref in zip(grids, references, strict=True))
                        error = np.max(abs(fine / coarse - 1))
                        np.testing.assert_array_less(error, 0.015)
                        rows.append([model, n, channel, name, cutoff, *fine, error])

    with args.output.open("w", newline="") as output:
        writer = csv.writer(output, lineterminator="\n")
        writer.writerow(["EOS", "nB_fm-3", "lepton", "interaction", "d_fm", "beta_fixed",
                         "beta_medium", "max_relative_change_QMC"])
        writer.writerows([*row[:5], *(f"{value:.8g}" for value in row[5:])] for row in rows)


if __name__ == "__main__":
    main()
