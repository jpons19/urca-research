"""Isolate virtual-nucleon denominators and rho exchange in neutron-branch MU."""
import argparse
import csv
from pathlib import Path
import sys

import numpy as np
from scipy.special import roots_legendre
from scipy.stats import qmc

from compare_fm79 import HERE, kf, load_state


def denominator_factor(outer, lepton, fermi, landau, proton, mu, relativistic, nodes=64):
    x, weights = roots_legendre(nodes)
    # Eq. (8) averages uniformly in k; Eq. (9) averages uniformly in k².
    virtual_squared = ((outer + lepton * x)**2 if proton
                       else outer**2 + lepton**2 + 2 * outer * lepton * x)
    # Rationalized energy difference for a static relativistic mean field.
    divisor = (landau + np.sqrt(landau**2 + virtual_squared - fermi**2)
               if relativistic else 2 * landau)
    delta = (virtual_squared - fermi**2) / divisor
    return np.dot(weights, (mu / delta)**2) / 2


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("urca_dd2_repo", type=Path)
    parser.add_argument("--trajectory-dir", type=Path, default=HERE.parent / "eos/data")
    parser.add_argument("--output", type=Path, default=HERE / "pruebas-interaccion.csv")
    args = parser.parse_args()
    sys.path.insert(0, str(args.urca_dd2_repo.resolve()))
    from numerics.bottaro_angular import angular_ratio
    from numerics.prescriptions import (GA, ME, MMU, MPI, FPI, bottaro_landau,
                                        bottaro_meson_couplings, RA, RB)

    def pion_only(q2, g):
        return g, -(FPI / MPI)**2 * q2 / (q2 + MPI**2)

    def trace(pn, pp, pl, fp, g, interaction, samples):
        _, h = interaction(pn**2, g)
        reference = GA**2 * (12 * (fp - g)**2 + 21 / 4 * h**2)
        return angular_ratio(pn, pp, pl, fp, g, GA, interaction, samples=samples) * reference

    def rho_factor(pn, pp, pl, fp, g, samples):
        return (trace(pn, pp, pl, fp, g, bottaro_meson_couplings, samples)
                / trace(pn, pp, pl, fp, g, pion_only, samples))

    samples = qmc.Sobol(d=4, scramble=True, seed=42).random_base2(16)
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
                mu = np.hypot(pl, mass)
                inputs = ((pn, pl, pp, lp, True), (pp, pl, pn, ln, False))
                factors = [denominator_factor(*item, mu, relativistic) for item in inputs]
                refined = [denominator_factor(*item, mu, relativistic, nodes=128) for item in inputs]
                np.testing.assert_allclose(factors, refined, rtol=1e-8)
                state = dict(pn=pn, pp=pp, mLp=lp, mLn=ln, mu=mu)
                parabolic = [denominator_factor(*item, mu, False) for item in inputs]
                np.testing.assert_allclose(parabolic, [RA(state, pl), RB(state, pl)], rtol=1e-8)
                rho = rho_factor(pn, pp, pl, fp, g, samples)
                coarse = rho_factor(pn, pp, pl, fp, g, samples[:2**14])
                rows.append([model, n, channel, gap, *factors, rho, abs(rho / coarse - 1)])

    with args.output.open("w", newline="") as output:
        writer = csv.writer(output, lineterminator="\n")
        writer.writerow(["EOS", "nB_fm-3", "lepton", "delta_p_MeV_c", "proton_virtual_over_fixed",
                         "neutron_virtual_over_fixed", "OPE_rho_over_OPE", "rho_relative_change_QMC"])
        writer.writerows([*row[:3], *(f"{value:.8g}" for value in row[3:])] for row in rows)


if __name__ == "__main__":
    main()
