"""Combine the three independent stage outputs at the sampled subthreshold states."""
import argparse
import csv
from pathlib import Path
import sys

from compare_fm79 import HERE, MODELS, kf, load_state


def read_rows(directory, name):
    with (directory / name).open(newline="") as file:
        return list(csv.DictReader(file))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("urca_dd2_repo", type=Path)
    parser.add_argument("--directory", type=Path, default=HERE)
    args = parser.parse_args()
    sys.path.insert(0, str(args.urca_dd2_repo.resolve()))
    from numerics.prescriptions import BETA, ME, bottaro_nontriangular

    directory = args.directory
    trajectory_dir = directory.parent / "eos/data"
    states = {name: load_state(trajectory_dir / file, relativistic)
              for name, _, file, relativistic, _, _ in MODELS}
    fm_cols = {"BCP": "BCP", "RG(SLy4)": "RG", "LS220": "LS220", "SFHo": "SFHo", "DD2": "DD2", "BSk22": "BSk22"}
    fm = {float(row["nB_fm-3"]): row for row in read_rows(directory, "fm79.csv")}
    beta = {(row["EOS"], float(row["nB_fm-3"]), row["lepton"]): row
            for row in read_rows(directory, "beta-correlaciones.csv")
            if row["interaction"] == "OPE+rho+contactos" and float(row["d_fm"]) == 0.7}
    propagators = read_rows(directory, "propagador-amplitud.csv")
    assert len(beta) == len(propagators)
    out = []
    for row in propagators:
        model, n, channel = row["EOS"], float(row["nB_fm-3"]), row["lepton"]
        y, ye, ymu, ln, lp, *_ = states[model](n)
        pe, pm = kf(n, ye), kf(n, ymu)
        mu = (pe**2 + ME**2)**0.5
        d = dict(pn=kf(n, 1-y), pp=kf(n, y), pe=pe, pm=pm, mu=mu, mLn=ln, mLp=lp)
        fixed = bottaro_nontriangular(d)[0 if channel == "e" else 1] / BETA
        value_fm = float(fm[n][f"{fm_cols[model]}_{channel}"])
        prop = float(row["total_over_fixed"])
        beta_row = beta[(model, n, channel)]
        cut_fixed, cut_medium = float(beta_row["beta_fixed"]), float(beta_row["beta_medium"])
        out.append([model, n, channel, value_fm, fixed, prop, cut_fixed, cut_medium,
                    fixed * cut_fixed, fixed * prop, fixed * prop * cut_medium])

    with (directory / "resumen-estudio.csv").open("w", newline="") as output:
        writer = csv.writer(output, lineterminator="\n")
        writer.writerow(["EOS", "nB_fm-3", "lepton", "Q_FM79_over_T9_8", "Q_Born_fixed_over_T9_8",
                         "medium_over_fixed", "beta_fixed_d070", "beta_medium_d070",
                         "Q_Born_fixed_cut_over_T9_8", "Q_Born_medium_over_T9_8", "Q_Born_medium_cut_over_T9_8"])
        writer.writerows([*row[:3], *(f"{value:.8g}" for value in row[3:])] for row in out)


if __name__ == "__main__":
    main()
