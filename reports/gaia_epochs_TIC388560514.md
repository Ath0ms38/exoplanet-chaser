# TIC 388560514 = Gaia DR4 2008099972007162368: the transit in Gaia epoch photometry

All numbers in this file are written by `studies/gaia_transits/gaia_transit_check.py`; the machine-readable version is `reports/gaia_epochs_TIC388560514.json`.

## Data

- **Gaia DR4 epoch photometry**: 40268 bytes, SHA-256 `de4b1f8dd8d53726cadf62389bc543632f43860b2c44a72bc80621e942879da0`, from the ESA bulk-download repository (DataLink returned HTTP 503 on 6 December 2026). File `https://cdn.gea.esac.esa.int/Gaia/gdr4/Photometry/EpochPhotometry/data/region=31323/sector_001/EpochPhotometry_31323_001_025.parquet`, row group 1 of 2 (1519940 rows, of which this source's rows were kept); 92417438 bytes read in total with HTTP range requests (Parquet footers of 25 files + one row group). Script: `studies/gaia_transits/gaia_epochs_bulk.py`.
- Epochs used (finite flux and magnitude): G 99, BP 94, RP 92. Times: BJD(TCB) − 2455197.5 converted to BJD_TDB. No flag-based rejection was applied (the meaning of the `transit_acq_flags` bits was not checked); the flags of in-transit epochs are listed below.
- **TESS**: QLP light curves of sectors 16, 17, 24 (30-min cadence, KSPSAP flux, quality = 0), biweight-detrended with the transits masked. Transit shape from the exohunter batman + emcee fit (`metrics_latest`, `data/results/exohunter.duckdb`): Rp/R* = 0.1129 (−0.0047/+0.0045), b = 0.32 (−0.22/+0.27), a/R* = 8.77, T14 = 2.55 h, P = 2.755534 ± 0.000041 d, T0 = 2458741.66699 ± 0.00206 BJD_TDB.
- **Star** (Gaia DR4 GSP-Phot / FLAME): Teff = 5406 K, log g = 4.47, [M/H] = +0.43, R = 0.944 R☉, M = 0.978 M☉.
- **Limb darkening** (quadratic, ATLAS, least-squares method, ξ = 2 km/s, interpolated in Teff and log g, solar metallicity): Claret (2019) VizieR VI/154 for G, BP, RP; Claret (2017) J/A+A/600/A30 for TESS. G: u1 = 0.494, u2 = 0.199, BP: u1 = 0.635, u2 = 0.143, RP: u1 = 0.357, u2 = 0.247, TESS: u1 = 0.362, u2 = 0.245.

## Method

The transit shape (Rp/R*, a/R*, b) is fixed to the TESS fit. For each data set X (G, BP, RP, TESS), the flux is modelled as F0 × [1 − k × (1 − m_X(t))], where m_X is the batman model with the limb darkening of band X (TESS: integrated over 30 min; Gaia: instantaneous). F0 and the depth scale k ≥ 0 are fitted linearly for each band; **k = 1 means the depth expected from the TESS fit**. Period and mid-time are scanned on a grid covering ±20 σ of the TESS values (3301 × 207 points, steps 5.0e-07 d and 4.0e-04 d), then on a finer grid around the best solution. The errors of each data set are inflated by √(reduced χ²) at the best fit (never deflated). P and T0 are the posterior means over the grid (flat priors; F0 and k profiled), with the covariance from the same weights.

## (a) Transit in each Gaia band

Model-free depth: 1 − mean(in-transit) / median(out-of-transit), in transit = |Δt| < T14/2 = 1.28 h, out of transit = |Δt| > T14; uncertainty from the out-of-transit scatter (not the formal errors).

| Band | Epochs | In transit | Depth (model-free) | S/N | Out-of-transit scatter | Median formal error | Reduced χ² (out of transit, formal errors) | Depth scale k | Central depth (k × expected) | Δχ² transit vs flat |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| G | 99 | 6 | 1.86% ± 0.13% | 14.0 | 0.316% | 0.095% | 7.00 | 1.357 ± 0.077 | 2.10% ± 0.12% | 310.2 |
| BP | 94 | 6 | 1.94% ± 0.51% | 3.8 | 1.207% | 0.335% | 12.30 | 1.567 ± 0.377 | 2.52% ± 0.61% | 17.2 |
| RP | 92 | 6 | 1.72% ± 1.08% | 1.6 | 2.561% | 0.252% | 90.47 | 1.658 ± 0.726 | 2.46% ± 1.08% | 5.2 |
| TESS | 771 | 112 | 1.15% ± 0.06% | 20.4 | 0.543% | 0.580% | 0.95 | 1.007 ± 0.048 | 1.50% ± 0.07% | 430.8 |

TESS model-free depth is smeared by the 30-min integration; the TESS row is the reference (k should be close to 1 by construction).

- G: in-transit epochs at Δt = -0.57, -0.46, +0.10, +0.46, +0.84, +1.07 h; `transit_acq_flags` = [8368, 8368, 8368, 8368, 8496, 8496].
- BP: in-transit epochs at Δt = -0.56, -0.46, +0.11, +0.47, +0.85, +1.07 h; `transit_acq_flags` = [8368, 8368, 8368, 8368, 8496, 8496].
- RP: in-transit epochs at Δt = -0.56, -0.45, +0.11, +0.47, +0.85, +1.08 h; `transit_acq_flags` = [8368, 8368, 8368, 8368, 8496, 8496].

**Chromaticity.** BP vs RP depth scale: k_BP − k_RP = -0.091 ± 0.818 (-0.1 σ). Model-free BP − RP depth: 0.22% (+0.2 σ). The transit is achromatic within the errors (|difference| < 3 σ).

## (b) Joint Gaia + TESS ephemeris

- **P = 2.7555244 ± 0.0000039 d**
- **T0 = 2458782.99998 ± 0.00142 BJD_TDB** (epoch 15 of the TESS ephemeris, chosen near the middle of the TESS data)
- Covariance: var(P) = 1.551e-11 d², var(T0) = 2.030e-06 d², cov(P, T0) = 3.491e-09 d² (correlation +0.62).
- For comparison: TESS alone P = 2.755534 ± 0.000041 d; Gaia DR4 `vari_planetary_transit` P = 2.755580 d (no uncertainty in the table), reference time 2457917.7750 BJD_TDB, depth 20.1 mmag (= 1.83%), duration 2.24 h, num_in_transit = 17.
- Errors inflated by √(reduced χ²): G ×2.98, BP ×3.60, RP ×9.08, TESS ×1.06. Probability mass on the edges of the fine grid: 2.4e-06.

**Alias check.** Profile χ²(P) (minimised over T0, inflated errors) over P = 2.754709 … 2.756359 d (±20 σ of the TESS period). Local minima with Δχ² < 30:

| P (d) | (P − P_TESS) / σ_TESS | T0 (BJD_TDB) | Δχ² | On grid edge |
| --- | --- | --- | --- | --- |
| 2.7555243 | -0.2 | 2458782.9997 | 0.0 | no |
| 2.7554748 | -1.4 | 2458783.0009 | 17.2 | no |

1 secondary minimum within Δχ² < 30 (see the table); the quoted uncertainties describe the main minimum only. With the cleaned Gaia epochs (section 'Sensitivity') 0 secondary minima remain, so the secondary minimum is driven by the removed epochs.

**Predicted transits** 2026-12-10 to 2027-06-30: 73 transits, 1σ mid-time uncertainty 6.8 to 7.2 min (`reports/gaia_epochs_TIC388560514_ephemeris.csv`; epochs counted from the TESS T0 2458741.66699; UTC at the geocentre, BJD_TDB; ingress/egress from T14 only, without the timing uncertainty).

## (c) Gaia vs TESS depth

Expected central depth (instantaneous) from the TESS fit (Rp/R*, b) and the limb darkening of each band; 16–84% range from Rp/R* and b drawn independently (the fit's correlations were not stored). Metallicity sensitivity: same with Z = +0.5.

| Band | Expected central depth (Z = 0) | 16–84% | Z = +0.5 | Measured central depth |
| --- | --- | --- | --- | --- |
| G | 1.55% | 1.37% – 1.63% | 1.56% | 2.10% ± 0.12% |
| BP | 1.61% | 1.41% – 1.70% | 1.63% | 2.52% ± 0.61% |
| RP | 1.49% | 1.33% – 1.57% | 1.50% | 2.46% ± 1.08% |
| TESS | 1.49% | 1.33% – 1.57% | 1.50% | 1.50% ± 0.07% |

TESS central depth after 30-min integration: 1.48%. The TESS fit's Rp²/R*² = 1.27% is a ratio of areas, not an observed depth.

- **Ratio of depth scales k_G / k_TESS = 1.348 ± 0.100** (+3.5 σ from 1). Limb darkening is already included in k, so the expected value for the same planet seen by both instruments, without dilution, is 1.
- Extra dilution of the TESS light curve needed to reconcile them: 1 − k_TESS/k_G = **25.8% ± 5.5%** of the flux in the TESS aperture coming from other stars (and not corrected).
- If so, Rp scales by √(k_G/k_TESS): **Rp = 1.20 ± 0.07 R_J** instead of 1.04 R_J (b fixed; a full refit with dilution would also free b).

**Diagnostics on the TESS side.**

| QLP flux | Depth scale k (same template, joint ephemeris) | Points |
| --- | --- | --- |
| small aperture (KSPSAP_FLUX_SML) | 0.925 ± 0.046 | 771 |
| best aperture (KSPSAP_FLUX) | 1.007 ± 0.048 | 771 |
| large aperture (KSPSAP_FLUX_LAG) | 1.068 ± 0.062 | 771 |
| best aperture, not KSP-detrended (SAP_FLUX, biweight here) | 0.978 ± 0.134 | 771 |

Small − large aperture: -0.143 ± 0.077 (-1.9 σ; the errors are not independent, since the apertures share pixels). Dilution by stars spread around the target would make the depth grow as the aperture shrinks; this is not seen: the depth is smaller in the small aperture, but the difference is not significant (< 2 σ).

- QLP sector 16 header: BESTAP = 2.5:4.0:3.0, SMALLAP = 1.75:4.0:3.0, LARGEAP = 3.0:4.0:3.0, CALIB = TICA; dilution keywords (CROWDSAP, FLFRCSAP, DILUTION, CONTAM*): none.
- QLP sector 17 header: BESTAP = 2.5:4.0:3.0, SMALLAP = 1.75:4.0:3.0, LARGEAP = 3.0:4.0:3.0, CALIB = TICA; dilution keywords (CROWDSAP, FLFRCSAP, DILUTION, CONTAM*): none.
- QLP sector 24 header: BESTAP = 2.5:4.0:3.0, SMALLAP = 1.75:4.0:3.0, LARGEAP = 3.0:4.0:3.0, CALIB = TICA; dilution keywords (CROWDSAP, FLFRCSAP, DILUTION, CONTAM*): none.
- QLP dilution correction: nothing in the headers. QLP does not measure the contamination: it adds the expected flux of the TIC sources and scales each light curve to the TIC magnitude of the target, and light outside the aperture can make amplitudes too small (Huang et al. 2020, RNAAS 4, 204). TIC `contratio`: not in the local cache (the cached TIC cone has only ID, positions, Tmag, GAIAmag).
- Gaia DR4 neighbours (cone of 210″, `data/raw/gaia/gaia_cone_triceratops/a889509bcdff5ce2.vot`), G-band flux relative to the target (a proxy for the TESS band): within 21″ (1 TESS px): 11 stars, 38.2%; within 42″ (2 TESS px): 57 stars, 170.5%; within 63″ (3 TESS px): 145 stars, 1253.4%. Closest neighbour: 6.3″, ΔG = +6.85.
- Contaminating flux needed, relative to the target: 34.8%.

## Sensitivity: cleaned Gaia epochs

Same analysis after removing Gaia epochs whose `transit_acq_flags` has bit 4096 set (in G these are the only two deep out-of-transit points; the meaning of the bit was not checked) and brightenings more than 5 robust σ above the median (a transit never makes the star brighter). Removed: G 2 flagged + 0 bright; BP 2 flagged + 3 bright; RP 2 flagged + 6 bright.

Relative flux of the G epochs with that bit, and of BP/RP in the same field-of-view transit: Δt = +1.76 h: G 0.9677, BP 1.0073, RP 0.9994; Δt = +3.54 h: G 0.9775, BP 1.0086, RP 0.9975.

| | All epochs | Cleaned |
| --- | --- | --- |
| P (d) | 2.7555244 ± 0.0000039 | 2.7555257 ± 0.0000031 |
| T0 (BJD_TDB) | 2458782.99998 ± 0.00142 | 2458783.00001 ± 0.00139 |
| Minima with Δχ² < 30 (Δχ²) | 0.0, 17.2 | 0.0 |
| G: epochs / error inflation | 99 / ×2.98 | 97 / ×2.36 |
| G: depth scale k | 1.357 ± 0.077 | 1.376 ± 0.061 |
| G: model-free depth | 1.86% ± 0.13% | 1.86% ± 0.09% |
| BP: epochs / error inflation | 94 / ×3.60 | 89 / ×2.11 |
| BP: depth scale k | 1.567 ± 0.377 | 1.443 ± 0.222 |
| BP: model-free depth | 1.94% ± 0.51% | 1.93% ± 0.30% |
| RP: epochs / error inflation | 92 / ×9.08 | 84 / ×1.44 |
| RP: depth scale k | 1.658 ± 0.726 | 1.364 ± 0.117 |
| RP: model-free depth | 1.72% ± 1.08% | 1.69% ± 0.16% |
| k_G / k_TESS | 1.348 ± 0.100 | 1.366 ± 0.090 |
| BP vs RP (σ) | -0.1 | +0.3 |

## Conclusion

1. Gaia sees the transit on the target itself at the TESS period (the closest Gaia neighbour is 6.3″ away and 6.8 mag fainter in G). Δχ² of the transit vs no transit (inflated errors), all epochs: G 310, BP 17, RP 5; cleaned epochs: G 503, BP 42, RP 137. Bands with Δχ² ≥ 25 (5σ): G (all epochs), G, BP, RP (cleaned). The depths are consistent between BP and RP (-0.1 σ all epochs, +0.3 σ cleaned), i.e. no sign of a colour-dependent (blended eclipsing binary) signal.
2. The joint ephemeris is P = 2.7555244 ± 0.0000039 d; 1 weaker minimum (Δχ² ≥ 17) listed above, absent with the cleaned epochs. Transits in 2027 are predicted to ±7 min (1σ) or better.
3. The Gaia depth is larger than the TESS one: k_G/k_TESS = 1.35 ± 0.10 (+3.5 σ). Limb darkening and the TESS integration time are already in the model, so they do not explain it. Uncorrected dilution of about 26% of the TESS flux would; the planet radius would then be 1.20 ± 0.07 R_J. The cleaned Gaia epochs give 1.37 ± 0.09. For: the known Gaia neighbours within 1 TESS pixel add 38% of the target's G flux, comparable to the 35% needed (more within 2 pixels), and QLP scales its light curves with TIC magnitudes instead of measuring the contamination (Huang et al. 2020). Against: the QLP depth does not increase as the aperture shrinks (small − large: -0.14 ± 0.08). Not excluded either: a Gaia depth biased high by the detection (point 4). **Conclusion: the mismatch is significant (3.5σ all epochs, 4.1σ cleaned), is most simply explained by uncorrected dilution in QLP, and does not argue against a planet on the target; the planet radius is uncertain between the TESS and the Gaia-scaled values until the QLP dilution treatment (or a TIC contamination ratio) is checked.**
4. Caveats: only 6 G epochs fall in transit, and Gaia found this transit in these same epochs, so the Gaia depth can be biased high (epochs that happened to scatter low make the detection easier). The TESS transit shape (b, a/R*) is held fixed; the errors on k are conditional on it and on the ephemeris. The Gaia per-epoch errors are underestimated (reduced χ² out of transit 7.0 in G), hence the inflation.

![Gaia epoch photometry folded on the joint ephemeris](gaia_epochs_TIC388560514.png)
