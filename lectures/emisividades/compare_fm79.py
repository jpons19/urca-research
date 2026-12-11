"""Compare FM79 neutron-branch emissivities on the versioned beta-equilibrium trajectories."""
import argparse
from pathlib import Path
import sys

import numpy as np
from scipy.interpolate import PchipInterpolator

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
# The beta-equilibrium trajectories live with the numerics, so slides and tests share them.
TRAJECTORIES = REPO / "numerics" / "data" / "beta"
if str(REPO) not in sys.path:
    sys.path.insert(0, str(REPO))
from numerics.eos_inputs import HBARC  # noqa: E402
from numerics.prescriptions import fm as numerics_fm  # noqa: E402
MODELS = (
    ("BCP", "BCP(NLRMF-N)", "bcp-beta.csv", True, "#08725d", "-"),
    ("RG(SLy4)", "RG(SLy4)", "rg-sly4-beta.csv", False, "#883b76", "--"),
    ("LS220", "LS220", "ls220-beta.csv", False, "#a9570c", "-."),
    ("SFHo", "SFHo", "sfho-beta.csv", True, "#2450a0", "-"),
    ("DD2", "DD2", "dd2-beta.csv", True, "#347925", "--"),
    ("BSk22", "BSk22", "bsk22-beta.csv", False, "#474e5b", ":"),
)



def kf(n, fraction):
    return HBARC * np.cbrt(3 * np.pi**2 * n * fraction)


def fm(n, yp, ye, ymu, ln, lp):
    """FM79 neutron branch at 10^9 K from numerics.prescriptions.fm (electron, muon)."""
    return numerics_fm(dict(pn=kf(n, 1 - yp), pe=kf(n, ye), pm=kf(n, ymu), mLn=ln, mLp=lp))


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
    if not np.all(np.isfinite([yp, ye, ymu, ln, lp, gap_e, gap_mu])):
        return np.nan, np.nan
    qe, qmu = fm(n, yp, ye, ymu, ln, lp)
    return qe if gap_e > 1e-8 else np.nan, qmu if gap_mu > 1e-8 else np.nan


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--trajectory-dir", type=Path, default=TRAJECTORIES)
    parser.add_argument("--output-dir", type=Path, default=HERE)
    args = parser.parse_args()
    densities = np.arange(170, 1501) / 1000
    values = []
    for _, _, name, relativistic, _, _ in MODELS:
        interpolator = load_state(args.trajectory_dir / name, relativistic)
        values.append(np.array([evaluate(interpolator, n) for n in densities]))

    args.output_dir.mkdir(parents=True, exist_ok=True)
    bcp, rg, ls, sfho, dd2, bsk = values
    ratios = rg / bcp
    result = np.column_stack((densities, bcp, rg, ratios, ls, sfho, dd2, bsk))
    np.savetxt(args.output_dir / "fm79.csv", result, fmt="%.9g", delimiter=",", comments="",
               header="nB_fm-3,BCP_e,BCP_mu,RG_e,RG_mu,RG_over_BCP_e,RG_over_BCP_mu,LS220_e,LS220_mu,SFHo_e,SFHo_mu,DD2_e,DD2_mu,BSk22_e,BSk22_mu")
    figure, axes = plt.subplots(1, 2, figsize=(8.6, 3.9), sharex=True, sharey=True, layout="constrained")
    display_unit = 1e20  # erg cm^-3 s^-1
    for channel, (axis, title) in enumerate(zip(axes, ("Electron channel", "Muon channel"), strict=True)):
        for (_, label, _, _, color, style), q in zip(MODELS, values, strict=True):
            axis.plot(densities, q[:, channel] / display_unit, color=color, linestyle=style, label=label)
        axis.set(title=title, yscale="log")
        axis.spines[["top", "right"]].set_visible(False)
        axis.grid(alpha=0.22)
    axes[0].set_ylabel(r"$Q/T_9^8$ ($10^{20}$ erg cm$^{-3}$ s$^{-1}$)")
    figure.supxlabel(r"Baryon density (fm$^{-3}$)")
    handles, labels = axes[0].get_legend_handles_labels()
    figure.legend(handles, labels, loc="outside upper center", ncols=3, frameon=False)
    figure.savefig(args.output_dir / "fm79.png", dpi=160)


if __name__ == "__main__":
    main()
