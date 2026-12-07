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
#set figure(placement: auto)

#align(center)[
  #text(size: 15pt, weight: "bold")[TIC 388560514: a Gaia DR4 transiting giant-planet candidate recovered in TESS]
  #v(0.4em)
  Ath0ms38 #h(0.6em)·#h(0.6em) #link("https://github.com/Ath0ms38/exoplanet-chaser")[github.com/Ath0ms38/exoplanet-chaser] #h(0.6em)·#h(0.6em) 07 December 2026
]

#block(inset: (x: 1.2cm))[#text(size: 9pt)[*Abstract.* We searched TESS light curves for the 362 new transit candidates of Gaia DR4 (Binnenfeld et al. 2026). 78 show a TESS signal at the Gaia period, half of it or twice it. Most of the convincing ones were found first by an independent analysis that is preparing to publish them. That analysis missed TIC 388560514 (Gaia DR4 2008099972007162368, Gaia-TROI-00943) because of a software error. TESS shows 23 transits of this G = 14.0 star, a 5406 K dwarf at 502 pc. The joint Gaia and TESS ephemeris gives P = 2.7555244 ± 0.0000039 d. A transit fit gives R#sub[p] = 1.04 ± 0.05 R#sub[J] and a stellar density that matches Gaia FLAME. The signal passes the odd/even, secondary-eclipse, shape, centroid and PSF-localisation tests. TRICERATOPS gives FPP = 0.093 and NFPP = 0.0032. The transit is also visible in the Gaia epoch photometry of the star, with consistent depths in BP and RP. The Gaia transit is 1.35 ± 0.10 times deeper than the TESS one, which we cannot yet explain. The companion's mass is not measured.]]


= Introduction
Gaia DR4 lists 1007 transit signals found in the sparse Gaia photometry (table `vari_planetary_transit`). Binnenfeld et al. (2026) classify 362 of them as new candidates. They compare the sample with TESS as a whole but do not list or localise individual sources. Our target is not mentioned in their paper.

We searched TESS for all 362 candidates. An independent public analysis of the same sample (#link("https://github.com/shikharsehgal1/tess-gaia-dr4-candidates")[github.com/shikharsehgal1/tess-gaia-dr4-candidates]) reached the strongest candidates before us and is preparing a paper on seven of them, so we leave those aside. One star dropped out of that analysis because of a software error. This note presents that star, TIC 388560514, and the selection that led to it.

= Data and sample
Gaia DR4 data come from the ESA archive: `vari_planetary_transit`, `gaia_source`, `ap_xp` (GSP-Phot and FLAME), `all_source_rvs` and `gaia_exoplanet_candidates`. The epoch photometry of the target was read from the bulk-download files, because the DataLink service was down. Gaia times are barycentric TCB days from JD 2455197.5. We convert them with `astropy.time` as $t_"BJD,TDB" = "TDB"(2455197.5 + t_"Gaia")$. TESS light curves (SPOC, TESS-SPOC, QLP) come from MAST, and pixel cut-outs from TESScut (Brasseur et al. 2019). Gaia sources are matched to the TIC through their Gaia DR2 identifier. If that fails, we match by position after propagating the DR4 position to J2000.

The list of new candidates is not a column of the archive, so we rebuilt it from the paper's tables. Of the 1007 sources, 559 are known planets or previously reported candidates, which leaves 448. Removing the 86 sources the paper rejects leaves 362, as in the paper. Gaia depths in mmag are converted with $delta_G = 1 - 10^(-0.4 Delta m slash 1000)$.

= Search of the 362 candidates in TESS <triage>
For each star we stitch all TESS light curves, detrend each sector with a biweight filter (`wotan`, Hippke et al. 2019; window 0.5 d) and bin the data to 10 min. The noise is
$ sigma = 1.4826 dot "median"(|f - "median"(f)|). $
We run box least squares (`astropy`) within ±0.3 % of $P_G$, $P_G slash 2$ and $2 P_G$, for durations of 0.6, 1 and 1.5 times the Gaia duration $D$. The Gaia epoch, extrapolated by several years, does not constrain the TESS phase, so the phase is left free. The best $"SNR" = delta slash sigma_delta$ is compared with the value expected from the Gaia depth,
$ "SNR"_"exp" = delta_G / sigma sqrt(N_"bin" D / P_G). $
A star counts as seen if SNR ≥ 10. It counts as absent if SNR < 7 while SNR#sub[exp] ≥ 20. All other cases are inconclusive.

#block(breakable: false)[#text(size: 8.5pt)[#table(columns: 2, align: (left, right,), stroke: none,
  table.hline(stroke: 0.8pt), [*Triage result*], [*Stars*], table.hline(stroke: 0.5pt),
  [absent], [145],
  [no TESS light curve], [102],
  [seen by TESS], [78],
  [inconclusive], [35],
  [light curve could not be read], [2],
  table.hline(stroke: 0.8pt))]]

Of the 78 stars seen by TESS, 33 peak at $P_G$, 38 at $2 P_G$ (mostly eclipsing binaries whose two eclipses Gaia folded together) and 7 at $P_G slash 2$. Systematics at the edges of TESS sectors sometimes mimic a single transit, so this step only serves as triage.

= Selection <sel>
The other analysis (285 stars examined, 22 in its final table, 7 in its paper) and ours agree on the strongest candidates: we see all 7 of its paper candidates at the Gaia period. To find stars it may have set aside, we kept those that (i) we see at exactly $P_G$ (33), (ii) pass our odd/even and secondary-eclipse checks (30), and (iii) it also finds at $P_G$, but leaves out of its final table. This leaves 7 stars. The rule is in `studies/gaia_transits/compare_community.py`, and the membership of the other analysis's tables is saved in `data/reference/community_shikharsehgal1_2026-12-06.csv`.

For TIC 388560514, the other code stopped with an error ("attempt to get argmax of an empty sequence"). It keeps a transit only if it holds more than 5 points, but 30-min data hold at most 4 or 5 points within the transit, so no transit was kept. Its paper says one star "could not be processed". We reported the error on GitHub (issue \#1).

= Vetting <tests>
The 7 stars go through our pipeline (`src/exohunter/`). The thresholds are listed in Appendix A.

*Detection.* Each sector is detrended with a biweight filter of window $max(0.5 "d", 3 D)$, masking the transits in a second pass. A guided box search covers ±2 % around $k P_G$, $k in {1 slash 3, 1 slash 2, 1, 2, 3}$, with depth $delta = tilde(f)_"out" - macron(f)_"in"$ and error $sigma_"out" slash sqrt(n_"in")$. A detection needs SNR ≥ 7.1 over at least 2 transits. A blind Transit Least Squares search (Hippke & Heller 2019) runs independently. If it finds a stronger, unrelated period (SDE ≥ 9), that period replaces the Gaia one.

*Odd/even.* The odd and even depths are compared within each sector, $Delta_s = delta_"odd" - delta_"even"$, then averaged with weights $sigma_s^(-2)$. The error is inflated by $sqrt(chi^2_"red")$ when the sectors disagree. The test fails above 3 σ.

*Secondary eclipse.* We fit a box at phase 0.5 (fail above 3 σ) and scan all phases for eccentric orbits. At the best phases of the scan, the SNR is measured orbit by orbit. The statistic is $"median"("SNR"_k) sqrt(m) slash 1.2533 slash s$, with $m ≥ 3$ orbits and $s$ the same statistic at 60 random phases. The limit of 20 was calibrated on TESS light curves of known planets and false positives.

*Shape.* A trapezoid fit (`scipy`) fails if ingress plus egress exceeds 0.9 T#sub[14]. We also run the flux-based tests of LEO-Vetter (Kunimoto et al. 2025) with their default thresholds.

*Pixels.* For each transit we form the difference image $Delta I = I_"out" - I_"in"$ from TESScut data. The in-transit window is $|Delta t| < D slash 2$ and the out-of-transit window $0.75 D < |Delta t| < 1.5 D$. The flux-weighted centroid of $Delta I$ is converted to a sky offset from the Gaia position. The test fails if the mean offset exceeds 3″ and 3 σ. In a second test, we fit the stacked difference image with a Gaussian PSF placed in turn on the target and on every Gaia DR4 neighbour within 63″ that could produce the dip ($Delta G ≤ min(7.5, -2.5 log_10 delta + 0.5)$). It fails if a neighbour fits better by $Delta chi^2 ≥ 25$, and is inconclusive if the target and a neighbour cannot be told apart.

*False-positive probability.* TRICERATOPS (Giacalone et al. 2021) gives $"FPP" = 1 - (P_"TP" + P_"PTP" + P_"DTP")$ and $"NFPP" = P_"NTP" + P_"NEB" + P_"NEBx2P"$; a candidate is validated if FPP < 0.015 and NFPP < 0.001. Its neighbour list comes from the TIC, so we add the missing Gaia DR4 stars at their own positions. Their TESS magnitudes come from $T = G - 0.00522555 C^3 + 0.0891337 C^2 - 0.633923 C + 0.0324473$, $C = G_"BP" - G_"RP"$ (Stassun et al. 2019). The model is integrated over the 30-min exposure.

*Transit fit.* We sample a `batman` model (Kreidberg 2015) with `emcee` (Foreman-Mackey et al. 2013; 32 walkers, 3000 steps, 1000 burn-in). The model has quadratic limb darkening sampled as $(q_1, q_2)$ (Kipping 2013) and is supersampled over the exposure. The free parameters are $T_0, P, k = R_p slash R_star, b, log_10 rho_star, q_1, q_2$, with uniform priors ($|P slash P_"in" - 1| < 0.01$, $0 < k < 1$, $0 ≤ b < 1 + k$, $-3 < log_10 rho_star < 2$), and the likelihood is Gaussian. Values are medians with 16th–84th percentiles. Derived quantities:
$ a / R_star = ((G rho_star P^2) / (3 pi))^(1 slash 3), quad T_14 = P / pi arcsin(sqrt((1+k)^2 - b^2) / (a slash R_star sin i)), quad T_"eq" = T_"eff" sqrt(R_star / (2a)) (1 - A)^(1 slash 4), $
with $A = 0.3$. $R_star$ and $M_star$ come from FLAME. The fit fails if $rho_star$ differs from $M_star slash R_star^3$ by more than 3 σ, or if the lower bound of $R_p$ exceeds 2 R#sub[J].

*Radial velocities.* From the `all_source_rvs` summary (robust scatter $s$, mean error $epsilon$), the excess scatter is $s_"ex" = sqrt(s^2 - epsilon^2)$. A companion of mass $M_2$ would give $K = (2 pi G slash P)^(1 slash 3) M_2 slash (M_1 + M_2)^(2 slash 3)$, and epochs taken at random phases scatter by about $K slash sqrt(2)$.

= Results for the 7 stars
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
SNR: TESS triage. PSF: localisation test. RV s/ε: scatter of the Gaia epoch velocities over their mean error.

Only TIC 48068132, TIC 388560514 pass every test. TIC 48068132 is one of the examples shown by Binnenfeld et al. (2026). We study TIC 388560514 below.

= TIC 388560514 = Gaia-TROI-00943
== Star and detections
#block(breakable: false)[#text(size: 8.5pt)[#table(columns: 3, align: (left, left, left), stroke: none,
  table.hline(stroke: 0.8pt), [**], [*Value*], [*Source*], table.hline(stroke: 0.5pt),
  [RA, Dec (J2017.5)], [340.190860°, 58.105029°], [gaia\_source],
  [G, BP − RP], [14.001, 1.169], [gaia\_source],
  [parallax], [1.994 mas (502 pc)], [gaia\_source],
  [RUWE], [1.015], [gaia\_source],
  [T#sub[eff], log g, [M/H]], [5406 K, 4.47, 0.43], [ap\_xp (GSP-Phot)],
  [R#sub[★], M#sub[★]], [0.944 R#sub[☉], 0.978 M#sub[☉]], [ap\_xp (FLAME)],
  table.hline(stroke: 0.8pt))]]

Gaia reports P = 2.755580 d, a 2.24 h duration and a 20.1 mmag (1.83%) depth, from 17 in-transit measurements in G, BP and RP combined. TESS observed the star only in full-frame images (QLP, sectors 16, 17, 24, 30-min cadence). The guided search finds P = 2.755539 d with SNR = 24.5 over 23 transits. The blind TLS search, which has no Gaia input, finds P = 2.755457 d with SDE = 46.1.

#figure(image("tess_fold.png", width: 100%), caption: [TESS QLP light curve of TIC 388560514, folded on the TESS period.]) <fold>

== Transit fit and vetting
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

The stellar density from the transit, 1.68 (+0.39/−0.57) g cm#super[−3], agrees with the FLAME value of 1.64 g cm#super[−3]. Five TRICERATOPS runs give FPP = 0.093 ± 0.009 and NFPP = 0.0032 ± 0.0002. The most probable scenarios are TP 70.0%, PTP 17.9%, PEB 4.0%, DTP 2.9%. With NFPP above 0.001, the candidate is not statistically validated by the criteria of Giacalone et al. (2021). TRICERATOPS only uses the TESS pixels and cannot account for the Gaia detection on the star itself.

== Gaia epoch photometry
We fix the transit shape ($k$, $a slash R_star$, $b$) to the TESS fit and model each band $X$ as
$ F_X (t) = F_0 [1 - kappa_X (1 - m_X (t))], $
where $m_X$ is the `batman` model with Claret limb-darkening coefficients for band $X$ (VizieR VI/154 for Gaia, J/A+A/600/A30 for TESS). We fit $F_0$ and $kappa_X$ by linear least squares, so $kappa_X = 1$ means the TESS depth. Errors are scaled by $sqrt(chi^2_"red")$. Period and epoch come from a joint χ² grid over all bands, and the uncertainty of a transit $n$ cycles away is $sqrt(sigma_(T_0)^2 + n^2 sigma_P^2 + 2 n "cov"(P, T_0))$.

#block(breakable: false)[#text(size: 8.5pt)[#table(columns: 5, align: (left, right, right, right, right,), stroke: none,
  table.hline(stroke: 0.8pt), [*Band*], [*N#sub[in]*], [*Δχ²*], [*$kappa$*], [*error scale*], table.hline(stroke: 0.5pt),
  [G], [6], [310.2], [1.36 ± 0.08], [2.98],
  [BP], [6], [17.2], [1.57 ± 0.38], [3.60],
  [RP], [6], [5.2], [1.66 ± 0.73], [9.08],
  [TESS], [112], [430.8], [1.01 ± 0.05], [1.06],
  table.hline(stroke: 0.8pt))]]

The transit is clear in G and weaker in BP and RP, whose depths agree with each other (−0.1 σ). The joint ephemeris is P = 2.7555244 ± 0.0000039 d and T#sub[0] = 2458782.99998 ± 0.00142 BJD#sub[TDB]. A second minimum of the period grid (Δχ² = 17.2) comes from 2 G epochs flagged with acquisition bit 4096; without them it disappears. Transits between 2026-12-12 and 2027-06-28 are predicted to ±6.8–7.2 min.

#figure(image("../gaia_epochs_TIC388560514.png", width: 100%), caption: [Gaia DR4 epoch photometry (G, BP, RP) and TESS data folded on the joint ephemeris. The depth scale k in the panel titles is $kappa$. Open circles mark epochs with acquisition flag bit 4096.]) <gaia>

== Gaia and TESS depths
After limb darkening and the 30-min smearing, the G transit is 1.35 ± 0.10 times deeper than the TESS one (1.37 ± 0.09 without the flagged epochs). If the TESS light curve were diluted by 26% ± 6% more than corrected for, the radius would be 1.20 ± 0.07 R#sub[J].

The field is crowded: Gaia DR4 stars within 21″ add 38% of the target's G flux, mostly a star at 9.6″ (ΔG = 2.36, 11%) and a star at 20.2″ (ΔG = 1.53, 24%). QLP does not measure contamination: it scales each light curve to the target's TIC magnitude, and light outside the aperture can reduce the measured depth (Huang et al. 2020). Measured the same way in each QLP flux, the central depth is: small aperture 1.31%–1.34% (σ ≈ 0.04%); optimal aperture 1.38%–1.49% (σ ≈ 0.08%); large aperture 1.42%–1.55% (σ ≈ 0.10%); raw flux (SAP) 1.54%–1.58% (σ ≈ 0.18%). The detrended flux also rises slightly just outside the transit (+0.31%–0.42%, σ ≈ 0.08%), so the detrending may absorb part of the dip.

To measure the depth directly, we modelled the TESScut images with a Gaussian PSF for every Gaia DR4 star down to ΔT = 7 (1239–1376 stars per sector; `pixel_depth.py`). On HAT-P-25, an uncrowded known planet, this gives 1.80%–1.86% against 1.82% for the SPOC light curve. For TIC 388560514, neighbours within 2.5 pixels hold 6.1 times its flux, and the result ranges from 1.35% to 1.85% depending on the PSF width (@depthfig). 5 of the 6 variants are deeper than QLP, but the spread is as large as the gap. The difference therefore remains unexplained. The Gaia depth, based on 6 in-transit epochs, could also be biased high.

#figure(image("depth_comparison.png", width: 88%), caption: [Central TESS depth of TIC 388560514 from the QLP light curves (blue) and the pixel-level model (orange; neighbour fluxes fixed or free, PSF width −0.15, 0 and +0.15 px from the fitted value). Grey band: TESS depth expected from the Gaia G depth, 1.88% ± 0.20%.]) <depthfig>

== Radial velocities
Gaia DR4 gives 24 epoch velocities with a robust scatter of 33.7 km s#super[−1] and a mean error of 9.6 km s#super[−1]. Taken alone, this excess would point to a companion of about 384 M#sub[J]. However, 20 of 55 confirmed planet hosts from Binnenfeld et al. with similar errors (±25 %) show a ratio at least as large. At this brightness the test does not separate planets from stellar companions.

== Previous identifications
The star is not in ExoFOP CTOI, ExoFOP TOI, exoplanet.eu, Gaia DR4 known\_system, SIMBAD (5″), TESS eclipsing binaries, VSX (AAVSO). A wider search (SIMBAD within 60″, VizieR within 10″, the Gaia DR4 eclipsing-binary, variability and non-single-star tables, and the ExoFOP target page) found nothing either.

= Conclusion
TIC 388560514 shows the same transit in Gaia and TESS: same period, consistent epochs, a flat-bottomed shape, no odd/even difference or secondary eclipse, a stellar density that matches FLAME, a signal centred on the target in the TESS pixels, and consistent depths in BP and RP. Its radius, 1.04 ± 0.05 R#sub[J] from TESS or 1.20 ± 0.07 R#sub[J] from the Gaia depth, fits a giant planet on a 2.76-d orbit with T#sub[eq] ≈ 1181 K.

It remains a candidate. Its mass is unknown, so a brown dwarf or a low-mass star cannot be excluded. TRICERATOPS does not validate it, the TESS field is crowded, and the Gaia and TESS depths disagree. No follow-up observations exist. The candidate has not been submitted to ExoFOP.

#heading(numbering: none)[Software and data]
Gaia (ESA/DPAC), TESS (MAST, QLP), TIC, ExoFOP, exoplanet.eu, SIMBAD and VizieR. Packages: numpy 2.5.5, scipy 1.18.1, astropy 8.0.3, astroquery 0.4.12, wotan 2.1.1, transitleastsquares 2.3.0, batman-package 2.5.3, emcee 3.1.6, triceratops 1.1.0, leo-vetter 1.2.0, duckdb 2.0.1, pyarrow 26.0.1, matplotlib 3.11.2, typst 0.15.2. Every number in this note is produced by `studies/gaia_transits/paper_TIC388560514.py` from the pipeline database and data files. Code version: 759b67f (src/ modified).

#heading(numbering: none)[References]
#text(size: 8.5pt)[
- Binnenfeld A. et al. 2026, A&A, arXiv:2612.03385
- Brasseur C. E. et al. 2019, ASCL:1905.007 (Astrocut)
- Claret A. 2017, A&A 600, A30; Claret A. 2019, VizieR VI/154
- Foreman-Mackey D. et al. 2013, PASP 125, 306
- Giacalone S. et al. 2021, AJ 161, 24
- Hippke M. & Heller R. 2019, A&A 623, A39; Hippke M. et al. 2019, AJ 158, 143
- Huang C. X. et al. 2020, RNAAS 4, 204
- Kipping D. 2013, MNRAS 435, 2152
- Kreidberg L. 2015, PASP 127, 1161
- Kunimoto M. et al. 2025, AJ 170, 280
- Stassun K. G. et al. 2019, AJ 158, 138
]

#v(1em)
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
