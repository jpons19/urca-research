<!-- Generated from jpons19/research-protocol @ 0056aaf by sync.sh. Do not edit here. -->

# Global working protocol (all research repositories)

Applies to every assistant (Claude Code, Codex, Copilot) and human contributor in the `jpons19` research projects.
A repository's own `AGENTS.md` adds project rules and may override a rule here only by naming it explicitly
("Overrides G-x: ..."). Keep project files short; anything general belongs here.

The owner is a physicist (neutron stars, GR, numerical relativity, nuclear physics). Write for that reader:
no textbook explanations, full technical precision.

## G1. Evidence and claims

1. Never claim a test passed, a run finished or a value was obtained without having run it. Report what was run,
   on what machine, and what it showed.
2. Separate four levels explicitly: exact result, approximation, numerical observation, interpretation.
   An interpretation that has not been tested is labelled as such.
3. Numerical evidence is not a proof. Agreement between two approximations is not an error band.
4. Do not multiply corrections from different approximations unless their independence is shown.
5. Every number in a document traces to a committed script, its configuration and (where relevant) a seed.

## G2. Literature

Use the `source-audit` skill for any literature work. In short:
1. Never invent or guess a citation. Check each one by DOI or arXiv ID before adding it.
2. Record where a claim comes from: section, equation, table or figure, and the version read (arXiv vN, journal).
3. Mark the reading level of every source: `metadata` (existence checked), `section` (the cited part read),
   `full` (read in full). Never upgrade a level without rereading.
4. Do not attribute later conventions or corrections to an original paper.
5. No third-party PDFs in repositories; link them from the project's bibliography (G6). Data tables (e.g. CompOSE EOS)
   may be committed with their provider README and notices, bytes unmodified.

## G3. Numerics and reproducibility

Use the `numerical-experiment` skill when setting up or reporting runs. In short:
1. Compare every result with a reference: exact solution, known limit, or an independent solver with a
   convergence check. For GR extensions (conformal gravity, scalar-tensor, ...) compare with the GR case.
2. Each run records its configuration, commit, seed, software versions, hardware and wall-clock time.
3. Change one thing at a time; state the number of seeds or resolutions.
4. Reference outputs (CSV, figures) that documents cite are regenerated only on purpose: run into a scratch
   directory, inspect, then replace selected files and say so in the commit.
5. Every project has a quick configuration that runs on the Intel iMac CPU in minutes. No GPU-only paths.
6. Before running a test suite or any job expected to take more than about one minute of wall-clock time,
   say what will run and its estimated duration (from a previous timing or a smaller configuration), then
   ask for permission and wait for it. A command that unexpectedly runs past a minute is not rerun without asking.
7. Memory: the iMac has 8 GB shared with the desktop, and a job that swaps can freeze the whole machine
   (collapse, 2026-12-21: one analysis script reached 12.5 GB). Before a run, estimate its peak memory and state
   it with the G3.6 estimate; above 2 GB ask first, above 4 GB restructure the job (stream, chunk) instead of
   running it. Run long or unattended jobs under `memcap.sh` and record peak memory with the wall-clock time.
8. Reuse before running: before starting any model, simulation or training run, check the saved results. If the
   exact case is missing but a similar one exists, use the closest one, say how it differs from what was asked,
   and let the owner decide whether the difference justifies a new run. Do not start runs nobody asked for.

## G4. Environment

- Baseline: Python 3.12 in a project `.venv/` (the iMac cannot run newer PyTorch builds). CI uses 3.12.
- `make test` runs the fast test suite in every repository; `make quick` (where it exists) runs the smallest
  meaningful example. Document slower targets in the README.
- Keep dependencies minimal (NumPy, SciPy, Matplotlib; PyTorch, h5py, numba only where needed) and justify
  additions in the commit message.

## G5. Git

1. Before editing: check the current branch, `git status` and the remote; never overwrite remote changes.
2. Work on `main` by default. Do not create branches or pull requests unless the owner asks or the project
   `AGENTS.md` names a long-lived branch (for example a numerical campaign). Never push with `--force`.
3. Commit each finished, tested step with a focused message (code, results, or docs/theory; do not mix).
4. Push to the branch you are on after the tests pass, unless the project says otherwise.
5. After committing, report: SHA, branch, changed files, what was verified, open checks.
6. Do not commit: large binaries (checkpoints, NPZ/HDF5 outputs, large downloaded tables such as the LS180
   HDF5), credentials, personal documents, `.venv`, caches. Figures, small CSVs and provider EOS tables
   kept under G2.5 are fine.
7. Ask before deleting material or restructuring irreversibly. Removed material must remain recoverable from
   git history, and the commit says where (`see <sha>`).

## G6. Documentation layout (every repository)

| File | Role |
|---|---|
| `README.md` | What the project is, how to install and run, layout. Points to the status document. |
| `AGENTS.md` | Project-specific rules only (one page). |
| `CLAUDE.md` | Two import lines: `@.claude/protocol/GLOBAL.md` and `@AGENTS.md` (written by `sync.sh`). |
| `.claude/protocol/`, `.claude/skills/` | Generated copies of these rules and the shared skills; edit them only in `research-protocol`. |
| Status document | The single record of progress (named in `AGENTS.md`; Markdown or self-contained HTML). |
| `docs/VERIFICATION_LOG.md` | Dated record of source checks and code/result validations. |
| `docs/REFERENCES.md` | Bibliography with identifiers and reading level. |

The last two are created when first needed. A project that already keeps them elsewhere (a `.bib` file, a
validation document, a section of the status document) names that place in its `AGENTS.md` instead.

Do not keep the same content in two places: update the status document and link to it. Dated session notes,
if any, go in the status document's log, not in loose files.

## G7. Writing

Use the `scientific-writing` skill for papers, notes, lectures, reports and notebook text. Preserve the
author's voice and notation; for local revisions give only the replacement passage.

## G8. Language

Instruction files, code, comments, commit messages and anything that may go into a paper: English.
A project may keep notes in Spanish or Catalan if its `AGENTS.md` says so; do not mix languages within a file.

## G9. Licensing

No licence has been chosen for any project unless `LICENSE` exists. Do not add one. Third-party data keeps
its notices; a code licence does not relicense it.
