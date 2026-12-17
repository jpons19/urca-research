# Roadmap

Updated 11 December 2026. Two tracks: the EOS-independent theory reference and the multi-EOS numerics. Open scientific questions are tracked in [THEORY_OPEN_QUESTIONS.md](THEORY_OPEN_QUESTIONS.md).

## Theory reference ([report/urca_physics_comparison.html](../report/urca_physics_comparison.html))

Done: four-block matrix and [reference-state discussion](../report/urca_physics_comparison.html#nuclear-reference) for the six approaches, organized by nuclear reference, self-energy Σ, NN amplitude T/G and weak/collective response Γ_W and D_π. Kinematics, scope and audit status follow the main matrix. Earlier source checks closed for FM79 (β<sub>n</sub>, propagator, ρ exchange, branches), Voskresensky 2001 (Eqs. 24–29), Voskresenskiĭ & Senatorov 1986, and Yakovlev et al. 2001 (α<sub>n</sub>, β<sub>n</sub> conventions); FM79 evidence on β<sub>n</sub>/ρ overlap recorded.

Next:
1. **Subproject (research outlook): chiral-EFT currents and in-medium pions.**
   - *Survey done (11 December 2026)*:
     - No charged-current Urca calculation with matched two-body currents was found.
     - Normal-ordered chiral currents exist only for symmetric matter.
     - No chiral cold p-wave pion gap exists.
     - Assessment: A is feasible, B needs a new derivation, and C is unavailable from chiral EFT. See the [subproject section](../report/urca_physics_comparison.html#subproject-pions).
   - *Next*:
     - Full audit of Fore et al.
     - Charged-current normal ordering with separate neutron and proton Fermi seas, as a derivation note.
     - Derive the vacuum one-pion-exchange charged vector current (seagull plus pion-in-flight) in modified-Urca kinematics and compare it with Voskresenskiĭ & Senatorov's vector-current term.
2. Audit the medium-modified Urca cooling parametrizations (Blaschke–Grigorian–Voskresensky 2004 and later) in the theory reference, as model inputs rather than results.
3. Log the Sedrakian ε<sub>min</sub> sign question (printed closed form below Eq. 14) as a source-verification item.

For [Q2–Q3](THEORY_OPEN_QUESTIONS.md#q2--nuclear-interaction-and-weak-current-consistency), the theory work is to track which diagrams define the reference, which enter the collision self-energy or NN scattering kernel, and which belong to the weak vertex. Compare a matched width/vertex response with explicit MU cuts before attempting a combination.

## Numerical track ([NUMERICS.md](NUMERICS.md))

Done: standardized cold npeμ states for PT(GRDF2-DD2), BCP(NLRMF-N) and BSk22; FM, Bottaro (with β<sub>n</sub> band), Shternin, adapted NWA, Sedrakian, Voskresensky MMU (first approximation) and sharp DU; TOV reference densities; 20 tests, including a check that the lecture trajectories match the numerics loaders.

Next:
1. Proton-branch MU (Yakovlev et al. 2001 rescaling) for FM/Bottaro/Shternin.
2. MMU refinements: separate π⁰/π± gaps (μ<sub>π</sub> = μ<sub>e</sub>), condensate branch, EOS-consistent pion polarization (links to the subproject).
3. Superfluid reduction factors; finite-temperature (non-degenerate) DU kernel near threshold; the full Alford finite-T response.
4. A third RMF with intermediate L or a microscopic (BHF/APR-type) EOS for a Shternin-consistent comparison.
5. Cross-check the BSk22 proton effective mass from the CompOSE table against the functional's isoscalar and isovector masses, M/M<sub>q</sub>* = (2ρ<sub>q</sub>/ρ)M/M<sub>s</sub>* + (1 − 2ρ<sub>q</sub>/ρ)M/M<sub>v</sub>* (Goriely, Chamel & Pearson 2010, Eq. 10). Needs the BSk22 parameters from the 2013 paper and a check that BSk22 keeps the same functional form; relevant to the known proton-dispersion mismatch.

## Definition of done for a numerical change

Document inputs and conventions, give the source equations or derivation, check a known limit, add tests (regression, limit, convergence), and state whether existing outputs change.
