"""Compare FM79 neutron-branch emissivities on versioned urca-eos trajectories."""
import argparse
from pathlib import Path

import numpy as np
from scipy.interpolate import PchipInterpolator

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HBARC = 197.3269804
MN, MP = 939.565379, 938.272046
HERE = Path(__file__).resolve().parent


def kf(n, fraction):
    return HBARC * np.cbrt(3 * np.pi**2 * n * fraction)


def fm(n, yp, ye, ymu, ln, lp):
    """Match numerics.prescriptions.fm at 10^9 K, revision 282ccf1."""
    kfn = kf(n, 1 - yp) / HBARC
    alpha = 1.76 - 0.63 * (1.68 / kfn)**2
    coefficient = 8.55e21 * (ln / MN)**3 * (lp / MP) * alpha * 0.68 / 1.68
    return coefficient * kf(n, ye) / HBARC, coefficient * kf(n, ymu) / HBARC


def load_state(path, relativistic):
    rows = np.genfromtxt(path, delimiter=",", names=True)
    density = rows["nB_fm3"]
    pn = np.array([kf(n, 1-y) for n, y in zip(density, rows["Yp"], strict=True)])
    pp = np.array([kf(n, y) for n, y in zip(density, rows["Yp"], strict=True)])
    masses = (np.hypot(pn, rows["mDn_MeV"]), np.hypot(pp, rows["mDp_MeV"])) if relativistic else (
        rows["mLn_MeV"], rows["mLp_MeV"])
    grid = np.column_stack([rows["Yp"], rows["Ye"], rows["Ymu"], *masses,
                            rows["delta_p_e_MeV"], rows["delta_p_mu_MeV"]])
    return PchipInterpolator(density, grid, extrapolate=False)


def evaluate(interpolator, n):
    yp, ye, ymu, ln, lp, gap_e, gap_mu = interpolator(n)
    if not (gap_e > 0 and gap_mu > 0):
        raise ValueError(f"{n} fm^-3 is out of bounds or above a direct-Urca threshold")
    return fm(n, yp, ye, ymu, ln, lp)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--trajectory-dir", type=Path, default=HERE.parent / "eos/data")
    parser.add_argument("--output-dir", type=Path, default=HERE)
    args = parser.parse_args()
    bcp = load_state(args.trajectory_dir / "bcp-beta.csv", relativistic=True)
    rg = load_state(args.trajectory_dir / "rg-sly4-beta.csv", relativistic=False)
    rows = []
    densities = np.arange(170, 481) / 1000
    for n in densities:
        be, bm = evaluate(bcp, n)
        re, rm = evaluate(rg, n)
        rows.append([n, be, bm, re, rm, re / be, rm / bm])
    result = np.array(rows)
    args.output_dir.mkdir(parents=True, exist_ok=True)
    np.savetxt(args.output_dir / "fm79.csv", result, fmt="%.9g", delimiter=",", comments="",
               header="nB_fm-3,BCP_e,BCP_mu,RG_e,RG_mu,RG_over_BCP_e,RG_over_BCP_mu")
    figure, axes = plt.subplots(1, 2, figsize=(8.6, 3.9), sharey=True, layout="constrained")
    display_unit = 1e20  # erg cm^-3 s^-1
    reference_points = np.flatnonzero(np.isin(densities, (0.2, 0.3, 0.4)))
    for axis, title, columns in zip(axes, ("Canal electrónico", "Canal muónico"), ((1, 3), (2, 4)), strict=True):
        axis.plot(result[:, 0], result[:, columns[0]] / display_unit, "o-", color="#08725d", markevery=reference_points, label="BCP(NLRMF-N)")
        axis.plot(result[:, 0], result[:, columns[1]] / display_unit, "s--", color="#883b76", markevery=reference_points, label="RG(SLy4)")
        axis.set(title=title, ylim=(0, None))
        axis.spines[["top", "right"]].set_visible(False)
        axis.grid(alpha=0.22)
    axes[0].set_ylabel(r"$Q/T_9^8$ ($10^{20}$ erg cm$^{-3}$ s$^{-1}$)")
    figure.supxlabel(r"Densidad bariónica (fm$^{-3}$)")
    handles, labels = axes[0].get_legend_handles_labels()
    figure.legend(handles, labels, loc="outside upper center", ncols=2, frameon=False)
    figure.savefig(args.output_dir / "fm79.png", dpi=160)


if __name__ == "__main__":
    main()
