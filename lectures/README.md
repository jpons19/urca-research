# Lectures and six-EOS studies

This folder was the separate `urca-eos` repository until December 2026; its history is kept in this repository. Commands below run from `lectures/`.

Open [index.html](index.html) in a browser to explore the EOS inventory, curves, and test results. The equations in the EOS profiles use MathML and can be viewed offline.

The [project handoff document](urca-eos-handoff.md) records the calculations, decisions, and outstanding tasks needed to resume work in a subsequent session.

## Writing scientific notes and papers

Before writing or revising scientific notes, a paper, or a manuscript, read [WRITING_STYLE.md](WRITING_STYLE.md) and follow its guidelines on style, organization, rigor, and revision, while preserving the project's terminology and notation.

## Graduate lectures

The material is intended for two sessions. The first explains how equations of state are constructed (realistic potentials and three-body forces, chiral EFT, Skyrme functionals, RMF Lagrangians), which quantities are derived or fitted, and what inputs a reaction rate requires. The second discusses in-medium scattering and modified Urca.

- `talk/urca-lecture1.tex` and `talk/urca-lecture2.tex`: Beamer slides, one file per lecture (40 and 29 pages, each with an appendix). They share `talk/urca-preamble.tex` (preamble) and `talk/urca-appendix.tex` (appendix and references).
- `talk/lecture_notes.tex`: accompanying LaTeX lecture notes, including derivations and the origin of each model (39 pages).
- [graduate-talk.html](graduate-talk.html): HTML notes for both lectures (in English), following the slide structure: Part 1 (Ia and Ib) and Part 2 (IIa and IIb), with appendices.

`python3 talk/make_figures.py` regenerates `talk/figures/` from the version-controlled CSVs and writes `talk/saturation-pgf.tex` (pgfplots figure of E/A). To compile in Overleaf (pdfLaTeX), upload the `.tex` files from `talk/` and the `figures/` directory. Select `urca-lecture1.tex`, `urca-lecture2.tex`, or `lecture_notes.tex` as the main document when compiling each part.

## Reproduction

The CSV files in `eos/data/` are the version-controlled trajectories. Each EOS profile identifies the CompOSE files and extraction procedure. Original ZIP archives may be stored in `external_eos/`.

From `lectures/`, with NumPy, SciPy, and Matplotlib installed:

```sh
python3 tools/plot_trajectories.py
python3 emisividades/compare_fm79.py
```

The microscopic tests reuse the traces and parameters in the parent repository (`numerics/`), passed as `..`:

```sh
python3 emisividades/pruebas_interaccion.py ..
python3 emisividades/propagador_amplitud.py ..
python3 emisividades/reevaluar_beta.py ..
python3 emisividades/resumen_estudio.py ..
```

## Overleaf synchronization

A configured local checkout can publish to the existing Overleaf project through Git. GitHub's `main` branch is the source. The command checks the three LaTeX files and six PDFs used by the project and stops if publishing would overwrite edits made in Overleaf.

```sh
python3 tools/sync_overleaf.py          # preview
python3 tools/sync_overleaf.py --apply  # publish
```

The project's Git URL and the last verified Overleaf revision are stored in the local configuration (`overleaf.remote` and `overleaf.baseline`). Authentication uses the Git credential manager. When configuring a different local checkout, verify the Overleaf contents before setting the baseline revision. Review and merge any changes made in Overleaf back into GitHub before resuming publication if shared files differ.
