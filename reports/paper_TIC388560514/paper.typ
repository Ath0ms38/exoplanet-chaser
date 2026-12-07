#set document(title: "TIC 388560514: a Gaia DR4 transiting giant-planet candidate recovered in TESS", author: "Ath0ms38")
#set page(paper: "a4", margin: (x: 2.1cm, y: 2.3cm), numbering: "1",
  header: context if counter(page).get().first() > 1 [#set text(8pt, fill: rgb("#666666")); TIC 388560514 (Gaia-TROI-00943)])
#set text(font: "New Computer Modern", size: 10pt, lang: "en")
#set par(justify: true, leading: 0.6em, spacing: 0.9em)
#set heading(numbering: "1.1")
#show heading.where(level: 1): set text(size: 12pt)
#show heading.where(level: 2): set text(size: 10.5pt)
#set math.equation(numbering: "(1)")
#show figure.caption: set text(size: 8.5pt)
#show link: set text(fill: rgb("#257de0"))
#set table(inset: (x: 5pt, y: 3pt))

#align(center)[
  #text(size: 15pt, weight: "bold")[TIC 388560514: a Gaia DR4 transiting giant-planet candidate recovered in TESS]
  #v(0.4em)
  Ath0ms38 #h(0.6em)·#h(0.6em) #link("https://github.com/Ath0ms38/exoplanet-chaser")[github.com/Ath0ms38/exoplanet-chaser] #h(0.6em)·#h(0.6em) 07 December 2026
]

#block(inset: (x: 1.2cm))[#text(size: 9pt)[*Abstract.* We checked the 362 new Gaia DR4 transit candidates (Binnenfeld et al. 2026) against TESS and narrowed them down to one star not yet studied: TIC 388560514 (Gaia DR4 2008099972007162368, Gaia-TROI-00943). TESS shows 23 transits of this G = 14.0, 5406 K dwarf, with P = 2.7555244 ± 0.0000039 d from Gaia and TESS combined. The transit fit gives R#sub[p] = 1.04 ± 0.05 R#sub[J], and the signal passes every vetting test we ran. The Gaia epoch photometry shows the transit on the star itself, 1.35 ± 0.10 times deeper than in TESS. The mass is not measured.]]


= Data
*Gaia DR4* (ESA archive): `vari_planetary_transit` (period, epoch, depth, duration), `gaia_source`, `ap_xp` (GSP-Phot, FLAME), `all_source_rvs`, `gaia_exoplanet_candidates`, and the epoch photometry of the target (bulk-download files). Gaia times are barycentric TCB days from JD 2455197.5, converted with `astropy.time`: $t_"BJD,TDB" = "TDB"(2455197.5 + t_"Gaia")$.

*TESS* (MAST): SPOC, TESS-SPOC and QLP light curves, and TESScut pixel cut-outs (Brasseur et al. 2019). Gaia sources are matched to the TIC through their Gaia DR2 identifier, or by position after propagating the DR4 position to J2000.

= From 1007 Gaia signals to one star
#block(breakable: false)[#text(size: 8.5pt)[#table(columns: 3, align: (left, right, left), stroke: none,
  table.hline(stroke: 0.8pt), [*Step*], [*Kept*], [*Removed*], table.hline(stroke: 0.5pt),
  [Gaia DR4 `vari_planetary_transit`], [1007], [],
  [not a known planet or candidate], [448], [559 known],
  [not rejected by Binnenfeld et al.], [362], [86 rejected],
  [TESS light curve available], [258], [102 without TESS light curve, 2 unreadable],
  [TESS dip at $P_G$, $P_G slash 2$ or $2 P_G$], [78], [145 absent, 35 inconclusive],
  [dip at $P_G$ itself], [33], [38 at $2 P_G$, 7 at $P_G slash 2$],
  [no odd/even difference, no secondary], [30], [3 with odd/even difference or secondary],
  [not already kept by the other analysis], [7], [18 in its final list, 5 at another period there],
  [passes every vetting test], [2], [5 failed a test (Sect. 2.4)],
  [not already shown by Binnenfeld et al.], [1], [1 shown as example there],
  table.hline(stroke: 0.8pt))]]

== The sample
The list of new candidates is not an archive column; we rebuilt it from the paper's tables. Of the 1007 transit signals, 559 are known planets or previously reported candidates and 86 are rejected in the paper, which leaves 362, as in the paper. Gaia depths are converted from mmag with $delta_G = 1 - 10^(-0.4 Delta m slash 1000)$.

== Quick TESS search <triage>
For each star, all TESS light curves are stitched, each sector is detrended with a biweight filter (`wotan`, Hippke et al. 2019; window 0.5 d) and binned to 10 min, with noise $sigma = 1.4826 dot "median"(|f - "median"(f)|)$. Box least squares (`astropy`) runs within ±0.3 % of $P_G$, $P_G slash 2$ and $2 P_G$, for durations of 0.6, 1 and 1.5 times the Gaia duration $D$, with the phase free. The best $"SNR" = delta slash sigma_delta$ is compared with the value the Gaia depth predicts,
$ "SNR"_"exp" = delta_G / sigma sqrt(N_"bin" D / P_G). $
A dip is *seen* if SNR ≥ 10 and *absent* if SNR < 7 although SNR#sub[exp] ≥ 20; anything else is inconclusive. For the seen dips we compare the odd and even depths and search for a secondary eclipse at all phases.

78 stars show a dip. Of the 38 at $2 P_G$, most are eclipsing binaries whose two eclipses Gaia folded together. We keep the 33 at $P_G$, of which 30 show no odd/even difference and no secondary eclipse.

== Overlap with an independent analysis <sel>
A public analysis of the same sample (#link("https://github.com/shikharsehgal1/tess-gaia-dr4-candidates")[github.com/shikharsehgal1/tess-gaia-dr4-candidates]) examined 285 stars, kept 22 in its final list and is preparing a paper on 7 of them; we see all 7 in TESS. Of our 30 stars, 18 are in its final list and 5 are found there at 3 or 1/3 times the Gaia period; we did not pursue these. The other 7 were examined there but not kept, and go through our full vetting. The rule is in `studies/gaia_transits/compare_community.py` and the other analysis's lists are saved in `data/reference/community_shikharsehgal1_2026-12-06.csv`.

TIC 388560514 is one of them. The other code stopped on it with an error ("attempt to get argmax of an empty sequence"): it keeps a transit only if it holds more than 5 points, and 30-min data hold at most 4 or 5 within this transit. Its paper says one star "could not be processed". We reported this on GitHub (issue \#1).

== Full vetting of the 7 stars <tests>
Each star runs through our pipeline (`src/exohunter/`); thresholds are in Appendix A.

*Detection.* Biweight detrending per sector (window $max(0.5 "d", 3 D)$, transits masked in a second pass). Box search within ±2 % of $k P_G$, $k in {1 slash 3, 1 slash 2, 1, 2, 3}$, with $delta = tilde(f)_"out" - macron(f)_"in"$ and $sigma_delta = sigma_"out" slash sqrt(n_"in")$; a detection needs SNR ≥ 7.1 over ≥ 2 transits. An independent Transit Least Squares search (Hippke & Heller 2019) replaces the period if it finds a stronger unrelated one (SDE ≥ 9).

*Odd/even.* $Delta_s = delta_"odd" - delta_"even"$ per sector, weighted mean with weights $sigma_s^(-2)$, error inflated by $sqrt(chi^2_"red")$; fail above 3 σ.

*Secondary eclipse.* Box at phase 0.5 (fail above 3 σ) and a scan of all phases: $"median"("SNR"_k) sqrt(m) slash 1.2533 slash s$ over $m ≥ 3$ orbits, $s$ being the same statistic at 60 random phases; fail above 20 (calibrated on known planets and false positives).

*Shape.* Trapezoid fit (`scipy`): fail if ingress + egress > 0.9 T#sub[14]. LEO-Vetter flux tests (Kunimoto et al. 2025) with default thresholds.

*Pixels* (TESScut). Difference image $Delta I = I_"out" - I_"in"$ per transit (in: $|Delta t| < D slash 2$; out: $0.75 D < |Delta t| < 1.5 D$). Centroid test: flux-weighted centroid of $Delta I$ as a sky offset from the Gaia position; fail if > 3″ and > 3 σ. PSF test: the stacked $Delta I$ is fitted with a Gaussian PSF on the target and, in turn, on every Gaia DR4 neighbour within 63″ bright enough to cause the dip ($Delta G ≤ min(7.5, -2.5 log_10 delta + 0.5)$); fail if a neighbour fits better by $Delta chi^2 ≥ 25$, inconclusive if target and neighbour cannot be separated.

*Transit fit.* `batman` (Kreidberg 2015) sampled with `emcee` (Foreman-Mackey et al. 2013; 32 walkers, 3000 steps, 1000 burn-in), quadratic limb darkening as $(q_1, q_2)$ (Kipping 2013), supersampled over the exposure. Free: $T_0, P, k = R_p slash R_star, b, log_10 rho_star, q_1, q_2$, uniform priors, Gaussian likelihood; medians with 16th–84th percentiles. Then
$ a / R_star = ((G rho_star P^2) / (3 pi))^(1 slash 3), quad T_14 = P / pi arcsin(sqrt((1+k)^2 - b^2) / (a slash R_star sin i)), quad T_"eq" = T_"eff" sqrt(R_star / (2a)) (1 - A)^(1 slash 4), $
with $A = 0.3$ and $R_star$, $M_star$ from FLAME. Fail if $rho_star$ differs from $M_star slash R_star^3$ by > 3 σ, or if the lower bound of $R_p$ exceeds 2 R#sub[J].

*Gaia radial velocities.* Excess scatter $s_"ex" = sqrt(s^2 - epsilon^2)$ from the robust scatter $s$ and mean error $epsilon$ of `all_source_rvs`. A companion of mass $M_2$ gives $K = (2 pi G slash P)^(1 slash 3) M_2 slash (M_1 + M_2)^(2 slash 3)$ and a scatter of about $K slash sqrt(2)$ at random phases.

#block(breakable: false)[#text(size: 8pt)[#table(columns: 8, align: (left, right, right, right, right, left, left, right), stroke: none,
  table.hline(stroke: 0.8pt), [*TIC*], [*P (d)*], [*SNR*], [*R#sub[p] (R#sub[J])*], [*b*], [*failed*], [*PSF*], [*RV s/ε*], table.hline(stroke: 0.5pt),
  [287941186], [1.435], [17], [1.56], [0.34], [centroid, secondary eclipse], [inconclusive], [2.1],
  [48068132], [1.999], [104], [1.37], [0.21], [–], [pass], [1.1],
  [388560514], [2.756], [20], [1.04], [0.32], [–], [pass], [3.5],
  [379582440], [2.756], [14], [2.46], [1.01], [LEO false alarm], [pass], [1.5],
  [466131082], [3.001], [60], [1.12], [0.40], [centroid, secondary eclipse], [pass], [3.7],
  [381019928], [3.030], [83], [2.59], [0.14], [LEO false positive, too large, secondary eclipse], [inconclusive], [3.8],
  [78685651], [9.694], [42], [2.60], [0.69], [LEO false positive, too large], [pass], [2.0],
  table.hline(stroke: 0.8pt))]]
SNR: quick TESS search. PSF: PSF test. RV s/ε: Gaia velocity scatter over mean error.

A centroid offset or a secondary eclipse points to an eclipsing binary on or near the star; "too large" means R#sub[p] > 2 R#sub[J]. Only TIC 48068132 and TIC 388560514 pass every test. TIC 48068132 is one of the examples in Binnenfeld et al. (2026). TIC 388560514 does not appear in that paper. This leaves TIC 388560514.

= TIC 388560514 = Gaia-TROI-00943
== Star and data
#block(breakable: false)[#text(size: 8.5pt)[#table(columns: 3, align: (left, left, left), stroke: none,
  table.hline(stroke: 0.8pt), [**], [*Value*], [*Source*], table.hline(stroke: 0.5pt),
  [RA, Dec (J2017.5)], [340.190860°, 58.105029°], [gaia\_source],
  [G, BP − RP], [14.001, 1.169], [gaia\_source],
  [parallax], [1.994 mas (502 pc)], [gaia\_source],
  [RUWE], [1.015], [gaia\_source],
  [T#sub[eff], log g, [M/H]], [5406 K, 4.47, 0.43], [ap\_xp (GSP-Phot)],
  [R#sub[★], M#sub[★]], [0.944 R#sub[☉], 0.978 M#sub[☉]], [ap\_xp (FLAME)],
  table.hline(stroke: 0.8pt))]]

Gaia reports P = 2.755580 d, a 2.24 h duration and a 20.1 mmag (1.83%) depth, from 17 in-transit measurements (G, BP and RP together). TESS observed the star in sectors 16, 17, 24 (2019–2020), in 30-min full-frame images only; MAST holds QLP light curves, no SPOC or TESS-SPOC ones. Sectors 57 and 77 also point there, but the star falls on CCD columns 2096 and 2102, beyond the last science column (2092).

== Detection and transit fit
The box search finds P = 2.755539 d with SNR = 24.5 over 23 transits; TLS, without any Gaia input, finds P = 2.755457 d (SDE = 46.1).

#figure(image("tess_fold.png", width: 100%), caption: [TESS QLP light curve of TIC 388560514 folded on the TESS period.]) <fold>

#grid(columns: (1fr, 1.3fr), gutter: 12pt, [#block(breakable: false)[#text(size: 8.5pt)[#table(columns: 2, align: (left, right,), stroke: none,
  table.hline(stroke: 0.8pt), [*Parameter*], [*Value*], table.hline(stroke: 0.5pt),
  [P (d)], [2.755534 ± 0.000041],
  [T#sub[0] (BJD#sub[TDB])], [2458741.6670 ± 0.0021],
  [R#sub[p]/R#sub[★]], [0.1129 ± 0.0046],
  [b], [0.32 (+0.27/−0.22)],
  [a/R#sub[★]], [8.77 (+0.64/−1.13)],
  [i (°)], [87.97 (+1.42/−2.32)],
  [T#sub[14] (h)], [2.55 (+0.14/−0.12)],
  [ρ#sub[★] (g cm#super[−3])], [1.68 (+0.39/−0.57)],
  [R#sub[p] (R#sub[J])], [1.036 ± 0.046],
  [a (au)], [0.0384 (+0.0029/−0.0049)],
  [T#sub[eq] (K)], [1181 (+84/−41)],
  table.hline(stroke: 0.8pt))]]], [#block(breakable: false)[#text(size: 8.5pt)[#table(columns: 3, align: (left, left, left), stroke: none,
  table.hline(stroke: 0.8pt), [*Test*], [*Result*], [*Value*], table.hline(stroke: 0.5pt),
  [odd/even], [pass], [0.08 σ],
  [secondary, phase 0.5], [pass], [203 ± 550 ppm (0.37 σ)],
  [secondary, all phases], [pass], [2.8 (limit 20)],
  [V shape], [pass], [0.34],
  [LEO-Vetter FA / FP], [pass / pass], [],
  [centroid offset], [pass], [5.5″ (0.9 σ, 24 transits)],
  [PSF localisation], [pass], [target best of 55, Δχ² = 9.8],
  [density vs FLAME], [pass], [0.09 σ],
  [R#sub[p] < 2 R#sub[J]], [pass], [lower bound 0.99 R#sub[J]],
  [P#sub[TESS]/P#sub[Gaia]], [pass], [0.99998],
  table.hline(stroke: 0.8pt))]]])

The stellar density from the transit, 1.68 (+0.39/−0.57) g cm#super[−3], matches FLAME (1.64 g cm#super[−3]). TRICERATOPS (Giacalone et al. 2021), with the Gaia DR4 neighbours missing from the TIC added at their positions ($T$ from $G$ and $G_"BP" - G_"RP"$, Stassun et al. 2019) and a 30-min exposure, gives over five runs FPP = $1 - (P_"TP" + P_"PTP" + P_"DTP")$ = 0.093 ± 0.009 and NFPP = $P_"NTP" + P_"NEB" + P_"NEBx2P"$ = 0.0032 ± 0.0002; main scenarios: TP 70.0%, PTP 17.9%, PEB 4.0%, DTP 2.9%. Validation would need FPP < 0.015 and NFPP < 0.001.

== Gaia epoch photometry
With the TESS shape ($k$, $a slash R_star$, $b$) fixed, each band $X$ is modelled as
$ F_X (t) = F_0 [1 - kappa_X (1 - m_X (t))], $
$m_X$ being the `batman` model with Claret limb darkening for band $X$ (VizieR VI/154 for Gaia, J/A+A/600/A30 for TESS). $F_0$ and $kappa_X$ come from linear least squares ($kappa_X = 1$: TESS depth), errors scaled by $sqrt(chi^2_"red")$. Period and epoch come from a joint χ² grid over all bands; a transit $n$ cycles away has uncertainty $sqrt(sigma_(T_0)^2 + n^2 sigma_P^2 + 2 n "cov"(P, T_0))$.

#block(breakable: false)[#text(size: 8.5pt)[#table(columns: 5, align: (left, right, right, right, right,), stroke: none,
  table.hline(stroke: 0.8pt), [*Band*], [*N#sub[in]*], [*Δχ²*], [*$kappa$*], [*error scale*], table.hline(stroke: 0.5pt),
  [G], [6], [310.2], [1.36 ± 0.08], [2.98],
  [BP], [6], [17.2], [1.57 ± 0.38], [3.60],
  [RP], [6], [5.2], [1.66 ± 0.73], [9.08],
  [TESS], [112], [430.8], [1.01 ± 0.05], [1.06],
  table.hline(stroke: 0.8pt))]]
N#sub[in]: epochs within $T_14 slash 2$ of the joint ephemeris.

The transit is clear in G; BP and RP agree with each other (−0.1 σ). Joint ephemeris: P = 2.7555244 ± 0.0000039 d, T#sub[0] = 2458782.99998 ± 0.00142 BJD#sub[TDB]. A second minimum of the grid (Δχ² = 17.2) comes from 2 G epochs with acquisition flag bit 4096 and disappears without them. Transits from 2026-12-12 to 2027-06-28 are predicted to ±6.8–7.2 min.

#figure(image("../gaia_epochs_TIC388560514.png", width: 88%), caption: [Gaia DR4 epoch photometry (G, BP, RP) and TESS data folded on the joint ephemeris. k in the panel titles is $kappa$. Open circles: epochs with acquisition flag bit 4096.], placement: auto) <gaia>

== Gaia versus TESS depth
After limb darkening and 30-min smearing, the G transit is 1.35 ± 0.10 times deeper than in TESS (1.37 ± 0.09 without the flagged epochs). Extra TESS dilution of 26% ± 6% would explain it and give R#sub[p] = 1.20 ± 0.07 R#sub[J].

The field is crowded: Gaia DR4 stars within 21″ add 38% of the target's G flux, mostly a star at 9.6″ (ΔG = 2.36, 11%) and a star at 20.2″ (ΔG = 1.53, 24%). QLP scales each light curve to the TIC magnitude without measuring contamination (Huang et al. 2020). Central depth per QLP flux: small aperture 1.31%–1.34% (σ ≈ 0.04%); optimal aperture 1.38%–1.49% (σ ≈ 0.08%); large aperture 1.42%–1.55% (σ ≈ 0.10%); raw flux (SAP) 1.54%–1.58% (σ ≈ 0.18%). The depth grows with aperture size (large vs small: 1.0–1.8 σ, errors taken as independent), and the detrended flux rises just outside the transit (+0.31%–0.42%, σ ≈ 0.08%).

A Gaussian-PSF model of the TESScut images including every Gaia DR4 star down to ΔT = 7 (1239–1376 stars per sector; `pixel_depth.py`) recovers 1.80%–1.86% for HAT-P-25 (SPOC: 1.82%). For TIC 388560514, whose neighbours within 2.5 px hold 6.1 times its flux, it gives 1.35%–1.85% depending on the PSF width (@depthfig): 5 of 6 variants are deeper than QLP, but the spread equals the gap. The difference is not explained; the Gaia depth rests on 6 in-transit G epochs.

#figure(image("depth_comparison.png", width: 88%), caption: [Central TESS depth of TIC 388560514 from the QLP light curves (blue) and the pixel-level model (orange; neighbour fluxes fixed or free, PSF width −0.15, 0 and +0.15 px from the fitted value). Grey band: TESS depth expected from the Gaia G depth, 1.88% ± 0.20%.]) <depthfig>

== Gaia radial velocities
24 epochs, robust scatter 33.7 km s#super[−1], mean error 9.6 km s#super[−1]. Taken alone, the excess implies about 384 M#sub[J]. But 20 of 55 confirmed planet hosts of Binnenfeld et al. with similar errors (±25 %) have a ratio at least as large, so the test does not separate planets from stellar companions at this brightness.

== Previous identifications
Not in ExoFOP CTOI, ExoFOP TOI, exoplanet.eu, Gaia DR4 known\_system, SIMBAD (5″), TESS eclipsing binaries, VSX (AAVSO). No TOI and no CTOI within 10′ (ExoFOP lists of 2026-12-06); the ExoFOP page lists no follow-up imaging, spectroscopy, time series or notes. No SIMBAD entry (nearest within 60″: TYC 3992-304-1 (\*) at 47″; 2MASS J22403999+5805445 (RG\*) at 57″). Gaia DR4 lists no eclipsing-binary or non-single-star solution; its variability classifier gives "EP" (probability 0.95). No entry within 30″ in: TESS Ten Thousand Catalog: eclipsing binaries (Kostov+ 2025); TESS eclipsing binaries, sectors 1-26 (Prsa+ 2022); TEQUILA variables in TESS images (Ogunwale+ 2025); ZTF periodic variable stars (Chen+ 2020); ASAS-SN variable stars (Jayasinghe+ 2018-2020); Gaia DR3 variability (Gaia Collaboration 2022); Gaia DR3 cross-match with known variables (Gavras+ 2023); AAVSO VSX. ATLAS lists the neighbour at 9.6″ as a variable of class "dubious". Green et al. (2023) scored it 0.00 in their ellipsoidal-binary search (not a candidate).

The TIC gives T = 13.39, no TESS priority (not in the Candidate Target List) and no contamination ratio. This is within the range of the QLP faint-star search of sectors 1–26 (T < 13.5; Kunimoto et al. 2022), which did not report the star.

= Results
- The same transit is seen by Gaia and TESS: P = 2.7555244 ± 0.0000039 d, T#sub[14] = 2.55 (+0.14/−0.12) h.
- Flat-bottomed, no odd/even difference, no secondary eclipse; stellar density consistent with FLAME.
- The TESS signal is centred on the target, and Gaia sees the transit on the star itself, with consistent BP and RP depths.
- R#sub[p] = 1.04 ± 0.05 R#sub[J] (TESS) or 1.20 ± 0.07 R#sub[J] (Gaia depth), T#sub[eq] ≈ 1181 K.
- Open: the mass (a brown dwarf or low-mass star of the same size is not excluded), the Gaia/TESS depth difference, the crowded field, and NFPP above the validation limit. No follow-up observation exists; the candidate has not been submitted to ExoFOP.

#heading(numbering: none)[Software]
numpy 2.5.5, scipy 1.18.1, astropy 8.0.3, astroquery 0.4.12, wotan 2.1.1, transitleastsquares 2.3.0, batman-package 2.5.3, emcee 3.1.6, triceratops 1.1.0, leo-vetter 1.2.0, duckdb 2.0.1, pyarrow 26.0.1, matplotlib 3.11.2, typst 0.15.2. All numbers are generated by `studies/gaia_transits/paper_TIC388560514.py` from the pipeline database and data files (code 54d6745).

#heading(numbering: none)[References]
#text(size: 8.5pt)[
- Binnenfeld A. et al. 2026, A&A, arXiv:2612.03385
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

#pagebreak(weak: true)
#heading(numbering: none)[Appendix A. Thresholds]
From `configs/thresholds.yaml` (version 1, not yet frozen).

#block(breakable: false)[#text(size: 7.5pt)[#table(columns: 3, align: (left, left, left), stroke: none,
  table.hline(stroke: 0.8pt), [*Section*], [*Key*], [*Value*], table.hline(stroke: 0.5pt),
  [detect], [min\_window\_d], [0.5],
  [detect], [window\_durations], [3.0],
  [detect], [alias\_factors], [\[0.3333333333, 0.5, 1.0, 2.0, 3.0\]],
  [detect], [alias\_window\_frac], [0.02],
  [detect], [min\_snr], [7.1],
  [detect], [min\_transits], [2],
  [detect], [mono\_min\_snr], [8.0],
  [detect], [full\_search], [tls],
  [detect], [full\_search\_period\_max\_d], [40.0],
  [detect], [full\_min\_sde], [9.0],
  [detect], [period\_match\_rel\_tol], [0.002],
  [vet\_tess], [odd\_even\_max\_sigma], [3.0],
  [vet\_tess], [secondary\_max\_sigma], [3.0],
  [vet\_tess], [secondary\_scan\_max\_sigma], [20.0],
  [vet\_tess], [vshape\_max\_ratio], [0.9],
  [vet\_tess], [centroid\_max\_sigma], [3.0],
  [vet\_tess], [centroid\_min\_offset\_arcsec], [3.0],
  [vet\_tess], [centroid\_bright\_max\_dmag], [0.0],
  [vet\_tess], [centroid\_bright\_angle\_deg], [30.0],
  [vet\_tess], [psf\_sigma\_grid\_px], [\[0.5, 2.5\]],
  [vet\_tess], [psf\_neighbour\_max\_dmag], [7.5],
  [vet\_tess], [psf\_min\_snr], [5.0],
  [vet\_tess], [psf\_dchi2\_fail], [25.0],
  [vet\_tess], [triceratops\_fpp\_max], [0.015],
  [vet\_tess], [triceratops\_nfpp\_max], [0.001],
  [vet\_tess], [triceratops\_likely\_fpp\_max], [0.5],
  [vet\_tess], [triceratops\_nsamples], [20],
  [vet\_tess], [triceratops\_parallel], [True],
  [characterize], [albedo], [0.3],
  [characterize], [rp\_max\_rjup], [2.0],
  [characterize], [density\_max\_sigma], [3.0],
  [characterize], [period\_alias\_rel\_tol], [0.001],
  [characterize], [mcmc\_walkers], [32],
  [characterize], [mcmc\_steps], [3000],
  [characterize], [mcmc\_burn], [1000],
  [characterize], [ld\_prior\_sigma], [0.1 (unused)],
  [characterize], [forecast\_days], [365 (unused)],
  [characterize], [seed], [20261205],
  table.hline(stroke: 0.8pt))]]
