# Lectures and six-EOS studies

Two graduate lectures on nuclear EOS construction and in-medium Urca rates, with the six-EOS studies they draw on. This folder was the separate `urca-eos` repository until December 2026, and its history is kept. Commands below run from `lectures/`.

Open [index.html](index.html) in a browser for the EOS inventory, figures and study results. Before writing or revising notes, slides or papers, use the `scientific-writing` skill ([../.claude/skills/scientific-writing/SKILL.md](../.claude/skills/scientific-writing/SKILL.md)).

## Contents

- **Slides:** `talk/urca-lecture1.tex` and `talk/urca-lecture2.tex` (Beamer). They share `talk/urca-preamble.tex` and `talk/urca-appendix.tex`.
- **Notes:** `talk/lecture_notes.tex` (LaTeX, with derivations) and [graduate-talk.html](graduate-talk.html) (HTML, following the slide structure).
- **EOS profiles:** `eos/*.html`, one per EOS. The β-equilibrium trajectories are in [`../numerics/data/beta/`](../numerics/data/beta/), shared with the numerics tests.
- **Emissivity studies:** `emisividades/`, which reuses the FM79, Bottaro and spin–isospin code in `numerics/`.
- **Worked example:** `toy-model/toy_model_notes.tex` (LaTeX) with `toy-model/toy_model.py`. It is a consistent toy calculation in which one σ–ω–ρ–π Lagrangian gives the EOS (σωρ Hartree plus the one-pion Fock term), the β-equilibrium composition, the quasiparticle spectra and the modified-Urca amplitude. Its numbers are illustrations, not predictions; the notes list the caveats.

## Reproduce

With NumPy, SciPy and Matplotlib:

```sh
python3 talk/make_figures.py                # all figures, PDF + PNG, and talk/saturation-pgf.tex
python3 emisividades/compare_fm79.py
python3 emisividades/pruebas_interaccion.py
python3 emisividades/propagador_amplitud.py  # ~45 s
python3 emisividades/reevaluar_beta.py       # ~95 s
python3 emisividades/resumen_estudio.py
(cd toy-model && python3 toy_model.py --check && python3 toy_model.py)  # ~4 min; tables and figures of the worked example
```

`tools/validate_*.py` regenerate the trajectories from CompOSE archives placed in `external_eos/`; each EOS profile gives the exact command and file hashes.

## Overleaf

GitHub `main` is the source. `tools/sync_overleaf.py` publishes the six LaTeX files and six figure PDFs to the existing Overleaf project. It stops if Overleaf has edits since the last verified revision.

```sh
python3 tools/sync_overleaf.py          # preview
python3 tools/sync_overleaf.py --apply  # publish
```

The project's Git URL and last verified revision are stored in the local Git config (`overleaf.remote`, `overleaf.baseline`); authentication uses the Git credential manager. Merge any Overleaf-side edits back into GitHub before publishing again.
