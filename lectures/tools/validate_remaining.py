"""Generate SFHo, DD2 and BSk22 trajectories from pinned CompOSE archives."""
import argparse
import csv
from hashlib import file_digest
from pathlib import Path
import sys
from zipfile import ZipFile

import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.optimize import brentq

CHECKSUM = {
    "sfho": "e72da328e7f51c2f499336baea394a6bdba1f639ac6db0fe6e01b48403d9e02a",
    "dd2": "163efbc9a59752c6d7e3e4257f34504c3df41af963c1d323384c8f2be2f02c3f",
    "dd2-cold": "7e9d8acb11491ae64748be3f76b7cb6ad8d4724da2926ef505ea88d9de27f247",
    "bsk22": "4d6bf837dad102ad203c0410b5ffee2608c29c328f50fd2f6d4d6b7d1fd2d336",
}


def archive(source, key):
    path = source / f"{key}.zip"
    with path.open("rb") as f:
        if file_digest(f, "sha256").hexdigest() != CHECKSUM[key]:
            raise ValueError(f"Unexpected CompOSE archive checksum: {path}")
    return ZipFile(path)


def fractions(row):
    end = 5 + 2 * int(row[4])
    species = dict(zip(map(int, row[5:end:2]), map(float, row[6:end:2]), strict=True))
    groups = list(map(float, row[end+4::4]))
    nuclear = sum(abs(v) for i, v in species.items() if i not in (0, 1, 10, 11)) + sum(map(abs, groups))
    return species, nuclear


def read_grid(z, file):
    with z.open(file) as f:
        return np.loadtxt(f, skiprows=2)


def grid_fields(source, model, hbarc):
    with archive(source, model) as z, z.open("eos.thermo") as thermo, \
         z.open("eos.micro") as micro, z.open("eos.compo") as comp:
        nb, yq = read_grid(z, "eos.nb"), read_grid(z, "eos.yq")
        mn, mp = map(float, next(thermo).split()[:2])
        fields = np.full((len(yq), len(nb), 4), np.nan)
        errors = []
        low = 0.17
        for tr, mr, cr in zip(thermo, micro, comp, strict=True):
            t, m, c = tr.split(), mr.split(), cr.split()
            if t[0] != b"1":
                break
            if t[:3] != m[:3] or t[:3] != c[:3]:
                raise ValueError("CompOSE row order differs between files")
            ib, iy = int(t[1])-1, int(t[2])-1
            q = dict(zip(map(int, m[4::2]), map(float, m[5::2]), strict=True))
            if model == "dd2":
                mass = np.array([mn-q[10052], mp-q[11052]])
            else:
                mass = np.array([mn*q[10041], mp*q[11041]])
            vector = np.array([q[10051], q[11051]])
            fields[iy, ib] = [*mass, *vector]
            if nb[ib] < low or yq[iy] > 0.3:
                continue
            species, nuclear = fractions(c)
            if nuclear > 1e-6:
                raise ValueError(f"Nuclei or resonances in selected core: {model} {nb[ib]} {yq[iy]}")
            yp, yn = species[11], species[10]
            np.testing.assert_allclose([yn, yp], [1-yq[iy], yq[iy]], atol=1e-6)
            momentum = hbarc*np.cbrt(3*np.pi**2*nb[ib]*np.array([yn, yp]))
            chemical = mn * np.array([1+float(t[5]), 1+float(t[5])+float(t[6])])
            errors.append(np.hypot(momentum, mass) + vector - chemical)
        if not np.all(np.isfinite(fields)):
            raise ValueError("Incomplete RMF grid")
        error = np.max(abs(np.array(errors)), axis=0)
        print(model, "temperature", read_grid(z, "eos.t")[0], "checked rows", len(errors), "max errors", error)
        np.testing.assert_array_less(error, [0.02, 0.03])
        return nb, yq, mn, mp, fields


def cold_rows(source, model):
    with archive(source, model) as z, z.open("eos.thermo") as thermo, z.open("eos.compo") as comp:
        nb = read_grid(z, "eos.nb")
        mn, mp = map(float, next(thermo).split()[:2])
        micro = {}
        if "eos.micro" in z.namelist():
            with z.open("eos.micro") as f:
                for line in f:
                    m = line.split()
                    micro[int(m[1])] = dict(zip(map(int, m[4::2]), map(float, m[5::2]), strict=True))
        result = []
        for tr, cr in zip(thermo, comp, strict=True):
            t, c = tr.split(), cr.split()
            assert t[:3] == c[:3]
            ib = int(t[1])
            n = nb[ib-1]
            if n < 0.17:
                continue
            species, nuclear = fractions(c)
            if nuclear > 1e-7:
                continue
            yp, ye, ymu = [species.get(i, 0) for i in (11, 0, 1)]
            np.testing.assert_allclose([species[10]+yp, ye+ymu], [1, yp], atol=1e-6)
            row = [n, yp, ye, ymu]
            if micro:
                fields = micro[ib]
                row.extend([mn*fields[10040], mp*fields[11040], fields[10050], fields[11050],
                            mn*(1+float(t[5])), mn*(1+float(t[5])+float(t[6]))])
            result.append(row)
        return mn, mp, np.array(result)


def save(path, columns, rows):
    with path.open("w", newline="") as output:
        writer = csv.writer(output, lineterminator="\n")
        writer.writerow(columns)
        writer.writerows([f"{v:.12g}" for v in row] for row in rows)


def crossings(density, gap):
    spline = PchipInterpolator(density, gap, extrapolate=False)
    return [brentq(spline, a, b) for a, b, y, z in zip(density[:-1], density[1:], gap[:-1], gap[1:], strict=True)
            if y*z < 0]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive_dir", type=Path)
    parser.add_argument("urca_dd2_repo", type=Path)
    parser.add_argument("--out", type=Path, default=Path(__file__).resolve().parents[1] / "eos/data")
    args = parser.parse_args()
    sys.path.insert(0, str(args.urca_dd2_repo.resolve()))
    from numerics.eos_inputs import HBARC, RMFTable, kf

    prefix = "nB_fm-3,Yp,Ye,Ymu"
    suffix = "mu_n_MeV,mu_p_MeV,mu_e_MeV,delta_p_e_MeV,delta_p_mu_MeV,beta_residual_MeV,charge_residual"
    args.out.mkdir(parents=True, exist_ok=True)
    for model in ("sfho", "dd2"):
        nb, yq, mn, mp, fields = grid_fields(args.archive_dir, model, HBARC)
        limits = (0.17, min(nb[-1], 1.5))
        density = np.unique(np.r_[np.linspace(*limits, 301), nb[(nb >= limits[0]) & (nb <= limits[1])]])
        for method in ("linear", "cubic"):
            table = RMFTable(model, nb, yq, *np.moveaxis(fields, -1, 0), mn, mp, method)
            states = [table.state(n) for n in density]
            roots = [crossings(density, [d[key] for d in states]) for key in ("gap_e", "gap_mu")]
            print(model, method, "crossings", roots, "minimum gaps", min(d["gap_e"] for d in states),
                  min(d["gap_mu"] for d in states))
        if model == "dd2":
            _, _, cold = cold_rows(args.archive_dir, "dd2-cold")
            charge = [table.state(n)["Yp"] for n in cold[:, 0]]
            error = max(abs(charge - cold[:, 1]))
            print("DD2 max cold Yp discrepancy", error, "cold DU crossings",
                  [crossings(cold[:,0], [kf(n,1-y)-kf(n,y)-kf(n,l) for n,y,l in cold[:,[0,1,col]]])
                   for col in (2,3)])
            assert error < 1e-5
        keys = "nb Yp Ye Ym mnD mpD Vn Vp mun mup mue gap_e gap_mu beta_residual charge_residual".split()
        states = [table.state(n) for n in np.unique(np.r_[density, *roots])]
        save(args.out/f"{model}-beta.csv", f"{prefix},mDn_MeV,mDp_MeV,Vn_MeV,Vp_MeV,{suffix}".split(","),
             [[row[key] for key in keys] for row in states])

    mn, mp, bsk = cold_rows(args.archive_dir, "bsk22")
    result = []
    for n, yp, ye, ymu, ln, lp, un, up, mun, mup in bsk:
        pn, pp, pe, pm = kf(n, 1-yp), kf(n, yp), kf(n, ye), kf(n, ymu)
        mu = np.hypot(pe, 0.51099895)
        # Keep the published potential and the on-shell reconstruction as separate columns.
        result.append([n, yp, ye, ymu, ln, lp, un, up, mun-mn-pn**2/(2*ln), mup-mp-pp**2/(2*lp),
                       mun, mup, mu, pn-pp-pe, pn-pp-pm, mun-mup-mu, yp-ye-ymu])
    bsk_data = np.array(result)
    print("BSk22 selected domain", bsk_data[[0,-1],0], "max potential differences",
          np.max(abs(bsk_data[:,6:8]-bsk_data[:,8:10]),axis=0), "crossings",
          [crossings(bsk_data[:,0],bsk_data[:,i]) for i in (13,14)])
    save(args.out/"bsk22-beta.csv", (f"{prefix},mLn_MeV,mLp_MeV,Un_table_MeV,Up_table_MeV,"
         f"Un_on_shell_MeV,Up_on_shell_MeV,{suffix}").split(","), result)


if __name__ == "__main__":
    main()
