---
name: numerical-experiment
description: Checklist for setting up, running, validating and reporting numerical runs and parameter studies (solvers, scans, PINN training, cooling tracks, collapse campaigns). Use before launching a run or study, when regenerating reference outputs, and when writing up results.
---

# Numerical experiment protocol

Merged from the PINNs, urca-research, neutron-star-cooling, collapse, conformal-gravity and
Dynamical-scalarization practices.

## Before running

1. State what the run is meant to test and which quantity decides it.
2. Name the reference: exact solution, analytic limit, GR counterpart, published result, or an independent
   solver at stated resolution with a convergence check.
3. Check a cheap configuration first (`make quick` or `--quick`) on the iMac CPU.
4. For long jobs: estimate cost, make the driver resumable, write to a directory that cannot mix
   configurations (one directory per configuration), and do not start duplicate jobs.

## What every run records (next to its outputs)

- Full configuration / command line, git commit (and dirty flag), input checksums (EOS tables, profiles).
- Seeds, resolution, integrator, CFL / tolerances.
- Python and library versions, hardware, wall-clock time.

## Validation

- Error against the reference on an evaluation grid independent of the training/collocation points.
- Loss or residual is not accuracy: report both.
- Constraint and identity checks along the solution where they exist (Hamiltonian/momentum constraints,
  trace and Bianchi identities, energy closure, baryon-mass conservation).
- Convergence: at least three resolutions for any claim of order or accuracy.
- Vary one parameter at a time; several seeds; a single run is an anecdote.

## Reference outputs

- Committed reference CSVs/figures are regenerated only deliberately: run into `results/` or a scratch
  directory, compare (state the tolerance, e.g. rtol 1e-10), inspect, then replace selected files.
- The commit message and the status document say which references changed and why.
- Large outputs (NPZ, HDF5, checkpoints) stay out of git; record how to regenerate them.

## Reporting

- Observation first ("fails for c ≥ 4 in our runs"), interpretation labelled ("possibly spectral bias").
- Report what was not run (slow tests, full scans) as explicitly as what was.
- Enter the result in the project's status document and, for validations, in `docs/VERIFICATION_LOG.md`.

## Definition of done

Inputs and conventions documented; source equations or derivation given; a known limit checked; tests
added (regression, limit, convergence); whether existing outputs change stated; `make test` passing.
