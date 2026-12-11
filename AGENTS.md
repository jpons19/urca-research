# AGENTS.md: repository protocol

Instructions for assistants, agents and human contributors. See [README.md](README.md) for the layout.

## Two separate tracks

1. **Theory:** [report/urca_physics_comparison.html](report/urca_physics_comparison.html) compares the original papers, independent of any EOS, code or numerical result. It is a single self-contained HTML document with inline CSS and JS, working internal links, and no external libraries or build step. Open issues are tracked in [docs/THEORY_OPEN_QUESTIONS.md](docs/THEORY_OPEN_QUESTIONS.md), and source checks in [docs/VERIFICATION_LOG.md](docs/VERIFICATION_LOG.md).
2. **Numerics:** `numerics/`, `results/`, `tests/`, `tools/` and [docs/NUMERICS.md](docs/NUMERICS.md). Results may motivate theory questions but never appear as EOS-specific statements in the theory HTML.

Different approximations do not form a statistical error band.

## Theory changes

1. **One paper or ingredient at a time.** The audit status of each paper is the last row of the scope table. Do not relabel provisional assessments as verified without rereading the primary source.
2. **Read the primary source before editing a scientific claim.**
   - Record the printed page (and the PDF page if different), the equation, table or figure number, and the exact URL.
   - If verification is incomplete, say so and leave a TODO.
   - Never invent citations, and never attribute later conventions (e.g. NSCool normalization, proton or muon branches) to FM79.
3. **Compare physical ingredients explicitly.** These include:
   - pion propagator and OPE; ρ exchange; contact and Landau–Migdal terms;
   - short-range correlations; direct, exchange and interference terms;
   - triangular approximation; intermediate-nucleon propagators;
   - effective masses; widths; weak vertices and medium currents; branches.

   Distinguish what the original paper calculated from qualitative discussion or later adaptations.
4. **Update a matrix cell and its expandable explanation together.** Explain the approximation, formula and validity, with source attribution.
5. **Keep the theory clean of applications.** No EOS data, scan results, code names, local paths or test statuses. Constants intrinsic to a published prescription (e.g. β<sub>n</sub> = 0.68) are fine when sourced.
6. **Separate fact, inference and open questions.**
   - Do not claim double counting without proof: ρ exchange and phenomenological correlations can overlap but are not identical.
   - Do not claim that a mass replacement reproduces collective MMU.
   - Distinguish pion-exchange momentum q ≈ p<sub>Fn</sub> from the intermediate-nucleon propagator.
7. **Before committing,** check that the HTML is valid, that anchors and cross-links resolve, and that the text is consistent, then inspect the diff.

## Numerical changes

- **Document what is implemented:** EOS and composition, units, channels, mass convention (Dirac or Landau), interaction assumptions and the exact source formulas.
- **Protect what exists:** keep the reference CSVs, figures and baseline rate functions. Prefer optional modules and explicit parameters, with regression, analytic-limit and convergence tests.
- **Don't multiply overlapping corrections:** inherited β<sub>n</sub> = 0.68, Bottaro's ρ and contact terms, Shternin's coefficients and Alford's widths are different, possibly overlapping approximations. They are not freely multiplicative corrections.
- **Justify a full MMU extension:** separately justify the pion polarization, neutral and charged modes, πN vertices, weak-current diagrams, widths and EOS feedback.
- **Test before committing:** run `make test`, and `make results` when outputs change. Report what was run and what it showed; never claim a test passed without running it.

## Lectures

[lectures/](lectures/) is teaching material, and the theory-cleanliness rule does not apply to it. Read [lectures/WRITING_STYLE.md](lectures/WRITING_STYLE.md) before writing or revising notes, slides or papers. The lectures read the β-equilibrium trajectories and the FM79 code from `numerics/`; keep a single copy.

## Hygiene

- **Before editing,** check the current `main` and any uncommitted changes; do not overwrite remote changes.
- **Work directly on `main`.** Do not create topic branches or pull requests unless asked to. Keep commits focused (theory or editorial versus numerical), with readable messages.
- **No third-party originals in the repo:** no paper PDFs or original CompOSE archives unless redistribution rights are clear. Link them from [docs/REFERENCES.md](docs/REFERENCES.md) instead.
- **Ask before deleting material** or restructuring irreversibly.
- **After committing,** give the SHA, the changed files, what was verified and any open source checks.
