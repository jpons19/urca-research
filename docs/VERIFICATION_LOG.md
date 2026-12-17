# Verification log

Record of primary-source checks behind the theory reference and of input checks for the numerical track. Earlier single-EOS DD2 regeneration records were removed with that pipeline (see git history before commit ba91fca).

## Goriely, Chamel & Pearson (2010) — 17 December 2026

[arXiv:1009.3840](https://arxiv.org/abs/1009.3840) (v1, the only version), Phys. Rev. C 82, 035804, read in the arXiv LaTeX source (not stored in the repository). Equation numbers were counted from the source and not checked against the journal PDF.

- Table IV: BSk19/20/21 at saturation give M<sub>s</sub>*/M = 0.80, M<sub>v</sub>*/M = 0.61/0.65/0.71, F<sub>0</sub>′ = 0.96/0.96/0.97, G<sub>0</sub> = −0.016/0.25/0.56, G<sub>0</sub>′ = 0.95 for all three, G<sub>1</sub> = G<sub>1</sub>′ = 0; BSk18 had G<sub>0</sub>′ = 0.46.
- Sec. IV: G<sub>0</sub>′ compared with ≈ 1.2 from BHF (Zuo, Shen & Lombardo 2003, Argonne v18 plus three-body force) and the empirical 1.0 ± 0.1 of Borzov, Tolokonnikov & Fayans (1984, Gamow–Teller and M1 modes).
- Sec. II.A: dropping the J² and J<sub>q</sub>² terms requires, by gauge invariance, dropping the time-odd s·T terms (C<sub>0</sub><sup>T</sup> = C<sub>1</sub><sup>T</sup> = 0); this is why G<sub>1</sub> = G<sub>1</sub>′ = 0 and G<sub>0</sub>, G<sub>0</sub>′ differ from BSk18.
- Eqs. (18a–c), (19): K<sub>v</sub>, M<sub>s</sub>*/M, J and M<sub>s</sub>*/M<sub>v</sub>* in terms of F<sub>0</sub>, F<sub>1</sub>, F<sub>0</sub>′, F<sub>1</sub>′. Eq. (20): Pauli sum rules, cited to Friman & Dhar, Phys. Lett. B 85, 1 (1979) (key `frim79`, not FM79); Skyrme forces violate them. Eqs. (21a–b): stability F<sub>ℓ</sub>, F<sub>ℓ</sub>′, G<sub>ℓ</sub>, G<sub>ℓ</sub>′ > −(2ℓ+1); Eqs. (22)–(25): spin, spin–isospin, density and isospin asymmetry coefficients. BSk18 has a spin–isospin instability at 0.62 fm⁻³.
- Eq. (10): M/M<sub>q</sub>* = (2ρ<sub>q</sub>/ρ)(M/M<sub>s</sub>*) + (1 − 2ρ<sub>q</sub>/ρ)(M/M<sub>v</sub>*), so M<sub>n</sub>* > M<sub>p</sub>* in neutron-rich matter when M<sub>v</sub>* < M<sub>s</sub>*.
- Appendix B: Landau parameters in pure neutron matter.
- G<sub>0</sub>′ versus the Gamow–Teller g′ (closed the same day):
  - [Wakasa, Ichimura & Sakai](https://arxiv.org/abs/nucl-ex/0411055), PRC 72, 067303 (2005), arXiv LaTeX source, Eq. (6): V<sub>LM</sub> = (f<sub>πNN</sub>²/m<sub>π</sub>²) g′<sub>NN</sub> (τ·τ)(σ·σ) + NΔ and ΔΔ terms, used with explicit π and ρ exchange (Eq. 5); m*(0)/m = 0.7 in their response calculation; common set g′<sub>NN</sub> = 0.6–0.7, g′<sub>NΔ</sub> = 0.2–0.4. Sakai & Yako (2004) and Yasuda et al. (2018) were not read beyond their abstracts, which give g′<sub>NN</sub> = 0.60 ± 0.02 and 0.68 ± 0.07 without stating the normalization; the same group's convention above is assumed for them.
  - GCP's normalization: N<sub>0</sub> = 2M<sub>s</sub>*k<sub>F</sub>/(π²ħ²), implied by their Eqs. (18a) and (18c), which reduce to the free-gas K = 3ħ²k<sub>F</sub>²/M and J = ħ²k<sub>F</sub>²/6M.
  - Conversion (our arithmetic): g′ = G<sub>0</sub>′ π²m<sub>π</sub>²/(2m*p<sub>F</sub>f²), f²/4π = 0.08. With FM79's inputs (F<sub>0</sub>′ = 0.7, G<sub>0</sub>′ = 1.1, p<sub>F</sub> = 1.36 fm⁻¹, m* = m) it gives (f′−g′)(m<sub>π</sub>/f)² = −0.152, matching the −0.153 recorded for FM79's Eqs. (20)–(22). At ρ<sub>0</sub> = 0.1596 fm⁻³ (k<sub>F</sub> = 1.332 fm⁻¹) the factor is 0.387 (m* = m) or 0.484 (m* = 0.8m): G<sub>0</sub>′ = 0.95 → g′ = 0.37–0.46; g′ = 0.6–0.7 → G<sub>0</sub>′ = 1.24–1.81.
  - Inference recorded in the HTML: G<sub>0</sub>′ is the full ℓ = 0 interaction, while g′ in the π + ρ + g′ model is the contact remainder after explicit meson exchange, so they differ in content as well as normalization.
  - Not checked: the normalization of Borzov, Tolokonnikov & Fayans (1984), quoted by GCP as 1.0 ± 0.1 (paper not available).

## Sec. 5 source checks closed — 11 December 2026

Read in the arXiv LaTeX sources (not stored in the repository). Equation and table numbers were recomputed from the sources; for Hoferichter, Menéndez & Schwenk they match the 109 numbered equations of the arXiv PDF.

- [Shin et al.](https://arxiv.org/abs/2306.05280), arXiv v1 (the only version): Conclusion, Sec. IV, last paragraph. The calculation "neglects two-body currents and correlations beyond one-particle-one-hole RPA"; both are expected to be small at low density, and their importance at neutrinosphere densities is left open. Charged-current absorption is Sec. II.C.2 (II.3.2 in the arXiv HTML). Densities studied include 0.002 and 0.02 fm⁻³.
- [Hoferichter, Menéndez & Schwenk](https://arxiv.org/abs/2007.08529), arXiv v2, Sec. III.D (III.4 in the arXiv HTML):
  - Eq. (69): one-body axial current. Eq. (70): two-body current with pion-exchange (c<sub>1,3,4,6</sub>), pion-pole and contact (d<sub>1</sub>, d<sub>2</sub>) terms, all for the τ³ component.
  - Eq. (71): normal ordering over a spin–isospin symmetric Fermi gas. Eqs. (72)–(73): effective σ and pseudoscalar currents. P = 0 adopted, citing Klos et al. Eq. (74): combined form; Eqs. (75)–(76): δa(q²) and δa<sup>P</sup>(q²).
  - Density 0.09–0.11 fm⁻³: normal ordering at ρ ≈ 0.10 fm⁻³, "typical … of the nuclear surface", agrees with β-decay calculations beyond normal ordering at q ≈ 0.
  - Couplings (Table V): c<sub>1,3,4</sub> from the Roy–Steiner πN analysis plus loop shifts, Eq. (77); c<sub>6</sub> = 5.01 GeV⁻¹ from the isovector magnetic moment, Eqs. (78)–(79); c<sub>D</sub> = −6.08 … 0.30 adjusted so that two-body currents reduce the one-body term by 20–30% at q = 0. The paper states that the couplings cannot be made consistent with the shell-model Hamiltonians used.
  - The earlier survey entry cited δa and δa<sup>P</sup> as Eqs. (74)–(76) and the couplings as Table 5; both agree with this reading.
- [Klos et al.](https://arxiv.org/abs/1304.7684), arXiv v4, Sec. II.C:
  - Eq. (8): long-range pion-exchange currents only (c<sub>3</sub>, c<sub>4</sub>, ĉ<sub>6</sub> = 5.83); short-range contact currents neglected. Eqs. (9)–(13): normal-ordered effective currents, including P-dependent pseudoscalar-type terms that are then dropped.
  - Table I: at q = 0, ρ = 0.10 fm⁻³, the axial term changes by 6–12% between P = 0 and P² = 6k<sub>F</sub>²/5, so P = 0 is set.
  - Density 0.10–0.12 fm⁻³. c<sub>3</sub>, c<sub>4</sub> from the EM and EGM N³LO potentials and a partial-wave analysis, varied by δc<sub>3</sub> = −δc<sub>4</sub> ≈ 1 GeV⁻¹.
  - Table II and text: δa reduces the axial current by 14–32% at q = 0 and 16–36% at q = m<sub>π</sub>; δa<sup>P</sup> raises the pseudoscalar part by 23–54% at q = m<sub>π</sub>. Values tabulated up to q = m<sub>π</sub>.
- Pion-in-flight current versus the ππW vertex:
  - [Pastore, Schiavilla & Goity](https://arxiv.org/abs/0810.1941), PRC 78, 064002 (2008), Sec. III, Fig. 2: NLO seagull (diagrams b–c) and pion-in-flight (d–i) currents, the latter ∝ (τ<sub>1</sub>×τ<sub>2</sub>)<sub>z</sub>(k<sub>1</sub>−k<sub>2</sub>)(σ<sub>1</sub>·k<sub>1</sub>)(σ<sub>2</sub>·k<sub>2</sub>)/[(k<sub>1</sub>²+m<sub>π</sub>²)(k<sub>2</sub>²+m<sub>π</sub>²)]. Sec. VI: LO and NLO currents satisfy the continuity equation with the kinetic energy and one-pion exchange. Conclusions: seagull and in-flight interfere destructively in the A = 2–3 observables computed.
  - [Krebs](https://arxiv.org/abs/2008.00974), EPJA 56, 234 (2020), Sec. 5.2: the same order-Q⁻¹ one-pion-exchange vector current; section "External sources in chiral EFT": currents from flavour-matrix vector and axial sources.
  - [Voskresensky](https://arxiv.org/abs/astro-ph/0101514), Eq. (24) source: the first diagram joins a π⁰ and a π⁺ line at the weak vertex; Eq. (27) text calls it pion decay from intermediate states. The review does not write the vertex out.
  - Result: the vertex-level identification holds (a W coupling to two pions is pure vector, 0⁻→0⁻; the charged current is the isospin rotation of the isovector current). Not established: the in-flight term is conserved only together with the seagull term, which Voskresensky's three diagrams do not show, and Voskresenskiĭ & Senatorov's vector-current term vanishes with vacuum propagators (Eqs. 4.3–4.5). Comparing the two in Urca kinematics needs a derivation.

## In-medium pion and chiral-current survey — 11 December 2026

Survey for roadmap theory item 1, covering arXiv and INSPIRE through December 2026. It is not exhaustive, and its level is abstract plus key passages, not the full audit protocol.

- [Shternin et al.](https://arxiv.org/pdf/1807.06569), text extracted from the arXiv PDF:
  - Sec. 2 sets aside intermediate-state diagrams as next order in the pair momentum.
  - Sec. 3 names rescattering and two-body axial-vector-current emission as next-order diagrams beyond the soft-bremsstrahlung regime (their refs. 14 = Migdal et al. 1990, 17 = Hanhart, Phillips & Reddy 2001).
- [Hoferichter, Menéndez & Schwenk](https://arxiv.org/html/2007.08529), Sec. III.4, read in the arXiv HTML:
  - Normal ordering with respect to spin–isospin symmetric matter (Eq. 71).
  - P = 0 adopted because the P dependence is small (after Eq. 73).
  - δa(q²) and the pion-pole term δa^P(q²) given in Eqs. (74)–(76).
  - Densities 0.09–0.11 fm⁻³, described as typical of the nuclear surface (Table 5).
- [Shin et al.](https://arxiv.org/html/2306.05280): Sec. II.3.2 treats charged-current absorption. The conclusion was not read verbatim, so **whether two-body currents are neglected is still open**.
- Abstracts read on arXiv:
  - Akmal & Pandharipande (transition at 0.2 and 0.32 fm⁻³).
  - Fore, Kaiser, Reddy & Warrington (s-wave, long-wavelength; π⁻ rises, π⁺ falls).
  - Menéndez, Gazit & Schwenk (journal reference confirmed).
  - Sobczyk, Jiang & Roggero.
  - Zhou et al., arXiv:2609.34338 (exists; v4 of 8 December 2026; no journal reference).
- Crossref confirms the DOIs, titles and authors of all new bibliography entries, and INSPIRE confirms the arXiv identifiers for Kaiser 2006 and Holt, Kaiser & Weise 2012.
- Taken from the survey without our own reading of the full text:
  - The g′ values of Sakai & Yako and Yasuda et al.
  - The Klos et al. finite-q results (since read in full; see above).
  - The statement that chiral neutron-matter Landau parameters have no isospin-exchange channel. This follows from isospin for pure neutron matter.

## Reference-state comparison — 3 December 2026

- FM79 [ADS scan](https://adsabs.harvard.edu/pdf/1979ApJ...232..541F), Sec. II, printed p. 543 (PDF p. 3), specifies the assumed neutron and proton mass ratios. [Bottaro v2](https://arxiv.org/html/2406.18640v2), Sec. 2 and Figs. 5–7, distinguish Landau-mass phase-space formulas from the use of bare masses in the displayed comparisons.
- [Shternin](https://arxiv.org/html/1807.06569), Sec. 2.2, Eqs. (10)–(11) and Fig. 2, ties the BHF spectrum to the G-matrix and distinguishes scattering and virtual-propagator effects.
- [Alford](https://arxiv.org/html/2406.13717), Eq. (6) and Sec. III, supplies the scalar mass width, vector shift, IUF reference and separate Paris-potential width input. [Sedrakian v3](https://arxiv.org/html/2406.16183v3), Eqs. (9)–(11) and (17), supplies the spectral prescription, residue convention and collision input.
- [Voskresensky](https://arxiv.org/pdf/astro-ph/0101514), printed pp. 3–4 (PDF pp. 3–4), Eq. (25) (printed and PDF p. 17) and Sec. 4, distinguishes the quasiparticle estimate from the general finite-width framework.
- The [new HTML section](../report/urca_physics_comparison.html#nuclear-reference) marks the Hamiltonian partition and self-energy identities as explanatory. The size of unsoftened intermediate-state currents, quantitative matching of width and vertex diagrams, and the microscopic spectral occupation remain open theory questions.

## Primary-source verification — 27 November 2026

FM79 (ApJ 232, 541) checked page by page against the NASA ADS scan (not stored in the repository):

- beta_n≈0.68 = R_Urca, Table 1, printed p. 552, cutoff d=0.7 fm (R_Urca = 0.78, 0.68, 0.58 for d = 0.55, 0.7, 0.85 fm); correlated potential Eqs. (12)–(14), pp. 543–544; applied in Eq. (65c).
- Intermediate nucleon propagator: Eqs. (28a)–(28b), p. 547; lowest order in 1/m gives ±1/ω.
- rho exchange: Sec. VII, Eqs. (83)–(91), pp. 554–555, nnνν̄ only (C_ρ≈1.25).
- Exchange terms: Sec. VI; Urca ratio 21/16 (Eq. 75), not included in Eqs. (65)–(66).
- Branches: neutron branch only (process 1), electrons only; superfluidity discussed qualitatively (Sec. VIII).
- Recorded in report/urca_physics_comparison.html (FM79 section, matrix, Section 5).

Voskresensky (2001), arXiv:astro-ph/0101514, checked against the arXiv PDF text and the rendered printed p. 17 (not stored in the repository):

- Fig. 1, printed p. 4: emission from a nucleon leg versus from intermediate states.
- Eq. (24), p. 17: first diagram has the lepton pair emitted at a π⁺–π⁰ junction (charged-pion β-decay to π⁰), second a correlated neutron-hole loop between the pion lines, third the FOPE-like external-leg diagram.
- Eq. (25), p. 17: ε ∝ T9^8 (ρ/ρ0)^{10/3} with inverse fourth powers of the neutral and charged pion gaps, Γ^8 (Eq. 26), F1 (Eq. 27), pairing factors ζ (Eq. 28, p. 18); Eq. (29) MMU/FOPE ratio ∼10 at ρ0.
- Recorded in report/urca_physics_comparison.html (Voskresensky section, matrix, Section 5) and docs/THEORY_OPEN_QUESTIONS.md (Q1).

Yakovlev, Kaminker, Gnedin & Haensel (2001), arXiv:astro-ph/0012122, Sec. 3.4 (arXiv pp. 67–71), checked against the arXiv PDF text (not stored in the repository):

- Eq. (140): Q^(Mn) ≈ 8.1e21 (m_n*/m_n)^3 (m_p*/m_p) (n_p/n_0)^{1/3} T9^8 α_n β_n, stated as FM79's result with α_n=1.13 (FM79 Eq. 63a) and β_n=0.68.
- Eq. (139): α_n attributed to the OPE matrix element without interference (21/4 vs 8).
- Proton branch (Eqs. 141–142, from Yakovlev & Levenfish 1995, corrected) and muon branches are the review's additions.
- Reconciled by re-evaluating FM79 (our arithmetic): Eq. (56) with Eqs. (20)–(22) gives 1.765−0.623(ρ0/ρ)^{2/3}, reproducing Eq. (62), so Landau terms are included in α_n=1.13; the coherent exchange result (Eq. 75, 21/16 of one direct square) is 21/32 of the practical two-square result (Eq. 39), matching the review's Eq. (139).

Voskresenskiĭ & Senatorov (1986), Sov. Phys. JETP 63, 885, checked from a scanned copy supplied by the project owner (not stored in the repository):

- Interaction Eqs. (2.1)–(2.11); propagator G=±(ω+Δμ)^{-1}, Eq. (2.17), p. 888; Fig. 3 diagrams a–c, h, i, p. 889.
- Eqs. (4.3)–(4.5), p. 891: vector-current term ∝ 1−β+κ, absent with vacuum pion propagator; footnote 3, p. 896: β≠1 even for Π→0 because of μ_π.
- Exchange added coherently, Eqs. (4.6)–(4.9), p. 892; results Eqs. (4.10)–(4.11) and comparison with FM79, p. 892.
- Added to the master HTML bibliography as ref. [11] and to the Voskresensky section; further-reading entries renumbered [12]–[17].

## Numerical inputs (multi-EOS track) — 27 November 2026

- BCP(NLRMF-N): μ = √(p<sub>F</sub>² + m<sub>D</sub>²) + V reproduces the tabulated chemical potentials (10⁻³ MeV at T = 0.1 MeV); micro indices 10041/11041 (Dirac m*/m) and 10051/11051 (vector self-energy).
- DD2: our npeμ β-equilibrium solve reproduces the CompOSE cold table (|ΔY<sub>p</sub>| < 10⁻⁵).
- BSk22: neutron dispersion m + p<sub>F</sub>²/2m* + U reproduces μ<sub>n</sub> to 10⁻⁴ MeV; the proton relation fails by up to ~35 MeV in parts of the core (table issue, documented in docs/NUMERICS.md and a test).
- TOV: M<sub>max</sub> and R(1.4 M☉) reproduce the CompOSE M–R tables of all three EOSs (ΔM < 0.005 M☉, ΔR < 0.01 km).
