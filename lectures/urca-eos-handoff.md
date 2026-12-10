# Urca EOS project handoff

Prepared 4 December 2026. This is a standalone handoff for a new Codex chat. It records the current checkout, the physics developed in the discussion, the proposed graduate talk, and the next tasks. Commands in the repositories and the live files take precedence over this snapshot if the checkout has advanced.

## Prompt for the next chat

> Continue my Urca project using this handoff. The working repository is `~/urca-eos` and the theory and numerics dependency is `~/urca-dd2-research`. Inspect the current Git status and read `index.html`, `eos/potenciales.html`, `emisividades/resumen.html` and the sibling theory report before editing. The 14-slide graduate talk is a first outline. Preserve the worked examples and keep the potential/Skyrme and RMF routes in parallel when turning it into teaching notes. The first proposed computation is to reconstruct and validate the SLy4 Hartree–Fock spectrum at fixed density and proton fraction, then compare the SLy4 and Bottaro Born kernels at the same state. Keep agreed results, possible interpretations and pending checks clearly identified. Resume at the task I ask for in the new chat.

For direct edits, select `~/urca-eos` as the working folder when creating the new Codex task. This chat had read access to that checkout and write access to its own workspace. The user uses `tcsh` when requesting terminal instructions. Discussion has been in Valencian/Catalan and English. The existing repo site is in Spanish and the first talk proposal is in English.

## Checkouts and files

| Item | Status checked on 4 December 2026 |
|---|---|
| `~/urca-eos` | Clean `main` at `8258ff5` (`EOS interaction models discussed`), matching local `origin/main`. The potentials patch is already committed. |
| `~/urca-dd2-research` | `HEAD` at `282ccf1`, the revision pinned in the `urca-eos` README. |
| Graduate talk | The original `urca-eos-graduate-talk.patch` adds `graduate-talk.html` and one index link. It was checked against the local repo and applied to a temporary copy. It was still pending in the real checkout. Library file ID `libfile_6d0ef7efbcac8191a40fc6133d5bbf0c`. |
| Local workspace | `/Users/jose/Documents/Codex/2026-12-03/new-chat/outputs/` contains the patches and this handoff. |

In `urca-eos`, start at `index.html`. The six EOS fiches and analytic one-body dispersions are in `eos/`, especially `eos/potenciales.html`. The committed trajectories are in `eos/data/`. The comparison lives in `emisividades/resumen.html`, `emisividades/interaccion-mu.html`, `emisividades/propagador-amplitud.html`, and `emisividades/beta-correlaciones.html`, with corresponding CSVs and Python scripts. EOS validation code is `tools/validate_bcp.py`, `tools/validate_skyrme.py`, and `tools/validate_remaining.py`.

In `urca-dd2-research`, the self-contained theory report is `report/urca_physics_comparison.html` and the open-issue register is `docs/THEORY_OPEN_QUESTIONS.md`. The revised comparison uses four axes: reference Hamiltonian and state, quasiparticle self-energy, NN scattering and correlations, and weak/collective response. It covers FM79, Bottaro, Shternin, Alford, Sedrakian and Voskresensky. The commits from `4cf0dbb` through `282ccf1` reorganized the theory and converted equations to MathML. They left `numerics/` unchanged. The six-EOS repo imports numerical code from the sibling, particularly `numerics/eos_inputs.py`, `numerics/prescriptions.py`, `numerics/bottaro_angular.py`, and `numerics/validation_bottaro_spin_isospin.py`.

## What is already calculated

- Six cold or nearly cold beta-equilibrium trajectories: BCP(NLRMF-N), RG(SLy4), LS220, SFHo, PT(GRDF2-DD2), and BSk22. The published comparison uses the neutron branch of modified Urca for both electrons and muons.
- The FM79 comparison uses the EOS composition and Landau masses. The microscopic comparison uses one common Bottaro Born kernel with pion and rho exchange plus contact terms, one-body weak current, direct and exchange contributions, and both strong–weak time orderings summed before squaring.
- The Born and short-range correlation tests cover 35 subthreshold cases at 0.20, 0.30 and 0.38 fm⁻³. The virtual-line study compares fixed with momentum-dependent denominators at fixed interaction and state. At 0.30 fm⁻³, the electronic enhancement is about 29 for LS220 and 26 for BSk22. These are zero-width results. The historical FM79 correlation factor 0.68 is a reference. In the BCP electronic example at the same density, the calculated cutoff/unmodified ratio changes from 0.631 to 0.936 on switching denominators.
- Verification already performed: FM79 CSV and summary CSV reproduced byte for byte, and both trajectory plots regenerated. The summary rebuild used the committed microscopic output. The underlying Born and correlation integrations were not rerun in that check.
- BSk22 needs a separate provenance check. Its tabulated proton potential differs by up to 33.15 MeV from the shift inferred from the tabulated proton chemical potential and Landau mass. At 0.30 fm⁻³ the values are about −65.26 and −90.56 MeV. The propagator uses a parabola anchored at the Fermi surface, and FM79 uses the tabulated masses and composition. The origin of the discrepancy remains unresolved.
- The exact numerical set of nonlinear BCP couplings corresponding to CompOSE 350 was not verified. The published model form and the tabulated one-body fields are available. For SLy4, perform the planned analytic reconstruction against actual table nodes at fixed composition before treating agreement along the interpolated beta trajectory as validation.

## Physics to carry forward

### One-body versus two-body input

At fixed density and composition, the spectrum ε_q(k) enters phase space and the virtual nucleon propagator. Use the Landau mass from the Fermi-surface slope, m_L = k_F/v_F in natural units. The two-body matrix element T(k′,k;ω) enters the strong vertex. An EOS or a tabulated U(k) alone leaves the collision kernel undetermined. A model with a published two-body operator or Lagrangian gives a starting point for specifying it.

A local V(r) gives a kernel that depends on momentum transfer q = k′−k. An expression V(r,k) needs an operator-ordering prescription. Throughout, k and k′ at the NN vertex are the relative moments of the pair. Keep them distinct from the total pair momentum P and from the momentum of a virtual single nucleon.

### Born, HF, Bethe–Goldstone and BHF

- First Born is T_Born(k′,k) = ⟨k′|V|k⟩, with antisymmetrization for nucleons. It keeps one strong interaction in the collision amplitude. In modified Urca one still sums the two weak–strong orderings and includes exchange and interference.
- Hartree–Fock obtains U(k) from a sum of occupied diagonal direct and exchange matrix elements. HF for the spectrum and Born for the collision can be used together. For a density-dependent pseudopotential the HF spectrum follows from the occupation derivative of the energy, which includes rearrangement. Evaluating a collision kernel at fixed density is a prescription to state explicitly.
- Bethe–Goldstone reads `G(ω) = V + V Q [ω − ε₁ − ε₂ + i0⁺]⁻¹ G(ω)`. Q projects out occupied intermediate states. The terms V, VRV and VRVRV illustrate successive scatterings. For a general momentum kernel this is an integral equation in the intermediate relative momentum, which becomes a matrix equation after discretization.
- BHF closes the loop ε → G → Σ → ε by summing G over occupied partners with different total pair momenta. DBHF additionally treats the relativistic Dirac self-energy and spinors. Convergence of this loop is distinct from thermodynamic consistency. Derive μ_q = ∂ℰ/∂n_q and check it against ε_q(k_Fq). The density dependence of G, Pauli blocking and explicit density-dependent couplings can produce rearrangement contributions. Recompute beta equilibrium with free electrons and muons and determine the new direct-Urca threshold if the EOS changes.

### Worked board example

Two equally populated fermion species in one dimension interact only with each other via gδ(x), with g > 0 and ℏ = 1. With plane waves normalized by ⟨x|k⟩ = exp(ikx), the Fourier matrix element is g. In HF, U = gk_F/π. For a pair of total momentum zero and incoming relative momentum 0 < k < k_F, Pauli admits intermediate moments ±q with |q| > k_F. The constant HF shifts cancel in the pair energy difference. The integral is

```text
I(k) = (m/π) ∫[k_F,∞) dq/(k²−q²)
     = −m/(2πk) ln[(k_F+k)/(k_F−k)],
G = g + g I G = g/(1−g I).
```

At k = k_F/2 and mg/(πk_F) = 1, G/g = 1/(1+ln 3) ≃ 0.477. This demonstrates the ladder sum with a fixed HF spectrum. A full BHF update needs G at nonzero total momentum as well. If V(k′,k) = g f(k′) f(k), the same algebra applies with f(q)² under the intermediate integral.

### Nonrelativistic route: SLy4, BSk and LS220

For static unpolarized matter the Skyrme spectrum, with rest mass restored, is ε_q(k) = m_q c² + U_q + ℏ² k²/(2m_L,q). With τ_q the kinetic density, differentiate the energy density at fixed τ to obtain U_q and at fixed number densities to obtain ℏ²/(2m_L,q). Differentiate explicit density couplings as well.

The standard momentum-space Skyrme pseudopotential, before antisymmetrization and with the total-momentum delta suppressed, is

```text
V = t₀(1+x₀Pσ)
  + ½ t₁(1+x₁Pσ)(k′²+k²)
  + t₂(1+x₂Pσ) k′·k
  + (t₃/6)(1+x₃Pσ) n^α
  + iW₀(σ₁+σ₂)·(k′×k),
Pσ = (1+σ₁·σ₂)/2.
```

For SLy4, t₀…t₃ = (−2488.913, 486.818, −546.395, 13777) and x₀…x₃ = (0.834, −0.344, −1, 1.354) in the usual MeV–fm convention. α = 1/6 and W₀ = 123 MeV fm⁵. The spin–orbit term vanishes in the uniform unpolarized mean field and can enter finite-angle scattering. For BSk22, use its own standard coefficients and add `½t₄(1+x₄Pσ)n^β(k′²+k²) + t₅(1+x₅Pσ)n^γ k′·k`. Here β = 1/2, γ = 1/12, t₄ = −100, x₄ = 2, t₅ = −150, x₅ = −11, with the corresponding density-power units for t₄,t₅. In BSk22 t₂ ≃ 0 but t₂x₂ = −1396.13 MeV fm⁵, so keep the two coefficients separately. Verify the complete BSk22 set from the model publication before implementing it.

In LS220, ℰ_int = a n² + 4b n_n n_p + c n^(1+δ), so U_q = 2an + 4b n_other + (1+δ)c n^δ. The homogeneous field has no momentum dependence and the table is reproduced using the bare neutron mass as the common kinetic mass. The bulk fit alone leaves the spin and isospin structure of the collision kernel underdetermined.

For Skyrme beyond Born, the momentum integrals of the iterated zero-range force need a regulator. Pauli restricts low momenta and cannot remove ultraviolet divergences. The full Skyrme second-order energy already contains divergences that scale as Λ⁵. Compare V_Λ and G[V_Λ] at the same state and regulator before updating the spectrum. Validate or refit the resulting EOS in the regulated many-body scheme.

### RMF route: BCP, SFHo and DD2

The single-particle spectrum in uniform matter is ε_q(k) = √(k² + m_D,q²) + Σ_q⁰. The additive vector shift drops out of ε_q(k)−ε_q(k_Fq) for the same species. The scalar field still enters the dispersion through m_D,q. In a linear σ–ω model with constant couplings,

```text
m_σ² σ̄ = g_σ n_s,     m_ω² ω̄₀ = g_ω n_B,
m_D = m − g_σ σ̄,      Σ⁰ = g_ω ω̄₀.
V_σ+ω(q) = −g_σ²/(q²+m_σ²) + g_ω²/(q²+m_ω²)
```

The last line is an illustrative static, leading nonrelativistic direct exchange kernel. Its q=0 omega term times n_B is the uniform Hartree shift. A collision samples finite transfers. A relativistic kernel uses Dirac bilineals and the meson propagators, with rho adding isovector structure. Specify how energy transfer, exchange and any additional spin or tensor terms are handled.

BCP and SFHo include nonlinear meson terms. To construct meson exchange around the background matter state, expand to quadratic order in meson fluctuations and invert that operator, including mixed fields when relevant. DD2 uses density-dependent Γ_i(n). In uniform nucleonic matter, with t_n=+1 and t_p=−1 in the convention used in the repo,

```text
m_D,q = m_q − Γ_σ σ̄,
Σ_q⁰ = Γ_ω ω̄₀ + t_q Γ_ρ ρ̄₀₃ + Σ_R,
Σ_R = Γ′_ω ω̄₀ n_B + Γ′_ρ ρ̄₀₃(n_n−n_p) − Γ′_σ σ̄ n_s.
```

Primes are density derivatives. The density derivatives also affect a consistently derived particle–hole residual interaction. A particle–hole response kernel and the particle–particle kernel for Bethe–Goldstone require distinct prescriptions. Freezing Γ_i at the density of the collision is an explicit first Born choice. Reusing the RMF couplings in a ladder calculation can change the saturation and symmetry properties. Treat the recalculated EOS as a new model and check its calibration.

### Argonne v18, Li–Schulze, APR and the BSk family

Argonne v18 is a two-nucleon potential, v_EM + Σ_p v_p(r) O_p. Its 14 charge-independent operators are seven structures multiplied by either 1 or τ₁·τ₂. The seven are central, spin–spin, tensor, spin–orbit, L², L² spin–spin, and spin–orbit squared. The other four describe charge dependence and charge asymmetry. The long-range nuclear part is one-pion exchange, with phenomenological intermediate and short ranges.

Li–Schulze (2008) use v18 and a compatible microscopic three-body force in BHF. APR (1998) used variational many-body methods. The APR reference used for BSk26 is A18+δv+UIX*. The boost δv depends on the total pair momentum P and is of order P²/m². Urbana IX* keeps the two-pion term and takes 0.63 times the original short-range repulsion. Both references share A18. They differ in their treatment of the three-body force, boost and many-body correlations.

| Model | Neutron-matter fit | J (MeV) | L (MeV) | K_sym (MeV) | Electronic DU density (fm⁻³) | Stable mass threshold (solar masses) |
|---|---|---:|---:|---:|---:|---:|
| BSk22 | Li–Schulze LS2 | 32.0 | 68.5 | +13.0 | 0.333 | 1.151 |
| BSk24 | Li–Schulze LS2 | 30.0 | 46.4 | −37.6 | 0.453 | 1.595 |
| BSk26 | APR | 30.0 | 37.5 | −135.6 | 1.458 | None on the stable branch |

All three BSk fits are from 2013. BSk22 versus BSk24 changes the symmetry-energy fit with a shared neutron-matter reference. BSk24 versus BSk26 changes the reference with J fixed. The bulk energy curve is what enters the BSk fit. The fitted Skyrme operator remains the effective interaction for its HF/Born calculation. The published electronic BSk22 threshold is consistent with the repo value of 0.3324 fm⁻³, and the repo also finds the muon opening at 0.3901 fm⁻³. BSk24 and BSk26 were discussed as comparisons and have not been added to the six-EOS study.

## Proposed work order and how to interpret it

1. **SLy4 HF validation.** Implement or audit the analytic reconstruction of the single-particle spectrum at fixed (n_B,Y_p). Compare U_n, U_p, the Landau masses and μ_n,μ_p to native CompOSE 148 nodes. Check the density-rearrangement and kinetic conventions, then solve beta equilibrium. Keep an actual residual table.
2. **SLy4 Born at a matched state.** Make the collision kernel replaceable in the existing amplitude integration. First reproduce the Bottaro reference result, then compare with antisymmetrized SLy4 at the same state, spectrum, weak current, geometry and normalizations. Include both time orderings and exchange. Report their separate contributions and interference if differences are large. Work well below direct Urca first. Track whether the compared operator bases include spin–orbit or tensor terms. For BSk22, resolve or explicitly bound the proton potential discrepancy before reading its result as a model prediction.
3. **DD2 analogue.** Reconstruct the RMF fields and rearrangement at matched states and compare with CompOSE 301. Build a clearly specified σ,ω,ρ Born kernel and compare against Bottaro at fixed state. This changes the meson and tensor content relative to Bottaro, so give that difference its own interpretation. Extend the RMF comparison to SFHo and BCP after checking the field and parameter provenance.
4. **Ladders at a fixed state.** Compare V with G[V] with the same interaction, spectrum and regulator where applicable. A Bottaro Born versus Shternin G comparison changes both the interaction and the resummation. Shternin uses Argonne v18 with an effective Urbana IX three-body contribution and a half-on-shell G. His sampled virtual propagator is a Fermi-surface parabolic approximation with BHF Landau masses.
5. **Recalculate the EOS.** Close the BHF or DBHF loop only after the fixed-state comparison. Compute pressure, chemical potentials, composition, thresholds and nuclear calibration observables. Keep rearrangement and thermodynamic checks visible. Below direct Urca the goal is to isolate the effect of the strong kernel. Near the threshold the virtual denominator becomes small and finite widths and vertex terms become a separate task. Avoid double counting cuts represented by a collision width and by explicit modified-Urca diagrams.

## Graduate talk proposal and what remains to write

Working title *From nuclear interactions to Urca rates*. About 50 minutes, assuming the degenerate Fermi gas and first-order perturbation theory. The 14-slide order is:

1. Label the spectrum, NN collision and composition on a reaction diagram.
2. Define Born as the transition matrix element.
3. Work out the contact Born amplitude and constant HF field.
4. Compare Skyrme/HF and RMF reference spectra and distinguish Landau from Dirac mass.
5. Derive the link between the uniform omega field and finite-transfer meson exchange.
6. Introduce Pauli blocking and Bethe–Goldstone.
7. Evaluate the contact ladder and generalize to separable and momentum-dependent kernels.
8. Close the BHF loop and check the thermodynamic chemical potentials.
9. Explain regulator and calibration issues in the two routes.
10. Show what BSk inherits from Li–Schulze or APR.
11. Explain the virtual propagator, interference, half-on-shell scattering and the direct-Urca threshold.
12. Compare FM79, Bottaro, Shternin and the spectral or collective extensions.
13. Design fixed-state and recalculated-EOS comparisons.
14. Finish with a DD2 exercise asking what a CompOSE table can supply and what must be chosen or calculated separately.

The existing talk patch is an outline. For full notes, develop the intermediate algebra of the contact example, the explicit operator forms and parameter provenance, the BSk comparison table, the derivation of the mixed RMF field propagator and density-dependent residual terms, and the APR Hamiltonian. This handoff records the decisions and formulas already discussed so those sections can be written in a new chat. A full in-medium RMF particle–particle kernel and a validated SLy4 Born implementation remain research tasks.

## Status on 2026-12-04: two lectures and lecture notes

The 14-slide plan above is now built and extended:

- The Beamer slides are split into `talk/urca-lecture1.tex` and `talk/urca-lecture2.tex`, which share `talk/urca-preamble.tex` and `talk/urca-appendix.tex` (each lecture ends with the full appendix). Until December 2026 they were one two-lecture deck, `talk/urca-talk.tex`. Lecture 1 opens with a new Part 0, "How nuclear EOS models are built". It covers ab initio versus EDF/RMF routes, what "first principles" means, AV18, UIX/UIX*, chiral EFT, many-body methods, the saturation table for the six EOSs, Skyrme/SLy4, BSk22, LS220, σ–ω, nonlinear RMF (SFHo, BCP), DD2, and a provenance summary. Part I follows. Lecture 2 holds Parts II and III, with recap and summary slides at the boundary. Frame titles no longer carry numbers.
- `talk/lecture_notes.tex` is an article-class companion with the derivations. It covers the Skyrme SNM/PNM formulas, the σ–ω mean field, contact-ladder checks, appendices on Skyrme, RMF propagators, DD2 rearrangement and AV18/APR, and a bibliography. Unverified items are marked `\status{...}`.
- `talk/saturation-pgf.tex` is generated by `make_figures.py` (`saturation_pgf()`). Overleaf cannot receive binary uploads from Claude, so this figure is pgfplots. `talk/figures/saturation.{pdf,png}` hold the same plot as an image.
- Both documents compile on Overleaf (TeX Live 2026) without errors. Only overfulls of 3 pt or less remain. The Overleaf project mirrors `talk/`; its main document must be set to `urca-lecture1.tex`, `urca-lecture2.tex` or `lecture_notes.tex`.
- `graduate-talk.html` follows the two-lecture structure: Lecture 1 (Part 0, Part I, one-page summary) and Lecture 2 (recap, Part II with the Born-to-BHF table, Part III with the golden rule, DU threshold and six-EOS β table). Section headings carry no numbers; the old `#s1`–`#s14` anchors are kept.
- Still to verify against primary sources: the exact SLy4 fit nuclei, LS220 fit data, the full DD2 nuclei list, and the complete BSk22 parameter set.

## Primary references

- [FM79, Friman & Maxwell](https://adsabs.harvard.edu/pdf/1979ApJ...232..541F)
- [Bottaro et al., modified Urca and nontriangular Born calculation](https://arxiv.org/abs/2406.18640)
- [Shternin, Baldo & Haensel, modified Urca near threshold](https://arxiv.org/abs/1807.06569)
- [Pearson et al., BSk comparisons, Tables 1, 17 and 19](https://arxiv.org/abs/1903.04981)
- [Goriely, Chamel & Pearson, generalized BSk functionals](https://doi.org/10.1103/PhysRevC.88.024308)
- [Argonne v18, Wiringa, Stoks & Schiavilla](https://arxiv.org/abs/nucl-th/9408016)
- [APR, Akmal, Pandharipande & Ravenhall](https://arxiv.org/abs/nucl-th/9804027)
- [Li & Schulze, BHF and microscopic three-body forces](https://doi.org/10.1103/PhysRevC.78.028801)
- [Typel et al., DD2](https://arxiv.org/abs/0908.2344) and [CompOSE GRDF2-DD2](https://compose.obspm.fr/eos/301)
- [Steiner, Hempel & Fischer, SFHo](https://doi.org/10.1088/0004-637X/774/1/17)
- [CompOSE RG(SLy4)](https://compose.obspm.fr/eos/148) and [Chabanat et al., SLy4](https://doi.org/10.1016/S0375-9474(98)00180-8)
- [Schneider, Roberts & Ott, LS and Skyrme bulk functional](https://arxiv.org/abs/1707.01527)
- [Moghrabi et al., full Skyrme beyond mean field](https://arxiv.org/abs/1204.1460)
- [Czerski et al., rearrangement and thermodynamic consistency in BHF](https://arxiv.org/abs/nucl-th/0204008)
- [Van Dalen et al., Dirac–Brueckner for asymmetric matter](https://arxiv.org/abs/nucl-th/0407070)
