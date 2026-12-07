# Transit candidate TIC 388560514 = Gaia-TROI-00943

Generated on 2026-12-07 07:26 UTC by `studies/gaia_transits/dossier_TIC388560514.py` (code 759b67f-dirty). Every number is read by code from the `exohunter.duckdb` database, Gaia DR4 and the files in `reports/`; none is typed by hand. **A candidate, not a confirmed planet.** Code: https://github.com/Ath0ms38/exoplanet-chaser

## 1. The star

| Quantity | Value | Source |
| --- | --- | --- |
| TIC | 388560514 | crossmatch |
| Gaia DR4 source_id | 2008099972007162368 | gaia_source |
| RA, Dec (deg, J2017.5) | 340.190860, +58.105029 | gaia_source |
| G, BP − RP | 14.001, 1.169 | gaia_source |
| Parallax | 1.994 mas (≈ 502 pc) | gaia_source |
| RUWE | 1.015 | gaia_source |
| Teff, log g, [M/H] | 5406 K, 4.47, +0.43 | ap_xp (GSP-Phot; [M/H] of limited reliability) |
| Radius, mass | 0.944 R☉, 0.978 M☉ | ap_xp (FLAME) |

## 2. Gaia detection (vari_planetary_transit)

- Period 2.755580 d, duration 2.24 h, depth 20.1 mmag, 17 in-transit measurements, G, BP and RP counted together (no uncertainties published).
- Reference epoch (converted to BJD_TDB): 2457917.77497.

## 3. TESS transit and fitted parameters

- 3 TESS sectors (full-frame images, QLP, 30-min cadence), 2852 points; 23 transits covered; S/N at the Gaia period 24.5; blind TLS search: SDE 46.1 at P = 2.755457 d.
- batman + emcee fit of the TESS light curves:

| Parameter | Value |
| --- | --- |
| Period (d) | 2.755534 ± 0.000041 |
| T0 (BJD_TDB) | 2458741.6670 ± 0.0021 |
| Depth | 0.0127 ± 0.0010 |
| Rp/R★ | 0.1129 ± 0.0046 |
| Impact parameter b | 0.32 (+0.27 / −0.22) |
| a/R★ | 8.77 (+0.64 / −1.13) |
| Inclination (°) | 87.97 (+1.42 / −2.32) |
| Duration T14 (h) | 2.55 (+0.14 / −0.12) |
| Rp (R_J) | 1.036 ± 0.046 |
| Rp (R⊕) | 11.62 ± 0.51 |
| a (AU) | 0.0384 (+0.0029 / −0.0049) |
| T_eq (K) | 1181 (+84 / −41) |
| ρ★ from transit (g/cm³) | 1.68 (+0.39 / −0.57) |
| ρ★ Gaia FLAME (g/cm³) | 1.64 |

![TESS light curve folded](tess_fold.png)

## 4. Vetting tests

| Test | Result | Key value |
| --- | --- | --- |
| odd / even transit depths | pass | 0.08 σ |
| secondary eclipse | pass | 0.37 σ |
| V shape (grazing binary) | pass | ingress/duration ratio 0.34 |
| difference-image centroid offset (TESS pixels) | pass | 5.5″ (0.9 σ) |
| signal source (PSF fit, all Gaia DR4 neighbours) | pass | 55 hypotheses, best = target, Δχ² to next best 9.8, S/N 27.5 |
| LEO-Vetter: false alarm | pass |  |
| LEO-Vetter: astrophysical false positive | pass |  |
| stellar density, transit fit vs Gaia FLAME | pass | 0.09 σ |
| radius too large for a planet | pass | Rp lower bound 0.99 R_J |
| TESS period = Gaia period (no alias) | pass | ratio 0.99998 |

## 5. TRICERATOPS (false-positive probability)

- 5 independent runs (Gaia DR4 neighbours added, 30-min exposure): FPP = 0.093 ± 0.009, NFPP = 0.0032 ± 0.0002.
- Main scenarios (mean): TP 70.0%, PTP 17.9%, PEB 4.0%, DTP 2.9%, SEB 2.6%, STP 1.9%.
- Giacalone et al. 2021 thresholds (validated: FPP < 0.015, NFPP < 0.001; likely: FPP < 0.5, NFPP < 0.001): neither validated nor likely planet. The NFPP (signal from a nearby star) is above the threshold; it uses TESS pixels only and does not account for Gaia's independent detection on the target itself (section 6).

## 6. Gaia epoch photometry and the TESS vs Gaia depth

Gaia DR4 epoch photometry of the target (ESA bulk-download files), folded on the TESS ephemeris; full analysis in [`gaia_epochs_TIC388560514.md`](../gaia_epochs_TIC388560514.md) (`studies/gaia_transits/gaia_transit_check.py`).

- The transit is seen on the target itself: G 6 epochs in transit, Δχ² 310, BP 6 epochs in transit, Δχ² 17, RP 6 epochs in transit, Δχ² 5. BP and RP depths agree (-0.1 σ; +0.3 σ with two flagged epochs removed): no colour dependence.
- Joint Gaia + TESS ephemeris: P = 2.7555244 ± 0.0000039 d, T0 = 2458782.99998 ± 0.00142 BJD_TDB (TESS alone: ± 0.000043 d).
- **Depth mismatch:** the Gaia G transit is deeper than the TESS one by a factor 1.35 ± 0.10 (3.5 σ; 1.37 ± 0.09 with the cleaned epochs), after accounting for limb darkening in each band and the 30-min TESS integration. Uncorrected dilution of 26% ± 6% of the TESS flux would explain it; Rp would then be 1.20 ± 0.07 R_J instead of 1.04 R_J. Known Gaia DR4 neighbours within one TESS pixel add 38% of the target's G flux. QLP does not measure the contamination: it scales each light curve to the TIC magnitude of the target (Huang et al. 2020, RNAAS 4, 204). A Gaia depth biased high by the detection itself (few in-transit epochs) is also possible.
- QLP's own detrending (KSPSAP_FLUX) leaves a small bump just outside the transit (+0.37% ± 0.08%), a sign that it may make the transit slightly shallower; the raw QLP flux (SAP_FLUX) gives a central depth of 1.56% ± 0.18% versus 1.43% ± 0.08%, not a significant difference ([`qlp_depth_check_TIC388560514.csv`](../qlp_depth_check_TIC388560514.csv), `studies/gaia_transits/qlp_depth_check.py`).
- Depth measured star by star in the TESS pixels (TESScut images, every Gaia DR4 star modelled; [`pixel_depth_TIC388560514.md`](../pixel_depth_TIC388560514.md)). Validation on HAT-P-25: 1.80% to 1.86% versus 1.82% ± 0.01% in the SPOC PDCSAP light curve (corrected for crowding). For this target, neighbours within 2.5 pixels hold 6.1 times its flux, and the result depends on the assumed PSF: 1.35% to 1.85%, versus 1.39% ± 0.10% for QLP in the same time windows. Most variants make the TESS transit somewhat deeper than QLP, but this cannot settle the mismatch.

![Gaia G/BP/RP folded](../gaia_epochs_TIC388560514.png)

## 7. Upcoming transits

Joint Gaia + TESS ephemeris ([`gaia_epochs_TIC388560514_ephemeris.csv`](../gaia_epochs_TIC388560514_ephemeris.csv), 73 transits listed). The first five:

| epoch | mid_bjd_tdb | mid_sigma_d | mid_sigma_min | mid_utc_geocentric | ingress_utc | egress_utc | t14_h |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 960 | 2461386.97053 | 0.00474 | 6.8 | 2026-12-12T11:14:18 | 2026-12-12T09:57:39 | 2026-12-12T12:30:57 | 2.55 |
| 961 | 2461389.72605 | 0.00475 | 6.8 | 2026-12-15T05:22:27 | 2026-12-15T04:05:48 | 2026-12-15T06:39:06 | 2.55 |
| 962 | 2461392.48158 | 0.00475 | 6.8 | 2026-12-17T23:30:36 | 2026-12-17T22:13:57 | 2026-12-18T00:47:15 | 2.55 |
| 963 | 2461395.23710 | 0.00475 | 6.8 | 2026-12-20T17:38:45 | 2026-12-20T16:22:06 | 2026-12-20T18:55:24 | 2.55 |
| 964 | 2461397.99262 | 0.00476 | 6.8 | 2026-12-23T11:46:54 | 2026-12-23T10:30:15 | 2026-12-23T13:03:33 | 2.55 |

## 8. Is it already known?

| Catalogue | Result |
| --- | --- |
| ExoFOP CTOI | not found |
| ExoFOP TOI | not found |
| exoplanet.eu | not found |
| Gaia DR4 known_system | not found |
| SIMBAD | not found |
| Summary | new |
| TESS eclipsing binaries | not found |
| VSX (AAVSO) | not found |

Wider search (SIMBAD 60″, VizieR, Gaia DR4 tables, ExoFOP target page): `studies/gaia_transits/catalogue_check.py`.

## 9. Limitations

- Mass not measured: a brown dwarf or a very low-mass star of similar size is still possible; only radial velocities can settle it.
- Radius uncertain between the TESS value and the Gaia-scaled value (section 6) until the dilution of the TESS light curves is settled.
- TESS data are 30-min full-frame images in a crowded field; pixel-level tests use an approximate circular aperture.
- No follow-up observations yet (high-resolution imaging, ground photometry, spectra).
- Not submitted to ExoFOP.
