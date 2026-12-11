"""The lecture slides and the numerics tests must use the same beta-equilibrium numbers.

The six cold beta-equilibrium trajectories in numerics/data/beta are read by the
lecture scripts (lectures/emisividades, lectures/talk).  For DD2, BCP and BSk22
they were produced by the loaders in numerics/eos_inputs.py; these tests fail
if the committed CSVs and the loaders drift apart, or if the lecture FM79 path
stops agreeing with numerics.prescriptions.fm.
"""
from pathlib import Path
import sys
import unittest

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / 'lectures' / 'emisividades'))
from numerics import eos_inputs as E, prescriptions as P  # noqa: E402
import compare_fm79 as L  # noqa: E402

BETA = E.DATA / 'beta'
SHARED = (('DD2', E.load_dd2, 'dd2-beta.csv', True),
          ('BCP', E.load_bcp, 'bcp-beta.csv', True),
          ('BSk22', E.load_bsk22, 'bsk22-beta.csv', False))


class TrajectoryFiles(unittest.TestCase):
    def test_lecture_scripts_read_numerics_data(self):
        self.assertEqual(L.TRAJECTORIES.resolve(), BETA.resolve())
        for model in L.MODELS:
            self.assertTrue((BETA / model[2]).is_file(), model[2])
        self.assertFalse((ROOT / 'lectures' / 'eos' / 'data').exists(), 'second copy of the trajectories')


class SharedTrajectories(unittest.TestCase):
    """Committed trajectories agree with the numerics loaders row by row."""

    def check(self, name, loader, csv, relativistic):
        model = loader()
        rows = np.genfromtxt(BETA / csv, delimiter=',', names=True)
        for r in rows:
            n = float(r['nB_fm3'])
            d = model.state(n)
            for key, col in (('Yp', 'Yp'), ('Ye', 'Ye'), ('Ym', 'Ymu')):
                self.assertLess(abs(d[key] - r[col]), 1e-6, f'{name} {key} at n={n}')
            for key, col in (('mun', 'mu_n_MeV'), ('mup', 'mu_p_MeV'), ('mue', 'mu_e_MeV')):
                self.assertLess(abs(d[key] - r[col]), 1e-3, f'{name} {key} at n={n}')
            # FM79 as the lectures evaluate it (CSV row) and as the numerics do (loader state).
            if d['gap_e'] > 0:
                ln, lp = ((np.hypot(L.kf(n, 1 - r['Yp']), r['mDn_MeV']), np.hypot(L.kf(n, r['Yp']), r['mDp_MeV']))
                          if relativistic else (r['mLn_MeV'], r['mLp_MeV']))
                lecture = L.fm(n, r['Yp'], r['Ye'], r['Ymu'], ln, lp)[0]
                self.assertAlmostEqual(lecture / P.fm(d)[0], 1.0, delta=1e-5, msg=f'{name} FM79 at n={n}')

    def test_dd2(self):
        self.check(*SHARED[0])

    def test_bcp(self):
        self.check(*SHARED[1])

    def test_bsk22(self):
        self.check(*SHARED[2])


if __name__ == '__main__':
    unittest.main()
