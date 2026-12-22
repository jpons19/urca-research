---
name: numerical-experiment
description: Checklist for setting up, running, validating and reporting numerical runs and parameter studies (solvers, scans, PINN training, cooling tracks, collapse campaigns). Use before launching a run or study, when regenerating reference outputs, and when writing up results.
---

# Numerical experiment protocol

Merged from the PINNs, urca-research, neutron-star-cooling, collapse, conformal-gravity and
Dynamical-scalarization practices.

## Before running

1. State what the run is meant to test and which quantity decides it.
2. Look for saved results that already answer it, exactly or closely enough (G3.8): outputs, status document,
   figures. If a close case exists, report it with its difference from the request and ask before running.
3. Name the reference: exact solution, analytic limit, GR counterpart, published result, or an independent
   solver at stated resolution with a convergence check.
4. Check a cheap configuration first (`make quick` or `--quick`) on the iMac CPU.
5. For long jobs: estimate cost, make the driver resumable, write to a directory that cannot mix
   configurations (one directory per configuration), and do not start duplicate jobs.

## Memory (8 GB iMac, G3.7)

- Estimate before running: arrays × shape × itemsize, read from headers without loading
  (`numpy.lib.format` on NPZ members, `.shape`/`.dtype` of h5py datasets), counting every copy alive at once
  (per-item lists, temporaries, data held by figures).
- Measure new or changed scripts on a small input with `/usr/bin/time -l` and read "peak memory footprint"
  (it includes compressed and swapped memory; RSS does not). Scale to the full input before running it.
- Cap: macOS ignores `ulimit -v` and `RLIMIT_AS/DATA/RSS` (tested 2026-12-21, macOS 13.7.8). Use
  `.claude/skills/numerical-experiment/memcap.sh LIMIT_MB command ...` (3000 MB on the iMac): it samples
  the footprint about once a second and kills the command above the limit. It watches one process, not its
  children: for multiprocessing jobs cap the workers or reduce their number.
- Before a heavy job: `memory_pressure | tail -1` and `sysctl vm.swapusage`. Do not start it if swap use is
  already above ~1 GB or another heavy job is running.
- Lazy containers: never index them inside a loop (`np.load(f)[key][k]`, h5py datasets). Each
  `NpzFile[key]` decompresses the whole array and the row view keeps that copy alive. Read each array once,
  or slice the h5py dataset; `.copy()` small slices kept from large temporaries.

## What every run records (next to its outputs)

- Full configuration / command line, git commit (and dirty flag), input checksums (EOS tables, profiles).
- Seeds, resolution, integrator, CFL / tolerances.
- Python and library versions, hardware, wall-clock time, peak memory footprint.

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
- Enter the result in the project's status document and, for validations, in the verification log (G6).

## Definition of done

Inputs and conventions documented; source equations or derivation given; a known limit checked; tests
added (regression, limit, convergence); whether existing outputs change stated; `make test` passing.
