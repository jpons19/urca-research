"""Reproduce the BCP core trajectory using the existing Urca project and its extract."""
import argparse
import csv
from hashlib import sha256
from pathlib import Path
import sys

import numpy as np
from scipy.optimize import brentq

COLUMNS = {
    "nB_fm-3": "nb", "Yp": "Yp", "Ye": "Ye", "Ymu": "Ym",
    "mDn_MeV": "mnD", "mDp_MeV": "mpD", "Vn_MeV": "Vn", "Vp_MeV": "Vp",
    "mu_n_MeV": "mun", "mu_p_MeV": "mup", "mu_e_MeV": "mue",
    "delta_p_e_MeV": "gap_e", "delta_p_mu_MeV": "gap_mu",
    "beta_residual_MeV": "beta_residual", "charge_residual": "charge_residual",
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("urca_dd2_repo", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    sys.path.insert(0, str(args.urca_dd2_repo.resolve() / "numerics"))
    from eos_inputs import DATA, HBARC, load_bcp

    extract = DATA / "BCP_NLRMF_N_T0.npz"
    print(f"Extract SHA-256: {sha256(extract.read_bytes()).hexdigest()}")
    with np.load(extract) as data:
        mask = data["nB"] >= 0.16
        density = data["nB"][mask]
        charge = data["Yq"][:, None]
        np.testing.assert_allclose(data["Yp"][:, mask], np.broadcast_to(charge, (len(charge), len(density))), atol=1e-10)
        for i, (fraction, key) in enumerate(((1 - charge, "mu_n"), (charge, "mu_p"))):
            expected = density * fraction
            mass = data["masses"][i] * data["micro"][:, mask, i]
            vector = data["micro"][:, mask, i + 2]
            chemical = data[key][:, mask]
            momentum = HBARC * np.cbrt(3 * np.pi**2 * expected)
            error = np.max(np.abs(np.hypot(momentum, mass) + vector - chemical))
            kinetic = chemical - vector
            inverted = (np.sqrt(np.maximum(kinetic**2 - mass**2, 0)) / HBARC)**3 / (3 * np.pi**2)
            relative = np.max(np.abs(inverted / expected - 1))
            print(f"{key}: max |delta mu| = {error:.6g} MeV, max relative density error = {relative:.6g}")
            np.testing.assert_array_less([error, relative], [0.003, 0.001])

    for method in ("linear", "cubic"):
        table = load_bcp(method)
        onset = brentq(lambda nb: table.state(nb)["gap_e"], 0.4, 0.65)
        states = [table.state(nb) for nb in np.unique(np.r_[0.16, density, onset])]
        beta = max(abs(state["beta_residual"]) for state in states)
        neutral = max(abs(state["charge_residual"]) for state in states)
        muon_gap = min(state["gap_mu"] for state in states)
        np.testing.assert_array_less([beta, neutral], [1e-8, 1e-10])
        print(f"{method}: onset = {onset:.9f} fm^-3, min muon gap = {muon_gap:.6g} MeV, "
              f"max beta residual = {beta:.3g} MeV, max charge residual = {neutral:.3g}")

    with args.output.open("w", newline="") as output:
        writer = csv.writer(output, lineterminator="\n")
        writer.writerow(COLUMNS)
        writer.writerows([f"{row[key]:.12g}" for key in COLUMNS.values()] for row in states)


if __name__ == "__main__":
    main()
