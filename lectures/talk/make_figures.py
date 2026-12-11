"""Generate the lecture figures from the committed beta trajectories and study CSVs.

Run from lectures/:  python3 talk/make_figures.py
Writes vector PDFs (for Beamer) and PNGs (for the HTML pages) into talk/figures/.
No figure here involves a new many-body calculation: the trajectories and the
Born/propagator results are the committed outputs in ../numerics/data/beta and emisividades,
and the contact-ladder curves are the closed-form 1D result derived in the talk.
"""
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "talk" / "figures"
sys.path.insert(0, str(ROOT.parent))
from numerics.eos_inputs import HBARC, TRAJECTORIES, kf as fermi, read_beta  # noqa: E402

# label, trajectory file, label used in the emissivity CSVs, colour
EOS = tuple((label, file, "BCP" if label.startswith("BCP") else label, colour)
            for label, file, _, colour in TRAJECTORIES)

plt.rcParams.update({
    "font.size": 11, "axes.spines.top": False, "axes.spines.right": False,
    "axes.labelcolor": "#172621", "text.color": "#172621", "axes.grid": True,
    "grid.alpha": .25, "legend.frameon": False, "pdf.fonttype": 42,
})


def save(fig, name):
    fig.savefig(OUT / f"{name}.pdf", metadata={"CreationDate": None})
    fig.savefig(OUT / f"{name}.png", dpi=200)
    plt.close(fig)


def trajectory(file):
    """Density, CSV rows, (k_Fn, k_Fp) [MeV] and Landau masses (RMF: m_L = sqrt(k_F^2 + m_D^2))."""
    data, mln, mlp = read_beta(file)
    n = data["nB_fm3"]
    return n, data, np.array([fermi(n, 1 - data["Yp"]), fermi(n, data["Yp"])]), (mln, mlp)


def composition():
    """Proton, electron and muon fractions along the six trajectories (HTML dashboard)."""
    fig, ax = plt.subplots(figsize=(6.4, 3.4), layout="constrained")
    for label, file, _, colour in EOS:
        n, data, _, _ = trajectory(file)
        for column, style in (("Yp", "-"), ("Ye", "--"), ("Ymu", ":")):
            ax.plot(n, data[column], style, color=colour, lw=1.6, label=label if column == "Yp" else None)
    ax.set_xlabel(r"baryon density $n_B$ (fm$^{-3}$)")
    ax.set_ylabel("fraction per baryon")
    first = ax.legend(ncol=2, fontsize=8.5, loc="upper left")
    ax.add_artist(first)
    ax.legend([Line2D([], [], color="k", ls=s) for s in ("-", "--", ":")],
              [r"$Y_p$", r"$Y_e$", r"$Y_\mu$"], fontsize=8.5, ncol=3, loc="upper center",
              bbox_to_anchor=(0.66, 1.0))
    save(fig, "composition")


def landau_masses():
    """Landau masses in units of the bare mass of each species, labelled as in the slides."""
    short = {"BCP(NLRMF-N)": "BCP", "RG(SLy4)": "SLy4"}
    fig, ax = plt.subplots(figsize=(4.6, 3.4), layout="constrained")
    for label, file, _, colour in EOS:
        n, _, _, (mn, mp) = trajectory(file)
        ax.plot(n, mn/939.565, "-", color=colour, lw=1.8, label=short.get(label, label))
        ax.plot(n, mp/938.272, "--", color=colour, lw=1.5)
    ax.set_xlabel(r"baryon density $n_B$ (fm$^{-3}$)")
    ax.set_ylabel(r"$m_{L,q}/m_q$")
    ax.set_ylim(.1, 1.3)
    first = ax.legend(ncol=3, fontsize=9, loc="upper right", handlelength=1.4, columnspacing=.8)
    ax.add_artist(first)
    ax.legend([Line2D([], [], color="k"), Line2D([], [], color="k", ls="--")],
              ["neutrons", "protons"], fontsize=9, loc="lower left", handlelength=1.4)
    save(fig, "landau-masses")


def du_mismatch():
    fig, ax = plt.subplots(figsize=(6.4, 3.4), layout="constrained")
    for label, file, _, colour in EOS:
        n, data, _, _ = trajectory(file)
        ax.plot(n, data["delta_p_e_MeV"], "-", color=colour, lw=1.8, label=label)
        ax.plot(n, data["delta_p_mu_MeV"], ":", color=colour, lw=1.5)
    ax.axhline(0, color="k", lw=.8)
    ax.set_xlabel(r"baryon density $n_B$ (fm$^{-3}$)")
    ax.set_ylabel(r"$k_{Fn}-k_{Fp}-k_{F\ell}$ (MeV)")
    ax.set_ylim(-60, 170)
    first = ax.legend(ncol=2, fontsize=8.5, loc="upper right")
    ax.add_artist(first)
    ax.legend([Line2D([], [], color="k"), Line2D([], [], color="k", ls=":")],
              [r"$\ell=e$", r"$\ell=\mu$"], fontsize=8.5, loc="lower left")
    ax.text(.78, -32, "direct Urca kinematically open below 0", fontsize=8.5, va="center")
    save(fig, "du-mismatch")


def spectra(n0=0.30):
    """epsilon_n(k) - mu_n at a common density for one Skyrme and one RMF table."""
    fig, ax = plt.subplots(figsize=(4.4, 3.3), layout="constrained")
    for label, file, kind, colour in (("SLy4", "rg-sly4-beta.csv", "sky", "#883b76"),
                                      ("DD2", "dd2-beta.csv", "rmf", "#347925")):
        n, data, kf, mL = trajectory(file)
        kF = np.interp(n0, n, kf[0])
        k = np.linspace(0, 2*kF, 300)
        if kind == "sky":
            m = np.interp(n0, n, data["mLn_MeV"])
            de = (k**2 - kF**2)/(2*m)
            ax.plot(k/kF, de, color=colour, lw=2,
                    label=fr"{label}: $m_L={m:.0f}$ MeV")
        else:
            mD = np.interp(n0, n, data["mDn_MeV"])
            de = np.sqrt(k**2 + mD**2) - np.sqrt(kF**2 + mD**2)
            ax.plot(k/kF, de, color=colour, lw=2,
                    label=fr"{label}: $m_D={mD:.0f}$, $m_L={np.hypot(kF, mD):.0f}$ MeV")
    m = 939.565
    ax.plot(k/kF, np.sqrt(k**2 + m**2) - np.sqrt(kF**2 + m**2), "k--", lw=1.2,
            label="free neutron")
    ax.axvline(1, color="k", lw=.7)
    ax.set_xlabel(r"$k/k_{Fn}$ at $n_B=0.30$ fm$^{-3}$")
    ax.set_ylabel(r"$\varepsilon_n(k)-\varepsilon_n(k_{Fn})$ (MeV)", fontsize=10)
    ax.legend(fontsize=9.5, loc="upper left", handlelength=1.5)
    save(fig, "spectra")


def contact_ladder():
    x = np.linspace(1e-3, .999, 400)  # k/kF
    fig, ax = plt.subplots(figsize=(5.6, 3.4), layout="constrained")
    for lam, colour in ((0.5, "#2450a0"), (1.0, "#883b76"), (2.0, "#a9570c")):
        gI = -lam/(2*x)*np.log((1 + x)/(1 - x))  # g I(k) with lambda = m g/(pi kF)
        ax.plot(x, 1/(1 - gI), color=colour, lw=2, label=fr"$mg/\pi k_F={lam:g}$")
    ax.plot([.5], [1/(1 + np.log(3))], "ko", ms=5)
    ax.annotate(r"$1/(1+\ln 3)\simeq0.477$", (.5, 1/(1 + np.log(3))), (.42, .08),
                fontsize=9, arrowprops=dict(arrowstyle="->", lw=.8))
    ax.set_xlabel(r"relative momentum $k/k_F$ (total momentum $P=0$)")
    ax.set_ylabel(r"$G/g$")
    ax.set_ylim(0, 1.02)
    ax.legend(fontsize=9, loc="lower left")
    save(fig, "contact-ladder")


def propagator_enhancement():
    rows = np.genfromtxt(ROOT / "emisividades" / "propagador-amplitud.csv", delimiter=",",
                         names=True, dtype=None, encoding="utf-8")
    fig, ax = plt.subplots(figsize=(6.0, 3.6), layout="constrained")
    for label, _, key, colour in EOS:
        for lepton, marker in (("e", "o"), ("mu", "^")):
            sel = (rows["EOS"] == key) & (rows["lepton"] == lepton)
            ax.plot(rows["delta_p_MeV_c"][sel], rows["total_over_fixed"][sel], marker,
                    color=colour, ms=6, mfc=colour if lepton == "e" else "white",
                    label=label if lepton == "e" else None)
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.set_xlabel(r"distance to direct Urca  $k_{Fn}-k_{Fp}-k_{F\ell}$ (MeV)")
    ax.set_ylabel(r"$\langle|M|^2\rangle_{\rm medium}/\langle|M|^2\rangle_{\rm fixed}$")
    first = ax.legend(ncol=2, fontsize=8, loc="upper right")
    ax.add_artist(first)
    ax.legend([Line2D([], [], marker="o", ls="", color="k"),
               Line2D([], [], marker="^", ls="", color="k", mfc="white")],
              ["electron", "muon"], fontsize=8, loc="lower left")
    save(fig, "propagator-enhancement")


def interference():
    rows = np.genfromtxt(ROOT / "emisividades" / "propagador-amplitud.csv", delimiter=",",
                         names=True, dtype=None, encoding="utf-8")
    sel = (rows["nB_fm3"] == .38) & (rows["lepton"] == "e")
    names = [str(s).replace("RG(SLy4)", "SLy4") for s in rows["EOS"][sel]]
    aa, bb, ab = rows["AA_over_fixed"][sel], rows["BB_over_fixed"][sel], rows["AB_over_fixed"][sel]
    x = np.arange(len(names))
    fig, ax = plt.subplots(figsize=(6.0, 3.4), layout="constrained")
    w = .25
    ax.bar(x - w, aa, w, color="#2450a0", label=r"$|A|^2$ (weak first)")
    ax.bar(x, bb, w, color="#a9570c", label=r"$|B|^2$ (weak second)")
    ax.bar(x + w, ab, w, color="#883b76", label=r"$2\,\mathrm{Re}\,A^*B$")
    ax.axhline(0, color="k", lw=.8)
    ax.set_yscale("symlog", linthresh=1)
    ax.set_xticks(x, names)
    ax.set_ylabel("share of fixed-propagator total")
    ax.set_xlabel(r"$n_B=0.38$ fm$^{-3}$, electron channel (BSk22 is above direct Urca here)")
    ax.legend(fontsize=8.5, ncol=3, loc="lower center", bbox_to_anchor=(.5, 1.0))
    save(fig, "interference")


def skyrme_energy_per_nucleon(n, delta):
    """SLy4 E/A (MeV) in uniform matter from the published parameters (Chabanat et al. 1998)."""
    t0, t1, t2, t3 = -2488.913, 486.818, -546.395, 13777.0
    x0, x1, x2, x3, alpha = 0.834, -0.344, -1.0, 1.354, 1/6
    h2m = HBARC**2/(2*938.92)
    a = t1*(2 + x1) + t2*(2 + x2)
    b = t2*(1 + 2*x2) - t1*(1 + 2*x1)
    nn, np_ = n*(1 + delta)/2, n*(1 - delta)/2
    tau = lambda q: .6*np.cbrt(3*np.pi**2*q)**2*q
    tn, tp = tau(nn), tau(np_)
    sq = nn**2 + np_**2
    eps = (h2m*(tn + tp) + t0/4*((2 + x0)*n**2 - (1 + 2*x0)*sq)
           + t3/24*n**alpha*((2 + x3)*n**2 - (1 + 2*x3)*sq)
           + (a*n*(tn + tp) + b*(nn*tn + np_*tp))/8)
    return eps/n


def walecka_energy_per_nucleon(kf):
    """Linear sigma-omega model (QHD-I), symmetric matter; kf in MeV.
    C_s^2 = 357.4, C_v^2 = 273.8 (Serot & Walecka 1986) saturate near kF = 1.30 fm^-1."""
    from scipy.integrate import quad
    from scipy.optimize import brentq
    mass, cs2, cv2, g = 939.0, 357.4, 273.8, 4
    gap = lambda ms: ms - mass + cs2/mass**2*g/(2*np.pi**2)*quad(
        lambda k: k**2*ms/np.hypot(k, ms), 0, kf)[0]
    ms = brentq(gap, 1, mass)
    n = g*kf**3/(6*np.pi**2)
    e = (cv2/(2*mass**2)*n**2 + mass**2*(mass - ms)**2/(2*cs2)
         + g/(2*np.pi**2)*quad(lambda k: k**2*np.hypot(k, ms), 0, kf)[0])
    return n/HBARC**3, e/n - mass


def saturation():
    n = np.linspace(.01, .40, 300)
    fig, ax = plt.subplots(figsize=(6.0, 3.6), layout="constrained")
    ax.add_patch(plt.Rectangle((.15, -17), .02, 2, color="#085846", alpha=.18, lw=0))
    ax.annotate("empirical saturation", (.17, -16.5), (.21, -18.5), fontsize=8, color="#085846", arrowprops=dict(arrowstyle="->", color="#085846", lw=.8))
    ax.plot(n, skyrme_energy_per_nucleon(n, 0), color="#883b76", lw=2, label="SLy4, symmetric matter")
    ax.plot(n, skyrme_energy_per_nucleon(n, 1), "--", color="#883b76", lw=2, label="SLy4, neutron matter")
    w = np.array([walecka_energy_per_nucleon(k*HBARC) for k in np.linspace(.35, 2.2, 160)])
    ax.plot(w[:, 0], w[:, 1], color="#347925", lw=2, label=r"linear $\sigma$–$\omega$ (QHD-I), symmetric")
    ax.axhline(0, color="k", lw=.7)
    ax.set_xlim(0, .40); ax.set_ylim(-20, 45)
    ax.set_xlabel(r"baryon density $n_B$ (fm$^{-3}$)")
    ax.set_ylabel(r"$E/A$ (MeV)")
    ax.legend(fontsize=8.5, loc="upper left")
    save(fig, "saturation")


def saturation_pgf():
    """Write the same curves as a pgfplots macro (talk/saturation-pgf.tex), so Overleaf needs no binary."""
    n = np.linspace(.01, .40, 40)
    w = np.array([walecka_energy_per_nucleon(k*HBARC) for k in np.linspace(.4, 1.75, 36)])
    w = w[w[:, 1] < 46]
    pts = lambda xs, ys: " ".join(f"({x:.3f},{y:.2f})" for x, y in zip(xs, ys))
    code = (
        "% E/A of uniform matter, written by talk/make_figures.py (SLy4: Chabanat et al. 1998;\n"
        "% linear sigma-omega model with C_s^2=357.4, C_v^2=273.8). Do not edit by hand.\n"
        "\\newcommand{\\saturationplot}[1]{%\n\\begin{tikzpicture}\n"
        "\\begin{axis}[width=#1,height=.62*#1,xmin=0,xmax=.4,ymin=-20,ymax=80,\n"
        "  xlabel={baryon density $n_B$ (fm$^{-3}$)},ylabel={$E/A$ (MeV)},\n"
        "  tick label style={font=\\scriptsize},label style={font=\\footnotesize},\n"
        "  legend style={font=\\scriptsize,draw=none,fill=none,at={(.02,.98)},anchor=north west},legend cell align=left]\n"
        "\\fill[accent!25] (axis cs:.15,-17) rectangle (axis cs:.17,-15);\n"
        f"\\addplot[plum,very thick] coordinates {{{pts(n, skyrme_energy_per_nucleon(n, 0))}}};\n"
        "\\addlegendentry{SLy4, $\\delta=0$}\n"
        f"\\addplot[plum,very thick,dashed] coordinates {{{pts(n, skyrme_energy_per_nucleon(n, 1))}}};\n"
        "\\addlegendentry{SLy4, $\\delta=1$}\n"
        f"\\addplot[accent!70!green,very thick] coordinates {{{pts(w[:, 0], w[:, 1])}}};\n"
        "\\addlegendentry{$\\sigma$--$\\omega$, $\\delta=0$}\n"
        "\\draw[thin] (axis cs:0,0) -- (axis cs:.4,0);\n"
        "\\node[font=\\scriptsize,text=accent,anchor=west] at (axis cs:.18,-15) {$n_0$};\n"
        "\\end{axis}\n\\end{tikzpicture}}\n")
    (ROOT / "talk" / "saturation-pgf.tex").write_text(code)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    composition(); landau_masses(); du_mismatch(); spectra(); contact_ladder()
    propagator_enhancement(); interference(); saturation(); saturation_pgf()
    print("figures written to", OUT.relative_to(ROOT))
