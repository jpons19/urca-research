"""Generate the EOS dashboard figures from the versioned beta-equilibrium CSVs."""
import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
TABLES = (
    ("BCP(NLRMF-N)", "bcp-beta.csv", "#08725d"),
    ("RG(SLy4)", "rg-sly4-beta.csv", "#883b76"),
    ("LS220", "ls220-beta.csv", "#a9570c"),
    ("SFHo", "sfho-beta.csv", "#2450a0"),
    ("DD2", "dd2-beta.csv", "#347925"),
    ("BSk22", "bsk22-beta.csv", "#474e5b"),
)
HBARC = 197.3269804


def load_trajectory(path):
    data = np.genfromtxt(path, delimiter=",", names=True)
    density = data["nB_fm3"]
    if "mLn_MeV" in data.dtype.names:
        masses = data["mLn_MeV"], data["mLp_MeV"]
    else:
        pn, pp = HBARC * np.cbrt(3 * np.pi**2 * density * np.array([1 - data["Yp"], data["Yp"]]))
        masses = np.hypot(pn, data["mDn_MeV"]), np.hypot(pp, data["mDp_MeV"])
    return density, data, masses


def zero_crossings(density, gap):
    """Include explicit roots and bracketed crossings of tabulated trajectories."""
    from scipy.interpolate import PchipInterpolator
    from scipy.optimize import brentq

    roots = list(density[np.isclose(gap, 0, atol=1e-7)])
    if not roots:
        finite = np.isfinite(gap)
        density, gap = density[finite], gap[finite]
        interpolate = PchipInterpolator(density, gap)
        for a, b, y, z in zip(density[:-1], density[1:], gap[:-1], gap[1:], strict=True):
            if y*z < 0:
                roots.append(brentq(interpolate, a, b))
    return roots


def plot_trajectories(data_dir, output_dir):
    plt.rcParams.update({
        "font.size": 11, "axes.spines.top": False, "axes.spines.right": False,
        "axes.labelcolor": "#172621", "text.color": "#172621",
    })
    figure, (fractions, gaps) = plt.subplots(2, 1, figsize=(8.6, 6.8), sharex=True, layout="constrained")
    mass_figure, mass_ax = plt.subplots(figsize=(8.6, 3.9), layout="constrained")

    for label, file, color in TABLES:
        density, data, masses = load_trajectory(data_dir / file)
        for column, style in zip(("Yp", "Ye", "Ymu"), ("-", "--", ":"), strict=True):
            fractions.plot(density, data[column], color=color, linestyle=style, linewidth=2)
        for column, style in zip(("delta_p_e_MeV", "delta_p_mu_MeV"), ("-", "--"), strict=True):
            gaps.plot(density, data[column], color=color, linestyle=style, linewidth=2)
            roots = zero_crossings(density, data[column])
            gaps.scatter(roots, np.zeros(len(roots)), color=color, edgecolor="white", zorder=4)
        for mass, style in zip(masses, ("-", "--"), strict=True):
            mass_ax.plot(density, mass, color=color, linestyle=style, linewidth=2)

    colors = [Line2D([], [], color=color, lw=2, label=label) for label, _, color in TABLES]
    figure.legend(handles=colors, loc="outside upper center", ncols=3, frameon=False)
    mass_figure.legend(handles=colors, loc="outside upper center", ncols=3, frameon=False)
    for axis, keys, styles in (
        (fractions, ("Protones", "Electrones", "Muones"), ("-", "--", ":")),
        (gaps, ("Electron channel", "Muon channel"), ("-", "--")),
        (mass_ax, ("Neutrones", "Protones"), ("-", "--")),
    ):
        axis.grid(alpha=0.22)
        handles = [Line2D([], [], color="#25332d", linestyle=style, label=key)
                   for key, style in zip(keys, styles, strict=True)]
        axis.legend(handles=handles, frameon=False, loc="upper left" if axis is fractions else "lower left")
    fractions.set_ylabel("Fraction per baryon")
    gaps.axhline(0, color="#5f6d67", linewidth=1)
    gaps.set_ylabel("Δpℓ (MeV/c)")
    mass_ax.set_ylabel(r"Landau mass (MeV/$c^2$)")
    for axis in (gaps, mass_ax):
        axis.set_xlabel(r"Baryon density (fm$^{-3}$)")
    output_dir.mkdir(parents=True, exist_ok=True)
    figure.savefig(output_dir / "composicion-y-umbrales.png", dpi=160)
    mass_figure.savefig(output_dir / "masas-de-landau.png", dpi=160)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, default=ROOT.parent / "numerics/data/beta")
    parser.add_argument("--output-dir", type=Path, default=ROOT / "eos/figures")
    args = parser.parse_args()
    plot_trajectories(args.data_dir, args.output_dir)
