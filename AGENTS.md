# AGENTS.md: urca-research

Project rules on top of the global protocol (`.claude/protocol/GLOBAL.md`, synced from jpons19/research-protocol). Layout: [README.md](README.md).
Status: [docs/ROADMAP.md](docs/ROADMAP.md). Literature work follows the `source-audit` skill at full strictness.

## Two separate tracks

1. **Theory:** [report/urca_physics_comparison.html](report/urca_physics_comparison.html), an EOS-independent comparison of the original papers. Single self-contained HTML (inline CSS/JS, working internal links, no external libraries or build step). Open issues: [docs/THEORY_OPEN_QUESTIONS.md](docs/THEORY_OPEN_QUESTIONS.md).
2. **Numerics:** `numerics/`, `results/`, `tests/`, `tools/`, [docs/NUMERICS.md](docs/NUMERICS.md). Results may motivate theory questions but never appear as EOS-specific statements in the theory HTML.

## Theory changes

1. One paper or ingredient at a time. The audit status of each paper is the last row of the scope table.
2. Compare physical ingredients explicitly: pion propagator and OPE; ρ exchange; contact and Landau–Migdal terms; short-range correlations; direct, exchange and interference terms; triangular approximation; intermediate-nucleon propagators; effective masses; widths; weak vertices and medium currents; branches.
3. Update a matrix cell and its expandable explanation together (approximation, formula, validity, source).
4. No EOS data, scan results, code names, local paths or test statuses in the theory HTML. Constants intrinsic to a published prescription (e.g. β<sub>n</sub> = 0.68) are fine when sourced.
5. Do not claim double counting without proof (ρ exchange vs. phenomenological correlations); do not claim a mass replacement reproduces collective MMU; distinguish q ≈ p<sub>Fn</sub> from the intermediate-nucleon propagator. Never attribute NSCool normalization or proton/muon branches to FM79.
6. Before committing: HTML valid, anchors and cross-links resolve, diff inspected.

## Numerical changes

- Document EOS and composition, units, channels, mass convention (Dirac or Landau), interaction assumptions and exact source formulas.
- Inherited β<sub>n</sub> = 0.68, Bottaro's ρ and contact terms, Shternin's coefficients and Alford's widths are different, possibly overlapping approximations, not multiplicative corrections.
- Protect what exists: keep the reference CSVs, figures and baseline rate functions; prefer optional modules and explicit parameters, with regression, analytic-limit and convergence tests.
- A full MMU extension separately justifies pion polarization, neutral and charged modes, πN vertices, weak-current diagrams, widths and EOS feedback.
- `make test`; `make results` when outputs change.

## Lectures

[lectures/](lectures/) is teaching material; the theory-cleanliness rule does not apply. Use the `scientific-writing` skill. Lectures read the β-equilibrium trajectories and FM79 code from `numerics/`; keep a single copy. Overleaf sync: `tools/sync_overleaf.py` (GitHub `main` is the source).

## Overrides

None.
