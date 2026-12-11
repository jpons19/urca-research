"""Tests for numerics/ and for the beta trajectories the lectures share with it.

Everything runs from repository data. The TOV check needs the downloaded
CompOSE BCP table in external_eos/ and is skipped without it.
"""
from pathlib import Path
import sys
import unittest

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / 'lectures' / 'emisividades'))
from numerics import eos_inputs as E, mmu as M, prescriptions as P, rates as R, sedrakian as S  # noqa: E402
import compare_fm79 as L  # noqa: E402

EXT = ROOT / 'external_eos'
EOS = {}


def setUpModule():
    EOS.update(DD2=E.load_dd2(), BCP=E.load_bcp(), BSk22=E.load_bsk22())


def state(name, n):
    return EOS[name].state(n)


class Inputs(unittest.TestCase):
    def test_bcp_dispersion_reproduces_table_chemical_potentials(self):
        z = np.load(E.DATA / 'BCP_NLRMF_N_T0.npz')
        mn, mp = z['masses']
        for ib in (120, 150, 170, 190):
            for iy in (5, 15, 30):
                n, yp = z['nB'][ib], z['Yp'][iy, ib]
                mdn, mdp, vn, vp = z['micro'][iy, ib] * [mn, mp, 1, 1]
                # T = 0.1 MeV table: thermal shift ~2e-4 MeV
                self.assertAlmostEqual(np.hypot(E.kf(n, 1 - yp), mdn) + vn, z['mu_n'][iy, ib], delta=1e-3)
                self.assertAlmostEqual(np.hypot(E.kf(n, yp), mdp) + vp, z['mu_p'][iy, ib], delta=1e-3)

    def test_dd2_beta_solver_reproduces_cold_table(self):
        cold = np.genfromtxt(E.DATA / 'DD2_cold_composition.csv', delimiter=',', names=True)
        for n in (0.16, 0.3, 0.5, 0.8, 0.98):
            s = state('DD2', n)
            for key, col in (('Yp', 'Yp'), ('Ye', 'Ye'), ('Ym', 'Ymu')):
                self.assertLess(abs(s[key] - np.interp(n, cold['nB_fm3'], cold[col])), 1e-5)
            self.assertLess(abs(s['beta_residual']), 1e-8)
            self.assertLess(abs(s['charge_residual']), 1e-12)

    def test_du_thresholds(self):
        self.assertGreater(state('BCP', 0.50)['gap_e'], 0)
        self.assertLess(state('BCP', 0.52)['gap_e'], 0)
        for n in (0.6, 0.9, 1.1):
            self.assertGreater(state('BCP', n)['gap_mu'], 0)              # no muon DU in BCP
        # BSk22 electron DU at ~0.33 fm^-3 (M_DU ~1.15 Msun, Pearson et al. 2018)
        self.assertGreater(state('BSk22', 0.330)['gap_e'], 0)
        self.assertLess(state('BSk22', 0.335)['gap_e'], 0)
        self.assertGreater(state('BSk22', 0.385)['gap_mu'], 0)
        self.assertLess(state('BSk22', 0.395)['gap_mu'], 0)

    def test_bsk22_dispersion_and_known_proton_table_issue(self):
        t = EOS['BSk22']
        for n in np.linspace(0.1, 1.4, 14):
            s = t.state(float(n))
            self.assertLess(abs(s['mun'] - (t.mn + s['pn']**2 / (2 * s['mLn']) + s['Un'])), 2e-2)
            self.assertLess(abs(s['charge_residual']), 2e-5)
        # CompOSE BSk22: m_p + p_F^2/2m*_p + U_p misses mu_p by up to ~35 MeV; rates use neither.
        worst = max(abs(s['mup'] - (t.mp + s['pp']**2 / (2 * s['mLp']) + s['Up']))
                    for s in (t.state(float(n)) for n in np.linspace(0.15, 1.4, 60)))
        self.assertLess(worst, 40.0)


class Trajectories(unittest.TestCase):
    """data/beta rows (read by the lectures) agree with the loaders, and so does the lecture FM79."""

    def test_shared_rows_match_loaders(self):
        for name, file in (('DD2', 'dd2-beta.csv'), ('BCP', 'bcp-beta.csv'), ('BSk22', 'bsk22-beta.csv')):
            rows, mln, mlp = E.read_beta(file)
            for r, ln, lp in zip(rows, mln, mlp):
                n = float(r['nB_fm3'])
                d = state(name, n)
                for key, col, tol in (('Yp', 'Yp', 1e-6), ('Ye', 'Ye', 1e-6), ('Ym', 'Ymu', 1e-6),
                                      ('mun', 'mu_n_MeV', 1e-3), ('mup', 'mu_p_MeV', 1e-3),
                                      ('mue', 'mu_e_MeV', 1e-3)):
                    self.assertLess(abs(d[key] - r[col]), tol, f'{name} {key} at n={n}')
                if d['gap_e'] > 0:
                    lecture = L.fm(n, r['Yp'], r['Ye'], r['Ymu'], ln, lp)[0]
                    self.assertAlmostEqual(lecture / P.fm(d)[0], 1.0, delta=1e-5, msg=f'{name} FM79 at n={n}')


class Rates(unittest.TestCase):
    # Frozen DD2 reference from the former single-EOS pipeline (erg cm^-3 s^-1, e + mu).
    DD2_REFERENCE = {
        0.16: dict(FM=5.776261206242971e+20, Bottaro=3.0490457881966215e+20,
                   Bottaro_nontri=3.290465356803914e+20, Shternin=2.693035414915336e+21,
                   NWA=9.705046575909138e+21),
        0.5: dict(FM=5.7812438911314625e+20, Bottaro=1.875307834372843e+20,
                  Bottaro_nontri=2.6200633660670483e+20, Shternin=2.1536042939329547e+21,
                  NWA=7.157824207448695e+21),
        0.9: dict(FM=1.0983198317455404e+21, Bottaro=2.391296297342951e+20,
                  Bottaro_nontri=4.445803648147834e+20, Shternin=7.100786129493361e+21,
                  NWA=8.919138256441666e+21),
    }

    def test_dd2_reproduces_frozen_reference(self):
        for n, ref in self.DD2_REFERENCE.items():
            r = R.all_rates(state('DD2', n))
            for model, value in ref.items():
                self.assertLess(abs(sum(r[model]) / value - 1), 2e-4, (n, model))

    def test_limits_above_du_threshold(self):
        r = R.all_rates(state('BCP', 0.8))
        self.assertGreater(r['DU'][0], 0)
        self.assertLess(abs(r['NWA'][0] / r['DU'][0] - 1), 1e-2)
        self.assertEqual(r['DU'][1], 0.0)                       # muon DU closed in BCP
        self.assertTrue(np.isnan(r['Shternin'][0]))             # undefined above threshold
        rb = R.all_rates(state('BSk22', 0.6))
        self.assertTrue(np.all(np.isnan(rb['NWA'])))            # no Dirac mass for Skyrme
        self.assertTrue(rb['DU'][0] > 0 and rb['DU'][1] > 0)

    def test_bottaro_beta_variants(self):
        r = R.all_rates(state('DD2', 0.3))
        for m in ('Bottaro', 'Bottaro_nontri'):
            for i in (0, 1):
                self.assertAlmostEqual(r[m + '_noSRC'][i] * 0.68, r[m][i], delta=1e-9 * r[m][i] + 1e-300)

    def test_nwa_below_threshold_is_continuous_and_below_du(self):
        vals = [sum(R.all_rates(state('BCP', n))['NWA']) for n in np.linspace(0.40, 0.50, 6)]
        self.assertTrue(np.all(np.diff(vals) > 0))
        self.assertLess(vals[-1], sum(R.du(state('BCP', 0.52))))

    def test_bottaro_spin_isospin_trace(self):
        """Explicit trace behind the corrected Eq. (3.31), checked against bottaro_angular."""
        import contextlib
        import io
        from numerics import validation_bottaro_spin_isospin as audit
        with contextlib.redirect_stdout(io.StringIO()):
            audit.run_audit()                                   # raises AssertionError on failure


class Sedrakian(unittest.TestCase):
    """Sedrakian (2024) proton spectral width, numerics/sedrakian.py."""

    def test_zero_width_limits(self):
        d = state('DD2', 0.3)                                   # gap ~49 MeV >> T
        self.assertLess(S.ratio(d, d['pe'], width_scale=0.0), 1e-20)
        d = state('BSk22', 0.5)                                 # far above threshold
        self.assertAlmostEqual(S.ratio(d, d['pe'], width_scale=0.0), 1.0, delta=1e-4)

    def test_finite_width_tends_to_du_above_threshold(self):
        for d in (state('BCP', 0.8), state('BSk22', 0.6)):
            self.assertAlmostEqual(S.sedrakian(d)[0] / R.du(d)[0], 1.0, delta=1e-3)

    def test_subthreshold_rate_is_linear_in_width(self):
        d = state('DD2', 0.3)
        self.assertAlmostEqual(S.ratio(d, d['pe'], width_scale=2.0) / S.ratio(d, d['pe']), 2.0, delta=2e-3)

    def test_width_coefficient_by_hand(self):
        d = state('DD2', 0.16)
        mun, mup = d['pn']**2 / (2 * d['mLn']), d['pp']**2 / (2 * d['mLp'])
        a = E.HBARC * d['pp'] / d['mLp'] / mup * (7 * 0.16 * d['Yn'] / mun + 4 * 0.16 * d['Yp'] / mup)
        self.assertAlmostEqual(S.width_coefficient(d) / a, 1.0, places=12)

    def test_grid_convergence(self):
        d = state('BCP', 0.5)                                   # 0.5 MeV from threshold: hardest case
        base = S.ratio(d, d['pe'])
        saved = S._X, S._Y, S._XNU
        try:
            S._X, S._Y, S._XNU = (np.linspace(-60, 60, 2401), np.linspace(-90, 90, 3601),
                                  np.linspace(0, 80, 1601))
            fine = S.ratio(d, d['pe'])
        finally:
            S._X, S._Y, S._XNU = saved
        self.assertLess(abs(base / fine - 1), 2e-4)


class MMU(unittest.TestCase):
    """Voskresensky MMU first-approximation parametrization, numerics/mmu.py."""

    def test_inputs(self):
        self.assertAlmostEqual(M.gamma(1.0), 1 / 2.6, places=12)
        self.assertEqual(M.gap2(0.5), 1.0)
        self.assertAlmostEqual(M.gap2(3.0), 0.27, places=6)
        self.assertAlmostEqual(M.gap2(5.0), 0.27, places=6)                   # saturation (curve 1b)
        self.assertAlmostEqual(M.gap2(2.0, nc=2.0), 0.216, places=6)
        g = [M.gap2(x) for x in np.linspace(0.8, 3.0, 23)]
        self.assertTrue(np.all(np.diff(g) <= 1e-12))                          # monotone softening

    def test_ratio_form_by_hand(self):
        d, x = state('DD2', 0.32), 2.0
        expected = sum(P.fm(d)) * 3 * x**(10 / 3) * ((1 + 1.6) / (1 + 1.6 * x**(1 / 3)))**6 / 0.734**4
        self.assertAlmostEqual(M.mmu_ratio_form(d) / expected, 1.0, delta=2e-3)

    def test_low_density_and_unsoftened_limits(self):
        d = state('DD2', 0.12)
        self.assertEqual(M.mmu_ratio_form(d), sum(P.fm(d)))
        self.assertTrue(np.isnan(M.mmu_ratio_form(d, unsoftened=True)))
        self.assertTrue(np.isnan(M.mmu_direct_form(d)))
        d = state('DD2', 0.16)
        self.assertLess(M.mmu_ratio_form(d, unsoftened=True), 1e-2 * sum(P.fm(d)))

    def test_forms_agree_to_order_one(self):
        for n in (0.16, 0.32, 0.48):
            d = state('DD2', n)
            self.assertTrue(0.3 < M.mmu_direct_form(d) / M.mmu_ratio_form(d) < 3.0, n)


@unittest.skipUnless((EXT / 'BCP_NLRMF_N' / 'eos.thermo.ns').exists(), 'CompOSE BCP table not downloaded')
class TOV(unittest.TestCase):
    def test_bcp_maximum_mass_matches_compose(self):
        from numerics import tov
        t = tov.TOV(*tov.read_thermo(EXT / 'BCP_NLRMF_N', 'eos.thermo.ns', 'eos.nb.ns'))
        s = t.sequence(np.linspace(0.72, 0.86, 8))
        mr = np.genfromtxt(EXT / 'BCP_NLRMF_N' / 'eos.mr', comments='#')
        self.assertLess(abs(s[:, 2].max() - mr[:, 1].max()), 5e-3)


if __name__ == '__main__':
    unittest.main()
