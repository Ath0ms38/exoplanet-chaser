#set document(title: "TIC 388560514: a Gaia DR4 transiting giant-planet candidate recovered in TESS", author: "Thomas Debaty")
#set page(paper: "a4", margin: (x: 2.1cm, y: 2.3cm), numbering: "1",
  header: context if counter(page).get().first() > 1 [#set text(8pt, fill: rgb("#666666")); TIC 388560514 (Gaia-TROI-00943)])
#set text(font: "New Computer Modern", size: 10pt, lang: "en")
#set par(justify: true, leading: 0.6em, spacing: 0.9em)
#set heading(numbering: "1.1")
#show heading.where(level: 1): set text(size: 12pt)
#show heading.where(level: 2): set text(size: 10.5pt)
#set math.equation(numbering: "(1)")
#show figure.caption: set text(size: 8.5pt)
#show figure.where(kind: table): set figure.caption(position: top)
#show figure.caption: set align(left)
#show link: set text(fill: rgb("#257de0"))
#set table(inset: (x: 5pt, y: 3pt))



#align(center)[
  #text(size: 15pt, weight: "bold")[TIC 388560514: a Gaia DR4 transiting giant-planet candidate recovered in TESS]
  #v(0.4em)
  Thomas Debaty #h(0.6em)·#h(0.6em) 07 December 2026 #h(0.6em)·#h(0.6em) Full report: #link("https://github.com/Ath0ms38/exoplanet-chaser/blob/main/reports/paper_TIC388560514/paper.pdf")[github.com/Ath0ms38/exoplanet-chaser]
]

#block(inset: (x: 1.2cm))[#text(size: 9pt)[*Abstract.* We search the TESS data of the 362 new Gaia DR4 transit candidates (Binnenfeld et al. 2026) and recover the transit of TIC 388560514 (Gaia DR4 2008099972007162368, Gaia-TROI-00943), which is not a TOI or CTOI and is not discussed by Binnenfeld et al. TESS shows 23 transits of this G = 14.0, 5406 K dwarf, with P = 2.7555244 ± 0.0000039 d from Gaia and TESS combined. The transit fit gives R#sub[p] = 1.04 ± 0.05 R#sub[J], and the signal passes all light-curve and pixel-level vetting tests. The Gaia epoch photometry places the transit on the target, 1.35 ± 0.10 times deeper than in TESS. The mass is unconstrained.]]

= Data and selection
We use the Gaia DR4 transit table (`vari_planetary_transit`), astrophysical parameters (GSP-Phot, FLAME), epoch photometry and RVS epochs, and the TESS light curves (SPOC, TESS-SPOC, QLP) and TESScut pixel data available at MAST. The selection, starting from the 362 new candidates of Binnenfeld et al. (2026), is summarised in @funnel.

#figure(block(breakable: false)[#text(size: 8.5pt)[#table(columns: 3, align: (left, right, left), stroke: none,
  table.hline(stroke: 0.8pt), [*Criterion*], [*N*], [*Rejected*], table.hline(stroke: 0.5pt),
  [Gaia DR4 transit signals], [1007], [],
  [Not a known planet or candidate], [448], [559 known],
  [Not rejected by Binnenfeld et al.], [362], [86 rejected],
  [TESS light curve available], [258], [102 no light curve, 2 unreadable],
  [TESS signal at $P_G$, $P_G slash 2$ or $2 P_G$], [78], [145 absent, 35 inconclusive],
  [Signal at $P_G$], [33], [38 at $2 P_G$, 7 at $P_G slash 2$],
  [No odd/even difference, no secondary eclipse], [30], [3],
  [Not retained by the independent analysis], [7], [18 retained, 5 at $3 P_G$ or $P_G slash 3$],
  [Passes all vetting tests], [2], [5 (Table 2)],
  [Not discussed by Binnenfeld et al.], [1], [1],
  table.hline(stroke: 0.8pt))]], caption: [Selection of the candidate. $P_G$: Gaia period.], kind: table) <funnel>

TESS light curves are detrended with a biweight filter (`wotan`) and searched with box least squares at $P_G$, $P_G slash 2$ and $2 P_G$; a signal is retained if SNR ≥ 10. An independent analysis of the same sample (#link("https://github.com/shikharsehgal1/tess-gaia-dr4-candidates")[github.com/shikharsehgal1/tess-gaia-dr4-candidates]) retained 22 stars; the 7 it examined but did not retain were vetted in full (@seven). TIC 388560514 was not processed there: that analysis requires more than five points per transit, and within the Gaia duration of 2.24 h the 30-min TESS data contain at most 5 points.

#figure(block(breakable: false)[#text(size: 8pt)[#table(columns: 8, align: (left, right, right, right, right, left, left, right), stroke: none,
  table.hline(stroke: 0.8pt), [*TIC*], [*P (d)*], [*SNR*], [*R#sub[p] (R#sub[J])*], [*b*], [*failed*], [*PSF*], [*RV s/ε*], table.hline(stroke: 0.5pt),
  [287941186], [1.435], [17], [1.56], [0.34], [centroid, secondary eclipse], [inconclusive], [2.1],
  [48068132], [1.999], [104], [1.37], [0.21], [–], [pass], [1.1],
  [388560514], [2.756], [20], [1.04], [0.32], [–], [pass], [3.5],
  [379582440], [2.756], [14], [2.46], [1.01], [LEO false alarm], [pass], [1.5],
  [466131082], [3.001], [60], [1.12], [0.40], [centroid, secondary eclipse], [pass], [3.7],
  [381019928], [3.030], [83], [2.59], [0.14], [LEO false positive, too large, secondary eclipse], [inconclusive], [3.8],
  [78685651], [9.694], [42], [2.60], [0.69], [LEO false positive, too large], [pass], [2.0],
  table.hline(stroke: 0.8pt))]], caption: [Vetting of the 7 remaining stars. SNR: TESS search at the Gaia period. PSF: PSF localisation. RV s/ε: Gaia RV scatter over mean error.], kind: table) <seven>

Only TIC 48068132 and TIC 388560514 pass all tests. TIC 48068132 is discussed in Binnenfeld et al. (2026). TIC 388560514 is not.

= TIC 388560514
#figure(block(breakable: false)[#text(size: 8.5pt)[#table(columns: 3, align: (left, left, left), stroke: none,
  table.hline(stroke: 0.8pt), [*Parameter*], [*Value*], [*Source*], table.hline(stroke: 0.5pt),
  [_Star_], [], [],
  [RA, Dec (J2017.5)], [340.190860°, 58.105029°], [gaia\_source],
  [G, BP − RP], [14.001, 1.169], [gaia\_source],
  [T], [13.386], [TIC],
  [parallax], [1.994 mas (502 pc)], [gaia\_source],
  [RUWE], [1.015], [gaia\_source],
  [T#sub[eff], log g, [M/H]], [5406 K, 4.47, 0.43], [ap\_xp (GSP-Phot)],
  [R#sub[★], M#sub[★]], [0.944 R#sub[☉], 0.978 M#sub[☉]], [ap\_xp (FLAME)],
  [ρ#sub[★] (g cm#super[−3])], [1.64], [FLAME],
  [_Gaia DR4 transit signal_], [], [],
  [P (d)], [2.755580], [vari\_planetary\_transit],
  [depth], [20.1 mmag (1.83%)], [vari\_planetary\_transit],
  [duration (h)], [2.24], [vari\_planetary\_transit],
  [in-transit measurements], [17], [vari\_planetary\_transit],
  [_TESS transit fit_], [], [],
  [P (d)], [2.755534 ± 0.000041], [],
  [T#sub[0] (BJD#sub[TDB])], [2458741.6670 ± 0.0021], [],
  [R#sub[p]/R#sub[★]], [0.1129 ± 0.0046], [],
  [b], [0.32 (+0.27/−0.22)], [],
  [a/R#sub[★]], [8.77 (+0.64/−1.13)], [],
  [i (°)], [87.97 (+1.42/−2.32)], [],
  [T#sub[14] (h)], [2.55 (+0.14/−0.12)], [],
  [ρ#sub[★] (g cm#super[−3])], [1.68 (+0.39/−0.57)], [],
  [_Joint Gaia + TESS ephemeris_], [], [],
  [P (d)], [2.7555244 ± 0.0000039], [],
  [T#sub[0] (BJD#sub[TDB])], [2458782.99998 ± 0.00142], [],
  [_Derived_], [], [],
  [R#sub[p] (R#sub[J]), TESS depth], [1.036 ± 0.046], [],
  [R#sub[p] (R#sub[J]), Gaia G depth], [1.20 ± 0.07], [],
  [a (au)], [0.0384 (+0.0029/−0.0049)], [],
  [T#sub[eq] (K), A = 0.3], [1181 (+84/−41)], [],
  table.hline(stroke: 0.8pt))]], caption: [Parameters of TIC 388560514 (Gaia-TROI-00943). Fitted values: medians with 16th–84th percentiles.], kind: table) <params>

== TESS detection and vetting
TESS observed the star in sectors 16, 17, 24 (2019–2020) in 30-min full-frame images; only QLP light curves exist, and the star is off the science area in sectors 57 and 77. The box search recovers P = 2.755539 d with SNR = 24.5 over 23 transits, and TLS without Gaia input finds the same period (SDE = 46.1; @fold). The transit is fitted with `batman` and `emcee` (@params). It passes all light-curve and pixel tests; TRICERATOPS gives FPP = 0.093 and NFPP = 0.0032, above the validation limits (@vettab).

#figure(image("tess_fold.png", width: 72%), caption: [TESS QLP light curve of TIC 388560514 folded on the TESS period.]) <fold>

#figure(block(breakable: false)[#text(size: 8.5pt)[#table(columns: 4, align: (left, left, left, left), stroke: none,
  table.hline(stroke: 0.8pt), [*Test*], [*Value*], [*Pass if*], [*Result*], table.hline(stroke: 0.5pt),
  [odd/even depth], [0.08 σ], [< 3 σ], [pass],
  [secondary eclipse, phase 0.5], [203 ± 550 ppm (0.37 σ)], [< 3 σ], [pass],
  [secondary eclipse, all phases], [2.8], [< 20], [pass],
  [(ingress + egress) / T#sub[14]], [0.34], [< 0.9], [pass],
  [LEO-Vetter false alarm], [], [default], [pass],
  [LEO-Vetter false positive], [], [default], [pass],
  [centroid offset], [5.5″, 0.9 σ (24 transits)], [≤ 3″ or ≤ 3 σ], [pass],
  [PSF localisation], [target best of 55, Δχ² = 9.8], [no neighbour better by Δχ² ≥ 25], [pass],
  [ρ#sub[★] transit vs FLAME], [0.09 σ], [< 3 σ], [pass],
  [R#sub[p] lower bound], [0.99 R#sub[J]], [< 2 R#sub[J]], [pass],
  [P#sub[TESS] / P#sub[Gaia]], [0.99998], [1 ± 0.001], [pass],
  [TRICERATOPS FPP], [0.093 ± 0.009], [< 0.015], [not validated],
  [TRICERATOPS NFPP], [0.0032 ± 0.0002], [< 0.001], [not validated],
  table.hline(stroke: 0.8pt))]], caption: [Vetting of TIC 388560514. Methods and TRICERATOPS settings are given in the full report.], kind: table) <vettab>

== Gaia epoch photometry
With the TESS transit shape fixed and band-specific limb darkening, the depth in each Gaia band is fitted as a multiple $kappa$ of the TESS depth. The transit is detected in G on the target itself (Δχ² = 310, 6 in-transit epochs, $kappa_G$ = 1.36 ± 0.08); BP and RP are noisier and agree with each other (@gaia). A joint fit of Gaia and TESS gives P = 2.7555244 ± 0.0000039 d; transits from 2026-12-12 to 2027-06-28 are predicted to ±6.8–7.2 min.

#figure(image("../gaia_epochs_TIC388560514.png", width: 80%), caption: [Gaia DR4 epoch photometry (G, BP, RP) and TESS data folded on the joint ephemeris. k in the panel titles is $kappa$. Open circles: epochs with acquisition flag bit 4096.], placement: auto) <gaia>

== Transit depth, radial velocities and catalogues
The G transit is 1.35 ± 0.10 times deeper than the TESS transit. Gaia DR4 sources within 21″ contribute 38% of the target's G flux and QLP does not measure this contamination; an additional TESS dilution of 26% ± 6% would give R#sub[p] = 1.20 ± 0.07 R#sub[J]. A pixel-level PSF model does not settle the difference.

The Gaia RVS scatter (3.5 times the mean error over 24 epochs) is matched or exceeded by 20 of 55 confirmed planet hosts with similar errors, so it does not constrain the mass.

The star is not a TOI or CTOI, has no SIMBAD entry, no Gaia DR4 eclipsing-binary or non-single-star solution, and is not flagged in the TESS eclipsing-binary, ZTF, ASAS-SN, ATLAS or Gaia DR3 variability catalogues searched. It is not in the TESS Candidate Target List; at T = 13.39 it lies within the QLP faint-star search of sectors 1–26 (Kunimoto et al. 2022), which did not report it.

= Results
- Gaia and TESS see the same transit: P = 2.7555244 ± 0.0000039 d, T#sub[14] = 2.55 (+0.14/−0.12) h.
- The transit is flat-bottomed, with no odd/even difference and no secondary eclipse; the stellar density agrees with FLAME.
- The TESS signal is centred on the target, and Gaia detects the transit on the target with consistent BP and RP depths.
- R#sub[p] = 1.04 ± 0.05 R#sub[J] (TESS) or 1.20 ± 0.07 R#sub[J] (Gaia depth), T#sub[eq] ≈ 1181 K.
- Unresolved: the mass (a brown dwarf or low-mass star of similar radius is not excluded), the Gaia/TESS depth difference, contamination in a crowded field, and NFPP above the validation limit. No follow-up observations exist.

#heading(numbering: none)[References]
#text(size: 8.5pt)[
- Binnenfeld A. et al. 2026, A&A, doi:10.1051/0004-6361/202662746, arXiv:2612.03385
- Giacalone S. et al. 2021, AJ 161, 24
- Hippke M. & Heller R. 2019, A&A 623, A39; Hippke M. et al. 2019, AJ 158, 143
- Huang C. X. et al. 2020, RNAAS 4, 204
- Kunimoto M. et al. 2022, ApJS 259, 33
- Kunimoto M. et al. 2025, AJ 170, 280
]
