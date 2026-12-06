# Checks against the Gaia DR4 archive — 5 December 2026

This log records what was checked by querying the real archive (rule 2), and what remains to be checked. The numbers below come from the queries cited, not from a language model.

## Schema

`exohunter schema` read `TAP_SCHEMA.columns`: **120 tables, 5,459 columns** under `gaiadr4.*` (see [gaia_dr4_schema.md](gaia_dr4_schema.md)).

- The archive's binary VOTable contains non-ASCII characters in `char` fields, which astropy cannot read. The pipeline therefore requests `FORMAT=votable_plain` (XML TABLEDATA). The first binary file stays in `data/raw/gaia/tap_schema/gaiadr4.vot`, unused (rule 3: no modification).
- The archive returns some column names in upper case (`SOURCE_ID`). The pipeline lower-cases them on reading.

## Useful tables

| Table | Finding |
| --- | --- |
| `gaiadr4.vari_planetary_transit` | 1,007 rows (`SELECT COUNT(*)`). Columns: `source_id`, `solution_id`, `transit_period` (d), `transit_reference_time` (d), `transit_depth` (mmag), `transit_duration` (d), `num_in_transit`. |
| `gaiadr4.gaia_exoplanet_candidates` | Columns: `source_id`, `gaia_candidate_id` (Gaia-TROI/ASOI/RVOI-…), `gaia_confirmed_id`, `known_system`, `origin`, `solution_type`, `comments`. Joining with `vari_planetary_transit` gives 1,010 rows for 1,007 sources. |
| `gaiadr4.all_source_photometry` | Per-source statistics only (means, numbers of epochs, variability indices); **no per-epoch series**. |
| `gaiadr4.dr3_neighbourhood` | Exists: `source_id`, `dr3_source_id`, `angular_distance` (mas), `magnitude_difference`, `proper_motion_propagation`, `probable_match`. |

Statistics of `vari_planetary_transit`: `transit_reference_time` between 2,331.3 and 3,161.8 d; `transit_period` between 0.50 and 96.1 d; `num_in_transit` mean 13.1, minimum 3.

## Origin of the dates

The DR4 documentation (`vari_planetary_transit` page and `epoch_photometry` page) gives: "Barycentric JD in TCB − 2 455 197.5 (day)". The `transit_reference_time` values (2016-05 to 2018-08 with this origin) do fall within the 2014-07 → 2020-01 observing window. `gaia.time_zero_point_jd = 2455197.5`.

## Selection of the 362 new candidates

No column marks the paper's group. Trials (join of `vari_planetary_transit` × `gaia_exoplanet_candidates`):

| Filter | Sources |
| --- | --- |
| `known_system = ''` | 490 |
| … and `comments` ≠ `REJECTED` | 414 |
| … and `comments` empty (neither REJECTED nor REVIEW) | 411 |

The paper (Binnenfeld et al. 2026) obtains 448 − 86 = 362 with its own crossmatch against the published transit catalogues; the ESA page announces 488 new detections. **The list of 362 must come from the paper's table** (CDS or appendix), supplied as CSV via `query.id_list`.

## Per-epoch photometry (DataLink)

DR4 documentation: `EPOCH_PHOTOMETRY` product, `RELEASE=Gaia DR4`, one row per pass through the field, per-band columns (`g_obs_time`, `g_mag`, `g_flux`, `bp_*`, `rp_*`, flags `transit_proc_flags`, `phot_ccd_proc_flags`); a rejected flux is NaN. Limit: 50 sources per call when anonymous.

**Not verified live**: the server `https://gea.esac.esa.int/data-server/data` cut the connection (`Connection reset by peer`) twice, in a direct call and via astroquery. The DataLink code follows the documentation and is tested offline; it still has to be validated on a real response (zip or VOTable format, exact column names).

## Real phase 0 trial (campaign P2, 10 sources)

- `exohunter ingest --campaign gaia_dr4_transits --limit 10 --no-epochs`: list (1,007 rows, 10 kept), `gaia_source` (10 rows), 10 candidates registered; `t0` converted to BJD_TDB.
- Same command with `EXOHUNTER_OFFLINE=1`: same files, same fingerprints, 0 new candidates.
- `exohunter crossmatch`: 10 / 10 `unique`, separations 0.001–0.004″ after propagation J2017.5 → J2000, |ΔG| ≤ 0.014 mag.
- Runs marked `uncommitted-dirty`: the repository had no commit yet.

## Astrometric series and radial velocities (DataLink, documentation)

Data models read from the DR4 documentation (not yet on a real response):

- `EPOCH_ASTROMETRY`: one row per pass, arrays over 10 CCDs (SM, AF1–AF9): `obs_time_tcb`, `centroid_pos_al`, `centroid_pos_error_al`, `scan_pos_angle`, `parallax_factor_al`, `used_by_agis_al`, with reference `ra0`/`dec0` and `obs_time_bary_corr`.
- `EPOCH_PARAMETERS_RVS_SINGLE`: `obs_time_rv`, `radial_velocity`, `radial_velocity_error`, `rv_validity_flag`, `rv_invalid_reason` bits.

New DataLink trial on the evening of 5 December 2026: connection still cut (`curl` code 56). In the pipeline, a DataLink failure makes the affected tests "inconclusive" (reason written in `notes`) without stopping the step; the same applies if a grouped TAP query or a novelty catalogue does not respond. A table or column missing from the schema remains a blocking error (a configuration problem, not a service problem).

## First full trial on real data (5–6 December 2026, 10 sources of campaign P2)

The first 10 sources of `vari_planetary_transit` (by `source_id`); TESS: 3 to 8 sectors per star (1.7 GB in cache).

**Periods.** The full TESS search recovers the published period of 8 of the 9 known planets in the sample (HAT-P-25: 3.65278 d versus 3.65281; HAT-P-52: 2.75358 versus 2.7536; HAT-P-47: 4.7322 versus 4.73217; TOI-4535: 4.09847 versus 4.09847; TOI-3675, TOI-3682, TOI-5330, CTOI 343813363.01). The exception is the multiple system TOI-6293 (13.37 d and 405 d). **The Gaia DR4 `transit_period` is an alias for 7 of these 9 planets** (e.g. HAT-P-25: 0.65926 d in DR4); the ingestion faithfully copies the archive (checked on the raw file). A hypothesis of an alias due to Gaia's scanning (≈ 63 d) only explains 1 or 2 cases: not retained.

**Fixes made after the trial.**
- The guided search "succeeded" on aliases of the wrong Gaia period (pieces of folded transits). The full TESS search now decides when it sees a significant signal (SDE ≥ 9); the retained ephemeris is recorded (test `tess_ephemeris`) and is used by the following tests, including the folding of the Gaia data.
- Odd/even test: false failure on TOI-5330 (3.5 σ) caused by mixing sectors with different depths (SPOC, TESS-SPOC, QLP); sector by sector, the difference changes sign (0.2 σ once combined). The test now compares odd and even transits within each sector.
- Centroid: the shifts were averaged in pixels although the orientation changes from one sector to the next; they are now combined on the sky (east, north). TOI-5330 keeps a 13″ shift towards the south-west in the 4 sectors (4.3 σ), in the direction of a neighbour 20 times brighter (G = 9.6, at 45″): probable bias of the flux-weighted centroid. A shift pointing towards a brighter neighbour now gives "inconclusive"; a PSF fit would be needed to settle it.
- Full TLS search: limited to 40 days and parallelised (≈ 26 s per star instead of more than 10 min).
- DataLink: circuit breaker after 2 failures per step.

**Characterisation.** HAT-P-25 b: Rp/R★ = 0.129, b = 0.48, i = 87.2°, Rp = 1.26 R_J, Teq = 1,142 K; fitted stellar density consistent with Gaia (0.4 σ). Published values quoted from memory, to be checked: Rp/R★ ≈ 0.128, i ≈ 87.6°, Rp ≈ 1.19 R_J, Teq ≈ 1,180 K.

**Novelty.** EH-000003 (no transit in TESS, LEO-Vetter: false alarm) is a rotational variable in VSX: the Gaia "transit" is probably due to starspots.

**Services (6 December 2026).** Gaia DataLink: connection still cut. NASA Exoplanet Archive: Cloudflare page (HTTP 403) for automated clients; not worked around. CDS: `vizier.cds.unistra.fr` and `simbad.cds.unistra.fr` return 404 on all pages; VizieR goes through the official mirror `vizier.cfa.harvard.edu` (setting `novelty.vizier_server`), the SIMBAD mirror does not respond.

**Replacing the NASA Exoplanet Archive** with exoplanet.eu (Paris Observatory TAP, `http://voparis-tap-planeto.obspm.fr/tap/sync`, table `exoplanet.epn_core`; HTTPS refused by this server). Schema read from `TAP_SCHEMA` (`target_name`, `star_name`, `ra`, `dec`, `period`, `detection_type`, `publication_status`). Trial on the 10 sources: HAT-P-25 b, HAT-P-47 b, HAT-P-52 b, K2-30 b (= TOI-4535) and TOI-3682 Ab found again with their published periods.

## Still to verify

- List of the 362 (paper's table).
- Real DataLink response (`EPOCH_PHOTOMETRY`, `EPOCH_ASTROMETRY`, `EPOCH_PARAMETERS_RVS_SINGLE`), exact BP/RP column names, then the "3 periods to 0.1%" gate.
- Identifier crossmatch route (`dr3_neighbourhood` → `gaiadr3.dr2_neighbourhood` → TIC): written and tested offline, not yet run on the archive.
- Format of the ExoFOP CTOI submission and column names of the CTOI CSV.
- Total volume of the per-epoch tables ("62 TB" not found).

## Gaia DataLink repaired (6 December 2026)

The cause of the failures was not an outage: the server now answers with a 500 error whose message says "The 'INDIVIDUAL' data structure has been deprecated - use 'DATAMODEL_STANDARD' instead" (same response for DR3). With `DATA_STRUCTURE=DATAMODEL_STANDARD` (setting `gaia.epoch_photometry.datalink_data_structure`), the three products respond in VOTable in 30 to 40 s.

Columns read on the real HAT-P-25 files (source 111322601672419712):

- `EPOCH_PHOTOMETRY`: one row per pass, `g_obs_time`, `g_mag`, `bp_obs_time`, `bp_mag`, `rp_obs_time`, `rp_mag` (and flux, flags). Confirms the configuration.
- `EPOCH_ASTROMETRY`: one row per pass, per-CCD arrays (`obs_time_tcb` in ns, `centroid_pos_al`, `centroid_pos_error_al`, `scan_pos_angle`, `used_by_agis_al`); `ra0`/`dec0` are table parameters, not columns.
- `EPOCH_PARAMETERS_RVS_SINGLE`: `obs_time_rv`, `radial_velocity`, `radial_velocity_error`, `rv_validity_flag`.

Gaia test results on HAT-P-25 at the TESS period: radial velocities "pass" (49 valid measurements, companion above 0.0062 solar masses excluded at 95%); photocentre "not applicable" (2 in-transit epochs); colour "pass" (G, BP, RP depths consistent). These files are used as tests (`tests/fixtures/real/`).
