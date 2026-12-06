# Feasibility study: transit-guided Gaia DR4 astrometry

6 December 2026. Scripts: `studies/transit_astrometry/`; model: `src/exohunter/vet_gaia/orbit.py` (tests: `tests/test_orbit.py`). All archive responses are cached in `data/raw/` with their SHA-256 checksum. The figures below are copied from the outputs of these scripts.

## The idea

Gaia DR4 publishes, for all stars, the position measurements for each pass (about 55 to 115 passes in 5 years, one coordinate along the scan each). A transiting planet fixes in advance the period, the conjunction time and the inclination (≈ 90°) of the orbit. The motion of the star that it causes then reduces to an oscillation along a line: **two unknowns** (amplitude, orientation), instead of the seven of a blind search. A signal too weak for Gaia's orbit search can thus be detected, or bounded.

## Results

### Check 1 — the measurement model is right

On 10 stars, the 5-parameter fit (position, parallax, proper motion) of the per-epoch measurements recovers the parallax and proper motion of the DR4 catalogue: offsets of 0.0 to 0.1 σ for the parallax, at most 0.5 σ for the proper motion. The reduced χ² is 0.90 to 1.42: the published errors are realistic, to within 20 %.

### Check 2 — the orbit model is right

On 11 stars with a DR4 astrometric orbit (periods of 115 to 914 days), fitting the per-epoch measurements with period, eccentricity and periastron fixed recovers the published semi-major axis to within 1–3 % (for example 0.098 → 0.100 mas, 0.234 → 0.235 mas, 0.623 → 0.629 mas). The periastron time `t_periastron` is counted from J2017.5 (the DR4 reference epoch): this origin fits clearly better than J2016.0 and J2010.0 for 9 orbits out of 11 (Δχ² larger by 9 to about 6,800); for the other two (e = 0.32 and 0.16), the origins are equivalent (differences of 2).

### Check 3 — transiting planets and brown dwarfs of known mass (exoplanet.eu)

Of 671 transiting objects with a published mass, **only 10** should produce a motion of at least 0.010 mas. Three are excluded: two hosts (TOI-201, TOI-2180) have no parallax in DR4, and one host (TOI-4465) is not found near the catalogue position.

| object | G | P (d) | published M (MJ) | expected a₀ (mas) | measured a₀ (mas) | Δχ² | Gaia M (MJ) | M 95 % (MJ) |
|---|---|---|---|---|---|---|---|---|
| TOI-1278 b | 12.8 | 14.48 | 18.5 | 0.040 | 0.041 ± 0.009 | 21.9 | 19.1 | 26.9 |
| TOI-7019 b | 13.1 | 48.26 | 61.3 | 0.039 | 0.061 ± 0.009 | 44.9 | 99.2 | 127.5 |
| Kepler-167 Ae | 14.0 | 1071.23 | 4.0 | 0.028 | 0.007 ± 0.010 | 0.5 | 1.0 | 4.1 |
| TOI-139 b | 10.1 | 11.07 | 6.6 | 0.018 | 0.011 ± 0.010 | 0.9 | 3.9 | 11.4 |
| TOI-5610 b | 15.9 | 7.95 | 40.4 | 0.016 | 0.042 ± 0.043 | 1.2 | 115.5 | 449.2 |
| K2-174 b | 12.0 | 19.56 | 8.6 | 0.015 | 0.020 ± 0.010 | 2.3 | 11.6 | 24.9 |
| K2-123 b | 14.1 | 30.95 | 8.9 | 0.014 | 0.027 ± 0.017 | 1.8 | 17.5 | 41.0 |

- **TOI-1278 b** (brown dwarf): detected, Gaia mass 19.1 MJ against 18.5 MJ published. Neither in the DR4 orbits (`nss_two_body_orbit`) nor detectable in a blind search: without the transit, the peak at 14.5 days (Δχ² = 21.6 with 4 unknowns) is barely above the other peaks (15.6; 15.3). **This is exactly the expected gain of the method.**
- **TOI-7019 b** (brown dwarf): detected, but the amplitude is 2.4 σ above the expected value. For this eccentric orbit, ω is unknown (absent from exoplanet.eu) and taken at the maximum over a grid, which biases the amplitude upward. To be redone with the published ω.
- The other five are non-detections consistent with the expected value (offsets of −2.1 to +0.8 σ).

### Check 4 — false alarms

The same fit with 400 randomly drawn periods and transit times, on 12 stars (4,800 trials): Δχ² > 9.21 in 1.44 % of cases (1.00 % expected), > 13.8 in 0.25 % (0.10 % expected), ≥ 21.9 in 0.08 %. The errors have a slightly heavier tail than the theory: **detection thresholds must be calibrated by random trials, star by star**, not taken from the χ² law. One star (HAT-P-52, source 128623485853170432) has an abnormally high periodogram, with no dominant period: a sign of problematic measurements rather than of a companion.

### Check 5 — orbit shape (eccentricity)

The circular model underestimates the mass when the orbit is elongated: TOI-2119 b (e = 0.34) comes out at 53 MJ with a circular orbit, 73 MJ (67–79) with the Gaia orbit shape, against 64–67 MJ published; Kepler-1514 b (e = 0.40): 1.2 MJ with a circular orbit, 5.4 MJ (2.7–8.8) with the published eccentricity, against 5.3 MJ published. The survey therefore uses, in order: the published Gaia DR4 orbit at the transit period (Gaia's e; ω and ω + 180°, because astrometric orbits leave ω undetermined to 180°: among about 1,000 stars that also have an SB1 orbit, half of the offsets are 0°, the other half 180°); the published eccentricity (exoplanet.eu); otherwise a mixture of shapes weighted by the Kipping (2013) eccentricity law, with a "safe" bound (worst eccentricity up to 0.5). Script: `check5_published_masses.py`.

### Check 6 — validation on real eclipsing binaries

146 TESS eclipsing binaries (Prša et al. 2022) whose primary star has a Gaia DR4 spectroscopic orbit (SB1) and a faint companion: the velocity orbit, the eclipse time and the parallax predict the motion that the method must measure, independently. Script: `check6_eclipsing_sb1.py`; results: `reports/check6_eclipsing_sb1.csv`.

- No bias: measured / predicted = 1.02 (median, known orbit shape); on the 25 stars that also have a Gaia astrometric orbit, our fit recovers Gaia's (0.98).
- Errors too optimistic: the predicted value is below our 95 % bound in only 84 % of cases. With the errors multiplied by 2, 95 %. **The survey applies this factor** (`orbit.EMPIRICAL_ERROR_SCALE`).
- Convention of ω for SB1 orbits: in 15 decided cases out of 19, that of the radial velocities (transit at ν = 90° − ω).
- Error corrected along the way: the eclipse times of the Prša catalogue are in BJD − 2,457,000; taken as BJD, they had suggested a bias of −15 %.

### Check 7 — luminous companion (TOI-1635.01)

TOI-1635.01 (ExoFOP status: false positive) showed a stellar motion equivalent to 52 MJ. The TESS light curves (30 sectors) reveal a 7.7 % secondary eclipse at phase 0.75, repeated over 17 orbits: the companion shines almost as much as the star, it is a star, and the "dark companion" mass does not hold (a luminous companion reduces the photocentre motion). The pipeline's secondary-eclipse test only looked at phase 0.5 and let it pass: it now searches at all phases, with a significance taken from the median of the orbits; threshold 20, calibrated on real light curves (0.5 % of confirmed or known planets flagged, 1/183). The survey applies it to the TOIs that show a hint of motion. Script: `check_toi1635.py`.

### Reverse study — searching TESS for the transits predicted by the Gaia orbits

Idea: start from the Gaia DR4 astrometric candidates (Gaia-ASOI, planets and brown dwarfs) whose orbit is seen nearly edge-on, predict the transit time and look for it in TESS. Scripts: `rev0_validate_eb.py`, `rev1_transit_probability.py`, `rev2_tess_coverage.py`, `rev3_tess_check.py`; results: `reports/reverse_*.csv`.

- **The Gaia inclinations and times are reliable** (`rev0`): on 227 TESS eclipsing binaries (Prša et al. 2022) with a DR4 astrometric orbit at the same period, median inclination 89.6°; (i − 90)/σ has a scatter of 1.36 (published errors too small by about 1.4); conjunction time predicted to within 0.018 period (median), 94 % within 2 σ (keeping the closer of the two orientations of ω).
- **Expected yield** (`rev1`, `rev2`): 6,253 analysable stars; sum of transit probabilities 36 (planets 9.7; brown dwarfs 31.2; stars 1.9); transits falling in observed TESS sectors: 12.2. The periods are long (median 1,388 d) and the transit time is known only to about a month (median 34.5 d): for the most secure orbits ("Orbital", significance ≥ 10, P ≥ 60 d), 0.75 transit expected in total.
- **Direct check** (`rev3`): 26 short-period candidates (P < 60 d, transit probability ≥ 5 %) checked in TESS, 5.5 transits expected (of which 1.0 for the control binary below), expected depths of 0.5 to 40 %, well above the noise. Only the positive control is recovered: Gaia-ASOI-07908, an eclipsing binary (EclipsingSpectroSB2), a 16 % eclipse exactly at the predicted phase. No planet or brown-dwarf transit. Two dips (Gaia-ASOI-00902, Gaia-ASOI-07060) do not fall at the predicted phase and are not regular transits. Gaia-ASOI-07926 (574 MJ companion, i = 88.2 ± 0.9°, P = 16.4 d) should eclipse deeply and shows nothing in TESS: unresolved contradiction (TIC identification to be checked).
- **Conclusion**: the Gaia inclinations are not at fault; most of the short-period astrometric orbits in the Gaia-ASOI list (mostly weakly significant "OrbitalAlternative" solutions) do not correspond to real companions seen edge-on. The reverse search is not profitable with DR4. A useful negative result: caution with these short-period candidates.

## Sensitivity

For a G ≈ 12–13 star, the error on the amplitude is ≈ 0.009 mas; a reliable detection requires ≈ 0.04 mas. For a solar-type star at 100 pc, this corresponds to about 35 MJ at 15 days, 10 MJ at 100 days, 4 MJ at one year (half that at 50 pc). The method therefore measures **brown dwarfs and long-period super-Jupiters**; it does not measure the mass of hot Jupiters.

## Conclusion

The method works on real data: measurement and orbit models validated, a known brown dwarf recovered with the right mass although Gaia alone did not detect it, false alarms measured. The realistic scientific products are:

1. **Spotting, among the TESS candidates (TOIs) without a mass measurement, those whose companion is a brown dwarf or a star**, and giving their mass: transiting brown dwarfs with a measured mass are rare, and this is a new result.
2. **Mass limits** (exclusion of a stellar companion) for long-period TOIs, useful for their statistical validation.

Proposed next step: apply the method to the ExoFOP TOIs where a brown dwarf would be detectable (period ≥ 5 days, fairly nearby star), with thresholds calibrated star by star by random trials.

## Limits and open points

- Very bright hosts (G ≲ 9) sometimes have no DR4 parallax: method not applicable.
- The eccentricity and ω must come from radial velocities; otherwise ω is scanned and the amplitude is biased upward (TOI-7019 case).
- The model assumes a dark companion; a luminous companion reduces the photocentre motion (the mass would then be underestimated). It is searched for through the secondary eclipse (check 7); a luminous companion whose secondary eclipse does not occur (eccentric and inclined orbit) would escape this test.
- Only 10 control objects: the validation remains thin. More distant known transiting brown dwarfs (signal < 0.010 mas) were not tested.
