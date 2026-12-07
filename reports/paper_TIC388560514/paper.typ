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
  Thomas Debaty #h(0.6em)·#h(0.6em) #link("https://github.com/Ath0ms38/exoplanet-chaser")[github.com/Ath0ms38/exoplanet-chaser] #h(0.6em)·#h(0.6em) 07 December 2026
]

#block(inset: (x: 1.2cm))[#text(size: 9pt)[*Abstract.* We search the TESS data of the 362 new Gaia DR4 transit candidates (Binnenfeld et al. 2026) and recover the transit of TIC 388560514 (Gaia DR4 2008099972007162368, Gaia-TROI-00943), which is not a TOI or CTOI and is not discussed by Binnenfeld et al. TESS shows 23 transits of this G = 14.0, 5406 K dwarf, with P = 2.7555244 ± 0.0000039 d from Gaia and TESS combined. The transit fit gives R#sub[p] = 1.04 ± 0.05 R#sub[J], and the signal passes all light-curve and pixel-level vetting tests. The Gaia epoch photometry places the transit on the target, 1.35 ± 0.10 times deeper than in TESS. The mass is unconstrained.]]


= Data
*Gaia DR4* (ESA archive): `vari_planetary_transit` (period, epoch, depth, duration), `gaia_source`, `ap_xp` (GSP-Phot, FLAME), `all_source_rvs`, `gaia_exoplanet_candidates`, and the epoch photometry of the target (bulk-download files). Gaia times are barycentric TCB days from JD 2455197.5, converted with `astropy.time`: $t_"BJD,TDB" = "TDB"(2455197.5 + t_"Gaia")$.

*TESS* (MAST): SPOC, TESS-SPOC and QLP light curves, and TESScut pixel cut-outs (Brasseur et al. 2019). Gaia sources are matched to the TIC through their Gaia DR2 identifier, or by position after propagating the DR4 position to J2000.

= Candidate selection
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

== The sample
The list of new candidates is reconstructed from the tables of Binnenfeld et al. (2026). Of the 1007 transit signals, 559 are known planets or previously reported candidates and 86 are rejected in the paper, which leaves 362. Gaia depths are converted from mmag with $delta_G = 1 - 10^(-0.4 Delta m slash 1000)$.

== TESS search at the Gaia period <triage>
For each star, all TESS light curves are stitched, each sector is detrended with a biweight filter (`wotan`, Hippke et al. 2019; window 0.5 d) and binned to 10 min, with noise $sigma = 1.4826 dot "median"(|f - "median"(f)|)$. Box least squares (`astropy`) runs within ±0.3 % of $P_G$, $P_G slash 2$ and $2 P_G$, for durations of 0.6, 1 and 1.5 times the Gaia duration $D$, with free phase. The best $"SNR" = delta slash sigma_delta$ is compared with the value the Gaia depth predicts,
$ "SNR"_"exp" = delta_G / sigma sqrt(N_"bin" D / P_G). $
A signal is classed as detected if SNR ≥ 10, absent if SNR < 7 while SNR#sub[exp] ≥ 20, and inconclusive otherwise. For detected signals, odd and even depths are compared and a secondary eclipse is searched for at all phases.

78 stars show a signal. A signal at $2 P_G$ (38 stars) indicates a binary with unequal eclipses folded together in Gaia, or a Gaia half-period alias; these are not pursued. Of the 33 at $P_G$, 30 show no odd/even difference and no secondary eclipse.

== Comparison with an independent analysis <sel>
An independent analysis of the same sample (#link("https://github.com/shikharsehgal1/tess-gaia-dr4-candidates")[github.com/shikharsehgal1/tess-gaia-dr4-candidates]) examined 285 stars and retained 22, 7 of which are to be published; all 7 show a TESS signal in Sect. 2.2. Of the 30 stars, 18 are retained there and 5 are assigned a period of $3 P_G$ or $P_G slash 3$; these are not considered further. The remaining 7 were examined there but not retained, and are vetted below.

TIC 388560514 is among them. That analysis requires more than five points per transit; within the Gaia duration of 2.24 h the 30-min TESS data contain at most 5 points, so the star was not processed.

== Vetting <tests>
*Detection.* Biweight detrending per sector (window $max(0.5 "d", 3 D)$, transits masked in a second pass). Box search within ±2 % of $k P_G$, $k in {1 slash 3, 1 slash 2, 1, 2, 3}$, with $delta = tilde(f)_"out" - macron(f)_"in"$ and $sigma_delta = sigma_"out" slash sqrt(n_"in")$; a detection needs SNR ≥ 7.1 over ≥ 2 transits. An independent Transit Least Squares search (Hippke & Heller 2019) replaces the period if it finds a stronger unrelated one (SDE ≥ 9).

*Odd/even.* $Delta_s = delta_"odd" - delta_"even"$ per sector, weighted mean with weights $sigma_s^(-2)$, error inflated by $sqrt(chi^2_"red")$; fail above 3 σ.

*Secondary eclipse.* Box at phase 0.5 (fail above 3 σ) and a scan of all phases: $"median"("SNR"_k) sqrt(m) slash 1.2533 slash s$ over $m ≥ 3$ orbits, $s$ being the same statistic at 60 random phases; fail above 20 (calibrated on known planets and false positives).

*Shape.* Trapezoid fit (`scipy`): fail if ingress + egress > 0.9 T#sub[14]. LEO-Vetter flux tests (Kunimoto et al. 2025) with default thresholds.

*Pixels* (TESScut). Difference image $Delta I = I_"out" - I_"in"$ per transit (in: $|Delta t| < D slash 2$; out: $0.75 D < |Delta t| < 1.5 D$). Centroid test: flux-weighted centroid of $Delta I$ as a sky offset from the Gaia position; fail if > 3″ and > 3 σ. PSF test: the stacked $Delta I$ is fitted with a Gaussian PSF on the target and, in turn, on every Gaia DR4 neighbour within 63″ bright enough to cause the dip ($Delta G ≤ min(7.5, -2.5 log_10 delta + 0.5)$); fail if a neighbour fits better by $Delta chi^2 ≥ 25$, inconclusive if target and neighbour cannot be separated.

*Transit fit.* `batman` (Kreidberg 2015) sampled with `emcee` (Foreman-Mackey et al. 2013; 32 walkers, 3000 steps, 1000 burn-in), quadratic limb darkening as $(q_1, q_2)$ (Kipping 2013), supersampled over the exposure. Free: $T_0, P, k = R_p slash R_star, b, log_10 rho_star, q_1, q_2$, uniform priors, Gaussian likelihood; medians with 16th–84th percentiles. Then
$ a / R_star = ((G rho_star P^2) / (3 pi))^(1 slash 3), quad T_14 = P / pi arcsin(sqrt((1+k)^2 - b^2) / (a slash R_star sin i)), quad T_"eq" = T_"eff" sqrt(R_star / (2a)) (1 - A)^(1 slash 4), $
with $A = 0.3$ and $R_star$, $M_star$ from FLAME. Fail if $rho_star$ differs from $M_star slash R_star^3$ by > 3 σ, or if the lower bound of $R_p$ exceeds 2 R#sub[J].

*Gaia radial velocities.* Excess scatter $s_"ex" = sqrt(s^2 - epsilon^2)$ from the robust scatter $s$ and mean error $epsilon$ of `all_source_rvs`. A companion of mass $M_2$ gives $K = (2 pi G slash P)^(1 slash 3) M_2 slash (M_1 + M_2)^(2 slash 3)$ and a scatter of about $K slash sqrt(2)$ at random phases.

#figure(block(breakable: false)[#text(size: 8pt)[#table(columns: 8, align: (left, right, right, right, right, left, left, right), stroke: none,
  table.hline(stroke: 0.8pt), [*TIC*], [*P (d)*], [*SNR*], [*R#sub[p] (R#sub[J])*], [*b*], [*failed*], [*PSF*], [*RV s/ε*], table.hline(stroke: 0.5pt),
  [287941186], [1.435], [17], [1.56], [0.34], [centroid, secondary eclipse], [inconclusive], [2.1],
  [48068132], [1.999], [104], [1.37], [0.21], [–], [pass], [1.1],
  [388560514], [2.756], [20], [1.04], [0.32], [–], [pass], [3.5],
  [379582440], [2.756], [14], [2.46], [1.01], [LEO false alarm], [pass], [1.5],
  [466131082], [3.001], [60], [1.12], [0.40], [centroid, secondary eclipse], [pass], [3.7],
  [381019928], [3.030], [83], [2.59], [0.14], [LEO false positive, too large, secondary eclipse], [inconclusive], [3.8],
  [78685651], [9.694], [42], [2.60], [0.69], [LEO false positive, too large], [pass], [2.0],
  table.hline(stroke: 0.8pt))]], caption: [Vetting of the 7 remaining stars. SNR: search of Sect. 2.2. PSF: PSF test. RV s/ε: Gaia RV scatter over mean error.], kind: table) <seven>

A centroid offset or a secondary eclipse indicates an eclipsing binary on or near the target; "too large" means R#sub[p] > 2 R#sub[J]. Only TIC 48068132 and TIC 388560514 pass all tests. TIC 48068132 is discussed in Binnenfeld et al. (2026). TIC 388560514 is not.

= TIC 388560514 <target>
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

== Star and TESS coverage
TIC 388560514 is a G = 14.0, T#sub[eff] = 5406 K dwarf at 502 pc (@params). TESS observed it in sectors 16, 17, 24 (2019–2020) in 30-min full-frame images; only QLP light curves exist. In sectors 57 and 77 the star falls on CCD columns 2096 and 2102, outside the science area (columns ≤ 2092).

== Detection and vetting
The box search recovers P = 2.755539 d with SNR = 24.5 over 23 transits; TLS without Gaia input finds P = 2.755457 d (SDE = 46.1) (@fold). The fitted stellar density agrees with FLAME (@params). The signal passes all light-curve and pixel tests; TRICERATOPS gives FPP = 0.093 and NFPP = 0.0032, above the validation limits (@vettab).

#figure(image("tess_fold.png", width: 80%), caption: [TESS QLP light curve of TIC 388560514 folded on the TESS period.]) <fold>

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
  table.hline(stroke: 0.8pt))]], caption: [Vetting of TIC 388560514; methods in Sect. 2.4. TRICERATOPS (Giacalone et al. 2021): Gaia DR4 neighbours missing from the TIC added at their positions ($T$ from $G$ and $G_"BP" - G_"RP"$, Stassun et al. 2019), 30-min exposure, mean ± standard deviation of 5 runs; FPP = $1 - (P_"TP" + P_"PTP" + P_"DTP")$, NFPP = $P_"NTP" + P_"NEB" + P_"NEBx2P"$. Most probable scenarios: TP 70.0%, PTP 17.9%, PEB 4.0%, DTP 2.9%.], kind: table) <vettab>

== Gaia epoch photometry
With the TESS shape ($k$, $a slash R_star$, $b$) fixed, each band $X$ is modelled as
$ F_X (t) = F_0 [1 - kappa_X (1 - m_X (t))], $
$m_X$ being the `batman` model with Claret limb darkening for band $X$ (VizieR VI/154 for Gaia, J/A+A/600/A30 for TESS). $F_0$ and $kappa_X$ come from linear least squares ($kappa_X = 1$: TESS depth), errors scaled by $sqrt(chi^2_"red")$. Period and epoch come from a joint χ² grid over all bands; a transit $n$ cycles away has uncertainty $sqrt(sigma_(T_0)^2 + n^2 sigma_P^2 + 2 n "cov"(P, T_0))$.

The transit is detected in G (Δχ² = 310, 6 in-transit epochs; @bandtab, @gaia). BP and RP are noisier and agree with each other (−0.1 σ). A secondary minimum of the ephemeris grid (Δχ² = 17.2) is caused by 2 G epochs with acquisition flag bit 4096 and disappears without them. Transits from 2026-12-12 to 2027-06-28 are predicted to ±6.8–7.2 min.

#figure(block(breakable: false)[#text(size: 8.5pt)[#table(columns: 5, align: (left, right, right, right, right,), stroke: none,
  table.hline(stroke: 0.8pt), [*Band*], [*N#sub[in]*], [*Δχ²*], [*$kappa$*], [*error scale*], table.hline(stroke: 0.5pt),
  [G], [6], [310.2], [1.36 ± 0.08], [2.98],
  [BP], [6], [17.2], [1.57 ± 0.38], [3.60],
  [RP], [6], [5.2], [1.66 ± 0.73], [9.08],
  [TESS], [112], [430.8], [1.01 ± 0.05], [1.06],
  table.hline(stroke: 0.8pt))]], caption: [Gaia epoch photometry fitted with the TESS transit shape. N#sub[in]: epochs within $T_14 slash 2$ of the joint ephemeris; Δχ²: transit model versus constant flux; error scale: factor applied to the formal errors.], kind: table) <bandtab>

#figure(image("../gaia_epochs_TIC388560514.png", width: 88%), caption: [Gaia DR4 epoch photometry (G, BP, RP) and TESS data folded on the joint ephemeris. k in the panel titles is $kappa$. Open circles: epochs with acquisition flag bit 4096.], placement: auto) <gaia>

== Gaia and TESS transit depths
After correction for limb darkening and the 30-min exposure, the G transit is 1.35 ± 0.10 times deeper than the TESS transit (1.37 ± 0.09 without the flagged epochs). An additional TESS dilution of 26% ± 6% would account for the difference and give R#sub[p] = 1.20 ± 0.07 R#sub[J].

Gaia DR4 sources within 21″ contribute 38% of the target's G flux, mainly a star at 9.6″ (ΔG = 2.36, 11%) and a star at 20.2″ (ΔG = 1.53, 24%). QLP does not measure this contamination (Huang et al. 2020). The QLP depth increases with aperture size, and a PSF model of the pixels gives 1.35%–1.85% depending on the PSF width (@depthfig). The discrepancy remains unresolved.

#figure(image("depth_comparison.png", width: 88%), caption: [Central TESS transit depth (|Δt| < 0.3 T#sub[14]) of TIC 388560514. Blue: QLP light curves. Orange: PSF model of the TESScut images including all Gaia DR4 stars down to ΔT = 7 (1239–1376 per sector), neighbour fluxes grouped or free, PSF width −0.15, 0 and +0.15 px from the fitted value; the same model gives 1.80%–1.86% for HAT-P-25 (SPOC: 1.82%). Grey band: depth expected from the Gaia G depth, 1.88% ± 0.20%. Large versus small QLP aperture: 1.0–1.8 σ (errors taken as independent).]) <depthfig>

== Gaia radial velocities
The 24 RVS epochs have a robust scatter of 33.7 km s#super[−1] for a mean error of 9.6 km s#super[−1]. Attributed to the companion, the excess would imply about 384 M#sub[J]. However, 20 of 55 confirmed planet hosts of Binnenfeld et al. with similar errors (±25 %) show a ratio at least as large, so the test does not discriminate between planetary and stellar companions at this magnitude.

== Catalogue cross-checks
Apart from the Gaia DR4 transit classification, no catalogue in @cattab reports a signal on the target. ATLAS lists the 9.6″ neighbour as a variable of class "dubious". The TIC gives no TESS priority (the star is not in the Candidate Target List) and no contamination ratio. At T = 13.39 the star lies within the QLP faint-star search of sectors 1–26 (T < 13.5; Kunimoto et al. 2022), which did not report it.

#figure(block(breakable: false)[#text(size: 8pt)[#table(columns: 3, align: (left, left, left), stroke: none,
  table.hline(stroke: 0.8pt), [*Catalogue*], [*Search*], [*Result*], table.hline(stroke: 0.5pt),
  [exoplanet.eu], [TIC ID or 21″], [not found],
  [Gaia DR4 known\_system], [source ID], [not found],
  [ExoFOP TOI and CTOI lists (2026-12-06)], [10′], [none],
  [ExoFOP target page], [TIC ID], [no follow-up data],
  [SIMBAD], [5″, 60″], [not found within 5″; 2 other objects within 60″, nearest at 47″],
  [Gaia DR4 vari\_eclipsing\_binary], [source ID], [not found],
  [Gaia DR4 nss\_two\_body\_orbit], [source ID], [not found],
  [Gaia DR4 vari\_classifier\_result], [source ID], [class "EP" (p = 0.95)],
  [TESS Ten Thousand Catalog: eclipsing binaries (Kostov+ 2025)], [30″], [not found],
  [TESS eclipsing binaries, sectors 1-26 (Prsa+ 2022)], [30″], [not found],
  [TESS ellipsoidal binary candidates (Green+ 2023)], [30″], [score 0.00],
  [TEQUILA variables in TESS images (Ogunwale+ 2025)], [30″], [not found],
  [ZTF periodic variable stars (Chen+ 2020)], [30″], [not found],
  [ASAS-SN variable stars (Jayasinghe+ 2018-2020)], [30″], [not found],
  [ATLAS variable stars (Heinze+ 2018)], [30″], [neighbour at 9.6″, class "dubious"],
  [Gaia DR3 variability (Gaia Collaboration 2022)], [30″], [not found],
  [Gaia DR3 cross-match with known variables (Gavras+ 2023)], [30″], [not found],
  [AAVSO VSX], [30″], [not found],
  table.hline(stroke: 0.8pt))]], caption: [Catalogues searched for TIC 388560514.], kind: table) <cattab>

= Results
- Gaia and TESS see the same transit: P = 2.7555244 ± 0.0000039 d, T#sub[14] = 2.55 (+0.14/−0.12) h.
- The transit is flat-bottomed, with no odd/even difference and no secondary eclipse; the stellar density agrees with FLAME.
- The TESS signal is centred on the target, and Gaia detects the transit on the target with consistent BP and RP depths.
- R#sub[p] = 1.04 ± 0.05 R#sub[J] (TESS) or 1.20 ± 0.07 R#sub[J] (Gaia depth), T#sub[eq] ≈ 1181 K.
- Unresolved: the mass (a brown dwarf or low-mass star of similar radius is not excluded), the Gaia/TESS depth difference, contamination in a crowded field, and NFPP above the validation limit. No follow-up observations exist.

#heading(numbering: none)[Software]
numpy 2.5.5, scipy 1.18.1, astropy 8.0.3, astroquery 0.4.12, wotan 2.1.1, transitleastsquares 2.3.0, batman-package 2.5.3, emcee 3.1.6, triceratops 1.1.0, leo-vetter 1.2.0, duckdb 2.0.1, pyarrow 26.0.1, matplotlib 3.11.2, typst 0.15.2.

#heading(numbering: none)[References]
#text(size: 8.5pt)[
- Binnenfeld A. et al. 2026, A&A, doi:10.1051/0004-6361/202662746, arXiv:2612.03385
- Brasseur C. E. et al. 2019, ASCL:1905.007 (Astrocut)
- Claret A. 2017, A&A 600, A30; Claret A. 2019, VizieR VI/154
- Foreman-Mackey D. et al. 2013, PASP 125, 306
- Giacalone S. et al. 2021, AJ 161, 24
- Green M. J. et al. 2023, MNRAS 522, 29
- Hippke M. & Heller R. 2019, A&A 623, A39; Hippke M. et al. 2019, AJ 158, 143
- Huang C. X. et al. 2020, RNAAS 4, 204
- Kipping D. 2013, MNRAS 435, 2152
- Kreidberg L. 2015, PASP 127, 1161
- Kunimoto M. et al. 2022, ApJS 259, 33
- Kunimoto M. et al. 2025, AJ 170, 280
- Stassun K. G. et al. 2019, AJ 158, 138
]

