# Urca neutrino emission in neutron stars: theory comparison and multi-EOS numerics

Research prototype, not a validated cooling-microphysics library. No license has been selected yet.

## Contents

| Path | Contents |
|---|---|
| [`report/urca_physics_comparison.html`](report/urca_physics_comparison.html) | Theory reference: EOS-independent comparison of Friman & Maxwell (1979), Bottaro et al. (2024), Shternin et al. (2018), Alford et al. (2024), Sedrakian (2024) and Voskresensky (2001). Self-contained; open it in a browser. |
| [`docs/`](docs/) | [Open theory questions](docs/THEORY_OPEN_QUESTIONS.md), [references](docs/REFERENCES.md), [verification log](docs/VERIFICATION_LOG.md), [roadmap](docs/ROADMAP.md), [numerical method and results](docs/NUMERICS.md) |
| [`numerics/`](numerics/) | EOS loaders, rate prescriptions, TOV solver, scan runner. `numerics/data/` holds the derived CompOSE extracts and, in `beta/`, the six cold β-equilibrium trajectories shared with the lectures |
| `results/` | Rates per EOS (CSV) and figures from `numerics.run_compare` |
| `tests/` | Regression, limit and convergence tests |
| `tools/` | CompOSE extraction scripts |
| [`lectures/`](lectures/) | Graduate lectures (Beamer, LaTeX and HTML notes) and the six-EOS studies; see [`lectures/README.md`](lectures/README.md) |

![Emissivities at T = 1e9 K for three EOSs](results/urca_multi_eos_T9.png)

## Run

```bash
python -m pip install -r requirements.txt
make results    # python -m numerics.run_compare --points 120; writes results/ (~75 s)
make test       # python -m unittest discover -s tests -v
```

The original CompOSE tables are not redistributed. `tools/` regenerates the extracts from downloads placed in `external_eos/` (gitignored); see [docs/NUMERICS.md](docs/NUMERICS.md#reproduce).

## Working rules

Read [AGENTS.md](AGENTS.md) before changing research material. In short, the theory HTML never contains EOS-specific numbers, and the numerical track never presents adapted prescriptions as the original authors' results.

Repository: [jpons19/urca-research](https://github.com/jpons19/urca-research).
