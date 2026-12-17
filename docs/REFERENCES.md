# References: reading pointers and data sources

The bibliography (authors, titles, venues, DOIs, arXiv identifiers) is kept once, in the [theory HTML](../report/urca_physics_comparison.html#bibliography). This file adds where to read in each source and the data sources of the numerical track. No article PDFs or original CompOSE archives are redistributed in this repository.

## Where to read

| Source | Pointers and notes |
|---|---|
| [Friman & Maxwell 1979](../report/urca_physics_comparison.html#ref-fm79) | [NASA ADS scan](https://adsabs.harvard.edu/pdf/1979ApJ...232..541F). Historical FOPE / NSCool baseline. |
| [Alford, Haber & Zhang 2024](../report/urca_physics_comparison.html#ref-alford) | [arXiv PDF](https://arxiv.org/pdf/2406.13717): Eqs. (3), (6)–(10), Figs. 2–6, Results and Conclusions. The NWA spectral convolution is continuous through the DU boundary. The width comes from a pure-neutron-matter Paris-potential Brueckner calculation (the paper's Ref. 27), and the bare weak vertex omits correlation and interference contributions. The numerical track implements an adapted NWA, not the full calculation. |
| [Voskresensky 2001](../report/urca_physics_comparison.html#ref-vosk) | Secs. 2.1–2.4: dressed pion propagator, Landau–Migdal interactions, vertex corrections. Sec. 3.1: MMU diagrams and emissivity (Fig. 1, Eq. 25). Later sections: non-equilibrium Green functions and widths. |
| [Voskresenskiĭ & Senatorov 1986](../report/urca_physics_comparison.html#ref-vs86) | Fig. 3 diagrams, Eqs. (4.3)–(4.11), footnote 3. Checked from a scan held by the project owner, not redistributed. |
| [Sedrakian 2024](../report/urca_physics_comparison.html#ref-sedrakian) | Eqs. (5)–(17), Figs. 1–2: one-loop nonrelativistic response with proton spectral broadening from phenomenological np/pp correlations, not a Brueckner G-matrix computed for the charged-current kernel. |
| [Dehghan Niri et al. 2016](../report/urca_physics_comparison.html#ref-dn16) | Independent variational/correlation treatment, not Shternin's near-shell derivation. |
| [Dehghan Niri et al. 2018](../report/urca_physics_comparison.html#ref-dn18) | Proton-branch correlation treatment. |
| [Suleiman, Oertel & Mancini 2023](../report/urca_physics_comparison.html#ref-som) | Thermal field theory with explicit phase-space integrations; a different validity regime. |
| [Fischer et al. 2017](../report/urca_physics_comparison.html#ref-fischer) | Separates vertex dressing from pion-propagator effects in neutral-current bremsstrahlung; does not determine the extra charged-current MMU weak currents. |
| [Yakovlev et al. 2001](../report/urca_physics_comparison.html#ref-ykgh) | Standard modified-Urca formulas and the α<sub>n</sub>, β<sub>n</sub> factors. |
| [Hoferichter, Menéndez & Schwenk 2020](../report/urca_physics_comparison.html#ref-hms20) | Sec. III.D (III.4 in the arXiv HTML), Eqs. (70)–(79), Table V: two-body current, normal ordering (71), δa(q²) and δa<sup>P</sup>(q²) (75)–(76), couplings (77)–(79). |
| [Akmal & Pandharipande 1997](../report/urca_physics_comparison.html#ref-ap97) | π⁰ condensation at 0.2 fm⁻³ (neutron matter) and 0.32 fm⁻³ (symmetric matter), from the abstract. |
| [Shin et al. 2024](../report/urca_physics_comparison.html#ref-srhr24) | Charged-current absorption: Sec. II.C.2. Conclusion (Sec. IV): two-body currents and correlations beyond 1p1h RPA are neglected. |
| [Klos et al. 2013](../report/urca_physics_comparison.html#ref-kmgs13) | Sec. II.C, Eqs. (8)–(13), Tables I–II: pion-exchange currents only, P = 0 justified by Table I, densities 0.10–0.12 fm⁻³. |
| [Pastore, Schiavilla & Goity 2008](../report/urca_physics_comparison.html#ref-psg08) | Sec. III, Fig. 2: seagull and pion-in-flight currents; Sec. VI: current conservation. |
| [Krebs 2020](../report/urca_physics_comparison.html#ref-kre20) | Sec. 5.2: one-pion-exchange vector current; section “External sources in chiral EFT”. |
| [Goriely, Chamel & Pearson 2010](../report/urca_physics_comparison.html#ref-gcp10) | BSk19–21. Sec. II.A: time-odd terms dropped (G<sub>1</sub> = G<sub>1</sub>′ = 0). Sec. IV, Table IV: Landau parameters, G<sub>0</sub>′ = 0.95; Eqs. (18)–(25): Landau relations, Pauli sum rules, stability conditions. Eq. (10): n/p effective-mass splitting. Appendix B: neutron-matter Landau parameters. |
| [Wakasa, Ichimura & Sakai 2005](../report/urca_physics_comparison.html#ref-wis05) | Eqs. (5)–(6): π + ρ + g′ interaction, g′ in units of f<sub>πNN</sub>²/m<sub>π</sub>²; common set g′<sub>NN</sub> = 0.6–0.7, g′<sub>NΔ</sub> = 0.2–0.4. |

## Data sources (numerical track)

[CompOSE catalogue](https://compose.obspm.fr/): PT(GRDF2-DD2) cold [EOS 302](https://compose.obspm.fr/eos/302) and general-purpose [EOS 301](https://compose.obspm.fr/eos/301); BCP(NLRMF-N) [EOS 350](https://compose.obspm.fr/eos/350); PCP(BSk22) [EOS 256](https://compose.obspm.fr/eos/256). Download URLs and file hashes are in [NUMERICS.md](NUMERICS.md#data-provenance).
