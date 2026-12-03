"""Validate the cold RG(SLy4) or LS220 spectrum and export its beta-equilibrium trajectory."""
import argparse
from hashlib import sha256
from pathlib import Path
import sys
from zipfile import ZipFile

import numpy as np
from scipy.interpolate import RegularGridInterpolator
from scipy.optimize import brentq

CHECKSUMS = {
    "rg-sly4": "e0c431f7a2dc5dc98ae07c422583d32bbee5f86fc4807b727bbfcb30a279e7fe",
    "ls220": "1b141243a715a615acc2b1fc72b823fb818461622a03f574935bdffb06c587db",
}
HEADER = ("nB_fm-3,Yp,Ye,Ymu,mLn_MeV,mLp_MeV,Un_MeV,Up_MeV,mu_n_MeV,mu_p_MeV,"
          "mu_e_MeV,delta_p_e_MeV,delta_p_mu_MeV,beta_residual_MeV,charge_residual")


def cold_rows(file):
    for line in file:
        fields = line.split()
        if fields[0] == b"1":
            yield fields


def load_core(path, hbarc, model):
    ls220 = model == "ls220"
    max_density = 1.5
    core_species = (0, 10, 11) if ls220 else (10, 11)
    with path.open("rb") as source:
        digest = sha256()
        for block in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(block)
    if digest.hexdigest() != CHECKSUMS[model]:
        raise ValueError("ZIP SHA-256 differs from the verified CompOSE archive")

    rows = []
    with ZipFile(path) as archive, archive.open("eos.thermo") as thermo, \
         archive.open("eos.micro") as micro, archive.open("eos.compo") as composition:
        nb = np.loadtxt(archive.open("eos.nb"), skiprows=2)
        yq = np.loadtxt(archive.open("eos.yq"), skiprows=2)
        mn, mp = map(float, next(thermo).split()[:2])
        for t, m, c in zip(*map(cold_rows, (thermo, micro, composition)), strict=True):
            if t[:3] != m[:3] or t[:3] != c[:3]:
                raise ValueError("CompOSE files disagree on grid indices")
            n, y = nb[int(t[1]) - 1], yq[int(t[2]) - 1]
            if not 0.16 <= n <= max_density:
                continue
            count = int(c[4])
            split = 5 + 2 * count
            species = dict(zip(map(int, c[5:split:2]), map(float, c[6:split:2]), strict=True))
            if any(value for index, value in species.items() if index not in core_species):
                raise ValueError("Unexpected populated species in the core")
            if any(float(c[j]) for j in range(split + 4, len(c), 4)):
                raise ValueError("Nonzero nuclear group in the core")
            fields = dict(zip(map(int, m[4::2]), map(float, m[5::2]), strict=True))
            yn, yp = species[10], species[11]
            np.testing.assert_allclose([yn, yp], [1-y, y], atol=1e-8)
            kinetic_mp = mn if ls220 else mp
            masses = np.array([mn * fields[10040], kinetic_mp * fields[11040]])
            potential = np.array([fields[10050], fields[11050]])
            mun = mn * (1 + float(t[5]))
            chemical = np.array([mun, mun + mn * float(t[6])])
            kinetic = (hbarc * np.cbrt(3 * np.pi**2 * n * np.array([yn, yp])))**2 / (2 * masses)
            residual = np.array([mn, mp]) + kinetic + potential - chemical
            density_error = np.maximum(1 - residual / kinetic, 0)**1.5 - 1
            rows.append([n, y, *masses, *potential, *residual, *density_error])
    data = np.array(sorted(rows))
    return mn, mp, data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("urca_dd2_repo", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--model", choices=tuple(CHECKSUMS), default="rg-sly4")
    args = parser.parse_args()
    sys.path.insert(0, str(args.urca_dd2_repo.resolve()))
    from numerics.eos_inputs import HBARC, kf, lepton_fractions, mue_from_charge

    mn, mp, data = load_core(args.archive, HBARC, args.model)
    ns, ys = (np.unique(data[:, i]) for i in (0, 1))
    print("Maximum chemical-potential and relative density errors:", np.max(abs(data[:, 6:]), axis=0))
    np.testing.assert_array_less(np.max(abs(data[:, 6:]), axis=0), [0.06, 0.06, 0.002, 0.002])
    for method in ("linear", "cubic"):
        fields = RegularGridInterpolator((np.log(ns), ys), data[:, 2:6].reshape(len(ns), len(ys), 4),
                                         method=method)

        def state(n):
            def values(y):
                ln, lp, un, up = fields([np.log(n), y])[0]
                pn, pp = kf(n, 1-y), kf(n, y)
                mun, mup = mn + pn**2/(2*ln) + un, mp + pp**2/(2*lp) + up
                return ln, lp, un, up, mun, mup, pn, pp, mue_from_charge(n, y)

            def beta(y):
                *_, mun, mup, pn, pp, mu = values(y)
                return mun - mup - mu

            y = brentq(beta, ys[0], min(ys[-1], 0.5))
            ln, lp, un, up, mun, mup, pn, pp, mu = values(y)
            ye, ym = lepton_fractions(n, mu)
            return [n, y, ye, ym, ln, lp, un, up, mun, mup, mu, pn-pp-kf(n, ye), pn-pp-kf(n, ym),
                    mun-mup-mu, y-ye-ym]

        grid = np.geomspace(ns[0], ns[-1], 301)
        trajectory = np.array([state(n) for n in grid])
        roots = []
        for column in (11, 12):
            gaps = trajectory[:, column]
            roots.extend(brentq(lambda n: state(n)[column], left, right)
                         for left, right in zip(grid[:-1][gaps[:-1]*gaps[1:] < 0],
                                                grid[1:][gaps[:-1]*gaps[1:] < 0], strict=True))
        print(f"{method} electron and muon crossings: {roots} fm^-3")
        trajectory = np.array([state(n) for n in np.unique(np.r_[grid, roots])])
        np.testing.assert_array_less(np.max(abs(trajectory[:, -2:]), axis=0), [1e-8, 1e-10])
    np.savetxt(args.output, trajectory, fmt="%.12g", delimiter=",", comments="", header=HEADER)


if __name__ == "__main__":
    main()
