# Schéma réel de Gaia DR4 (découvert automatiquement)

> Généré par `exohunter schema` à partir de `TAP_SCHEMA.columns`. Ne pas modifier à la main.
> Fichier source : `data/raw/gaia/tap_schema/gaiadr4-votable_plain.vot` — SHA-256 `6b94171dcb2f39d6258b610e46b1d2e8c0cd4997f0b2ec260f4e65094511dd6c`.
> Téléchargé le 2026-12-05T20:32:27.159628+00:00 ; généré le 2026-12-05T20:32:27.373316+00:00.

120 tables, 5459 colonnes.

## Tables

- [`gaiadr4.alerts_mixedin_sourceids`](#gaiadr4alerts_mixedin_sourceids) (3)
- [`gaiadr4.all_source_astrometry`](#gaiadr4all_source_astrometry) (96)
- [`gaiadr4.all_source_flags`](#gaiadr4all_source_flags) (35)
- [`gaiadr4.all_source_match`](#gaiadr4all_source_match) (8)
- [`gaiadr4.all_source_photometry`](#gaiadr4all_source_photometry) (110)
- [`gaiadr4.all_source_rvs`](#gaiadr4all_source_rvs) (101)
- [`gaiadr4.ap_chem`](#gaiadr4ap_chem) (223)
- [`gaiadr4.ap_class`](#gaiadr4ap_class) (32)
- [`gaiadr4.ap_class_ir`](#gaiadr4ap_class_ir) (22)
- [`gaiadr4.ap_emission`](#gaiadr4ap_emission) (71)
- [`gaiadr4.ap_hot`](#gaiadr4ap_hot) (27)
- [`gaiadr4.ap_rvs`](#gaiadr4ap_rvs) (99)
- [`gaiadr4.ap_rvs_epoch`](#gaiadr4ap_rvs_epoch) (145)
- [`gaiadr4.ap_xp`](#gaiadr4ap_xp) (132)
- [`gaiadr4.ap_xp_epoch`](#gaiadr4ap_xp_epoch) (9)
- [`gaiadr4.ap_xp_supp`](#gaiadr4ap_xp_supp) (242)
- [`gaiadr4.asteroid_family_proper_elements`](#gaiadr4asteroid_family_proper_elements) (8)
- [`gaiadr4.astrometric_satellite_detections`](#gaiadr4astrometric_satellite_detections) (16)
- [`gaiadr4.astrometric_satellite_phys_model`](#gaiadr4astrometric_satellite_phys_model) (22)
- [`gaiadr4.bam_observation`](#gaiadr4bam_observation) (9)
- [`gaiadr4.bh_two_body_orbit`](#gaiadr4bh_two_body_orbit) (75)
- [`gaiadr4.bright_source_astrometry`](#gaiadr4bright_source_astrometry) (62)
- [`gaiadr4.commanded_scan_law`](#gaiadr4commanded_scan_law) (17)
- [`gaiadr4.crowded_field_coverage_map`](#gaiadr4crowded_field_coverage_map) (5)
- [`gaiadr4.crowded_field_image_summary`](#gaiadr4crowded_field_image_summary) (16)
- [`gaiadr4.crowded_field_source`](#gaiadr4crowded_field_source) (83)
- [`gaiadr4.crowded_field_source_environment_match`](#gaiadr4crowded_field_source_environment_match) (7)
- [`gaiadr4.dr3_neighbourhood`](#gaiadr4dr3_neighbourhood) (6)
- [`gaiadr4.frame_rotator_source`](#gaiadr4frame_rotator_source) (6)
- [`gaiadr4.gaia_crf4`](#gaiadr4gaia_crf4) (8)
- [`gaiadr4.gaia_crf4_external_names`](#gaiadr4gaia_crf4_external_names) (4)
- [`gaiadr4.gaia_exoplanet_candidates`](#gaiadr4gaia_exoplanet_candidates) (7)
- [`gaiadr4.gaia_gap`](#gaiadr4gaia_gap) (10)
- [`gaiadr4.gaia_source`](#gaiadr4gaia_source) (123)
- [`gaiadr4.gaia_source_environment`](#gaiadr4gaia_source_environment) (33)
- [`gaiadr4.gaia_source_simulation`](#gaiadr4gaia_source_simulation) (33)
- [`gaiadr4.galaxy_candidates`](#gaiadr4galaxy_candidates) (60)
- [`gaiadr4.galaxy_morphology_input_list`](#gaiadr4galaxy_morphology_input_list) (3)
- [`gaiadr4.gbms`](#gaiadr4gbms) (70)
- [`gaiadr4.gbms_multiples`](#gaiadr4gbms_multiples) (6)
- [`gaiadr4.gbms_selection_function`](#gaiadr4gbms_selection_function) (5)
- [`gaiadr4.gbot_observation`](#gaiadr4gbot_observation) (15)
- [`gaiadr4.grav_lens_combination`](#gaiadr4grav_lens_combination) (10)
- [`gaiadr4.grav_lens_component`](#gaiadr4grav_lens_component) (31)
- [`gaiadr4.grav_lens_input_list`](#gaiadr4grav_lens_input_list) (3)
- [`gaiadr4.grav_lens_observation`](#gaiadr4grav_lens_observation) (23)
- [`gaiadr4.grav_lens_outlier`](#gaiadr4grav_lens_outlier) (15)
- [`gaiadr4.grav_lens_redshift`](#gaiadr4grav_lens_redshift) (21)
- [`gaiadr4.gum_galaxy`](#gaiadr4gum_galaxy) (21)
- [`gaiadr4.gum_mw`](#gaiadr4gum_mw) (45)
- [`gaiadr4.gum_qso`](#gaiadr4gum_qso) (19)
- [`gaiadr4.gum_sn`](#gaiadr4gum_sn) (23)
- [`gaiadr4.interstellar_medium_params`](#gaiadr4interstellar_medium_params) (45)
- [`gaiadr4.interstellar_medium_spectra`](#gaiadr4interstellar_medium_spectra) (8)
- [`gaiadr4.lmc_smc_members`](#gaiadr4lmc_smc_members) (111)
- [`gaiadr4.m31_m33_members`](#gaiadr4m31_m33_members) (92)
- [`gaiadr4.nearest_stars_dynamics`](#gaiadr4nearest_stars_dynamics) (139)
- [`gaiadr4.nss_acceleration_astro`](#gaiadr4nss_acceleration_astro) (62)
- [`gaiadr4.nss_acceleration_astro_supp`](#gaiadr4nss_acceleration_astro_supp) (62)
- [`gaiadr4.nss_masses`](#gaiadr4nss_masses) (17)
- [`gaiadr4.nss_masses_supp`](#gaiadr4nss_masses_supp) (17)
- [`gaiadr4.nss_multiple_orbits`](#gaiadr4nss_multiple_orbits) (121)
- [`gaiadr4.nss_multiple_orbits_supp`](#gaiadr4nss_multiple_orbits_supp) (121)
- [`gaiadr4.nss_multiplicity`](#gaiadr4nss_multiplicity) (4)
- [`gaiadr4.nss_non_linear_spectro`](#gaiadr4nss_non_linear_spectro) (42)
- [`gaiadr4.nss_orbital_alternative_validation_criteria_k1_a0`](#gaiadr4nss_orbital_alternative_validation_criteria_k1_a0) (31)
- [`gaiadr4.nss_orbital_alternative_validation_criteria_k1_a23`](#gaiadr4nss_orbital_alternative_validation_criteria_k1_a23) (17)
- [`gaiadr4.nss_orbital_alternative_validation_criteria_k2_a0`](#gaiadr4nss_orbital_alternative_validation_criteria_k2_a0) (29)
- [`gaiadr4.nss_resolved_pair`](#gaiadr4nss_resolved_pair) (91)
- [`gaiadr4.nss_resolved_pair_supp`](#gaiadr4nss_resolved_pair_supp) (91)
- [`gaiadr4.nss_two_body_orbit`](#gaiadr4nss_two_body_orbit) (114)
- [`gaiadr4.nss_two_body_orbit_supp`](#gaiadr4nss_two_body_orbit_supp) (114)
- [`gaiadr4.nss_vim_fl`](#gaiadr4nss_vim_fl) (34)
- [`gaiadr4.oa_neuron_information`](#gaiadr4oa_neuron_information) (74)
- [`gaiadr4.oa_neuron_xp_spectra`](#gaiadr4oa_neuron_xp_spectra) (8)
- [`gaiadr4.onboard_detection_af_xp`](#gaiadr4onboard_detection_af_xp) (11)
- [`gaiadr4.onboard_detection_rvs`](#gaiadr4onboard_detection_rvs) (11)
- [`gaiadr4.onboard_sso_af_detection`](#gaiadr4onboard_sso_af_detection) (15)
- [`gaiadr4.optical_pair`](#gaiadr4optical_pair) (5)
- [`gaiadr4.qso_candidates`](#gaiadr4qso_candidates) (59)
- [`gaiadr4.qso_morphology_input_list`](#gaiadr4qso_morphology_input_list) (3)
- [`gaiadr4.resolved_pair_orbit`](#gaiadr4resolved_pair_orbit) (58)
- [`gaiadr4.rv_combined_orbital_solutions`](#gaiadr4rv_combined_orbital_solutions) (59)
- [`gaiadr4.rv_constrained_multiple_systems`](#gaiadr4rv_constrained_multiple_systems) (186)
- [`gaiadr4.rv_constrained_single_systems`](#gaiadr4rv_constrained_single_systems) (92)
- [`gaiadr4.rvs_transit_description`](#gaiadr4rvs_transit_description) (8)
- [`gaiadr4.rvs_two_body_orbit`](#gaiadr4rvs_two_body_orbit) (21)
- [`gaiadr4.science_alerts`](#gaiadr4science_alerts) (4)
- [`gaiadr4.spurious_signal`](#gaiadr4spurious_signal) (38)
- [`gaiadr4.sso_alerts`](#gaiadr4sso_alerts) (3)
- [`gaiadr4.sso_observation`](#gaiadr4sso_observation) (53)
- [`gaiadr4.sso_reflectance_spectrum`](#gaiadr4sso_reflectance_spectrum) (7)
- [`gaiadr4.sso_source`](#gaiadr4sso_source) (40)
- [`gaiadr4.synthetic_photometry_gspc`](#gaiadr4synthetic_photometry_gspc) (62)
- [`gaiadr4.total_galactic_extinction_map`](#gaiadr4total_galactic_extinction_map) (13)
- [`gaiadr4.total_galactic_extinction_map_opt`](#gaiadr4total_galactic_extinction_map_opt) (10)
- [`gaiadr4.training_sources_dsc`](#gaiadr4training_sources_dsc) (5)
- [`gaiadr4.training_sources_uca_oa`](#gaiadr4training_sources_uca_oa) (4)
- [`gaiadr4.uca_neuron_information`](#gaiadr4uca_neuron_information) (28)
- [`gaiadr4.uca_neuron_xp_spectra`](#gaiadr4uca_neuron_xp_spectra) (7)
- [`gaiadr4.vari_agn`](#gaiadr4vari_agn) (27)
- [`gaiadr4.vari_cepheid`](#gaiadr4vari_cepheid) (128)
- [`gaiadr4.vari_classifier_feature`](#gaiadr4vari_classifier_feature) (44)
- [`gaiadr4.vari_classifier_result`](#gaiadr4vari_classifier_result) (54)
- [`gaiadr4.vari_compact_companion`](#gaiadr4vari_compact_companion) (26)
- [`gaiadr4.vari_eclipsing_binary`](#gaiadr4vari_eclipsing_binary) (50)
- [`gaiadr4.vari_flaring_star`](#gaiadr4vari_flaring_star) (37)
- [`gaiadr4.vari_gvd_classifier_feature`](#gaiadr4vari_gvd_classifier_feature) (31)
- [`gaiadr4.vari_long_period_variable`](#gaiadr4vari_long_period_variable) (47)
- [`gaiadr4.vari_microlensing`](#gaiadr4vari_microlensing) (70)
- [`gaiadr4.vari_planetary_transit`](#gaiadr4vari_planetary_transit) (7)
- [`gaiadr4.vari_pms_oscillator`](#gaiadr4vari_pms_oscillator) (11)
- [`gaiadr4.vari_rad_vel_statistics`](#gaiadr4vari_rad_vel_statistics) (20)
- [`gaiadr4.vari_rotation_modulation`](#gaiadr4vari_rotation_modulation) (83)
- [`gaiadr4.vari_rrlyrae`](#gaiadr4vari_rrlyrae) (116)
- [`gaiadr4.vari_short_timescale`](#gaiadr4vari_short_timescale) (9)
- [`gaiadr4.vari_summary`](#gaiadr4vari_summary) (132)
- [`gaiadr4.vari_unsupervised`](#gaiadr4vari_unsupervised) (9)
- [`gaiadr4.vari_yso`](#gaiadr4vari_yso) (12)
- [`gaiadr4.xp_summary`](#gaiadr4xp_summary) (25)

## gaiadr4.alerts_mixedin_sourceids

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `mixed_in_source_id` | long |  | meta.id.assoc | Additional source identifier, if any, associated with the alert |
| `alert_source_id` | long |  | meta.id;meta.main | Primary source identifier associated with the alert |
| `solution_id` | long |  | meta.version | Solution Identifier |

## gaiadr4.all_source_astrometry

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `component_ids` | long |  | meta.id.assoc | Source identifiers for the consolidated components found by SEAPipe |
| `healpix_id` | char |  | pos.healpix | Level 12 HEALPix identification string |
| `consolidated_num_input_cpts` | short |  | meta.number | Number of SEAPipe sources forming each of the components reported |
| `designation` | char |  | meta.id;meta.main | Unique source designation (unique across all Data Releases) |
| `source_ids_sharing_transits` | long |  | meta.id.assoc | Source identifier related to this one in data processing |
| `ra_pmra_corr` | float |  | stat.correlation | Correlation between RA and proper motion in RA |
| `pseudocolour_error` | float | um**-1 | stat.error;em.wavenumber | Standard error of the pseudocolour of the source |
| `ecl_lat` | double | deg | pos.ecliptic.lat | Ecliptic latitude |
| `dec_error` | float | mas | stat.error;pos.eq.dec | Standard error of declination |
| `b` | double | deg | pos.galactic.lat | Galactic latitude |
| `dec` | double | deg | pos.eq.dec;meta.main | Declination |
| `ecl_lon` | double | deg | pos.ecliptic.lon | Ecliptic longitude |
| `l` | double | deg | pos.galactic.lon | Galactic longitude |
| `pmdec` | double | mas.yr**-1 | pos.pm;pos.eq.dec | Proper motion in declination direction |
| `pmdec_error` | float | mas.yr**-1 | stat.error;pos.pm;pos.eq.dec | Standard error of proper motion in declination direction |
| `pmra` | double | mas.yr**-1 | pos.pm;pos.eq.ra | Proper motion in right ascension direction |
| `pmra_error` | float | mas.yr**-1 | stat.error;pos.pm;pos.eq.ra | Standard error of proper motion in right ascension direction |
| `ra_error` | float | mas | stat.error;pos.eq.ra | Standard error of right ascension |
| `ref_epoch` | double | yr | meta.ref;time.epoch | Reference epoch |
| `rv_used_in_astrometry` | float | km.s**-1 | spect.dopplerVeloc.opt;em.opt.I | Assumed radial velocity used in the astrometric solution |
| `ra` | double | deg | pos.eq.ra;meta.main | Right ascension |
| `ipd_gof_harmonic_phase` | float | deg | pos.posAng;stat.value | Phase of the IPD GoF versus position angle of scan |
| `astrometric_n_obs_al` | short |  | meta.number | Total number of observations in the along-scan (AL) direction |
| `ipd_frac_odd_win` | short |  | stat.value | Percent of transits with truncated windows or multiple gate |
| `duplicated_source` | boolean |  | meta.code.status | Source with multiple source identifiers |
| `ipd_frac_high_gof` | short |  | stat.value | Percent of successful-IPD windows with only one peak but high GoF |
| `dec_pseudocolour_corr` | float |  | stat.correlation;em.wavenumber;pos.eq.dec | Correlation between declination and pseudocolour |
| `in_gaia_source` | boolean |  | meta.code.status | Flag indicating presence in the main Gaia source catalogue |
| `astrometric_duplicate_source_id` | long |  | meta.id | Duplicate source identifier |
| `dec_pmra_corr` | float |  | stat.correlation | Correlation between declination and proper motion in right ascension |
| `astrometric_n_good_obs_al` | short |  | meta.number | Number of good observations in the along-scan (AL) direction |
| `healpix29` | long |  | pos.healpix | Level 29 HEALPix index for HATS |
| `astrometric_sigma5d_max` | float | mas | stat;pos.errorEllipse | The longest semi-major axis of the 5-d error ellipsoid |
| `astro_pipeline` | short |  | meta.code.status | Pipeline module that provided the astrometry for this source |
| `astrometric_matched_transits` | short |  | meta.number | Matched FOV transits used in the AGIS solution |
| `astrometric_primary_flag` | boolean |  | meta.code | Primary or secondary |
| `ipd_gof_harmonic_amplitude` | float |  | stat.value | Amplitude of the IPD GoF versus position angle of scan |
| `blended` | short |  | meta.code.status | Source update flag indicating use of blended transits |
| `ipd_frac_multi_peak` | short |  | stat.value | Percent of successful-IPD windows with more than one peak |
| `astrometric_gof_al` | float |  | stat.fit.goodness | Goodness of fit statistic of model wrt along-scan observations |
| `astrometric_excess_noise` | float | mas | stat.value | Rescaled excess noise of the source |
| `dec_parallax_corr` | float |  | stat.correlation | Correlation between declination and parallax |
| `matched_multi_peak_transits` | short |  | meta.number | Number of transits matched having more than one DIPD peak |
| `astrometric_chi2_al` | float |  | stat.fit.chi2 | AL chi-square value |
| `dec_pmdec_corr` | float |  | stat.correlation | Correlation between declination and proper motion in declination |
| `astrometric_n_obs_ac` | short |  | meta.number | Total number of observations in the across-scan (AC) direction |
| `astrometric_params` | short |  | meta.code.class | Bitwise code describing which astrometric parameters are provided |
| `blended_transits` | short |  | meta.number | Number of transits where this source blended with another source |
| `parallax` | double | mas | pos.parallax.trig | Parallax |
| `matched_semesters` | short |  | meta.number | Number of semesters having at least one peak matched |
| `matched_transits` | short |  | meta.number | Number of transits matched to this source |
| `matched_transits_sso` | short |  | meta.number | Number of transits that are also matched to a Solar System Object |
| `mean_parallax_factor_al` | float |  | arith.factor;pos.parallax | Mean Parallax factor AL |
| `nu_eff_used_in_astrometry` | float | um**-1 | em.wavenumber;em.opt | Effective wavenumber of the source used in the astrometric solution |
| `num_components` | short |  | meta.number | The number of consolidated components found by SEAPipe |
| `parallax_error` | float | mas | stat.error;pos.parallax.trig | Standard error of parallax |
| `parallax_over_error` | float |  | stat.snr;pos.parallax.trig | Parallax divided by its standard error |
| `parallax_pmdec_corr` | float |  | stat.correlation | Correlation between parallax and proper motion in declination |
| `parallax_pmra_corr` | float |  | stat.correlation | Correlation between parallax and proper motion in right ascension |
| `parallax_pseudocolour_corr` | float |  | stat.correlation;em.wavenumber;pos.parallax | Correlation between parallax and pseudocolour |
| `pm` | float | mas.yr**-1 | pos.pm;pos.eq | Total proper motion |
| `pmdec_pseudocolour_corr` | float |  | stat.correlation;em.wavenumber;pos.pm;pos.eq.dec | Correlation between proper motion in declination and pseudocolour |
| `pmra_pmdec_corr` | float |  | stat.correlation | Correlation between proper motion in RA and proper motion in Dec |
| `pmra_pseudocolour_corr` | float |  | stat.correlation;em.wavenumber;pos.pm;pos.eq.ra | Correlation between proper motion in right asension and pseudocolour |
| `pseudocolour` | float | um**-1 | em.wavenumber | Astrometrically estimated pseudocolour of the source |
| `ra_dec_corr` | float |  | stat.correlation | Correlation between right ascension and declination |
| `random_index_as` | long |  | meta.code | Random index for use when selecting subsets |
| `ra_parallax_corr` | float |  | stat.correlation | Correlation between right ascension and parallax |
| `ra_pmdec_corr` | float |  | stat.correlation | Correlation between right ascension and proper motion in declination |
| `ra_pseudocolour_corr` | float |  | stat.correlation;em.wavenumber;pos.eq.ra | Correlation between right ascension and pseudocolour |
| `raw_g_mean_mag` | float | mag | phot.mag;em.opt | Approximate G magnitude |
| `scan_direction_mean_k1` | float | deg | pos.posAng;stat.mean | Mean position angle of scan directions across the source |
| `scan_direction_mean_k2` | float | deg | pos.posAng;stat.mean | Mean position angle of scan directions across the source |
| `scan_direction_mean_k3` | float | deg | pos.posAng;stat.mean | Mean position angle of scan directions across the source |
| `scan_direction_mean_k4` | float | deg | pos.posAng;stat.mean | Mean position angle of scan directions across the source |
| `scan_direction_strength_k1` | float |  | stat.value | Degree of concentration of scan directions across the source |
| `scan_direction_strength_k2` | float |  | stat.value | Degree of concentration of scan directions across the source |
| `scan_direction_strength_k3` | float |  | stat.value | Degree of concentration of scan directions across the source |
| `scan_direction_strength_k4` | float |  | stat.value | Degree of concentration of scan directions across the source |
| `sea_max_gap` | float | deg | phys.angSize;stat.max | Maximum angular gap between useable transits of SEAPipe |
| `sea_num_components` | int |  | meta.number | Number of components for which parameters are provided |
| `sea_num_detections` | int |  | meta.number | Number of components found by the image segregation |
| `sea_num_transits` | int |  | meta.number | Number of transits which were useable by SEAPipe |
| `sea_power_fraction` | float |  | arith.factor;phot.flux | Fraction of the larger aperture above detection threshold in SEAPipe |
| `sea_power_ratio` | float |  | phot.flux;arith.ratio | Ratio between the flux levels measured in two apertures by SEAPipe |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `spurious_class` | short |  | meta.code.status | Bitwise code indicating the spurious category for this source |
| `verified_transits` | short |  | meta.number | Number of processable transits matched to this source |
| `visibility_periods_used` | short |  | meta.number | Number of visibility periods used in Astrometric solution |
| `which_matched_semesters` | int |  | meta.number | Bitwise info on which semesters have at least one matched peak |
| `quality_flag` | short |  | meta.code.qual | Bitwise code indicating the quality of the astrometry of this source |
| `ruwe` | float |  | stat.error | Renormalised unit weight error |
| `sea_env_flag` | short |  | meta.code | Flag indicating the nature of the source environment |
| `source_id` | long |  | meta.id;meta.main | Source Identifier |
| `tentative_parallax_bias` | double | mas | stat.error.sys;pos.parallax.trig | Parallax bias correction |
| `unreliable_astrometry` | boolean |  | meta.code.status | Unreliable AGIS astrometry |

## gaiadr4.all_source_flags

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `designation` | char |  | meta.id;meta.main | Unique source designation (unique across all Data Releases) |
| `phot_variable_best_class` | char |  | meta.code.class | Photometric best variability class |
| `phot_variable_flag` | char |  | meta.code;src.var | Photometric variability flag |
| `has_all_source_rvs_rv` | boolean |  | meta.code.status | Flag indicating the availability of mean RV obtained from RVS |
| `has_all_source_rvs_vbroad` | boolean |  | meta.code.status | Flag indicating the availability of mean vbroad obtained from RVS |
| `has_epoch_astrometry` | boolean |  | meta.code.status | Flag indicating the availability of epoch astrometry |
| `has_epoch_image` | boolean |  | meta.code.status | Flag indicating the availability of epoch images |
| `has_epoch_photometry` | boolean |  | meta.code.status | Flag indicating the availability of epoch photometry |
| `has_epoch_rv` | boolean |  | meta.code.status | Flag indicating the availability of epoch radial velocity |
| `has_epoch_rvs` | short |  | meta.code.status | Flag indicating the availability of epoch RVS spectrum |
| `has_epoch_xp` | boolean |  | meta.code.status | Flag indicating the availability of epoch BP/RP spectrum |
| `has_mcmc_gspphot` | boolean |  | meta.code.status | Flag indicating the availability of GSP-Phot MCMC samples |
| `has_residual_image` | boolean |  | meta.code.status | Flag indicating presence of reconstructed 2d image data |
| `has_rvs` | short |  | meta.code.status | Flag indicating the availability of mean RVS spectrum |
| `has_xp` | boolean |  | meta.code.status | Flag indicating the availability of mean BP/RP spectrum |
| `in_ap_chem` | boolean |  | meta.code.status | Flag indicating the availability of chemo astrophysical parameters |
| `in_ap_class` | boolean |  | meta.code.status | Flag for class astrophysical parameters from a Gaia-only processing |
| `in_ap_class_ir` | boolean |  | meta.code.status | Flag for class astrophysical parameters from a Gaia+IR processing |
| `in_ap_emission` | boolean |  | meta.code.status | Flag for emission star astrophysical parameters |
| `in_ap_hot` | boolean |  | meta.code.status | Flag for hot star astrophysical parameters |
| `in_ap_rvs` | boolean |  | meta.code.status | Flag indicating the availability of RVS astrophysical parameters |
| `in_ap_rvs_epoch` | boolean |  | meta.code.status | Flag for RVS epoch astrophysical parameters |
| `in_ap_xp` | boolean |  | meta.code.status | Flag indicating the availability of XP astrophysical parameters |
| `in_ap_xp_epoch` | boolean |  | meta.code.status | Flag for XP epoch astrophysical parameters |
| `in_ap_xp_supp` | boolean |  | meta.code.status | Flag for supplementary astrophysical parameters |
| `in_gaia_source` | boolean |  | meta.code.status | Flag indicating presence in the main Gaia source catalogue |
| `in_galaxy_candidates` | boolean |  | meta.code.status | Flag indicating presence in the galaxy candidates table |
| `in_qso_candidates` | boolean |  | meta.code.status | Flag indicating presence in the QSO candidates table |
| `lens_num_components` | int |  | meta.number | Number of components found in the lens candidates table |
| `non_single_star` | short |  | meta.code.status | Flag indicating presence in the various Non-Single Star tables |
| `phot_variable_score` | float |  | meta.code.status | Photometric variability score between 0 and 1 |
| `random_index_as` | long |  | meta.code | Random index for use when selecting subsets |
| `sea_env_flag` | short |  | meta.code | Flag indicating the nature of the source environment |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `source_id` | long |  | meta.id;meta.main | Source Identifier |

## gaiadr4.all_source_match

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `rule` | char |  | meta.note | Rule applied to the astrometric solution selection for this source |
| `winner` | char |  | meta.note | Match winner |
| `astrometric_error_ratio` | float |  | stat.error;arith.ratio | Ratio between the combined astrometric errors |
| `cf_source_id` | long |  | meta.id.cross | Unique source identifier for crowded fields |
| `sea_source_id` | long |  | meta.id.cross | Unique source identifier for Gaia Source Environment (SEA) |
| `separation` | float | mas | pos.angDistance | Distance between sources |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `source_id` | long |  | meta.id;meta.main | Unique source identifier for IDU-AGIS |

## gaiadr4.all_source_photometry

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `phot_proc_flag` | short |  | meta.code.status | Source-level processing information |
| `colour_params` | float |  | stat.param | Colour parameters used to calibrate the epoch photometry |
| `designation` | char |  | meta.id;meta.main | Unique source designation (unique across all Data Releases) |
| `phot_g_n_cal` | int |  | meta.number | Number of calibrated epochs for the G band |
| `bp_g` | float | mag | phot.color;em.opt.B;em.opt | BP - G colour |
| `bp_rp` | float | mag | phot.color;em.opt.B;em.opt.R | BP - RP colour |
| `col_const_prob` | float |  | stat.probability | Colour constancy probability |
| `correlation_metric_diag_dist` | float | deg | stat.correlation | Correlation metric diagonal distance for the G, BP and RP photometry |
| `correlation_metric_r` | float |  | stat.correlation | Correlation metric R for the G, BP and RP photometry |
| `g_rp` | float | mag | phot.color;em.opt;em.opt.R | G - RP colour |
| `in_gaia_source` | boolean |  | meta.code.status | Flag indicating presence in the main Gaia source catalogue |
| `nu_eff` | float | um**-1 | em.wavenumber;em.opt | Effective wavenumber |
| `nu_eff_error` | float | um**-1 | stat.error;em.wavenumber;em.opt | Uncertainty on the effective wavenumber |
| `num_noisy_ccd` | short |  | meta.number | Number of noisy G-band CCD transits |
| `phot_bp_abbe_value` | float |  | stat.value;phot.flux;em.opt.B | Abbé value for the BP band |
| `phot_bp_const_prob` | float |  | stat.probability;phot.flux;em.opt.B | Constant source probability for the BP band |
| `phot_bp_flux_kurtosis` | float |  | stat.value;phot.flux;em.opt.B | Measure of the kurtosis of the flux distribution for the BP band |
| `phot_bp_flux_skewness` | float |  | stat.value;phot.flux;em.opt.B | Measure of the skewness of the flux distribution for the BP band |
| `phot_bp_flux_uwv` | double |  | stat.value;phot.flux;em.opt.B | Unit weight variance of fluxes for the BP-band |
| `phot_bp_harmonic_amplitude` | float |  | stat.value;phot.flux;em.opt.B | Amplitude of BP photometric residual versus position angle of scan |
| `phot_bp_harmonic_phase` | float | deg | stat.value;phot.flux;em.opt.B | Phase of BP photometric residual versus position angle of scan |
| `phot_bp_mean_flux_over_error` | float |  | stat.snr;phot.flux;em.opt.B | Integrated BP mean flux divided by its error |
| `phot_bp_mean_mag` | float | mag | phot.mag;em.opt.B | Integrated BP mean magnitude |
| `phot_bp_n_blended_transits` | short |  | meta.number | Number of BP blended transits |
| `phot_bp_n_cal` | int |  | meta.number | Number of calibrated epochs for the BP band |
| `phot_bp_n_contaminated_transits` | short |  | meta.number | Number of BP contaminated transits |
| `phot_bp_n_deblended_transits` | short |  | meta.number | Number of BP deblended transits |
| `phot_bp_neg` | int |  | meta.number | Number of observations with negative fluxes for the BP band |
| `phot_bp_n_obs` | short |  | meta.number | Number of observations contributing to BP photometry |
| `phot_bp_n_outlier` | int |  | meta.number | Number of rejected observations for the BP band |
| `phot_bp_n_reconstructed_transits` | short |  | meta.number | Number of BP reconstructed transits |
| `phot_bp_n_uncal` | int |  | meta.number | Number of uncalibrated epochs for the BP band |
| `phot_bp_proc_flags` | short |  | meta.code.status | Photometric processing flags in the BP band |
| `phot_bp_stetson_index` | float |  | stat.value;phot.flux;em.opt.B | Stetson variability index for the BP band |
| `phot_g_abbe_value` | float |  | stat.value;phot.flux;em.opt | Abbé value for the G band |
| `phot_g_const_prob` | float |  | stat.probability;phot.flux;em.opt | Constant source probability for the G band |
| `phot_g_flux_kurtosis` | float |  | phot.flux;stat.param | Measure of the kurtosis of the flux distribution for the G band |
| `phot_g_flux_skewness` | float |  | phot.flux;stat.param | Measure of the skewness of the flux distribution for the G band |
| `phot_g_flux_uwv` | double |  | stat.variance;phot.flux;em.opt | Unit weight variance of fluxes for the G band |
| `phot_g_harmonic_amplitude` | float |  | stat.value;phot.flux;em.opt | Amplitude of G photometric residual versus position angle of scan |
| `phot_g_harmonic_phase` | float | deg | stat.value;phot.flux;em.opt | Phase of the G photometric residual versus position angle of scan |
| `phot_g_mean_flux_over_error` | float |  | stat.snr;phot.flux;em.opt | G-band mean flux divided by its error |
| `phot_g_mean_mag` | float | mag | phot.mag;em.opt | G-band mean magnitude |
| `phot_g_n_obs` | short |  | meta.number | Number of observations contributing to G photometry |
| `phot_g_n_outlier` | int |  | meta.number | Number of rejected observations for the G band |
| `phot_g_n_uncal` | int |  | meta.number | Number of uncalibrated epochs for the G band |
| `phot_g_proc_flags` | short |  | meta.code.status | Photometric processing flags in the G band |
| `phot_g_stetson_index` | float |  | stat.value;phot.flux;em.opt | Stetson variability index for the G band |
| `phot_rp_abbe_value` | float |  | stat.value;phot.flux;em.opt.R | Abbe value for the RP band |
| `phot_rp_const_prob` | float |  | stat.value;phot.flux;em.opt.R | Constant source probability for the RP band |
| `phot_rp_flux_kurtosis` | float |  | stat.value;phot.flux;em.opt.R | Measure of the kurtosis of the flux distribution for the RP band |
| `phot_rp_flux_skewness` | float |  | stat.value;phot.flux;em.opt.R | Measure of the skewness of the flux distribution for the RP band |
| `phot_rp_flux_uwv` | double |  | stat.value;phot.flux;em.opt.R | Unit weight variance of fluxes for the RP band |
| `phot_rp_harmonic_amplitude` | float |  | stat.value;phot.flux;em.opt.R | Amplitude of RP photometric residual versus position angle of scan |
| `phot_rp_harmonic_phase` | float | deg | stat.value;phot.flux;em.opt.R | Phase of RP photometric residual versus position angle of scan |
| `phot_rp_mean_flux_over_error` | float |  | stat.snr;phot.flux;em.opt.R | Integrated RP mean flux divided by its error |
| `phot_rp_mean_mag` | float | mag | phot.mag;em.opt.R | Integrated RP mean magnitude |
| `phot_rp_n_blended_transits` | short |  | meta.number | Number of RP blended transits |
| `phot_rp_n_cal` | int |  | meta.number | Number of calibrated epochs for the RP band |
| `phot_rp_n_contaminated_transits` | short |  | meta.number | Number of RP contaminated transits |
| `phot_rp_n_deblended_transits` | short |  | meta.number | Number of RP deblended transits |
| `phot_rp_neg` | int |  | meta.number | Number of observations with negative fluxes for the RP band |
| `phot_rp_n_obs` | short |  | meta.number | Number of observations contributing to RP photometry |
| `phot_rp_n_outlier` | int |  | meta.number | Number of rejected observations for the RP band |
| `phot_rp_n_reconstructed_transits` | short |  | meta.number | Number of RP reconstructed transits |
| `phot_rp_n_uncal` | int |  | meta.number | Number of uncalibrated epochs for the RP band |
| `phot_rp_proc_flags` | short |  | meta.code.status | Photometric processing flags in the RP band |
| `phot_rp_stetson_index` | float |  | stat.value;phot.flux;em.opt.R | Stetson variability index for the RP band |
| `random_index_as` | long |  | meta.code | Random index for use when selecting subsets |
| `raw_g_mean_mag` | float | mag | phot.mag;em.opt | Approximate G magnitude |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `source_id` | long |  | meta.id;meta.main | Source Identifier |
| `unreliable_bp` | boolean |  | meta.code.status | Unreliable BP mean flux |
| `unreliable_g` | boolean |  | meta.code.status | Unreliable G-band mean flux |
| `unreliable_rp` | boolean |  | meta.code.status | Unreliable RP mean flux |
| `bp_integrated_spectrum` | float | 'electron'.s**-1 | phot.flux;em.opt.B | Integral of the BP spectrum |
| `phot_bp_flux_first_quartile` | float | 'electron'.s**-1 | stat.value;phot.flux;em.opt.B | First quartile of the BP-band flux distribution |
| `phot_bp_flux_mad` | float | 'electron'.s**-1 | stat.value;phot.flux;em.opt.B | Median absolute deviation of the BP-band flux distribution |
| `phot_bp_flux_max` | float | 'electron'.s**-1 | stat.value;phot.flux;em.opt.B | Maximum flux value for the BP band |
| `phot_bp_flux_median` | float | 'electron'.s**-1 | phot.flux;stat.median | Median flux in the BP band |
| `phot_bp_flux_min` | float | 'electron'.s**-1 | stat.value;phot.flux;em.opt.B | Minimum flux value for the BP band |
| `phot_bp_flux_standard_deviation` | float | 'electron'.s**-1 | stat.stdev;phot.flux;em.opt.B | Standard deviation of the flux distribution for the BP band |
| `phot_bp_flux_third_quartile` | float | 'electron'.s**-1 | stat.value;phot.flux;em.opt.B | Third quartile of the BP-band flux distribution |
| `phot_bp_mean_flux` | double | 'electron'.s**-1 | phot.flux;em.opt.B | Integrated BP mean flux |
| `phot_bp_mean_flux_error` | float | 'electron'.s**-1 | stat.error;phot.flux;em.opt.B | Error on the integrated BP mean flux |
| `phot_bp_pc05` | float | 'electron'.s**-1 | stat.value;phot.flux;em.opt.B | 5th percentile of the flux distribution for the BP band |
| `phot_bp_pc95` | float | 'electron'.s**-1 | stat.value;phot.flux;em.opt.B | 95th percentile of the flux distribution for the BP band |
| `phot_g_flux_first_quartile` | float | 'electron'.s**-1 | stat.value;phot.flux;em.opt | First quartile of the G-band flux distribution |
| `phot_g_flux_mad` | float | 'electron'.s**-1 | stat.value;phot.flux;em.opt | Median absolute deviation of the G-band flux distribution |
| `phot_g_flux_max` | float | 'electron'.s**-1 | stat.value;phot.flux;em.opt | Maximum flux value for the G band |
| `phot_g_flux_median` | float | 'electron'.s**-1 | phot.flux;stat.median | Median flux in the G band |
| `phot_g_flux_min` | float | 'electron'.s**-1 | stat.value;phot.flux;em.opt | Minimum flux value for the G band |
| `phot_g_flux_standard_deviation` | float | 'electron'.s**-1 | stat.stdev;phot.flux;em.opt | Standard deviation of the flux distribution for the G band |
| `phot_g_flux_third_quartile` | float | 'electron'.s**-1 | stat.value;phot.flux;em.opt | Third quartile of the G-band flux distribution |
| `phot_g_mean_flux` | double | 'electron'.s**-1 | phot.flux;em.opt | G-band mean flux |
| `phot_g_mean_flux_error` | float | 'electron'.s**-1 | stat.error;phot.flux;em.opt | Error on G-band mean flux |
| `phot_g_pc05` | float | 'electron'.s**-1 | phot.flux;stat.param | 5th percentile of the flux distribution for the G band |
| `phot_g_pc95` | float | 'electron'.s**-1 | phot.flux;stat.param | 95th percentile of the flux distribution for the G band |
| `phot_rp_flux_first_quartile` | float | 'electron'.s**-1 | stat.value;phot.flux;em.opt.R | First quartile of the RP-band flux distribution |
| `phot_rp_flux_mad` | float | 'electron'.s**-1 | stat.value;phot.flux;em.opt.R | Median absolute deviation of the RP-band flux distribution |
| `phot_rp_flux_max` | float | 'electron'.s**-1 | stat.value;phot.flux;em.opt.R | Maximum flux value for the RP band |
| `phot_rp_flux_median` | float | 'electron'.s**-1 | phot.flux;stat.median | Median flux in the RP band |
| `phot_rp_flux_min` | float | 'electron'.s**-1 | stat.value;phot.flux;em.opt.R | Minimum flux value for the RP band |
| `phot_rp_flux_standard_deviation` | float | 'electron'.s**-1 | stat.stdev;phot.flux;em.opt.R | Standard deviation of the flux distribution for the RP band |
| `phot_rp_flux_third_quartile` | float | 'electron'.s**-1 | stat.value;phot.flux;em.opt.R | Third quartile of the RP-band flux distribution |
| `phot_rp_mean_flux` | double | 'electron'.s**-1 | phot.flux;em.opt.R | Integrated RP mean flux |
| `phot_rp_mean_flux_error` | float | 'electron'.s**-1 | stat.error;phot.flux;em.opt.R | Error on the integrated RP mean flux |
| `phot_rp_pc05` | float | 'electron'.s**-1 | stat.value;phot.flux;em.opt.R | 5th percentile of the flux distribution for the RP band |
| `phot_rp_pc95` | float | 'electron'.s**-1 | stat.value;phot.flux;em.opt.R | 95th percentile of the flux distribution for the RP band |
| `rp_integrated_spectrum` | float | 'electron'.s**-1 | phot.flux;em.opt.R | Integral of the RP spectrum |

## gaiadr4.all_source_rvs

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `rv_min` | float | km.s**-1 | spect.dopplerVeloc;stat.min | Minimum value of the RV time series |
| `designation` | char |  | meta.id;meta.main | Unique source designation (unique across all Data Releases) |
| `grvs_mag` | float | mag | phot.mag;em.opt.I | Grvs magnitude |
| `grvs_mag_error` | float | mag | stat.error;phot.mag;em.opt.I | Grvs magnitude uncertainty |
| `radial_velocity_single` | float | km.s**-1 | spect.dopplerVeloc.opt;em.opt.I | Radial velocity for the single star model |
| `radial_velocity_single_error` | float | km.s**-1 | stat.error;spect.dopplerVeloc.opt;em.opt.I | Radial velocity error for the single star model |
| `radial_velocity_sys` | float | km.s**-1 | spect.dopplerVeloc.opt;em.opt.I | Radial velocity for the System |
| `radial_velocity_sys_error` | float | km.s**-1 | stat.error;spect.dopplerVeloc.opt;em.opt.I | Systemic radial velocity error |
| `vbroad` | float | km.s**-1 | spect.line.broad;em.opt.I | Spectral line broadening parameter |
| `vbroad_error` | float | km.s**-1 | stat.error;spect.line.broad;em.opt.I | Uncertainty on the spectral line broadening |
| `astrometric_motion_corrected` | boolean |  | meta.code.status | The epoch radial velocities are corrected by astrometric motion |
| `external_apparent_grvs` | float | mag | phot.mag;em.opt | Apparent Grvs obtained from non-RVS data |
| `external_apparent_grvs_origin` | short |  | meta.code.class | Origin of externalApparentGrvs |
| `fraction_double_lined` | float |  | stat.value | Ratio of occurrences of multiple components in radial velocity |
| `fraction_emission_lines` | float |  | stat.value | ratio of occurrences of emission lines |
| `grvs_mag_amplitude_robust` | float | mag | stat.error;spect.dopplerVeloc.opt;em.opt.I | Amplitude of the Grvs time series after outlier removal |
| `grvs_mag_invalid_reason` | short |  | meta.code.status | The reason why the Grvs magnitude is set as invalid |
| `grvs_mag_is_valid` | boolean |  | meta.code.status | Validity flag for the Grvs magnitude |
| `grvs_mag_mad` | float | mag | stat.value;phot.mag | Median absolute deviation of the Grvs time series |
| `grvs_mag_mean` | float | mag | phot.mag;stat.mean | Mean value of the Grvs time series |
| `grvs_mag_median` | float | mag | stat.value;phot.mag | Median value of the Grvs time series |
| `grvs_mag_nb_stat_transits_robust` | int |  | meta.number | Number of transits of the Grvs time series after outlier removal |
| `grvs_mag_nb_transits` | short |  | meta.number | Number of transits used to compute Grvs |
| `grvs_mag_pc05` | float | mag | stat.value;phot.mag | 5th percentile of the Grvs time series |
| `grvs_mag_pc95` | float | mag | stat.value;phot.mag | 95th percentile of the Grvs time series |
| `grvs_mag_std_dev` | float | mag | stat.stdev;phot.mag | Standard deviation of the Grvs time series |
| `has_systemic_rv` | boolean |  | meta.code.status | Indicates whether the source has a systemic radial velocity |
| `in_gaia_source` | boolean |  | meta.code.status | Flag indicating presence in the main Gaia source catalogue |
| `nb_transits_total` | int |  | meta.number | Total number of transits available |
| `radial_velocity_scan_angle` | float | km.s**-1 | spect.dopplerVeloc | Spectroscopic barycentric velocity from the scan angle signal |
| `radial_velocity_scan_angle_error` | float | km.s**-1 | stat.error;spect.dopplerVeloc | Error on radial_velocity_scan_angle |
| `radial_velocity_single_is_valid` | boolean |  | meta.code.status | Radial velocity validity flag for the single star model |
| `random_index_as` | long |  | meta.code | Random index for use when selecting subsets |
| `raw_rad_vel_single_error` | float | km.s**-1 | stat.error;spect.dopplerVeloc | The uncertainty provided by the model |
| `redetermine_ap_hot_stars` | boolean |  | meta.code.status | Are the template atmospheric parameters redetermined? |
| `rv_abbe_value` | float | km.s**-1 | stat.value;spect.dopplerVeloc | Abbe value of the RV time series |
| `rv_amplitude` | float | km.s**-1 | stat.value;spect.dopplerVeloc | Amplitude of the RV time series |
| `rv_amplitude_robust` | float | km.s**-1 | stat.error;spect.dopplerVeloc.opt;em.opt.I | Amplitude of the RV time series after outlier removal |
| `rv_assumed_sb2` | boolean |  | meta.code.status | The star is assumed to be an SB2 |
| `rv_atm_param_gb_catalogue` | short |  | meta.dataset | The catalogue from where the ground based params are extracted |
| `rv_atm_param_origin` | short |  | meta.code.class | Origin of the atmospheric parameters associated with the template |
| `rv_atm_param_star_logg` | float | log(cm.s**-2) | phys.gravity | logg associated with the star |
| `rv_atm_param_star_teff` | float | K | phys.temperature.effective | Teff associated with the star |
| `rv_chisq_pvalue` | float |  | stat.fit.param | P-value for radial velocity constancy using a chi-squared criterion |
| `rv_expected_sig_to_noise` | float |  | stat.snr | Expected signal to noise in spectrum used to obtain radial velocity |
| `rv_interquartile_range` | float | km.s**-1 | stat.value;spect.dopplerVeloc | Interquartile range of the RV time series |
| `rv_interquartile_range_robust` | float | km.s**-1 | stat.value;spect.dopplerVeloc | Interquartile range of the radial velocity after outlier removal |
| `rv_invalid_reason` | long |  | meta.code.qual | The reason why the radial velocity is set as invalid |
| `rv_kurtosis` | float | km.s**-1 | stat.value;spect.dopplerVeloc | Kurtosis of the RV time series |
| `rv_mad` | float | km.s**-1 | stat.value;spect.dopplerVeloc | Median absolute deviation of the RV time series |
| `rv_max` | float | km.s**-1 | spect.dopplerVeloc;stat.max | Maximum value of the RV time series |
| `rv_max_robust` | float | km.s**-1 | stat.value;spect.dopplerVeloc | Maximum value of the RV time series after outliers removal |
| `rv_mean` | float | km.s**-1 | spect.dopplerVeloc;stat.mean | Mean value of the RV time series |
| `rv_mean_ccf_max` | float |  | stat.value;spect.dopplerVeloc | Mean value of CCF maximum of the RV time series |
| `rv_mean_ccf_max_robust` | float |  | stat.value;spect.dopplerVeloc | Mean of the CCF maximum values after outlier removal |
| `rv_mean_of_errors` | float | km.s**-1 | stat.value;spect.dopplerVeloc | Mean of the errors of the RV time series |
| `rv_mean_of_errors_robust` | float | km.s**-1 | stat.value;spect.dopplerVeloc | Mean error of the radial velocity time series after outlier removal |
| `grvs_flux` | float | 'electron'.s**-1 | phot.flux;em.opt.I | Integrated flux |
| `rv_mean_robust` | float | km.s**-1 | stat.value;spect.dopplerVeloc | Mean value of the radial velocity after outlier removal |
| `rv_median` | float | km.s**-1 | spect.dopplerVeloc;stat.median | Median value of the RV time series |
| `rv_median_error` | float | km.s**-1 | stat.stdev;spect.dopplerVeloc | Uncertainty on the median of the RV time series |
| `rv_median_robust` | float | km.s**-1 | stat.value;spect.dopplerVeloc | Median value of the radial velocity after outlier removal |
| `rv_min_robust` | float | km.s**-1 | stat.value;spect.dopplerVeloc | Minimum value of the RV time series after outliers removal |
| `rv_nb_deblended_transits` | short |  | meta.number | Number of valid transits that have undergone deblending |
| `rv_nb_stat_transits` | int |  | meta.number | Number of transits of the RV time series |
| `rv_nb_stat_transits_robust` | int |  | meta.number | Number of transits of the RV time series after outlier removal |
| `rv_nb_transits` | short |  | meta.number | Number of transits used to compute the radial velocity |
| `rv_pc05` | float | km.s**-1 | stat.value;spect.dopplerVeloc | 5th percentile of the RV time series |
| `rv_pc05_robust` | float | km.s**-1 | stat.value;spect.dopplerVeloc | 5th percentile of radial velocity values after outlier removal |
| `rv_pc95` | float | km.s**-1 | stat.value;spect.dopplerVeloc | 95th percentile of the RV time series |
| `rv_pc95_robust` | float | km.s**-1 | stat.value;spect.dopplerVeloc | 95th percentile of radial velocity values after outlier removal |
| `rv_renormalised_gof` | float |  | stat.fit.goodness | Radial velocity renormalised goodness of fit |
| `rv_single_method_used` | short |  | meta.code.class | Method used to obtain the radial velocity for the single star model |
| `rv_single_outlier_probability` | float |  | stat.probability | Probability for radial velocity to be an outlier |
| `rv_skewness` | float | km.s**-1 | stat.value;spect.dopplerVeloc | Skewness of the RV time series |
| `rvs_spec_sig_to_noise` | float |  | stat.snr | Signal to noise ratio in the mean RVS spectrum |
| `rv_std_dev` | float | km.s**-1 | stat.stdev;spect.dopplerVeloc | Standard deviation of the RV time series |
| `rv_std_dev_robust` | float | km.s**-1 | stat.value;spect.dopplerVeloc | Standard deviation of the radial velocity after outlier removal |
| `rv_template_logg` | float | log(cm.s**-2) | stat.fit.param | Logg of the template used to compute the radial velocity |
| `rv_template_teff` | float | K | stat.fit.param | Teff of the template used to compute the radial velocity |
| `rv_template_vsini` | float | km.s**-1 | stat.fit.param | vsini of the template used to estimate the radial velocity |
| `rv_time_duration` | float | d | time.duration | Time coverage of the radial velocity time series |
| `rv_uwe` | float |  | stat.value;spect.dopplerVeloc | Unit weight error of the RV time series |
| `rv_uwe_robust` | float | km.s**-1 | stat.value;spect.dopplerVeloc | Unit weight error of the radial velocity after outlier removal |
| `rv_visibility_periods_used` | short |  | meta.number | Number of visibility periods used to estimate the radial velocity |
| `scan_angle_signal_amplitude` | float | km.s**-1 | pos.posAng | Scan angle signal amplitude |
| `scan_angle_signal_phase` | float | deg | pos.phaseAng | Scan angle signal phase |
| `scan_angle_signal_significance` | float | km.s**-1 | stat.snr | Scan angle signal significance |
| `solution_id` | long |  | meta.version | Solution identifier |
| `source_id` | long |  | meta.id;meta.main | Source identifier |
| `vbroad_invalid_reason` | short |  | meta.code.qual | The reason why vbroad is set as invalid |
| `vbroad_is_valid` | boolean |  | meta.code.status | vbroad validity flag |
| `vbroad_mad` | float | km.s**-1 | stat.value;spect.line.broad | Median absolute deviation of the vbroad time series |
| `vbroad_mean` | float | km.s**-1 | spect.line.broad;stat.mean | Mean value of the vbroad time series |
| `vbroad_nb_transits` | short |  | meta.number | Number of transits used to compute vbroad |
| `vbroad_pc05` | float | km.s**-1 | stat.value;spect.line.broad | 5th percentile of the vbroad time series |
| `vbroad_pc95` | float | km.s**-1 | stat.value;spect.line.broad | 95th percentile of the vbroad time series |
| `vbroad_std_dev` | float | km.s**-1 | stat.stdev;spect.line.broad | Standard deviation of the vbroad time series |
| `grvs_flux_error` | float | 'electron'.s**-1 | stat.error;phot.flux;em.opt.I | Error on the integrated flux |
| `rv_atm_param_star_fe_h` | float | 'dex' | phys.abund.Fe | Fe/H associated with the star |
| `rv_template_fe_h` | float | 'dex' | stat.fit.param | [Fe/H] of the template used to compute the radial velocityy |

## gaiadr4.ap_chem

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `fem_gspspec` | float | 'dex' | phys.abund.Fe;stat.median | Abundance of neutral iron [Fe/M] from GSP-Spec MatisseGauguin |
| `tife_gspspec_calib` | float | 'dex' | phys.abund.Z;stat.median | Calibrated abundance of Titanium [Ti/Fe] from GSP-Spec MatisseGauguin |
| `smfe_gspspec_lower` | float | 'dex' | stat.value;phys.abund.Z | 16th percentile of the abundance of Samarium [Sm/Fe] from GSP-Spec MatisseGauguin |
| `srfe_gspspec_calib` | float | 'dex' | phys.abund.Z;stat.median | Calibrated abundance of Strontium [Sr/Fe] from GSP-Spec MatisseGauguin |
| `sife_gspspec_calib` | float | 'dex' | phys.abund.Z;stat.median | Calibrated abundance of Silicon [Si/Fe] from GSP-Spec MatisseGauguin |
| `pfe_gspspec_ulim` | float | 'dex' | phys.abund.Z;stat.min | Minimum value of [P/Fe] that can be measured. |
| `sfe_gspspec_calib` | float | 'dex' | phys.abund.Z;stat.median | Calibrated abundance of Sulphur [S/Fe] from GSP-Spec MatisseGauguin |
| `pfe_gspspec_linescatter` | float | 'dex' | stat.value;phys.abund.Z | Uncertainty estimation of [P/Fe] abundance |
| `sife_gspspec_ulim` | float | 'dex' | phys.abund.Z;stat.min | Minimum value of [Si/Fe] that can be measured. |
| `zrfe_gspspec_calib` | float | 'dex' | phys.abund.Z;stat.median | Calibrated abundance of Zirconium [Zr/Fe] from GSP-Spec MatisseGauguin |
| `pfe_gspspec_epoch_mean` | float | 'dex' | phys.abund.Z;stat.mean | Mean abundance of Phosphorus [P/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra |
| `tife_gspspec` | float | 'dex' | phys.abund.Z;stat.median | Abundance of Titanium [Ti/Fe] from GSP-Spec MatisseGauguin |
| `smfe_gspspec_linescatter` | float | 'dex' | stat.value;phys.abund.Z | Uncertainty estimation of [Sm/Fe] abundance |
| `sife_gspspec_linescatter` | float | 'dex' | phys.abund.Z;stat.median | Uncertainty estimation of [Si/Fe] abundance |
| `sife_gspspec_lower` | float | 'dex' | stat.value;phys.abund.Z | 16th percentile of the abundance of silicon [Si/Fe] from GSP-Spec MatisseGauguin |
| `sfe_gspspec_epoch_mean` | float | 'dex' | phys.abund.Z;stat.mean | Mean abundance of Sulphur [S/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra |
| `zrfe_gspspec_ulim` | float | 'dex' | phys.abund.Z;stat.min | Minimum value of [Zr/Fe] that can be measured. |
| `srfe_gspspec_ulim` | float | 'dex' | phys.abund.Z;stat.min | Minimum value of [Sr/Fe] that can be measured. |
| `srfe_gspspec_calib_lower` | float | 'dex' | stat.value;phys.abund.Z | Calibrated 16th percentile of the abundance of Strontium [Sr/Fe] from GSP-Spec MatisseGauguin |
| `zrfe_gspspec_linescatter` | float | 'dex' | stat.error;phys.abund.Z | Uncertainty estimation of [Zr/Fe] abundance |
| `pfe_gspspec_epoch_std` | float | 'dex' | stat.stdev;phys.abund.Z | Standard deviation of the abundance of Phosphorus [P/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra |
| `sife_gspspec_epoch_std` | float | 'dex' | stat.stdev;phys.abund.Z | Standard deviation of the abundance of silicon [Si/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra |
| `sfe_gspspec_nlines` | int |  | meta.number | Number of lines used for [S/Fe] abundance estimation |
| `zrfe_gspspec_epoch_std` | float | 'dex' | stat.stdev;phys.abund.Z | Standard deviation of the abundance of Zirconium [Zr/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra |
| `srfe_gspspec_calib_upper` | float | 'dex' | stat.value;phys.abund.Z | Calibrated 84th percentile of the abundance of Strontium [Sr/Fe] from GSP-Spec MatisseGauguin |
| `zrfe_gspspec_calib_upper` | float | 'dex' | stat.value;phys.abund.Z | Calibrated 84th percentile of the abundance of Zirconium [Zr/Fe] from GSP-Spec MatisseGauguin |
| `zrfe_gspspec_lower` | float | 'dex' | stat.value;phys.abund.Z | 16th percentile of the abundance of Zirconium [Zr/Fe] from GSP-Spec MatisseGauguin |
| `pfe_gspspec_nlines` | int |  | meta.number | Number of lines used for [P/Fe] abundance estimation |
| `nfe_gspspec_nlines` | int |  | meta.number | Number of lines used for [N/Fe] abundance estimation |
| `tife_gspspec_linescatter` | float | 'dex' | stat.error;phys.abund.Z | Uncertainty estimation of [Ti/Fe] abundance |
| `source_id` | long |  | meta.id;meta.main | Unique source identifier |
| `tife_gspspec_nlines` | int |  | meta.number | Number of lines used for [Ti/Fe] abundance estimation |
| `sife_gspspec_nlines` | int |  | meta.number | Number of lines used for [Si/Fe] abundance estimation |
| `zrfe_gspspec_nlines` | int |  | meta.number | Number of lines used for [Zr/Fe] abundance estimation |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `srfe_gspspec_nlines` | int |  | meta.number | Number of lines used for [Sr/Fe] abundance estimation |
| `alfe_gspspec_nlines` | int |  | meta.number | Number of lines used for [Al/Fe] abundance estimation |
| `cafe_gspspec_nlines` | int |  | meta.number | Number of lines used for [Ca/Fe] abundance estimation |
| `cefe_gspspec_nlines` | int |  | meta.number | Number of lines used for [Ce/Fe] abundance estimation |
| `clfe_gspspec_nlines` | int |  | meta.number | Number of lines used for [Cl/Fe] abundance estimation |
| `crfe_gspspec_nlines` | int |  | meta.record | Number of lines used for [Cr/Fe] abundance estimation |
| `feiim_gspspec_nlines` | int |  | meta.number | Number of lines used for [FeII/M] abundance estimation |
| `fem_gspspec_nlines` | int |  | meta.number | Number of lines used for [Fe/M] abundance estimation |
| `hffe_gspspec_nlines` | int |  | meta.number | Number of lines used for [Hf/Fe] abundance estimation |
| `kfe_gspspec_nlines` | int |  | meta.number | Number of lines used for [K/Fe] abundance estimation |
| `mgfe_gspspec_nlines` | int |  | meta.number | Number of lines used for [Mg/Fe] abundance estimation |
| `nafe_gspspec_nlines` | int |  | meta.number | Number of lines used for [Na/Fe] abundance estimation |
| `ndfe_gspspec_nlines` | int |  | meta.number | Number of lines used for [Nd/Fe] abundance estimation |
| `nife_gspspec_nlines` | int |  | meta.number | Number of lines used for [Ni/Fe] abundance estimation |
| `smfe_gspspec_nlines` | int |  | meta.number | Number of lines used for [Sm/Fe] abundance estimation |
| `tife_gspspec_epoch_mean` | float | 'dex' | phys.abund.Z;stat.mean | Mean abundance of Titanium [Ti/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra |
| `sife_gspspec_epoch_mean` | float | 'dex' | phys.abund.Z;stat.mean | Mean abundance of Silicon [Si/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra |
| `tife_gspspec_calib_lower` | float | 'dex' | stat.value;phys.abund.Z | Calibrated 16th percentile of the abundance of Titanium [Ti/Fe] from GSP-Spec MatisseGauguin |
| `smfe_gspspec_calib_upper` | float | 'dex' | stat.value;phys.abund.Z | Calibrated 84th percentile of the abundance of Samarium [Sm/Fe] from GSP-Spec MatisseGauguin |
| `tife_gspspec_upper` | float | 'dex' | stat.value;phys.abund.Z | 84th percentile of the abundance of Titanium [Ti/Fe] from GSP-Spec MatisseGauguin |
| `smfe_gspspec_calib_lower` | float | 'dex' | stat.value;phys.abund.Z | Calibrated 16th percentile of the abundance of Samarium [Sm/Fe] from GSP-Spec MatisseGauguin |
| `srfe_gspspec_linescatter` | float | 'dex' | stat.value;phys.abund.Z | Uncertainty estimation of [Sr/Fe] abundance |
| `pfe_gspspec_calib` | float | 'dex' | phys.abund.Z;stat.median | Calibrated abundance of Phosphorus [P/Fe] from GSP-Spec MatisseGauguin |
| `smfe_gspspec` | float | 'dex' | phys.abund.Z;stat.median | Abundance of Samarium [Sm/Fe] from GSP-Spec MatisseGauguin |
| `sfe_gspspec_upper` | float | 'dex' | stat.value;phys.abund.Z | 84th percentile of the abundance of Sulphur [S/Fe] from GSP-Spec MatisseGauguin |
| `zrfe_gspspec_upper` | float | 'dex' | stat.value;phys.abund.Z | 84th percentile of the abundance of Zirconium [Zr/Fe] from GSP-Spec MatisseGauguin |
| `pfe_gspspec_upper` | float | 'dex' | stat.value;phys.abund.Z | 84th percentile of the abundance of Phosphorus [P/Fe] from GSP-Spec MatisseGauguin |
| `smfe_gspspec_ulim` | float | 'dex' | phys.abund.Z;stat.min | Minimum value of [Sm/Fe] that can be measured. |
| `srfe_gspspec_upper` | float | 'dex' | stat.value;phys.abund.Z | 84th percentile of the abundance of Strontium [Sr/Fe] from GSP-Spec MatisseGauguin |
| `sfe_gspspec_lower` | float | 'dex' | stat.value;phys.abund.Z | 16th percentile of the abundance of Sulphur [S/Fe] from GSP-Spec MatisseGauguin |
| `srfe_gspspec` | float | 'dex' | phys.abund.Z;stat.median | Abundance of Strontium [Sr/Fe] from GSP-Spec MatisseGauguin |
| `sife_gspspec` | float | 'dex' | phys.abund.Z;stat.median | Abundance of Silicon [Si/Fe] from GSP-Spec MatisseGauguin |
| `tife_gspspec_lower` | float | 'dex' | stat.value;phys.abund.Z | 16th percentile of the abundance of Titanium [Ti/Fe] from GSP-Spec MatisseGauguin |
| `zrfe_gspspec_epoch_mean` | float | 'dex' | phys.abund.Z;stat.mean | Mean abundance of Zirconium [Zr/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra |
| `pfe_gspspec_calib_lower` | float | 'dex' | stat.value;phys.abund.Z | Calibrated 16th percentile of Phosphorus [P/Fe] from GSP-Spec MatisseGauguin |
| `sfe_gspspec_linescatter` | float | 'dex' | stat.error;phys.abund.Z | Uncertainty estimation of [S/Fe] abundance |
| `sfe_gspspec` | float | 'dex' | phys.abund.Z;stat.median | Abundance of Sulphur [S/Fe] from GSP-Spec MatisseGauguin |
| `nife_gspspec_upper` | float | 'dex' | stat.value;phys.abund.Z | 84th percentile of the abundance of Nickel [Ni/Fe] from GSP-Spec MatisseGauguin |
| `srfe_gspspec_lower` | float | 'dex' | stat.value;phys.abund.Z | 16th percentile of the abundance of Strontium [Sr/Fe] from GSP-Spec MatisseGauguin |
| `pfe_gspspec` | float | 'dex' | phys.abund.Z;stat.median | Abundance of Phosphorus [P/Fe] from GSP-Spec MatisseGauguin |
| `tife_gspspec_calib_upper` | float | 'dex' | stat.value;phys.abund.Z | Calibrated 84th percentile of the abundance of Titanium [Ti/Fe] from GSP-Spec MatisseGauguin |
| `tife_gspspec_ulim` | float | 'dex' | phys.abund.Z;stat.min | Minimum value of [Ti/Fe] that can be measured. |
| `pfe_gspspec_calib_upper` | float | 'dex' | stat.value;phys.abund.Z | Calibrated 84th percentile of Phosphorus [P/Fe] element [X3/Fe] from GSP-Spec MatisseGauguin |
| `zrfe_gspspec_calib_lower` | float | 'dex' | stat.value;phys.abund.Z | Calibrated 16th percentile of the abundance of Zirconium [Zr/Fe] from GSP-Spec MatisseGauguin |
| `sife_gspspec_upper` | float | 'dex' | stat.value;phys.abund.Z | 84th percentile of the abundance of silicon [Si/Fe] from GSP-Spec MatisseGauguin |
| `sife_gspspec_calib_lower` | float | 'dex' | stat.value;phys.abund.Z | Calibrated 16th percentile of the abundance of Silicon [Si/Fe] from GSP-Spec MatisseGauguin |
| `sfe_gspspec_calib_lower` | float | 'dex' | stat.value;phys.abund.Z | Calibrated 16th percentile of the abundance of Sulphur [S/Fe] from GSP-Spec MatisseGauguin |
| `pfe_gspspec_lower` | float | 'dex' | stat.value;phys.abund.Z | 16th percentile of the abundance of Phosphorus [P/Fe] from GSP-Spec MatisseGauguin |
| `sfe_gspspec_epoch_std` | float | 'dex' | stat.stdev;phys.abund.Z | Standard deviation of the abundance of Sulphur [S/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra |
| `sfe_gspspec_ulim` | float | 'dex' | phys.abund.Z;stat.min | Minimum value of [S/Fe] that can be measured. |
| `sife_gspspec_calib_upper` | float | 'dex' | stat.value;phys.abund.Z | Calibrated 84th percentile of the abundance of Silicon [Si/Fe] from GSP-Spec MatisseGauguin |
| `tife_gspspec_epoch_std` | float | 'dex' | stat.stdev;phys.abund.Z | Standard deviation of the abundance of Titanium [Ti/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra |
| `smfe_gspspec_calib` | float | 'dex' | phys.abund.Z;stat.median | Calibrated abundance of Samarium [Sm/Fe] from GSP-Spec MatisseGauguin |
| `zrfe_gspspec` | float | 'dex' | phys.abund.Z;stat.median | Abundance of Zirconium [Zr/Fe] from GSP-Spec MatisseGauguin |
| `smfe_gspspec_upper` | float | 'dex' | stat.value;phys.abund.Z | 84th percentile of the abundance of Samarium [Sm/Fe] from GSP-Spec MatisseGauguin |
| `sfe_gspspec_calib_upper` | float | 'dex' | stat.value;phys.abund.Z | Calibrated 84th percentile of the abundance of Sulphur [S/Fe] from GSP-Spec MatisseGauguin |
| `alfe_gspspec` | float | 'dex' | phys.abund.Z;stat.median | Abundance of Aluminum [Al/Fe] from GSP-Spec MatisseGauguin |
| `alfe_gspspec_calib` | float | 'dex' | phys.abund.Z;stat.median | Calibrated abundance of Aluminum [Al/Fe] from GSP-Spec MatisseGauguin |
| `alfe_gspspec_calib_lower` | float | 'dex' | stat.value;phys.abund.Z | Calibrated 16th percentile of the abundance of Aluminum [Al/Fe] from GSP-Spec MatisseGauguin |
| `alfe_gspspec_calib_upper` | float | 'dex' | stat.value;phys.abund.Z | Calibrated 84th percentile of the abundance of Aluminum [Al/Fe] from GSP-Spec MatisseGauguin |
| `alfe_gspspec_epoch_mean` | float | 'dex' | phys.abund.Z;stat.mean | Mean abundance of Aluminum [Al/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra |
| `alfe_gspspec_epoch_std` | float | 'dex' | stat.stdev;phys.abund.Z | Standard deviation of the abundance of Aluminum [Al/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra |
| `alfe_gspspec_linescatter` | float | 'dex' | stat.value;phys.abund.Z | Uncertainty estimation of [Al/Fe] abundance |
| `alfe_gspspec_lower` | float | 'dex' | stat.value;phys.abund.Z | 16th percentile of the abundance of Aluminum [Al/Fe] from GSP-Spec MatisseGauguin |
| `alfe_gspspec_ulim` | float | 'dex' | phys.abund.Z;stat.min | Minimum value of [Al/Fe] that can be measured. |
| `alfe_gspspec_upper` | float | 'dex' | stat.value;phys.abund.Z | 84th percentile of the abundance of Aluminum [Al/Fe] from GSP-Spec MatisseGauguin |
| `cafe_gspspec` | float | 'dex' | phys.abund.Z;stat.median | Abundance of Calcium [Ca/Fe] from GSP-Spec MatisseGauguin |
| `cafe_gspspec_calib` | float | 'dex' | phys.abund.Z;stat.median | Calibrated abundance of Calcium [Ca/Fe] from GSP-Spec MatisseGauguin |
| `cafe_gspspec_calib_lower` | float | 'dex' | stat.value;phys.abund.Z | Calibrated 16th percentile of the abundance of Calcium [Ca/Fe] from GSP-Spec MatisseGauguin |
| `cafe_gspspec_calib_upper` | float | 'dex' | stat.value;phys.abund.Z | Calibrated 84th percentile of the abundance of Calcium [Ca/Fe] from GSP-Spec MatisseGauguin |
| `cafe_gspspec_epoch_mean` | float | 'dex' | phys.abund.Z;stat.mean | Mean abundance of Calcium [Ca/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra |
| `cafe_gspspec_epoch_std` | float | 'dex' | stat.stdev;phys.abund.Z | Standard deviation of the abundance of Calcium [Ca/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra |
| `cafe_gspspec_linescatter` | float | 'dex' | stat.error;phys.abund.Z | Uncertainty estimation of [Ca/Fe] abundance |
| `cafe_gspspec_lower` | float | 'dex' | stat.value;phys.abund.Z | 16th percentile of the abundance of Calcium [Ca/Fe] from GSP-Spec MatisseGauguin |
| `cafe_gspspec_ulim` | float | 'dex' | phys.abund.Z;stat.min | Minimum value of [Ca/Fe] that can be measured. |
| `cafe_gspspec_upper` | float | 'dex' | stat.value;phys.abund.Z | 84th percentile of the abundance of Calcium [Ca/Fe] from GSP-Spec MatisseGauguin |
| `cefe_gspspec` | float | 'dex' | phys.abund.Z;stat.median | Abundance of Cerium [Ce/Fe] from GSP-Spec MatisseGauguin |
| `cefe_gspspec_calib` | float | 'dex' | phys.abund.Z;stat.median | Calibrated abundance of Cerium [Ce/Fe] from GSP-Spec MatisseGauguin |
| `cefe_gspspec_calib_lower` | float | 'dex' | stat.value;phys.abund.Z | Calibrated 16th percentile of the abundance of Cerium [Ce/Fe] from GSP-Spec MatisseGauguin |
| `cefe_gspspec_calib_upper` | float | 'dex' | stat.value;phys.abund.Z | Calibrated 84th percentile of the abundance of Cerium [Ce/Fe] from GSP-Spec MatisseGauguin |
| `cefe_gspspec_epoch_mean` | float | 'dex' | phys.abund.Z;stat.mean | Mean abundance of Cerium [Ce/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra |
| `cefe_gspspec_epoch_std` | float | 'dex' | stat.stdev;phys.abund.Z | Standard deviation of the abundance of Cerium [Ce/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra |
| `cefe_gspspec_linescatter` | float | 'dex' | stat.error;phys.abund.Z | Uncertainty estimation of [Ce/Fe] abundance |
| `cefe_gspspec_lower` | float | 'dex' | stat.value;phys.abund.Z | 16th percentile of the abundance of Cerium [Ce/Fe] from GSP-Spec MatisseGauguin |
| `cefe_gspspec_ulim` | float | 'dex' | phys.abund.Z;stat.min | Minimum value of [Ce/Fe] that can be measured. |
| `cefe_gspspec_upper` | float | 'dex' | stat.value;phys.abund.Z | 84th percentile of the abundance of Cerium [Ce/Fe] from GSP-Spec MatisseGauguin |
| `clfe_gspspec` | float | 'dex' | phys.abund.Z;stat.median | Abundance of Chlorine [Cl/Fe] from GSP-Spec MatisseGauguin |
| `clfe_gspspec_calib` | float | 'dex' | phys.abund.Z;stat.median | Calibrated abundance of Chlorine [Cl/Fe] from GSP-Spec MatisseGauguin |
| `clfe_gspspec_calib_lower` | float | 'dex' | stat.value;phys.abund.Z | Calibrated 16th percentile of the abundance of Chlorine [Cl/Fe] from GSP-Spec MatisseGauguin |
| `clfe_gspspec_calib_upper` | float | 'dex' | stat.value;phys.abund.Z | Calibrated 84th percentile of the abundance of Chlorine [Cl/Fe] from GSP-Spec MatisseGauguin |
| `clfe_gspspec_linescatter` | float | 'dex' | stat.value;phys.abund.Z | Uncertainty estimation of [Cl/Fe] abundance |
| `clfe_gspspec_lower` | float | 'dex' | stat.value;phys.abund.Z | 16th percentile of the abundance of Chlorine [Cl/Fe] from GSP-Spec MatisseGauguin |
| `clfe_gspspec_ulim` | float | 'dex' | phys.abund.Z;stat.min | Minimum value of [Cl/Fe] that can be measured. |
| `clfe_gspspec_upper` | float | 'dex' | stat.value;phys.abund.Z | 84th percentile of the abundance of Chlorine [Cl/Fe] from GSP-Spec MatisseGauguin |
| `crfe_gspspec` | float | 'dex' | phys.abund.Z;stat.median | Abundance of Chromium [Cr/Fe] from GSP-Spec MatisseGauguin |
| `crfe_gspspec_calib` | float | 'dex' | phys.abund.Z;stat.median | Calibrated abundance of Chromium [Cr/Fe] from GSP-Spec MatisseGauguin |
| `crfe_gspspec_calib_lower` | float | 'dex' | stat.value;phys.abund.Z | Calibrated 16th percentile of the abundance of Chromium [Cr/Fe] from GSP-Spec MatisseGauguin |
| `crfe_gspspec_calib_upper` | float | 'dex' | stat.value;phys.abund.Z | Calibrated 84th percentile of the abundance of Chromium [Cr/Fe] from GSP-Spec MatisseGauguin |
| `crfe_gspspec_epoch_mean` | float | 'dex' | phys.abund.Z;stat.mean | Mean abundance of Chromium [Cr/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra |
| `crfe_gspspec_epoch_std` | float | 'dex' | stat.stdev;phys.abund.Z | Standard deviation of the abundance of Chromium [Cr/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra |
| `crfe_gspspec_linescatter` | float | 'dex' | stat.error;phys.abund.Z | Uncertainty estimation of [Cr/Fe] abundance |
| `crfe_gspspec_lower` | float | 'dex' | stat.value;phys.abund.Z | 16th percentile of the abundance of Chromium [Cr/Fe] from GSP-Spec MatisseGauguin |
| `crfe_gspspec_ulim` | float | 'dex' | phys.abund.Z;stat.min | Minimum value of [Cr/Fe] that can be measured. |
| `crfe_gspspec_upper` | float | 'dex' | stat.value;phys.abund.Z | 84th percentile of the abundance of Chromium [Cr/Fe] from GSP-Spec MatisseGauguin |
| `feiim_gspspec` | float | 'dex' | phys.abund.Fe;stat.median | Abundance of ionised iron [FeII/M] from GSP-Spec MatisseGauguin |
| `feiim_gspspec_calib` | float | 'dex' | phys.abund.Fe;stat.median | Calibrated abundance of ionised iron [FeII/M] from GSP-Spec MatisseGauguin |
| `feiim_gspspec_calib_lower` | float | 'dex' | stat.value;phys.abund.Fe | Calibrated 16th percentile of the abundance of ionised iron [FeII/M] from GSP-Spec MatisseGauguin |
| `feiim_gspspec_calib_upper` | float | 'dex' | stat.value;phys.abund.Fe | Calibrated 84th percentile of the abundance of ionised iron [FeII/M] from GSP-Spec MatisseGauguin |
| `feiim_gspspec_epoch_mean` | float | 'dex' | phys.abund.Fe;stat.mean | Mean abundance of ionised iron [FeII/M] from GSP-Spec MatisseGauguin using epoch RVS spectra |
| `feiim_gspspec_epoch_std` | float | 'dex' | stat.stdev;phys.abund.Fe | Standard deviation of the abundance of ionised iron [FeII/M] from GSP-Spec MatisseGauguin using epoch RVS spectra |
| `feiim_gspspec_linescatter` | float | 'dex' | stat.error;phys.abund.Fe | Uncertainty estimation of [FeII/M] abundance |
| `feiim_gspspec_lower` | float | 'dex' | stat.value;phys.abund.Fe | 16th percentile of the abundance of ionised iron [FeII/M] from GSP-Spec MatisseGauguin |
| `feiim_gspspec_ulim` | float | 'dex' | phys.abund.Fe;stat.min | Minimum value of [FeII/M] that can be measured. |
| `feiim_gspspec_upper` | float | 'dex' | stat.value;phys.abund.Fe | 84th percentile of the abundance of ionised iron [FeII/M] from GSP-Spec MatisseGauguin |
| `fem_gspspec_calib` | float | 'dex' | phys.abund.Fe;stat.median | Calibrated abundance of neutral iron [Fe/M] from GSP-Spec MatisseGauguin |
| `fem_gspspec_calib_lower` | float | 'dex' | stat.value;phys.abund.Fe | Calibrated 16th percentile of the abundance of neutral iron [Fe/M] from GSP-Spec MatisseGauguin |
| `fem_gspspec_calib_upper` | float | 'dex' | stat.value;phys.abund.Fe | Calibrated 84th percentile of the abundance of neutral iron [Fe/M] from GSP-Spec MatisseGauguin |
| `fem_gspspec_epoch_mean` | float | 'dex' | phys.abund.Fe;stat.mean | Mean abundance of neutral iron [Fe/M] from GSP-Spec MatisseGauguin using epoch RVS spectra |
| `fem_gspspec_epoch_std` | float | 'dex' | stat.stdev;phys.abund.Fe | Standard deviation of the abundance of neutral iron [Fe/M] from GSP-Spec MatisseGauguin using epoch RVS spectra |
| `fem_gspspec_linescatter` | float | 'dex' | stat.error;phys.abund.Fe | Uncertainty estimation of [Fe/M] abundance |
| `fem_gspspec_lower` | float | 'dex' | stat.value;phys.abund.Fe | 16th percentile of the abundance of neutral iron [Fe/M] from GSP-Spec MatisseGauguin |
| `fem_gspspec_ulim` | float | 'dex' | phys.abund.Fe;stat.min | Minimum value of [Fe/M] that can be measured. |
| `fem_gspspec_upper` | float | 'dex' | stat.value;phys.abund.Fe | 84th percentile of the abundance of neutral iron [Fe/M] from GSP-Spec MatisseGauguin |
| `hffe_gspspec` | float | 'dex' | phys.abund.Z;stat.median | Abundance of Hafnium [Hf/Fe] from GSP-Spec MatisseGauguin |
| `hffe_gspspec_calib` | float | 'dex' | phys.abund.Z;stat.median | Calibrated abundance of Hafnium [Hf/Fe] from GSP-Spec MatisseGauguin |
| `hffe_gspspec_calib_lower` | float | 'dex' | stat.value;phys.abund.Z | Calibrated 16th percentile of the abundance of Hafnium [Hf/Fe] from GSP-Spec MatisseGauguin |
| `hffe_gspspec_calib_upper` | float | 'dex' | stat.value;phys.abund.Z | Calibrated 84th percentile of the abundance of Hafnium [Hf/Fe] from GSP-Spec MatisseGauguin |
| `hffe_gspspec_linescatter` | float | 'dex' | stat.value;phys.abund.Z | Uncertainty estimation of [Hf/Fe] abundance |
| `hffe_gspspec_lower` | float | 'dex' | stat.value;phys.abund.Z | 16th percentile of the abundance of Hafnium [Hf/Fe] from GSP-Spec MatisseGauguin |
| `hffe_gspspec_ulim` | float | 'dex' | phys.abund.Z;stat.min | Minimum value of [Hf/Fe] that can be measured. |
| `hffe_gspspec_upper` | float | 'dex' | stat.value;phys.abund.Z | 84th percentile of the abundance of Hafnium [Hf/Fe] from GSP-Spec MatisseGauguin |
| `kfe_gspspec` | float | 'dex' | phys.abund.Z;stat.median | Abundance of Potassium [K/Fe] from GSP-Spec MatisseGauguin |
| `kfe_gspspec_calib` | float | 'dex' | phys.abund.Z;stat.median | Calibrated abundance of Potassium [K/Fe] from GSP-Spec MatisseGauguin |
| `kfe_gspspec_calib_lower` | float | 'dex' | stat.value;phys.abund.Z | Calibrated 16th percentile of the abundance of Potassium [K/Fe] from GSP-Spec MatisseGauguin |
| `kfe_gspspec_calib_upper` | float | 'dex' | stat.value;phys.abund.Z | Calibrated 84th percentile of the abundance of Potassium [K/Fe] from GSP-Spec MatisseGauguin |
| `kfe_gspspec_linescatter` | float | 'dex' | stat.value;phys.abund.Z | Uncertainty estimation of [K/Fe] abundance |
| `kfe_gspspec_lower` | float | 'dex' | stat.value;phys.abund.Z | 16th percentile of the abundance of Potassium [K/Fe] from GSP-Spec MatisseGauguin |
| `kfe_gspspec_ulim` | float | 'dex' | phys.abund.Z;stat.min | Minimum value of [K/Fe] that can be measured. |
| `kfe_gspspec_upper` | float | 'dex' | stat.value;phys.abund.Z | 84th percentile of the abundance of Potassium [K/Fe] from GSP-Spec MatisseGauguin |
| `mgfe_gspspec` | float | 'dex' | phys.abund.Z;stat.median | Abundance of Magnesium [Mg/Fe] from GSP-Spec MatisseGauguin |
| `mgfe_gspspec_calib` | float | 'dex' | phys.abund.Z;stat.median | Calibrated abundance of Magnesium [Mg/Fe] from GSP-Spec MatisseGauguin |
| `mgfe_gspspec_calib_lower` | float | 'dex' | stat.value;phys.abund.Z | Calibrated 16th percentile of the abundance of Magnesium [Mg/Fe] from GSP-Spec MatisseGauguin |
| `mgfe_gspspec_calib_upper` | float | 'dex' | stat.value;phys.abund.Z | Calibrated 84th percentile of the abundance of Magnesium [Mg/Fe] from GSP-Spec MatisseGauguin |
| `mgfe_gspspec_epoch_mean` | float | 'dex' | phys.abund.Z;stat.mean | Mean abundance of Magnesium [Mg/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra |
| `mgfe_gspspec_epoch_std` | float | 'dex' | stat.stdev;phys.abund.Z | Standard deviation of the abundance of Magnesium [Mg/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra |
| `mgfe_gspspec_linescatter` | float | 'dex' | stat.error;phys.abund.Z | Uncertainty estimation of [Mg/Fe] abundance |
| `mgfe_gspspec_lower` | float | 'dex' | stat.value;phys.abund.Z | 16th percentile of the abundance of Magnesium [Mg/Fe] from GSP-Spec MatisseGauguin |
| `mgfe_gspspec_ulim` | float | 'dex' | phys.abund.Z;stat.min | Minimum value of [Mg/Fe] that can be measured. |
| `mgfe_gspspec_upper` | float | 'dex' | stat.value;phys.abund.Z | 84th percentile of the abundance of Magnesium [Mg/Fe] from GSP-Spec MatisseGauguin |
| `nafe_gspspec` | float | 'dex' | phys.abund.Z;stat.median | Abundance of Sodium [Na/Fe] from GSP-Spec MatisseGauguin |
| `nafe_gspspec_calib` | float | 'dex' | phys.abund.Z;stat.median | Calibrated abundance of Sodium [Na/Fe] from GSP-Spec MatisseGauguin |
| `nafe_gspspec_calib_lower` | float | 'dex' | stat.value;phys.abund.Z | Calibrated 16th percentile of the abundance of Sodium [Na/Fe] from GSP-Spec MatisseGauguin |
| `nafe_gspspec_calib_upper` | float | 'dex' | stat.value;phys.abund.Z | Calibrated 84th percentile of the abundance of Sodium [Na/Fe] from GSP-Spec MatisseGauguin |
| `nafe_gspspec_epoch_mean` | float | 'dex' | phys.abund.Z;stat.mean | Mean abundance of Sodium [Na/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra |
| `nafe_gspspec_epoch_std` | float | 'dex' | stat.stdev;phys.abund.Z | Standard deviation of the abundance of Sodium [Na/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra |
| `nafe_gspspec_linescatter` | float | 'dex' | stat.value;phys.abund.Z | Uncertainty estimation of [Na/Fe] abundance |
| `nafe_gspspec_lower` | float | 'dex' | stat.value;phys.abund.Z | 16th percentile of the abundance of Sodium [Na/Fe] from GSP-Spec MatisseGauguin |
| `nafe_gspspec_ulim` | float | 'dex' | phys.abund.Z;stat.min | Minimum value of [Na/Fe] that can be measured. |
| `nafe_gspspec_upper` | float | 'dex' | stat.value;phys.abund.Z | 84th percentile of the abundance of Sodium [Na/Fe] from GSP-Spec MatisseGauguin |
| `ndfe_gspspec` | float | 'dex' | phys.abund.Z;stat.median | Abundance of Neodymium [Nd/Fe] from GSP-Spec MatisseGauguin |
| `ndfe_gspspec_calib` | float | 'dex' | phys.abund.Z;stat.median | Calibrated abundance of Neodymium [Nd/Fe] from GSP-Spec MatisseGauguin |
| `ndfe_gspspec_calib_lower` | float | 'dex' | stat.value;phys.abund.Z | Calibrated 16th percentile of the abundance of Neodymium [Nd/Fe] from GSP-Spec MatisseGauguin |
| `ndfe_gspspec_calib_upper` | float | 'dex' | stat.value;phys.abund.Z | Calibrated 84th percentile of the abundance of Neodymium [Nd/Fe] from GSP-Spec MatisseGauguin |
| `ndfe_gspspec_epoch_mean` | float | 'dex' | phys.abund.Z;stat.mean | Mean abundance of neodymium [Nd/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra |
| `ndfe_gspspec_epoch_std` | float | 'dex' | stat.stdev;phys.abund.Z | Standard deviation of the abundance of Neodymium [Nd/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra |
| `ndfe_gspspec_linescatter` | float | 'dex' | stat.error;phys.abund.Z | Uncertainty estimation of [Nd/Fe] abundance |
| `ndfe_gspspec_lower` | float | 'dex' | stat.value;phys.abund.Z | 16th percentile of the abundance of Neodymium [Nd/Fe] from GSP-Spec MatisseGauguin |
| `ndfe_gspspec_ulim` | float | 'dex' | phys.abund.Z;stat.min | Minimum value of [Nd/Fe] that can be measured. |
| `ndfe_gspspec_upper` | float | 'dex' | stat.value;phys.abund.Z | 84th percentile of the abundance of Neodymium [Nd/Fe] from GSP-Spec MatisseGauguin |
| `nfe_gspspec` | float | 'dex' | phys.abund.Z;stat.median | Abundance of Nitrogen [N/Fe] from GSP-Spec MatisseGauguin |
| `nfe_gspspec_calib` | float | 'dex' | phys.abund.Z;stat.median | Calibrated abundance of Nitrogen [N/Fe] from GSP-Spec MatisseGauguin |
| `nfe_gspspec_calib_lower` | float | 'dex' | stat.value;phys.abund.Z | Calibrated 16th percentile of the abundance of Nitrogen [N/Fe] from GSP-Spec MatisseGauguin |
| `nfe_gspspec_calib_upper` | float | 'dex' | stat.value;phys.abund.Z | Calibrated 84th percentile of the abundance of Nitrogen [N/Fe] from GSP-Spec MatisseGauguin |
| `nfe_gspspec_epoch_mean` | float | 'dex' | phys.abund.Z;stat.mean | Mean abundance of Nitrogen [N/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra |
| `nfe_gspspec_epoch_std` | float | 'dex' | stat.stdev;phys.abund.Z | Standard deviation of the abundance of Nitrogen [N/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra |
| `nfe_gspspec_linescatter` | float | 'dex' | stat.error;phys.abund.Z | Uncertainty estimation of [N/Fe] abundance |
| `nfe_gspspec_lower` | float | 'dex' | stat.value;phys.abund.Z | 16th percentile of the abundance of Nitrogen [N/Fe] from GSP-Spec MatisseGauguin |
| `nfe_gspspec_ulim` | float | 'dex' | phys.abund.Z;stat.min | Minimum value of [N/Fe] that can be measured. |
| `nfe_gspspec_upper` | float | 'dex' | stat.value;phys.abund.Z | 84th percentile of the abundance of Nitrogen [N/Fe] from GSP-Spec MatisseGauguin |
| `nife_gspspec` | float | 'dex' | phys.abund.Z;stat.median | Abundance of Nickel [Ni/Fe] from GSP-Spec MatisseGauguin |
| `nife_gspspec_calib` | float | 'dex' | phys.abund.Z;stat.median | Calibrated abundance of Nickel [Ni/Fe] from GSP-Spec MatisseGauguin |
| `nife_gspspec_calib_lower` | float | 'dex' | stat.value;phys.abund.Z | Calibrated 16th percentile of the abundance of Nickel [Ni/Fe] from GSP-Spec MatisseGauguin |
| `nife_gspspec_calib_upper` | float | 'dex' | stat.value;phys.abund.Z | Calibrated 84th percentile of the abundance of Nickel [Ni/Fe] from GSP-Spec MatisseGauguin |
| `nife_gspspec_epoch_mean` | float | 'dex' | phys.abund.Z;stat.mean | Mean abundance of Nickel [Ni/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra |
| `nife_gspspec_epoch_std` | float | 'dex' | stat.stdev;phys.abund.Z | Standard deviation of the abundance of Nickel [Ni/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra |
| `nife_gspspec_linescatter` | float | 'dex' | stat.value;phys.abund.Z | Uncertainty estimation of [Ni/Fe] abundance |
| `nife_gspspec_lower` | float | 'dex' | stat.value;phys.abund.Z | 16th percentile of the abundance of Nickel [Ni/Fe] from GSP-Spec MatisseGauguin |
| `nife_gspspec_ulim` | float | 'dex' | phys.abund.Z;stat.min | Minimum value of [Ni/Fe] that can be measured. |

## gaiadr4.ap_class

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `classlabel_dsc_joint` | char |  | meta.code.class | Class label from DSC based on the probabilities of both the Specmod and Allosmod classifiers |
| `classlabel_uca` | char |  | meta.code.class | Class assigned by UCA in the neuron that represents the source |
| `flags_uca` | char |  | meta.code.qual | Flags indicating the processing status from  UCA |
| `flags_oa` | char |  | meta.code.qual | Flags indicating the processing status and scientific quality from OA |
| `classlabel_oa` | char |  | meta.code.class | Class assigned by OA in the neuron that represents the source |
| `flags_dsc` | char |  | meta.code.qual | Flags indicating the processing status and scientific quality from DSC |
| `classprob_dsc_specmod_star` | float |  | stat.probability | Probability from DSC-Specmod of being a star using BP/RP spectra |
| `classprob_dsc_combmodsupp_star` | float |  | stat.probability | Probability from DSC-CombmodSupp of being a star using BP/RP spectra, photometry, and astrometry |
| `classprob_dsc_specmodsupp_quasar` | float |  | stat.probability | Probability from DSC-SpecmodSupp of being a quasar using BP/RP spectra, photometry, and astrometry |
| `classprob_dsc_combmodalpha_star` | float |  | stat.probability | Probability from DSC-CombmodAlpha of being a star using BP/RP spectra, photometry, and astrometry |
| `classprob_dsc_combmodsupp_galaxy` | float |  | stat.probability | Probability from DSC-CombmodSupp of being a galaxy using BP/RP spectra, photometry, and astrometry |
| `classprob_dsc_allosmod_star` | float |  | stat.probability | Probability from DSC-Allosmod of being a star  using photometry and astrometry |
| `neuron_oa_dist` | float |  | stat.fit.param | Distance between the source XP spectra and the OA neuron XP prototype that represents the source |
| `classprob_dsc_allosmod_galaxy` | float |  | stat.probability | Probability from DSC-Allosmod of being a galaxy  using photometry and astrometry |
| `classprob_dsc_combmodalpha_quasar` | float |  | stat.probability | Probability from DSC-CombmodAlpha of being a quasar using BP/RP spectra, photometry, and astrometry |
| `neuron_uca_dist` | float |  | stat.fit.param | Distance between the source XP spectra and the UCA neuron XP prototype that represents the source |
| `classprob_dsc_combmod_galaxy` | float |  | stat.probability | Probability from DSC-Combmod of being a galaxy using BP/RP spectra, photometry, and astrometry |
| `source_id` | long |  | meta.id;meta.main | Unique source identifier |
| `classprob_dsc_combmod_star` | float |  | stat.probability | Probability from DSC-Combmod of being a star using BP/RP spectra, photometry, and astrometry |
| `neuron_oa_dist_percentile_rank` | int |  | stat.fit.param | Percentile rank according to the distance distribution of the OA neuron that represents the source |
| `classprob_dsc_combmod_quasar` | float |  | stat.probability | Probability from DSC-Combmod of being a quasar using BP/RP spectra, photometry, and astrometry |
| `classprob_dsc_specmod_galaxy` | float |  | stat.probability | Probability from DSC-Specmod of being a galaxy using BP/RP spectra |
| `classprob_dsc_allosmod_quasar` | float |  | stat.probability | Probability from DSC-Allosmod of being a quasar using photometry and astrometry |
| `classprob_dsc_specmod_quasar` | float |  | stat.probability | Probability from DSC-Specmod of being a quasar using BP/RP spectra |
| `classprob_dsc_specmodsupp_galaxy` | float |  | stat.probability | Probability from DSC-SpecmodSupp of being a galaxy using BP/RP spectra, photometry, and astrometry |
| `classprob_dsc_combmodalpha_galaxy` | float |  | stat.probability | Probability from DSC-CombmodAlpha of being a galaxy using BP/RP spectra, photometry, and astrometry |
| `neuron_uca_id` | long |  | meta.id | Identifier of the UCA SOM map neuron that represents the source |
| `classprob_dsc_specmodsupp_star` | float |  | stat.probability | Probability from DSC-SpecmodSupp of being a star using BP/RP spectra, photometry, and astrometry |
| `classprob_dsc_combmodsupp_quasar` | float |  | stat.probability | Probability from DSC-CombmodSupp of being a quasar using BP/RP spectra, photometry, and astrometry |
| `neuron_oa_id` | long |  | stat.fit.param | Identifier of the OA SOM map neuron that represents the source |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `som_uca_id` | long |  | meta.id | Identifier of the UCA SOM map where the source belongs to |

## gaiadr4.ap_class_ir

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `flags_dsc` | char |  | meta.code.qual | Flags indicating the processing status and scientific quality from DSC |
| `classlabel_dsc_joint` | char |  | meta.code.class | Class label from DSC based on the probabilities of both the Specmod and Allosmod classifiers |
| `classprob_dsc_specmodsupp_quasar` | float |  | stat.probability | Probability from DSC-SpecmodSupp of being a quasar using BP/RP spectra, photometry, astrometry, supplemented with infrared photometry |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `classprob_dsc_specmod_star` | float |  | stat.probability | Probability from DSC-Specmod of being a star using BP/RP spectra |
| `classprob_dsc_combmodalpha_quasar` | float |  | stat.probability | Probability from DSC-CombmodAlpha of being a quasar using BP/RP spectra, photometry, astrometry, supplemented with infrared photometry |
| `classprob_dsc_combmod_star` | float |  | stat.probability | Probability from DSC-Combmod of being a star using BP/RP spectra, photometry, and astrometry, supplemented with infrared photometry |
| `classprob_dsc_combmod_quasar` | float |  | stat.probability | Probability from DSC-Combmod of being a quasar using BP/RP spectra, photometry, astrometry, supplemented with infrared photometry |
| `source_id` | long |  | meta.id;meta.main | Unique source identifier |
| `classprob_dsc_combmodsupp_quasar` | float |  | stat.probability | Probability from DSC-CombmodSupp of being a quasar using BP/RP spectra, photometry, astrometry, supplemented with infrared photometry |
| `classprob_dsc_allosmod_quasar` | float |  | stat.probability | Probability from DSC-Allosmod of being a quasar using photometry, astrometry, supplemented with infrared photometry |
| `classprob_dsc_specmod_quasar` | float |  | stat.probability | Probability from DSC-Specmod of being a quasar using BP/RP spectra |
| `classprob_dsc_allosmod_galaxy` | float |  | stat.probability | Probability from DSC-Allosmod of being a galaxy  using photometry, astrometry, supplemented with infrared photometry |
| `classprob_dsc_allosmod_star` | float |  | stat.probability | Probability from DSC-Allosmod of being a star  using photometry, astrometry, supplemented with infrared photometry |
| `classprob_dsc_combmodalpha_galaxy` | float |  | stat.probability | Probability from DSC-CombmodAlpha of being a galaxy using BP/RP spectra, photometry, astrometry, supplemented with infrared photometry |
| `classprob_dsc_combmodalpha_star` | float |  | stat.probability | Probability from DSC-CombmodAlpha of being a star using BP/RP spectra, photometry, astrometry, supplemented with infrared photometry |
| `classprob_dsc_combmod_galaxy` | float |  | stat.probability | Probability from DSC-Combmod of being a galaxy using BP/RP spectra, photometry, and astrometry, supplemented with infrared photometry |
| `classprob_dsc_combmodsupp_galaxy` | float |  | stat.probability | Probability from DSC-CombmodSupp of being a galaxy using BP/RP spectra, photometry, astrometry, supplemented with infrared photometry |
| `classprob_dsc_combmodsupp_star` | float |  | stat.probability | Probability from DSC-CombmodSupp of being a star using BP/RP spectra, photometry, astrometry, supplemented with infrared photometry |
| `classprob_dsc_specmod_galaxy` | float |  | stat.probability | Probability from DSC-Specmod of being a galaxy using BP/RP spectra |
| `classprob_dsc_specmodsupp_galaxy` | float |  | stat.probability | Probability from DSC-SpecmodSupp of being a galaxy using BP/RP spectra, photometry, astrometry, supplemented with infrared photometry |
| `classprob_dsc_specmodsupp_star` | float |  | stat.probability | Probability from DSC-SpecmodSupp of being a star using BP/RP spectra, photometry, astrometry, supplemented with infrared photometry |

## gaiadr4.ap_emission

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `classlabel_espels` | char |  | meta.code.class | Adopted ELS class label from ESP-ELS |
| `activityindex_input` | char |  | meta.code | Source of input stellar parameters for the computation of the activity index by ESP-CS |
| `classlabel_espels_mode` | char |  | meta.code.class | Processing mode adopted by ESP-ELS to derive the class label |
| `flags_espels_classlabel` | char |  | meta.code.class | Quality flag of the adopted ELS class label from ESP-ELS |
| `classprob_espels_wcstar` | float |  | stat.probability | Probability from ESP-ELS of being a Wolf-Rayet star of type WC |
| `teff_espcs_lower` | float | K | stat.value;phys.temperature.effective | Lower confidence level (16%) of effective temperature from ESP-CS |
| `classprob_espels_ttauristar` | float |  | stat.probability | Probability from ESP-ELS of being a T Tauri Star |
| `activityindex_t2_phot` | float | nm | spect.index | Activity index measured on the CaII (854.2nm) line by ESP-CS with input APs from GSP-Phot |
| `activityindex_t2_espcs` | float | nm | spect.index | Activity index measured on the CaII (854.2nm) line by ESP-CS with input APs from ESP-CS |
| `activityflux_t1_phot_uncertainty` | float |  | spect.index | Uncertainty in the activity flux measured on the CaII (849.8nm) with input APs from GSP-Phot |
| `activityflux_t3_espcs_uncertainty` | float |  | spect.index | Uncertainty in the activity flux measured on the CaII (866.2nm) line with input APs from ESP-CS |
| `activityindex_t1_spec_uncertainty` | float | nm | spect.index | Uncertainty in the activity index measured on the CaII (849.8nm) with input APs from GSP-Spec |
| `azero_espcs_upper` | float | mag | stat.value;phys.absorption;em.opt.V | Upper confidence level (84%) of monochromatic extinction at 542.9 nm from ESP-CS |
| `activityflux_t2_phot` | float |  | spect.index | Activity flux measured on the CaII (854.2nm) line by ESP-CS with input APs from GSP-Phot |
| `activityflux_t2_phot_uncertainty` | float |  | spect.index | Uncertainty in the activity flux measured on the CaII (854.2nm) with input APs from GSP-Phot |
| `activityindex_t1_phot` | float | nm | spect.index | Activity index measured on the CaII (849.8nm) line by ESP-CS with input APs from GSP-Phot |
| `activityflux_t2_espcs` | float |  | spect.index | Activity flux measured on the CaII (854.2nm) line by ESP-CS with input APs from ESP-CS |
| `logg_espcs` | float | log(cm.s**-2) | phys.gravity | Surface gravity from ESP-CS assuming a magnetospheric accretion model |
| `activityindex_t1_espcs_uncertainty` | float | nm | spect.index | Uncertainty in the activity index measured on the CaII (849.8nm) with input APs from ESP-CS |
| `activityflux_t3_spec` | float |  | spect.index | Activity flux measured on the CaII (866.2nm) line by ESP-CS with input APs from GSP-Spec |
| `activityindex_t2_phot_uncertainty` | float | mm | spect.index | Uncertainty in the activity index measured on the CaII (854.2nm) with input APs from GSP-Phot |
| `activityflux_t3_phot_uncertainty` | float |  | spect.index | Uncertainty in the activity flux measured on the CaII (866.2nm) line with input APs from GSP-Phot |
| `classprob_espels_dmestar` | float |  | stat.probability | Probability from ESP-ELS of being an active M dwarf Star |
| `azero_espcs_lower` | float | mag | stat.value;phys.absorption;em.opt.V | Lower confidence level (16%) of monochromatic extinction at 542.9 nm from ESP-CS |
| `activityflux_t1_espcs` | float |  | spect.index | Activity flux measured on the CaII (849.8nm) line by ESP-CS with input APs from ESP-CS |
| `activityflux_t3_espcs` | float |  | spect.index | Activity flux measured on the CaII (866.2nm) line by ESP-CS with input APs from ESP-CS |
| `activityflux_t2_espcs_uncertainty` | float |  | spect.index | Uncertainty in the activity flux measured on the CaII (854.2nm) with input APs from ESP-CS |
| `massaccrrate_espcs_lower` | float | solMass.yr**-1 | arith.rate;phys.mass;stat.value | Lower confidence level (16%) of Log10 of mass accretion rate from ESP-CS |
| `classprob_espels_pne` | float |  | stat.probability | Probability from ESP-ELS of being a planetary nebula |
| `accrfillfactor_espcs_lower` | float |  | arith.factor;stat.filling;stat.value | Lower confidence level (16%) of filling factor of the hot spot due to mass accretion from ESP-CS |
| `activityindex_t3_espcs` | float | nm | spect.index | Activity index measured on the CaII (866.2nm) line by ESP-CS with input APs from ESP-CS |
| `teff_espcs` | float | K | phys.temperature.effective | Effective temperature from ESP-CS assuming a magnetospheric accretion model |
| `logg_espcs_lower` | float | log(cm.s**-2) | stat.value;phys.gravity | Lower confidence level (16% )of surface gravity from ESP-CS |
| `massaccrrate_espcs_upper` | float | solMass.yr**-1 | arith.rate;phys.mass;stat.value | Upper confidence level(84%) of Log10 of mass accretion rate from ESP-CS |
| `activityindex_t3_spec_uncertainty` | float | nm | spect.index | Uncertainty in the activity index measured on the CaII (866.2nm) line with input APs from GSP-Spec |
| `activityindex_t3_spec` | float | nm | spect.index | Activity index measured on the CaII (866.2nm) line by ESP-CS with input APs from GSP-Spec |
| `activityflux_uncertainty` | float |  | spect.index | Uncertainty in activityfluxEspcs |
| `accrfillfactor_espcs` | float |  | arith.factor;stat.filling | Filling factor of the hot spot due to mass accretion from ESP-CS |
| `accrfillfactor_espcs_upper` | float |  | arith.factor;stat.filling;stat.value | Upper confidence level (84%) of filling factor of the hot spot due to mass accretion from ESP-CS |
| `activityflux` | float |  | spect.index | Activity flux measured on the CaII triplet |
| `activityflux_t1_espcs_uncertainty` | float |  | spect.index | Uncertainty in the activity flux measured on the CaII (849.8nm) with input APs from ESP-CS |
| `activityflux_t1_phot` | float |  | spect.index | Activity flux measured on the CaII (849.8nm) line by ESP-CS with input APs from GSP-Phot |
| `activityflux_t1_spec` | float |  | spect.index | Activity flux measured on the CaII (849.8nm) line by ESP-CS with input APs from GSP-Spec |
| `activityflux_t1_spec_uncertainty` | float |  | spect.index | Uncertainty in the activity flux measured on the CaII (849.8nm) with input APs from GSP-Spec |
| `activityflux_t2_spec` | float |  | spect.index | Activity flux measured on the CaII (854.2nm) line by ESP-CS with input APs from GSP-Spec |
| `activityflux_t2_spec_uncertainty` | float |  | spect.index | Uncertainty in the activity flux measured on the CaII (854.2nm) with input APs from GSP-Spec |
| `activityflux_t3_phot` | float |  | spect.index | Activity flux measured on the CaII (866.2nm) line by ESP-CS with input APs from GSP-Phot |
| `activityflux_t3_spec_uncertainty` | float |  | spect.index | Uncertainty in the activity flux measured on the CaII (866.2nm) line with input APs from GSP-Spec |
| `activityindex` | float | nm | spect.index | Chromospheric activity index from ESP-CS, measured on the calcium triplet using RVS spectra |
| `activityindex_t1_espcs` | float | nm | spect.index | Activity index measured on the CaII (849.8nm) line by ESP-CS with input APs from ESP-CS |
| `activityindex_t1_phot_uncertainty` | float | nm | spect.index | Uncertainty in the activity index measured on the CaII (849.8nm) with input APs from GSP-Phot |
| `activityindex_t1_spec` | float | nm | spect.index | Activity index measured on the CaII (849.8nm) line by ESP-CS with input APs from GSP-Spec |
| `activityindex_t2_espcs_uncertainty` | float | mm | spect.index | Uncertainty in the activity index measured on the CaII (854.2nm) with input APs from ESP-CS |
| `activityindex_t2_spec` | float | nm | spect.index | Activity index measured on the CaII (854.2nm) line by ESP-CS with input APs from GSP-Spec |
| `activityindex_t2_spec_uncertainty` | float | mm | spect.index | Uncertainty in the activity index measured on the CaII (854.2nm) with input APs from GSP-Spec |
| `activityindex_t3_espcs_uncertainty` | float | nm | spect.index | Uncertainty in the activity index measured on the CaII (866.2nm) line with input APs from ESP-CS |
| `activityindex_t3_phot` | float | nm | spect.index | Activity index measured on the CaII (866.2nm) line by ESP-CS with input APs from GSP-Phot |
| `activityindex_t3_phot_uncertainty` | float | nm | spect.index | Uncertainty in the activity index measured on the CaII (866.2nm) line with input APs from GSP-Phot |
| `activityindex_uncertainty` | float | nm | stat.error;spect.index | Uncertainty in the chromospheric activity index from ESP-CS |
| `azero_espcs` | float | mag | phys.absorption;em.opt.V | Monochromatic extinction at 542.9 nm from ESP-CS assuming a magnetospheric accretion model |
| `classprob_espels_bestar` | float |  | stat.probability | Probability from ESP-ELS of being a Be Star |
| `classprob_espels_herbigstar` | float |  | stat.probability | Probability from ESP-ELS of being a Herbig Ae/Be Star |
| `classprob_espels_wnstar` | float |  | stat.probability | Probability from ESP-ELS of being a Wolf-Rayet star of type WN |
| `logg_espcs_upper` | float | log(cm.s**-2) | stat.value;phys.gravity | Upper confidence level (84%) of surface gravity from ESP-CS |
| `massaccrrate_espcs` | float | solMass.yr**-1 | arith.rate;phys.mass | Log10 of Mass accretion rate from ESP-CS |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `source_id` | long |  | meta.id;meta.main | Unique source identifier |
| `teff_espcs_upper` | float | K | stat.value;phys.temperature.effective | Upper confidence level (84%) of effective temperature from ESP-CS |
| `feh_espcs_lower` | float | 'dex' | stat.value;phys.abund.Z | Lower confidence level (16%) of global iron abundance from ESP-CS |
| `feh_espcs` | float | 'dex' | phys.abund.Z | Global iron abundance from ESP-CS assuming a magnetospheric accretion model |
| `feh_espcs_upper` | float | 'dex' | stat.value;phys.abund.Z | Upper confidence level (84%) of global iron abundance from ESP-CS |

## gaiadr4.ap_hot

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `flags_esphs` | char |  | meta.code.qual | Processing/quality flags of the ESP-HS parametrisation |
| `processmode_esphs` | char |  | meta.code | Processing mode adopted by ESP-HS to derive the astrophysical parameters |
| `ebpminrp_esphs` | float | mag | phot.color.excess;em.opt | Reddening in BP minus RP colour from ESP-HS |
| `vsini_esphs_uncertainty` | float | km.s**-1 | stat.error;phys.veloc.rotat | Uncertainty on the projected rotational velocity provided by ESP-HS |
| `av_esphs_uncertainty` | float | mag | phys.magField | Uncertainty on the interstellar extinction in the Johnson V band provided by ESP-HS |
| `logg_esphs_uncertainty` | float | log(cm.s**-2) | stat.error;phys.gravity | Uncertainty on the surface gravity provided by ESP-HS |
| `vsini_esphs` | float | km.s**-1 | phys.veloc.rotat | Projected rotational velocity from ESP-HS |
| `rzeromag_esphs` | float |  | phys | Total-to-selective extinction ratio to be used in the extinction curve |
| `ebpminrp_esphs_uncertainty` | float | mag | stat.error;phot.color.excess;em.opt | Uncertainty on the E(BP-RP) reddening provided by ESP-HS |
| `delta_rv_esphs` | float | km.s**-1 | spect.dopplerVeloc | Radial velocity offset from published value imposed during the fitting of the RVS spectrum |
| `av_esphs` | float | mag | phys.magField | Broadband interstellar extinction in the Johnson V band from ESP-HS |
| `rvmag_esphs_uncertainty` | float |  | phys | Uncertainty on the broadband total-to-selective extinction ratio measured by ESP-HS |
| `source_id` | long |  | meta.id;meta.main | Unique source identifier |
| `logg_esphs` | float | log(cm.s**-2) | phys.gravity | Surface gravity from ESP-HS |
| `teff_esphs` | float | K | phys.temperature.effective | Effective temperature from ESP-HS |
| `ag_esphs` | float | mag | phys.absorption;em.opt | Interstellar extinction in G band from ESP-HS |
| `ag_esphs_uncertainty` | float | mag | stat.error;phys.absorption;em.opt | Uncertainty on the interstellar extinction in the G band derived by ESP-HS |
| `azero_esphs` | float | mag | phys.absorption;em.opt.V | Monochromatic extinction from ESP-HS |
| `azero_esphs_uncertainty` | float | mag | stat.error;phys.absorption;em.opt.V | Uncertainty on the monochromatic extinction derived by ESP-HS |
| `ebminv_esphs` | float | mag | phys.magField | Colour excess in Johnson B and V bands due to interstellar reddening from ESP-HS |
| `ebminv_esphs_uncertainty` | float | mag | phys.magField | Uncertainty on the colour excess B minus V due to interstellar reddening measured by ESP-HS |
| `rvmag_esphs` | float |  | phys | Broadband total-to-selective extinction ratio in the Johnson V band |
| `rzeromag_esphs_uncertainty` | float |  | phys | Uncertainty on the total-to-selective extinction ratio derived by ESP-HS |
| `teff_esphs_uncertainty` | float | K | stat.error;phys.temperature.effective | Uncertainty on the effective temperature provided by ESP-HS |
| `feh_esphs` | float | 'dex' | phys.abund | Global iron abundance derived by ESP-HS |
| `feh_esphs_uncertainty` | float | 'dex' | stat.error;phys.abund | Uncertainty on the global iron abundance derived by ESP-HS |

## gaiadr4.ap_rvs

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `flags_gspspec` | char |  | meta.code.status | Catalogue flags for GSP-Spec MatisseGauguin |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `flags_flame_spec` | char |  | meta.code.qual | Flag indicating quality of parameters from FLAME |
| `flags_gspspec_ann` | char |  | meta.code.status | Catalogue flags for GSP-Spec ANN |
| `alphafe_gspspec_upper_calib` | float | 'dex' | stat.value;phys.abund | Calibrated 84th percentile of [alpha/Fe] from GSP-Spec MatisseGauguin using RVS spectra and Monte Carlo realisations |
| `logg_gspspec_lower` | float | log(cm.s**-2) | stat.value;phys.gravity | 16th percentile of the logarithm of the stellar surface gravity from GSP-Spec MatisseGauguin using RVS spectra and Monte Carlo realisations |
| `alphafe_gspspec_epoch_std` | float | 'dex' | stat.stdev;phys.abund | Standard deviation of [alpha/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations |
| `logposterior_flame_spec` | float |  | stat.param;stat.median | Median log-posterior of the MCMC samples from FLAME inference on model parameters |
| `contpolyfit1_gspspec` | float |  | stat.fit.param | Coefficient of the first degree term in the continuum normalization polynomial used by GSP-Spec |
| `age_flame_spec_upper` | float | Gyr | stat.value;time.age | Upper confidence level (84%) of FLAME age |
| `logg_flame_model_spec_upper` | float | log(cm.s**-2) | phys.gravity;stat.value | Upper confidence level (84%) of the model surface gravity from FLAME |
| `contpolyfit0_gspspec` | float |  | stat.fit.param | Independent term of the continuum normalization polynomial used by GSP-Spec |
| `mh_gspspec_epoch_ntransits` | int |  | meta.number | Number of transits used in the computation of the mean metallicity |
| `logchisq_gspspec` | float |  | stat.fit.chi2 | Logarithm of the goodness-of-fit for the GSP-Spec MatisseGauguin parameters |
| `logg_gspspec_ann_lower` | float | log(cm.s**-2) | stat.value;phys.gravity | Lower confidence level (16%) of surface gravity from GSP-Spec ANN using RVS spectra and Monte Carlo realisations |
| `feh_gspspec_upper` | float | 'dex' | stat.value;phys.abund.Fe | 84th percentile of global iron abundance [Fe/H] from GSP-Spec MatisseGauguin using RVS spectra and Monte Carlo realisations |
| `lum_flame_spec` | float | solLum | phys.luminosity | Luminosity of the star from FLAME using G band magnitude, extinction, parallax and a bolometric correction |
| `feh_gspspec` | float | 'dex' | phys.abund.Fe;stat.median | Global iron abundance [Fe/H] from GSP-Spec MatisseGauguin using RVS spectra and Monte Carlo realisations |
| `mh_gspspec_epoch_std` | float | 'dex' | stat.stdev;phys.abund.Fe | Standard deviation of the global metallicity from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations |
| `logg_flame_model_spec` | float | log(cm.s**-2) | phys.gravity | Model surface gravity from FLAME |
| `bc_flame_spec` | float | mag | phot.mag.bc | Bolometric correction applied to derive the FLAME luminosity using GSP-Spec parameters |
| `mh_flame_model_spec_upper` | float | 'dex' | phys.abund.Fe;stat.value | Upper confidence level (84%) of the model metallicity from FLAME |
| `alphafe_gspspec_ann_upper` | float | 'dex' | stat.value;phys.abund | Upper confidence level (84%) of [alpha/Fe] from GSP-Spec ANN using RVS spectra and Monte Carlo realisations |
| `logg_flame_model_spec_lower` | float | log(cm.s**-2) | phys.gravity;stat.value | Lower confidence level (16%) of the model surface gravity from FLAME |
| `lum_flame_spec_upper` | float | solLum | stat.value;phys.luminosity | Upper confidence level (84%) of FLAME luminosity |
| `mh_gspspec_ann_upper` | float | 'dex' | stat.value;phys.abund | Upper confidence level (84%) of global metallicity  from GSP-Spec ANN using RVS spectra and Monte Carlo realisations |
| `gravredshift_flame_spec_upper` | float | km.s**-1 | stat.value;src.redshift | Upper confidence level (84%) of the FLAME parameter gravredshift |
| `contpolyfit4_gspspec` | float |  | stat.fit.param | Coefficient of the fourth degree term in the continuum normalization polynomial used by GSP-Spec |
| `mass_flame_spec_lower` | float | solMass | stat.value;phys.mass | Lower confidence level (16%) of FLAME mass |
| `mass_flame_spec_upper` | float | solMass | stat.value;phys.mass | Upper confidence level (84%) of FLAME mass |
| `logg_gspspec_ann` | float | log(cm.s**-2) | phys.gravity | Surface gravity from GSP-Spec ANN using RVS spectra and Monte Carlo realisations |
| `lum_flame_spec_lower` | float | solLum | stat.value;phys.luminosity | Lower confidence level (16%) of FLAME luminosity |
| `logg_gspspec_upper` | float | log(cm.s**-2) | stat.value;phys.gravity | 84th percentile of the logarithm of the stellar surface gravity from GSP-Spec MatisseGauguin using RVS spectra and Monte Carlo realisations |
| `age_flame_spec` | float | Gyr | time.age | Age of the star from FLAME using stellar models, see FLAME mass for details |
| `age_flame_spec_lower` | float | Gyr | stat.value;time.age | Lower confidence level (16%) of FLAME age |
| `alphafe_gspspec_epoch_ntransits` | int |  | meta.number | Number of transits used in the computation of the mean [alpha/Fe] |
| `bc_flame_spec_lower` | float | mag | phot.mag.bc | Lower confidence level (16%) of the FLAME bolometric correction |
| `bc_flame_spec_upper` | float | mag | phot.mag.bc | Upper confidence level (84%) of the FLAME bolometric correction |
| `contpolyfit2_gspspec` | float |  | stat.fit.param | Coefficient of the second degree term in the continuum normalization polynomial used by GSP-Spec |
| `contpolyfit3_gspspec` | float |  | stat.fit.param | Coefficient of the third degree term in the continuum normalization polynomial used by GSP-Spec |
| `evolstage_flame_spec` | float |  | src.class;time.phase | Evolutionary stage of the star from FLAME using stellar models, see FLAME mass for details |
| `evolstage_flame_spec_lower` | float |  | stat.value;time.phase | Lower confidence level (16%) of the FLAME evolutionary stage |
| `evolstage_flame_spec_upper` | float |  | stat.value;time.phase | Upper confidence level (84%) of the FLAME evolutionary stage |
| `gravredshift_flame_spec` | float | km.s**-1 | src.redshift | Radial velocity correction due to the gravitational redshift from FLAME using GSP-Spec logg and FLAME radius |
| `gravredshift_flame_spec_lower` | float | km.s**-1 | stat.value;src.redshift | Lower confidence level (16%) of the FLAME parameter gravredshift |
| `logchisq_gspspec_ann` | float |  | stat.fit.chi2 | Logarithm of the goodness-of-fit for the GSP-Spec ANN parameters |
| `logchisq_gspspec_epoch_mean` | float |  | stat.fit.chi2;stat.mean | Mean logarithm of the goodness-of-fit for the GSP-Spec MatisseGauguin parameters from epoch spectra |
| `logchisq_gspspec_epoch_std` | float |  | stat.fit.chi2 | Standard deviation of the logarithm of the goodness-of-fit for the GSP-Spec MatisseGauguin parameters from epoch spectra |
| `logg_gspspec` | float | log(cm.s**-2) | phys.gravity;stat.median | Logarithm of the stellar surface gravity from GSP-Spec MatisseGauguin using RVS spectra and Monte Carlo realisations |
| `logg_gspspec_ann_upper` | float | log(cm.s**-2) | stat.value;phys.gravity | Upper confidence level (84%) of surface gravity from GSP-Spec ANN using RVS spectra and Monte Carlo realisations |
| `logg_gspspec_calib` | float | log(cm.s**-2) | phys.gravity;stat.median | Calibrated  logarithm of the stellar surface gravity from GSP-Spec MatisseGauguin using RVS spectra and Monte Carlo realisations |
| `logg_gspspec_epoch_mean` | float | log(cm.s**-2) | phys.gravity;stat.mean | Mean logarithm of the stellar surface gravity from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations |
| `logg_gspspec_epoch_std` | float | log(cm.s**-2) | stat.stdev;phys.gravity | Standard deviation of the logarithm of the stellar surface gravity from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations |
| `logg_gspspec_lower_calib` | float | log(cm.s**-2) | stat.value;phys.gravity | Calibrated 16th percentile of the logarithm of the stellar surface gravity from GSP-Spec MatisseGauguin using RVS spectra and Monte Carlo realisations |
| `logg_gspspec_upper_calib` | float | log(cm.s**-2) | stat.value;phys.gravity | Calibrated 84th percentile of the logarithm of the stellar surface gravity from GSP-Spec MatisseGauguin using RVS spectra and Monte Carlo realisations |
| `lum_flame_model_spec` | float | solLum | phys.luminosity.fun | Model luminosity from FLAME |
| `lum_flame_model_spec_lower` | float | solLum | phys.luminosity.fun;stat.value | Lower confidence level (16%) of the model luminosity from FLAME |
| `lum_flame_model_spec_upper` | float | solLum | phys.luminosity.fun;stat.value | Upper confidence level (84%) of the model luminosity from FLAME |
| `mass_flame_spec` | float | solMass | phys.mass | Mass of the star from FLAME using stellar models, the FLAME luminosity and GSP-Spec parameters |
| `radius_flame_spec` | float | solRad | phys.size.radius | Radius of the star from FLAME using effective temperature from GSP-Spec and luminosity from FLAME |
| `radius_flame_spec_lower` | float | solRad | stat.value;phys.size.radius | Lower confidence level (16%) of FLAME radius |
| `radius_flame_spec_upper` | float | solRad | stat.value;phys.size.radius | Upper confidence level (84%) of FLAME radius |
| `rv_gspspec_epoch_mean` | float | km.s**-1 | phys.veloc;stat.mean | Mean radial velocity from GSP-Spec using epoch RVS spectra |
| `rv_gspspec_epoch_std` | float | km.s**-1 | stat.stdev;phys.veloc | Standard deviation of the radial velocity of the epoch RVS spectra measured by GSP-Spec |
| `source_id` | long |  | meta.id;meta.main | Unique source identifier |
| `teff_flame_model_spec` | float | K | phys.temperature.effective | Model effective temperature from FLAME |
| `teff_flame_model_spec_lower` | float | K | phys.temperature.effective;stat.value | Lower confidence level (16%) of the model effective temperature from FLAME |
| `teff_flame_model_spec_upper` | float | K | phys.temperature.effective;stat.value | Upper confidence level (84%) of the model effective temperature from FLAME |
| `teff_gspspec` | float | K | phys.temperature.effective;stat.median | Effective temperature from GSP-Spec MatisseGauguin using RVS spectra and Monte Carlo realisations |
| `teff_gspspec_ann` | float | K | phys.temperature.effective | Effective temperature from GSP-Spec ANN using RVS spectra and Monte Carlo realisations |
| `teff_gspspec_ann_lower` | float | K | stat.value;phys.temperature.effective | Lower confidence level (16%) of effective temperature from GSP-Spec ANN using RVS spectra and Monte Carlo realisations |
| `teff_gspspec_ann_upper` | float | K | stat.value;phys.temperature.effective | Upper confidence level (84%) of effective temperature from GSP-Spec ANN using RVS spectra and Monte Carlo realisations |
| `teff_gspspec_calib` | float | K | phys.temperature.effective;stat.median | Calibrated effective temperature from GSP-Spec MatisseGauguin using RVS spectra and Monte Carlo realisations |
| `teff_gspspec_epoch_mean` | float | K | phys.temperature.effective;stat.mean | Mean effective temperature from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations |
| `teff_gspspec_epoch_std` | float | K | stat.stdev;phys.temperature.effective | Standard deviation of the effective temperature from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations |
| `teff_gspspec_lower` | float | K | stat.value;phys.temperature.effective | 16th percentile of effective temperature from GSP-Spec MatisseGauguin using RVS spectra and Monte Carlo realisations |
| `teff_gspspec_lower_calib` | float | K | stat.value;phys.temperature.effective | Calibrated 16th percentile of effective temperature from GSP-Spec MatisseGauguin using RVS spectra and Monte Carlo realisations |
| `teff_gspspec_upper` | float | K | stat.value;phys.temperature.effective | 84th percentile of effective temperature from GSP-Spec MatisseGauguin using RVS spectra and Monte Carlo realisations |
| `teff_gspspec_upper_calib` | float | K | stat.value;phys.temperature.effective | Calibrated 84th percentile of effective temperature from GSP-Spec MatisseGauguin using RVS spectra and Monte Carlo realisations |
| `mh_flame_model_spec_lower` | float | 'dex' | phys.abund.Fe;stat.value | Lower confidence level (16%) of the model metallicity from FLAME |
| `feh_gspspec_lower` | float | 'dex' | stat.value;phys.abund.Fe | 16th percentile of global iron abundance [Fe/H] from GSP-Spec MatisseGauguin using RVS spectra and Monte Carlo realisations |
| `alphafe_gspspec_ann_lower` | float | 'dex' | stat.value;phys.abund | Lower confidence level (16%) of [alpha/Fe] from GSP-Spec ANN using RVS spectra and Monte Carlo realisations |
| `alphafe_gspspec` | float | 'dex' | phys.abund;stat.median | Abundance of alpha-elements [alpha/Fe] with respect to iron from GSP-Spec MatisseGauguin using RVS spectra and Monte Carlo realisations |
| `alphafe_gspspec_ann` | float | 'dex' | phys.abund | Abundance of alpha-elements with respect to iron from GSP-Spec ANN using RVS spectra and Monte Carlo realisations |
| `alphafe_gspspec_calib` | float | 'dex' | phys.abund;stat.median | Calibrated abundance of alpha-elements [alpha/Fe] with respect to iron from GSP-Spec MatisseGauguin using RVS spectra and Monte Carlo realisations |
| `alphafe_gspspec_epoch_mean` | float | 'dex' | phys.abund;stat.mean | Mean abundance of [alpha/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations |
| `alphafe_gspspec_lower` | float | 'dex' | stat.value;phys.abund | 16th percentile of [alpha/Fe] from GSP-Spec MatisseGauguin using RVS spectra and Monte Carlo realisations |
| `alphafe_gspspec_lower_calib` | float | 'dex' | stat.value;phys.abund | Calibrated 16th percentile of [alpha/Fe] from GSP-Spec MatisseGauguin using RVS spectra and Monte Carlo realisations |
| `alphafe_gspspec_upper` | float | 'dex' | stat.value;phys.abund | 84th percentile of [alpha/Fe] from GSP-Spec MatisseGauguin using RVS spectra and Monte Carlo realisations |
| `mh_flame_model_spec` | float | 'dex' | phys.abund.Fe | Model metallicity from FLAME using stellar models, see FLAME mass for details |
| `mh_gspspec` | float | 'dex' | phys.abund.Fe;stat.median | Global metallicity [M/H] from GSP-Spec MatisseGauguin using RVS spectra and Monte Carlo realisations |
| `mh_gspspec_ann` | float | 'dex' | phys.abund | Global metallicity from GSP-Spec ANN using RVS spectra and Monte Carlo realisations |
| `mh_gspspec_ann_lower` | float | 'dex' | stat.value;phys.abund | Lower confidence level (16%) of global metallicity from GSP-Spec ANN using RVS spectra and Monte Carlo realisations |
| `mh_gspspec_calib` | float | 'dex' | phys.abund.Fe;stat.median | Calibrated global metallicity [M/H] from GSP-Spec MatisseGauguin using RVS spectra and Monte Carlo realisations |
| `mh_gspspec_epoch_mean` | float | 'dex' | phys.abund.Fe;stat.mean | Mean global metallicity [M/H] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations |
| `mh_gspspec_lower` | float | 'dex' | stat.value;phys.abund.Fe | 16th percentile of global metallicity [M/H] from GSP-Spec MatisseGauguin using RVS spectra and Monte Carlo realisations |
| `mh_gspspec_lower_calib` | float | 'dex' | stat.value;phys.abund.Fe | Calibrated 16th percentile of global metallicity [M/H] from GSP-Spec MatisseGauguin using RVS spectra and Monte Carlo realisations |
| `mh_gspspec_upper` | float | 'dex' | stat.value;phys.abund.Fe | 84th percentile of global metallicity [M/H] from GSP-Spec MatisseGauguin using RVS spectra and Monte Carlo realisations |
| `mh_gspspec_upper_calib` | float | 'dex' | stat.value;phys.abund.Fe | Calibrated 84th percentile of global metallicity [M/H] from GSP-Spec MatisseGauguin using RVS spectra and Monte Carlo realisations |

## gaiadr4.ap_rvs_epoch

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `flags_gspspec` | char |  | meta.code.status | Catalogue flags for the GSP-Spec MatisseGauguin analysis of epoch RVS spectra |
| `delta_rv_gspspec` | double | km.s**-1 | phys.veloc | Radial velocity deviation from CU6 solution from GSP-Spec |
| `alfe_gspspec_nlines` | int |  | meta.number | Number of lines used for [Al/Fe] abundance estimation from epoch RVS spectra |
| `cafe_gspspec_nlines` | int |  | meta.number | Number of lines used for [Ca/Fe] abundance estimation from epoch RVS spectra |
| `cefe_gspspec_nlines` | int |  | meta.number | Number of lines used for [Ce/Fe] abundance estimation from epoch RVS spectra |
| `clfe_gspspec_nlines` | int |  | meta.number | Number of lines used for [Cl/Fe] abundance estimation from epoch RVS spectra |
| `crfe_gspspec_nlines` | int |  | meta.record | Number of lines used for [Cr/Fe] abundance estimation from epoch RVS spectra |
| `feiim_gspspec_nlines` | int |  | meta.number | Number of lines used for [FeII/M] abundance estimation from epoch RVS spectra |
| `fem_gspspec_nlines` | int |  | meta.number | Number of lines used for [Fe/M] abundance estimation from epoch RVS spectra |
| `hffe_gspspec_nlines` | int |  | meta.number | Number of lines used for [Hf/Fe] abundance estimation from epoch RVS spectra |
| `kfe_gspspec_nlines` | int |  | meta.number | Number of lines used for [K/Fe] abundance estimation from epoch RVS spectra |
| `logchisq_gspspec` | float |  | stat.fit.chi2 | Logarithm of the goodness-of-fit for the GSP-Spec MatisseGauguin epoch parameters |
| `logg_gspspec` | float | log(cm.s**-2) | phys.gravity;stat.median | Logarithm of the stellar surface gravity from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations |
| `logg_gspspec_lower` | float | log(cm.s**-2) | stat.value;phys.gravity | 16th percentile of the logarithm of the stellar surface gravity from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations |
| `logg_gspspec_upper` | float | log(cm.s**-2) | stat.value;phys.gravity | 84th percentile of the logarithm of the stellar surface gravity from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations |
| `mgfe_gspspec_nlines` | int |  | meta.number | Number of lines used for [Mg/Fe] abundance estimation from epoch RVS spectra |
| `nafe_gspspec_nlines` | int |  | meta.number | Number of lines used for [Na/Fe] abundance estimation from epoch RVS spectra |
| `ndfe_gspspec_nlines` | int |  | meta.number | Number of lines used for [Nd/Fe] abundance estimation from epoch RVS spectra |
| `nfe_gspspec_nlines` | int |  | meta.number | Number of lines used for [N/Fe] abundance estimation from epoch RVS spectra |
| `nife_gspspec_nlines` | int |  | meta.number | Number of lines used for [Ni/Fe] abundance estimation from epoch RVS spectra |
| `observation_time` | double | d | time.epoch | Barycentric light-travel time corrected timestamp for each observation |
| `pfe_gspspec_nlines` | int |  | meta.number | Number of lines used for [P/Fe] abundance estimation from epoch RVS spectra |
| `sfe_gspspec_nlines` | int |  | meta.number | Number of lines used for [S/Fe] abundance estimation from epoch RVS spectra |
| `alfe_gspspec_linescatter` | float | 'dex' | stat.value;phys.abund.Z | Uncertainty estimation of [Al/Fe] abundance using N lines of the element using epoch RVS spectra |
| `sife_gspspec_nlines` | int |  | meta.number | Number of lines used for [Si/Fe] abundance estimation from epoch RVS spectra |
| `smfe_gspspec_nlines` | int |  | meta.number | Number of lines used for [Sm/Fe] abundance estimation from epoch RVS spectra |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `source_id` | long |  | meta.id;meta.main | Unique source identifier |
| `srfe_gspspec_nlines` | int |  | meta.number | Number of lines used for [Sr/Fe] abundance estimation from epoch RVS spectra |
| `teff_gspspec` | float | K | phys.temperature.effective;stat.median | Effective temperature from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations |
| `teff_gspspec_lower` | float | K | stat.value;phys.temperature.effective | 16th percentile of effective temperature from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations |
| `teff_gspspec_upper` | float | K | stat.value;phys.temperature.effective | 84th percentile of effective temperature from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations |
| `tife_gspspec_nlines` | int |  | meta.number | Number of lines used for [Ti/Fe] abundance estimation from epoch RVS spectra |
| `transit_id` | long |  | meta.id.assoc | Transit Identifier |
| `zrfe_gspspec_nlines` | int |  | meta.number | Number of lines used for [Zr/Fe] abundance estimation from epoch RVS spectra |
| `alfe_gspspec` | float | 'dex' | phys.abund.Z;stat.median | Abundance of Aluminum [Al/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations, applied to the individual N lines of the element |
| `alfe_gspspec_lower` | float | 'dex' | stat.value;phys.abund.Z | 16th percentile of the abundance of Aluminum [Al/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations |
| `alfe_gspspec_ulim` | float | 'dex' | phys.abund.Z;stat.min | Minimum value of [Al/Fe] that can be measured. |
| `alfe_gspspec_upper` | float | 'dex' | stat.value;phys.abund.Z | 84th percentile of the abundance of Aluminum [Al/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations |
| `alphafe_gspspec` | float | 'dex' | phys.abund;stat.median | Abundance of alpha-elements [alpha/Fe] with respect to iron from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations |
| `alphafe_gspspec_lower` | float | 'dex' | stat.value;phys.abund | 16th percentile of the abundance of alpha-elements [alpha/Fe] with respect to iron from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations |
| `alphafe_gspspec_upper` | float | 'dex' | stat.value;phys.abund | 84th percentile of the abundance of alpha-elements [alpha/Fe] with respect to iron from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations |
| `cafe_gspspec` | float | 'dex' | phys.abund.Z;stat.median | Abundance of Calcium [Ca/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations, applied to the individual N lines of the element |
| `cafe_gspspec_linescatter` | float | 'dex' | stat.error;phys.abund.Z | Uncertainty estimation of [Ca/Fe] abundance determined from epoch RVS spectra using N lines of the element |
| `cafe_gspspec_lower` | float | 'dex' | stat.value;phys.abund.Z | 16th percentile of the abundance of Calcium [Ca/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations |
| `cafe_gspspec_ulim` | float | 'dex' | phys.abund.Z;stat.min | Minimum value of [Ca/Fe] that can be measured. |
| `cafe_gspspec_upper` | float | 'dex' | stat.value;phys.abund.Z | 84th percentile of the abundance of Calcium [Ca/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations |
| `cefe_gspspec` | float | 'dex' | phys.abund.Z;stat.median | Abundance of Cerium [Ce/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations, applied to the individual N lines of the element |
| `cefe_gspspec_linescatter` | float | 'dex' | stat.error;phys.abund.Z | Uncertainty estimation of [Ce/Fe] abundance determined from epoch RVS spectra using N lines of the element |
| `cefe_gspspec_lower` | float | 'dex' | stat.value;phys.abund.Z | 16th percentile of the abundance of Cerium [Ce/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations |
| `cefe_gspspec_ulim` | float | 'dex' | phys.abund.Z;stat.min | Minimum value of [Ce/Fe] that can be measured. |
| `cefe_gspspec_upper` | float | 'dex' | stat.value;phys.abund.Z | 84th percentile of the abundance of Cerium [Ce/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations |
| `clfe_gspspec` | float | 'dex' | phys.abund.Z;stat.median | Abundance of Chlorine [Cl/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations, applied to the individual N lines of the element |
| `clfe_gspspec_linescatter` | float | 'dex' | stat.value;phys.abund.Z | Uncertainty estimation of [Cl/Fe] abundance using N lines of the element using epoch RVS spectra |
| `clfe_gspspec_lower` | float | 'dex' | stat.value;phys.abund.Z | 16th percentile of the abundance of Chlorine [Cl/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations |
| `clfe_gspspec_ulim` | float | 'dex' | phys.abund.Z;stat.min | Minimum value of [Cl/Fe] that can be measured. |
| `clfe_gspspec_upper` | float | 'dex' | stat.value;phys.abund.Z | 84th percentile of the abundance of Chlorine [Cl/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations |
| `crfe_gspspec` | float | 'dex' | phys.abund.Z;stat.median | Abundance of Chromium [Cr/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations, applied to the individual N lines of the element |
| `crfe_gspspec_linescatter` | float | 'dex' | stat.error;phys.abund.Z | Uncertainty estimation of [Cr/Fe] abundance determined from epoch RVS spectra using N lines of the element |
| `crfe_gspspec_lower` | float | 'dex' | stat.value;phys.abund.Z | 16th percentile of the abundance of Chromium [Cr/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations |
| `crfe_gspspec_ulim` | float | 'dex' | phys.abund.Z;stat.min | Minimum value of [Cr/Fe] that can be measured. |
| `crfe_gspspec_upper` | float | 'dex' | stat.value;phys.abund.Z | 84th percentile of the abundance of Chromium [Cr/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations |
| `feiim_gspspec` | float | 'dex' | phys.abund.Fe;stat.median | Abundance of ionised iron [FeII/M] from GSP-Spec MatisseGauguin using RVS spectra and Monte Carlo realisations, applied to the individual N lines of the element |
| `feiim_gspspec_linescatter` | float | 'dex' | stat.error;phys.abund.Fe | Uncertainty estimation of [FeII/M] abundance determined from epoch RVS spectra using N lines of the element |
| `feiim_gspspec_lower` | float | 'dex' | stat.value;phys.abund.Fe | 16th percentile of the abundance of ionised iron [FeII/M] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations |
| `feiim_gspspec_ulim` | float | 'dex' | phys.abund.Fe;stat.min | Minimum value of [FeII/M] that can be measured. |
| `feiim_gspspec_upper` | float | 'dex' | stat.value;phys.abund.Fe | 84th percentile of the abundance of ionised iron [FeII/M] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations |
| `fem_gspspec` | float | 'dex' | phys.abund.Fe;stat.median | Abundance of neutral iron [Fe/M] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations, applied to the individual N lines of the element |
| `fem_gspspec_linescatter` | float | 'dex' | stat.error;phys.abund.Fe | Uncertainty estimation of [Fe/M] abundance determined from epoch RVS spectra using N lines of the element |
| `fem_gspspec_lower` | float | 'dex' | stat.value;phys.abund.Fe | 16th percentile of the abundance of neutral iron [Fe/M] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations |
| `fem_gspspec_ulim` | float | 'dex' | phys.abund.Fe;stat.min | Minimum value of [Fe/M] that can be measured. |
| `fem_gspspec_upper` | float | 'dex' | stat.value;phys.abund.Fe | 84th percentile of the abundance of neutral iron [Fe/M] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations |
| `hffe_gspspec` | float | 'dex' | phys.abund.Z;stat.median | Abundance of Hafnium [Hf/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations, applied to the individual N lines of the element |
| `hffe_gspspec_linescatter` | float | 'dex' | stat.value;phys.abund.Z | Uncertainty estimation of [Hf/Fe] abundance using N lines of the element using epoch RVS spectra |
| `hffe_gspspec_lower` | float | 'dex' | stat.value;phys.abund.Z | 16th percentile of the abundance of Hafnium [Hf/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations |
| `hffe_gspspec_ulim` | float | 'dex' | phys.abund.Z;stat.min | Minimum value of [Hf/Fe] that can be measured. |
| `hffe_gspspec_upper` | float | 'dex' | stat.value;phys.abund.Z | 84th percentile of the abundance of Hafnium [Hf/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations |
| `kfe_gspspec` | float | 'dex' | phys.abund.Z;stat.median | Abundance of Potassium [K/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations, applied to the individual N lines of the element |
| `kfe_gspspec_linescatter` | float | 'dex' | stat.value;phys.abund.Z | Uncertainty estimation of [K/Fe] abundance using N lines of the element using epoch RVS spectra |
| `kfe_gspspec_lower` | float | 'dex' | stat.value;phys.abund.Z | 16th percentile of the abundance of Potassium [K/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations |
| `kfe_gspspec_ulim` | float | 'dex' | phys.abund.Z;stat.min | Minimum value of [K/Fe] that can be measured. |
| `kfe_gspspec_upper` | float | 'dex' | stat.value;phys.abund.Z | 84th percentile of the abundance of Potassium [K/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations |
| `mgfe_gspspec` | float | 'dex' | phys.abund.Z;stat.median | Abundance of Magnesium [Mg/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations, applied to the individual N lines of the element |
| `mgfe_gspspec_linescatter` | float | 'dex' | stat.error;phys.abund.Z | Uncertainty estimation of [Mg/Fe] abundance determined from epoch RVS spectra using N lines of the element |
| `mgfe_gspspec_lower` | float | 'dex' | stat.value;phys.abund.Z | 16th percentile of the abundance of Magnesium [Mg/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations |
| `mgfe_gspspec_ulim` | float | 'dex' | phys.abund.Z;stat.min | Minimum value of [Mg/Fe] that can be measured. |
| `mgfe_gspspec_upper` | float | 'dex' | stat.value;phys.abund.Z | 84th percentile of the abundance of Magnesium [Mg/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations |
| `mh_gspspec` | float | 'dex' | phys.abund.Fe;stat.median | Global metallicity [M/H] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations |
| `mh_gspspec_lower` | float | 'dex' | stat.value;phys.abund.Fe | 16th percentile of global metallicity [M/H] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations |
| `mh_gspspec_upper` | float | 'dex' | stat.value;phys.abund.Fe | 84th percentile of global metallicity [M/H] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations |
| `nafe_gspspec` | float | 'dex' | phys.abund.Z;stat.median | Abundance of Sodium [Na/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations, applied to the individual N lines of the element |
| `nafe_gspspec_linescatter` | float | 'dex' | stat.value;phys.abund.Z | Uncertainty estimation of [Na/Fe] abundance using N lines of the element using epoch RVS spectra |
| `nafe_gspspec_lower` | float | 'dex' | stat.value;phys.abund.Z | 16th percentile of the abundance of Sodium [Na/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations |
| `nafe_gspspec_ulim` | float | 'dex' | phys.abund.Z;stat.min | Minimum value of [Na/Fe] that can be measured. |
| `nafe_gspspec_upper` | float | 'dex' | stat.value;phys.abund.Z | 84th percentile of the abundance of Sodium [Na/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations |
| `ndfe_gspspec` | float | 'dex' | phys.abund.Z;stat.median | Abundance of neodymium [Nd/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations, applied to the individual N lines of the element |
| `ndfe_gspspec_linescatter` | float | 'dex' | stat.error;phys.abund.Z | Uncertainty estimation of [Nd/Fe] abundance determined from epoch RVS spectra using N lines of the element |
| `ndfe_gspspec_lower` | float | 'dex' | stat.value;phys.abund.Z | 16th percentile of the abundance of neodymium [Nd/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations |
| `ndfe_gspspec_ulim` | float | 'dex' | phys.abund.Z;stat.min | Minimum value of [Nd/Fe] that can be measured. |
| `ndfe_gspspec_upper` | float | 'dex' | stat.value;phys.abund.Z | 84th percentile of the abundance of neodymium [Nd/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations |
| `nfe_gspspec` | float | 'dex' | phys.abund.Z;stat.median | Abundance of Nitrogen [N/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations, applied to the individual N lines of the element |
| `nfe_gspspec_linescatter` | float | 'dex' | stat.error;phys.abund.Z | Uncertainty estimation of [N/Fe] abundance determined from epoch RVS spectra using N lines of the element |
| `nfe_gspspec_lower` | float | 'dex' | stat.value;phys.abund.Z | 16th percentile of the abundance of Nitrogen [N/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations |
| `nfe_gspspec_ulim` | float | 'dex' | phys.abund.Z;stat.min | Minimum value of [N/Fe] that can be measured. |
| `nfe_gspspec_upper` | float | 'dex' | stat.value;phys.abund.Z | 84th percentile of the abundance of Nitrogen [N/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations |
| `nife_gspspec` | float | 'dex' | phys.abund.Z;stat.median | Abundance of Nickel [Ni/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations, applied to the individual N lines of the element |
| `nife_gspspec_linescatter` | float | 'dex' | stat.value;phys.abund.Z | Uncertainty estimation of [Ni/Fe] abundance using N lines of the element using epoch RVS spectra |
| `nife_gspspec_lower` | float | 'dex' | stat.value;phys.abund.Z | 16th percentile of the abundance of Nickel [Ni/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations |
| `nife_gspspec_ulim` | float | 'dex' | phys.abund.Z;stat.min | Minimum value of [Ni/Fe] that can be measured. |
| `nife_gspspec_upper` | float | 'dex' | stat.value;phys.abund.Z | 84th percentile of the abundance of Nickel [Ni/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations |
| `pfe_gspspec` | float | 'dex' | phys.abund.Z;stat.median | Abundance of Phosphorus [P/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations, applied to the individual N lines of the element |
| `pfe_gspspec_linescatter` | float | 'dex' | stat.value;phys.abund.Z | Uncertainty estimation of [P/Fe] abundance using N lines of the element using epoch RVS spectra |
| `pfe_gspspec_lower` | float | 'dex' | stat.value;phys.abund.Z | 16th percentile of the abundance of Phosphorus [P/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations |
| `pfe_gspspec_ulim` | float | 'dex' | phys.abund.Z;stat.min | Minimum value of [P/Fe] that can be measured. |
| `pfe_gspspec_upper` | float | 'dex' | stat.value;phys.abund.Z | 84th percentile of the abundance of Phosphorus [P/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations |
| `sfe_gspspec` | float | 'dex' | phys.abund.Z;stat.median | Abundance of Sulphur [S/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations, applied to the individual N lines of the element |
| `sfe_gspspec_linescatter` | float | 'dex' | stat.error;phys.abund.Z | Uncertainty estimation of [S/Fe] abundance determined from epoch RVS spectra using N lines of the element |
| `sfe_gspspec_lower` | float | 'dex' | stat.value;phys.abund.Z | 16th percentile of the abundance of Sulphur [S/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations |
| `sfe_gspspec_ulim` | float | 'dex' | phys.abund.Z;stat.min | Minimum value of [S/Fe] that can be measured. |
| `sfe_gspspec_upper` | float | 'dex' | stat.value;phys.abund.Z | 84th percentile of the abundance of Sulphur [S/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations |
| `sife_gspspec` | float | 'dex' | phys.abund.Z;stat.median | Abundance of Silicon [Si/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations, applied to the individual N lines of the element |
| `sife_gspspec_linescatter` | float | 'dex' | phys.abund.Z;stat.median | Uncertainty estimation of [Si/Fe] abundance determined from epoch RVS spectra using N lines of the element |
| `sife_gspspec_lower` | float | 'dex' | stat.value;phys.abund.Z | 16th percentile of the abundance of silicon [Si/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations |
| `sife_gspspec_ulim` | float | 'dex' | phys.abund.Z;stat.min | Minimum value of [Si/Fe] that can be measured. |
| `sife_gspspec_upper` | float | 'dex' | stat.value;phys.abund.Z | 84th percentile of the abundance of silicon [Si/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations |
| `smfe_gspspec` | float | 'dex' | phys.abund.Z;stat.median | Abundance of Samarium [Sm/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations, applied to the individual N lines of the element |
| `smfe_gspspec_linescatter` | float | 'dex' | stat.value;phys.abund.Z | Uncertainty estimation of [Sm/Fe] abundance using N lines of the element using epoch RVS spectra |
| `smfe_gspspec_lower` | float | 'dex' | stat.value;phys.abund.Z | 16th percentile of the abundance of Samarium [Sm/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations |
| `smfe_gspspec_ulim` | float | 'dex' | phys.abund.Z;stat.min | Minimum value of [Sm/Fe] that can be measured. |
| `smfe_gspspec_upper` | float | 'dex' | stat.value;phys.abund.Z | 84th percentile of the abundance of Samarium [Sm/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations |
| `srfe_gspspec` | float | 'dex' | phys.abund.Z;stat.median | Abundance of Strontium [Sr/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations, applied to the individual N lines of the element |
| `srfe_gspspec_linescatter` | float | 'dex' | stat.value;phys.abund.Z | Uncertainty estimation of [Sr/Fe] abundance using N lines of the element using epoch RVS spectra |
| `srfe_gspspec_lower` | float | 'dex' | stat.value;phys.abund.Z | 16th percentile of the abundance of Strontium [Sr/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations |
| `srfe_gspspec_ulim` | float | 'dex' | phys.abund.Z;stat.min | Minimum value of [Sr/Fe] that can be measured. |
| `srfe_gspspec_upper` | float | 'dex' | stat.value;phys.abund.Z | 84th percentile of the abundance of Strontium [Sr/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations |
| `tife_gspspec` | float | 'dex' | phys.abund.Z;stat.median | Abundance of Titanium [Ti/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations, applied to the individual N lines of the element |
| `tife_gspspec_linescatter` | float | 'dex' | stat.error;phys.abund.Z | Uncertainty estimation of [Ti/Fe] abundance determined from epoch RVS spectra using N lines of the element |
| `tife_gspspec_lower` | float | 'dex' | stat.value;phys.abund.Z | 16th percentile of the abundance of Titanium [Ti/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations |
| `tife_gspspec_ulim` | float | 'dex' | phys.abund.Z;stat.min | Minimum value of [Ti/Fe] that can be measured. |
| `tife_gspspec_upper` | float | 'dex' | stat.value;phys.abund.Z | 84th percentile of the abundance of Titanium [Ti/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations |
| `zrfe_gspspec` | float | 'dex' | phys.abund.Z;stat.median | Abundance of Zirconium [Zr/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations, applied to the individual N lines of the element |
| `zrfe_gspspec_linescatter` | float | 'dex' | stat.error;phys.abund.Z | Uncertainty estimation of [Zr/Fe] abundance determined from epoch RVS spectra using N lines of the element |
| `zrfe_gspspec_lower` | float | 'dex' | stat.value;phys.abund.Z | 16th percentile of the abundance of Zirconium [Zr/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations |
| `zrfe_gspspec_ulim` | float | 'dex' | phys.abund.Z;stat.min | Minimum value of [Zr/Fe] that can be measured. |
| `zrfe_gspspec_upper` | float | 'dex' | stat.value;phys.abund.Z | 84th percentile of the abundance of Zirconium [Zr/Fe] from GSP-Spec MatisseGauguin using epoch RVS spectra and Monte Carlo realisations |

## gaiadr4.ap_xp

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `aj_gspphot` | float | mag | phys.absorption;em.opt | Extinction in 2MASS J band from GSP-Phot Aeneas best library using BP/RP spectra |
| `libname_gspphot` | char |  | meta.record | Name of library that achieves the highest mean log-posterior in MCMC samples and was used to derive GSP-Phot parameters in this table |
| `flags_espels_halpha` | char |  | meta.code.qual | Quality flag of the Halpha pseudo-equivalent width from ESP-ELS |
| `flags_flame` | char |  | meta.code.qual | Flags indicating quality and processing information from FLAME |
| `flags_espels_spectraltype` | char |  | meta.code.qual;src.spType | Quality flag of the spectraltype classification made by ESP-ELS |
| `spectraltype_espels` | char |  | src.spType | Spectral type tag from ESP-ELS |
| `flags_espucd` | char |  | meta.code.status | Quality flags of the ESP-UCD parameter estimates |
| `spectraltype_espels_processmode` | char |  | meta.code.status;src.spType | Processing mode adopted to derive the spectral type tag |
| `azero_gspphot_upper` | float | mag | stat.value;phys.absorption;em.opt.V | Upper confidence level (84%) of extinction parameter from GSP-Phot Aeneas best library using BP/RP spectra |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `logg_flame_model` | float | log(cm.s**-2) | phys.gravity | Model surface gravity from FLAME |
| `bc_flame_upper` | float | mag | phot.mag.bc | Upper confidence level (84%) of the FLAME bolometric correction |
| `mass_gspphot` | float | solMass | phys.mass | Mass from GSP-Phot Aeneas best library using BP/RP spectra |
| `mh_flame_model_lower` | float | 'dex' | phys.abund.Fe | Lower confidence level (16%) of the model metallicity from FLAME |
| `aw1_gspphot` | float | mag | phys.absorption;em.opt | Extinction in WISE W1 band from GSP-Phot Aeneas best library using BP/RP spectra |
| `teff_espucd_uncertainty` | float | K | stat.error;phys.temperature.effective | Uncertainty of the effective temperature estimate produced by ESP-UCD |
| `teff_flame_model_lower` | float | K | phys.temperature.effective;stat.value | Lower confidence level (16%) of the model effective temperature from FLAME |
| `lum_flame_model_lower` | float | solLum | phys.luminosity.fun;stat.value | Lower confidence level (16%) of the model luminosity from FLAME |
| `gravredshift_flame_lower` | float | km.s**-1 | src.redshift;stat.value | Lower confidence level (16%) of the FLAME parameter gravredshift |
| `evolstage_flame` | float |  | time.phase | Evolutionary stage of the star from FLAME using stellar models, see FLAME mass for details |
| `logg_flame_model_lower` | float | log(cm.s**-2) | phys.gravity;stat.value | Lower confidence level (16%) of the model surface gravity from FLAME |
| `radius_flame_lower` | float | solRad | stat.value;phys.size.radius | Lower confidence level (16%) of FLAME radius |
| `azero_gspphot_lower` | float | mag | stat.value;phys.absorption;em.opt.V | Lower confidence level (16%) of extinction parameter from GSP-Phot Aeneas best library using BP/RP spectra |
| `aks_gspphot_lower` | float | mag | stat.value;phys.absorption;em.opt | Lower confidence level (16%) of extinction in 2MASS Ks band from GSP-Phot Aeneas best library using BP/RP spectra |
| `radius_flame` | float | solRad | phys.size.radius | Radius of the star from FLAME using effective temperature from GSP-Phot and luminosity from FLAME |
| `ew_espels_halpha` | float | nm | spect.line.eqWidth | Halpha pseudo-equivalent width from ESP-ELS |
| `radius_gspphot_upper` | float | solRad | stat.value;phys.size.radius | Upper confidence level (84%) of radius from GSP-Phot Aeneas best library using BP/RP spectra |
| `mh_flame_model_upper` | float | 'dex' | phys.abund.Fe;stat.value | Upper confidence level (84%) of the model metallicity from FLAME |
| `aks_gspphot` | float | mag | phys.absorption;em.opt | Extinction in 2MASS Ks band from GSP-Phot Aeneas best library using BP/RP spectra |
| `evolstage_flame_upper` | float |  | stat.value;time.phase | Upper confidence level (84%) of the FLAME evolutionary stage |
| `aj_gspphot_upper` | float | mag | stat.value;phys.absorption;em.opt | Upper confidence level (84%) of extinction in 2MASS J band from GSP-Phot Aeneas best library using BP/RP spectra |
| `feh_gspphot_upper` | float | 'dex' | stat.value;phys.abund.Fe | Upper confidence level (84%) of iron abundance from GSP-Phot Aeneas best library using BP/RP spectra |
| `teff_flame_model_upper` | float | K | phys.temperature.effective;stat.value | Upper confidence level (84%) of the model effective temperature from FLAME |
| `ew_espels_halpha_uncertainty` | float | nm | stat.error;spect.line.eqWidth | Uncertainty of the Halpha pseudo-equivalent width from ESP-ELS |
| `ebminv_gspphot_lower` | float | mag | stat.value;phot.color.excess;em.opt | Lower confidence level (16%) of reddening in B minus V colour from GSP-Phot Aeneas best library using BP/RP spectra |
| `ah_gspphot` | float | mag | phys.absorption;em.opt | Extinction in 2MASS H band from GSP-Phot Aeneas best library using BP/RP spectra |
| `ag_gspphot_upper` | float | mag | stat.value;phys.absorption;em.opt | Upper confidence level (84%) of extinction in G band from GSP-Phot Aeneas best library using BP/RP spectra |
| `bc_flame_lower` | float | mag | phot.mag.bc | Lower confidence level (16%) of the FLAME bolometric correction |
| `distance_gspphot_lower` | float | pc | stat.value;pos.distance | Lower confidence level (16%) of distance from GSP-Phot Aeneas best library using BP/RP spectra |
| `mcmcaccept_gspphot` | float |  | stat.value | MCMC acceptance rate of GSP-Phot Aeneas MCMC best library |
| `logg_gspphot_lower` | float | log(cm.s**-2) | stat.value;phys.gravity | Lower confidence level (16%) of surface gravity from GSP-Phot Aeneas best library using BP/RP spectra |
| `lum_flame_lower` | float | solLum | stat.value;phys.luminosity | Lower confidence level (16%) of FLAME luminosity |
| `ew_espels_halpha_probability` | float |  | phys.emissMeasure;stat.probability | Probability that H-alpha is in emission |
| `teff_gspphot` | float | K | phys.temperature.effective | Effective temperature from GSP-Phot Aeneas best library using BP/RP spectra |
| `mh_gspphot` | float | 'dex' | phys.abund.Fe | Global metallicity from GSP-Phot Aeneas best library using BP/RP spectra |
| `radius_gspphot` | float | solRad | phys.size.radius | Radius from GSP-Phot Aeneas best library using BP/RP spectra |
| `loglikelihood_gspphot` | float |  | stat.fit.goodness | mean likelihood of MCMC of GSP-Phot Aeneas MCMC best library |
| `logg_gspphot_upper` | float | log(cm.s**-2) | stat.value;phys.gravity | Upper confidence level (84%) of surface gravity from GSP-Phot Aeneas best library using BP/RP spectra |
| `mass_gspphot_lower` | float | solMass | phys.mass;stat.value | Lower confidence level (16%) of mass from GSP-Phot Aeneas best library using BP/RP spectra |
| `mass_gspphot_upper` | float | solMass | phys.mass;stat.value | Upper confidence level (84%) of mass from GSP-Phot Aeneas best library using BP/RP spectra |
| `mh_flame_model` | float | 'dex' | phys.abund.Fe | Model metallicity from FLAME using stellar models, see FLAME mass for details |
| `lum_flame_model_upper` | float | solLum | phys.luminosity.fun;stat.value | Upper confidence level (84%) of the model luminosity from FLAME |
| `arp_gspphot_upper` | float | mag | stat.value;phys.absorption;em.opt.R | Upper confidence level (84%) of extinction in RP band from GSP-Phot Aeneas best library using BP/RP spectra |
| `ah_gspphot_lower` | float | mag | stat.value;phys.absorption;em.opt | Lower confidence level (16%) of extinction in 2MASS H band from GSP-Phot Aeneas best library using BP/RP spectra |
| `ebpminrp_gspphot` | float | mag | phot.color.excess;em.opt | Reddening in BP minus RP colour from GSP-Phot Aeneas best library using BP/RP spectra |
| `lum_flame_model` | float | solLum | phys.luminosity.fun | Model luminosity from FLAME |
| `mass_flame` | float | solMass | phys.mass | Mass of the star from FLAME using stellar models, the FLAME luminosity and GSP-Phot parameters |
| `arp_gspphot` | float | mag | phys.absorption;em.opt.R | Extinction in RP band from GSP-Phot Aeneas best library using BP/RP spectra |
| `logg_gspphot` | float | log(cm.s**-2) | phys.gravity | Surface gravity from GSP-Phot Aeneas best library using BP/RP spectra |
| `ah_gspphot_upper` | float | mag | stat.value;phys.absorption;em.opt | Upper confidence level (84%) of extinction in 2MASS H band from GSP-Phot Aeneas best library using BP/RP spectra |
| `aw2_gspphot_upper` | float | mag | stat.value;phys.absorption;em.opt | Upper confidence level (84%) of extinction in WISE W2 band from GSP-Phot Aeneas best library using BP/RP spectra |
| `ebminv_gspphot` | float | mag | phot.color.excess;em.opt | Reddening in B minus V colour from GSP-Phot Aeneas best library using BP/RP spectra |
| `aks_gspphot_upper` | float | mag | stat.value;phys.absorption;em.opt | Upper confidence level (84%) of extinction in 2MASS Ks band from GSP-Phot Aeneas best library using BP/RP spectra |
| `ew_espels_halpha_model` | float | nm | spect.line.eqWidth | Halpha pseudo-equivalent width from ESP-ELS measured on the synthetic spectrum |
| `teff_gspphot_lower` | float | K | stat.value;phys.temperature.effective | Lower confidence level (16%) of effective temperature from GSP-Phot Aeneas best library using BP/RP spectra |
| `av_gspphot` | float | mag | phys.absorption;em.opt | Extinction in Johnson V band from GSP-Phot Aeneas best library using BP/RP spectra |
| `youthindex_espucd` | float |  | spect.index | Youth index for ultracool dwarfs |
| `aw1_gspphot_lower` | float | mag | stat.value;phys.absorption;em.opt | Lower confidence level (16%) of extinction in WISE W1 band from GSP-Phot Aeneas best library using BP/RP spectra |
| `mh_gspphot_upper` | float | 'dex' | stat.value;phys.abund.Fe | Upper confidence level (84%) of global metallicity from GSP-Phot Aeneas best library using BP/RP spectra |
| `aj_gspphot_lower` | float | mag | stat.value;phys.absorption;em.opt | Lower confidence level (16%) of extinction in 2MASS J band from GSP-Phot Aeneas best library using BP/RP spectra |
| `teff_espucd` | float | K | phys.temperature.effective | Effective temperature estimate from ESP-UCD based on the RP spectrum |
| `feh_gspphot_lower` | float | 'dex' | stat.value;phys.abund.Fe | Lower confidence level (16%) of iron abundance from GSP-Phot Aeneas best library using BP/RP spectra |
| `gravredshift_flame_upper` | float | km.s**-1 | stat.value;src.redshift | Upper confidence level (84%) of the FLAME parameter gravredshift |
| `logpost_spread_gspphot` | float |  | stat.value | maximum minus minimum of log-posterior throughout MCMC chain for best library |
| `evolstage_flame_lower` | float |  | stat.value;time.phase | Lower confidence level (16%) of the FLAME evolutionary stage |
| `logposterior_gspphot` | float |  | stat.fit.goodness | mean log-posterior of MCMC of GSP-Phot Aeneas MCMC best library |
| `arp_gspphot_lower` | float | mag | stat.value;phys.absorption;em.opt.R | Lower confidence level (16%) of extinction in RP band from GSP-Phot Aeneas best library using BP/RP spectra |
| `ag_gspphot_lower` | float | mag | stat.value;phys.absorption;em.opt | Lower confidence level (16%) of extinction in G band from GSP-Phot Aeneas best library using BP/RP spectra |
| `source_id` | long |  | meta.id;meta.main | Unique source identifier |
| `aw2_gspphot` | float | mag | phys.absorption;em.opt | Extinction in WISE W2 band from GSP-Phot Aeneas best library using BP/RP spectra |
| `mass_flame_upper` | float | solMass | stat.value;phys.mass | Upper confidence level (84%) of FLAME mass |
| `bc_flame` | float | mag | phot.mag.bc | Bolometric correction applied to derive the FLAME luminosity using GSP-Phot parameters |
| `abp_gspphot` | float | mag | phys.absorption;em.opt.B | Extinction in BP band from GSP-Phot Aeneas best library using BP/RP spectra |
| `abp_gspphot_lower` | float | mag | stat.value;phys.absorption;em.opt.B | Lower confidence level (16%) of extinction in BP band band from GSP-Phot Aeneas best library using BP/RP spectra |
| `abp_gspphot_upper` | float | mag | stat.value;phys.absorption;em.opt.B | Upper confidence level (84%) of extinction in BP band from GSP-Phot Aeneas best library using BP/RP spectra |
| `absmag_g_gspphot` | float | mag | phys.magAbs;em.opt | Absolute magnitude in G band from GSP-Phot Aeneas best library using BP/RP spectra |
| `absmag_g_gspphot_lower` | float | mag | stat.value;phys.magAbs;em.opt | Lower confidence level (16%) of absolute magnitude in G band from GSP-Phot Aeneas best library using BP/RP spectra |
| `absmag_g_gspphot_upper` | float | mag | stat.value;phys.magAbs;em.opt | Upper confidence level (84%) of absolute magnitude G band from GSP-Phot Aeneas best library using BP/RP spectra |
| `absmag_h_gspphot` | float | mag | phys.magAbs;em.opt | Absolute magnitude in 2MASS H band from GSP-Phot Aeneas best library using BP/RP spectra |
| `absmag_h_gspphot_lower` | float | mag | stat.value;phys.magAbs;em.opt | Lower confidence level (16%) of absolute magnitude in 2MASS H band from GSP-Phot Aeneas best library using BP/RP spectra |
| `absmag_h_gspphot_upper` | float | mag | stat.value;phys.magAbs;em.opt | Upper confidence level (84%) of absolute magnitude in 2MASS H band from GSP-Phot Aeneas best library using BP/RP spectra |
| `absmag_j_gspphot` | float | mag | phys.magAbs;em.opt | Absolute magnitude in 2MASS J band from GSP-Phot Aeneas best library using BP/RP spectra |
| `absmag_j_gspphot_lower` | float | mag | stat.value;phys.magAbs;em.opt | Lower confidence level (16%) of absolute magnitude in 2MASS J band from GSP-Phot Aeneas best library using BP/RP spectra |
| `absmag_j_gspphot_upper` | float | mag | stat.value;phys.magAbs;em.opt | Upper confidence level (84%) of absolute magnitude in 2MASS J band from GSP-Phot Aeneas best library using BP/RP spectra |
| `absmag_ks_gspphot` | float | mag | phys.magAbs;em.opt | Absolute magnitude in 2MASS Ks band from GSP-Phot Aeneas best library using BP/RP spectra |
| `absmag_ks_gspphot_lower` | float | mag | stat.value;phys.magAbs;em.opt | Lower confidence level (16%) of absolute magnitude in 2MASS Ks band from GSP-Phot Aeneas best library using BP/RP spectra |
| `absmag_ks_gspphot_upper` | float | mag | stat.value;phys.magAbs;em.opt | Upper confidence level (84%) of absolute magnitude in 2MASS Ks band from GSP-Phot Aeneas best library using BP/RP spectra |
| `absmag_w1_gspphot` | float | mag | phys.magAbs;em.opt | Absolute magnitude in WISE W1 band from GSP-Phot Aeneas best library using BP/RP spectra |
| `absmag_w1_gspphot_lower` | float | mag | stat.value;phys.magAbs;em.opt | Lower confidence level (16%) of absolute magnitude in WISE W1 band from GSP-Phot Aeneas best library using BP/RP spectra |
| `absmag_w1_gspphot_upper` | float | mag | stat.value;phys.magAbs;em.opt | Upper confidence level (84%) of absolute magnitude in WISE W1 band from GSP-Phot Aeneas best library using BP/RP spectra |
| `absmag_w2_gspphot` | float | mag | phys.magAbs;em.opt | Absolute magnitude in WISE W2 band from GSP-Phot Aeneas best library using BP/RP spectra |
| `absmag_w2_gspphot_lower` | float | mag | stat.value;phys.magAbs;em.opt | Lower confidence level (16%) of absolute magnitude in WISE W2 band from GSP-Phot Aeneas best library using BP/RP spectra |
| `absmag_w2_gspphot_upper` | float | mag | stat.value;phys.magAbs;em.opt | Upper confidence level (84%) of absolute magnitude in WISE W2 band from GSP-Phot Aeneas best library using BP/RP spectra |
| `age_flame` | float | Gyr | time.age | Age of the star from FLAME using stellar models, see FLAME mass for details |
| `age_flame_lower` | float | Gyr | stat.value;time.age | Lower confidence level (16%) of FLAME age |
| `age_flame_upper` | float | Gyr | stat.value;time.age | Upper confidence level (84%) of FLAME age |
| `age_gspphot` | float | Gyr | stat.value;time.age | Age from GSP-Phot Aeneas best library using BP/RP spectra |
| `age_gspphot_lower` | float | Gyr | stat.value;time.age | Lower confidence level (16%) of age from GSP-Phot Aeneas best library using BP/RP spectra |
| `age_gspphot_upper` | float | Gyr | stat.value;time.age | Upper confidence level (84%) of age from GSP-Phot Aeneas best library using BP/RP spectra |
| `ag_gspphot` | float | mag | phys.absorption;em.opt | Extinction in G band from GSP-Phot Aeneas best library using BP/RP spectra |
| `av_gspphot_lower` | float | mag | stat.value;phys.absorption;em.opt | Lower confidence level (16%) of extinction in Johnson V band from GSP-Phot Aeneas best library using BP/RP spectra |
| `av_gspphot_upper` | float | mag | stat.value;phys.absorption;em.opt | Upper confidence level (84%) of extinction in Johnson V band from GSP-Phot Aeneas best library using BP/RP spectra |
| `aw1_gspphot_upper` | float | mag | stat.value;phys.absorption;em.opt | Upper confidence level (84%) of extinction in WISE W1 band from GSP-Phot Aeneas best library using BP/RP spectra |
| `aw2_gspphot_lower` | float | mag | stat.value;phys.absorption;em.opt | Lower confidence level (16%) of extinction in WISE W2 band from GSP-Phot Aeneas best library using BP/RP spectra |
| `azero_gspphot` | float | mag | phys.absorption;em.opt.V | Extinction parameter from GSP-Phot Aeneas best library using BP/RP spectra |
| `distance_gspphot` | float | pc | pos.distance | Distance from GSP-Phot Aeneas best library using BP/RP spectra |
| `distance_gspphot_upper` | float | pc | stat.value;pos.distance | Upper confidence level (84%) of distance from GSP-Phot Aeneas best library using BP/RP spectra |
| `ebminv_gspphot_upper` | float | mag | stat.value;phot.color.excess;em.opt | Upper confidence level (84%) of reddening in B minus V colour from GSP-Phot Aeneas best library using BP/RP spectra |
| `ebpminrp_gspphot_lower` | float | mag | stat.value;phot.color.excess;em.opt | Lower confidence level (16%) of reddening in BP minus RP colour from GSP-Phot Aeneas best library using BP/RP spectra |
| `ebpminrp_gspphot_upper` | float | mag | stat.value;phot.color.excess;em.opt | Upper confidence level (84%) of reddening in BP minus RP colour from GSP-Phot Aeneas best library using BP/RP spectra |
| `gravredshift_flame` | float | km.s**-1 | src.redshift;stat.value | Radial velocity correction due to the gravitational redshift from FLAME using GSP-Phot logg and FLAME radius |
| `logg_flame_model_upper` | float | log(cm.s**-2) | phys.gravity;stat.value | Upper confidence level (84%) of the model surface gravity from FLAME |
| `logposterior_flame` | float |  | stat.param;stat.median | Median log-posterior of the MCMC samples from FLAME inference on model parameters |
| `lum_flame` | float | solLum | phys.luminosity | Luminosity of the star from FLAME using G band magnitude, extinction, parallax or distance, and a bolometric correction |
| `lum_flame_upper` | float | solLum | stat.value;phys.luminosity | Upper confidence level (84%) of FLAME luminosity |
| `mass_flame_lower` | float | solMass | stat.value;phys.mass | Lower confidence level (16%) of FLAME mass |
| `radius_flame_upper` | float | solRad | stat.value;phys.size.radius | Upper confidence level (84%) of FLAME radius |
| `radius_gspphot_lower` | float | solRad | stat.value;phys.size.radius | Lower confidence level (16%) of radius from GSP-Phot Aeneas best library using BP/RP spectra |
| `teff_flame_model` | float | K | phys.temperature.effective;src.redshift | Model effective temperature from FLAME |
| `teff_gspphot_upper` | float | K | stat.value;phys.temperature.effective | Upper confidence level (84%) of effective temperature from GSP-Phot Aeneas best library using BP/RP spectra |
| `feh_gspphot` | float | 'dex' | phys.abund.Fe | Iron abundance from GSP-Phot Aeneas best library using BP/RP spectra |
| `mh_gspphot_lower` | float | 'dex' | stat.value;phys.abund.Fe | Lower confidence level (16%) of global metallicity from GSP-Phot Aeneas best library using BP/RP spectra |

## gaiadr4.ap_xp_epoch

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `ew_espucd_halpha_uncertainty` | float | nm | spect.line.eqWidth | Halpha pseudo-equivalent width uncertainty estimated from epoch RP spectrum |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `observation_time` | double | d | time.epoch | Barycentric light-travel time corrected timestamp for each observation |
| `transit_id` | long |  | meta.id.assoc | Transit Identifier |
| `teff_espucd` | float | K | phys.temperature.effective | Effective temperature estimated from the epoch RP spectrum |
| `ew_espucd_halpha` | float | nm | spect.line.eqWidth | Halpha pseudo-equivalent width estimated from epoch RP spectrum |
| `flags_espucd` | int |  | meta.code.qual | Flag describing the quality of the epoch RP spectra |
| `source_id` | long |  | meta.id;meta.main | Unique source identifier |
| `teff_espucd_uncertainty` | float | K | stat.error;phys.temperature.effective | Effective temperature uncertainty for the corresponding epoch RP spectrum |

## gaiadr4.ap_xp_supp

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `absmag_ks_gspphot_marcs_upper` | float | mag | stat.value;phys.magAbs;em.opt | Upper confidence level (84%) of absolute magnitude in 2MASS Ks band from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `logposterior_gspphot_marcs` | float |  | stat.fit.goodness | mean log-posterior of MCMC of GSP-Phot Aeneas MCMC for MARCS library |
| `aw2_gspphot_marcs` | float | mag | phys.absorption;em.opt | Extinction in WISE W2 band from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `ah_gspphot_marcs` | float | mag | phys.absorption;em.opt | Extinction in 2MASS H band from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `radius_gspphot_a_lower` | float | solRad | stat.value;phys.size.radius | Lower confidence level (16%) of radius from GSP-Phot Aeneas for A library using BP/RP spectra |
| `ag_gspphot_ob_lower` | float | mag | stat.value;phys.absorption;em.opt | Lower confidence level (16%) of extinction in G band from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `ebpminrp_gspphot_a_lower` | float | mag | stat.value;phot.color.excess;em.opt | Lower confidence level (16%) of reddening in BP minus RP colour from GSP-Phot Aeneas for A library using BP/RP spectra |
| `aw2_gspphot_a` | float | mag | phys.absorption;em.opt | Extinction in WISE W2 band from GSP-Phot Aeneas for A library using BP/RP spectra |
| `azero_gspphot_marcs` | float | mag | phys.absorption;em.opt.V | Extinction parameter from GSP-Phot for MARCS library using BP/RP spectra |
| `aks_gspphot_marcs_upper` | float | mag | stat.value;phys.absorption;em.opt | Upper confidence level (84%) of extinction in 2MASS Ks band from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `mass_gspphot_marcs` | float | solMass | phys.size.radius | Mass from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `ebpminrp_gspphot_a_upper` | float | mag | stat.value;phot.color.excess;em.opt | Upper confidence level (84%) of reddening in BP minus RP colour from GSP-Phot Aeneas for A library using BP/RP spectra |
| `ebpminrp_gspphot_ob_upper` | float | mag | stat.value;phot.color.excess;em.opt | Upper confidence level (84%) of reddening in BP minus RP colour from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `aw1_gspphot_a` | float | mag | phys.absorption;em.opt | Extinction in WISE W1 band from GSP-Phot Aeneas for A library using BP/RP spectra |
| `abp_gspphot_a_upper` | float | mag | stat.value;phys.absorption;em.opt.B | Upper confidence level (84%) of extinction in BP band from GSP-Phot Aeneas for A library using BP/RP spectra |
| `aks_gspphot_ob_upper` | float | mag | stat.value;phys.absorption;em.opt | Upper confidence level (84%) of extinction in 2MASS Ks band from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `logg_gspphot_ob_lower` | float | log(cm.s**-2) | stat.value;phys.gravity | Lower confidence level (16%) of surface gravity from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `absmag_w1_gspphot_a_upper` | float | mag | stat.value;phys.magAbs;em.opt | Upper confidence level (84%) of absolute magnitude in WISE W1 band from GSP-Phot Aeneas for A library using BP/RP spectra |
| `age_gspphot_marcs` | float | Gyr | stat.value;time.age | Age from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `ag_gspphot_marcs` | float | mag | phys.absorption;em.opt | Extinction in G band from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `logg_gspphot_ob` | float | log(cm.s**-2) | phys.gravity | Surface gravity from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `av_gspphot_ob_lower` | float | mag | stat.value;phys.absorption;em.opt | Lower confidence level (16%) of extinction in Johnson V band from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `arp_gspphot_marcs_lower` | float | mag | stat.value;phys.absorption;em.opt.R | Lower confidence level (16%) of extinction in RP band from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `feh_gspphot_a_lower` | float | 'dex' | stat.value;phys.abund.Fe | Lower confidence level (16%) of iron abundance from GSP-Phot Aeneas for A library using BP/RP spectra |
| `aj_gspphot_marcs_upper` | float | mag | stat.value;phys.absorption;em.opt | Upper confidence level (84%) of extinction in 2MASS J band from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `absmag_w1_gspphot_ob_lower` | float | mag | stat.value;phys.magAbs;em.opt | Lower confidence level (16%) of absolute magnitude in WISE W1 band from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `absmag_j_gspphot_a_upper` | float | mag | stat.value;phys.magAbs;em.opt | Upper confidence level (84%) of absolute magnitude in 2MASS J band from GSP-Phot Aeneas for A library using BP/RP spectra |
| `logg_gspphot_a_lower` | float | log(cm.s**-2) | stat.value;phys.gravity | Lower confidence level (16%) of surface gravity from GSP-Phot Aeneas for A library using BP/RP spectra |
| `absmag_h_gspphot_ob` | float | mag | phys.magAbs;em.opt | Absolute magnitude in 2MASS H band from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `radius_gspphot_marcs_lower` | float | solRad | stat.value;phys.size.radius | Lower confidence level (16%) of radius from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `absmag_j_gspphot_ob_upper` | float | mag | stat.value;phys.magAbs;em.opt | Upper confidence level (84%) of absolute magnitude in 2MASS J band from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `radius_gspphot_ob` | float | solRad | phys.size.radius | Radius from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `mcmcaccept_gspphot_ob` | float |  | stat.fit.param | MCMC acceptance rate of GSP-Phot Aeneas MCMC for OB library |
| `aj_gspphot_marcs` | float | mag | phys.absorption;em.opt | Extinction in 2MASS J band from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `ah_gspphot_a` | float | mag | phys.absorption;em.opt | Extinction in 2MASS H band from GSP-Phot Aeneas for A library using BP/RP spectra |
| `ebminv_gspphot_marcs` | float | mag | phot.color.excess;em.opt | Reddening in B minus V colour from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `absmag_w2_gspphot_marcs_lower` | float | mag | stat.value;phys.magAbs;em.opt | Lower confidence level (16%) of absolute magnitude in WISE W2 band from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `absmag_w2_gspphot_a_lower` | float | mag | stat.value;phys.magAbs;em.opt | Lower confidence level (16%) of absolute magnitude in WISE W2 band from GSP-Phot Aeneas for A library using BP/RP spectra |
| `age_gspphot_ob_lower` | float | Gyr | stat.value;time.age | Lower confidence level (16%) of age from GSP-Phot Aeneas  for OB library using BP/RP spectra |
| `azero_gspphot_ob_upper` | float | mag | stat.value;phys.absorption;em.opt.V | Upper confidence level (84%) of extinction parameter from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `aw2_gspphot_ob` | float | mag | phys.absorption;em.opt | Extinction in WISE W2 band from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `ah_gspphot_ob` | float | mag | phys.absorption;em.opt | Extinction in 2MASS H band from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `teff_gspphot_a_upper` | float | K | stat.value;phys.temperature.effective | Upper confidence level (84%) of effective temperature from GSP-Phot Aeneas for A library using BP/RP spectra |
| `mass_gspphot_marcs_upper` | float | solMass | stat.value;phys.size.radius | Upper confidence level (84%) of mass from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `absmag_w1_gspphot_marcs_upper` | float | mag | stat.value;phys.magAbs;em.opt | Upper confidence level (84%) of absolute magnitude in WISE W1 band from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `aks_gspphot_a` | float | mag | phys.absorption;em.opt | Extinction in 2MASS Ks band from GSP-Phot Aeneas for A library using BP/RP spectra |
| `aks_gspphot_a_upper` | float | mag | stat.value;phys.absorption;em.opt | Upper confidence level (84%) of extinction in 2MASS Ks band from GSP-Phot Aeneas for A library using BP/RP spectra |
| `absmag_g_gspphot_ob` | float | mag | phys.magAbs;em.opt | Absolute magnitude in G band from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `mass_gspphot_ob_lower` | float | solMass | stat.value;phys.size.radius | Lower confidence level (16%) of mass from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `azero_gspphot_ob` | float | mag | phys.absorption;em.opt.V | Extinction parameter from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `ebminv_gspphot_a` | float | mag | phot.color.excess;em.opt | Reddening in B minus V colour from GSP-Phot Aeneas for A library using BP/RP spectra |
| `aw1_gspphot_ob_upper` | float | mag | stat.value;phys.absorption;em.opt | Upper confidence level (84%) of extinction in WISE W1 band from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `ebpminrp_gspphot_ob` | float | mag | phot.color.excess;em.opt | Reddening in BP minus RP colour from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `mcmcaccept_gspphot_a` | float |  | stat.fit.param | MCMC acceptance rate of GSP-Phot Aeneas MCMC for A library |
| `teff_gspphot_marcs_lower` | float | K | stat.value;phys.temperature.effective | Lower confidence level (16%) of effective temperature from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `mass_gspphot_a` | float | solMass | phys.size.radius | Mass from GSP-Phot Aeneas for A library using BP/RP spectra |
| `distance_gspphot_a_upper` | float | pc | stat.value;pos.distance | Upper confidence level (84%) of distance from GSP-Phot Aeneas for A library using BP/RP spectra |
| `absmag_h_gspphot_a_upper` | float | mag | stat.value;phys.magAbs;em.opt | Upper confidence level (84%) of absolute magnitude in 2MASS H band from GSP-Phot Aeneas for A library using BP/RP spectra |
| `radius_gspphot_ob_upper` | float | solRad | stat.value;phys.size.radius | Upper confidence level (84%) of radius from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `arp_gspphot_ob` | float | mag | phys.absorption;em.opt.R | Extinction in RP band from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `absmag_g_gspphot_a_upper` | float | mag | stat.value;phys.magAbs;em.opt | Upper confidence level (84%) of absolute magnitude in G band from GSP-Phot Aeneas for A library using BP/RP spectra |
| `ah_gspphot_marcs_lower` | float | mag | stat.value;phys.absorption;em.opt | Lower confidence level (16%) of extinction in 2MASS H band from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `arp_gspphot_marcs_upper` | float | mag | stat.value;phys.absorption;em.opt.R | Upper confidence level (84%) of extinction in RP band from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `absmag_h_gspphot_a` | float | mag | phys.magAbs;em.opt | Absolute magnitude in 2MASS H band from GSP-Phot Aeneas for A library using BP/RP spectra |
| `radius_gspphot_a` | float | solRad | phys.size.radius | Radius from GSP-Phot Aeneas for A library using BP/RP spectra |
| `teff_gspphot_ob` | float | K | phys.temperature.effective | Effective temperature from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `source_id` | long |  | meta.id;meta.main | Unique source identifier |
| `absmag_ks_gspphot_a_lower` | float | mag | stat.value;phys.magAbs;em.opt | Lower confidence level (16%) of absolute magnitude in 2MASS Ks band from GSP-Phot Aeneas for A library using BP/RP spectra |
| `abp_gspphot_marcs_upper` | float | mag | stat.value;phys.absorption;em.opt.B | Upper confidence level (84%) of extinction in BP band from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `aw2_gspphot_a_upper` | float | mag | stat.value;phys.absorption;em.opt | Upper confidence level (84%) of extinction in WISE W2 band from GSP-Phot Aeneas for A library using BP/RP spectra |
| `distance_gspphot_ob_lower` | float | pc | stat.value;pos.distance | Lower confidence level (16%) of distance from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `absmag_h_gspphot_marcs_lower` | float | mag | stat.value;phys.magAbs;em.opt | Lower confidence level (16%) of absolute magnitude in 2MASS H band from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `logpost_spread_gspphot_marcs` | float |  | stat.value | maximum minus minimum of log-posterior throughout MCMC chain for MARCS library |
| `azero_gspphot_a_upper` | float | mag | stat.value;phys.absorption;em.opt.V | Upper confidence level (84%) of extinction parameter from GSP-Phot Aeneas for A library using BP/RP spectra |
| `ag_gspphot_a` | float | mag | phys.absorption;em.opt | Extinction in G band from GSP-Phot Aeneas for A library using BP/RP spectra |
| `ebminv_gspphot_ob_upper` | float | mag | stat.value;phot.color.excess;em.opt | Upper confidence level (84%) of reddening in B minus V colour from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `abp_gspphot_ob_upper` | float | mag | stat.value;phys.absorption;em.opt.B | Upper confidence level (84%) of extinction in BP band from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `age_gspphot_a` | float | Gyr | stat.value;time.age | Age from GSP-Phot Aeneas for A library using BP/RP spectra |
| `loglikelihood_gspphot_a` | float |  | stat.fit.goodness | mean likelihood of MCMC of GSP-Phot Aeneas MCMC for A library |
| `age_gspphot_marcs_upper` | float | Gyr | stat.value;time.age | Upper confidence level (84%) of age from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `logg_gspphot_marcs` | float | log(cm.s**-2) | phys.gravity | Surface gravity from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `aw2_gspphot_ob_upper` | float | mag | stat.value;phys.absorption;em.opt | Upper confidence level (84%) of extinction in WISE W2 band from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `age_gspphot_a_lower` | float | Gyr | stat.value;time.age | Lower confidence level (16%) of age from GSP-Phot Aeneas  for A library using BP/RP spectra |
| `loglikelihood_gspphot_ob` | float |  | stat.fit.goodness | mean likelihood of MCMC of GSP-Phot Aeneas MCMC for OB library |
| `absmag_j_gspphot_ob` | float | mag | phys.magAbs;em.opt | Absolute magnitude in 2MASS J band from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `av_gspphot_ob` | float | mag | phys.absorption;em.opt | Extinction in Johnson V band from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `aw1_gspphot_a_upper` | float | mag | stat.value;phys.absorption;em.opt | Upper confidence level (84%) of extinction in WISE W1 band from GSP-Phot Aeneas for A library using BP/RP spectra |
| `absmag_g_gspphot_marcs_lower` | float | mag | stat.value;phys.magAbs;em.opt | Lower confidence level (16%) of absolute magnitude in G band from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `absmag_j_gspphot_a` | float | mag | phys.magAbs;em.opt | Absolute magnitude in 2MASS J band from GSP-Phot Aeneas for A library using BP/RP spectra |
| `ebminv_gspphot_marcs_upper` | float | mag | stat.value;phot.color.excess;em.opt | Upper confidence level (84%) of reddening in B minus V colour from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `absmag_ks_gspphot_marcs` | float | mag | phys.magAbs;em.opt | Absolute magnitude in 2MASS Ks band from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `aw1_gspphot_marcs_lower` | float | mag | stat.value;phys.absorption;em.opt | Lower confidence level (16%) of extinction in WISE W1 band from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `absmag_w1_gspphot_a` | float | mag | phys.magAbs;em.opt | Absolute magnitude in WISE W1 band from GSP-Phot Aeneas for A library using BP/RP spectra |
| `distance_gspphot_marcs_lower` | float | pc | stat.value;pos.distance | Lower confidence level (16%) of distance from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `absmag_w2_gspphot_ob` | float | mag | phys.magAbs;em.opt | Absolute magnitude in WISE W2 band from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `logposterior_gspphot_ob` | float |  | stat.fit.goodness | mean log-posterior of MCMC of GSP-Phot Aeneas MCMC for OB library |
| `ag_gspphot_ob` | float | mag | phys.absorption;em.opt | Extinction in G band from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `av_gspphot_marcs` | float | mag | phys.absorption;em.opt | Extinction in Johnson V band from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `absmag_ks_gspphot_ob_lower` | float | mag | stat.value;phys.magAbs;em.opt | Lower confidence level (16%) of absolute magnitude in 2MASS Ks band from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `abp_gspphot_a` | float | mag | phys.absorption;em.opt.B | Extinction in BP band from GSP-Phot Aeneas for A library using BP/RP spectra |
| `abp_gspphot_a_lower` | float | mag | stat.value;phys.absorption;em.opt.B | Lower confidence level (16%) of extinction in BP band from GSP-Phot Aeneas for A library using BP/RP spectra |
| `abp_gspphot_marcs` | float | mag | phys.absorption;em.opt.B | Extinction in BP band from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `abp_gspphot_marcs_lower` | float | mag | stat.value;phys.absorption;em.opt.B | Lower confidence level (16%) of extinction in BP band from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `abp_gspphot_ob` | float | mag | phys.absorption;em.opt.B | Extinction in BP band from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `abp_gspphot_ob_lower` | float | mag | stat.value;phys.absorption;em.opt.B | Lower confidence level (16%) of extinction in BP band from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `absmag_g_gspphot_a` | float | mag | phys.magAbs;em.opt | Absolute magnitude in G band from GSP-Phot Aeneas for A library using BP/RP spectra |
| `absmag_g_gspphot_a_lower` | float | mag | stat.value;phys.magAbs;em.opt | Lower confidence level (16%) of absolute magnitude in G band from GSP-Phot Aeneas for A library using BP/RP spectra |
| `absmag_g_gspphot_marcs` | float | mag | phys.magAbs;em.opt | Absolute magnitude in G band from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `absmag_g_gspphot_marcs_upper` | float | mag | stat.value;phys.magAbs;em.opt | Upper confidence level (84%) of absolute magnitude in G band from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `absmag_g_gspphot_ob_lower` | float | mag | stat.value;phys.magAbs;em.opt | Lower confidence level (16%) of absolute magnitude in G band from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `absmag_g_gspphot_ob_upper` | float | mag | stat.value;phys.magAbs;em.opt | Upper confidence level (84%) of absolute magnitude in G band from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `absmag_h_gspphot_a_lower` | float | mag | stat.value;phys.magAbs;em.opt | Lower confidence level (16%) of absolute magnitude in 2MASS H band from GSP-Phot Aeneas for A library using BP/RP spectra |
| `absmag_h_gspphot_marcs` | float | mag | phys.magAbs;em.opt | Absolute magnitude in 2MASS H band from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `absmag_h_gspphot_marcs_upper` | float | mag | stat.value;phys.magAbs;em.opt | Upper confidence level (84%) of absolute magnitude in 2MASS H band from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `absmag_h_gspphot_ob_lower` | float | mag | stat.value;phys.magAbs;em.opt | Lower confidence level (16%) of absolute magnitude in 2MASS H band from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `absmag_h_gspphot_ob_upper` | float | mag | stat.value;phys.magAbs;em.opt | Upper confidence level (84%) of absolute magnitude in 2MASS H band from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `absmag_j_gspphot_a_lower` | float | mag | stat.value;phys.magAbs;em.opt | Lower confidence level (16%) of absolute magnitude in 2MASS J band from GSP-Phot Aeneas for A library using BP/RP spectra |
| `absmag_j_gspphot_marcs` | float | mag | phys.magAbs;em.opt | Absolute magnitude in 2MASS J band from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `absmag_j_gspphot_marcs_lower` | float | mag | stat.value;phys.magAbs;em.opt | Lower confidence level (16%) of absolute magnitude in 2MASS J band from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `absmag_j_gspphot_marcs_upper` | float | mag | stat.value;phys.magAbs;em.opt | Upper confidence level (84%) of absolute magnitude in 2MASS J band from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `absmag_j_gspphot_ob_lower` | float | mag | stat.value;phys.magAbs;em.opt | Lower confidence level (16%) of absolute magnitude in 2MASS J band from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `absmag_ks_gspphot_a` | float | mag | phys.magAbs;em.opt | Absolute magnitude in 2MASS Ks band from GSP-Phot Aeneas for A library using BP/RP spectra |
| `absmag_ks_gspphot_a_upper` | float | mag | stat.value;phys.magAbs;em.opt | Upper confidence level (84%) of absolute magnitude in 2MASS Ks band from GSP-Phot Aeneas for A library using BP/RP spectra |
| `absmag_ks_gspphot_marcs_lower` | float | mag | stat.value;phys.magAbs;em.opt | Lower confidence level (16%) of absolute magnitude in 2MASS Ks band from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `absmag_ks_gspphot_ob` | float | mag | phys.magAbs;em.opt | Absolute magnitude in 2MASS Ks band from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `absmag_ks_gspphot_ob_upper` | float | mag | stat.value;phys.magAbs;em.opt | Upper confidence level (84%) of absolute magnitude in 2MASS Ks band from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `absmag_w1_gspphot_a_lower` | float | mag | stat.value;phys.magAbs;em.opt | Lower confidence level (16%) of absolute magnitude in WISE W1 band from GSP-Phot Aeneas for A library using BP/RP spectra |
| `absmag_w1_gspphot_marcs` | float | mag | phys.magAbs;em.opt | Absolute magnitude in WISE W1 band from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `absmag_w1_gspphot_marcs_lower` | float | mag | stat.value;phys.magAbs;em.opt | Lower confidence level (16%) of absolute magnitude in WISE W1 band from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `absmag_w1_gspphot_ob` | float | mag | phys.magAbs;em.opt | Absolute magnitude in WISE W1 band from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `absmag_w1_gspphot_ob_upper` | float | mag | stat.value;phys.magAbs;em.opt | Upper confidence level (84%) of absolute magnitude in WISE W1 band from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `absmag_w2_gspphot_a` | float | mag | phys.magAbs;em.opt | Absolute magnitude in WISE W2 band from GSP-Phot Aeneas for A library using BP/RP spectra |
| `absmag_w2_gspphot_a_upper` | float | mag | stat.value;phys.magAbs;em.opt | Upper confidence level (84%) of absolute magnitude in WISE W2 band from GSP-Phot Aeneas for A library using BP/RP spectra |
| `absmag_w2_gspphot_marcs` | float | mag | phys.magAbs;em.opt | Absolute magnitude in WISE W2 band from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `absmag_w2_gspphot_marcs_upper` | float | mag | stat.value;phys.magAbs;em.opt | Upper confidence level (84%) of absolute magnitude in WISE W2 band from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `absmag_w2_gspphot_ob_lower` | float | mag | stat.value;phys.magAbs;em.opt | Lower confidence level (16%) of absolute magnitude in WISE W2 band from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `absmag_w2_gspphot_ob_upper` | float | mag | stat.value;phys.magAbs;em.opt | Upper confidence level (84%) of absolute magnitude in WISE W2 band from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `age_gspphot_a_upper` | float | Gyr | stat.value;time.age | Upper confidence level (84%) of age from GSP-Phot Aeneas for A library using BP/RP spectra |
| `age_gspphot_marcs_lower` | float | Gyr | stat.value;time.age | Lower confidence level (16%) of age from GSP-Phot Aeneas  for MARCS library using BP/RP spectra |
| `age_gspphot_ob` | float | Gyr | stat.value;time.age | Age from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `age_gspphot_ob_upper` | float | Gyr | stat.value;time.age | Upper confidence level (84%) of age from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `ag_gspphot_a_lower` | float | mag | stat.value;phys.absorption;em.opt | Lower confidence level (16%) of extinction in G band from GSP-Phot Aeneas for A library using BP/RP spectra |
| `ag_gspphot_a_upper` | float | mag | stat.value;phys.absorption;em.opt | Upper confidence level (84%) of extinction in G band from GSP-Phot Aeneas for A library using BP/RP spectra |
| `ag_gspphot_marcs_lower` | float | mag | stat.value;phys.absorption;em.opt | Lower confidence level (16%) of extinction in G band from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `ag_gspphot_marcs_upper` | float | mag | stat.value;phys.absorption;em.opt | Upper confidence level (84%) of extinction in G band from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `ag_gspphot_ob_upper` | float | mag | stat.value;phys.absorption;em.opt | Upper confidence level (84%) of extinction in G band from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `ah_gspphot_a_lower` | float | mag | stat.value;phys.absorption;em.opt | Lower confidence level (16%) of extinction in 2MASS H band from GSP-Phot Aeneas for A library using BP/RP spectra |
| `ah_gspphot_a_upper` | float | mag | stat.value;phys.absorption;em.opt | Upper confidence level (84%) of extinction in 2MASS H band from GSP-Phot Aeneas for A library using BP/RP spectra |
| `ah_gspphot_marcs_upper` | float | mag | stat.value;phys.absorption;em.opt | Upper confidence level (84%) of extinction in 2MASS H band from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `ah_gspphot_ob_lower` | float | mag | stat.value;phys.absorption;em.opt | Lower confidence level (16%) of extinction in 2MASS H band from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `aj_gspphot_a` | float | mag | phys.absorption;em.opt | Extinction in 2MASS J band from GSP-Phot Aeneas for A library using BP/RP spectra |
| `aj_gspphot_a_lower` | float | mag | stat.value;phys.absorption;em.opt | Lower confidence level (16%) of extinction in 2MASS J band from GSP-Phot Aeneas for A library using BP/RP spectra |
| `aj_gspphot_a_upper` | float | mag | stat.value;phys.absorption;em.opt | Upper confidence level (84%) of extinction in 2MASS J band from GSP-Phot Aeneas for A library using BP/RP spectra |
| `aj_gspphot_marcs_lower` | float | mag | stat.value;phys.absorption;em.opt | Lower confidence level (16%) of extinction in 2MASS J band from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `aj_gspphot_ob` | float | mag | phys.absorption;em.opt | Extinction in 2MASS J band from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `aj_gspphot_ob_lower` | float | mag | stat.value;phys.absorption;em.opt | Lower confidence level (16%) of extinction in 2MASS J band from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `aj_gspphot_ob_upper` | float | mag | stat.value;phys.absorption;em.opt | Upper confidence level (84%) of extinction in 2MASS J band from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `aks_gspphot_a_lower` | float | mag | stat.value;phys.absorption;em.opt | Lower confidence level (16%) of extinction in 2MASS Ks band from GSP-Phot Aeneas for A library using BP/RP spectra |
| `aks_gspphot_marcs_lower` | float | mag | stat.value;phys.absorption;em.opt | Lower confidence level (16%) of extinction in 2MASS Ks band from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `aks_gspphot_ob` | float | mag | phys.absorption;em.opt | Extinction in 2MASS Ks band from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `aks_gspphot_ob_lower` | float | mag | stat.value;phys.absorption;em.opt | Lower confidence level (16%) of extinction in 2MASS Ks band from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `arp_gspphot_a` | float | mag | phys.absorption;em.opt.R | Extinction in RP band from GSP-Phot Aeneas for A library using BP/RP spectra |
| `arp_gspphot_a_lower` | float | mag | stat.value;phys.absorption;em.opt.R | Lower confidence level (16%) of extinction in RP band from GSP-Phot Aeneas for A library using BP/RP spectra |
| `arp_gspphot_a_upper` | float | mag | stat.value;phys.absorption;em.opt.R | Upper confidence level (84%) of extinction in RP band from GSP-Phot Aeneas for A library using BP/RP spectra |
| `arp_gspphot_marcs` | float | mag | phys.absorption;em.opt.R | Extinction in RP band from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `arp_gspphot_ob_lower` | float | mag | stat.value;phys.absorption;em.opt.R | Lower confidence level (16%) of extinction in RP band from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `av_gspphot_a` | float | mag | phys.absorption;em.opt | Extinction in Johnson V band from GSP-Phot Aeneas for A library using BP/RP spectra |
| `av_gspphot_a_lower` | float | mag | stat.value;phys.absorption;em.opt | Lower confidence level (16%) of extinction in Johnson V band from GSP-Phot Aeneas for A library using BP/RP spectra |
| `av_gspphot_a_upper` | float | mag | stat.value;phys.absorption;em.opt | Upper confidence level (84%) of extinction in Johnson V band from GSP-Phot Aeneas for A library using BP/RP spectra |
| `av_gspphot_marcs_lower` | float | mag | stat.value;phys.absorption;em.opt | Lower confidence level (16%) of extinction in Johnson V band from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `av_gspphot_marcs_upper` | float | mag | stat.value;phys.absorption;em.opt | Upper confidence level (84%) of extinction in Johnson V band from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `av_gspphot_ob_upper` | float | mag | stat.value;phys.absorption;em.opt | Upper confidence level (84%) of extinction in Johnson V band from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `aw1_gspphot_a_lower` | float | mag | stat.value;phys.absorption;em.opt | Lower confidence level (16%) of extinction in WISE W1 band from GSP-Phot Aeneas for A library using BP/RP spectra |
| `aw1_gspphot_marcs` | float | mag | phys.absorption;em.opt | Extinction in WISE W1 band from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `aw1_gspphot_marcs_upper` | float | mag | stat.value;phys.absorption;em.opt | Upper confidence level (84%) of extinction in WISE W1 band from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `aw1_gspphot_ob` | float | mag | phys.absorption;em.opt | Extinction in WISE W1 band from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `aw1_gspphot_ob_lower` | float | mag | stat.value;phys.absorption;em.opt | Lower confidence level (16%) of extinction in WISE W1 band from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `aw2_gspphot_a_lower` | float | mag | stat.value;phys.absorption;em.opt | Lower confidence level (16%) of extinction in WISE W2 band from GSP-Phot Aeneas for A library using BP/RP spectra |
| `aw2_gspphot_marcs_lower` | float | mag | stat.value;phys.absorption;em.opt | Lower confidence level (16%) of extinction in WISE W2 band from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `aw2_gspphot_marcs_upper` | float | mag | stat.value;phys.absorption;em.opt | Upper confidence level (84%) of extinction in WISE W2 band from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `aw2_gspphot_ob_lower` | float | mag | stat.value;phys.absorption;em.opt | Lower confidence level (16%) of extinction in WISE W2 band from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `azero_gspphot_a` | float | mag | phys.absorption;em.opt.V | Extinction parameter from GSP-Phot Aeneas for A library using BP/RP spectra |
| `azero_gspphot_a_lower` | float | mag | stat.value;phys.absorption;em.opt.V | Lower confidence level (16%) of extinction parameter from GSP-Phot Aeneas for A library using BP/RP spectra |
| `azero_gspphot_marcs_lower` | float | mag | stat.value;phys.absorption;em.opt.V | Lower confidence level (16%) of extinction parameter from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `azero_gspphot_marcs_upper` | float | mag | stat.value;phys.absorption;em.opt.V | Upper confidence level (84%) of extinction parameter from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `azero_gspphot_ob_lower` | float | mag | stat.value;phys.absorption;em.opt.V | Lower confidence level (16%) of extinction parameter from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `distance_gspphot_a` | float | pc | pos.distance | Distance from GSP-Phot Aeneas for A library using BP/RP spectra |
| `distance_gspphot_a_lower` | float | pc | stat.value;pos.distance | Lower confidence level (16%) of distance from GSP-Phot Aeneas for A library using BP/RP spectra |
| `distance_gspphot_marcs` | float | pc | pos.distance | Distance from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `distance_gspphot_marcs_upper` | float | pc | stat.value;pos.distance | Upper confidence level (84%) of distance from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `distance_gspphot_ob` | float | pc | pos.distance | Distance from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `distance_gspphot_ob_upper` | float | pc | stat.value;pos.distance | Upper confidence level (84%) of distance from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `ebminv_gspphot_a_lower` | float | mag | stat.value;phot.color.excess;em.opt | Lower confidence level (16%) of reddening in B minus V colour from GSP-Phot Aeneas for A library using BP/RP spectra |
| `ebminv_gspphot_a_upper` | float | mag | stat.value;phot.color.excess;em.opt | Upper confidence level (84%) of reddening in B minus V colour from GSP-Phot Aeneas for A library using BP/RP spectra |
| `ebminv_gspphot_marcs_lower` | float | mag | stat.value;phot.color.excess;em.opt | Lower confidence level (16%) of reddening in B minus V colour from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `ebminv_gspphot_ob` | float | mag | phot.color.excess;em.opt | Reddening in B minus V colour from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `ebminv_gspphot_ob_lower` | float | mag | stat.value;phot.color.excess;em.opt | Lower confidence level (16%) of reddening in B minus V colour from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `ebpminrp_gspphot_a` | float | mag | phot.color.excess;em.opt | Reddening in BP minus RP colour from GSP-Phot Aeneas for A library using BP/RP spectra |
| `ebpminrp_gspphot_marcs` | float | mag | phot.color.excess;em.opt | Reddening in BP minus RP colour from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `ebpminrp_gspphot_marcs_lower` | float | mag | stat.value;phot.color.excess;em.opt | Lower confidence level (16%) of reddening in BP minus RP colour from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `ebpminrp_gspphot_marcs_upper` | float | mag | stat.value;phot.color.excess;em.opt | Upper confidence level (84%) of reddening in BP minus RP colour from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `ebpminrp_gspphot_ob_lower` | float | mag | stat.value;phot.color.excess;em.opt | Lower confidence level (16%) of reddening in BP minus RP colour from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `feh_gspphot_a` | float | 'dex' | phys.abund.Fe | Iron abundance from GSP-Phot Aeneas for A library using BP/RP spectra |
| `feh_gspphot_a_upper` | float | 'dex' | stat.value;phys.abund.Fe | Upper confidence level (84%) of iron abundance from GSP-Phot Aeneas for A library using BP/RP spectra |
| `feh_gspphot_marcs_lower` | float | 'dex' | stat.value;phys.abund.Fe | Lower confidence level (16%) of iron abundance from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `feh_gspphot_ob` | float | 'dex' | phys.abund.Fe | Iron abundance from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `feh_gspphot_ob_lower` | float | 'dex' | stat.value;phys.abund.Fe | Lower confidence level (16%) of iron abundance from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `logg_gspphot_a` | float | log(cm.s**-2) | phys.gravity | Surface gravity from GSP-Phot Aeneas for A library using BP/RP spectra |
| `logg_gspphot_a_upper` | float | log(cm.s**-2) | stat.value;phys.gravity | Upper confidence level (84%) of surface gravity from GSP-Phot Aeneas for A library using BP/RP spectra |
| `logg_gspphot_marcs_lower` | float | log(cm.s**-2) | stat.value;phys.gravity | Lower confidence level (16%) of surface gravity from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `logg_gspphot_marcs_upper` | float | log(cm.s**-2) | stat.value;phys.gravity | Upper confidence level (84%) of surface gravity from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `logg_gspphot_ob_upper` | float | log(cm.s**-2) | stat.value;phys.gravity | Upper confidence level (84%) of surface gravity from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `loglikelihood_gspphot_marcs` | float |  | stat.fit.goodness | mean likelihood of MCMC of GSP-Phot Aeneas MCMC for MARCS library |
| `logposterior_gspphot_a` | float |  | stat.fit.goodness | mean log-posterior of MCMC of GSP-Phot Aeneas MCMC for A library |
| `logpost_spread_gspphot_a` | float |  | stat.value | maximum minus minimum of log-posterior throughout MCMC chain for A library |
| `logpost_spread_gspphot_ob` | float |  | stat.value | maximum minus minimum of log-posterior throughout MCMC chain for OB library |
| `mass_gspphot_a_lower` | float | solMass | stat.value;phys.size.radius | Lower confidence level (16%) of mass from GSP-Phot Aeneas for A library using BP/RP spectra |
| `mass_gspphot_a_upper` | float | solMass | stat.value;phys.size.radius | Upper confidence level (84%) of mass from GSP-Phot Aeneas for A library using BP/RP spectra |
| `mass_gspphot_marcs_lower` | float | solMass | stat.value;phys.size.radius | Lower confidence level (16%) of mass from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `mass_gspphot_ob` | float | solMass | phys.size.radius | Mass from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `mass_gspphot_ob_upper` | float | solMass | stat.value;phys.size.radius | Upper confidence level (84%) of mass from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `mcmcaccept_gspphot_marcs` | float |  | stat.fit.param | MCMC acceptance rate of GSP-Phot Aeneas MCMC for MARCS library |
| `radius_gspphot_a_upper` | float | solRad | stat.value;phys.size.radius | Upper confidence level (84%) of radius from GSP-Phot Aeneas for A library using BP/RP spectra |
| `radius_gspphot_marcs` | float | solRad | phys.size.radius | Radius from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `radius_gspphot_marcs_upper` | float | solRad | stat.value;phys.size.radius | Upper confidence level (84%) of radius from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `radius_gspphot_ob_lower` | float | solRad | stat.value;phys.size.radius | Lower confidence level (16%) of radius from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `teff_gspphot_a` | float | K | phys.temperature.effective | Effective temperature from GSP-Phot Aeneas for A library using BP/RP spectra |
| `teff_gspphot_a_lower` | float | K | stat.value;phys.temperature.effective | Lower confidence level (16%) of effective temperature from GSP-Phot Aeneas for A library using BP/RP spectra |
| `teff_gspphot_marcs` | float | K | phys.temperature.effective | Effective temperature from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `teff_gspphot_marcs_upper` | float | K | stat.value;phys.temperature.effective | Upper confidence level (84%) of effective temperature from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `teff_gspphot_ob_lower` | float | K | stat.value;phys.temperature.effective | Lower confidence level (16%) of effective temperature from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `teff_gspphot_ob_upper` | float | K | stat.value;phys.temperature.effective | Upper confidence level (84%) of effective temperature from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `ah_gspphot_ob_upper` | float | mag | stat.value;phys.absorption;em.opt | Upper confidence level (84%) of extinction in 2MASS H band from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `aks_gspphot_marcs` | float | mag | phys.absorption;em.opt | Extinction in 2MASS Ks band from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `arp_gspphot_ob_upper` | float | mag | stat.value;phys.absorption;em.opt.R | Upper confidence level (84%) of extinction in RP band from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `mh_gspphot_marcs_lower` | float | 'dex' | stat.value;phys.abund.Fe | Lower confidence level (16%) of global metallicity from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `feh_gspphot_marcs` | float | 'dex' | phys.abund.Fe | Iron abundance from GSP-Phot Aeneas for MARCS library best library using BP/RP spectra |
| `feh_gspphot_ob_upper` | float | 'dex' | stat.value;phys.abund.Fe | Upper confidence level (84%) of iron abundance from GSP-Phot Aeneas for OB library using BP/RP spectra |
| `feh_gspphot_marcs_upper` | float | 'dex' | stat.value;phys.abund.Fe | Upper confidence level (84%) of iron abundance from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `mh_gspphot_marcs` | float | 'dex' | phys.abund.Fe | Global metallicity from GSP-Phot Aeneas for MARCS library using BP/RP spectra |
| `mh_gspphot_marcs_upper` | float | 'dex' | stat.value;phys.abund.Fe | Upper confidence level (84%) of global metallicity from GSP-Phot Aeneas for MARCS library using BP/RP spectra |

## gaiadr4.asteroid_family_proper_elements

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `ep` | float |  | src.orbital.eccentricity | Proper eccentricity |
| `integration_time` | int | Myr | stat.fit.param | Integration time |
| `ap` | float | AU | phys.angSize.smajAxis | Proper semi-major axis |
| `sin_ip` | float |  | src.orbital.inclination | Proper sin of inclination |
| `lyapunov_exp` | long |  | stat.fit.param | Lyapunov exponent |
| `family_membership` | int |  | meta.code.status | Family membership |
| `number_mp` | long |  | meta.id.cross | Source number following MPC conventions |
| `source_id` | long |  | meta.id;meta.main | Source Identifier |

## gaiadr4.astrometric_satellite_detections

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `radius` | float | km | phys.size.radius | Assumed radius of the minor body |
| `transit_id` | long |  | meta.id | Transit Identifier |
| `wobble_snr` | float |  | stat.snr | Signal-to-noise ratio of the detected wobble |
| `wobble_amplitude_error` | float | mas | stat.stdev | Standard deviation of the wobble amplitude |
| `wobble_period` | float | h | time.period | Period of the astrometric signal |
| `average_gaia_distance` | float | AU | pos.distance | Average distance of the target |
| `p_value` | float |  | stat.probability | Probability of noise-only detection |
| `average_apparent_diam` | float | mas | phys.angSize | Apparent diameter of the target |
| `source_id` | long |  | meta.id;meta.main | Source identifier |
| `average_g_mag` | float | mag | phot.mag | Average G magnitude of the target |
| `number_mp` | long |  | meta.id.cross | Source number following MPC conventions |
| `radius_error` | float | km | stat.error;phys.size.radius | Error on the assumed radius |
| `wobble_amplitude` | float | mas | phys.angSize | Amplitude of the astrometric signal |
| `wobble_period_error` | float | h | stat.stdev | Standard deviation of the wobble period |
| `confidence_interval_amplitude` | float | mas | stat.error | Confidence interval for the wobble amplitude |
| `confidence_interval_period` | float | h | stat.error | Confidence interval for the wobble period |

## gaiadr4.astrometric_satellite_phys_model

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `max_rel_separation` | float |  | pos.distance | Maximum relative sepration |
| `min_k1` | float |  | phys.size.radius;arith.ratio | Minimum size ratio satellite/primary, first interval |
| `max_k1` | float |  | phys.size.radius;arith.ratio | Maximum size ratio satellite/primary, first interval |
| `min_k2` | float |  | phys.size.radius;arith.ratio | Minimum size ratio satellite/primary, second interval |
| `k1` | float |  | phys.size.radius;arith.ratio | Size ratio satellite/primary, first interval |
| `rel_separation2_error` | float |  | stat.error;phys.size;arith.ratio | Error on the average relative separation, second interval |
| `average_rel_separation` | float |  | pos.distance | Separation relative to the primary component radius |
| `pole_long` | float | deg | pos.ecliptic.lon | Rotational pole ecliptic longitude |
| `pole_lat` | float | deg | pos.ecliptic.lat | Rotational pole ecliptic latitude |
| `k1error` | float |  | stat.error;phys.size.radius;arith.ratio | Error on the size ratio, first interval |
| `min_rel_separation` | float |  | pos.distance | Minimium relative separation |
| `rel_separation2` | float |  | phys.size;arith.ratio | Average relative separation for the second interval |
| `weight` | int |  | stat.value | Number of compatible solutions merged |
| `k2error` | float |  | stat.error;phys.size.radius;arith.ratio | Error on size ratio, second interval |
| `max_k2` | float |  | phys.size.radius;arith.ratio | Maximum size ratio satellite/primary, second interval |
| `average_rel_separation_error` | float |  | stat.error;pos.distance | Error on the relative separation |
| `k2` | float |  | phys.size.radius;arith.ratio | Size ratio satellite/primary, second interval |
| `model_number` | short |  | meta.id | Identifier of the physical model |
| `number_mp` | long |  | meta.id.cross | Source number following MPC conventions |
| `rel_separation1` | float |  | phys.size;arith.ratio | Average relative separation for the first interval |
| `rel_separation1_error` | float |  | stat.error;phys.size;arith.ratio | Error on the average relative separation, first interval |
| `source_id` | long |  | meta.id;meta.main | Source identifier |

## gaiadr4.bam_observation

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `samples` | int | adu | instr.tel;obs.image | BAM pattern |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `fov` | short |  | instr.tel;instr.fov | FoV associated with this BA measurement |
| `ccd_row` | short |  | instr.tel;instr.det | Row of BAM CCD |
| `bam_id` | long |  | meta.id;meta.main | Unique identifier of the BAM Measurement |
| `num_packets` | short |  | meta.number | Number of SP4 packets composing this Observation |
| `acq_time` | long | ns | time.epoch | Acquisition time (OBMT) |
| `ac` | short | pixel | pos | AC position of the window |
| `sw_cmd_ack` | short |  | meta.code.status | Commands acknowledged |

## gaiadr4.bh_two_body_orbit

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `abp` | float | mag | phys.absorption;em.opt.B | Extinction in the BP band |
| `pmdec_error` | float | mas.yr**-1 | stat.error;pos.pm;pos.eq.dec | Standard error of proper motion in declination direction |
| `pmra_error` | float | mas.yr**-1 | stat.error;pos.pm;pos.eq.ra | Standard error of proper motion in right ascension direction |
| `pmra` | double | mas.yr**-1 | pos.pm;pos.eq.ra | Proper motion in right ascension direction |
| `dec_error` | float | mas | stat.error;pos.eq.dec | Standard error of declination |
| `pmdec` | double | mas.yr**-1 | pos.pm;pos.eq.dec | Proper motion in declination direction |
| `dec` | double | deg | pos.eq.dec;meta.main | Declination |
| `ra_error` | float | mas | stat.error;pos.eq.ra | Standard error of right ascension |
| `rv_used_in_astrometry` | float | km.s**-1 | spect.dopplerVeloc.opt;em.opt.I | Assumed radial velocity of the source used in the astrometric solution |
| `ra` | double | deg | pos.eq.ra;meta.main | Right ascension |
| `mass_function_astro_lower` | float | solMass | phys.mass | The astrometric mass function of the solution; lower confidence limit |
| `mass_function_spectro_lower` | float | solMass | phys.mass | The spectroscopic mass function of the solution; lower confidence limit |
| `parallax_error` | float | mas | stat.error;pos.parallax.trig | Standard error of parallax |
| `pos_ascending_node_error` | float | deg | stat.error;src.orbital.node | Standard error of the ascending node |
| `subtype` | char |  | meta.note | NSS model sub-type |
| `eccentricity` | double |  | src.orbital.eccentricity | Eccentricity |
| `abs_g_mag` | float | mag | phot.mag;em.opt | Absolute G magnitude (possibly reddened) |
| `arg_periastron_error` | float | deg | stat.error;src.orbital.periastron | Standard error of Argument of periastron |
| `obj_func_value` | float |  | stat.fit.param | Value of the objective function at the solution |
| `a0_ref` | char |  | meta.ref | Reference for the extinction |
| `mass_function_spectro_upper` | float | solMass | phys.mass | The spectroscopic mass function of the solution; upper confidence limit |
| `mass_function_astro` | float | solMass | phys.mass | The astrometric mass function of the solution |
| `period_error` | float | d | stat.error;time.period | Standard error of Orbital Period |
| `center_of_mass_velocity` | double | km.s**-1 | spect.dopplerVeloc.opt | The velocity of the centre of mass |
| `gof` | float |  | stat.fit.goodness | Goodness of fit in the Hipparcos sense |
| `m2_ref` | char |  | meta.ref | Reference for the secondary mass |
| `mass_function_astro_upper` | float | solMass | phys.mass | The astrometric mass function of the solution; upper confidence limit |
| `refute_reason` | char |  | meta.record | Reason for considering a candidate as false (refuted) |
| `significance` | float |  | stat.fit.param | The significance of the solution (i.e. how worth keeping a model is) |
| `ag` | float | mag | phys.absorption;em.opt | Extinction in G band |
| `semi_amplitude_primary` | double | km.s**-1 | spect.dopplerVeloc.opt | Semi-amplitude of the radial velocity curve for first component |
| `pos_ascending_node` | double | deg | pos.posAng;src.orbital.node | Position angle of the ascending node |
| `t_periastron_error` | float | d | stat.error;time.epoch | Standard error of Periastron epoch |
| `solution_type` | char |  | meta.note | NSS model adopted |
| `arp` | float | mag | phys.absorption;em.opt.R | Extinction in the RP band |
| `t_periastron` | double | d | time.epoch | Periastron epoch |
| `combination_method` | char |  | meta.code | Combination of NSS solutions used for mass determination |
| `fluxratio_upper` | float |  | stat.value;phys.luminosity;arith.ratio | Upper value of the flux ratio |
| `period` | double | d | time.period | Orbital Period |
| `m1_ref` | char |  | meta.record | Reference for the primary mass |
| `inclination` | double | deg | src.orbital.inclination | Orbital inclination |
| `correlations` | float |  | stat.correlation | Vector form of the upper triangle of the correlation matrix (column-major ordered) |
| `m1_upper` | float | solMass | phys.mass;stat.value | Upper confidence level (84th percentile) of the primary mass |
| `bit_index` | long |  | meta.code.status | Boolean mask for the fields in the correlation matrix |
| `semi_major_axis` | double | mas | src.orbital;phys.angSize.smajAxis | Angular semi-major axis of the photocentre |
| `mass_function_spectro` | float | solMass | phys.mass | The spectroscopic mass function of the solution |
| `tuwe` | float |  | stat.error | Transit unit-weight error |
| `rv_used` | short |  | meta.code.status | Availability and use of radial velocity |
| `abs_g_mag_dereddened` | float | mag | phot.mag;em.opt | De-reddened absolute G magnitude |
| `arg_periastron` | double | deg | src.orbital.periastron | Argument of periastron |
| `astrometric_jitter` | float | mas | stat.fit.param | Astrometric jitter term |
| `bp_rp_dereddened` | float | mag | phot.color;em.opt | De-reddened  BP-RP colour |
| `center_of_mass_velocity_error` | float | km.s**-1 | stat.error;spect.dopplerVeloc.opt | Standard error of the velocity of the centre of mass |
| `confidence_level` | short |  | meta.code | Confidence level for the black-hole nature of the dark component |
| `eccentricity_error` | float |  | stat.error;src.orbital.eccentricity | Standard error of eccentricity |
| `fluxratio_lower` | float |  | stat.value;phys.luminosity;arith.ratio | Lower value of the flux ratio |
| `gaia_black_hole_candidate_id` | char |  | meta.id | Gaia black-hole candidate identifier including a running number |
| `inclination_error` | float | deg | stat.error;src.orbital.inclination | Standard error of Orbital inclination |
| `m1_lower` | float | solMass | phys.mass;stat.value | Lower confidence level (16th percentile) of the primary mass |
| `m2_lower` | float | solMass | phys.mass;stat.value | Lower confidence level (16th percentile) of the secondary mass |
| `m2_upper` | float | solMass | phys.mass;stat.value | Upper confidence level (84th percentile) of the secondary mass |
| `semi_amplitude_primary_error` | float | km.s**-1 | stat.error;spect.dopplerVeloc.opt | Standard error of semi-amplitude of the primary |
| `semi_major_axis_error` | float | mas | stat.error;phys.angSize.smajAxis | Standard error of angular semi-major axis of the photocentre |
| `special_solution_flag` | boolean |  | meta.code | Special improved solution or original NSS solution |
| `tentative_parallax_bias` | double | mas | stat.error.sys;pos.parallax.trig | Parallax bias correction |
| `tuwe_uncertainty_rescaled` | boolean |  | meta.code.status | Have the transit-binned uncertainties been multiplied by the TUWE? |
| `bp_rp` | float | mag | phot.color;em.opt.B;em.opt.R | BP-RP colour |
| `fluxratio` | float |  | phys.luminosity;arith.ratio | Flux ratio of the secondary to the primary in the G-band |
| `gaia_black_hole_name` | char |  | meta.id | Gaia black-hole candidate name |
| `m1` | float | solMass | phys.mass | Primary mass |
| `m2` | float | solMass | phys.mass | Secondary mass |
| `notes` | char |  | meta.record | Miscellaneous notes and information |
| `parallax` | double | mas | pos.parallax.trig | Parallax |
| `phot_g_mean_mag` | float | mag | phot.mag;em.opt | G-band mean magnitude |
| `source_id` | long |  | meta.id;meta.main | Source Identifier (DR4) |

## gaiadr4.bright_source_astrometry

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `designation` | char |  | meta.id;meta.main | Unique source designation (unique across all Data Releases) |
| `ecl_lat` | double | deg | pos.ecliptic.lat | Ecliptic latitude |
| `l` | double | deg | pos.galactic.lon | Galactic longitude |
| `pmdec_error` | float | mas.yr**-1 | stat.error;pos.pm;pos.eq.dec | Standard error of proper motion in declination direction |
| `pmra` | double | mas.yr**-1 | pos.pm;pos.eq.ra | Proper motion in right ascension direction |
| `b` | double | deg | pos.galactic.lat | Galactic latitude |
| `ref_epoch` | double | yr | meta.ref;time.epoch | Reference epoch |
| `dec_error` | float | mas | stat.error;pos.eq.dec | Standard error of declination |
| `ecl_lon` | double | deg | pos.ecliptic.lon | Ecliptic longitude |
| `pmdec` | double | mas.yr**-1 | pos.pm;pos.eq.dec | Proper motion in declination direction |
| `pmra_error` | float | mas.yr**-1 | stat.error;pos.pm;pos.eq.ra | Standard error of proper motion in right ascension direction |
| `ra_error` | float | mas | stat.error;pos.eq.ra | Standard error of right ascension |
| `rv_used_in_astrometry` | float | km.s**-1 | spect.dopplerVeloc.opt;em.opt.I | Assumed radial velocity used in the astrometric solution |
| `dec` | double | deg | pos.eq.dec;meta.main | Declination |
| `ra` | double | deg | pos.eq.ra;meta.main | Right ascension |
| `astrometric_matched_transits` | short |  | meta.number | Matched FOV transits used in the AGIS solution |
| `dec_pmra_corr` | float |  | stat.correlation | Correlation between declination and proper motion in right ascension |
| `scan_direction_mean_k2` | float | deg | pos.posAng;stat.mean | Mean position angle of scan directions across the source |
| `parallax_pmdec_corr` | float |  | stat.correlation | Correlation between parallax and proper motion in declination |
| `astrometric_excess_noise` | float | mas | stat.value | Rescaled excess noise of the source |
| `astrometric_n_obs_ac` | short |  | meta.number | Total number of observations in the across-scan (AC) direction |
| `pmra_pmdec_corr` | float |  | stat.correlation | Correlation between proper motion in RA and proper motion in Dec |
| `pseudocolour` | float | um**-1 | em.wavenumber | Astrometrically estimated pseudocolour of the source |
| `ra_dec_corr` | float |  | stat.correlation | Correlation between right ascension and declination |
| `astrometric_primary_flag` | boolean |  | meta.code | Primary or secondary |
| `dec_parallax_corr` | float |  | stat.correlation | Correlation between declination and parallax |
| `pm` | float | mas.yr**-1 | pos.pm;pos.eq | Total proper motion |
| `dec_pseudocolour_corr` | float |  | stat.correlation;em.wavenumber;pos.eq.dec | Correlation between declination and pseudocolour |
| `parallax_pseudocolour_corr` | float |  | stat.correlation;em.wavenumber;pos.parallax | Correlation between parallax and pseudocolour |
| `scan_direction_strength_k3` | float |  | stat.value | Degree of concentration of scan directions across the source |
| `scan_direction_mean_k1` | float | deg | pos.posAng;stat.mean | Mean position angle of scan directions across the source |
| `ra_parallax_corr` | float |  | stat.correlation | Correlation between right ascension and parallax |
| `astrometric_n_obs_al` | short |  | meta.number | Total number of observations in the along-scan (AL) direction |
| `ra_pmra_corr` | float |  | stat.correlation | Correlation between RA and proper motion in RA |
| `matched_transits` | short |  | meta.number | Number of transits matched to this source |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `scan_direction_mean_k4` | float | deg | pos.posAng;stat.mean | Mean position angle of scan directions across the source |
| `astrometric_chi2_al` | float |  | stat.fit.chi2 | AL chi-square value |
| `scan_direction_strength_k2` | float |  | stat.value | Degree of concentration of scan directions across the source |
| `mean_parallax_factor_al` | float |  | arith.factor;pos.parallax | Mean Parallax factor AL |
| `parallax` | double | mas | pos.parallax.trig | Parallax |
| `astrometric_gof_al` | float |  | stat.fit.goodness | Goodness of fit statistic of model wrt along-scan observations |
| `astrometric_n_good_obs_al` | short |  | meta.number | Number of good observations in the along-scan (AL) direction |
| `astrometric_params` | short |  | meta.code.class | Bitwise code describing which astrometric parameters are provided |
| `astrometric_sigma5d_max` | float | mas | stat;pos.errorEllipse | The longest semi-major axis of the 5-d error ellipsoid |
| `dec_pmdec_corr` | float |  | stat.correlation | Correlation between declination and proper motion in declination |
| `matched_source_id` | long |  | meta.id.cross | Source identifier from the main source list matched to this source |
| `nu_eff_used_in_astrometry` | float | um**-1 | em.wavenumber;em.opt | Effective wavenumber of the source used in the astrometric solution |
| `parallax_over_error` | float |  | stat.snr;pos.parallax.trig | Parallax divided by its standard error |
| `parallax_pmra_corr` | float |  | stat.correlation | Correlation between parallax and proper motion in right ascension |
| `pmdec_pseudocolour_corr` | float |  | stat.correlation;em.wavenumber;pos.pm;pos.eq.dec | Correlation between proper motion in declination and pseudocolour |
| `pmra_pseudocolour_corr` | float |  | stat.correlation;em.wavenumber;pos.pm;pos.eq.ra | Correlation between proper motion in right asension and pseudocolour |
| `pseudocolour_error` | float | um**-1 | stat.error;em.wavenumber | Standard error of the pseudocolour of the source |
| `ra_pmdec_corr` | float |  | stat.correlation | Correlation between right ascension and proper motion in declination |
| `ra_pseudocolour_corr` | float |  | stat.correlation;em.wavenumber;pos.eq.ra | Correlation between right ascension and pseudocolour |
| `scan_direction_mean_k3` | float | deg | pos.posAng;stat.mean | Mean position angle of scan directions across the source |
| `scan_direction_strength_k1` | float |  | stat.value | Degree of concentration of scan directions across the source |
| `scan_direction_strength_k4` | float |  | stat.value | Degree of concentration of scan directions across the source |
| `visibility_periods_used` | short |  | meta.number | Number of visibility periods used in Astrometric solution |
| `parallax_error` | float | mas | stat.error;pos.parallax.trig | Standard error of parallax |
| `ruwe` | float |  | stat.error | Renormalised unit weight error |
| `source_id` | long |  | meta.id;meta.main | Source Identifier |

## gaiadr4.commanded_scan_law

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `jd_time` | double | d | time.epoch | Time [Julian Date in TCB at Gaia - 2455197.5] |
| `bjd_fov1` | double | d | time.epoch | Time [Julian Date in TCB at barycentre for FOV1 - 2455197.5] |
| `bjd_fov2` | double | d | time.epoch | Time [Julian Date in TCB at barycentre for FOV2 - 2455197.5] |
| `obmt_time` | long | ns | time.epoch | Time at Gaia (OBMT) |
| `scan_angle_fov2` | float | deg | pos.angDistance | Scan position angle of FOV2 |
| `parallax_factor_al_fov2` | float |  | arith.factor;pos.parallax | FOV2 parallax factor AL |
| `scan_angle_fov1` | float | deg | pos.angDistance | Scan position angle of FOV1 |
| `dec_fov2` | float | deg | pos.eq.dec | Declination of FOV2 centre |
| `parallax_factor_ac_fov1` | float |  | arith.factor;pos.parallax | FOV1 parallax factor AC |
| `heal_pix_fov1` | int |  | pos.healpix | FOV1 HEALPix level 12 |
| `ra_fov1` | float | deg | pos.eq.ra | Right Ascension of FOV1 centre |
| `parallax_factor_ac_fov2` | float |  | arith.factor;pos.parallax | FOV2 parallax factor AC |
| `dec_fov1` | float | deg | pos.eq.dec | Declination of FOV1 centre |
| `heal_pix_fov2` | int |  | pos.healpix | FOV2 HEALPix level 12 |
| `parallax_factor_al_fov1` | float |  | arith.factor;pos.parallax | FOV1 parallax factor AL |
| `ra_fov2` | float | deg | pos.eq.ra | Right ascension of FOV2 centre |
| `solution_id` | long |  | meta.version | Solution Identifier |

## gaiadr4.crowded_field_coverage_map

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `region_name` | char |  | meta.id;obs.field | Crowded field region |
| `n_scans` | short |  | meta.number | Number of scans |
| `healpix_level` | short |  | pos.healpix | HEALPix level |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `healpix_id` | int |  | pos.healpix | HEALPix index |

## gaiadr4.crowded_field_image_summary

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `region_name` | char |  | meta.id;obs.field | Crowded field region |
| `image_boundaries_dec` | float | deg | pos.eq.dec | Declination of image polygon corners |
| `image_boundaries_ra` | float | deg | pos.eq.ra | Right ascension of image polygon corners |
| `gain` | float | adu.'electron'**-1 | instr.setup | CCD Gain |
| `image_width` | int |  | meta.number | Width of image in samples |
| `image_id` | long |  | meta.id;meta.main | Unique crowded field image identifier |
| `image_centre_dec` | float | deg | pos.eq.dec | Declination of image centre |
| `image_centre_ra` | float | deg | pos.eq.ra | Right ascension of image centre |
| `ccd_row` | short |  | instr.tel;instr.det | CCD Row |
| `image_length` | int |  | meta.number | Length of image in samples |
| `fov` | short |  | instr.tel;instr.fov | Field of view |
| `image_end_time` | double | d | time.end | Time of image acquisition end |
| `image_start_time` | double | d | time.start | Time of image acquisition start |
| `scan_angle` | float | deg | pos.posAng | Mean scan angle over the image |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `tdn` | float | 'electron' | instr.det.noise | Total detection noise |

## gaiadr4.crowded_field_source

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `designation` | char |  | meta.id;meta.main | Unique source designation (unique across all Data Releases) |
| `region_name` | char |  | meta.id;obs.field | Crowded field region |
| `ref_epoch` | double | yr | meta.ref;time.epoch | Reference epoch |
| `l` | double | deg | pos.galactic.lon | Galactic longitude |
| `b` | double | deg | pos.galactic.lat | Galactic latitude |
| `pmra` | double | mas.yr**-1 | pos.pm;pos.eq.ra | Proper motion in right ascension direction |
| `pmdec` | double | mas.yr**-1 | pos.pm;pos.eq.dec | Proper motion in declination direction |
| `ra_error` | float | mas | stat.error;pos.eq.ra | Standard error of right ascension |
| `dec_error` | float | mas | stat.error;pos.eq.dec | Standard error of declination |
| `ecl_lat` | double | deg | pos.ecliptic.lat | Ecliptic latitude |
| `ecl_lon` | double | deg | pos.ecliptic.lon | Ecliptic longitude |
| `pmdec_error` | float | mas.yr**-1 | stat.error;pos.pm;pos.eq.dec | Standard error of proper motion in declination direction |
| `pmra_error` | float | mas.yr**-1 | stat.error;pos.pm;pos.eq.ra | Standard error of proper motion in right ascension direction |
| `dec` | double | deg | pos.eq.dec;meta.main | Declination |
| `ra` | double | deg | pos.eq.ra;meta.main | Right ascension |
| `ipd_gof_harmonic_amplitude` | float |  | stat.value | Amplitude of the IPD GoF versus position angle of scan |
| `pseudocolour_error` | float | um**-1 | stat.error;em.wavenumber | Standard error of the pseudocolour of the source |
| `is_spurious` | boolean |  | meta.code.status | Flag indicating whether the source is considered spurious |
| `scan_direction_strength_k1` | float |  | stat.value | Degree of concentration of scan directions across the source |
| `astrometric_n_good_obs_al` | short |  | meta.number | Number of good observations in the along-scan (AL) direction |
| `scan_direction_mean_k1` | float | deg | pos.posAng;stat.mean | Mean position angle of scan directions across the source |
| `phot_g_flux_third_quartile` | float | 'electron'.s**-1 | stat.value;phot.flux;em.opt | Third quartile of the flux distribution |
| `astrometric_params` | short |  | meta.code.class | Bitwise code describing which astrometric parameters are provided |
| `astrometric_n_obs_al` | short |  | meta.number | Total number of observations in the along-scan (AL) direction |
| `astrometric_gof_al` | float |  | stat.fit.goodness | Goodness of fit statistic of model wrt along-scan observations |
| `dec_parallax_corr` | float |  | stat.correlation | Correlation between declination and parallax |
| `scan_direction_strength_k3` | float |  | stat.value | Degree of concentration of scan directions across the source |
| `phot_proc_mode` | short |  | meta.code | Photometry processing mode |
| `parallax_pseudocolour_corr` | float |  | stat.correlation;em.wavenumber;pos.parallax | Correlation between parallax and pseudocolour |
| `scan_direction_mean_k4` | float | deg | pos.posAng;stat.mean | Mean position angle of scan directions across the source |
| `ra_pmdec_corr` | float |  | stat.correlation | Correlation between right ascension and proper motion in declination |
| `phot_g_flux_skewness` | float |  | phot.flux;stat.param | Measure of the skewness of the flux distribution |
| `phot_g_n_obs` | short |  | meta.number | Number of observations contributing to G photometry |
| `has_epoch_photometry` | boolean |  | meta.code.status | Flag indicating the availability of epoch photometry for this source |
| `phot_g_flux_max` | float | 'electron'.s**-1 | stat.value;phot.flux;em.opt | Maximum flux value |
| `phot_g_flux_first_quartile` | float | 'electron'.s**-1 | stat.value;phot.flux;em.opt | First quartile of the flux distribution |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `astrometric_matched_transits` | short |  | meta.number | Matched FOV transits used in the AGIS solution |
| `scan_direction_mean_k2` | float | deg | pos.posAng;stat.mean | Mean position angle of scan directions across the source |
| `astrometric_n_obs_ac` | short |  | meta.number | Total number of observations in the across-scan (AC) direction |
| `dec_pmra_corr` | float |  | stat.correlation | Correlation between declination and proper motion in right ascension |
| `phot_g_flux_kurtosis` | float |  | phot.flux;stat.param | Measure of the kurtosis of the flux distribution |
| `matched_transits` | short |  | meta.number | The number of transits matched to this source |
| `astrometric_sigma5d_max` | float | mas | stat;pos.errorEllipse | The longest semi-major axis of the 5-d error ellipsoid |
| `phot_g_mean_flux` | double | 'electron'.s**-1 | phot.flux;em.opt | G-band mean flux |
| `pmra_pseudocolour_corr` | float |  | stat.correlation;em.wavenumber;pos.pm;pos.eq.ra | Correlation between proper motion in right asension and pseudocolour |
| `pmra_pmdec_corr` | float |  | stat.correlation | Correlation between proper motion in RA and proper motion in Dec |
| `phot_g_flux_min` | float | 'electron'.s**-1 | stat.value;phot.flux;em.opt | Minimum flux value |
| `phot_g_mean_flux_over_error` | float |  | stat.snr;phot.flux;em.opt | G-band mean flux divided by its error |
| `parallax_pmdec_corr` | float |  | stat.correlation | Correlation between parallax and proper motion in declination |
| `astrometric_chi2_al` | float |  | stat.fit.chi2 | AL chi-square value |
| `astrometric_duplicate_source_id` | long |  | meta.id | Duplicate source identifier |
| `astrometric_excess_noise` | float | mas | stat.value | Excess noise of the source |
| `astrometric_primary_flag` | boolean |  | meta.code | Primary or secondary |
| `astro_pipeline` | short |  | meta.code.status | Pipeline module that provided the astrometry for this source |
| `dec_pmdec_corr` | float |  | stat.correlation | Correlation between declination and proper motion in declination |
| `dec_pseudocolour_corr` | float |  | stat.correlation;em.wavenumber;pos.eq.dec | Correlation between declination and pseudocolour |
| `has_epoch_astrometry` | boolean |  | meta.code.status | Flag indicating the availability of epoch astrometry for this source |
| `ipd_gof_harmonic_phase` | float | deg | pos.posAng;stat.value | Phase of the IPD GoF versus position angle of scan |
| `nu_eff_used_in_astrometry` | float | um**-1 | em.wavenumber;em.opt | Effective wavenumber of the source used in the astrometric solution |
| `parallax_over_error` | float |  | stat.snr;pos.parallax.trig | Parallax divided by its standard error |
| `parallax_pmra_corr` | float |  | stat.correlation | Correlation between parallax and proper motion in right ascension |
| `phot_g_flux_mad` | float | 'electron'.s**-1 | stat.value;phot.flux;em.opt | MAD of the flux distribution |
| `phot_g_flux_median` | float | 'electron'.s**-1 | phot.flux;stat.median | Median flux |
| `phot_g_flux_uwv` | double |  | stat.variance;phot.flux;em.opt | Unit weight variance of fluxes |
| `phot_g_mean_flux_error` | float | 'electron'.s**-1 | stat.error;phot.flux;em.opt | Error on G-band mean flux |
| `pm` | float | mas.yr**-1 | pos.pm;pos.eq | Total proper motion |
| `pmdec_pseudocolour_corr` | float |  | stat.correlation;em.wavenumber;pos.pm;pos.eq.dec | Correlation between proper motion in declination and pseudocolour |
| `pseudocolour` | float | um**-1 | em.wavenumber | Astrometrically estimated pseudocolour of the source |
| `ra_dec_corr` | float |  | stat.correlation | Correlation between right ascension and declination |
| `ra_parallax_corr` | float |  | stat.correlation | Correlation between right ascension and parallax |
| `ra_pmra_corr` | float |  | stat.correlation | Correlation between RA and proper motion in RA |
| `ra_pseudocolour_corr` | float |  | stat.correlation;em.wavenumber;pos.eq.ra | Correlation between right ascension and pseudocolour |
| `scan_direction_mean_k3` | float | deg | pos.posAng;stat.mean | Mean position angle of scan directions across the source |
| `scan_direction_strength_k2` | float |  | stat.value | Degree of concentration of scan directions across the source |
| `scan_direction_strength_k4` | float |  | stat.value | Degree of concentration of scan directions across the source |
| `visibility_periods_used` | short |  | meta.number | Number of visibility periods used in Astrometric solution |
| `matched` | boolean |  | meta.code.status | Flag indicating whether the source is in the all source match table |
| `n_scans` | short |  | meta.number | Number of scans |
| `parallax` | double | mas | pos.parallax.trig | Parallax |
| `parallax_error` | float | mas | stat.error;pos.parallax.trig | Standard error of parallax |
| `phot_g_mean_mag` | float | mag | phot.mag;em.opt | G-band mean magnitude |
| `source_id` | long |  | meta.id | Unique source identifier (unique within a particular Data Release) |

## gaiadr4.crowded_field_source_environment_match

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `winner` | char |  | meta.note | Match winner |
| `rule` | char |  | meta.note | Rule applied to the astrometric solution selection for this source |
| `astrometric_error_ratio` | float |  | stat.error;arith.ratio | Ratio between the combined astrometric errors |
| `both_in_gaia_source` | boolean |  | meta.code.status | Are both source identifiers in Gaia source? |
| `separation` | float | mas | pos.angDistance | Distance between sources |
| `cf_source_id` | long |  | meta.id.cross | Unique source identifier for crowded field analysis |
| `sea_source_id` | long |  | meta.id;meta.main | Unique source identifier for Gaia Source Environment (SEA) |

## gaiadr4.dr3_neighbourhood

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `source_id` | long |  | meta.id.cross;meta.main | Source identifier in Gaia DR4 |
| `dr3_source_id` | long |  | meta.id.cross | Source identifier in Gaia E/DR3 |
| `magnitude_difference` | float | mag | phot.mag;arith.diff | G band magnitude difference between the sources |
| `angular_distance` | float | mas | pos.angDistance | Angular distance between the two sources |
| `proper_motion_propagation` | boolean |  | meta.code.status | Have DR4 coordinates been proper motion corrected? |
| `probable_match` | boolean |  | meta.code.status | Are both sources probably associated with the same astronomical object? |

## gaiadr4.frame_rotator_source

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `source_id` | long |  | meta.id.cross | Gaia source identifier |
| `considered_for_reference_frame_spin` | boolean |  | meta.code | Considered for the reference frame spin |
| `used_for_reference_frame_spin` | boolean |  | meta.code | Used for the reference frame spin |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `considered_for_reference_frame_orientation` | boolean |  | meta.code | Considered for the reference frame orientation |
| `used_for_reference_frame_orientation` | boolean |  | meta.code | Used for the reference frame orientation |

## gaiadr4.gaia_crf4

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `source_id` | long |  | meta.id;meta.main | Unique source identifier |
| `in_crf3` | boolean |  | meta.code.status | Whether the source was part of Gaia-CRF3 |
| `source_id_dr3` | long |  | meta.id.cross | The DR3 source identifier of the source if known |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `found_in_catalogue` | long |  | meta.id.assoc | A bit map of the catalogue where this source was found |
| `source_category` | short |  | meta.code.class | Category of the source |
| `in_crf4` | boolean |  | meta.code.status | Indicates whether the source is accepted for Gaia CRF4 |
| `in_dr3_astrometric_selection` | boolean |  | meta.code.status | Whether the source was part of the astrometric selection of Gaia DR3 |

## gaiadr4.gaia_crf4_external_names

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `source_name_in_catalogue` | char |  | meta.code.qual | Name of the source in the catalogue corresponding to the catalogue identifier |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `source_id` | long |  | meta.id;meta.main | Unique source identifier |
| `catalogue_id` | short |  | meta.id.assoc | Identifier of the catalogue where the source was found |

## gaiadr4.gaia_exoplanet_candidates

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `source_id` | long |  | meta.id;meta.main | Gaia DR4 source Identifier |
| `gaia_confirmed_id` | char |  | meta.id | Gaia confirmed ID |
| `comments` | char |  | meta.note | Additional information on the source |
| `gaia_candidate_id` | char |  | meta.id | Gaia candidate ID |
| `known_system` | char |  | meta.id.assoc | Common name of known exoplanet host |
| `origin` | char |  | meta.record | Candidate selection criteria |
| `solution_type` | char |  | meta.note | Orbital solution type |

## gaiadr4.gaia_gap

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `processing_module` | char |  | meta.note;meta.software | The pipeline to which the gap is applicable |
| `reason` | char |  | meta.note | The reason why this time interval was excluded |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `gate` | short |  | instr.tel;obs.exposure | Gate configuration affected by the gap |
| `fov` | short |  | instr.tel;instr.fov | Field of view affected by the gap |
| `end_time` | long | ns | time.end | End OBMT of the interval |
| `start_time` | long | ns | time.start | Start OBMT of the interval |
| `strip` | short |  | instr.tel;instr.det | Strip affected by the gap |
| `ccd_row` | short |  | instr.tel;instr.det | CCD Row in which the FOV observation occurred |
| `window_class` | short |  | obs.param | Window class affected by the gap |

## gaiadr4.gaia_source

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `ra` | double | deg | pos.eq.ra;meta.main | Right ascension |
| `healpix_id` | char |  | pos.healpix | Level 12 HEALPix identification string |
| `vbroad_origin` | char |  | meta.code | Flag indicating which module provided the vbroad for this source |
| `radial_velocity_origin` | char |  | meta.code | Flag indicating which module provided the radial velocity |
| `phot_variable_best_class` | char |  | meta.code.class | Photometric best variability class |
| `designation` | char |  | meta.id;meta.main | Unique source designation (unique across all Data Releases) |
| `g_photometry_origin` | char |  | meta.code | Flag indicating which module provided the G photometry |
| `astrometry_origin` | char |  | meta.code | Flag indicating which module provided the astrometry for this source |
| `ap_origin` | char |  | meta.code.status | Origin of effective temperature, surface gravity, and metallicity |
| `colour_origin` | char |  | meta.code | Flag indicating which module provided the XP photometry |
| `extinction_origin` | char |  | meta.code.status | Origin of extinction in G band and reddening |
| `phot_variable_flag` | char |  | meta.code;src.var | Photometric variability flag |
| `ref_epoch` | double | yr | meta.ref;time.epoch | Reference epoch |
| `ecl_lat` | double | deg | pos.ecliptic.lat | Ecliptic latitude |
| `pmra_error` | float | mas.yr**-1 | stat.error;pos.pm;pos.eq.ra | Standard error of proper motion in right ascension direction |
| `l` | double | deg | pos.galactic.lon | Galactic longitude |
| `dec_error` | float | mas | stat.error;pos.eq.dec | Standard error of declination |
| `grvs_mag_error` | float | mag | stat.error;phot.mag;em.opt.I | Grvs magnitude uncertainty |
| `vbroad_error` | float | km.s**-1 | stat.error;spect.line.broad;em.opt.I | Uncertainty on the spectral line broadening |
| `b` | double | deg | pos.galactic.lat | Galactic latitude |
| `ecl_lon` | double | deg | pos.ecliptic.lon | Ecliptic longitude |
| `grvs_mag` | float | mag | phot.mag;em.opt.I | Integrated Grvs magnitude |
| `pmdec` | double | mas.yr**-1 | pos.pm;pos.eq.dec | Proper motion in declination direction |
| `pmdec_error` | float | mas.yr**-1 | stat.error;pos.pm;pos.eq.dec | Standard error of proper motion in declination direction |
| `pmra` | double | mas.yr**-1 | pos.pm;pos.eq.ra | Proper motion in right ascension direction |
| `ra_error` | float | mas | stat.error;pos.eq.ra | Standard error of right ascension |
| `rv_used_in_astrometry` | float | km.s**-1 | spect.dopplerVeloc.opt;em.opt.I | Assumed radial velocity used in the astrometric solution |
| `vbroad` | float | km.s**-1 | spect.line.broad;em.opt.I | Spectral line broadening parameter |
| `dec` | double | deg | pos.eq.dec;meta.main | Declination |
| `radial_velocity` | float | km.s**-1 | spect.dopplerVeloc.opt;em.opt.I | Radial velocity |
| `radial_velocity_error` | float | km.s**-1 | stat.error;spect.dopplerVeloc.opt;em.opt.I | Radial velocity error |
| `bp_rp` | float | mag | phot.color;em.opt.B;em.opt.R | BP - RP colour |
| `astrometric_chi2_al` | float |  | stat.fit.chi2 | AL chi-square value |
| `astrometric_excess_noise` | float | mas | stat.value | Rescaled Excess noise of the source |
| `phot_g_mean_flux_error` | float | 'electron'.s**-1 | stat.error;phot.flux;em.opt | Error on G-band mean flux |
| `astrometric_matched_transits` | short |  | meta.number | Matched FOV transits used in the AGIS solution |
| `rvs_spec_sig_to_noise` | float |  | stat.snr | Signal to noise ratio in the mean RVS spectrum |
| `dec_pmra_corr` | float |  | stat.correlation | Correlation between declination and proper motion in right ascension |
| `nu_eff_used_in_astrometry` | float | um**-1 | em.wavenumber;em.opt | Effective wavenumber of the source used in the astrometric solution |
| `vbroad_nb_transits` | short |  | meta.number | Number of transits used to compute vbroad |
| `phot_bp_n_obs` | short |  | meta.number | Number of observations contributing to BP photometry |
| `phot_rp_mean_mag` | float | mag | phot.mag;em.opt.R | Integrated RP mean magnitude |
| `rv_single_outlier_probability` | float |  | stat.probability | Probability for radial velocity to be an outlier |
| `dec_parallax_corr` | float |  | stat.correlation | Correlation between declination and parallax |
| `healpix29` | long |  | pos.healpix | Level 29 HEALPix index for HATS |
| `winning_source_id_astro` | long |  | meta.id | Identifier of the source that provided the astrometry |
| `pmra_pseudocolour_corr` | float |  | stat.correlation;em.wavenumber;pos.pm;pos.eq.ra | Correlation between proper motion in right asension and pseudocolour |
| `phot_rp_mean_flux` | double | 'electron'.s**-1 | phot.flux;em.opt.R | Integrated RP mean flux |
| `astrometric_primary_flag` | boolean |  | meta.code | Primary or secondary |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `rv_expected_sig_to_noise` | float |  | stat.snr | Expected signal to noise in the spectrum used for radial velocity |
| `phot_bp_mean_flux_over_error` | float |  | stat.snr;phot.flux;em.opt.B | Integrated BP mean flux divided by its error |
| `parallax_pmra_corr` | float |  | stat.correlation | Correlation between parallax and proper motion in right ascension |
| `grvs_mag_nb_transits` | short |  | meta.number | Number of transits used to compute Grvs |
| `external_apparent_grvs` | float | mag | phot.mag;em.opt | Apparent Grvs obtained from non-RVS data |
| `random_index` | long |  | meta.code | Random index for use when selecting subsets |
| `phot_g_mean_flux` | double | 'electron'.s**-1 | phot.flux;em.opt | G-band mean flux |
| `astrometric_n_obs_al` | short |  | meta.number | Total number of observations in the along-scan (AL) direction |
| `ra_pmra_corr` | float |  | stat.correlation | Correlation between RA and proper motion in RA |
| `pseudocolour_error` | float | um**-1 | stat.error;em.wavenumber | Standard error of the pseudocolour of the source |
| `pmdec_pseudocolour_corr` | float |  | stat.correlation;em.wavenumber;pos.pm;pos.eq.dec | Correlation between proper motion in declination and pseudocolour |
| `fraction_double_lined` | float |  | stat.value | Ratio of occurrences of multiple components in radial velocity |
| `astrometric_n_obs_ac` | short |  | meta.number | Total number of observations in the across-scan (AC) direction |
| `phot_g_mean_flux_over_error` | float |  | stat.snr;phot.flux;em.opt | G-band mean flux divided by its error |
| `parallax_pmdec_corr` | float |  | stat.correlation | Correlation between parallax and proper motion in declination |
| `pm` | float | mas.yr**-1 | pos.pm;pos.eq | Total proper motion |
| `phot_bp_mean_mag` | float | mag | phot.mag;em.opt.B | Integrated BP mean magnitude |
| `ra_parallax_corr` | float |  | stat.correlation | Correlation between right ascension and parallax |
| `phot_rp_mean_flux_over_error` | float |  | stat.snr;phot.flux;em.opt.R | Integrated RP mean flux divided by its error |
| `dec_pmdec_corr` | float |  | stat.correlation | Correlation between declination and proper motion in declination |
| `phot_g_n_obs` | short |  | meta.number | Number of observations contributing to G photometry |
| `ipd_gof_harmonic_phase` | float | deg | pos.posAng;stat.value | Phase of the IPD GoF versus position angle of scan |
| `ag` | float | mag | phys.absorption;em.opt | Extinction in G band |
| `rv_nb_transits` | short |  | meta.number | Number of transits used to compute the radial velocity |
| `source_id` | long |  | meta.id | Unique source identifier (unique within a particular Data Release) |
| `phot_variable_score` | float |  | meta.code.status | Photometric variability score between 0 and 1 |
| `astrometric_gof_al` | float |  | stat.fit.goodness | Goodness of fit statistic of model wrt along-scan observations |
| `astrometric_n_good_obs_al` | short |  | meta.number | Number of good observations in the along-scan (AL) direction |
| `astrometric_params` | short |  | meta.code.class | Bitwise code describing which astrometric parameters are provided |
| `astrometric_sigma5d_max` | float | mas | stat;pos.errorEllipse | The longest semi-major axis of the 5-d error ellipsoid |
| `blended` | short |  | meta.code.status | Source update flag indicating use of blended transits |
| `dec_pseudocolour_corr` | float |  | stat.correlation;em.wavenumber;pos.eq.dec | Correlation between declination and pseudocolour |
| `external_apparent_grvs_origin` | short |  | meta.code.class | Origin of external apparent Grvs |
| `fraction_emission_lines` | float |  | stat.value | ratio of occurrences of emission lines |
| `grvs_mag_invalid_reason` | short |  | meta.code.status | The reason why Grvs magnitude is set as invalid |
| `has_systemic_rv` | boolean |  | meta.code.status | Indicates whether the source has a systemic radial velocity |
| `ipd_frac_high_gof` | short |  | stat.value | Percent of successful-IPD windows with only one peak but high GoF |
| `ipd_frac_multi_peak` | short |  | stat.value | Percent of successful-IPD windows with more than one peak |
| `ipd_frac_odd_win` | short |  | stat.value | Percent of transits with truncated windows or multiple gate |
| `ipd_gof_harmonic_amplitude` | float |  | stat.value | Amplitude of the IPD GoF versus position angle of scan |
| `parallax_over_error` | float |  | stat.snr;pos.parallax.trig | Parallax divided by its standard error |
| `parallax_pseudocolour_corr` | float |  | stat.correlation;em.wavenumber;pos.parallax | Correlation between parallax and pseudocolour |
| `phot_bp_mean_flux` | double | 'electron'.s**-1 | phot.flux;em.opt.B | Integrated BP mean flux |
| `phot_bp_mean_flux_error` | float | 'electron'.s**-1 | stat.error;phot.flux;em.opt.B | Error on the integrated BP mean flux |
| `phot_proc_flag` | short |  | meta.code.status | Source-level processing information for photometry |
| `phot_rp_mean_flux_error` | float | 'electron'.s**-1 | stat.error;phot.flux;em.opt.R | Error on the integrated RP mean flux |
| `phot_rp_n_obs` | short |  | meta.number | Number of observations contributing to RP photometry |
| `pmra_pmdec_corr` | float |  | stat.correlation | Correlation between proper motion in RA and proper motion in Dec |
| `pseudocolour` | float | um**-1 | em.wavenumber | Astrometrically estimated pseudocolour of the source |
| `ra_dec_corr` | float |  | stat.correlation | Correlation between right ascension and declination |
| `ra_pmdec_corr` | float |  | stat.correlation | Correlation between right ascension and proper motion in declination |
| `ra_pseudocolour_corr` | float |  | stat.correlation;em.wavenumber;pos.eq.ra | Correlation between right ascension and pseudocolour |
| `rv_assumed_sb2` | boolean |  | meta.code.status | the star is assumed to be an SB2 |
| `rv_invalid_reason` | long |  | meta.code.qual | The reason why the radial velocity is set as invalid |
| `rv_renormalised_gof` | float |  | stat.fit.goodness | Radial velocity renormalised goodness of fit |
| `vbroad_invalid_reason` | short |  | meta.code.qual | The reason why vbroad is set as invalid |
| `visibility_periods_used` | short |  | meta.number | Number of visibility periods used in Astrometric solution |
| `winning_source_id_phot` | long |  | meta.id | Identifier of the source that provided the G-band photometry |
| `classprob_dsc_combmod_galaxy` | float |  | stat.probability | Probability from DSC-Combmod of being a galaxy |
| `classprob_dsc_combmod_quasar` | float |  | stat.probability | Probability from DSC-Combmod of being a quasar |
| `classprob_dsc_combmod_star` | float |  | stat.probability | Probability from DSC-Combmod of being a single star |
| `distance_gspphot` | float | pc | pos.distance | Distance from GSP-Phot Aeneas best library using BP/RP spectra |
| `ebpminrp` | float | mag | phot.color.excess;em.opt | Reddening in BP minus RP colour |
| `logg` | float | log(cm.s**-2) | phys.gravity | Stellar surface gravity |
| `mh` | float | 'dex' | phys.abund.Z | Stellar metallicity |
| `parallax` | double | mas | pos.parallax.trig | Parallax |
| `parallax_error` | float | mas | stat.error;pos.parallax.trig | Standard error of parallax |
| `phot_g_mean_mag` | float | mag | phot.mag;em.opt | G-band mean magnitude |
| `ruwe` | float |  | stat.error | Renormalised unit weight error |
| `teff` | float | K | phys.temperature.effective | Stellar effective temperature |
| `tentative_parallax_bias` | double | mas | stat.error.sys;pos.parallax.trig | Parallax bias correction |
| `unreliable_astrometry` | boolean |  | meta.code.status | Unreliable AGIS astrometry |
| `unreliable_g_photometry` | boolean |  | meta.code.status | Unreliable G-band mean flux |

## gaiadr4.gaia_source_environment

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `designation` | char |  | meta.id;meta.main | Unique source designation (unique across all Data Releases) |
| `ra_error` | float | mas | stat.error;pos.eq.ra | Standard error of right ascension |
| `b` | double | deg | pos.galactic.lat | Galactic latitude |
| `pmra_error` | float | mas.yr**-1 | stat.error;pos.pm;pos.eq.ra | Standard error of proper motion in right ascension direction |
| `ecl_lat` | double | deg | pos.ecliptic.lat | Ecliptic latitude |
| `pmdec_error` | float | mas.yr**-1 | stat.error;pos.pm;pos.eq.dec | Standard error of proper motion in declination direction |
| `dec_error` | float | mas | stat.error;pos.eq.dec | Standard error of declination |
| `ecl_lon` | double | deg | pos.ecliptic.lon | Ecliptic longitude |
| `l` | double | deg | pos.galactic.lon | Galactic longitude |
| `pmdec` | double | mas.yr**-1 | pos.pm;pos.eq.dec | Proper motion in declination direction |
| `pmra` | double | mas.yr**-1 | pos.pm;pos.eq.ra | Proper motion in right ascension direction |
| `ref_epoch` | double | yr | meta.ref;time.epoch | Reference epoch |
| `dec` | double | deg | pos.eq.dec;meta.main | Declination |
| `ra` | double | deg | pos.eq.ra;meta.main | Right ascension |
| `astrometric_chi2` | float |  | stat.fit.chi2 | Astrometric chi-square value |
| `parent_env_flag` | short |  | meta.code | Flag indicating the nature of the parent source environment |
| `parent_source_id` | long |  | meta.id.parent | Identifier of the source analysed by SEAPipe |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `pm` | float | mas.yr**-1 | pos.pm;pos.eq | Total proper motion |
| `astrometric_dof` | int |  | stat.fit.dof | Astrometric solution degrees of freedom |
| `astrometric_n_obs` | short |  | meta.number | Total number of observations usable for astrometry |
| `matched_to_parent` | short |  | meta.code | Field used to indicate if SCON considers this component to represent the AGIS parent source |
| `parallax_over_error` | float |  | stat.snr;pos.parallax.trig | Parallax divided by its standard error |
| `astrometric_duplicate_source_id` | long |  | meta.id | Duplicate source identifier |
| `astrometry_origin` | short |  | meta.code | Flag indicating which module provided the astrometry for this source |
| `healpix29` | long |  | pos.healpix | Level 29 HEALPix index for HATS |
| `matched` | boolean |  | meta.code.status | Flag indicating whether the source is in the all source match table |
| `phot_g_n_obs` | short |  | meta.number | Number of observations contributing to G photometry |
| `distance_to_parent_source` | float | mas | pos.angDistance | Distance to the AGIS position of the parent source |
| `parallax` | double | mas | pos.parallax.trig | Parallax |
| `parallax_error` | float | mas | stat.error;pos.parallax.trig | Standard error of parallax |
| `phot_g_mean_mag` | float | mag | phot.mag;em.opt | G-band mean magnitude |
| `source_id` | long |  | meta.id | Unique source identifier (unique within a particular Data Release) |

## gaiadr4.gaia_source_simulation

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `ra` | double | deg | pos.eq.ra | Right Ascension |
| `dec` | double | deg | pos.eq.dec | Declination |
| `ra_error` | float | mas | stat.error;pos.eq.ra | Right Ascension error |
| `phot_rvs_mean_flux_error` | float | 'electron'.s**-1 | stat.error;phot.flux;em.opt.I | Mean RVS flux error |
| `random_index` | long |  | meta.code | Random index |
| `dec_error` | float | mas | stat.error;pos.eq.dec | Declination error |
| `phot_g_mean_flux` | float | 'electron'.s**-1 | phot.flux;em.opt | Mean G flux |
| `pmdec_error` | float | mas.yr**-1 | stat.error;pos.pm | Error in dec. proper motion |
| `phot_rp_mean_mag` | float | mag | phot.mag;em.opt.R | Mean RP magnitude |
| `phot_rp_mean_flux` | float | 'electron'.s**-1 | phot.flux;em.opt.R | Mean RP flux |
| `phot_g_mean_flux_error` | float | 'electron'.s**-1 | stat.error;phot.flux;em.opt | Mean G flux error |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `parallax` | float | mas | pos.parallax.trig | Parallax |
| `phot_bp_mean_flux_error` | float | 'electron'.s**-1 | stat.error;phot.flux;em.opt.B | Mean BP flux error |
| `n_outliers_al` | int |  | meta.number | Number of outliers AL observations |
| `phot_bp_mean_mag` | float | mag | phot.mag;em.opt.B | Mean BP magnitude |
| `logg` | float | log(cm.s**-2) | phys.gravity | Surface gravity |
| `pmra` | float | mas.yr**-1 | pos.pm;pos.eq.ra | Proper motion in RA |
| `a0` | float | mag | phys.absorption;em.opt.V | Extinction at 550 nm |
| `pmdec` | float | mas.yr**-1 | pos.pm;pos.eq.dec | Proper motion in dec |
| `feh` | float | 'dex' | phys.abund.Fe | Iron abundance |
| `phot_rvs_mean_mag` | float | mag | phot.mag;em.opt.I | Mean RVS magnitude |
| `source_id` | long |  | meta.id;meta.main | Long Identifier |
| `n_obs_al` | int |  | meta.number | Number of AL observations |
| `parallax_error` | float | mas | stat.error;pos.parallax.trig | Parallax error |
| `phot_bp_mean_flux` | float | 'electron'.s**-1 | phot.flux;em.opt.B | Mean BP flux |
| `phot_g_mean_mag` | float | mag | phot.mag;em.opt | Mean G magnitude |
| `phot_rp_mean_flux_error` | float | 'electron'.s**-1 | stat.error;phot.flux;em.opt.R | Mean RP flux error |
| `phot_rvs_mean_flux` | float | 'electron'.s**-1 | phot.flux;em.opt.I | Mean RVS flux |
| `pmra_error` | float | mas.yr**-1 | stat.error;pos.pm | Error in RA proper motion |
| `radial_velocity` | float | km.s**-1 | spect.dopplerVeloc.opt;em.opt.I | Radial velocity |
| `radial_velocity_error` | float | km.s**-1 | stat.error;spect.dopplerVeloc.opt | Radial velocity error |
| `teff` | float | K | phys.temperature.effective | Effective temperature |

## gaiadr4.galaxy_candidates

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `classlabel_dsc_spec` | char |  | meta.code.class | Class assigned by DSC based on the probability from its Specmod classifier |
| `classlabel_dsc_alpha` | char |  | meta.code.class | Class assigned by DSC based on the probability from its CombmodAlpha classifier |
| `flags_dsc` | char |  | meta.code.status | Flag reporting the DSC processing status per source |
| `classlabel_oa` | char |  | meta.code.class | Class assigned by OA in the neuron that represents the source |
| `classlabel_dsc_supp` | char |  | meta.code.class | Class assigned by DSC based on the probability from its CombmodSupp classifier |
| `classlabel_dsc` | char |  | meta.code.class | Class assigned by DSC based on the probability from its Combmod classifier |
| `vari_best_class_name` | char |  | meta.code.class | Name of photometric variability best class as listed in Gaia source |
| `classlabel_dsc_allos` | char |  | meta.code.class | Class assigned by DSC based on the probability from its Allosmod classifier |
| `classlabel_dsc_joint` | char |  | meta.code.class | Class assigned by DSC based on the probability from its Specmod and Allosmod classifiers |
| `classlabel_dsc_spec_supp` | char |  | meta.code.class | Class assigned by DSC based on the probability from its SpecmodSupp classifier |
| `classlabel_uca` | char |  | meta.code.class | Class assigned by UCA in the neuron that represents the source |
| `n_sersic_error` | float |  | stat.error | Error on the fitted Sérsic Index for Sérsic Profile |
| `radius_bulge_combined_error` | double | mas | stat.error;phys.angSize | Error on the fitted effective radius of the bulge for the combined (bulge+disc) Profile |
| `posangle_sersic_error` | double | deg | stat.error;pos.posAng | Error on the fitted position angle of the source for the Sérsic Profile |
| `posangle_combined_error` | double | deg | stat.error;pos.posAng | Error on the fitted position angle of the source for the combined (bulge+disc) Profile |
| `intensity_de_vaucouleurs` | double | 'electron'.s**-1.pixel**-1 | phot.flux;em.opt | Fitted intensity of the source for the de Vaucouleurs Profile |
| `ellipticity_sersic_error` | double |  | stat.error;src.ellipticity | Error on the fitted ellipticity of the source for the Sérsic Profile |
| `radius_de_vaucouleurs_error` | double | mas | stat.error;phys.angSize | Error on the fitted effective radius of the source for the de Vaucouleurs Profile |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `flags_sersic` | short |  | meta.code.qual | Flag indicative of processing or scientific quality for the morphological parameters fitting for the Sérsic Profile |
| `redshift_ugc_upper` | float |  | stat.value;src.redshift | Redshift prediction upper limit from UGC |
| `l2_de_vaucouleurs` | double |  | stat.fit.param | L2 norm for the de Vaucouleurs Profile |
| `n_transits_sm` | int |  | meta.number | Number of SM transits used for the morphological analysis |
| `ellipticity_sersic` | double |  | src.ellipticity | Fitted ellipticity of source for the Sérsic Profile |
| `ellipticity_de_vaucouleurs` | double |  | src.ellipticity | Fitted ellipticity of source for the de Vaucouleurs Profile |
| `radius_disc_combined_error` | double | mas | stat.error;phys.angSize | Error on the fitted effective radius of the disc for the combined (bulge+disc) Profile |
| `intensity_de_vaucouleurs_error` | double | 'electron'.s**-1.pixel**-1 | stat.error;phot.flux;em.opt | Error on the fitted intensity of the bulge for the de Vaucouleurs Profile |
| `redshift_ugc` | float |  | src.redshift | Redshift from UGC |
| `angular_coverage_af` | float |  | instr.tel;instr.fov | Angular coverage of AF transits used for the morphological analysis |
| `radius_sersic_error` | double | mas | stat.error;phys.angSize | Error on the fitted effective radius of the source for the Sérsic Profile |
| `l2_sersic` | double |  | stat.fit.param | L2 norm for the Sérsic Profile |
| `intensity_sersic_error` | double | 'electron'.s**-1.pixel**-1 | stat.error;phot.flux;em.opt | Error on the fitted intensity of the source at effective radius radiusSersic |
| `posangle_de_vaucouleurs_error` | double | deg | stat.error;pos.posAng | Error on the fitted position angle of the source for the de Vaucouleurs Profile |
| `intensity_sersic` | double | 'electron'.s**-1.pixel**-1 | phot.flux;em.opt | Fitted intensity of the source for the Sérsic Profile |
| `ellipticity_combined` | double |  | src.ellipticity | Fitted ellipticity of source for the combined (bulge+disc) Profile |
| `classprob_dsc_combmod_galaxy` | float |  | stat.probability | Probability from DSC-Combmod of being a galaxy (data used: BP/RP spectrum, photometry, astrometry) |
| `angular_coverage_sm` | float |  | instr.tel;instr.fov | Angular coverage of SM transits used for the morphological analysis |
| `classprob_dsc_combmod_quasar` | float |  | stat.probability | Probability from DSC-Combmod of being a quasar (data used: BP/RP spectrum, photometry, astrometry) |
| `ellipticity_combined_error` | double |  | stat.error;src.ellipticity | Error on the fitted ellipticity of the source for the combined (bulge+disc) Profile |
| `ellipticity_de_vaucouleurs_error` | double |  | stat.error;src.ellipticity | Error on the fitted ellipticity of the source for the de Vaucouleurs Profile |
| `flags_combined` | short |  | meta.code.qual | Flag indicative of processing or scientific quality for the morphological parameters fitting for the combined (bulge+disc) Profile |
| `flags_de_vaucouleurs` | short |  | meta.code.qual | Flag indicative of processing or scientific quality for the morphological parameters fitting for the de Vaucouleurs Profile |
| `intensity_bulge_combined` | double | 'electron'.s**-1.pixel**-1 | phot.flux;em.opt | Fitted intensity of the bulge for the combined (bulge+disc) Profile |
| `intensity_bulge_combined_error` | double | 'electron'.s**-1.pixel**-1 | stat.error;phot.flux;em.opt | Error on the fitted intensity of the bulge for the combined (bulge+disc) Profile |
| `intensity_disc_combined` | double | 'electron'.s**-1.pixel**-1 | phot.flux;em.opt | Fitted intensity of the disc for the combined (bulge+disc) Profile |
| `intensity_disc_combined_error` | double | 'electron'.s**-1.pixel**-1 | stat.error;phot.flux;em.opt | Error on the fitted intensity of the disc for the combined (bulge+disc) Profile |
| `l2_combined` | double |  | stat.fit.param | L2 norm for the combined (bulge+disc) Profile |
| `n_sersic` | float |  | src.morph.param | Fitted Sérsic Index for Sérsic Profile |
| `n_transits_af` | int |  | meta.number | Number of AF transits used for the morphological analysis |
| `posangle_combined` | double | deg | pos.posAng | Fitted position angle of the source for the combined (bulge+disc) Profile |
| `posangle_de_vaucouleurs` | double | deg | pos.posAng | Fitted position angle of the source for the de Vaucouleurs Profile |
| `posangle_sersic` | double | deg | pos.posAng | Fitted position angle of the source for the Sérsic Profile |
| `radius_bulge_combined` | double | mas | phys.angSize | Fitted effective radius of the bulge for combined (bulge+disc) Profile |
| `radius_de_vaucouleurs` | double | mas | phys.angSize | Fitted effective radius of the source for de Vaucouleurs Profile |
| `radius_disc_combined` | double | mas | phys.angSize | Fitted effective radius of the disc for combined (bulge+disc) Profile |
| `radius_sersic` | double | mas | phys.angSize | Fitted effective radius of the source for the Sérsic Profile |
| `redshift_ugc_lower` | float |  | stat.value;src.redshift | Redshift prediction lower limit from UGC |
| `source_id` | long |  | meta.id | Unique source identifier (unique within a particular Data Release) |
| `source_selection_flags` | int |  | meta.code.status | Bit indicative of whether the input data from a given module met the source list eligibility criteria for the source of interest |
| `vari_best_class_prob` | float |  | stat.probability | Probability from the variability classification result corresponding to the variability best class, when available |

## gaiadr4.galaxy_morphology_input_list

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `galaxy_probability` | float |  | stat.probability | The probability for the source to be a galaxy |
| `source_id` | long |  | meta.id;meta.main | Unique source identifier (unique within a particular Data Release) |

## gaiadr4.gbms

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `mg_r_med_geo` | float | mag | phot.mag | Absolute magnitude of the source calculated using the median geometric distance |
| `e_min` | float | km**2.s**-2 | phys.energy;stat.min | Minimum energy of the orbit |
| `u_lo` | float | km.s**-1 | phys.veloc;stat.param | Percentile 16 of the Galactocentric cartesian U velocity (kinegeometric posterior) |
| `apocentric_distance` | float | kpc | pos.distance | Galactic orbit apocentric distance |
| `banyan_best_hyp` | char |  | meta.note | Most probable Bayesian hypothesis from Banyan Sigma |
| `r_lo_geo` | float | pc | pos.distance;stat.param | Percentile 16 of the geometric distance posterior distribution |
| `banyan_best_group_prob` | float |  | stat.probability | Probability of the most probable group in Banyan Sigma |
| `mean_angular_momentum` | float | kpc.km.s**-1 | phys.angMomentum | Galactic  orbit mean angular momentum |
| `max_vertical_excursion` | float | kpc | pos.distance | Maximum vertical excursion in Galactic orbit |
| `scan_angle_spurious` | boolean |  | meta.code.status | Flag set for sources potentially affected by scan angle spurious signals |
| `r_med_geo` | float | pc | pos.distance;stat.param | Percentile 50 of the geometric distance posterior distribution |
| `e_max` | float | km**2.s**-2 | phys.energy;stat.max | Maximum energy of the orbit |
| `rvdec_corr_kinegeo` | float |  | stat.correlation | Correlation between distance and Dec velocity in the kinegeometric posterior |
| `from_nss` | boolean |  | meta.code.status | Flag set for sources from NSS tables |
| `r_hi_geo` | float | pc | pos.distance;stat.param | Percentile 84 of the geometric distance posterior distribution |
| `eccentricity` | float |  | src.orbital.eccentricity | Galactic orbit eccentricity |
| `pericentric_distance` | float | kpc | pos.distance | Galactic orbit pericentric distance |
| `radial_velocity` | float | km.s**-1 | spect.dopplerVeloc.opt;em.opt.I | Radial velocity |
| `dr3_source_id` | long |  | meta.id.cross | GDR3 source identifier |
| `abridged` | boolean |  | meta.code.status | Flag for selecting sources in the abridged version of the catalogue |
| `astrometric_quality_index` | float |  | stat.probability | Output of the Random Forest classifier |
| `clean` | boolean |  | meta.code.status | Flag for selecting sources in the clean version of the catalogue |
| `corrected_excess_flux` | float |  | phot.flux;arith.ratio | Corrected excess flux in the BP+RP bands compared to the G band flux |
| `corrected_excess_flux_sigma` | float |  | stat.stdev | Standard deviation of excess fluxes at the G band of the source |
| `dens_wd` | float |  | stat.probability | Probability density of the White Dwarf model at the source location |
| `inconsistent_ap` | boolean |  | meta.code.status | Flag set for sources with effective temperatures and surface gravities out of range |
| `mean_jacobi_energy` | float | km**2.s**-2 | phys.energy | Mean Jacobi energy of the Galactic orbit |
| `nongaia_radial_velocity_origin` | char |  | meta.note | Origin of the radial velocity value (if not from Gaia DR4) |
| `radial_velocity_uncertainty` | float | km.s**-1 | stat.error;spect.dopplerVeloc.opt | Radial velocity uncertainty |
| `r_hi_kinegeo` | float | pc | pos.distance;stat.param | Percentile 84 of the kinegeometric distance posterior distribution |
| `r_lo_kinegeo` | float | pc | pos.distance;stat.param | Percentile 16 of the kinegeometric distance posterior distribution |
| `r_med_kinegeo` | float | pc | pos.distance;stat.param | Percentile 50 of the kinegeometric distance posterior distribution |
| `rvra_corr_kinegeo` | float |  | stat.correlation | Correlation between distance and RA velocity in the kinegeometric posterior |
| `source_id` | long |  | meta.id;meta.main | Unique source identifier (unique within a particular Data Release) |
| `u_hi` | float | km.s**-1 | phys.veloc;stat.param | Percentile 84 of the Galactocentric cartesian U velocity (kinegeometric posterior) |
| `u_med` | float | km.s**-1 | phys.veloc;stat.param | Percentile 50 of the Galactocentric cartesian U velocity (kinegeometric posterior) |
| `vdec_hi_kinegeo` | float | km.s**-1 | pos.pm;pos.eq.dec;stat.param | Percentile 84 of the kinegeometric Dec velocity  posterior distribution |
| `vdec_lo_kinegeo` | float | km.s**-1 | pos.pm;pos.eq.dec;stat.param | Percentile 16 of the kinegeometric Dec velocity  posterior distribution |
| `vdec_med_kinegeo` | float | km.s**-1 | pos.pm;pos.eq.dec;stat.param | Percentile 50 of the kinegeometric Dec velocity  posterior distribution |
| `v_hi` | float | km.s**-1 | phys.veloc;stat.param | Percentile 84 of the Galactocentric cartesian V velocity (kinegeometric posterior) |
| `v_lo` | float | km.s**-1 | phys.veloc;stat.param | Percentile 16 of the Galactocentric cartesian V velocity (kinegeometric posterior) |
| `v_med` | float | km.s**-1 | phys.veloc;stat.param | Percentile 50 of the Galactocentric cartesian V velocity (kinegeometric posterior) |
| `vra_hi_kinegeo` | float | km.s**-1 | pos.pm;pos.eq.ra;stat.param | Percentile 84 of the kinegeometric RA velocity  posterior distribution |
| `vra_lo_kinegeo` | float | km.s**-1 | pos.pm;pos.eq.ra;stat.param | Percentile 16 of the kinegeometric RA velocity  posterior distribution |
| `vra_med_kinegeo` | float | km.s**-1 | pos.pm;pos.eq.ra;stat.param | Percentile 50 of the kinegeometric RA velocity  posterior distribution |
| `vravdec_corr_kinegeo` | float |  | stat.correlation | Correlation between RA and Dec velocities in the kinegeometric posterior |
| `v_tan_hi` | float | km.s**-1 | phys.veloc.transverse;stat.param | Percentile 84 of the tangential velocity (kinegeometric posterior) |
| `v_tan_lo` | float | km.s**-1 | phys.veloc.transverse;stat.param | Percentile 16 of the tangential velocity (kinegeometric posterior) |
| `v_tan_med` | float | km.s**-1 | phys.veloc.transverse;stat.param | Percentile 50 of the tangential velocity (kinegeometric posterior) |
| `w_hi` | float | km.s**-1 | phys.veloc;stat.param | Percentile 84 of the Galactocentric cartesian W velocity (kinegeometric posterior) |
| `w_lo` | float | km.s**-1 | phys.veloc;stat.param | Percentile 16 of the Galactocentric cartesian W velocity (kinegeometric posterior) |
| `w_med` | float | km.s**-1 | phys.veloc;stat.param | Percentile 50 of the Galactocentric cartesian W velocity (kinegeometric posterior) |
| `x_hi_geo` | float | kpc | pos.cartesian.x;stat.param | Percentile 84 of the Galactocentric cartesian X coordinate (geometric posterior) |
| `x_hi_kinegeo` | float | kpc | pos.cartesian.x;stat.param | Percentile 84 of the Galactocentric cartesian X coordinate (kinegeometric posterior) |
| `x_lo_geo` | float | kpc | pos.cartesian.x;stat.param | Percentile 16 of the Galactocentric cartesian X coordinate (geometric posterior) |
| `x_lo_kinegeo` | float | kpc | pos.cartesian.x;stat.param | Percentile 16 of the Galactocentric cartesian X coordinate (kinegeometric posterior) |
| `x_med_geo` | float | kpc | pos.cartesian.x;stat.param | Percentile 50 of the Galactocentric cartesian X coordinate (geometric posterior) |
| `x_med_kinegeo` | float | kpc | pos.cartesian.x;stat.param | Percentile 50 of the Galactocentric cartesian X coordinate (kinegeometric posterior) |
| `y_hi_geo` | float | kpc | pos.cartesian.y;stat.param | Percentile 84 of the Galactocentric cartesian Y coordinate (geometric posterior) |
| `y_hi_kinegeo` | float | kpc | pos.cartesian.y;stat.param | Percentile 84 of the Galactocentric cartesian Y coordinate (kinegeometric posterior) |
| `y_lo_geo` | float | kpc | pos.cartesian.y;stat.param | Percentile 16 of the Galactocentric cartesian Y coordinate (geometric posterior) |
| `y_lo_kinegeo` | float | kpc | pos.cartesian.y;stat.param | Percentile 16 of the Galactocentric cartesian Y coordinate (kinegeometric posterior) |
| `y_med_geo` | float | kpc | pos.cartesian.y;stat.param | Percentile 50 of the Galactocentric cartesian Y coordinate (geometric posterior) |
| `y_med_kinegeo` | float | kpc | pos.cartesian.y;stat.param | Percentile 50 of the Galactocentric cartesian Y coordinate (kinegeometric posterior) |
| `z_hi_geo` | float | kpc | pos.cartesian.z;stat.param | Percentile 84 of the Galactocentric cartesian Z coordinate (geometric posterior) |
| `z_hi_kinegeo` | float | kpc | pos.cartesian.z;stat.param | Percentile 84 of the Galactocentric cartesian Z coordinate (kinegeometric posterior) |
| `z_lo_geo` | float | kpc | pos.cartesian.z;stat.param | Percentile 16 of the Galactocentric cartesian Z coordinate (geometric posterior) |
| `z_lo_kinegeo` | float | kpc | pos.cartesian.z;stat.param | Percentile 16 of the Galactocentric cartesian Z coordinate (kinegeometric posterior) |
| `z_med_geo` | float | kpc | pos.cartesian.z;stat.param | Percentile 50 of the Galactocentric cartesian Z coordinate (geometric posterior) |
| `z_med_kinegeo` | float | kpc | pos.cartesian.z;stat.param | Percentile 50 of the Galactocentric cartesian Z coordinate (kinegeometric posterior) |

## gaiadr4.gbms_multiples

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `binding_energy` | float | erg | phys.energy | Binding energy of the binary systems |
| `group_id` | int |  | meta.id.assoc | Identifier of the candidate stellar group |
| `multiplicity` | int |  | meta.code.multip | Multiplicity of the stellar group |
| `r_ratio` | float |  | stat.probability | Chance alignment probability |
| `source_id1` | long |  | meta.id;meta.main | Source identifier of the primary source |
| `source_id2` | long |  | meta.id | Source identifier of companion source |

## gaiadr4.gbms_selection_function

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `g_bin_centre` | float | mag | phot.mag;em.opt | Centre of bin in G magnitude |
| `healpix_level5` | int |  | pos.healpix | Level 5 HEALPix identifier |
| `sf` | float |  | stat.param | Selection Function value for a given HEALPix and G magnitude bin (Gaia and GBMS catalogue) |
| `sf_gaia` | float |  | stat.param | Gaia Selection Function value for a given HEALPix and G magnitude bin |
| `sf_gbms` | float |  | stat.param | Gaia Bottom of the main sequence catalogue  Selection Function value for a given HEALPix and G magnitude bin |

## gaiadr4.gbot_observation

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `obs_time_iso` | char | 'ISOTime' | time.epoch | middle of the exposure time in ISO format |
| `instrument` | char |  | instr | camera and detector |
| `observatory_code` | char |  | meta.id | IAU observatory code |
| `passband` | char |  | instr.bandpass | spectral passband filter used |
| `telescope` | char |  | instr.tel | Name of telescope |
| `alpha` | double | deg | pos.eq.ra | measured right ascension |
| `alpha_error` | float | arcsec | stat.error;pos.eq.ra | formal standard error of alpha |
| `delivery_flag` | boolean |  | meta.code.status | true if delivered to ESOC for orbit reconstruction |
| `delta` | double | deg | pos.eq.dec | measured declination |
| `delta_error` | float | arcsec | stat.error;pos.eq.dec | formal standard error of delta |
| `error_correlation` | float |  | stat.correlation;pos.eq | formal correlation of the errors in alpha and delta |
| `exposure_duration` | float | s | time.duration | duration of the exposure |
| `magnitude` | float | mag | phot.mag | observed magnitude in the given passband |
| `obs_time_jd` | double | d | time.epoch | middle of the exposure time as JD |
| `solution_id` | long |  | meta.version | Solution Identifier |

## gaiadr4.grav_lens_combination

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `components` | int |  | meta.id.assoc | The indices of the components in this combination |
| `name` | char |  | meta.id | The name of the gravitational lens candidate |
| `chi2r` | double |  | stat.fit.chi2 | The reduced chi-square coming from the comparison of the internally-calibrated spectra. |
| `dof` | int |  | stat.fit.dof | The degree of freedom associated with the reduced chi-square |
| `flag` | long |  | meta.code.status | Binary flags coming from the comparison of the internally calibrated spectra. |
| `gof` | double |  | stat.fit.goodness | The goodness of fit associated with reduced chi-square |
| `lens_source_id` | long |  | meta.id;meta.main | Unique source identifier for the lens multiplet |
| `n_components` | int |  | meta.number | Number of components in this combination |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `wasserstein_distance` | double |  | stat.param | The minimal Wasserstein distance between any two pair of components in this combination. |

## gaiadr4.grav_lens_component

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `designation` | char |  | meta.id;meta.main | Unique source designation (unique across all Data Releases) |
| `name` | char |  | meta.id | The name of the gravitational lens candidate |
| `dec` | double | deg | pos.eq.dec | Mean declination of the clusters of measurements |
| `ra` | double | deg | pos.eq.ra | Mean right ascension of the component |
| `bp_flux` | double | 'electron'.s**-1 | phot.flux;em.opt.B | The integrated flux in the BP band |
| `bp_flux_error` | float | 'electron'.s**-1 | stat.error;phot.flux | The uncertainty on the integrated flux in the BP band |
| `component_flag` | short |  | meta.code.status | Component object flag |
| `component_id` | int |  | meta.id.assoc | Index of the component for this source |
| `dec_std` | float | mas | stat.error;pos.eq.dec | Standard deviation of the declination measurements |
| `flag` | short |  | meta.code.status | GravLens flag |
| `g_flux` | double | 'electron'.s**-1 | phot.flux;em.opt | Calibrated mean G flux of the component |
| `g_mag_std` | float | mag | stat.error;phot.mag | Standard deviation of the calibrated G magnitude of the component |
| `hesiod_score_mean` | double |  | stat.param;stat.mean | The mean value of the HESIOD scores |
| `hesiod_score_mode` | double |  | stat.param | The mode of the HESIOD scores |
| `hesiod_score_std` | double |  | stat.stdev | The standard deviation of the HESIOD scores |
| `is_quasar` | boolean |  | meta.code.class | Component considered as quasar |
| `n_components` | int |  | meta.number | Number of components |
| `n_obs` | short |  | meta.number | Number of valid observations used for this component |
| `ra_std` | float | mas | stat.error;pos.eq.ra | Standard deviation of the right ascension of the component |
| `raw_g_mag` | float | mag | phot.mag;em.opt | Mean uncalibrated G Magnitude |
| `g_mag` | float | mag | phot.mag;em.opt | Calibrated mean G magnitude of the component |
| `lens_source_id` | long |  | meta.id;meta.main | Unique source identifier for the lens multiplet |
| `matched_distance` | float | mas | pos.angDistance | Distance between the mean position of the component and the Gaia position of the matched source |
| `matched_source_id` | long |  | meta.id.assoc | Gaia source identifiers matched to this component source |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `source_id` | long |  | meta.id;meta.main | Unique source identifier for the component of the lens multiplet |
| `g_flux_error` | float | 'electron'.s**-1 | stat.error;phot.flux | Uncertainty of the calibrated mean flux value for this component |
| `raw_g_flux` | double | 'electron'.s**-1 | phot.flux;em.opt | Mean uncalibrated flux value for all measurements belonging to this component |
| `raw_g_flux_error` | float | 'electron'.s**-1 | stat.error;phot.flux | Uncertainty of the mean uncalibrated flux value for this component |
| `rp_flux` | double | 'electron'.s**-1 | phot.flux;em.opt.R | The integrated flux in the RP band |
| `rp_flux_error` | float | 'electron'.s**-1 | stat.error;phot.flux | The uncertainty on the integrated flux in the RP band |

## gaiadr4.grav_lens_input_list

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `catalogue_id` | short |  | meta.id.assoc | The unique identifier for the catalogue(s) used to select the sources in the gravitational lenses analysis |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `source_id` | long |  | meta.id;meta.main | Unique source identifier (unique within a particular Data Release) |

## gaiadr4.grav_lens_observation

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `dec` | double | deg | pos.eq.dec | Declination of each individual observation belonging to this component |
| `ra` | double | deg | pos.eq.ra | Right ascension of each individual observation belonging to this component |
| `transit_id` | long |  | meta.id | Transit Identifier |
| `rp_flag` | short |  | meta.code.status | Flags associated with the processing of the individual RP observations |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `rp_flux_error` | float | 'electron'.s**-1 | stat.error;phot.flux | The uncertainties associated with integrated RP fluxes |
| `rp_flux` | float | 'electron'.s**-1 | phot.flux;em.opt.R | Integrated flux value for each individual observation belonging to this component in the RP band |
| `raw_g_mag` | float | mag | phot.mag;em.opt | Uncalibrated G magnitudes of individual measurements |
| `source_id` | long |  | meta.id;meta.main | Unique source identifier for the component of the lens multiplet |
| `bp_flag` | short |  | meta.code.status | Flags associated with the processing of the individual BP observations |
| `bp_flux` | float | 'electron'.s**-1 | phot.flux;em.opt.B | Integrated flux value for each individual observation belonging to this component in the BP band |
| `bp_flux_error` | float | 'electron'.s**-1 | stat.error;phot.flux | The uncertainties associated with integrated BP fluxes |
| `component_id` | int |  | meta.id.assoc | Index of the component for this sourceId |
| `dec_error` | float | mas | stat.error;pos.eq.dec | Error of the declination of individual measurements |
| `g_flux` | float | 'electron'.s**-1 | phot.flux;em.opt | Calibrated flux value of each individual observation belonging to this component |
| `g_flux_error` | float | 'electron'.s**-1 | stat.error;phot.flux | Calibrated flux error value of each individual observation belonging to this component |
| `ra_error` | float | mas | stat.error;pos.eq.ra | Error of the right ascensions of individual measurements |
| `raw_g_flux` | double | 'electron'.s**-1 | phot.flux;em.opt | Uncalibrated flux value of each individual observations belonging to this component |
| `raw_g_flux_error` | float | 'electron'.s**-1 | stat.error;phot.flux | Uncalibrated flux error value of each individual observations belonging to this component |
| `epoch` | double | d | time.epoch | Epoch of the individual observation belonging to this component |
| `g_mag` | float | mag | phot.mag;em.opt | Calibrated G magnitudes of each individual observation belonging to this component |
| `lens_source_id` | long |  | meta.id;meta.main | Unique source identifier for the lens multiplet |
| `observation_id` | int |  | meta.number | Counter for the observations of each component |

## gaiadr4.grav_lens_outlier

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `ra` | double | deg | pos.eq.ra | Right ascension of each individual outlier observation |
| `dec` | double | deg | pos.eq.dec | Declination of each individual outlier observation |
| `lens_source_id` | long |  | meta.id;meta.main | Unique source identifier for the lens multiplet |
| `transit_id` | long |  | meta.id | Transit Identifier |
| `ra_error` | float | mas | stat.error;pos.eq.ra | Error of the right ascensions of individual measurements |
| `g_flux` | double | 'electron'.s**-1 | phot.flux;em.opt | Calibrated flux value of each individual outlier observation |
| `raw_g_flux_error` | float | 'electron'.s**-1 | stat.error;phot.flux | Uncalibrated flux error value of each individual observations belonging to this component |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `dec_error` | float | mas | stat.error;pos.eq.dec | Error of the declination of individual measurements |
| `epoch` | double | d | time.epoch | Epoch of the individual outlier observation |
| `raw_g_mag` | float | mag | phot.mag;em.opt | Uncalibrated G magnitudes of individual measurements |
| `g_mag` | float | mag | phot.mag;em.opt | Calibrated G magnitudes of each individual outlier observation |
| `g_flux_error` | float | 'electron'.s**-1 | stat.error;phot.flux | Calibrated flux error value of each individual outlier observation |
| `raw_g_flux` | double | 'electron'.s**-1 | phot.flux;em.opt | Uncalibrated flux value of each individual observations belonging to this component |
| `outlier_id` | int |  | meta.number | Counter for the outliers of each component |

## gaiadr4.grav_lens_redshift

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `redshift_qsoc_upper` | float |  | stat.value;src.redshift | Redshift upper confidence level from QSOC |
| `redshiftalt_qsoc_lower` | float |  | src.redshift;stat.param | Alternative redshift lower confidence level from QSOC |
| `redshift_qsoc` | float |  | src.redshift | Redshift from QSOC |
| `source_id` | long |  | meta.id;meta.main | Unique source identifier (unique within a particular Data Release) |
| `gmag_qsoc_lower` | float | mag | phys.magAbs;stat.param | The absolute G magnitude of the quasar lower confidence level |
| `gmag_qsoc_upper` | float | mag | phys.magAbs;stat.param | The absolute G magnitude of the quasar upper confidence level |
| `redshiftalt_qsoc` | float |  | src.redshift | Alternative redshift from QSOC |
| `redshift_qsoc_logprob` | double |  | src.redshift;stat.param | Log-probability of redshiftQsoc |
| `gmag_qsoc` | float | mag | phys.magAbs;em.opt | The absolute G magnitude of the quasar |
| `ccfratio_qsoc` | float |  | stat.value | Value of the cross-correlation function used to derive the redshift from QSOC, relative to its maximum value |
| `redshift_ugc_upper` | float |  | stat.value;src.redshift | Redshift upper confidence level from UGC |
| `flags_qsoc` | long |  | meta.code.status | Processing flags from QSOC |
| `redshift_ugc_lower` | float |  | stat.value;src.redshift | Redshift lower confidence level from UGC |
| `zscore_qsoc` | float |  | stat.value;src.redshift | Redshift zscore from QSOC |
| `redshift_ugc` | float |  | src.redshift | Redshift from UGC |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `redshiftalt_qsoc_upper` | float |  | src.redshift;stat.param | Alternative redshift upper confidence level from QSOC |
| `redshiftalt_qsoc_prob` | double |  | src.redshift;stat.param | The probability that the alternative redshift stands within its confidence intervals |
| `redshift_qsoc_lower` | float |  | stat.value;src.redshift | Redshift lower confidence level from QSOC |
| `redshift_qsoc_prob` | double |  | src.redshift;stat.param | The probability that the redshift stands within its confidence intervals |
| `redshiftalt_qsoc_logprob` | double |  | src.redshift;stat.param | Log-probability of redshiftaltQsoc |

## gaiadr4.gum_galaxy

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `source_extended_id` | char |  | meta.number | Extended source identifier |
| `shape` | char |  | src.morph.param | Shape description |
| `random_index` | long |  | meta.code | Random index |
| `dec` | double | deg | pos.eq.dec | Declination |
| `ra` | double | deg | pos.eq.ra | Right Ascension |
| `mag_rp` | float | mag | phot.mag;em.opt.R | Mean Apparent RP magnitude |
| `mag_bp` | float | mag | phot.mag;em.opt.B | Mean Apparent BP magnitude |
| `mag_rvs` | float | mag | phot.mag;em.opt.I | Mean Apparent RVS magnitude |
| `pmdec` | float | mas.yr**-1 | pos.pm;pos.eq.dec | Proper motion along declination |
| `b` | float | deg | pos.galactic.lat | Galactic latitude |
| `ag` | float | mag | phys.absorption;em.opt | Absorption in G |
| `l` | float | deg | pos.galactic.lon | Galactic longitude |
| `v_i` | float | mag | phot.color;em.opt.V;em.opt.I | (V-I) colour |
| `mag_g` | float | mag | phot.mag;em.opt | Mean Apparent G magnitude |
| `mean_absolute_v` | float | mag | phot.mag;em.opt.V | Mean Absolute V magnitude |
| `a0` | float | mag | phys.absorption;em.opt.V | Absorption at 550 nm |
| `redshift` | float |  | src.redshift | Redshift |
| `hubble_type` | int |  | src.class | Hubble Type |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `source_id` | long |  | meta.id;meta.main | Long Identifier |
| `pmra` | float | mas.yr**-1 | pos.pm;pos.eq.ra | Proper motion along right ascension |

## gaiadr4.gum_mw

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `variability_type` | char |  | src.var | Variability type |
| `spectral_type` | char |  | src.spType | spectral class + luminosity class |
| `source_extended_id` | char |  | meta.number | Extended source identifier |
| `dec` | double | deg | pos.eq.dec | Declination |
| `ra` | double | deg | pos.eq.ra | Right Ascension |
| `periastron_date` | float | d | src.orbital.periastron | Date of periastron |
| `radius` | float | solRad | phys.size.radius | Radius |
| `variability_amplitude` | float | mag | src.var;src.var.amplitude;em.opt | Amplitude of variability |
| `inclination` | float | deg | src.orbital.inclination | Inclination |
| `mass` | float | solMass | phys.mass | Mass |
| `source_id` | long |  | meta.id;meta.main | Long Identifier |
| `barycentric_distance` | float | pc | pos.distance | Barycentric distance to the simulated source |
| `alphafe` | float | 'dex' | phys.abund | Alpha elements |
| `mag_rp` | float | mag | phot.mag;em.opt.R | Mean Apparent RP magnitude |
| `variability_phase` | float |  | src.var;time.phase | Phase of variability |
| `mbol` | float | mag | phot.mag.bol | Absolute bolometric magnitude |
| `nc` | int |  | meta.number | Number of components |
| `l` | float | deg | pos.galactic.lon | Galactic longitude |
| `a0` | float | mag | phys.absorption;em.opt.V | Absorption at 550 nm |
| `orbit_period` | float | d | src.orbital | Period of the orbit |
| `variability_period` | float | d | src.var;time.period | Period of variability |
| `pmra` | float | mas.yr**-1 | pos.pm;pos.eq.ra | Proper motion along right ascension |
| `v_i` | float | mag | phot.color;em.opt.V;em.opt.I | (V-I) colour |
| `teff` | float | K | phys.temperature.effective | Effective temperature |
| `longitude_ascending_node` | float | deg | pos.bodyrc.lon | Longitude of ascending node |
| `population` | int |  | meta.code.member | Population |
| `age` | float | Gyr | time.age | Age |
| `radial_velocity` | float | km.s**-1 | spect.dopplerVeloc.opt;em.opt.I | Radial Velocity |
| `eccentricity` | float |  | src.orbital.eccentricity | Eccentricity |
| `mag_bp` | float | mag | phot.mag;em.opt.B | Mean Apparent BP magnitude |
| `nt` | int |  | meta.number | Total number of object |
| `ag` | float | mag | phys.absorption;em.opt | Absorption in G |
| `b` | float | deg | pos.galactic.lat | Galactic latitude |
| `has_photocenter_motion` | boolean |  | meta.code.status | Boolean describing if the photocentre has or not hotspot induced motion |
| `logg` | float | log(cm.s**-2) | phys.gravity | Surface gravity |
| `mag_g` | float | mag | phot.mag;em.opt | Mean Apparent G magnitude |
| `mag_rvs` | float | mag | phot.mag;em.opt.I | Mean Apparent RVS magnitude |
| `mean_absolute_v` | float | mag | phot.mag;em.opt.V | Mean Absolute V magnitude |
| `periastron_argument` | float | deg | src.orbital.periastron | Periastron argument |
| `pmdec` | float | mas.yr**-1 | pos.pm;pos.eq.dec | Proper motion along declination |
| `random_index` | long |  | meta.code | Random index |
| `r_env_r_star` | float |  | meta | Envelope characterisic for Be stars |
| `semimajor_axis` | float | AU | src.orbital | Semi major axis |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `feh` | float | 'dex' | phys.abund.Fe | Metallicity |

## gaiadr4.gum_qso

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `source_extended_id` | char |  | meta.number | Extended source identifier |
| `ra` | double | deg | pos.eq.ra | Right Ascension |
| `dec` | double | deg | pos.eq.dec | Declination |
| `source_id` | long |  | meta.id;meta.main | Long Identifier |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `l` | float | deg | pos.galactic.lon | Galactic longitude |
| `w` | float |  | spect.line.eqWidth | Total equivalent width of the emission lines |
| `slope` | float |  | stat.fit.param | Slope of the continuum |
| `b` | float | deg | pos.galactic.lat | Galactic latitude |
| `a0` | float | mag | phys.absorption;em.opt.V | Absorption at 550 nm |
| `pmdec` | float | mas.yr**-1 | pos.pm;pos.eq.dec | Proper motion along declination |
| `random_index` | long |  | meta.code | Random index |
| `mag_bp` | float | mag | phot.mag;em.opt.B | Mean Apparent BP magnitude |
| `mag_rp` | float | mag | phot.mag;em.opt.R | Mean Apparent RP magnitude |
| `ag` | float | mag | phys.absorption;em.opt | Absorption in G |
| `mag_g` | float | mag | phot.mag;em.opt | Mean Apparent G magnitude |
| `mag_rvs` | float | mag | phot.mag;em.opt.I | Mean Apparent RVS magnitude |
| `pmra` | float | mas.yr**-1 | pos.pm;pos.eq.ra | Proper motion along right ascension |
| `redshift` | float |  | src.redshift | Redshift |

## gaiadr4.gum_sn

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `source_extended_id` | char |  | meta.number | Extended source identifier |
| `type` | char |  | src.var | Supernovae Type |
| `dec` | double | deg | pos.eq.dec | Declination |
| `ra` | double | deg | pos.eq.ra | Right Ascension |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `barycentric_distance` | float | pc | pos.distance | Barycentric distance to the simulated source |
| `source_id` | long |  | meta.id;meta.main | Long Identifier |
| `mean_absolute_v` | float | mag | phot.mag;em.opt.V | Mean Absolute V magnitude |
| `mag_rp` | float | mag | phot.mag;em.opt.R | Mean Apparent RP magnitude |
| `ag` | float | mag | phys.absorption;em.opt | Absorption in G |
| `l` | float | deg | pos.galactic.lon | Galactic longitude |
| `epoch` | float | d | time.epoch | Time since the explosion |
| `v_i` | float | mag | phot.color;em.opt.V;em.opt.I | (V-I) colour |
| `redshift` | float |  | src.redshift | Redshift |
| `mag_g` | float | mag | phot.mag;em.opt | Mean Apparent G magnitude |
| `random_index` | long |  | meta.code | Random index |
| `a0` | float | mag | phys.absorption;em.opt.V | Absorption at 550 nm |
| `b` | float | deg | pos.galactic.lat | Galactic latitude |
| `mag_bp` | float | mag | phot.mag;em.opt.B | Mean Apparent BP magnitude |
| `mag_rvs` | float | mag | phot.mag;em.opt.I | Mean Apparent RVS magnitude |
| `pmdec` | float | mas.yr**-1 | pos.pm;pos.eq.dec | Proper motion along declination |
| `pmra` | float | mas.yr**-1 | pos.pm;pos.eq.ra | Proper motion along right ascension |
| `radial_velocity` | float | km.s**-1 | spect.dopplerVeloc.opt;em.opt.I | Radial Velocity |

## gaiadr4.interstellar_medium_params

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `p28648_upper` | float | nm | stat.value;spect.line | Upper confidence level (84%) of p2 parameter at 864.8 nm |
| `dibcont_a1_lower` | float |  | stat.fit.param;spect.continuum | Lower confidence level (16%) of the intercept a1 of the global continuum fit |
| `bc` | float | deg | pos.galactic.lat | Central galactic latitude of voxel |
| `p28648` | float | nm | stat.value;spect.line | Lorentzian width of the DIB profile at 864.8 nm |
| `ew8621` | float | nm | spect.line.eqWidth | Equivalent width of the DIB at 862.1 nm |
| `ew8621int_lower` | float | nm | spect.line.eqWidth;stat.value | Lower confidence level (16%) of integrated equivalent width of DIB at 862.1 nm |
| `p28621_lower` | float | nm | stat.value;spect.line | Lower confidence level (16%) of p2 parameter at 862.1 nm |
| `p18621` | float | nm | stat.value;spect.line | Central wavelength (in vacuum) of the DIB profile at 862.1 nm |
| `ew8648` | float | nm | spect.line.eqWidth | Equivalent width of the DIB at 864.8 nm |
| `p18621_lower` | float | nm | stat.value;spect.line | Lower confidence level (16%) of p1 parameter at 862.1 nm |
| `ew8648int` | float | nm | spect.line.eqWidth | Integrated equivalent width of DIB at 864.8 nm |
| `flags8648` | int |  | meta.code.qual | Quality flag of DIB parameters at 864.8 nm |
| `ew8621_lower` | float | nm | spect.line.eqWidth;stat.value | Lower confidence level (16%) of DIB equivalent width at 862.1 nm |
| `n_targets` | int |  | meta.number | Number of target stars in a voxel |
| `p28621` | float | nm | stat.value;spect.line | Gaussian width of the DIB profile at 862.1 nm |
| `dibcont_a0_upper` | float |  | stat.fit.param;spect.continuum | Upper confidence level (84%) of the slope a0 of the global continuum fit |
| `ew8648int_upper` | float | nm | spect.line.eqWidth;stat.value | Upper confidence level (84%) of integrated equivalent width of DIB at 864.8 nm |
| `p18621_upper` | float | nm | stat.value;spect.line | Upper confidence level (84%) of p1 parameter at 862.1 nm |
| `dibcont_a0` | float |  | stat.fit.param;spect.continuum | Slope a0 of the global continuum fit of the full stacked ISM spectrum |
| `p18648_lower` | float | nm | stat.value;spect.line | Lower confidence level (16%) of p1 parameter at 864.8 nm |
| `p08648_upper` | float |  | stat.value;spect.line | Upper confidence level (84%) of p0 parameter at 864.8 nm |
| `lc` | float | deg | pos.galactic.lon | Central galactic longitude of voxel |
| `ew8648_upper` | float | nm | spect.line.eqWidth;stat.value | Upper confidence level (84%) of DIB equivalent width at 864.8 nm |
| `snr` | float |  | stat.snr | SNR of stacked ISM spectrum |
| `p08648_lower` | float |  | stat.value;spect.line | Lower confidence level (16%) of p0 parameter at 864.8 nm |
| `dc` | float | kpc | pos.distance | Central heliocentric distance of voxel |
| `dibcont_a0_lower` | float |  | stat.fit.param;spect.continuum | Lower confidence level (16%) of the slope a0 of the global continuum fit |
| `dibcont_a1` | float |  | stat.fit.param;spect.continuum | Intercept a1 of the global continuum fit of the full stacked ISM spectrum |
| `dibcont_a1_upper` | float |  | stat.fit.param;spect.continuum | Upper cofidence level (84%) of the intercept a1 of the global continuum fit |
| `ew8621int` | float | nm | spect.line.eqWidth | Integrated equivalent width of DIB at 862.1 nm |
| `ew8621int_upper` | float | nm | spect.line.eqWidth;stat.value | Upper confidence level (84%) of integrated equivalent width of DIB at 862.1 nm |
| `ew8621_upper` | float | nm | spect.line.eqWidth;stat.value | Upper confidence level (84%) of DIB equivalent width at 862.1 nm |
| `ew8648int_lower` | float | nm | spect.line.eqWidth;stat.value | Lower confidence level (16%) of integrated equivalent width of DIB at 864.8 nm |
| `ew8648_lower` | float | nm | spect.line.eqWidth;stat.value | Lower confidence level (16%) of DIB equivalent width at 864.8 nm |
| `flags8621` | int |  | meta.code.qual | Quality flag of DIB parameters at 862.1 nm |
| `healpix` | int |  | pos.healpix | Pixel number determined by a level 6 HEALPix scheme |
| `p08621` | float |  | stat.value;spect.line | Depth of the DIB profile at 862.1 nm |
| `p08621_lower` | float |  | stat.value;spect.line | Lower confidence level (16%) of p0 parameter at 862.1 nm |
| `p08621_upper` | float |  | stat.value;spect.line | Upper confidence level (84%) of p0 parameter at 862.1 nm |
| `p08648` | float |  | stat.value;spect.line | Depth of the DIB profile at 864.8 nm |
| `p18648` | float | nm | stat.value;spect.line | Central wavelength (in vacuum) of the DIB profile at 864.8 nm |
| `p18648_upper` | float | nm | stat.value;spect.line | Upper confidence level (84%) of p1 parameter at 864.8 nm |
| `p28621_upper` | float | nm | stat.value;spect.line | Upper confidence level (84%) of p2 parameter at 862.1 nm |
| `p28648_lower` | float | nm | stat.value;spect.line | Lower confidence level (16%) of p2 parameter at 864.8 nm |
| `solution_id` | long |  | meta.version | Solution Identifier |

## gaiadr4.interstellar_medium_spectra

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `flux_uncertainty` | float |  | stat.error;phot.flux | Uncertainty of the normalised flux |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `bc` | float | deg | pos.galactic.lat | Central galactic latitude of voxel |
| `lc` | float | deg | pos.galactic.lon | Central galactic longitude of voxel |
| `dc` | float | kpc | pos.distance | Central heliocentric distance of voxel |
| `lambda` | float | angstrom | em.wl | Wavelength in vacuum |
| `flux` | float |  | phot.flux | Normalised flux |
| `healpix` | int |  | pos.healpix | Pixel number determined by a level 6 HEALPix scheme |

## gaiadr4.lmc_smc_members

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `v_r` | float | km.s**-1 | phys.veloc;pos.galactocentric | Galactocentric radial velocity using only proper motions |
| `age_gspphot` | float | Gyr | stat.value;time.age | Age from GSP-Phot Aeneas best library using BP/RP spectra |
| `absmag_ks_gspphot_lower` | float | mag | stat.value;phys.magAbs;em.opt | Lower confidence level (16%) of absolute magnitude in 2MASS Ks band from GSP-Phot Aeneas best library using BP/RP spectra |
| `source_id` | long |  | meta.id;meta.main | Unique source identifier |
| `absmag_w2_gspphot_upper` | float | mag | stat.value;phys.magAbs;em.opt | Upper confidence level (84%) of absolute magnitude in WISE W2 band from GSP-Phot Aeneas best library using BP/RP spectra |
| `logg_gspphot_upper` | float | log(cm.s**-2) | stat.value;phys.gravity | Upper confidence level (84%) of surface gravity from GSP-Phot Aeneas best library using BP/RP spectra |
| `teff_gspphot_lower` | float | K | stat.value;phys.temperature.effective | Lower confidence level (16%) of effective temperature from GSP-Phot Aeneas best library using BP/RP spectra |
| `absmag_h_gspphot` | float | mag | phys.magAbs;em.opt | Absolute magnitude in 2MASS H band from GSP-Phot Aeneas best library using BP/RP spectra |
| `radius_gspphot_lower` | float | solRad | stat.value;phys.size.radius | Lower confidence level (16%) of radius from GSP-Phot Aeneas best library using BP/RP spectra |
| `mass_gspphot_upper` | float | solMass | phys.mass;stat.value | Upper confidence level (84%) of mass from GSP-Phot Aeneas best library using BP/RP spectra |
| `aks_gspphot_upper` | float | mag | stat.value;phys.absorption;em.opt | Upper confidence level (84%) of extinction in 2MASS Ks band from GSP-Phot Aeneas best library using BP/RP spectra |
| `mass_gspphot` | float | solMass | phys.mass | Mass from GSP-Phot Aeneas best library using BP/RP spectra |
| `absmag_g_gspphot_lower` | float | mag | stat.value;phys.magAbs;em.opt | Lower confidence level (16%) of absolute magnitude in G band from GSP-Phot Aeneas best library using BP/RP spectra |
| `absmag_j_gspphot_upper` | float | mag | stat.value;phys.magAbs;em.opt | Upper confidence level (84%) of absolute magnitude in 2MASS J band from GSP-Phot Aeneas best library using BP/RP spectra |
| `vy_prime_vlos` | float | km.s**-1 | phys.veloc;pos.cartesian.y | In-plane Cartesian velocity in y direction using proper motions and radial velocity |
| `ah_gspphot_lower` | float | mag | stat.value;phys.absorption;em.opt | Lower confidence level (16%) of extinction in 2MASS H band from GSP-Phot Aeneas best library using BP/RP spectra |
| `aw1_gspphot_lower` | float | mag | stat.value;phys.absorption;em.opt | Lower confidence level (16%) of extinction in WISE W1 band from GSP-Phot Aeneas best library using BP/RP spectra |
| `h_alpha` | float | nm | spect.line.eqWidth | H-alpha value estimated from XP spectra |
| `x_prime` | float | kpc | pos.cartesian.x | In-plane Cartesian x position |
| `absmag_w1_gspphot` | float | mag | phys.magAbs;em.opt | Absolute magnitude in WISE W1 band from GSP-Phot Aeneas best library using BP/RP spectra |
| `absmag_j_gspphot` | float | mag | phys.magAbs;em.opt | Absolute magnitude in 2MASS J band from GSP-Phot Aeneas best library using BP/RP spectra |
| `logposterior_gspphot` | float |  | stat.fit.goodness | Mean log-posterior of MCMC of GSP-Phot Aeneas MCMC best library |
| `h_alpha_upper` | float | nm | stat.error;spect.line.eqWidth | H-alpha upper confidence level estimated from XP spectra |
| `azero_gspphot_upper` | float | mag | stat.value;phys.absorption;em.opt.V | Upper confidence level (84%) of extinction parameter from GSP-Phot Aeneas best library using BP/RP spectra |
| `azero_gspphot` | float | mag | phys.absorption;em.opt.V | Extinction parameter from GSP-Phot Aeneas best library using BP/RP spectra |
| `arp_gspphot_upper` | float | mag | stat.value;phys.absorption;em.opt.R | Upper confidence level (84%) of extinction in RP band from GSP-Phot Aeneas best library using BP/RP spectra |
| `ag_gspphot_upper` | float | mag | stat.value;phys.absorption;em.opt | Upper confidence level (84%) of extinction in G band from GSP-Phot Aeneas best library using BP/RP spectra |
| `abp_gspphot_upper` | float | mag | stat.value;phys.absorption;em.opt.B | Upper confidence level (84%) of extinction in BP band from GSP-Phot Aeneas best library using BP/RP spectra |
| `distance_gspphot_lower` | float | pc | stat.value;pos.distance | Lower confidence level (16%) of distance from GSP-Phot Aeneas best library using BP/RP spectra |
| `age_gspphot_upper` | float | Gyr | stat.value;time.age | Upper confidence level (84%) of age from GSP-Phot Aeneas best library using BP/RP spectra |
| `probability_smc` | float |  | meta.code.status | Probability that star is a member of SMC |
| `aw2_gspphot` | float | mag | phys.absorption;em.opt | Extinction in WISE W2 band from GSP-Phot Aeneas best library using BP/RP spectra |
| `ebminv_gspphot` | float | mag | phot.color.excess;em.opt | Reddening in B minus V colour from GSP-Phot Aeneas best library using BP/RP spectra |
| `ebpminrp_gspphot_upper` | float | mag | stat.value;phot.color.excess;em.opt | Upper confidence level (84%) of reddening in BP minus RP colour from GSP-Phot Aeneas best library using BP/RP spectra |
| `av_gspphot_upper` | float | mag | stat.value;phys.absorption;em.opt | Upper confidence level (84%) of extinction in Johnson V band from GSP-Phot Aeneas best library using BP/RP spectra |
| `absmag_w2_gspphot` | float | mag | phys.magAbs;em.opt | Absolute magnitude in WISE W2 band from GSP-Phot Aeneas best library using BP/RP spectra |
| `vx_prime` | float | km.s**-1 | phys.veloc;pos.cartesian.x | In-plane Cartesian velocity in x direction using only proper motions |
| `v_tan` | float | km.s**-1 | phys.veloc.transverse;pos.galactocentric | Galactocentric tangential velocity using only  proper motions |
| `ebpminrp_gspphot` | float | mag | phot.color.excess;em.opt | Reddening in BP minus RP colour from GSP-Phot Aeneas best library using BP/RP spectra |
| `aks_gspphot` | float | mag | phys.absorption;em.opt | Extinction in 2MASS Ks band from GSP-Phot Aeneas best library using BP/RP spectra |
| `logg_gspphot` | float | log(cm.s**-2) | phys.gravity | Surface gravity from GSP-Phot Aeneas best library using BP/RP spectra |
| `aj_gspphot` | float | mag | phys.absorption;em.opt | Extinction in 2MASS J band from GSP-Phot Aeneas best library using BP/RP spectra |
| `abp_gspphot` | float | mag | phys.absorption;em.opt.B | Extinction in BP band from GSP-Phot Aeneas best library using BP/RP spectra |
| `abp_gspphot_lower` | float | mag | stat.value;phys.absorption;em.opt.B | Lower confidence level (16%) of extinction in BP band band from GSP-Phot Aeneas best library using BP/RP spectra |
| `absmag_g_gspphot` | float | mag | phys.magAbs;em.opt | Absolute magnitude in G band from GSP-Phot Aeneas best library using BP/RP spectra |
| `absmag_g_gspphot_upper` | float | mag | stat.value;phys.magAbs;em.opt | Upper confidence level (84%) of absolute magnitude G band from GSP-Phot Aeneas best library using BP/RP spectra |
| `absmag_h_gspphot_lower` | float | mag | stat.value;phys.magAbs;em.opt | Lower confidence level (16%) of absolute magnitude in 2MASS H band from GSP-Phot Aeneas best library using BP/RP spectra |
| `absmag_h_gspphot_upper` | float | mag | stat.value;phys.magAbs;em.opt | Upper confidence level (84%) of absolute magnitude in 2MASS H band from GSP-Phot Aeneas best library using BP/RP spectra |
| `absmag_j_gspphot_lower` | float | mag | stat.value;phys.magAbs;em.opt | Lower confidence level (16%) of absolute magnitude in 2MASS J band from GSP-Phot Aeneas best library using BP/RP spectra |
| `absmag_ks_gspphot` | float | mag | phys.magAbs;em.opt | Absolute magnitude in 2MASS Ks band from GSP-Phot Aeneas best library using BP/RP spectra |
| `absmag_ks_gspphot_upper` | float | mag | stat.value;phys.magAbs;em.opt | Upper confidence level (84%) of absolute magnitude in 2MASS Ks band from GSP-Phot Aeneas best library using BP/RP spectra |
| `absmag_w1_gspphot_lower` | float | mag | stat.value;phys.magAbs;em.opt | Lower confidence level (16%) of absolute magnitude in WISE W1 band from GSP-Phot Aeneas best library using BP/RP spectra |
| `absmag_w1_gspphot_upper` | float | mag | stat.value;phys.magAbs;em.opt | Upper confidence level (84%) of absolute magnitude in WISE W1 band from GSP-Phot Aeneas best library using BP/RP spectra |
| `absmag_w2_gspphot_lower` | float | mag | stat.value;phys.magAbs;em.opt | Lower confidence level (16%) of absolute magnitude in WISE W2 band from GSP-Phot Aeneas best library using BP/RP spectra |
| `age_gspphot_lower` | float | Gyr | stat.value;time.age | Lower confidence level (16%) of age from GSP-Phot Aeneas best library using BP/RP spectra |
| `ag_gspphot` | float | mag | phys.absorption;em.opt | Extinction in G band from GSP-Phot Aeneas best library using BP/RP spectra |
| `ag_gspphot_lower` | float | mag | stat.value;phys.absorption;em.opt | Lower confidence level (16%) of extinction in G band from GSP-Phot Aeneas best library using BP/RP spectra |
| `ah_gspphot` | float | mag | phys.absorption;em.opt | Extinction in 2MASS H band from GSP-Phot Aeneas best library using BP/RP spectra |
| `ah_gspphot_upper` | float | mag | stat.value;phys.absorption;em.opt | Upper confidence level (84%) of extinction in 2MASS H band from GSP-Phot Aeneas best library using BP/RP spectra |
| `aj_gspphot_lower` | float | mag | stat.value;phys.absorption;em.opt | Lower confidence level (16%) of extinction in 2MASS J band from GSP-Phot Aeneas best library using BP/RP spectra |
| `aj_gspphot_upper` | float | mag | stat.value;phys.absorption;em.opt | Upper confidence level (84%) of extinction in 2MASS J band from GSP-Phot Aeneas best library using BP/RP spectra |
| `aks_gspphot_lower` | float | mag | stat.value;phys.absorption;em.opt | Lower confidence level (16%) of extinction in 2MASS Ks band from GSP-Phot Aeneas best library using BP/RP spectra |
| `arp_gspphot` | float | mag | phys.absorption;em.opt.R | Extinction in RP band from GSP-Phot Aeneas best library using BP/RP spectra |
| `arp_gspphot_lower` | float | mag | stat.value;phys.absorption;em.opt.R | Lower confidence level (16%) of extinction in RP band from GSP-Phot Aeneas best library using BP/RP spectra |
| `av_gspphot` | float | mag | phys.absorption;em.opt | Extinction in Johnson V band from GSP-Phot Aeneas best library using BP/RP spectra |
| `av_gspphot_lower` | float | mag | stat.value;phys.absorption;em.opt | Lower confidence level (16%) of extinction in Johnson V band from GSP-Phot Aeneas best library using BP/RP spectra |
| `aw1_gspphot` | float | mag | phys.absorption;em.opt | Extinction in WISE W1 band from GSP-Phot Aeneas best library using BP/RP spectra |
| `aw1_gspphot_upper` | float | mag | stat.value;phys.absorption;em.opt | Upper confidence level (84%) of extinction in WISE W1 band from GSP-Phot Aeneas best library using BP/RP spectra |
| `aw2_gspphot_lower` | float | mag | stat.value;phys.absorption;em.opt | Lower confidence level (16%) of extinction in WISE W2 band from GSP-Phot Aeneas best library using BP/RP spectra |
| `aw2_gspphot_upper` | float | mag | stat.value;phys.absorption;em.opt | Upper confidence level (84%) of extinction in WISE W2 band from GSP-Phot Aeneas best library using BP/RP spectra |
| `azero_gspphot_lower` | float | mag | stat.value;phys.absorption;em.opt.V | Lower confidence level (16%) of extinction parameter from GSP-Phot Aeneas best library using BP/RP spectra |
| `distance_gspphot` | float | pc | pos.distance | Distance from GSP-Phot Aeneas best library using BP/RP spectra |
| `distance_gspphot_upper` | float | pc | stat.value;pos.distance | Upper confidence level (84%) of distance from GSP-Phot Aeneas best library using BP/RP spectra |
| `ebminv_gspphot_lower` | float | mag | stat.value;phot.color.excess;em.opt | Lower confidence level (16%) of reddening in B minus V colour from GSP-Phot Aeneas best library using BP/RP spectra |
| `ebminv_gspphot_upper` | float | mag | stat.value;phot.color.excess;em.opt | Upper confidence level (84%) of reddening in B minus V colour from GSP-Phot Aeneas best library using BP/RP spectra |
| `ebpminrp_gspphot_lower` | float | mag | stat.value;phot.color.excess;em.opt | Lower confidence level (16%) of reddening in BP minus RP colour from GSP-Phot Aeneas best library using BP/RP spectra |
| `h_alpha_lower` | float | nm | stat.error;spect.line.eqWidth | H-alpha lower confidence level estimated from XP spectra |
| `libname_gspphot` | char |  | meta.record | Name of library that achieves the highest mean log-posterior in MCMC samples and was used to derive GSP-Phot parameters in this table |
| `logg_gspphot_lower` | float | log(cm.s**-2) | stat.value;phys.gravity | Lower confidence level (16%) of surface gravity from GSP-Phot Aeneas best library using BP/RP spectra |
| `loglikelihood_gspphot` | float |  | stat.fit.goodness | Mean likelihood of MCMC of GSP-Phot Aeneas MCMC best library |
| `logpost_spread_gspphot` | float |  | stat.value | Maximum minus minimum of log-posterior throughout MCMC chain for best library |
| `mass_gspphot_lower` | float | solMass | phys.mass;stat.value | Lower confidence level (16%) of mass from GSP-Phot Aeneas best library using BP/RP spectra |
| `mcmcaccept_gspphot` | float |  | stat.value | MCMC acceptance rate of GSP-Phot Aeneas MCMC best library |
| `probability_lmc` | float |  | meta.code.status | Probability that star is a member of LMC |
| `radius_gspphot` | float | solRad | phys.size.radius | Radius from GSP-Phot Aeneas best library using BP/RP spectra |
| `radius_gspphot_upper` | float | solRad | stat.value;phys.size.radius | Upper confidence level (84%) of radius from GSP-Phot Aeneas best library using BP/RP spectra |
| `teff_gspphot` | float | K | phys.temperature.effective | Effective temperature from GSP-Phot Aeneas best library using BP/RP spectra |
| `teff_gspphot_upper` | float | K | stat.value;phys.temperature.effective | Upper confidence level (84%) of effective temperature from GSP-Phot Aeneas best library using BP/RP spectra |
| `v_r_vlos` | float | km.s**-1 | phys.veloc;pos.galactocentric | Galactocentric radial velocity using proper motions and radial velocity |
| `v_tan_vlos` | float | km.s**-1 | phys.veloc.transverse;pos.galactocentric | Galactocentric tangential velocity using proper motions and radial velocity |
| `vx_prime_vlos` | float | km.s**-1 | phys.veloc;pos.cartesian.x | In-plane Cartesian velocity in x direction using proper motions and radial velocity |
| `vy_prime` | float | km.s**-1 | phys.veloc;pos.cartesian.y | In-plane Cartesian velocity in y direction using only proper motions |
| `y_prime` | float | kpc | pos.cartesian.y | In-plane Cartesian y position |
| `nafe_lower` | float | 'dex' | stat.error;phys.abund | [Na/Fe] lower confidence level estimated from XP spectra |
| `alphafe_upper` | float | 'dex' | stat.error;phys.abund | [alpha/Fe] upper confidence level estimated from XP spectra |
| `mh_gspphot` | float | 'dex' | phys.abund.Fe | Global metallicity from GSP-Phot Aeneas best library using BP/RP spectra |
| `mgfe_lower` | float | 'dex' | stat.error;phys.abund | [Mg/Fe] lower confidence level estimated from XP spectra |
| `feh_gspphot_lower` | float | 'dex' | stat.value;phys.abund.Fe | Lower confidence level (16%) of iron abundance from GSP-Phot Aeneas best library using BP/RP spectra |
| `nafe_upper` | float | 'dex' | stat.error;phys.abund | [Na/Fe] upper confidence level estimated from XP spectra |
| `mgfe` | float | 'dex' | phys.abund | [Mg/Fe] value estimated from XP spectra |
| `cafe` | float | 'dex' | phys.abund | [Ca/Fe] value estimated from XP spectra |
| `cafe_upper` | float | 'dex' | stat.error;phys.abund | [Ca/Fe] upper confidence level estimated from XP spectra |
| `alphafe` | float | 'dex' | phys.abund | [alpha/Fe] value estimated from XP spectra |
| `nafe` | float | 'dex' | phys.abund | [Na/Fe] value estimated from XP spectra |
| `alphafe_lower` | float | 'dex' | stat.error;phys.abund | [alpha/Fe] lower confidence level estimated from XP spectra |
| `cafe_lower` | float | 'dex' | stat.error;phys.abund | [Ca/Fe] lower confidence level estimated from XP spectra |
| `feh_gspphot` | float | 'dex' | phys.abund.Fe | Iron abundance from GSP-Phot Aeneas best library using BP/RP spectra |
| `feh_gspphot_upper` | float | 'dex' | stat.value;phys.abund.Fe | Upper confidence level (84%) of iron abundance from GSP-Phot Aeneas best library using BP/RP spectra |
| `mgfe_upper` | float | 'dex' | stat.error;phys.abund | [Mg/Fe] upper confidence level estimated from XP spectra |
| `mh_gspphot_lower` | float | 'dex' | stat.value;phys.abund.Fe | Lower confidence level (16%) of global metallicity from GSP-Phot Aeneas best library using BP/RP spectra |
| `mh_gspphot_upper` | float | 'dex' | stat.value;phys.abund.Fe | Upper confidence level (84%) of global metallicity from GSP-Phot Aeneas best library using BP/RP spectra |

## gaiadr4.m31_m33_members

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `ebpminrp_gspphot_upper` | float | mag | stat.value;phot.color.excess;em.opt | Upper confidence level (84%) of reddening in BP minus RP colour from GSP-Phot Aeneas best library using BP/RP spectra |
| `av_gspphot` | float | mag | phys.absorption;em.opt | Extinction in Johnson V band from GSP-Phot Aeneas best library using BP/RP spectra |
| `logpost_spread_gspphot` | float |  | stat.value | Maximum minus minimum of log-posterior throughout MCMC chain for best library |
| `probability_m31` | float |  | meta.code.status | Probability that star is a member of M31 |
| `arp_gspphot` | float | mag | phys.absorption;em.opt.R | Extinction in RP band from GSP-Phot Aeneas best library using BP/RP spectra |
| `absmag_w2_gspphot` | float | mag | phys.magAbs;em.opt | Absolute magnitude in WISE W2 band from GSP-Phot Aeneas best library using BP/RP spectra |
| `age_gspphot` | float | Gyr | stat.value;time.age | Age from GSP-Phot Aeneas best library using BP/RP spectra |
| `absmag_g_gspphot_lower` | float | mag | stat.value;phys.magAbs;em.opt | Lower confidence level (16%) of absolute magnitude in G band from GSP-Phot Aeneas best library using BP/RP spectra |
| `azero_gspphot_lower` | float | mag | stat.value;phys.absorption;em.opt.V | Lower confidence level (16%) of extinction parameter from GSP-Phot Aeneas best library using BP/RP spectra |
| `probability_m33` | float |  | meta.code.status | Probability that star is a member of M33 |
| `aks_gspphot` | float | mag | phys.absorption;em.opt | Extinction in 2MASS Ks band from GSP-Phot Aeneas best library using BP/RP spectra |
| `mcmcaccept_gspphot` | float |  | stat.value | MCMC acceptance rate of GSP-Phot Aeneas MCMC best library |
| `vy_prime` | float | km.s**-1 | phys.veloc;pos.cartesian.y | In-plane Cartesian velocity in y direction |
| `v_tan` | float | km.s**-1 | phys.veloc.transverse;pos.galactocentric | Galactocentric tangential velocity using proper motions |
| `ebpminrp_gspphot` | float | mag | phot.color.excess;em.opt | Reddening in BP minus RP colour from GSP-Phot Aeneas best library using BP/RP spectra |
| `ag_gspphot_upper` | float | mag | stat.value;phys.absorption;em.opt | Upper confidence level (84%) of extinction in G band from GSP-Phot Aeneas best library using BP/RP spectra |
| `distance_gspphot_upper` | float | pc | stat.value;pos.distance | Upper confidence level (84%) of distance from GSP-Phot Aeneas best library using BP/RP spectra |
| `radius_gspphot_upper` | float | solRad | stat.value;phys.size.radius | Upper confidence level (84%) of radius from GSP-Phot Aeneas best library using BP/RP spectra |
| `distance_gspphot` | float | pc | pos.distance | Distance from GSP-Phot Aeneas best library using BP/RP spectra |
| `ah_gspphot_lower` | float | mag | stat.value;phys.absorption;em.opt | Lower confidence level (16%) of extinction in 2MASS H band from GSP-Phot Aeneas best library using BP/RP spectra |
| `mh_gspphot_lower` | float | 'dex' | stat.value;phys.abund.Fe | Lower confidence level (16%) of global metallicity from GSP-Phot Aeneas best library using BP/RP spectra |
| `absmag_j_gspphot_lower` | float | mag | stat.value;phys.magAbs;em.opt | Lower confidence level (16%) of absolute magnitude in 2MASS J band from GSP-Phot Aeneas best library using BP/RP spectra |
| `ah_gspphot_upper` | float | mag | stat.value;phys.absorption;em.opt | Upper confidence level (84%) of extinction in 2MASS H band from GSP-Phot Aeneas best library using BP/RP spectra |
| `aj_gspphot` | float | mag | phys.absorption;em.opt | Extinction in 2MASS J band from GSP-Phot Aeneas best library using BP/RP spectra |
| `aj_gspphot_lower` | float | mag | stat.value;phys.absorption;em.opt | Lower confidence level (16%) of extinction in 2MASS J band from GSP-Phot Aeneas best library using BP/RP spectra |
| `aj_gspphot_upper` | float | mag | stat.value;phys.absorption;em.opt | Upper confidence level (84%) of extinction in 2MASS J band from GSP-Phot Aeneas best library using BP/RP spectra |
| `aks_gspphot_upper` | float | mag | stat.value;phys.absorption;em.opt | Upper confidence level (84%) of extinction in 2MASS Ks band from GSP-Phot Aeneas best library using BP/RP spectra |
| `arp_gspphot_lower` | float | mag | stat.value;phys.absorption;em.opt.R | Lower confidence level (16%) of extinction in RP band from GSP-Phot Aeneas best library using BP/RP spectra |
| `arp_gspphot_upper` | float | mag | stat.value;phys.absorption;em.opt.R | Upper confidence level (84%) of extinction in RP band from GSP-Phot Aeneas best library using BP/RP spectra |
| `av_gspphot_upper` | float | mag | stat.value;phys.absorption;em.opt | Upper confidence level (84%) of extinction in Johnson V band from GSP-Phot Aeneas best library using BP/RP spectra |
| `aw1_gspphot` | float | mag | phys.absorption;em.opt | Extinction in WISE W1 band from GSP-Phot Aeneas best library using BP/RP spectra |
| `aw2_gspphot` | float | mag | phys.absorption;em.opt | Extinction in WISE W2 band from GSP-Phot Aeneas best library using BP/RP spectra |
| `source_id` | long |  | meta.id;meta.main | Unique source identifier |
| `absmag_w1_gspphot_upper` | float | mag | stat.value;phys.magAbs;em.opt | Upper confidence level (84%) of absolute magnitude in WISE W1 band from GSP-Phot Aeneas best library using BP/RP spectra |
| `loglikelihood_gspphot` | float |  | stat.fit.goodness | Mean likelihood of MCMC of GSP-Phot Aeneas MCMC best library |
| `absmag_w2_gspphot_upper` | float | mag | stat.value;phys.magAbs;em.opt | Upper confidence level (84%) of absolute magnitude in WISE W2 band from GSP-Phot Aeneas best library using BP/RP spectra |
| `logg_gspphot_lower` | float | log(cm.s**-2) | stat.value;phys.gravity | Lower confidence level (16%) of surface gravity from GSP-Phot Aeneas best library using BP/RP spectra |
| `absmag_w1_gspphot` | float | mag | phys.magAbs;em.opt | Absolute magnitude in WISE W1 band from GSP-Phot Aeneas best library using BP/RP spectra |
| `ag_gspphot` | float | mag | phys.absorption;em.opt | Extinction in G band from GSP-Phot Aeneas best library using BP/RP spectra |
| `mass_gspphot` | float | solMass | phys.mass | Mass from GSP-Phot Aeneas best library using BP/RP spectra |
| `av_gspphot_lower` | float | mag | stat.value;phys.absorption;em.opt | Lower confidence level (16%) of extinction in Johnson V band from GSP-Phot Aeneas best library using BP/RP spectra |
| `azero_gspphot` | float | mag | phys.absorption;em.opt.V | Extinction parameter from GSP-Phot Aeneas best library using BP/RP spectra |
| `aks_gspphot_lower` | float | mag | stat.value;phys.absorption;em.opt | Lower confidence level (16%) of extinction in 2MASS Ks band from GSP-Phot Aeneas best library using BP/RP spectra |
| `aw1_gspphot_upper` | float | mag | stat.value;phys.absorption;em.opt | Upper confidence level (84%) of extinction in WISE W1 band from GSP-Phot Aeneas best library using BP/RP spectra |
| `absmag_ks_gspphot` | float | mag | phys.magAbs;em.opt | Absolute magnitude in 2MASS Ks band from GSP-Phot Aeneas best library using BP/RP spectra |
| `teff_gspphot` | float | K | phys.temperature.effective | Effective temperature from GSP-Phot Aeneas best library using BP/RP spectra |
| `abp_gspphot` | float | mag | phys.absorption;em.opt.B | Extinction in BP band from GSP-Phot Aeneas best library using BP/RP spectra |
| `teff_gspphot_upper` | float | K | stat.value;phys.temperature.effective | Upper confidence level (84%) of effective temperature from GSP-Phot Aeneas best library using BP/RP spectra |
| `absmag_h_gspphot_lower` | float | mag | stat.value;phys.magAbs;em.opt | Lower confidence level (16%) of absolute magnitude in 2MASS H band from GSP-Phot Aeneas best library using BP/RP spectra |
| `x_prime` | float | kpc | pos.cartesian.x | In-plane Cartesian x position |
| `aw1_gspphot_lower` | float | mag | stat.value;phys.absorption;em.opt | Lower confidence level (16%) of extinction in WISE W1 band from GSP-Phot Aeneas best library using BP/RP spectra |
| `abp_gspphot_lower` | float | mag | stat.value;phys.absorption;em.opt.B | Lower confidence level (16%) of extinction in BP band band from GSP-Phot Aeneas best library using BP/RP spectra |
| `abp_gspphot_upper` | float | mag | stat.value;phys.absorption;em.opt.B | Upper confidence level (84%) of extinction in BP band from GSP-Phot Aeneas best library using BP/RP spectra |
| `absmag_g_gspphot` | float | mag | phys.magAbs;em.opt | Absolute magnitude in G band from GSP-Phot Aeneas best library using BP/RP spectra |
| `absmag_g_gspphot_upper` | float | mag | stat.value;phys.magAbs;em.opt | Upper confidence level (84%) of absolute magnitude G band from GSP-Phot Aeneas best library using BP/RP spectra |
| `absmag_h_gspphot` | float | mag | phys.magAbs;em.opt | Absolute magnitude in 2MASS H band from GSP-Phot Aeneas best library using BP/RP spectra |
| `absmag_h_gspphot_upper` | float | mag | stat.value;phys.magAbs;em.opt | Upper confidence level (84%) of absolute magnitude in 2MASS H band from GSP-Phot Aeneas best library using BP/RP spectra |
| `absmag_j_gspphot` | float | mag | phys.magAbs;em.opt | Absolute magnitude in 2MASS J band from GSP-Phot Aeneas best library using BP/RP spectra |
| `absmag_j_gspphot_upper` | float | mag | stat.value;phys.magAbs;em.opt | Upper confidence level (84%) of absolute magnitude in 2MASS J band from GSP-Phot Aeneas best library using BP/RP spectra |
| `absmag_ks_gspphot_lower` | float | mag | stat.value;phys.magAbs;em.opt | Lower confidence level (16%) of absolute magnitude in 2MASS Ks band from GSP-Phot Aeneas best library using BP/RP spectra |
| `absmag_ks_gspphot_upper` | float | mag | stat.value;phys.magAbs;em.opt | Upper confidence level (84%) of absolute magnitude in 2MASS Ks band from GSP-Phot Aeneas best library using BP/RP spectra |
| `absmag_w1_gspphot_lower` | float | mag | stat.value;phys.magAbs;em.opt | Lower confidence level (16%) of absolute magnitude in WISE W1 band from GSP-Phot Aeneas best library using BP/RP spectra |
| `absmag_w2_gspphot_lower` | float | mag | stat.value;phys.magAbs;em.opt | Lower confidence level (16%) of absolute magnitude in WISE W2 band from GSP-Phot Aeneas best library using BP/RP spectra |
| `age_gspphot_lower` | float | Gyr | stat.value;time.age | Lower confidence level (16%) of age from GSP-Phot Aeneas best library using BP/RP spectra |
| `age_gspphot_upper` | float | Gyr | stat.value;time.age | Upper confidence level (84%) of age from GSP-Phot Aeneas best library using BP/RP spectra |
| `ag_gspphot_lower` | float | mag | stat.value;phys.absorption;em.opt | Lower confidence level (16%) of extinction in G band from GSP-Phot Aeneas best library using BP/RP spectra |
| `ah_gspphot` | float | mag | phys.absorption;em.opt | Extinction in 2MASS H band from GSP-Phot Aeneas best library using BP/RP spectra |
| `aw2_gspphot_lower` | float | mag | stat.value;phys.absorption;em.opt | Lower confidence level (16%) of extinction in WISE W2 band from GSP-Phot Aeneas best library using BP/RP spectra |
| `aw2_gspphot_upper` | float | mag | stat.value;phys.absorption;em.opt | Upper confidence level (84%) of extinction in WISE W2 band from GSP-Phot Aeneas best library using BP/RP spectra |
| `azero_gspphot_upper` | float | mag | stat.value;phys.absorption;em.opt.V | Upper confidence level (84%) of extinction parameter from GSP-Phot Aeneas best library using BP/RP spectra |
| `distance_gspphot_lower` | float | pc | stat.value;pos.distance | Lower confidence level (16%) of distance from GSP-Phot Aeneas best library using BP/RP spectra |
| `ebminv_gspphot` | float | mag | phot.color.excess;em.opt | Reddening in B minus V colour from GSP-Phot Aeneas best library using BP/RP spectra |
| `ebminv_gspphot_lower` | float | mag | stat.value;phot.color.excess;em.opt | Lower confidence level (16%) of reddening in B minus V colour from GSP-Phot Aeneas best library using BP/RP spectra |
| `ebminv_gspphot_upper` | float | mag | stat.value;phot.color.excess;em.opt | Upper confidence level (84%) of reddening in B minus V colour from GSP-Phot Aeneas best library using BP/RP spectra |
| `ebpminrp_gspphot_lower` | float | mag | stat.value;phot.color.excess;em.opt | Lower confidence level (16%) of reddening in BP minus RP colour from GSP-Phot Aeneas best library using BP/RP spectra |
| `feh_gspphot_lower` | float | 'dex' | stat.value;phys.abund.Fe | Lower confidence level (16%) of iron abundance from GSP-Phot Aeneas best library using BP/RP spectra |
| `libname_gspphot` | char |  | meta.record | Name of library that achieves the highest mean log-posterior in MCMC samples and was used to derive GSP-Phot parameters in this table |
| `logg_gspphot` | float | log(cm.s**-2) | phys.gravity | Surface gravity from GSP-Phot Aeneas best library using BP/RP spectra |
| `logg_gspphot_upper` | float | log(cm.s**-2) | stat.value;phys.gravity | Upper confidence level (84%) of surface gravity from GSP-Phot Aeneas best library using BP/RP spectra |
| `logposterior_gspphot` | float |  | stat.fit.goodness | Mean log-posterior of MCMC of GSP-Phot Aeneas MCMC best library |
| `mass_gspphot_lower` | float | solMass | phys.mass;stat.value | Lower confidence level (16%) of mass from GSP-Phot Aeneas best library using BP/RP spectra |
| `mass_gspphot_upper` | float | solMass | phys.mass;stat.value | Upper confidence level (84%) of mass from GSP-Phot Aeneas best library using BP/RP spectra |
| `mh_gspphot` | float | 'dex' | phys.abund.Fe | Global metallicity from GSP-Phot Aeneas best library using BP/RP spectra |
| `mh_gspphot_upper` | float | 'dex' | stat.value;phys.abund.Fe | Upper confidence level (84%) of global metallicity from GSP-Phot Aeneas best library using BP/RP spectra |
| `radius_gspphot` | float | solRad | phys.size.radius | Radius from GSP-Phot Aeneas best library using BP/RP spectra |
| `radius_gspphot_lower` | float | solRad | stat.value;phys.size.radius | Lower confidence level (16%) of radius from GSP-Phot Aeneas best library using BP/RP spectra |
| `teff_gspphot_lower` | float | K | stat.value;phys.temperature.effective | Lower confidence level (16%) of effective temperature from GSP-Phot Aeneas best library using BP/RP spectra |
| `v_r` | float | km.s**-1 | phys.veloc;pos.galactocentric | Galactocentric radial velocity using proper motions |
| `vx_prime` | float | km.s**-1 | phys.veloc;pos.cartesian.x | In-plane Cartesian velocity in x direction |
| `y_prime` | float | kpc | pos.cartesian.y | In-plane Cartesian y position |
| `feh_gspphot_upper` | float | 'dex' | stat.value;phys.abund.Fe | Upper confidence level (84%) of iron abundance from GSP-Phot Aeneas best library using BP/RP spectra |
| `feh_gspphot` | float | 'dex' | phys.abund.Fe | Iron abundance from GSP-Phot Aeneas best library using BP/RP spectra |

## gaiadr4.nearest_stars_dynamics

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `gal_vel_v` | double | km.s**-1 | phys.veloc;pos.cartesian.y;pos.galactic | Galactic V velocity |
| `gal_w_error` | float | pc | stat.error;pos.cartesian.z;pos.galactic | Standard error on the Galactic w coordinate |
| `rv_spect_stat_error` | float | km.s**-1 | stat.error;spect.dopplerVeloc.opt | Statistical error of the spectroscopic radial velocity |
| `dec_error` | float | mas | stat.error;pos.eq.dec | Standard error of declination |
| `jerk_tan_error` | float | mas.yr**-3 | stat.error | Standard error on the time derivative acceleration in tangential direction |
| `accel_spect` | double | m.s**-1.yr**-1 | phys.acceleration | Radial acceleration from spectroscopic radial velocity time series |
| `accel_tan_linear_error` | float | m.s**-1.yr**-1 | stat.error;phys.acceleration | Standard error on the linear acceleration in tangential direction |
| `dec` | double | deg | pos.eq.dec;meta.main | Declination |
| `ra_error` | float | mas | stat.error;pos.eq.ra | Standard error of right ascension |
| `gof` | float |  | stat.fit.goodness | Goodness-of-fit statistic of the solution |
| `pmra_error` | float | mas.yr**-1 | stat.error;pos.pm;pos.eq.ra | Standard error of proper motion in Right Ascension direction |
| `pmdec` | double | mas.yr**-1 | pos.pm;pos.eq.dec | Proper motion in Declination direction |
| `pmra` | double | mas.yr**-1 | pos.pm;pos.eq.ra | Proper motion in Right Ascension direction |
| `pmdec_error` | float | mas.yr**-1 | stat.error;pos.pm;pos.eq.dec | Standard error of proper motion in Declination direction |
| `ref_epoch` | double | yr | meta.ref;time.epoch | Reference epoch |
| `ra` | double | deg | pos.eq.ra;meta.main | Right Ascension |
| `accel_ra_snr` | float |  | phys.acceleration | Signal-to-noise ratio of the acceleration in RA |
| `jerk_ra_snr` | float |  | phys.acceleration | Signal-to-noise ratio of the jerk in RA |
| `rv_astrom` | double | km.s**-1 | spect.dopplerVeloc.opt | Astrometric radial velocity |
| `tentative_parallax_bias_error` | float | mas | stat.error.sys;pos.parallax.trig | Standard error of the parallax bias correction |
| `rv_astrom_error` | float | km.s**-1 | spect.dopplerVeloc.opt | Standard error on astrometric radial velocity |
| `hg_pma_dec` | double | mas.yr**-1 | pos.pm;pos.eq.dec;arith.diff | Hipparcos2-Gaia DR4 proper motion anomaly in Dec |
| `distance_pc_error` | float | pc | pos.distance | Standard error of distance |
| `jerk_ra_linear` | double | m.s**-1.yr**-2 | phys.acceleration | Linear jerk in RA direction |
| `rv_ref` | char |  | meta.ref | Reference of spectroscopic radial velocity measurements |
| `accel_dec_linear` | double | m.s**-1.yr**-1 | phys.acceleration | Linear acceleration in Dec direction |
| `pm_error` | float | mas.yr**-1 | pos.pm;pos.eq | Standard error of pm |
| `gal_w` | double | pc | pos.cartesian.z;pos.galactic | Galactic w coordinate |
| `sptype_ref` | char |  | meta.ref | Reference for the stellar type |
| `conv_shift` | double | km.s**-1 | spect.dopplerVeloc.opt;arith.diff | Convective shift radial velocity correction |
| `n_rv_spec` | int |  | meta.number | Number of spectroscopic radial velocity measurements |
| `k_mag` | float | mag | phot.mag;em.opt | 2MASS K-band magnitude |
| `hg_pmra_error` | float | mas.yr**-1 | stat.error;pos.pm;pos.eq.ra | Standard error on Hipparcos2-Gaia DR4 proper motion in RA |
| `conv_shift_error` | float | km.s**-1 | stat.error;spect.dopplerVeloc.opt;arith.diff | Convective shift radial velocity correction uncertainty |
| `multiplicity` | int |  | meta.code.multip | Stellar system multiplicity |
| `gliese` | char |  | meta.id.cross | Gliese catalog source name |
| `mass` | double | solMass | phys.mass | Object mass |
| `chi2_hip` | float |  | stat.fit.chi2 | Reduced chi2 for the Hipparcos astrometry |
| `accel_dec_snr` | float |  | phys.acceleration | Signal-to-noise ratio of the acceleration in Dec |
| `dr3_source_id` | long |  | meta.id.cross | Source identifier in Gaia DR3 |
| `simbad` | char |  | meta.ref | SIMBAD source name |
| `gal_vel_u_error` | float | km.s**-1 | stat.error;phys.veloc;pos.cartesian.x;pos.galactic | Standard error on the Galactic U velocity |
| `distance_pc` | double | pc | pos.distance | Source distance |
| `chi2_dr4` | float |  | stat.fit.chi2 | Reduced chi2 for the Gaia DR4 epoch astrometry data |
| `persp_accel_rv_error` | float | m.s**-1.yr**-1 | stat.error;phys.acceleration | Standard error on the radial velocity perspective acceleration |
| `accel_ra` | double | mas.yr**-2 | phys.acceleration | Acceleration in RA |
| `common_name` | char |  | meta.id | Common name source designation |
| `gal_vel_v_error` | float | km.s**-1 | stat.error;phys.veloc;pos.cartesian.y;pos.galactic | Standard error on the Galactic V velocity |
| `teff` | double | K | phys.temperature.effective | Object effective temperature |
| `jerk_dec_linear_error` | float | m.s**-1.yr**-2 | stat.error;phys.acceleration | Standard error on the linear jerk in Dec direction |
| `accel_tan` | double | mas.yr**-2 | phys.acceleration | Acceleration in tangential direction |
| `jerk_ra_error` | float | mas.yr**-3 | stat.error | Standard error of Time derivative of the acceleration in RA |
| `sys` | int |  | meta.id | Stellar system number |
| `persp_accel_ra_error` | float | mas.yr**-2 | stat.error;phys.acceleration | Standard error on the perspective acceleration in RA |
| `grav_shift` | double | km.s**-1 | spect.dopplerVeloc.opt;arith.diff | Gravitational shift radial velocity correction |
| `jerk_ra` | double | mas.yr**-3 | arith.rate;phys.acceleration | Time derivative of the acceleration in RA |
| `hg_pma_norm` | double | mas.yr**-1 | pos.pm;arith.diff | Total Hipparcos2-Gaia DR4 proper motion anomaly |
| `derivative_distance_error` | float | AU.yr**-1 | stat.error | Standard error on the time derivative of the distance |
| `persp_accel_dec_error` | float | mas.yr**-2 | stat.error;phys.acceleration | Standard error on the perspective acceleration in Dec |
| `hg_pma_ra` | double | mas.yr**-1 | pos.pm;pos.eq.ra;arith.diff | Hipparcos2-Gaia DR4 proper motion anomaly in RA |
| `derivative_parallax_error` | float | mas.yr**-1 | stat.error | Standard error on the time derivative of the parallax |
| `pm` | double | mas.yr**-1 | pos.pm;pos.eq | Total proper motion |
| `astrometric_n_obs` | int |  | meta.number | Number of Gaia CCD measurement included in fit |
| `accel_spect_error` | float | m.s**-1.yr**-1 | stat.error;phys.acceleration | Standard error on radial acceleration |
| `pseudocolour_error` | float | um**-1 | stat.error;em.wavenumber | Standard error of the pseudocolour of the source |
| `designation` | char |  | meta.id;meta.main | Unique source designation |
| `persp_accel_rv` | double | m.s**-1.yr**-1 | phys.acceleration | Radial velocity perspective acceleration |
| `rv_spect_sys_error` | float | km.s**-1 | stat.error.sys;spect.dopplerVeloc.opt | Systematic error of the radial velocity |
| `accel_tan_error` | float | mas.yr**-2 | stat.error;phys.acceleration | Standard error on the acceleration in tangential direction |
| `gal_vel_w` | double | km.s**-1 | phys.veloc;pos.cartesian.z;pos.galactic | Galactic W velocity |
| `hg_pma_norm_error` | float | mas.yr**-1 | stat.error;pos.pm;arith.diff | Standard error on total Hipparcos2-Gaia DR4 proper motion anomaly |
| `vtan_error` | float | km.s**-1 | stat.error;phys.veloc.transverse | Standard error of linear tangential source velocity |
| `j_mag` | float | mag | phot.mag;em.opt | 2MASS J-band magnitude |
| `g_mag` | float | mag | phot.mag;em.opt | G-band mean magnitude |
| `persp_accel_tan_error` | float | mas.yr**-2 | stat.error;phys.acceleration | Standard error on the perspective acceleration in tangential direction |
| `rp_mag` | float | mag | phot.mag;em.opt.R | Integrated RP mean magnitude |
| `accel_dec_linear_error` | float | m.s**-1.yr**-1 | stat.error;phys.acceleration | Standard error on the linear acceleration in Dec direction |
| `gal_u_error` | float | pc | stat.error;pos.cartesian.x;pos.galactic | Standard error on the Galactic u coordinate |
| `model_type` | char |  | meta.code.class | Type of astrometric model |
| `mass_error` | float | solMass | stat.error;phys.mass | Object mass uncertainty |
| `jerk_dec_linear` | double | m.s**-1.yr**-2 | phys.acceleration | Linear jerk in Dec direction |
| `astrometric_jitter` | float | mas | stat.fit.param | Astrometric jitter term |
| `radius_error` | float | solRad | stat.error;phys.size.radius | Object radius uncertainty |
| `hg_pmdec_error` | float | mas.yr**-1 | stat.error;pos.pm;pos.eq.dec | Standard error on Hipparcos2-Gaia DR4 proper motion in Dec |
| `h_mag` | float | mag | phot.mag;em.opt | 2MASS H-band magnitude |
| `hg_pma_dec_error` | float | mas.yr**-1 | stat.error;pos.pm;pos.eq.dec;arith.diff | Standard error on Hipparcos2-Gaia DR4 proper motion anomaly in Dec |
| `derivative_parallax` | double | mas.yr**-1 | arith.rate;pos.parallax | Time derivative of parallax |
| `gal_v_error` | float | pc | stat.error;pos.cartesian.y;pos.galactic | Standard error on the Galactic v coordinate |
| `teff_error` | float | K | stat.error;phys.temperature.effective | Object effective temperature uncertainty |
| `sptype` | char |  | src.spType | Spectral type |
| `vtan` | double | km.s**-1 | phys.veloc.transverse | Linear tangential source velocity |
| `jerk_dec_error` | float | mas.yr**-3 | stat.error | Standard error of time derivative of the acceleration in Dec |
| `accel_dec_error` | float | mas.yr**-2 | stat.error;phys.acceleration | Standard error of acceleration in Dec |
| `gal_v` | double | pc | pos.cartesian.y;pos.galactic | Galactic v coordinate |
| `hip` | int |  | meta.id.cross | Hipparcos catalog source number |
| `pseudocolour` | double | um**-1 | em.wavenumber | Astrometrically estimated pseudocolour of the source |
| `persp_accel_tan` | double | mas.yr**-2 | phys.acceleration | Perspective acceleration in tangential direction |
| `bp_rp` | float | mag | phot.color;em.opt.B;em.opt.R | BP - RP colour |
| `gal_vel_w_error` | float | km.s**-1 | stat.error;phys.veloc;pos.cartesian.z;pos.galactic | Standard error on the Galactic W velocity |
| `jerk_dec` | double | mas.yr**-3 | arith.rate;phys.acceleration | Time derivative of the jerk in Dec |
| `jerk_dec_snr` | float |  | phys.acceleration | Signal-to-noise ratio of the jerk in Dec |
| `accel_dec` | double | mas.yr**-2 | phys.acceleration | Acceleration in Dec |
| `hg_pma_ra_error` | float | mas.yr**-1 | stat.error;pos.pm;pos.eq.ra;arith.diff | Standard error on Hipparcos2-Gaia DR4 proper motion anomaly in RA |
| `accel_ra_error` | float | mas.yr**-2 | stat.error;phys.acceleration | Standard error of acceleration in RA |
| `rv_spect_tot_error` | float | km.s**-1 | stat.error;spect.dopplerVeloc.opt | Total error of the radial velocity |
| `mass_ref` | char |  | meta.ref | Object mass reference |
| `jerk_ra_linear_error` | float | m.s**-1.yr**-2 | stat.error;phys.acceleration | Standard error on the linear jerk in RA direction |
| `objtype` | char |  | meta.code.class | Object stellar type |
| `grav_shift_error` | float | km.s**-1 | stat.error;spect.dopplerVeloc.opt;arith.diff | Gravitational shift radial velocity correction uncertainty |
| `accel_ra_linear` | double | m.s**-1.yr**-1 | phys.acceleration | Linear acceleration in RA direction |
| `persp_accel_ra` | double | mas.yr**-2 | phys.acceleration | Perspective acceleration in RA |
| `hg_pma_snr` | float |  | stat.snr | Signal-to-noise ratio of total Hipparcos2-Gaia DR4 proper motion anomaly |
| `rv_spect` | double | km.s**-1 | spect.dopplerVeloc.opt | Spectroscopic radial velocity |
| `hg_pmdec` | double | mas.yr**-1 | pos.pm;pos.eq.dec | Hipparcos2-Gaia DR4 proper motion in Dec |
| `gal_u` | double | pc | pos.cartesian.x;pos.galactic | Galactic u coordinate |
| `parallax` | double | mas | pos.parallax.trig | Bias-corrected parallax |
| `jerk_tan_linear` | double | m.s**-1.yr**-2 | arith.rate;phys.acceleration | Linear time derivative of acceleration in tangential direction |
| `correlations` | float |  | stat.correlation | Vector form of the upper triangle of the correlation matrix (column-major ordered) |
| `gal_vel_u` | double | km.s**-1 | phys.veloc;pos.cartesian.x;pos.galactic | Galactic U velocity |
| `hg_pmra` | double | mas.yr**-1 | pos.pm;pos.eq.ra | Hipparcos2-Gaia DR4 proper motion in RA |
| `tentative_parallax_bias` | double | mas | stat.error.sys;pos.parallax.trig | Parallax bias correction |
| `jerk_tan` | double | mas.yr**-3 | arith.rate;phys.acceleration | Time derivative of acceleration in tangential direction |
| `persp_accel_dec` | double | mas.yr**-2 | phys.acceleration | Perspective acceleration in Dec |
| `derivative_distance` | double | AU.yr**-1 | arith.rate;pos.distance | Time derivative of the distance |
| `persp_accel_tan_linear` | double | m.s**-1.yr**-1 | phys.acceleration | Linear perspective acceleration in tangential direction |
| `chi2` | float |  | stat.fit.chi2 | Reduced chi2 of the astrometric fit |
| `radius_ref` | char |  | meta.ref | Object radius reference |
| `jerk_tan_snr` | float |  | phys.acceleration | Signal-to-noise ratio of the jerk in tangential direction |
| `rv_spect_type` | char |  | meta.record | Spectroscopic radial velocity type |
| `source_id` | long |  | meta.id | Unique source identifier |
| `accel_tan_linear` | double | m.s**-1.yr**-1 | phys.acceleration | Linear acceleration in tangential direction |
| `accel_tan_snr` | float |  | phys.acceleration | Signal-to-noise ratio of the acceleration in tangential direction |
| `radius` | double | solRad | phys.size.radius | Object radius |
| `accel_ra_linear_error` | float | m.s**-1.yr**-1 | stat.error;phys.acceleration | Standard error on the linear acceleration in RA direction |
| `bp_mag` | float | mag | phot.mag;em.opt.B | Integrated BP mean magnitude |
| `jerk_tan_linear_error` | float | m.s**-1.yr**-2 | stat.error | Standard error on the linear time derivative acceleration in tangential direction |
| `parallax_error` | float | mas | stat.error;pos.parallax.trig | Standard error of parallax |
| `persp_accel_tan_linear_error` | float | m.s**-1.yr**-1 | stat.error;phys.acceleration | Standard error on the linear perspective acceleration in tangential direction |
| `teff_ref` | char |  | meta.ref | Object effective temperature reference |

## gaiadr4.nss_acceleration_astro

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `correlations` | float |  | stat.correlation | Vector form of the upper triangle of the correlation matrix |
| `astrometric_n_obs_al` | int |  | meta.number | Total astrometric CCD observations in AL considered |
| `solution_type` | char |  | meta.note | NSS model adopted |
| `rv_used_in_astrometry` | float | km.s**-1 | spect.dopplerVeloc.opt;em.opt.I | Assumed radial velocity of the source used in the astrometric solution |
| `pmra` | double | mas.yr**-1 | pos.pm;pos.eq.ra | Proper motion in right ascension direction |
| `dec_error` | float | mas | stat.error;pos.eq.dec | Standard error of declination |
| `ra_error` | float | mas | stat.error;pos.eq.ra | Standard error of right ascension |
| `pmdec` | double | mas.yr**-1 | pos.pm;pos.eq.dec | Proper motion in declination direction |
| `pmdec_error` | float | mas.yr**-1 | stat.error;pos.pm;pos.eq.dec | Standard error of proper motion in declination direction |
| `pmra_error` | float | mas.yr**-1 | stat.error;pos.pm;pos.eq.ra | Standard error of proper motion in right ascension direction |
| `dec` | double | deg | pos.eq.dec;meta.main | Declination |
| `ra` | double | deg | pos.eq.ra;meta.main | Right ascension |
| `derivative_acceleration_ra_error` | float | mas.yr**-3 | stat.error;phys.acceleration | Standard error of Time derivative of the acceleration in RA |
| `astrometric_excess_noise` | float | mas | stat.value | Rescaled Excess noise of the source |
| `derivative_acceleration_ra` | double | mas.yr**-3 | phys.acceleration | Time derivative of the accel. in RA |
| `acceleration_rho_error` | float |  | stat.fit.param;phys.acceleration | Standard error of the coefficient relating, at catalogue epoch, the radius vector to the acceleration |
| `ruwe` | float |  | stat.error | Renormalised unit weight error |
| `rv_used` | short |  | meta.code.status | Availability and use of radial velocity |
| `derivative_acceleration_dec` | double | mas.yr**-3 | phys.acceleration | Time derivative of the accel. in DEC |
| `d_ra_var_bary` | double | mas | pos.angDistance | Offset in RA of the variable star with respect to the barycentre |
| `astrometric_jitter` | float | mas | stat.fit.param | Uncorrelated astrometric jitter term |
| `derivative_acceleration_dec_var` | double | mas.yr**-3 | stat.fit.param;phys.acceleration | Time derivative of the acceleration of the variable star in DEC |
| `derivative_acceleration_ra_var_error` | float | mas.yr**-3 | stat.fit.param;phys.acceleration | Standard error of Time derivative of the acceleration of the variable star in RA |
| `pseudocolour` | double | um**-1 | em.wavenumber | Astrometrically determined pseudo-colour of the source |
| `astrometric_n_good_obs_al` | int |  | meta.number | Total astrometric CCD observations in AL actually used |
| `acceleration_ra_error` | float | mas.yr**-2 | stat.error;phys.acceleration | Standard error of Acceleration in RA |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `astrometric_sigma5d_max` | float |  | stat;pos.errorEllipse | The longest semi-major axis of the 5-d error ellipsoid |
| `d_ra_var_bary_error` | float | mas | stat.error;pos.angDistance | Standard error of Offset in RA of the variable star with respect to the barycentre |
| `flux_factor_cms_vim` | double |  | phot.flux;arith.ratio | Fcms / <Fg> flux factor |
| `pm_dec_var_bary` | double | mas.yr**-1 | pos.pm;pos.eq.dec | Proper motion of the variable star in DEC with respect to the barycentre |
| `pm_ra_var_bary` | double | mas.yr**-1 | pos.pm;pos.eq.ra | Proper motion of the variable star in RA with respect to the barycentre |
| `astrometric_chi2_al` | float |  | stat.fit.chi2 | AL chi-square value |
| `matched_observations_used` | short |  | meta.number | Matched FOV transits used in the AGIS solution |
| `flags` | long |  | meta.code.qual | Quality flag for the achieved NSS solution |
| `gof` | float |  | stat.fit.goodness | Goodness of fit in the Hipparcos sense |
| `derivative_acceleration_ra_var` | double | mas.yr**-3 | stat.fit.param;phys.acceleration | Time derivative of the acceleration of the variable star in RA |
| `significance` | float |  | stat.fit.param | The significance of the solution (i.e. how worth keeping a model is) |
| `obj_func_value` | float |  | stat.fit.param | Value of the objective function at the solution |
| `tuwe` | float |  | stat.error | Transit unit-weight error |
| `visibility_periods_available` | short |  | meta.number | Number of visibility periods available |
| `pseudocolour_error` | float | um**-1 | stat.error;em.wavenumber | Standard error of the pseudo-colour of the source |
| `d_dec_var_bary` | double | mas | pos.angDistance | Offset in DEC of the variable star with respect to the barycentre |
| `acceleration_dec` | double | mas.yr**-2 | phys.acceleration | Acceleration in DEC |
| `visibility_periods_used` | short |  | meta.number | Number of visibility periods used |
| `acceleration_dec_error` | float | mas.yr**-2 | stat.error;phys.acceleration | Standard error of Acceleration in DEC |
| `blended` | short |  | meta.code.status | Source update flag indicating use of blended transits |
| `d_dec_var_bary_error` | float | mas | stat.error;pos.angDistance | Standard error of Offset in DEC of the variable star with respect to the barycentre |
| `derivative_acceleration_dec_error` | float | mas.yr**-3 | stat.error;phys.acceleration | Standard error of Time derivative of the acceleration in DEC |
| `derivative_acceleration_dec_var_error` | float | mas.yr**-3 | stat.fit.param;phys.acceleration | Standard error of Time derivative of the acceleration of the variable star in DEC |
| `efficiency` | float |  | stat.fit.param | Significance of the solution (i.e. how worth keeping a model is) |
| `flux_factor_cms_vim_error` | float |  | stat.error;phot.flux | Standard error of reference flux factor |
| `nu_eff_used_in_astrometry` | float | um**-1 | em.wavenumber;em.opt | Effective wavenumber of the source used in the astrometric solution |
| `pm_dec_var_bary_error` | float | mas.yr**-1 | stat.error;pos.pm;pos.eq.dec | Standard error of Proper motion of the variable star in DEC with respect to the barycentre |
| `pm_ra_var_bary_error` | float | mas.yr**-1 | stat.error;pos.pm;pos.eq.ra | Standard error of Proper motion of the variable star in RA with respect to the barycentre |
| `ref_flux_g` | float | k'electron'.s**-1 | phot.flux;em.opt | Reference flux in the G band |
| `tuwe_uncertainty_rescaled` | boolean |  | meta.code.status | Have the transit-binned uncertainties been multiplied by the TUWE? |
| `acceleration_ra` | double | mas.yr**-2 | phys.acceleration | Acceleration in RA |
| `acceleration_rho` | double |  | stat.fit.param;phys.acceleration | Coefficient relating, at catalogue epoch, the radius vector to the acceleration |
| `parallax` | double | mas | pos.parallax.trig | Parallax |
| `parallax_error` | float | mas | stat.error;pos.parallax.trig | Standard error of parallax |
| `source_id` | long |  | meta.id;meta.main | Source Identifier |

## gaiadr4.nss_acceleration_astro_supp

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `ra` | double | deg | pos.eq.ra;meta.main | Right ascension |
| `pmra` | double | mas.yr**-1 | pos.pm;pos.eq.ra | Proper motion in right ascension direction |
| `rv_used_in_astrometry` | float | km.s**-1 | spect.dopplerVeloc.opt;em.opt.I | Assumed radial velocity of the source used in the astrometric solution |
| `pmdec` | double | mas.yr**-1 | pos.pm;pos.eq.dec | Proper motion in declination direction |
| `dec` | double | deg | pos.eq.dec;meta.main | Declination |
| `pmra_error` | float | mas.yr**-1 | stat.error;pos.pm;pos.eq.ra | Standard error of proper motion in right ascension direction |
| `dec_error` | float | mas | stat.error;pos.eq.dec | Standard error of declination |
| `pmdec_error` | float | mas.yr**-1 | stat.error;pos.pm;pos.eq.dec | Standard error of proper motion in declination direction |
| `ra_error` | float | mas | stat.error;pos.eq.ra | Standard error of right ascension |
| `parallax_error` | float | mas | stat.error;pos.parallax.trig | Standard error of parallax |
| `ref_flux_g` | float | k'electron'.s**-1 | phot.flux;em.opt | Reference flux in the G band |
| `acceleration_ra_error` | float | mas.yr**-2 | stat.error;phys.acceleration | Standard error of Acceleration in RA |
| `astrometric_n_good_obs_al` | int |  | meta.number | Total astrometric CCD observations in AL actually used |
| `parallax` | double | mas | pos.parallax.trig | Parallax |
| `d_dec_var_bary_error` | float | mas | stat.error;pos.angDistance | Standard error of Offset in DEC of the variable star with respect to the barycentre |
| `derivative_acceleration_dec_var_error` | float | mas.yr**-3 | stat.fit.param;phys.acceleration | Standard error of Time derivative of the acceleration of the variable star in DEC |
| `astrometric_sigma5d_max` | float |  | stat;pos.errorEllipse | The longest semi-major axis of the 5-d error ellipsoid |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `nu_eff_used_in_astrometry` | float | um**-1 | em.wavenumber;em.opt | Effective wavenumber of the source used in the astrometric solution |
| `efficiency` | float |  | stat.fit.param | Significance of the solution (i.e. how worth keeping a model is) |
| `derivative_acceleration_ra` | double | mas.yr**-3 | phys.acceleration | Time derivative of the accel. in RA |
| `astrometric_excess_noise` | float | mas | stat.value | Rescaled Excess noise of the source |
| `derivative_acceleration_ra_error` | float | mas.yr**-3 | stat.error;phys.acceleration | Standard error of Time derivative of the acceleration in RA |
| `correlations` | float |  | stat.correlation | Vector form of the upper triangle of the correlation matrix |
| `derivative_acceleration_ra_var_error` | float | mas.yr**-3 | stat.fit.param;phys.acceleration | Standard error of Time derivative of the acceleration of the variable star in RA |
| `pseudocolour` | double | um**-1 | em.wavenumber | Astrometrically determined pseudo-colour of the source |
| `derivative_acceleration_dec_var` | double | mas.yr**-3 | stat.fit.param;phys.acceleration | Time derivative of the acceleration of the variable star in DEC |
| `d_ra_var_bary` | double | mas | pos.angDistance | Offset in RA of the variable star with respect to the barycentre |
| `astrometric_jitter` | float | mas | stat.fit.param | Uncorrelated astrometric jitter term |
| `ruwe` | float |  | stat.error | Renormalised unit weight error |
| `derivative_acceleration_dec` | double | mas.yr**-3 | phys.acceleration | Time derivative of the accel. in DEC |
| `rv_used` | short |  | meta.code.status | Availability and use of radial velocity |
| `acceleration_rho_error` | float |  | stat.fit.param;phys.acceleration | Standard error of the coefficient relating, at catalogue epoch, the radius vector to the acceleration |
| `tuwe_uncertainty_rescaled` | boolean |  | meta.code.status | Have the transit-binned uncertainties been multiplied by the TUWE? |
| `visibility_periods_available` | short |  | meta.number | Number of visibility periods available |
| `pseudocolour_error` | float | um**-1 | stat.error;em.wavenumber | Standard error of the pseudo-colour of the source |
| `tuwe` | float |  | stat.error | Transit unit-weight error |
| `obj_func_value` | float |  | stat.fit.param | Value of the objective function at the solution |
| `significance` | float |  | stat.fit.param | The significance of the solution (i.e. how worth keeping a model is) |
| `solution_type` | char |  | meta.note | NSS model adopted |
| `derivative_acceleration_ra_var` | double | mas.yr**-3 | stat.fit.param;phys.acceleration | Time derivative of the acceleration of the variable star in RA |
| `flux_factor_cms_vim_error` | float |  | stat.error;phot.flux | Standard error of reference flux factor |
| `visibility_periods_used` | short |  | meta.number | Number of visibility periods used |
| `acceleration_ra` | double | mas.yr**-2 | phys.acceleration | Acceleration in RA |
| `acceleration_dec` | double | mas.yr**-2 | phys.acceleration | Acceleration in DEC |
| `d_dec_var_bary` | double | mas | pos.angDistance | Offset in DEC of the variable star with respect to the barycentre |
| `derivative_acceleration_dec_error` | float | mas.yr**-3 | stat.error;phys.acceleration | Standard error of Time derivative of the acceleration in DEC |
| `source_id` | long |  | meta.id;meta.main | Source Identifier |
| `pm_dec_var_bary` | double | mas.yr**-1 | pos.pm;pos.eq.dec | Proper motion of the variable star in DEC with respect to the barycentre |
| `pm_dec_var_bary_error` | float | mas.yr**-1 | stat.error;pos.pm;pos.eq.dec | Standard error of Proper motion of the variable star in DEC with respect to the barycentre |
| `flux_factor_cms_vim` | double |  | phot.flux;arith.ratio | Fcms / <Fg> flux factor |
| `acceleration_rho` | double |  | stat.fit.param;phys.acceleration | Coefficient relating, at catalogue epoch, the radius vector to the acceleration |
| `blended` | short |  | meta.code.status | Source update flag indicating use of blended transits |
| `d_ra_var_bary_error` | float | mas | stat.error;pos.angDistance | Standard error of Offset in RA of the variable star with respect to the barycentre |
| `gof` | float |  | stat.fit.goodness | Goodness of fit in the Hipparcos sense |
| `flags` | long |  | meta.code.qual | Quality flag for the achieved NSS solution |
| `matched_observations_used` | short |  | meta.number | Matched FOV transits used in the AGIS solution |
| `pm_ra_var_bary_error` | float | mas.yr**-1 | stat.error;pos.pm;pos.eq.ra | Standard error of Proper motion of the variable star in RA with respect to the barycentre |
| `astrometric_chi2_al` | float |  | stat.fit.chi2 | AL chi-square value |
| `acceleration_dec_error` | float | mas.yr**-2 | stat.error;phys.acceleration | Standard error of Acceleration in DEC |
| `astrometric_n_obs_al` | int |  | meta.number | Total astrometric CCD observations in AL considered |
| `pm_ra_var_bary` | double | mas.yr**-1 | pos.pm;pos.eq.ra | Proper motion of the variable star in RA with respect to the barycentre |

## gaiadr4.nss_masses

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `correlations` | float |  | stat.correlation | correlations |
| `m1_ref` | char |  | meta.record | Reference for the primary mass |
| `combination_method` | char |  | meta.code | Combination of NSS solutions used |
| `flag` | char |  | meta.record | Flag |
| `fluxratio` | float |  | phys.luminosity;arith.ratio | Flux ratio of the secondary to the primary in the G-band |
| `m2` | float | solMass | phys.mass | Secondary mass |
| `lowmass_candidate_hrd_proba` | float |  | stat.probability | Brown dwarf candidate mass limit probability |
| `m1_upper` | float | solMass | phys.mass;stat.value | Upper confidence level (84th percentile) of the primary mass |
| `m1` | float | solMass | phys.mass | Primary mass |
| `m2_lower` | float | solMass | phys.mass;stat.value | Lower confidence level (16th percentile) of the secondary mass |
| `source_id` | long |  | meta.id;meta.main | Unique source identifier |
| `m1_lower` | float | solMass | phys.mass;stat.value | Lower confidence level (16th percentile) of the primary mass |
| `fluxratio_upper` | float |  | stat.value;phys.luminosity;arith.ratio | Upper value of the flux ratio |
| `fluxratio_lower` | float |  | stat.value;phys.luminosity;arith.ratio | Lower value of the flux ratio |
| `exoplanet_candidate_hrd_proba` | float |  | stat.probability | Exoplanet candidate mass range probability |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `m2_upper` | float | solMass | phys.mass;stat.value | Upper confidence level (84th percentile) of the secondary mass |

## gaiadr4.nss_masses_supp

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `lowmass_candidate_hrd_proba` | float |  | stat.probability | Brown dwarf candidate mass limit probability |
| `m1_ref` | char |  | meta.record | Reference for the primary mass |
| `m2` | float | solMass | phys.mass | Secondary mass |
| `fluxratio` | float |  | phys.luminosity;arith.ratio | Flux ratio of the secondary to the primary in the G-band |
| `correlations` | float |  | stat.correlation | correlations |
| `source_id` | long |  | meta.id;meta.main | Unique source identifier |
| `m2_lower` | float | solMass | phys.mass;stat.value | Lower confidence level (16th percentile) of the secondary mass |
| `m1` | float | solMass | phys.mass | Primary mass |
| `m1_upper` | float | solMass | phys.mass;stat.value | Upper confidence level (84th percentile) of the primary mass |
| `fluxratio_lower` | float |  | stat.value;phys.luminosity;arith.ratio | Lower value of the flux ratio |
| `fluxratio_upper` | float |  | stat.value;phys.luminosity;arith.ratio | Upper value of the flux ratio |
| `m1_lower` | float | solMass | phys.mass;stat.value | Lower confidence level (16th percentile) of the primary mass |
| `combination_method` | char |  | meta.code | Combination of NSS solutions used |
| `m2_upper` | float | solMass | phys.mass;stat.value | Upper confidence level (84th percentile) of the secondary mass |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `flag` | char |  | meta.record | Flag |
| `exoplanet_candidate_hrd_proba` | float |  | stat.probability | Exoplanet candidate mass range probability |

## gaiadr4.nss_multiple_orbits

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `conf_spectro_period` | double |  | stat.probability | the confidence of the spectro period |
| `mass_function` | float | solMass | phys.mass | The mass function of the SB1 solution |
| `n_significant_periods` | int |  | meta.number | The number of significant peaks in the peridogram |
| `highest_peaks_ratio` | float |  | time.period;arith.ratio | The ratio of two highest significant peaks in the peridogram |
| `correlations` | float |  | stat.correlation | Vector form of the upper triangle of the correlation matrix |
| `solution_type` | char |  | meta.note | NSS model adopted, see on-line documentation for details |
| `subtype` | char |  | meta.note | NSS model sub-type. Bit index as text |
| `pmra_error` | float | mas.yr**-1 | stat.error;pos.pm;pos.eq.ra | Standard error of proper motion in right ascension direction |
| `ra_error` | float | mas | stat.error;pos.eq.ra | Standard error of right ascension |
| `pmra` | double | mas.yr**-1 | pos.pm;pos.eq.ra | Proper motion in right ascension direction |
| `dec_error` | float | mas | stat.error;pos.eq.dec | Standard error of declination |
| `pmdec` | double | mas.yr**-1 | pos.pm;pos.eq.dec | Proper motion in declination direction |
| `pmdec_error` | float | mas.yr**-1 | stat.error;pos.pm;pos.eq.dec | Standard error of proper motion in declination direction |
| `dec` | double | deg | pos.eq.dec;meta.main | Declination |
| `ra` | double | deg | pos.eq.ra;meta.main | Right ascension |
| `acceleration_ra_error` | float | mas.yr**-2 | stat.error;phys.acceleration | Standard error of Acceleration in RA |
| `center_of_mass_velocity_error` | float | km.s**-1 | stat.error;spect.dopplerVeloc.opt | Standard error of the velocity of the centre of mass |
| `b_thiele_innes` | double | mas | phys.angSize | Thiele-Innes element B for the first orbit |
| `derivative_acceleration_dec` | double | mas.yr**-3 | phys.acceleration | Time derivative of the accel. in DEC |
| `f_thiele_innes_error` | float | mas | stat.error;phys.angSize | Standard error of Thiele-Innes element F for the first orbit |
| `semi_amplitude_secondary_error` | float | km.s**-1 | stat.error;spect.dopplerVeloc.opt | Standard error of the semiamplitude of the radial velocity curve for second component of the inner system |
| `velocity_scan_angle_sine2` | double | km.s**-1 | stat.fit.param | Fitted sine value of the radial velocity double scan angle model |
| `n_edge_observations` | int |  | meta.number | The number of observations at the edge |
| `obj_func_value` | float |  | stat.fit.param | value of the objective function at the solution |
| `velocity_scan_angle_sine1_error` | float | km.s**-1 | stat.fit.param | Standard error of fitted sine value of the RV scan angle model |
| `semi_major_axis2_error` | float | mas | stat.error;phys.angSize.smajAxis | Standard error of Angular semi-major axis of the photocentre for the second orbit |
| `derivative_acceleration_dec_error` | float | mas.yr**-3 | stat.error;phys.acceleration | Standard error of Time derivative of the acceleration in DEC |
| `velocity_scan_angle_cosine1_error` | float | km.s**-1 | stat.fit.param | Standard error of fitted cosine value of the RV scan angle model |
| `period2_error` | float | d | stat.error;time.period | Standard error of Orbital period for the second orbit. |
| `b_thiele_innes2` | double | mas | phys.angSize | Thiele-Innes element B for the second orbit. |
| `semi_amplitude_primary2_error` | float | km.s**-1 | stat.error;spect.dopplerVeloc.opt | Standard error of the radial velocity curve of the outer system |
| `bit_index` | long |  | meta.code.status | Boolean mask for the fields in the correlation matrix |
| `a_thiele_innes2_error` | float | mas | stat.error;phys.angSize | Standard error of Thiele-Innes element A for the second orbit. |
| `n_sucessive_empty_bins` | int |  | meta.number | Split Vrads into bins and count the number of empty bins |
| `first_derivative_velocity_error` | float | km.s**-1.d**-1 | stat.error;phys.acceleration | Standard error of First order derivative of the velocity |
| `t_periastron_error` | float | d | stat.error;time.epoch | Standard error of Epoch of periastron passage for the first orbit. |
| `fourth_derivative_velocity` | double | km.s**-1.d**-4 | phys.acceleration | Fourth order derivative of the velocity |
| `rv_used` | short |  | meta.code.status | Availability and use of radial velocity |
| `significance` | float |  | stat.fit.param | The significance of the solution (i.e. how worth keeping a model is) |
| `tuwe_uncertainty_rescaled` | boolean |  | meta.code.status | Have the transit-binned uncertainties been multiplied by the TUWE? |
| `f_thiele_innes2_error` | float | mas | stat.error;phys.angSize | Standard error of Thiele-Innes element F for the second orbit. |
| `astrometric_n_good_obs_al` | int |  | meta.number | Total astrometric CCD observations in AL actually used |
| `arg_periastron_error` | float | deg | stat.error;src.orbital.periastron | Standard error of Argument of periastron |
| `pos_ascending_node2_error` | float | deg | stat.error;src.orbital.node | Standard error of the ascending node for the second orbit |
| `eccentricity2_error` | float |  | stat.error;src.orbital.eccentricity | Standard error of Orbital eccentricity for the first orbit. |
| `period_error` | float | d | stat.error;time.period | Standard error of Orbital period for the first orbit. |
| `tuwe` | float |  | stat.error | Transit unit-weight error |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `inclination_error` | float | deg | stat.error;src.orbital.inclination | Standard error of Orbital inclination for the first orbit |
| `b_thiele_innes_error` | float | mas | stat.error;phys.angSize | Standard error of Thiele-Innes element B for the first orbit |
| `degree_of_trend` | int |  | meta.number | the degree of the trend |
| `second_derivative_velocity` | double | km.s**-1.d**-2 | phys.acceleration | Second order derivative of the velocity |
| `velocity_scan_angle_sine1` | double | km.s**-1 | stat.fit.param | Fitted sine value of the radial velocity scan angle model |
| `velocity_scan_angle_cosine2` | double | km.s**-1 | stat.fit.param | Fitted cosine value of the radial velocity double scan angle model |
| `astrometric_jitter_error` | float | mas | stat.fit.param | Astrometric jitter standard error |
| `rv_n_good_obs_secondary` | int |  | meta.number | Total number of radial velocities actually used for the secondary in the case of SB2 |
| `acceleration_ra` | double | mas.yr**-2 | phys.acceleration | Acceleration in RA |
| `rv_n_obs_secondary` | int |  | meta.number | Total number of radial velocities considered for the secondary in the case of SB2 |
| `derivative_acceleration_ra` | double | mas.yr**-3 | phys.acceleration | Time derivative of the accel. in RA |
| `a_thiele_innes_error` | float | mas | stat.error;phys.angSize | Standard error of Thiele-Innes element A for the first orbit |
| `efficiency` | float |  | stat.fit.param | Efficiency of the solution |
| `third_derivative_velocity` | double | km.s**-1.d**-3 | phys.acceleration | Third order derivative of the velocity |
| `f_statistics` | float |  | stat.value | An F-statistic between the solution chi-square and the variance of Vrads |
| `bic` | float |  | stat.param | Bayesian Information Criterion |
| `bootstrap_probability2` | float |  | stat.probability | Probability of the second period being robust to a bootstrap procedure |
| `acceleration_dec_error` | float | mas.yr**-2 | stat.error;phys.acceleration | Standard error of Acceleration in DEC |
| `flags` | long |  | meta.code.qual | Quality flag for the achieved NSS solution |
| `g_thiele_innes2_error` | float | mas | stat.error;phys.angSize | Standard error of Thiele-Innes element G for the second orbit. |
| `acceleration_dec` | double | mas.yr**-2 | phys.acceleration | Acceleration in DEC |
| `arg_periastron2_error` | float | km.s**-1 | stat.error;src.orbital.periastron | Standard error of Argument of periastron of the outer system |
| `astrometric_jitter` | float | mas | stat.fit.param | Uncorrelated astrometric jitter term |
| `astrometric_n_obs_al` | int |  | meta.number | Total astrometric CCD observations in AL considered |
| `bootstrap_probability` | float |  | stat.probability | Probability of the first period being robust to a bootstrap procedure |
| `b_thiele_innes2_error` | float | mas | stat.error;phys.angSize | Standard error of Thiele-Innes element B for the second orbit. |
| `center_of_mass_velocity` | double | km.s**-1 | spect.dopplerVeloc.opt | The velocity of the centre of mass |
| `derivative_acceleration_ra_error` | float | mas.yr**-3 | stat.error;phys.acceleration | Standard error of Time derivative of the acceleration in RA |
| `eccentricity_error` | float |  | stat.error;src.orbital.eccentricity | Standard error of Orbital eccentricity for the first orbit. |
| `first_derivative_velocity` | double | km.s**-1.d**-1 | phys.acceleration | First order derivative of the velocity |
| `fourth_derivative_velocity_error` | float | km.s**-1.d**-4 | stat.error;phys.acceleration | Standard error of Fourth order derivative of the velocity |
| `gof` | float |  | stat.fit.goodness | goodness of fit in the Hipparcos sense |
| `g_thiele_innes_error` | float | mas | stat.error;phys.angSize | Standard error of Thiele-Innes element G for the first orbit |
| `inclination2_error` | float | deg | stat.error;src.orbital.inclination | Standard error of Orbital inclination or the second orbit |
| `largest_gap_in_phase` | double |  | time.phase | the width of the largest gap in the phase |
| `pos_ascending_node_error` | float | deg | stat.error;src.orbital.node | Standard error of the ascending node for the first orbit |
| `rv_n_good_obs_primary` | int |  | meta.number | Total number of radial velocities actually used for the primary |
| `rv_n_obs_primary` | int |  | meta.number | Total number of radial velocities considered for the primary |
| `sb2_orth_corr_coeff` | float |  | stat.correlation | The orthogonal correlation coefficient V2 vs V1 |
| `second_derivative_velocity_error` | float | km.s**-1.d**-2 | stat.error;phys.acceleration | Standard error of Second order derivative of the velocity |
| `semi_amplitude_primary2` | double | km.s**-1 | spect.dopplerVeloc.opt | The semiamplitude of the radial velocity curve of the outer system |
| `semi_amplitude_primary_error` | float | km.s**-1 | stat.error;spect.dopplerVeloc.opt | Standard error of the semiamplitude of the radial velocity curve for first component of the inner system |
| `semi_major_axis_error` | float | mas | stat.error;phys.angSize.smajAxis | Standard error of Angular semi-major axis of the photocentre for the first orbit |
| `third_derivative_velocity_error` | float | km.s**-1.d**-3 | stat.error;phys.acceleration | Standard error of Third order derivative of the velocity |
| `t_periastron2_error` | float | d | stat.error;time.epoch | Standard error of Epoch of periastron passage for the second orbit. |
| `velocity_scan_angle_cosine1` | double | km.s**-1 | stat.fit.param | Fitted cosine value of the radial velocity scan angle model |
| `velocity_scan_angle_cosine2_error` | float | km.s**-1 | stat.fit.param | Standard error of fitted cosine value of the RV double scan angle model |
| `velocity_scan_angle_sine2_error` | float | km.s**-1 | stat.fit.param | Standard error of fitted sine value of the RV double scan angle model |
| `arg_periastron` | double | deg | src.orbital.periastron | Argument of periastron |
| `arg_periastron2` | double | km.s**-1 | src.orbital.periastron | Argument of periastron of the outer system |
| `a_thiele_innes` | double | mas | phys.angSize | Thiele-Innes element A for the first orbit |
| `a_thiele_innes2` | double | mas | phys.angSize | Thiele-Innes element A for the second orbit. |
| `eccentricity` | double |  | src.orbital.eccentricity | Orbital eccentricity for the first orbit. |
| `eccentricity2` | double |  | src.orbital.eccentricity | Orbital eccentricity for the second orbit. |
| `f_thiele_innes` | double | mas | phys.angSize | Thiele-Innes element F for the first orbit |
| `f_thiele_innes2` | double | mas | phys.angSize | Thiele-Innes element F for the second orbit. |
| `g_thiele_innes` | double | mas | phys.angSize | Thiele-Innes element G for the first orbit |
| `g_thiele_innes2` | double | mas | phys.angSize | Thiele-Innes element G for the second orbit. |
| `inclination` | double | deg | src.orbital.inclination | Orbital inclination for the first orbit |
| `inclination2` | double | deg | src.orbital.inclination | Orbital inclination for the second orbit |
| `parallax` | double | mas | pos.parallax.trig | Parallax |
| `parallax_error` | float | mas | stat.error;pos.parallax.trig | Standard error of parallax |
| `period` | double | d | time.period | Orbital period for the first orbit. |
| `period2` | double | d | time.period | Orbital period for the second orbit. |
| `pos_ascending_node` | double | deg | pos.posAng;src.orbital.node | Position angle of the ascending node for the first orbit |
| `pos_ascending_node2` | double | deg | src.orbital.node | Position angle of the ascending node for the second orbit |
| `semi_amplitude_primary` | double | km.s**-1 | spect.dopplerVeloc.opt | The semiamplitude of the radial velocity curve for first component of the inner system |
| `semi_amplitude_secondary` | double | km.s**-1 | spect.dopplerVeloc.opt | The semiamplitude of the radial velocity curve for second component of the inner system |
| `semi_major_axis` | double | mas | src.orbital;phys.angSize.smajAxis | Angular semi-major axis of the photocentre for the first orbit |
| `semi_major_axis2` | double | mas | src.orbital;phys.angSize.smajAxis | Angular semi-major axis of the photocentre for the second orbit |
| `source_id` | long |  | meta.id;meta.main | Source Identifier |
| `t_periastron` | double | d | time.epoch | Epoch of periastron passage for the first orbit. |
| `t_periastron2` | double | d | time.epoch | Epoch of periastron passage for the second orbit. |

## gaiadr4.nss_multiple_orbits_supp

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `ra_error` | float | mas | stat.error;pos.eq.ra | Standard error of right ascension |
| `dec_error` | float | mas | stat.error;pos.eq.dec | Standard error of declination |
| `pmra_error` | float | mas.yr**-1 | stat.error;pos.pm;pos.eq.ra | Standard error of proper motion in right ascension direction |
| `pmdec` | double | mas.yr**-1 | pos.pm;pos.eq.dec | Proper motion in declination direction |
| `pmdec_error` | float | mas.yr**-1 | stat.error;pos.pm;pos.eq.dec | Standard error of proper motion in declination direction |
| `pmra` | double | mas.yr**-1 | pos.pm;pos.eq.ra | Proper motion in right ascension direction |
| `bic` | float |  | stat.param | Bayesian Information Criterion |
| `dec` | double | deg | pos.eq.dec;meta.main | Declination |
| `ra` | double | deg | pos.eq.ra;meta.main | Right ascension |
| `parallax` | double | mas | pos.parallax.trig | Parallax |
| `semi_amplitude_secondary` | double | km.s**-1 | spect.dopplerVeloc.opt | The semiamplitude of the radial velocity curve for second component of the inner system |
| `b_thiele_innes2` | double | mas | phys.angSize | Thiele-Innes element B for the second orbit. |
| `bit_index` | long |  | meta.code.status | Boolean mask for the fields in the correlation matrix |
| `semi_amplitude_primary2_error` | float | km.s**-1 | stat.error;spect.dopplerVeloc.opt | Standard error of the radial velocity curve of the outer system |
| `n_sucessive_empty_bins` | int |  | meta.number | Split Vrads into bins and count the number of empty bins |
| `first_derivative_velocity_error` | float | km.s**-1.d**-1 | stat.error;phys.acceleration | Standard error of First order derivative of the velocity |
| `a_thiele_innes2_error` | float | mas | stat.error;phys.angSize | Standard error of Thiele-Innes element A for the second orbit. |
| `semi_major_axis2_error` | float | mas | stat.error;phys.angSize.smajAxis | Standard error of Angular semi-major axis of the photocentre for the second orbit |
| `obj_func_value` | float |  | stat.fit.param | value of the objective function at the solution |
| `velocity_scan_angle_sine1_error` | float | km.s**-1 | stat.fit.param | Standard error of fitted sine value of the RV scan angle model |
| `derivative_acceleration_dec_error` | float | mas.yr**-3 | stat.error;phys.acceleration | Standard error of Time derivative of the acceleration in DEC |
| `eccentricity` | double |  | src.orbital.eccentricity | Orbital eccentricity for the first orbit. |
| `period2_error` | float | d | stat.error;time.period | Standard error of Orbital period for the second orbit. |
| `solution_type` | char |  | meta.note | NSS model adopted, see on-line documentation for details |
| `velocity_scan_angle_cosine1_error` | float | km.s**-1 | stat.fit.param | Standard error of fitted cosine value of the RV scan angle model |
| `bootstrap_probability` | float |  | stat.probability | Probability of the first period being robust to a bootstrap procedure |
| `largest_gap_in_phase` | double |  | time.phase | the width of the largest gap in the phase |
| `sb2_orth_corr_coeff` | float |  | stat.correlation | The orthogonal correlation coefficient V2 vs V1 |
| `center_of_mass_velocity` | double | km.s**-1 | spect.dopplerVeloc.opt | The velocity of the centre of mass |
| `flags` | long |  | meta.code.qual | Quality flag for the achieved NSS solution |
| `g_thiele_innes2_error` | float | mas | stat.error;phys.angSize | Standard error of Thiele-Innes element G for the second orbit. |
| `eccentricity_error` | float |  | stat.error;src.orbital.eccentricity | Standard error of Orbital eccentricity for the first orbit. |
| `third_derivative_velocity` | double | km.s**-1.d**-3 | phys.acceleration | Third order derivative of the velocity |
| `a_thiele_innes_error` | float | mas | stat.error;phys.angSize | Standard error of Thiele-Innes element A for the first orbit |
| `velocity_scan_angle_sine2_error` | float | km.s**-1 | stat.fit.param | Standard error of fitted sine value of the RV double scan angle model |
| `semi_major_axis_error` | float | mas | stat.error;phys.angSize.smajAxis | Standard error of Angular semi-major axis of the photocentre for the first orbit |
| `semi_amplitude_secondary_error` | float | km.s**-1 | stat.error;spect.dopplerVeloc.opt | Standard error of the semiamplitude of the radial velocity curve for second component of the inner system |
| `parallax_error` | float | mas | stat.error;pos.parallax.trig | Standard error of parallax |
| `velocity_scan_angle_sine2` | double | km.s**-1 | stat.fit.param | Fitted sine value of the radial velocity double scan angle model |
| `f_thiele_innes_error` | float | mas | stat.error;phys.angSize | Standard error of Thiele-Innes element F for the first orbit |
| `n_edge_observations` | int |  | meta.number | The number of observations at the edge |
| `center_of_mass_velocity_error` | float | km.s**-1 | stat.error;spect.dopplerVeloc.opt | Standard error of the velocity of the centre of mass |
| `acceleration_ra_error` | float | mas.yr**-2 | stat.error;phys.acceleration | Standard error of Acceleration in RA |
| `derivative_acceleration_dec` | double | mas.yr**-3 | phys.acceleration | Time derivative of the accel. in DEC |
| `pos_ascending_node2_error` | float | deg | stat.error;src.orbital.node | Standard error of the ascending node for the second orbit |
| `velocity_scan_angle_cosine1` | double | km.s**-1 | stat.fit.param | Fitted cosine value of the radial velocity scan angle model |
| `g_thiele_innes_error` | float | mas | stat.error;phys.angSize | Standard error of Thiele-Innes element G for the first orbit |
| `velocity_scan_angle_cosine2_error` | float | km.s**-1 | stat.fit.param | Standard error of fitted cosine value of the RV double scan angle model |
| `correlations` | float |  | stat.correlation | Vector form of the upper triangle of the correlation matrix |
| `b_thiele_innes2_error` | float | mas | stat.error;phys.angSize | Standard error of Thiele-Innes element B for the second orbit. |
| `t_periastron_error` | float | d | stat.error;time.epoch | Standard error of Epoch of periastron passage for the first orbit. |
| `fourth_derivative_velocity` | double | km.s**-1.d**-4 | phys.acceleration | Fourth order derivative of the velocity |
| `rv_used` | short |  | meta.code.status | Availability and use of radial velocity |
| `astrometric_n_obs_al` | int |  | meta.number | Total astrometric CCD observations in AL considered |
| `rv_n_good_obs_secondary` | int |  | meta.number | Total number of radial velocities actually used for the secondary in the case of SB2 |
| `astrometric_jitter_error` | float | mas | stat.fit.param | Astrometric jitter standard error |
| `acceleration_ra` | double | mas.yr**-2 | phys.acceleration | Acceleration in RA |
| `first_derivative_velocity` | double | km.s**-1.d**-1 | phys.acceleration | First order derivative of the velocity |
| `rv_n_obs_secondary` | int |  | meta.number | Total number of radial velocities considered for the secondary in the case of SB2 |
| `semi_amplitude_primary2` | double | km.s**-1 | spect.dopplerVeloc.opt | The semiamplitude of the radial velocity curve of the outer system |
| `n_significant_periods` | int |  | meta.number | The number of significant peaks in the peridogram |
| `arg_periastron2_error` | float | km.s**-1 | stat.error;src.orbital.periastron | Standard error of Argument of periastron of the outer system |
| `astrometric_jitter` | float | mas | stat.fit.param | Uncorrelated astrometric jitter term |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `tuwe` | float |  | stat.error | Transit unit-weight error |
| `inclination_error` | float | deg | stat.error;src.orbital.inclination | Standard error of Orbital inclination for the first orbit |
| `gof` | float |  | stat.fit.goodness | goodness of fit in the Hipparcos sense |
| `acceleration_dec` | double | mas.yr**-2 | phys.acceleration | Acceleration in DEC |
| `acceleration_dec_error` | float | mas.yr**-2 | stat.error;phys.acceleration | Standard error of Acceleration in DEC |
| `arg_periastron_error` | float | deg | stat.error;src.orbital.periastron | Standard error of Argument of periastron |
| `astrometric_n_good_obs_al` | int |  | meta.number | Total astrometric CCD observations in AL actually used |
| `bootstrap_probability2` | float |  | stat.probability | Probability of the second period being robust to a bootstrap procedure |
| `b_thiele_innes_error` | float | mas | stat.error;phys.angSize | Standard error of Thiele-Innes element B for the first orbit |
| `conf_spectro_period` | double |  | stat.probability | the confidence of the spectro period |
| `degree_of_trend` | int |  | meta.number | the degree of the trend |
| `derivative_acceleration_ra` | double | mas.yr**-3 | phys.acceleration | Time derivative of the accel. in RA |
| `derivative_acceleration_ra_error` | float | mas.yr**-3 | stat.error;phys.acceleration | Standard error of Time derivative of the acceleration in RA |
| `eccentricity2_error` | float |  | stat.error;src.orbital.eccentricity | Standard error of Orbital eccentricity for the first orbit. |
| `efficiency` | float |  | stat.fit.param | Efficiency of the solution |
| `fourth_derivative_velocity_error` | float | km.s**-1.d**-4 | stat.error;phys.acceleration | Standard error of Fourth order derivative of the velocity |
| `f_statistics` | float |  | stat.value | An F-statistic between the solution chi-square and the variance of Vrads |
| `f_thiele_innes2_error` | float | mas | stat.error;phys.angSize | Standard error of Thiele-Innes element F for the second orbit. |
| `highest_peaks_ratio` | float |  | time.period;arith.ratio | The ratio of two highest significant peaks in the peridogram |
| `inclination2_error` | float | deg | stat.error;src.orbital.inclination | Standard error of Orbital inclination or the second orbit |
| `mass_function` | float | solMass | phys.mass | The mass function of the SB1 solution |
| `period_error` | float | d | stat.error;time.period | Standard error of Orbital period for the first orbit. |
| `pos_ascending_node_error` | float | deg | stat.error;src.orbital.node | Standard error of the ascending node for the first orbit |
| `rv_n_good_obs_primary` | int |  | meta.number | Total number of radial velocities actually used for the primary |
| `rv_n_obs_primary` | int |  | meta.number | Total number of radial velocities considered for the primary |
| `second_derivative_velocity` | double | km.s**-1.d**-2 | phys.acceleration | Second order derivative of the velocity |
| `second_derivative_velocity_error` | float | km.s**-1.d**-2 | stat.error;phys.acceleration | Standard error of Second order derivative of the velocity |
| `semi_amplitude_primary_error` | float | km.s**-1 | stat.error;spect.dopplerVeloc.opt | Standard error of the semiamplitude of the radial velocity curve for first component of the inner system |
| `significance` | float |  | stat.fit.param | The significance of the solution (i.e. how worth keeping a model is) |
| `third_derivative_velocity_error` | float | km.s**-1.d**-3 | stat.error;phys.acceleration | Standard error of Third order derivative of the velocity |
| `t_periastron2_error` | float | d | stat.error;time.epoch | Standard error of Epoch of periastron passage for the second orbit. |
| `tuwe_uncertainty_rescaled` | boolean |  | meta.code.status | Have the transit-binned uncertainties been multiplied by the TUWE? |
| `velocity_scan_angle_cosine2` | double | km.s**-1 | stat.fit.param | Fitted cosine value of the radial velocity double scan angle model |
| `velocity_scan_angle_sine1` | double | km.s**-1 | stat.fit.param | Fitted sine value of the radial velocity scan angle model |
| `arg_periastron` | double | deg | src.orbital.periastron | Argument of periastron |
| `arg_periastron2` | double | km.s**-1 | src.orbital.periastron | Argument of periastron of the outer system |
| `a_thiele_innes` | double | mas | phys.angSize | Thiele-Innes element A for the first orbit |
| `a_thiele_innes2` | double | mas | phys.angSize | Thiele-Innes element A for the second orbit. |
| `b_thiele_innes` | double | mas | phys.angSize | Thiele-Innes element B for the first orbit |
| `eccentricity2` | double |  | src.orbital.eccentricity | Orbital eccentricity for the second orbit. |
| `f_thiele_innes` | double | mas | phys.angSize | Thiele-Innes element F for the first orbit |
| `f_thiele_innes2` | double | mas | phys.angSize | Thiele-Innes element F for the second orbit. |
| `g_thiele_innes` | double | mas | phys.angSize | Thiele-Innes element G for the first orbit |
| `g_thiele_innes2` | double | mas | phys.angSize | Thiele-Innes element G for the second orbit. |
| `inclination` | double | deg | src.orbital.inclination | Orbital inclination for the first orbit |
| `inclination2` | double | deg | src.orbital.inclination | Orbital inclination for the second orbit |
| `period` | double | d | time.period | Orbital period for the first orbit. |
| `period2` | double | d | time.period | Orbital period for the second orbit. |
| `pos_ascending_node` | double | deg | pos.posAng;src.orbital.node | Position angle of the ascending node for the first orbit |
| `pos_ascending_node2` | double | deg | src.orbital.node | Position angle of the ascending node for the second orbit |
| `semi_amplitude_primary` | double | km.s**-1 | spect.dopplerVeloc.opt | The semiamplitude of the radial velocity curve for first component of the inner system |
| `semi_major_axis` | double | mas | src.orbital;phys.angSize.smajAxis | Angular semi-major axis of the photocentre for the first orbit |
| `semi_major_axis2` | double | mas | src.orbital;phys.angSize.smajAxis | Angular semi-major axis of the photocentre for the second orbit |
| `source_id` | long |  | meta.id;meta.main | Source Identifier |
| `subtype` | char |  | meta.note | NSS model sub-type. Bit index as text |
| `t_periastron` | double | d | time.epoch | Epoch of periastron passage for the first orbit. |
| `t_periastron2` | double | d | time.epoch | Epoch of periastron passage for the second orbit. |

## gaiadr4.nss_multiplicity

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `related_sources` | long |  | meta.id.assoc | Identifiers of related sources |
| `number_of_pairs` | int |  | meta.number | Number of pairs |
| `source_id` | long |  | meta.id;meta.main | Source Identifier |
| `solution_id` | long |  | meta.version | Solution identifier |

## gaiadr4.nss_non_linear_spectro

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `correlations` | float |  | stat.correlation | Vector form of the upper triangle of the correlation matrix |
| `solution_type` | char |  | meta.note | NSS model adopted |
| `subtype` | char |  | meta.note | NSS model sub-type. Bit index as text |
| `velocity_scan_angle_sine1_error` | float | km.s**-1 | stat.fit.param | Standard error of fitted sine value of the RV scan angle model |
| `velocity_offset_error` | float | km.s**-1 | stat.error;phys.veloc | Standard error of yIntercept |
| `n_edge_observations` | int |  | meta.number | The number of observations at the edge to be discarded after the splitting into 30 bins |
| `first_derivative_velocity_error` | float | km.s**-1.d**-1 | stat.error;phys.acceleration | Standard error of First order derivative of the velocity |
| `mean_velocity` | double | km.s**-1 | phys.veloc | Mean velocity |
| `efficiency` | float |  | stat.fit.param | Significance of the solution (i.e. how worth keeping a model is) |
| `velocity_scan_angle_cosine2_error` | float | km.s**-1 | stat.fit.param | Standard error of fitted cosine value of the RV double scan angle model |
| `second_derivative_velocity_error` | float | km.s**-1.d**-2 | stat.error;phys.acceleration | Standard error of Second order derivative of the velocity |
| `f_statistics` | float |  | stat.value | An F-statistic between the solution chi-square and the variance of Vrads |
| `second_derivative_velocity` | double | km.s**-1.d**-2 | phys.acceleration | Second order derivative of the velocity |
| `fourth_derivative_velocity_error` | float | km.s**-1.d**-4 | stat.error;phys.acceleration | Standard error of Fourth order derivative of the velocity |
| `velocity_scan_angle_sine1` | double | km.s**-1 | stat.fit.param | Fitted sine value of the radial velocity scan angle model |
| `velocity_scan_angle_sine2_error` | float | km.s**-1 | stat.fit.param | Standard error of fitted sine value of the RV double scan angle model |
| `source_id` | long |  | meta.id;meta.main | Source Identifier |
| `sb2_orth_corr_coeff` | float |  | stat.correlation | The orthogonal correlation coefficient V2 vs V1 (only double lined solutions) |
| `additive_noise_primary` | double | km.s**-1 | stat.error | Additive noise for the primary |
| `degree_of_trend` | int |  | meta.number | the degree of the trend |
| `obj_func_value` | float |  | stat.fit.param | Value of the objective function at the solution |
| `velocity_offset` | double | km.s**-1 | phys.veloc | y Intercept of the fitted line V2 = f(V1) |
| `velocity_secondary_rms` | double | km.s**-1 | stat.stdev;phys.veloc | RMS of the secondary velocity |
| `bit_index` | long |  | meta.code.status | Boolean mask for the fields in the correlation matrix |
| `flags` | long |  | meta.code.status | Quality flags for the achieved NSS solution |
| `velocity_scan_angle_sine2` | double | km.s**-1 | stat.fit.param | Fitted sine value of the radial velocity double scan angle model |
| `velocity_primary_rms` | double | km.s**-1 | stat.stdev;phys.veloc | RMS of the primary velocity |
| `rv_n_obs_primary` | int |  | meta.number | Total number of radial velocities considered for the primary |
| `largest_gap_in_pseudo_phase` | double |  | time.phase | the width of the largest gap in the pseudo phase (time / time baseline) |
| `velocity_scan_angle_cosine1_error` | float | km.s**-1 | stat.fit.param | Standard error of fitted cosine value of the RV scan angle model |
| `rv_n_good_obs_primary` | int |  | meta.number | Total number of radial velocities actually used for the primary |
| `velocity_scan_angle_cosine1` | double | km.s**-1 | stat.fit.param | Fitted cosine value of the radial velocity scan angle model |
| `gof` | float |  | stat.fit.goodness | Goodness of fit in the Hipparcos sense |
| `n_sucessive_empty_bins` | int |  | meta.number | Split Vrads into 30 bins and count the number of successive empty bins |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `additive_noise_secondary` | double | km.s**-1 | stat.error | Additive noise for the secondary |
| `velocity_scan_angle_cosine2` | double | km.s**-1 | stat.fit.param | Fitted cosine value of the radial velocity double scan angle model |
| `mean_velocity_error` | float | km.s**-1 | stat.error;phys.veloc | Standard error of Mean velocity |
| `third_derivative_velocity` | double | km.s**-1.d**-3 | phys.acceleration | Third order derivative of the velocity |
| `fourth_derivative_velocity` | double | km.s**-1.d**-4 | phys.acceleration | Fourth order derivative of the velocity |
| `first_derivative_velocity` | double | km.s**-1.d**-1 | phys.acceleration | First order derivative of the velocity |
| `third_derivative_velocity_error` | float | km.s**-1.d**-3 | stat.error;phys.acceleration | Standard error of Third order derivative of the velocity |

## gaiadr4.nss_orbital_alternative_validation_criteria_k1_a0

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `model_type` | char |  | meta.code.class | Type of the selected model (K1A0) |
| `periodogram_period` | float | d | time.period | Period of the highest peak in the periodogram |
| `c_bright_raw` | float |  | stat | Fraction of systems fainter than the source that belong to the bright component |
| `dbic_k1` | float |  | stat.fit | min(BIC K1A*H*) - BIC model |
| `dbic_k1_hp` | float |  | stat.fit | min(BIC K1A*H+) - BIC model |
| `c_bright` | float |  | stat | Fraction of systems fainter than the source that belong to the bright component of the mixture model- capped in the data-poor residual tails |
| `reduced_chi2_with_jitter` | float |  | stat.fit.goodness | Reduced chi2 of the model, including the jitter term in the uncertainties |
| `semi_major_axis_h3` | float | mas | stat.param | Semi-major axis of the Keplerian in the model |
| `m1_origin` | char |  | meta.record | Origin of the primary mass used to compute dark-inversion companion mass |
| `semi_major_axis_h3_error` | float | mas | stat.error | Uncertainty on the semi-major axis of the Keplerian in the scan-angle 3rd harmonics model |
| `spectral_range` | char |  | meta.record | Colour-based spectral range over which the mixture model is built |
| `reduced_chi2_without_jitter` | float |  | stat.fit.goodness | Reduced chi2 of the model, without the jitter term in the uncertainties |
| `white_dwarf_candidate` | boolean |  | meta.record | Whether the companion is a white dwarf candidate |
| `source_id` | long |  | meta.id;meta.main | Source Identifier (DR4) |
| `scanangle_ampl_h3_error` | float | mas | stat.error | Uncertainty on the amplitude of the scan-angle 3rd harmonics |
| `tier` | char |  | meta.record | Tier (companion mass range) to which the companion belongs |
| `scanangle_ampl_h3` | float | mas | stat.param | Fitted amplitude of the scan-angle 3rd harmonics in the model |
| `dfreq_h3` | double | d**-1 | stat.value | Frequency difference between the highest peaks in the periodogram |
| `periodogram_log10fap` | float |  | stat.probability | False alarm probability (log10) of the periodogram |
| `p_dark_raw` | float |  | stat | Fraction of systems with the same magnitude shift from the main sequence |
| `p_dark` | float |  | stat | Fraction of systems with the same magnitude shift from the main sequence |
| `dbic_k0` | float |  | stat.fit | min(BIC K0A*H*) - BIC model |
| `gold_sample` | boolean |  | meta.record | Whether the target belongs to the gold sample |
| `solution_origin` | char |  | meta.record | Origin of the solution in the archive |
| `gaia_candidate_id` | char |  | meta.id | Gaia candidate ID in the format Gaia-ASOI-NNNNN |
| `metallicity_conditionned` | boolean |  | meta.record | Whether the GSP-Spec metallicity has been used for this source to build the mixture model |
| `strict_sample` | boolean |  | meta.record | Whether the target belongs to the strict sample |
| `spectral_type_eem` | char |  | meta.record | Spectral Type from interpolation in EEM(G-Rp) |
| `solution_type` | char |  | meta.note | NSS model adopted |
| `m2_dark` | float | jupiterMass | phys.mass | Dark-inversion companion mass using photocentric mass function |
| `m1_g_rp_eem` | float | solMass | phys.mass | Primary mass from interpolation in EEM(G-Rp) |

## gaiadr4.nss_orbital_alternative_validation_criteria_k1_a23

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `dbic_k0` | float |  | stat.fit | min(BIC K0A*H*) - BIC model |
| `solution_origin` | char |  | meta.record | Origin of the solution in the archive |
| `dbic_k1_a0_h0` | float |  | stat.fit | BIC K1A0H0 - BIC model |
| `solution_type` | char |  | meta.note | NSS model adopted |
| `semi_major_axis_h3_error` | float | mas | stat.error | Uncertainty on the semi-major axis of the Keplerian in the scan-angle 3rd harmonics model |
| `periodogram_period` | float | d | time.period | Period of the highest peak in the periodogram |
| `dbic_k1_hp` | float |  | stat.fit | min(BIC K1A*H+) - BIC model |
| `semi_major_axis_h3` | float | mas | stat.param | Semi-major axis of the Keplerian in the model |
| `dfreq_h3` | double | d**-1 | stat.value | Frequency difference between the highest peaks in the periodogram |
| `scanangle_ampl_h3_error` | float | mas | stat.error | Uncertainty on the amplitude of the scan-angle 3rd harmonics |
| `scanangle_ampl_h3` | float | mas | stat.param | Fitted amplitude of the scan-angle 3rd harmonics in the model |
| `source_id` | long |  | meta.id;meta.main | Source Identifier (DR4) |
| `dbic_k1_a2_h0` | float |  | stat.fit | BIC K1A2H0 - BIC model |
| `reduced_chi2_without_jitter` | float |  | stat.fit.goodness | Reduced chi2 of the model, without the jitter term in the uncertainties |
| `model_type` | char |  | meta.code.class | Type of the selected model (K1A2 or K1A3) |
| `reduced_chi2_with_jitter` | float |  | stat.fit.goodness | Reduced chi2 of the model, including the jitter term in the uncertainties |
| `periodogram_log10fap` | float |  | stat.probability | False alarm probability (log10) of the periodogram |

## gaiadr4.nss_orbital_alternative_validation_criteria_k2_a0

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `dbic_k0` | float |  | stat.fit | min(BIC K0A*H*) - BIC model |
| `dbic_k2_hp` | float |  | stat.fit | min(BIC K2A0H+) - BIC model |
| `scanangle_ampl_h3` | float | mas | stat.param | Fitted amplitude of the scan-angle 3rd harmonics in the model |
| `source_id` | long |  | meta.id;meta.main | Source Identifier (DR4) |
| `hill_ratio` | float |  | phys | Hill stability criterion |
| `reduced_chi2_with_jitter` | float |  | stat.fit.goodness | Reduced chi2 of the model, including the jitter term in the uncertainties |
| `scanangle_ampl_h3_error` | float | mas | stat.error | Uncertainty on the amplitude of the scan-angle 3rd harmonics |
| `semi_major_axis_h3` | float | mas | stat.param | Semi-major axis of the first Keplerian in the model |
| `mass_inner_origin` | char |  | meta.record | Origin of the mass used for the inner companion to compute the Hill stability criterion |
| `periodogram_log10fap` | float |  | stat.probability | False alarm probability (log10) of the first periodogram |
| `model_type` | char |  | meta.code.class | Type of the selected model (K2A0) |
| `mutual_inclination_posterior` | float |  | stat | Posterior probability for the mutual inclination between both orbits. |
| `solution_type` | char |  | meta.note | NSS model adopted |
| `mass_outer_origin` | char |  | meta.record | Origin of the mass used for the outer companion to compute the Hill stability criterion |
| `semi_major_axis2_h3_error` | float | mas | stat.error | Uncertainty on the semi-major axis of the second Keplerian in the scan-angle 3rd harmonics model |
| `dbic_k1` | float |  | stat.fit | min(BIC K1A*H*) - BIC model |
| `solution_origin` | char |  | meta.record | Origin of the solution in the archive |
| `mass_outer` | float | solMass | phys.mass | Mass used for the outer companion to compute the Hill stability criterion |
| `strict_sample` | boolean |  | meta.record | Whether the target belongs to the strict sample |
| `mass_inner` | float | solMass | phys.mass | Mass used for the inner companion to compute the Hill stability criterion |
| `dfreq_h3` | double | d**-1 | stat.value | Frequency difference between the highest peaks in the first periodogram |
| `periodogram2_log10fap` | float |  | stat | False alarm probability (log10) of the second periodogram |
| `dbic_k1_hp` | float |  | stat.fit | min(BIC K1A*H+) - BIC model |
| `dfreq2_h3` | double | d**-1 | stat.value | Frequency difference between the highest peaks in the second periodogram |
| `periodogram2_period` | float | d | time.period | Period of the highest peak in the second periodogram |
| `periodogram_period` | float | d | time.period | Period of the highest peak in the first periodogram |
| `reduced_chi2_without_jitter` | float |  | stat.fit.goodness | Reduced chi2 of the model, without the jitter term in the uncertainties |
| `semi_major_axis2_h3` | float | mas | stat.param | Semi-major axis of the second Keplerian in the model |
| `semi_major_axis_h3_error` | float | mas | stat.error | Uncertainty on the semi-major axis of the first Keplerian in the scan-angle 3rd harmonics model |

## gaiadr4.nss_resolved_pair

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `physical_flags` | boolean |  | meta.code.qual | Physical flags characterising the solution |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `correlations` | float |  | stat.correlation | Vector form of the upper triangle of the correlation matrix |
| `delta_bic_not_retained_models` | double |  | stat.fit.param | Delta BIC with respect to the other (non-adopted) models |
| `solution_type` | char |  | meta.note | NSS model adopted |
| `derivative_acceleration_ra_diff_error` | float | mas.yr**-3 | stat.error;phys.acceleration | Standard error of the difference in the time derivative of the acceleration in right ascension |
| `dec_diff_error` | float | mas | stat.error;pos.angDistance | Standard error on the declination offset between the secondary and the primary source |
| `acceleration_dec_diff_error` | float | mas.yr**-2 | stat.error;phys.acceleration | Standard error of the difference in acceleration in declination |
| `pmra_diff_error` | float | mas.yr**-1 | pos.eq.ra;pos.pm | Standard error in the difference in proper motion in right ascension between the secondary and the primary source |
| `acceleration_dec_diff` | float | mas.yr**-2 | phys.acceleration | Difference in acceleration in declination between the secondary and the primary source |
| `pmra_primary` | double | mas.yr**-1 | pos.pm;pos.eq.ra | Proper motion in right ascension direction of the primary source |
| `ra_offset_diff` | float | mas | pos.angDistance | Difference in the offsets in right ascension |
| `ra_primary_offset_error` | float | mas | stat.error;pos.angDistance | Standard error of right ascension offset of the primary source |
| `dec_offset_diff` | float | mas | pos.angDistance | Difference in the offsets in declination |
| `acceleration_ra_diff` | float | mas.yr**-2 | phys.acceleration | Difference in acceleration in right ascension between the secondary and the primary source |
| `dec_offset_diff_error` | float | mas | stat.error;pos.angDistance | Standard error of difference of declination offsets beween the secondary and primary sources |
| `dec_primary_error` | float | mas | stat.error;pos.eq.dec | Standard error of declination of the primary source |
| `dec_primary_offset_error` | float | mas | stat.error;pos.angDistance | Standard error of declination offset of the primary source |
| `derivative_acceleration_dec_diff` | float | mas.yr**-3 | phys.acceleration | Difference in time derivative of the acceleration (jerk) in declination between the secondary and the primary source |
| `derivative_acceleration_ra_diff` | float | mas.yr**-3 | phys.acceleration | Difference in time derivative of the acceleration (jerk) in right ascension between the secondary and the primary source |
| `ra_diff_error` | float | mas | stat.error;pos.angDistance | Standard error on the right ascension offset between the secondary and the primary source |
| `derivative_acceleration_dec_diff_error` | float | mas.yr**-3 | stat.error;phys.acceleration | Standard error of the difference in the time derivative of the acceleration in declination |
| `pmra_primary_error` | float | mas.yr**-1 | stat.error;pos.pm;pos.eq.ra | Standard error of proper motion in right ascension direction of the primary source |
| `acceleration_ra_diff_error` | float | mas.yr**-2 | stat.error;phys.acceleration | Standard error of the difference in acceleration in right ascension |
| `pmdec_primary` | double | mas.yr**-1 | pos.pm;pos.eq.dec | Proper motion in declination direction of the primary source |
| `ra_offset_diff_error` | float | mas | stat.error;pos.angDistance | Standard error of difference of right ascension offsets beween the secondary and primary sources |
| `pmdec_diff` | float | mas.yr**-1 | pos.eq.dec;pos.pm | Difference in proper motion in declination between the secondary and the primary source |
| `pmdec_diff_error` | float | mas.yr**-1 | pos.eq.dec;pos.pm | Standard error in the difference in proper motion in declination between the secondary and the primary source |
| `pmdec_primary_error` | float | mas.yr**-1 | stat.error;pos.pm;pos.eq.dec | Standard error of proper motion in declination direction of the primary source |
| `pmra_diff` | float | mas.yr**-1 | pos.eq.ra;pos.pm | Difference in proper motion in right ascension between the secondary and the primary source |
| `ra_primary_error` | float | mas | stat.error;pos.eq.ra | Standard error of right ascension of the primary source |
| `dec_diff` | float | deg | pos.angDistance | Declination offset between the secondary and the primary source |
| `dec_primary` | double | deg | pos.eq.dec;meta.main | Declination of the primary source |
| `dec_primary_offset` | float | mas | pos.angDistance | Offset in declination between the primary component and its reference position |
| `ra_diff` | float | deg | pos.angDistance | Right ascension offset between the secondary and the primary source |
| `ra_primary` | double | deg | pos.eq.ra;meta.main | Right ascension of the primary source |
| `ra_primary_offset` | float | mas | pos.angDistance | Offset in right ascension between the primary component and its reference position |
| `bic` | double |  | stat.param | BIC of the solution |
| `astrometric_n_good_obs_al_primary` | int |  | meta.number | Total astrometric transit observations in AL actually used for the primary source |
| `num_used_primary` | int |  | meta.number | Number of used (binned CCD) along-scan transits used for the primary source |
| `astrometric_n_obs_al_primary` | int |  | meta.number | Total astrometric transit observations in AL considered for the primary source |
| `fractional_mass_from_derivative_acceleration` | double |  | phys.mass;arith.ratio | Fractional mass derived from the derivative of the acceleration |
| `n_outliers` | int |  | stat.fit.param | Number of outliers of the solution |
| `derivative_acceleration_dec_primary` | double | mas.yr**-3 | phys.acceleration | Time derivative of the accel. in DEC of the primary source |
| `accelerations_angle` | double | deg | pos.angDistance | Angle between primary and secondary acceleration vectors at the reference epoch |
| `derivative_acceleration_dec_primary_error` | float | mas.yr**-3 | stat.error;phys.acceleration | Standard error of Time derivative of the acceleration (jerk) in declination of the primary source |
| `chi2_with_astrometric_jitter` | double |  | stat.fit.chi2 | chi2 with astrometric jitter for the solution |
| `astrometric_n_good_obs_al_secondary` | int |  | meta.number | Total astrometric transit observations in AL actually used for the secondary source |
| `curvature_relative_motion_significance` | double |  | stat.fit.param | Significance of the relative-motion curvature |
| `derivative_acceleration_ra_primary` | double | mas.yr**-3 | phys.acceleration | Time derivative of the accel. in RA of the primary source |
| `gof_with_astrometric_jitter` | double |  | stat.fit.goodness | Goodness of fit with astrometric jitter |
| `tuwe_primary` | double |  | stat.fit.param | Transit unit-weight error for the primary |
| `flags` | long |  | meta.code.qual | Quality flags for the achieved NSS solution |
| `acceleration_ra_primary` | double | mas.yr**-2 | phys.acceleration | Acceleration in RA of the primary source |
| `astrometric_jitter` | float | mas | stat.fit.param | Uncorrelated astrometric jitter term |
| `astrometric_n_obs_al_secondary` | int |  | meta.number | Total astrometric transit observations in AL considered for the secondary source |
| `curvature_relative_motion` | double | mas**-1 | stat.fit.param | Curvature of the relative motion |
| `derivative_acceleration_ra_primary_error` | float | mas.yr**-3 | stat.error;phys.acceleration | Standard error of Time derivative of the acceleration (jerk) in right ascension of the primary source |
| `fractional_mass_from_acceleration` | double |  | phys.mass;arith.ratio | Fractional mass derived from the acceleration |
| `gof_without_astrometric_jitter` | double |  | stat.fit.goodness | Goodness of fit without astrometric jitter |
| `parallax_significance` | double |  | stat.fit.goodness | Significance of the parallax |
| `primary_inv_companion_mass_low_lim` | double | solMass | phys.mass | Lower limit on mass of invisible companion to primary |
| `rv_primary_used_in_astrometry` | double | km.s**-1 | spect.dopplerVeloc.opt | Radial velocity used for perspective acceleration correction |
| `perspective_accel_in_secondary` | boolean |  | meta.code.status | Set if the input data of the secondary component has been modified to account for the perspective acceleration correction |
| `acceleration_dec_primary_error` | float | mas.yr**-2 | stat.error;phys.acceleration | Standard error of Acceleration in DEC of the primary source |
| `separation` | float | mas | pos.angDistance | Angular separation at the reference epoch |
| `rv_used` | short |  | meta.code.status | Availability and use of radial velocity |
| `obj_func_value` | float |  | stat.fit.param | Value of the objective function at the solution |
| `acceleration_ra_primary_error` | float | mas.yr**-2 | stat.error;phys.acceleration | Standard error of Acceleration in RA of the primary source |
| `acceleration_dec_primary` | double | mas.yr**-2 | phys.acceleration | Acceleration in DEC of the primary source |
| `total_mass_from_separation_au` | double | solMass | phys.mass | Total mass |
| `num_used_secondary` | int |  | meta.number | Number of used (binned CCD) along-scan transits used for the secondary source |
| `efficiency` | float |  | stat.fit.param | The efficiency of the solution, measuring the total amount of correlation between the fitted parameters |
| `tuwe_secondary` | double |  | stat.fit.param | Transit unit-weight error for the secondary |
| `standard_dev_residual_al_primary` | double | mas | stat.stdev | Standard deviation of the AL residuals for component 1 |
| `secondary_inv_companion_mass_low_lim` | double | solMass | phys.mass | Lower limit on mass of invisible companion to secondary |
| `perspective_accel_in_primary` | boolean |  | meta.code.status | Set if the input data of the primary component has been modified to account for the perspective acceleration correction |
| `radius_vector_acceleration_angle` | double | deg | pos.angDistance | Angle between separation vector and acceleration vector (of primary) at the reference epoch |
| `rv_secondary_used_in_astrometry` | double | km.s**-1 | spect.dopplerVeloc.opt | Radial velocity used for perspective acceleration correction |
| `significance_of_additional_parameters` | double |  | stat.probability | significance of parameters added in the present model |
| `standard_dev_residual_al_secondary` | double | mas | stat.stdev | Standard deviation of the AL residuals for component 2 |
| `dec_barycentre` | double | deg | pos.eq.dec | Barycentre declination at the reference epoch |
| `parallax` | double | mas | pos.parallax.trig | Parallax of the primary source |
| `parallax_error` | float | mas | stat.error;pos.parallax.trig | Standard error of parallax of the primary source |
| `pmdec_barycentre` | double | mas.yr**-1 | pos.pm;pos.eq.dec | Average proper motion of barycentre in declination |
| `pmra_barycentre` | double | mas.yr**-1 | pos.pm;pos.eq.ra | Average proper motion of barycentre in right ascension |
| `position_angle` | double | deg | pos.posAng | Position angle of the secondary as seen from the primary at the reference epoch |
| `ra_barycentre` | double | deg | pos.eq.ra | Barycentre right ascension at the reference epoch |
| `separation_au` | double | AU | pos.distance | Linear separation at the reference epoch |
| `source_id` | long |  | meta.id;meta.main | Source Identifier for the primary source |
| `source_id_secondary` | long |  | meta.id;meta.main | Source Identifier for the secondary source |

## gaiadr4.nss_resolved_pair_supp

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `pmdec_diff` | float | mas.yr**-1 | pos.eq.dec;pos.pm | Difference in proper motion in declination between the secondary and the primary source |
| `dec_primary_error` | float | mas | stat.error;pos.eq.dec | Standard error of declination of the primary source |
| `dec_offset_diff_error` | float | mas | stat.error;pos.angDistance | Standard error of difference of declination offsets beween the secondary and primary sources |
| `acceleration_ra_diff` | float | mas.yr**-2 | phys.acceleration | Difference in acceleration in right ascension between the secondary and the primary source |
| `dec_primary_offset_error` | float | mas | stat.error;pos.angDistance | Standard error of declination offset of the primary source |
| `ra_primary_error` | float | mas | stat.error;pos.eq.ra | Standard error of right ascension of the primary source |
| `ra_diff_error` | float | mas | stat.error;pos.angDistance | Standard error on the right ascension offset between the secondary and the primary source |
| `derivative_acceleration_ra_diff` | float | mas.yr**-3 | phys.acceleration | Difference in time derivative of the acceleration (jerk) in right ascension between the secondary and the primary source |
| `derivative_acceleration_dec_diff` | float | mas.yr**-3 | phys.acceleration | Difference in time derivative of the acceleration (jerk) in declination between the secondary and the primary source |
| `acceleration_ra_diff_error` | float | mas.yr**-2 | stat.error;phys.acceleration | Standard error of the difference in acceleration in right ascension |
| `pmra_primary_error` | float | mas.yr**-1 | stat.error;pos.pm;pos.eq.ra | Standard error of proper motion in right ascension direction of the primary source |
| `derivative_acceleration_dec_diff_error` | float | mas.yr**-3 | stat.error;phys.acceleration | Standard error of the difference in the time derivative of the acceleration in declination |
| `ra_offset_diff_error` | float | mas | stat.error;pos.angDistance | Standard error of difference of right ascension offsets beween the secondary and primary sources |
| `pmdec_diff_error` | float | mas.yr**-1 | pos.eq.dec;pos.pm | Standard error in the difference in proper motion in declination between the secondary and the primary source |
| `pmdec_primary` | double | mas.yr**-1 | pos.pm;pos.eq.dec | Proper motion in declination direction of the primary source |
| `pmra_diff` | float | mas.yr**-1 | pos.eq.ra;pos.pm | Difference in proper motion in right ascension between the secondary and the primary source |
| `dec_diff_error` | float | mas | stat.error;pos.angDistance | Standard error on the declination offset between the secondary and the primary source |
| `derivative_acceleration_ra_diff_error` | float | mas.yr**-3 | stat.error;phys.acceleration | Standard error of the difference in the time derivative of the acceleration in right ascension |
| `ra_offset_diff` | float | mas | pos.angDistance | Difference in the offsets in right ascension |
| `pmra_diff_error` | float | mas.yr**-1 | pos.eq.ra;pos.pm | Standard error in the difference in proper motion in right ascension between the secondary and the primary source |
| `acceleration_dec_diff_error` | float | mas.yr**-2 | stat.error;phys.acceleration | Standard error of the difference in acceleration in declination |
| `pmra_primary` | double | mas.yr**-1 | pos.pm;pos.eq.ra | Proper motion in right ascension direction of the primary source |
| `acceleration_dec_diff` | float | mas.yr**-2 | phys.acceleration | Difference in acceleration in declination between the secondary and the primary source |
| `pmdec_primary_error` | float | mas.yr**-1 | stat.error;pos.pm;pos.eq.dec | Standard error of proper motion in declination direction of the primary source |
| `dec_offset_diff` | float | mas | pos.angDistance | Difference in the offsets in declination |
| `ra_primary_offset_error` | float | mas | stat.error;pos.angDistance | Standard error of right ascension offset of the primary source |
| `dec_diff` | float | deg | pos.angDistance | Declination offset between the secondary and the primary source |
| `dec_primary` | double | deg | pos.eq.dec;meta.main | Declination of the primary source |
| `dec_primary_offset` | float | mas | pos.angDistance | Offset in declination between the primary component and its reference position |
| `ra_diff` | float | deg | pos.angDistance | Right ascension offset between the secondary and the primary source |
| `ra_primary` | double | deg | pos.eq.ra;meta.main | Right ascension of the primary source |
| `ra_primary_offset` | float | mas | pos.angDistance | Offset in right ascension between the primary component and its reference position |
| `curvature_relative_motion` | double | mas**-1 | stat.fit.param | Curvature of the relative motion |
| `derivative_acceleration_ra_primary_error` | float | mas.yr**-3 | stat.error;phys.acceleration | Standard error of Time derivative of the acceleration (jerk) in right ascension of the primary source |
| `perspective_accel_in_secondary` | boolean |  | meta.code.status | Set if the input data of the secondary component has been modified to account for the perspective acceleration correction |
| `separation` | float | mas | pos.angDistance | Angular separation at the reference epoch |
| `acceleration_dec_primary_error` | float | mas.yr**-2 | stat.error;phys.acceleration | Standard error of Acceleration in DEC of the primary source |
| `astrometric_n_obs_al_secondary` | int |  | meta.number | Total astrometric transit observations in AL considered for the secondary source |
| `acceleration_ra_primary_error` | float | mas.yr**-2 | stat.error;phys.acceleration | Standard error of Acceleration in RA of the primary source |
| `acceleration_dec_primary` | double | mas.yr**-2 | phys.acceleration | Acceleration in DEC of the primary source |
| `fractional_mass_from_acceleration` | double |  | phys.mass;arith.ratio | Fractional mass derived from the acceleration |
| `rv_used` | short |  | meta.code.status | Availability and use of radial velocity |
| `obj_func_value` | float |  | stat.fit.param | Value of the objective function at the solution |
| `perspective_accel_in_primary` | boolean |  | meta.code.status | Set if the input data of the primary component has been modified to account for the perspective acceleration correction |
| `significance_of_additional_parameters` | double |  | stat.probability | significance of parameters added in the present model |
| `num_used_secondary` | int |  | meta.number | Number of used (binned CCD) along-scan transits used for the secondary source |
| `efficiency` | float |  | stat.fit.param | The efficiency of the solution, measuring the total amount of correlation between the fitted parameters |
| `total_mass_from_separation_au` | double | solMass | phys.mass | Total mass |
| `correlations` | float |  | stat.correlation | Vector form of the upper triangle of the correlation matrix |
| `secondary_inv_companion_mass_low_lim` | double | solMass | phys.mass | Lower limit on mass of invisible companion to secondary |
| `delta_bic_not_retained_models` | double |  | stat.fit.param | Delta BIC with respect to the other (non-adopted) models |
| `astrometric_n_good_obs_al_primary` | int |  | meta.number | Total astrometric transit observations in AL actually used for the primary source |
| `bic` | double |  | stat.param | BIC of the solution |
| `num_used_primary` | int |  | meta.number | Number of used (binned CCD) along-scan transits used for the primary source |
| `physical_flags` | boolean |  | meta.code.qual | Physical flags characterising the solution |
| `derivative_acceleration_dec_primary` | double | mas.yr**-3 | phys.acceleration | Time derivative of the accel. in DEC of the primary source |
| `n_outliers` | int |  | stat.fit.param | Number of outliers of the solution |
| `astrometric_jitter` | float | mas | stat.fit.param | Uncorrelated astrometric jitter term |
| `derivative_acceleration_dec_primary_error` | float | mas.yr**-3 | stat.error;phys.acceleration | Standard error of Time derivative of the acceleration (jerk) in declination of the primary source |
| `accelerations_angle` | double | deg | pos.angDistance | Angle between primary and secondary acceleration vectors at the reference epoch |
| `astrometric_n_obs_al_primary` | int |  | meta.number | Total astrometric transit observations in AL considered for the primary source |
| `fractional_mass_from_derivative_acceleration` | double |  | phys.mass;arith.ratio | Fractional mass derived from the derivative of the acceleration |
| `curvature_relative_motion_significance` | double |  | stat.fit.param | Significance of the relative-motion curvature |
| `astrometric_n_good_obs_al_secondary` | int |  | meta.number | Total astrometric transit observations in AL actually used for the secondary source |
| `parallax_significance` | double |  | stat.fit.goodness | Significance of the parallax |
| `radius_vector_acceleration_angle` | double | deg | pos.angDistance | Angle between separation vector and acceleration vector (of primary) at the reference epoch |
| `chi2_with_astrometric_jitter` | double |  | stat.fit.chi2 | chi2 with astrometric jitter for the solution |
| `primary_inv_companion_mass_low_lim` | double | solMass | phys.mass | Lower limit on mass of invisible companion to primary |
| `rv_primary_used_in_astrometry` | double | km.s**-1 | spect.dopplerVeloc.opt | Radial velocity used for perspective acceleration correction |
| `tuwe_primary` | double |  | stat.fit.param | Transit unit-weight error for the primary |
| `flags` | long |  | meta.code.qual | Quality flags for the achieved NSS solution |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `derivative_acceleration_ra_primary` | double | mas.yr**-3 | phys.acceleration | Time derivative of the accel. in RA of the primary source |
| `gof_without_astrometric_jitter` | double |  | stat.fit.goodness | Goodness of fit without astrometric jitter |
| `acceleration_ra_primary` | double | mas.yr**-2 | phys.acceleration | Acceleration in RA of the primary source |
| `gof_with_astrometric_jitter` | double |  | stat.fit.goodness | Goodness of fit with astrometric jitter |
| `rv_secondary_used_in_astrometry` | double | km.s**-1 | spect.dopplerVeloc.opt | Radial velocity used for perspective acceleration correction |
| `standard_dev_residual_al_primary` | double | mas | stat.stdev | Standard deviation of the AL residuals for component 1 |
| `standard_dev_residual_al_secondary` | double | mas | stat.stdev | Standard deviation of the AL residuals for component 2 |
| `tuwe_secondary` | double |  | stat.fit.param | Transit unit-weight error for the secondary |
| `dec_barycentre` | double | deg | pos.eq.dec | Barycentre declination at the reference epoch |
| `parallax` | double | mas | pos.parallax.trig | Parallax of the primary source |
| `parallax_error` | float | mas | stat.error;pos.parallax.trig | Standard error of parallax of the primary source |
| `pmdec_barycentre` | double | mas.yr**-1 | pos.pm;pos.eq.dec | Average proper motion of barycentre in declination |
| `pmra_barycentre` | double | mas.yr**-1 | pos.pm;pos.eq.ra | Average proper motion of barycentre in right ascension |
| `position_angle` | double | deg | pos.posAng | Position angle of the secondary as seen from the primary at the reference epoch |
| `ra_barycentre` | double | deg | pos.eq.ra | Barycentre right ascension at the reference epoch |
| `separation_au` | double | AU | pos.distance | Linear separation at the reference epoch |
| `solution_type` | char |  | meta.note | NSS model adopted |
| `source_id` | long |  | meta.id;meta.main | Source Identifier for the primary source |
| `source_id_secondary` | long |  | meta.id;meta.main | Source Identifier for the secondary source |

## gaiadr4.nss_two_body_orbit

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `gof` | float |  | stat.fit.goodness | goodness of fit in the Hipparcos sense |
| `mass_function` | float | solMass | phys.mass | The spectroscopic mass function of the SB1 solution |
| `original_solution_types` | char |  | meta.record | Original types of the solutions before combination |
| `correlations` | float |  | stat.correlation | Vector form of the upper triangle of the correlation matrix (column-major ordered) |
| `highest_peaks_ratio` | float |  | time.period;arith.ratio | The ratio of two highest significant peaks in the peridogram |
| `n_significant_periods` | int |  | meta.number | The number of significant peaks in the peridogram |
| `solution_type` | char |  | meta.note | NSS model adopted |
| `subtype` | char |  | meta.note | NSS model sub-type |
| `pmdec` | double | mas.yr**-1 | pos.pm;pos.eq.dec | Proper motion in declination direction |
| `ra_error` | float | mas | stat.error;pos.eq.ra | Standard error of right ascension |
| `dec_error` | float | mas | stat.error;pos.eq.dec | Standard error of declination |
| `pmdec_error` | float | mas.yr**-1 | stat.error;pos.pm;pos.eq.dec | Standard error of proper motion in declination direction |
| `pmra` | double | mas.yr**-1 | pos.pm;pos.eq.ra | Proper motion in right ascension direction |
| `pmra_error` | float | mas.yr**-1 | stat.error;pos.pm;pos.eq.ra | Standard error of proper motion in right ascension direction |
| `rv_used_in_astrometry` | float | km.s**-1 | spect.dopplerVeloc.opt;em.opt.I | Assumed radial velocity of the source used in the astrometric solution |
| `dec` | double | deg | pos.eq.dec;meta.main | Declination |
| `ra` | double | deg | pos.eq.ra;meta.main | Right ascension |
| `velocity_scan_angle_cosine2_error` | float | km.s**-1 | stat.fit.param | Standard error of fitted cosine value of the RV double scan angle model |
| `rv_n_good_obs_primary` | int |  | meta.number | Total number of radial velocities actually used for the primary |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `arg_periastron_error` | float | deg | stat.error;src.orbital.periastron | Standard error of Argument of periastron |
| `astrometric_n_obs_al` | int |  | meta.number | Total astrometric CCD observations in AL considered |
| `eclipse_time_secondary` | double | d | time.crossing | Time of mid-eclipse of the secondary by the primary |
| `astrometric_n_good_obs_al` | int |  | meta.number | Total astrometric CCD observations in AL actually used |
| `fill_factor_primary_error` | float |  | stat.error | Standard error of Fill factor of primary |
| `inclination_error` | float | deg | stat.error;src.orbital.inclination | Standard error of Orbital inclination |
| `efficiency` | float |  | stat.fit.param | Efficiency of the solution |
| `temperature_primary_error` | float | K | stat.error;phys.temperature.effective | Standard error of effective temperature of primary |
| `phot_g_n_good_obs` | int |  | meta.number | Total number of G photometry measurements actually used |
| `eclipse_time_primary` | double | d | time.crossing | Time of mid-eclipse of the primary by the secondary |
| `velocity_scan_angle_cosine1_error` | float | km.s**-1 | stat.fit.param | Standard error of fitted cosine value of the RV scan angle model |
| `flux_factor_cms_vim` | double |  | phot.flux;arith.ratio | Fcms / Fg flux factor |
| `bp_rank` | float |  | stat.fit.param | Rank of the BP-band solution |
| `bic` | float |  | stat.param | Bayesian Information Criterion |
| `semi_amplitude_primary_error` | float | km.s**-1 | stat.error;spect.dopplerVeloc.opt | Standard error of semi-amplitude of the primary |
| `astrometric_jitter` | float | mas | stat.fit.param | Astrometric jitter term |
| `inclination` | double | deg | src.orbital.inclination | Orbital inclination |
| `esinw` | double |  | src.orbital.eccentricity | Eccentricity times the sinus of the argument of periastron |
| `tuwe` | float |  | stat.error | Transit unit-weight error |
| `velocity_scan_angle_sine1_error` | float | km.s**-1 | stat.fit.param | Standard error of fitted sine value of the RV scan angle model |
| `f_statistics` | float |  | stat.value | An F-statistic between the solution chi-square and the variance of Vrads |
| `mass_ratio_error` | float |  | stat.error | Standard error of Mass ratio |
| `eccentricity_error` | float |  | stat.error;src.orbital.eccentricity | Standard error of eccentricity |
| `flags` | long |  | meta.code.qual | Quality flag for the achieved NSS solution |
| `g_rank` | float |  | stat.fit.param | Rank of the G-band solution |
| `phot_g_n_obs` | int |  | meta.number | Total number of G photometry measurements considered |
| `fill_factor_primary` | double |  | src.morph.param | Fill factor of primary |
| `conf_spectro_period` | float |  | stat.probability | The probability of the period for not being due to (gaussian white) noise. |
| `arg_periastron` | double | deg | src.orbital.periastron | Argument of periastron |
| `ecosw_error` | float |  | stat.error;src.orbital.eccentricity | Standard error on ecosw |
| `pos_ascending_node_error` | float | deg | stat.error;src.orbital.node | Standard error of the ascending node |
| `r_sphere_sum` | double |  | phys.size.radius | Sum of the radii of sphere having the same volume as the primary and secondary (in units of the semi-major axis |
| `obj_func_value` | float |  | stat.fit.param | value of the objective function at the solution |
| `temperature_ratio_definition` | short |  | meta.number | Code defining which fitting scenario did apply to the effective temperature |
| `sb2_orth_corr_coeff` | float |  | stat.correlation | The orthogonal correlation coefficient V2 vs V1 |
| `period` | double | d | time.period | Orbital Period |
| `center_of_mass_velocity_error` | float | km.s**-1 | stat.error;spect.dopplerVeloc.opt | Standard error of the velocity of the centre of mass |
| `fill_factor_secondary` | double |  | src.morph.param | Fill factor of secondary |
| `b_thiele_innes_error` | float | mas | stat.error;phys.angSize | Standard error of Thiele-Innes element B |
| `tuwe_uncertainty_rescaled` | boolean |  | meta.code.status | Have the transit-binned uncertainties been multiplied by the TUWE? |
| `semi_major_axis_error` | float | mas | stat.error;phys.angSize.smajAxis | Standard error of Angular semi-major axis of the photocentre or of the variable component |
| `velocity_scan_angle_sine2_error` | float | km.s**-1 | stat.fit.param | Standard error of fitted sine value of the RV double scan angle model |
| `ref_flux_g` | float | k'electron'.s**-1 | phot.flux;em.opt | Reference flux in the G band |
| `rv_n_obs_secondary` | int |  | meta.number | Total number of radial velocities considered for the secondary in the case of SB2 |
| `f_thiele_innes_error` | float | mas | stat.error;phys.angSize | Standard error of Thiele-Innes element F |
| `n_edge_observations` | int |  | meta.number | The number of observations at the edge |
| `rp_rank` | float |  | stat.fit.param | Rank of the RP-band solution |
| `astrometric_jitter_error` | float | mas | stat.fit.param | Astrometric jitter standard error |
| `a_thiele_innes_error` | float | mas | stat.error;phys.angSize | Standard error of Thiele-Innes element A |
| `bit_index` | long |  | meta.code.status | boolean mask for the fields in the correlation matrix |
| `bootstrap_probability` | float |  | stat.probability | Probability of the period being robust to a bootstrap procedure |
| `eclipse_duration_primary` | double | d | time.duration | Duration of primary eclipse assuming spherical components |
| `eclipse_duration_secondary` | double | d | time.duration | Duration of secondary eclipse assuming spherical components |
| `ecosw` | double |  | src.orbital.eccentricity | Eccentricity times the cosinus of the argument of periastron |
| `esinw_error` | float |  | stat.error;src.orbital.eccentricity | Standard error on esinw |
| `fill_factor_secondary_error` | float |  | stat.error | Standard error of Fill factor of secondary |
| `flux_factor_cms_vim_error` | float |  | stat.error;phot.flux | Standard error of reference flux factor |
| `g_luminosity_ratio` | float |  | phys.luminosity;arith.ratio | Ratio of the G-band luminosity of the secondary over the primary |
| `g_thiele_innes_error` | float | mas | stat.error;phys.angSize | Standard error of Thiele-Innes element G |
| `largest_gap_in_phase` | double |  | time.phase | The width of the largest gap in the phase |
| `n_sucessive_empty_bins` | int |  | meta.number | The number of empty bins when splitting RV into bins |
| `period_error` | float | d | stat.error;time.period | Standard error of Orbital Period |
| `r_l1_point_sum` | double |  | phys.size.radius | L1-pointing radii of primary and secondary (in units of the semi-major axis) |
| `r_pole_sum` | double |  | phys.size.radius | Sum of the polar radii of primary and secondary (in units of the semi-major axis) |
| `rv_n_good_obs_secondary` | int |  | meta.number | Total number of radial velocities actually used for the secondary in the case of SB2 |
| `rv_n_obs_primary` | int |  | meta.number | Total number of radial velocities considered for the primary |
| `rv_used` | short |  | meta.code.status | Availability and use of radial velocity |
| `semi_amplitude_secondary_error` | float | km.s**-1 | stat.error;spect.dopplerVeloc.opt | Standard error of The semiamplitude of the radial velocity curve for second component |
| `significance` | float |  | stat.fit.param | The significance of the solution (i.e. how worth keeping a model is) |
| `temperature_ratio` | double |  | phys.temperature;arith.ratio | Ratio of the effective temperatures |
| `temperature_ratio_error` | float |  | stat.error;phys.temperature | Standard error of the ratio of the effective temperatures |
| `temperature_secondary_error` | float | K | stat.error;phys.temperature.effective | Standard error of effective temperature of secondary |
| `t_periastron_error` | float | d | stat.error;time.epoch | Standard error of Periastron epoch |
| `velocity_scan_angle_cosine1` | double | km.s**-1 | stat.fit.param | Fitted cosine value of the radial velocity scan angle model |
| `velocity_scan_angle_cosine2` | double | km.s**-1 | stat.fit.param | Fitted cosine value of the radial velocity double scan angle model |
| `velocity_scan_angle_sine1` | double | km.s**-1 | stat.fit.param | Fitted sine value of the radial velocity scan angle model |
| `velocity_scan_angle_sine2` | double | km.s**-1 | stat.fit.param | Fitted sine value of the radial velocity double scan angle model |
| `a_thiele_innes` | double | mas | phys.angSize | Thiele-Innes element A |
| `b_thiele_innes` | double | mas | phys.angSize | Thiele-Innes element B |
| `center_of_mass_velocity` | double | km.s**-1 | spect.dopplerVeloc.opt | The velocity of the centre of mass |
| `eccentricity` | double |  | src.orbital.eccentricity | eccentricity |
| `f_thiele_innes` | double | mas | phys.angSize | Thiele-Innes element F |
| `g_thiele_innes` | double | mas | phys.angSize | Thiele-Innes element G |
| `mass_ratio` | double |  | phys.mass;arith.ratio | Mass ratio |
| `parallax` | double | mas | pos.parallax.trig | Parallax |
| `parallax_error` | float | mas | stat.error;pos.parallax.trig | Standard error of parallax |
| `pos_ascending_node` | double | deg | pos.posAng;src.orbital.node | Position angle of the ascending node |
| `semi_amplitude_primary` | double | km.s**-1 | spect.dopplerVeloc.opt | Semi-amplitude of the radial velocity curve for first component |
| `semi_amplitude_secondary` | double | km.s**-1 | spect.dopplerVeloc.opt | The semiamplitude of the radial velocity curve for second component |
| `semi_major_axis` | double | mas | src.orbital;phys.angSize.smajAxis | Angular semi-major axis of the photocentre or of the variable component |
| `source_id` | long |  | meta.id;meta.main | Source Identifier |
| `temperature_primary` | double | K | phys.temperature.effective | Effective temperature of primary |
| `temperature_secondary` | double | K | phys.temperature.effective | Effective temperature of secondary |
| `t_periastron` | double | d | time.epoch | Periastron epoch |

## gaiadr4.nss_two_body_orbit_supp

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `pmdec_error` | float | mas.yr**-1 | stat.error;pos.pm;pos.eq.dec | Standard error of proper motion in declination direction |
| `dec_error` | float | mas | stat.error;pos.eq.dec | Standard error of declination |
| `pmra` | double | mas.yr**-1 | pos.pm;pos.eq.ra | Proper motion in right ascension direction |
| `ra_error` | float | mas | stat.error;pos.eq.ra | Standard error of right ascension |
| `pmdec` | double | mas.yr**-1 | pos.pm;pos.eq.dec | Proper motion in declination direction |
| `pmra_error` | float | mas.yr**-1 | stat.error;pos.pm;pos.eq.ra | Standard error of proper motion in right ascension direction |
| `rv_used_in_astrometry` | float | km.s**-1 | spect.dopplerVeloc.opt;em.opt.I | Assumed radial velocity of the source used in the astrometric solution |
| `dec` | double | deg | pos.eq.dec;meta.main | Declination |
| `ra` | double | deg | pos.eq.ra;meta.main | Right ascension |
| `astrometric_jitter` | float | mas | stat.fit.param | Astrometric jitter term |
| `semi_amplitude_primary_error` | float | km.s**-1 | stat.error;spect.dopplerVeloc.opt | Standard error of semi-amplitude of the primary |
| `bic` | float |  | stat.param | Bayesian Information Criterion |
| `g_thiele_innes_error` | float | mas | stat.error;phys.angSize | Standard error of Thiele-Innes element G |
| `bp_rank` | float |  | stat.fit.param | Rank of the BP-band solution |
| `velocity_scan_angle_cosine1_error` | float | km.s**-1 | stat.fit.param | Standard error of fitted cosine value of the RV scan angle model |
| `flux_factor_cms_vim` | double |  | phot.flux;arith.ratio | Fcms / Fg flux factor |
| `eclipse_time_primary` | double | d | time.crossing | Time of mid-eclipse of the primary by the secondary |
| `semi_amplitude_secondary_error` | float | km.s**-1 | stat.error;spect.dopplerVeloc.opt | Standard error of The semiamplitude of the radial velocity curve for second component |
| `phot_g_n_good_obs` | int |  | meta.number | Total number of G photometry measurements actually used |
| `flux_factor_cms_vim_error` | float |  | stat.error;phot.flux | Standard error of reference flux factor |
| `efficiency` | float |  | stat.fit.param | Efficiency of the solution |
| `mass_ratio_error` | float |  | stat.error | Standard error of Mass ratio |
| `temperature_primary_error` | float | K | stat.error;phys.temperature.effective | Standard error of effective temperature of primary |
| `inclination_error` | float | deg | stat.error;src.orbital.inclination | Standard error of Orbital inclination |
| `velocity_scan_angle_sine1` | double | km.s**-1 | stat.fit.param | Fitted sine value of the radial velocity scan angle model |
| `flags` | long |  | meta.code.qual | Quality flag for the achieved NSS solution |
| `eccentricity_error` | float |  | stat.error;src.orbital.eccentricity | Standard error of eccentricity |
| `g_luminosity_ratio` | float |  | phys.luminosity;arith.ratio | Ratio of the G-band luminosity of the secondary over the primary |
| `f_statistics` | float |  | stat.value | An F-statistic between the solution chi-square and the variance of Vrads |
| `velocity_scan_angle_sine1_error` | float | km.s**-1 | stat.fit.param | Standard error of fitted sine value of the RV scan angle model |
| `original_solution_types` | char |  | meta.record | Original types of the solutions before combination |
| `tuwe` | float |  | stat.error | Transit unit-weight error |
| `esinw` | double |  | src.orbital.eccentricity | Eccentricity times the sinus of the argument of periastron |
| `inclination` | double | deg | src.orbital.inclination | Orbital inclination |
| `rv_n_good_obs_primary` | int |  | meta.number | Total number of radial velocities actually used for the primary |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `astrometric_jitter_error` | float | mas | stat.fit.param | Astrometric jitter standard error |
| `rv_n_good_obs_secondary` | int |  | meta.number | Total number of radial velocities actually used for the secondary in the case of SB2 |
| `largest_gap_in_phase` | double |  | time.phase | The width of the largest gap in the phase |
| `velocity_scan_angle_cosine2_error` | float | km.s**-1 | stat.fit.param | Standard error of fitted cosine value of the RV double scan angle model |
| `a_thiele_innes_error` | float | mas | stat.error;phys.angSize | Standard error of Thiele-Innes element A |
| `mass_function` | float | solMass | phys.mass | The spectroscopic mass function of the SB1 solution |
| `ecosw` | double |  | src.orbital.eccentricity | Eccentricity times the cosinus of the argument of periastron |
| `gof` | float |  | stat.fit.goodness | goodness of fit in the Hipparcos sense |
| `esinw_error` | float |  | stat.error;src.orbital.eccentricity | Standard error on esinw |
| `parallax` | double | mas | pos.parallax.trig | Parallax |
| `fill_factor_primary_error` | float |  | stat.error | Standard error of Fill factor of primary |
| `bootstrap_probability` | float |  | stat.probability | Probability of the period being robust to a bootstrap procedure |
| `astrometric_n_good_obs_al` | int |  | meta.number | Total astrometric CCD observations in AL actually used |
| `eclipse_time_secondary` | double | d | time.crossing | Time of mid-eclipse of the secondary by the primary |
| `velocity_scan_angle_sine2` | double | km.s**-1 | stat.fit.param | Fitted sine value of the radial velocity double scan angle model |
| `astrometric_n_obs_al` | int |  | meta.number | Total astrometric CCD observations in AL considered |
| `velocity_scan_angle_cosine2` | double | km.s**-1 | stat.fit.param | Fitted cosine value of the radial velocity double scan angle model |
| `eclipse_duration_secondary` | double | d | time.duration | Duration of secondary eclipse assuming spherical components |
| `n_significant_periods` | int |  | meta.number | The number of significant peaks in the peridogram |
| `rv_used` | short |  | meta.code.status | Availability and use of radial velocity |
| `bit_index` | long |  | meta.code.status | boolean mask for the fields in the correlation matrix |
| `correlations` | float |  | stat.correlation | Vector form of the upper triangle of the correlation matrix (column-major ordered) |
| `temperature_secondary_error` | float | K | stat.error;phys.temperature.effective | Standard error of effective temperature of secondary |
| `tuwe_uncertainty_rescaled` | boolean |  | meta.code.status | Have the transit-binned uncertainties been multiplied by the TUWE? |
| `b_thiele_innes_error` | float | mas | stat.error;phys.angSize | Standard error of Thiele-Innes element B |
| `f_thiele_innes_error` | float | mas | stat.error;phys.angSize | Standard error of Thiele-Innes element F |
| `rp_rank` | float |  | stat.fit.param | Rank of the RP-band solution |
| `n_edge_observations` | int |  | meta.number | The number of observations at the edge |
| `semi_major_axis_error` | float | mas | stat.error;phys.angSize.smajAxis | Standard error of Angular semi-major axis of the photocentre or of the variable component |
| `rv_n_obs_primary` | int |  | meta.number | Total number of radial velocities considered for the primary |
| `t_periastron_error` | float | d | stat.error;time.epoch | Standard error of Periastron epoch |
| `phot_g_n_obs` | int |  | meta.number | Total number of G photometry measurements considered |
| `g_rank` | float |  | stat.fit.param | Rank of the G-band solution |
| `fill_factor_primary` | double |  | src.morph.param | Fill factor of primary |
| `fill_factor_secondary` | double |  | src.morph.param | Fill factor of secondary |
| `highest_peaks_ratio` | float |  | time.period;arith.ratio | The ratio of two highest significant peaks in the peridogram |
| `center_of_mass_velocity_error` | float | km.s**-1 | stat.error;spect.dopplerVeloc.opt | Standard error of the velocity of the centre of mass |
| `period` | double | d | time.period | Orbital Period |
| `r_l1_point_sum` | double |  | phys.size.radius | L1-pointing radii of primary and secondary (in units of the semi-major axis) |
| `velocity_scan_angle_cosine1` | double | km.s**-1 | stat.fit.param | Fitted cosine value of the radial velocity scan angle model |
| `obj_func_value` | float |  | stat.fit.param | value of the objective function at the solution |
| `sb2_orth_corr_coeff` | float |  | stat.correlation | The orthogonal correlation coefficient V2 vs V1 |
| `arg_periastron_error` | float | deg | stat.error;src.orbital.periastron | Standard error of Argument of periastron |
| `conf_spectro_period` | float |  | stat.probability | The probability of the period for not being due to (gaussian white) noise. |
| `eclipse_duration_primary` | double | d | time.duration | Duration of primary eclipse assuming spherical components |
| `ecosw_error` | float |  | stat.error;src.orbital.eccentricity | Standard error on ecosw |
| `fill_factor_secondary_error` | float |  | stat.error | Standard error of Fill factor of secondary |
| `n_sucessive_empty_bins` | int |  | meta.number | The number of empty bins when splitting RV into bins |
| `period_error` | float | d | stat.error;time.period | Standard error of Orbital Period |
| `pos_ascending_node_error` | float | deg | stat.error;src.orbital.node | Standard error of the ascending node |
| `ref_flux_g` | float | k'electron'.s**-1 | phot.flux;em.opt | Reference flux in the G band |
| `r_pole_sum` | double |  | phys.size.radius | Sum of the polar radii of primary and secondary (in units of the semi-major axis) |
| `r_sphere_sum` | double |  | phys.size.radius | Sum of the radii of sphere having the same volume as the primary and secondary (in units of the semi-major axis |
| `rv_n_obs_secondary` | int |  | meta.number | Total number of radial velocities considered for the secondary in the case of SB2 |
| `significance` | float |  | stat.fit.param | The significance of the solution (i.e. how worth keeping a model is) |
| `temperature_ratio` | double |  | phys.temperature;arith.ratio | Ratio of the effective temperatures |
| `temperature_ratio_definition` | short |  | meta.number | Code defining which fitting scenario did apply to the effective temperature |
| `temperature_ratio_error` | float |  | stat.error;phys.temperature | Standard error of the ratio of the effective temperatures |
| `velocity_scan_angle_sine2_error` | float | km.s**-1 | stat.fit.param | Standard error of fitted sine value of the RV double scan angle model |
| `arg_periastron` | double | deg | src.orbital.periastron | Argument of periastron |
| `a_thiele_innes` | double | mas | phys.angSize | Thiele-Innes element A |
| `b_thiele_innes` | double | mas | phys.angSize | Thiele-Innes element B |
| `center_of_mass_velocity` | double | km.s**-1 | spect.dopplerVeloc.opt | The velocity of the centre of mass |
| `eccentricity` | double |  | src.orbital.eccentricity | eccentricity |
| `f_thiele_innes` | double | mas | phys.angSize | Thiele-Innes element F |
| `g_thiele_innes` | double | mas | phys.angSize | Thiele-Innes element G |
| `mass_ratio` | double |  | phys.mass;arith.ratio | Mass ratio |
| `parallax_error` | float | mas | stat.error;pos.parallax.trig | Standard error of parallax |
| `pos_ascending_node` | double | deg | pos.posAng;src.orbital.node | Position angle of the ascending node |
| `semi_amplitude_primary` | double | km.s**-1 | spect.dopplerVeloc.opt | Semi-amplitude of the radial velocity curve for first component |
| `semi_amplitude_secondary` | double | km.s**-1 | spect.dopplerVeloc.opt | The semiamplitude of the radial velocity curve for second component |
| `semi_major_axis` | double | mas | src.orbital;phys.angSize.smajAxis | Angular semi-major axis of the photocentre or of the variable component |
| `solution_type` | char |  | meta.note | NSS model adopted |
| `source_id` | long |  | meta.id;meta.main | Source Identifier |
| `subtype` | char |  | meta.note | NSS model sub-type |
| `temperature_primary` | double | K | phys.temperature.effective | Effective temperature of primary |
| `temperature_secondary` | double | K | phys.temperature.effective | Effective temperature of secondary |
| `t_periastron` | double | d | time.epoch | Periastron epoch |

## gaiadr4.nss_vim_fl

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `correlations` | float |  | stat.correlation | Vector form of the upper triangle of the correlation matrix |
| `solution_type` | char |  | meta.note | NSS model adopted |
| `ra_error` | float | mas | stat.error;pos.eq.ra | Standard error of right ascension |
| `pmra_error` | float | mas.yr**-1 | stat.error;pos.pm;pos.eq.ra | Standard error of proper motion in right ascension direction |
| `pmra` | double | mas.yr**-1 | pos.pm;pos.eq.ra | Proper motion in right ascension direction |
| `pmdec_error` | float | mas.yr**-1 | stat.error;pos.pm;pos.eq.dec | Standard error of proper motion in declination direction |
| `dec_error` | float | mas | stat.error;pos.eq.dec | Standard error of declination |
| `pmdec` | double | mas.yr**-1 | pos.pm;pos.eq.dec | Proper motion in declination direction |
| `dec` | double | deg | pos.eq.dec;meta.main | Declination |
| `derivative_vim_d_dec` | double | mas.yr**-1 | pos.pm;pos.eq.dec | Time derivative of VIM coordinate offset in DEC |
| `ra` | double | deg | pos.eq.ra;meta.main | Right ascension |
| `vim_d_dec_error` | float | mas | stat.error;pos.eq.dec | Standard error of VIM coordinate offset in Dec |
| `efficiency` | float |  | stat.fit.param | Significance of the solution (i.e. how worth keeping a model is) |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `derivative_vim_d_dec_error` | float | mas.yr**-1 | stat.error;pos.pm | Standard error of Time derivative of VIM coordinate offset in DEC |
| `astrometric_n_obs_al` | int |  | meta.number | Total astrometric CCD observations in AL considered |
| `tuwe` | float |  | stat.error | Transit unit-weight error |
| `rv_used` | short |  | meta.code.status | Availability and use of radial velocity |
| `astrometric_jitter` | float | mas | stat.fit.param | Uncorrelated astrometric jitter term |
| `significance` | float |  | stat.fit.param | The significance of the solution (i.e. how worth keeping a model is) |
| `vim_d_ra_error` | float | mas | stat.error;pos.eq.ra | Standard error of VIM coordinate offset in RA |
| `obj_func_value` | float |  | stat.fit.param | Value of the objective function at the solution |
| `tuwe_uncertainty_rescaled` | boolean |  | meta.code.status | Have the transit-binned uncertainties been multiplied by the TUWE? |
| `derivative_vim_d_ra_error` | float | mas.yr**-1 | stat.error;pos.pm | Standard error of Time derivative of VIM coordinate offset  in RA |
| `ref_flux_g` | float | 'electron'.s**-1 | phot.flux;em.opt | Reference flux in the G band |
| `astrometric_n_good_obs_al` | int |  | meta.number | Total astrometric CCD observations in AL actually used |
| `gof` | float |  | stat.fit.goodness | Goodness of fit in the Hipparcos sense |
| `flags` | long |  | meta.code.qual | Quality flags for the achieved NSS solution |
| `derivative_vim_d_ra` | double | mas.yr**-1 | pos.pm;pos.eq.ra | Time derivative of VIM coordinate offset in RA |
| `parallax` | double | mas | pos.parallax.trig | Parallax |
| `parallax_error` | float | mas | stat.error;pos.parallax.trig | Standard error of parallax |
| `source_id` | long |  | meta.id;meta.main | Source Identifier |
| `vim_d_dec` | double | mas | pos.eq.dec | VIM coordinate offset in DEC |
| `vim_d_ra` | double | mas | pos.eq.ra | VIM coordinate offset in RA |

## gaiadr4.oa_neuron_information

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `classlabel` | char |  | meta.code.class | Astronomical class estimated for the neuron |
| `template_name` | char |  | meta.record | Name of the template used to describe the neuron |
| `distance_percentile68` | float |  | stat.value | 68th percentile value for the intra-neuron distance distribution |
| `pm_dec_mean` | float | mas.yr**-1 | pos.pm;stat.mean | Mean value of the proper motion in declination for the sources that belong to the neuron |
| `distance_fwhm_norm` | float |  | stat.value | Normalized FWHM value for the intra-neuron distance distribution |
| `gal_latitude_min` | float | deg | pos.galactic.lat;stat.min | Minimum galactic latitude for the sources that belong to the neuron |
| `parallax_max` | float | mas | pos.parallax.trig;stat.max | Maximum parallax value for the sources that belong to the neuron |
| `som_id` | long |  | meta.id | Self-Organised Map identifier |
| `intra_neuron_distance_std_dev` | float |  | stat.value | Standard deviation of the squared Euclidean distance between each of the XP sources in the neuron and the neuron prototype |
| `pm_dec_min` | float | mas.yr**-1 | pos.pm;stat.min | Minimum value of the proper motion in declination for the sources that belong to the neuron |
| `neuron_column_index` | short |  | meta.id | Column index of the neuron in the Self-Organised Map lattice |
| `bp_transits_max` | float |  | meta.number;stat.max | Maximum value of the number of BP transits for the sources that belong to the neuron |
| `pm_ra_max` | float | mas.yr**-1 | pos.pm;stat.max | Maximum value of the proper motion in right ascension for the sources that belong to the neuron |
| `distance_i_q_r` | float |  | stat.value | Inter-Quartile Range value for the intra-neuron distance distribution |
| `ruwe_min` | float |  | stat.weight;stat.min | Minimum value of the renormalised unit weight error for the sources that belong to the neuron |
| `neuron_id` | long |  | meta.id | Neuron identifier |
| `inter_neuron_distance_max` | float |  | stat.value | Maximum value of the squared Euclidean distance between the neuron XP prototype and the XP prototypes of its immediate neighbours |
| `pm_ra_mean` | float | mas.yr**-1 | pos.pm;stat.mean | Mean value of the proper motion in right ascension for the sources that belong to the neuron |
| `centroid_distance` | float |  | meta.id | Squared Euclidean distance between the centroid XP spectrum and the neuron XP prototype |
| `hits` | int |  | meta.number | Number of sources populating the neuron |
| `intra_neuron_distance_max` | float |  | stat.value | Maximum squared Euclidean distance between each of the XP sources in the neuron and the neuron prototype |
| `bp_mag_std_dev` | float | mag | stat.error;phot.mag;em.opt.B | Standard deviation of the BP-band magnitudes for the sources that belong to the neuron |
| `g_mag_min` | float | mag | phot.mag;stat.min | Minimum G-band magnitude value for the sources that belong to the neuron |
| `pm_dec_max` | float | mas.yr**-1 | pos.pm;stat.max | Maximum value of the proper motion in declination for the sources that belong to the neuron |
| `distance_fwhm` | float |  | stat.value | Full Width at Half Maximum value for the intra-neuron distance distribution |
| `inter_neuron_distance_mean` | float |  | stat.value | Mean value of the squared Euclidean distance between the neuron XP prototype and the XP prototypes of its immediate neighbours |
| `pm_ra_std_dev` | float | mas.yr**-1 | stat.error;pos.pm | Standard deviation of the proper motion in right ascension for the sources that belong to the neuron |
| `rp_mag_max` | float | mag | phot.mag;stat.max | Maximum RP-band magnitude value for the sources that belong to the neuron |
| `inter_neuron_distance_min` | float |  | stat.value | Minimum value of the squared Euclidean distance between the neuron XP prototype and the XP prototypes of its immediate neighbours |
| `inter_neuron_distance_std_dev` | float |  | stat.value | Standard deviation of the squared Euclidean distance between the neuron XP prototype and the XP prototypes of its immediate neighbours |
| `bp_mag_min` | float | mag | phot.mag;stat.min | Minimum BP-band magnitude value for the sources that belong to the neuron |
| `rp_transits_min` | float |  | meta.number;stat.min | Minimum value of the number of RP transits for the sources that belong to the neuron |
| `bp_transits_mean` | float |  | meta.number | Mean value of the number of  BP transits for the sources that belong to the neuron |
| `intra_neuron_distance_mean` | float |  | stat.value | Mean value of the squared Euclidean distance between each of the XP sources in the neuron and the neuron prototype |
| `bp_mag_max` | float | mag | phot.mag;stat.max | Maximum BP-band magnitude value for the sources that belong to the neuron |
| `bprp_colour_std_dev` | float | mag | stat.stdev | Standard deviation of the BP minus RP colours for the sources that belong to the neuron |
| `gal_latitude_std_dev` | float | deg | stat.error;pos.galactic.lat | Standard deviation of the galactic latitude values for the sources that belong to the neuron |
| `quality_category` | short |  | meta.code.qual | Quality category assigned to the neuron, where 0 corresponds to the most homogeneous neurons and 6 to the most heterogeneous ones |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `bp_transits_std_dev` | float |  | stat.stdev | Standard deviation of the number of BP transits for the sources that belong to the neuron |
| `bprp_colour_max` | float | mag | phot.color;stat.max | Maximum BP minus RP colour value for the sources that belong to the neuron |
| `intra_neuron_distance_min` | float |  | stat.value | Minimum squared Euclidean distance between each of the XP sources in the neuron and the neuron prototype |
| `rp_mag_std_dev` | float | mag | stat.error;phot.mag;em.opt.R | Standard deviation of the RP-band magnitudes for the sources that belong to the neuron |
| `bprp_colour_mean` | float | mag | phot.color;stat.mean | Mean of the BP minus RP colours for the sources that belong to the neuron |
| `bp_mag_mean` | float | mag | phot.mag;stat.mean | Mean of the BP-band magnitudes for the sources that belong to the neuron |
| `rp_mag_min` | float | mag | phot.mag;stat.min | Minimum RP-band magnitude value for the sources that belong to the neuron |
| `g_mag_max` | float | mag | phot.mag;stat.max | Maximum G-band magnitude value for the sources that belong to the neuron |
| `bprp_colour_min` | float | mag | phot.color;stat.min | Minimum BP minus RP colour value for the sources that belong to the neuron |
| `rp_mag_mean` | float | mag | phot.mag;stat.mean | Mean of the RP-band magnitudes for the sources that belong to the neuron |
| `pm_dec_std_dev` | float | mas.yr**-1 | stat.error;pos.pm | Standard deviation of the proper motion in declination for the sources that belong to the neuron |
| `gal_latitude_mean` | float | deg | pos.galactic.lat;stat.mean | Mean galactic latitude for the sources that belong to the neuron |
| `distance_percentile25` | float |  | stat.value | 25th percentile value for the intra-neuron distance distribution |
| `g_mag_mean` | float | mag | phot.mag;em.opt | Mean of the G-band magnitudes for the sources that belong to the neuron |
| `gal_latitude_max` | float | deg | pos.galactic.lat;stat.max | Maximum galactic latitude for the sources that belong to the neuron |
| `pm_ra_min` | float | mas.yr**-1 | pos.pm;stat.min | Minimum value of the proper motion in right ascension for the sources that belong to the neuron |
| `ruwe_max` | float |  | stat.weight;stat.max | Maximum value of the renormalised unit weight error for the sources that belong to the neuron |
| `rp_transits_max` | float |  | meta.number;stat.max | Maximum value of the number of RP transits for the sources that belong to the neuron |
| `parallax_min` | float | mas | pos.parallax.trig;stat.min | Minimum parallax value for the sources that belong to the neuron |
| `template_distance` | float |  | meta.id | Squared Euclidean distance between the reference XP template and the neuron XP prototype |
| `distance_percentile95` | float |  | stat.value | 95th percentile value for the intra-neuron distance distribution |
| `parallax_mean` | float | mas | pos.parallax.trig;stat.mean | Mean parallax value for the sources that belong to the neuron |
| `g_mag_std_dev` | float | mag | stat.error;phot.mag;em.opt | Standard deviation of the G-band magnitudes for the sources that belong to the neuron |
| `ruwe_std_dev` | float |  | stat.stdev | Standard deviation of the renormalised unit weight error for the sources that belong to the neuron |
| `neuron_row_index` | short |  | meta.id | Row index of the neuron in the Self-Organised Map lattice |
| `distance_skew` | float |  | stat.value | Skewness value for the intra-neuron distance distribution |
| `parallax_std_dev` | float | mas | stat.error;pos.parallax.trig | Standard deviation of the parallax values for the sources that belong to the neuron |
| `bp_transits_min` | float |  | meta.number;stat.min | Minimum value of the number of BP transits for the sources that belong to the neuron |
| `centroid_id` | long |  | meta.id | Identifier of the Gaia source that minimizes the classification distance to the neuron |
| `distance_kurtosis` | float |  | stat.value | Kurtosis value for the intra-neuron distance distribution |
| `distance_percentile50` | float |  | stat.value | 50th percentile value for the intra-neuron distance distribution |
| `distance_percentile75` | float |  | stat.value | 75th percentile value for the intra-neuron distance distribution |
| `rp_transits_std_dev` | float |  | stat.stdev | Standard deviation of the number of RP transits for the sources that belong to the neuron |
| `ruwe_mean` | float |  | stat.weight;stat.mean | Mean value of the renormalised unit weight error for the sources that belong to the neuron |
| `rp_transits_mean` | float |  | meta.number;stat.mean | Mean value of the number of  RP transits for the sources that belong to the neuron |

## gaiadr4.oa_neuron_xp_spectra

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `xp_spectrum_template_flux` | float |  | stat.fit.param | Normalised flux for the preprocessed XP spectrum corresponding to the neuron template |
| `neuron_row_index` | short |  | meta.id | Row index of the neuron in the Self-Organised Map lattice |
| `som_id` | long |  | meta.id | Self-Organised Map identifier |
| `xp_spectrum_prototype_wavelength` | float | nm | em.wl.central | Wavelength associated with the XP spectrum flux values |
| `neuron_id` | long |  | meta.id | Neuron identifier |
| `neuron_column_index` | short |  | meta.id | Column index of the neuron in the Self-Organised Map lattice |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `xp_spectrum_prototype_flux` | float |  | stat.fit.param | Normalised flux for the preprocessed XP spectrum that best represents the neuron |

## gaiadr4.onboard_detection_af_xp

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `virtual_object_flag` | short |  | meta.code.status | Flag indicating virtual objects |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `transit_id` | long |  | meta.id;meta.main | Transit Identifier |
| `res_ref_time` | short | 50ns | time.epoch;arith.diff | Residual (high-resolution) reference time |
| `g_class` | short |  | obs.param | Sampling class |
| `xp_offset` | short |  | instr.offset | XP Offset |
| `g_priority` | short |  | obs.param | Priority of the observation used by the VPU |
| `sp_variant` | short |  | meta.code | Variant of the Star Packet |
| `g_mag` | short |  | phot.mag;em.opt | Onboard G magnitude estimate |
| `ra_low_precision` | float | deg | pos.eq.ra | Rough right ascension of window centre |
| `dec_low_precision` | float | deg | pos.eq.dec | Rough declination of window centre |

## gaiadr4.onboard_detection_rvs

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `rvs_offset` | short |  | instr.offset | RVS offset |
| `rvs_priority` | short |  | obs.param | Priority of the observation used by the VPU |
| `ra_low_precision` | float | deg | pos.eq.ra | Rough right ascension of window centre |
| `rvs_mag` | short |  | phot.mag;em.opt | Special onboard RVS magnitude estimate |
| `res_ref_time` | short | 50ns | time.epoch;arith.diff | Residual (high-resolution) reference time |
| `transit_id` | long |  | meta.id;meta.main | Transit Identifier |
| `g_rvs_class` | short |  | obs.param | Sampling class |
| `virtual_object_flag` | short |  | meta.code.status | Flag indicating virtual objects |
| `dec_low_precision` | float | deg | pos.eq.dec | Rough declination of window centre |
| `rotation_phase` | short |  | obs.param | Satellite rotation phase, i.e. sun azimuth |
| `solution_id` | long |  | meta.version | Solution Identifier |

## gaiadr4.onboard_sso_af_detection

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `dec` | double | deg | pos.eq.dec | declination |
| `vz_gaia_geocentric` | double | AU.d**-1 | phys.veloc;pos.geocentric;pos.cartesian.z | Geocentric z velocity of Gaia |
| `vy_gaia_geocentric` | double | AU.d**-1 | phys.veloc;pos.geocentric;pos.cartesian.y | Geocentric y velocity of Gaia |
| `y_gaia_geocentric` | double | AU | pos.cartesian.y;pos.geocentric | Geocentric y position of Gaia |
| `x_gaia_geocentric` | double | AU | pos.cartesian.x;pos.geocentric | Geocentric x position of Gaia |
| `z_gaia_geocentric` | double | AU | pos.cartesian.z;pos.geocentric | Geocentric z position of Gaia |
| `ra` | double | deg | pos.eq.ra | right ascension |
| `vx_gaia_geocentric` | double | AU.d**-1 | phys.veloc;pos.geocentric;pos.cartesian.x | Geocentric x velocity of Gaia |
| `number_mp` | long |  | meta.id.cross | Source number following MPC conventions |
| `transit_id` | long |  | meta.id.cross | Transit Identifier |
| `type` | short |  | meta.code.class | Object type |
| `fov` | short |  | instr.tel;instr.fov | Field of view |
| `denomination` | char |  | meta.id.cross | object name |
| `epoch` | double | d | time.epoch | TCB epoch |
| `approx_g_mag` | double | mag | phot.mag | approximate G magnitude |

## gaiadr4.optical_pair

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `separation` | double | mas | pos.angDistance | Angular separation |
| `source_id_secondary` | long |  | meta.id;meta.main | Source Identifier for the secondary source |
| `acceleration_flag` | short |  | meta.code.qual | Flag indicative of acceleration solution in the pair |
| `source_id` | long |  | meta.id;meta.main | Source Identifier for the primary source |

## gaiadr4.qso_candidates

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `classlabel_dsc_allos` | char |  | meta.code.class | Class assigned by DSC based on the probability from its Allosmod classifier |
| `classlabel_oa` | char |  | meta.code.class | Class assigned by OA in the neuron that represents the source |
| `classlabel_dsc_spec` | char |  | meta.code.class | Class assigned by DSC based on the probability from its Specmod classifier |
| `classlabel_dsc_supp` | char |  | meta.code.class | Class assigned by DSC based on the probability from its CombmodSupp classifier |
| `flags_dsc` | char |  | meta.code.status | Flag reporting the DSC processing status per source |
| `classlabel_dsc_joint` | char |  | meta.code.class | Class assigned by DSC based on the probability from its Specmod and Allosmod classifiers |
| `classlabel_dsc` | char |  | meta.code.class | Class assigned by DSC based on the probability from its Combmod classifier |
| `classlabel_dsc_alpha` | char |  | meta.code.class | Class assigned by DSC based on the probability from its CombmodAlpha classifier |
| `classlabel_dsc_spec_supp` | char |  | meta.code.class | Class assigned by DSC based on the probability from its SpecmodSupp classifier |
| `classlabel_uca` | char |  | meta.code.class | Class assigned by UCA in the neuron that represents the source |
| `vari_best_class_name` | char |  | meta.code.class | Name of photometric variability best class as listed in Gaia source |
| `intensity_quasar` | double | 'electron'.s**-1.pixel**-1 | phot.flux;em.opt | Fitted intensity of the quasar at its centre |
| `intensity_quasar_error` | double | 'electron'.s**-1.pixel**-1 | stat.error;phot.flux;em.opt | Error on the fitted intensity of the quasar at its centre |
| `flags_qsoc` | long |  | meta.code.status | Processing flags from QSOC |
| `source_selection_flags` | int |  | meta.code.status | Bit indicative of whether the input data from a given module met the source list eligibility criteria for the source of interest |
| `n_sersic` | float |  | src.morph.param | Fitted Sérsic index |
| `gmag_qsoc_upper` | float | mag | phys.magAbs;stat.param | The absolute G magnitude of the quasar upper confidence level |
| `fractional_variability_g` | float |  | src.var.amplitude;em.opt | Fractional variability in the G band |
| `qso_variability` | float |  | src.var | Quasar variability metric in the G band |
| `posangle_hostgalaxy_error` | double | deg | stat.error;pos.posAng | Error on the fitted position angle of the host galaxy |
| `redshift_qsoc_logprob` | double |  | src.redshift;stat.param | Log-probability of redshiftQsoc |
| `ellipticity_hostgalaxy_error` | double |  | stat.error;src.ellipticity | Error on the fitted ellipticity of the host galaxy |
| `angular_coverage_sm` | float |  | instr.tel;instr.fov | Angular coverage of SM transits used for the morphological analysis |
| `redshift_qsoc` | float |  | src.redshift | Redshift from QSOC |
| `classprob_dsc_combmod_galaxy` | float |  | stat.probability | Probability from DSC-Combmod of being a galaxy (data used: BP/RP spectrum, photometry, astrometry) |
| `redshift_qsoc_upper` | float |  | stat.value;src.redshift | Redshift upper confidence level from QSOC |
| `host_galaxy_detected` | boolean |  | stat.fit.param | Flag indicating whether a host galaxy has been detected |
| `vari_best_class_prob` | float |  | stat.probability | Probability from the variability classification result corresponding to the variability best class, when available |
| `structure_function_index` | float |  | src.var.index | Index of the first-order structure function in the G band |
| `intensity_hostgalaxy` | double | 'electron'.s**-1.pixel**-1 | phot.flux;em.opt | Fitted intensity of the host galaxy at the effective radius |
| `redshiftalt_qsoc` | float |  | src.redshift | Alternative redshift from QSOC |
| `l2_norm` | double |  | stat.fit.param | L2 norm for the fitted exponential + Sérsic profile |
| `gmag_qsoc` | float | mag | phys.magAbs;em.opt | The absolute G magnitude of the quasar |
| `n_transits_af` | int |  | meta.number | Number of AF transits used for the morphological analysis |
| `redshiftalt_qsoc_logprob` | double |  | src.redshift;stat.param | Log-probability of redshiftaltQsoc |
| `posangle_hostgalaxy` | double | deg | pos.posAng | Fitted position angle of the host galaxy |
| `redshift_qsoc_lower` | float |  | stat.value;src.redshift | Redshift lower confidence level from QSOC |
| `radius_hostgalaxy` | double | mas | src.morph.param | Fitted effective radius of the host galaxy |
| `vari_agn_membership_score` | double |  | stat.probability | Membership score (0=lowest,1=highest) of source to be of AGN type |
| `non_qso_variability` | float |  | src.var | Non-quasar variability metric in the G band |
| `redshiftalt_qsoc_prob` | double |  | src.redshift;stat.param | The probability that the alternative redshift stands within its confidence intervals |
| `ellipticity_hostgalaxy` | double |  | src.ellipticity | Fitted ellipticity of the host galaxy |
| `zscore_qsoc` | float |  | stat.value;src.redshift | Redshift zscore from QSOC |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `angular_coverage_af` | float |  | instr.tel;instr.fov | Angular coverage of AF transits used for the morphological analysis |
| `ccfratio_qsoc` | float |  | stat.value | Value of the cross-correlation function used to derive the redshift from QSOC, relative to its maximum value |
| `classprob_dsc_combmod_quasar` | float |  | stat.probability | Probability from DSC-Combmod of being a quasar (data used: BP/RP spectrum, photometry, astrometry) |
| `gaia_crf_source` | boolean |  | meta.code.status | Flag indicative of whether the source was used define the Gaia-CRF4 |
| `gmag_qsoc_lower` | float | mag | phys.magAbs;stat.param | The absolute G magnitude of the quasar lower confidence level |
| `host_galaxy_flag` | short |  | meta.code.qual | Flag indicative of processing or scientific quality for the morphological parameters fitting |
| `intensity_hostgalaxy_error` | double | 'electron'.s**-1.pixel**-1 | stat.error;phot.flux;em.opt | Error on the fitted intensity of the host galaxy at effective radius |
| `n_sersic_error` | float |  | stat.error | Error on the fitted Sérsic index |
| `n_transits_sm` | int |  | meta.number | Number of SM transits used for the morphological analysis |
| `radius_hostgalaxy_error` | double | mas | stat.error | Error on the fitted effective radius of the host galaxy |
| `redshiftalt_qsoc_lower` | float |  | src.redshift;stat.param | Alternative redshift lower confidence level from QSOC |
| `redshiftalt_qsoc_upper` | float |  | src.redshift;stat.param | Alternative redshift upper confidence level from QSOC |
| `redshift_qsoc_prob` | double |  | src.redshift;stat.param | The probability that the redshift stands within its confidence intervals |
| `source_id` | long |  | meta.id;meta.main | Unique source identifier (unique within a particular Data Release) |
| `structure_function_index_scatter` | double |  | stat.stdev | Standard deviation of the index of the structure function |

## gaiadr4.qso_morphology_input_list

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `catalogue_id` | short |  | meta.id.assoc | The unique identifier for the catalogue(s) used to select the sources in the morphological analysis |
| `source_id` | long |  | meta.id;meta.main | Unique source identifier (unique within a particular Data Release) |

## gaiadr4.resolved_pair_orbit

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `pmdec` | double | mas.yr**-1 | pos.pm;pos.eq.dec | Proper motion in Declination direction |
| `pmra_error` | float | mas.yr**-1 | stat.error;pos.pm;pos.eq.ra | Standard error of proper motion in Right Ascension direction |
| `pmdec_error` | float | mas.yr**-1 | stat.error;pos.pm;pos.eq.dec | Standard error of proper motion in Declination direction |
| `ra_error` | float | mas | stat.error;pos.eq.ra | Standard error of Right Ascension |
| `dec` | double | deg | pos.eq.dec;meta.main | Declination |
| `pmra` | double | mas.yr**-1 | pos.pm;pos.eq.ra | Proper motion in Right Ascension direction |
| `dec_error` | float | mas | stat.error;pos.eq.dec | Standard error of Declination |
| `rv_used_in_astrometry` | float | km.s**-1 | spect.dopplerVeloc.opt;em.opt.I | Assumed radial velocity of the source used in the astrometric solution |
| `ra` | double | deg | pos.eq.ra;meta.main | Right Ascension |
| `parallax_bias_secondary_error` | float | mas | stat.error.sys;pos.parallax.trig | Standard error of the parallax bias correction of the secondary |
| `pseudocolour_secondary` | float | um**-1 | em.wavenumber | Astrometrically estimated pseudocolour of the secondary |
| `parallax_error` | float | mas | stat.error;pos.parallax.trig | Standard error of parallax |
| `eccentricity_upper` | float |  | stat.error;src.orbital.eccentricity | Upper confidence level (84th percentile) of the eccentricity |
| `period_upper` | float | d | stat.error;time.period | Upper confidence level (84th percentile) of the period |
| `inclination` | double | deg | src.orbital.inclination | Orbital inclination |
| `period_lower` | float | d | stat.error;time.period | Lower confidence level (16th percentile) of the period |
| `eccentricity_lower` | float |  | stat.error;src.orbital.eccentricity | Lower confidence level (16th percentile) of the eccentricity |
| `mass_ratio_error` | float |  | stat.error | Standard error of Mass ratio |
| `parallax_bias_secondary` | double | mas | stat.error.sys;pos.parallax.trig | Parallax bias correction of the secondary |
| `masses_correlation` | float |  | stat.correlation;phys.mass | Correlation between primary and secondary masses |
| `pos_ascending_node` | double | deg | pos.posAng;src.orbital.node | Position angle of the ascending node |
| `parallax_bias_primary` | double | mas | stat.error.sys;pos.parallax.trig | Parallax bias correction of the primary |
| `gof` | float |  | stat.fit.goodness | goodness of fit in the Hipparcos sense |
| `mass_primary_lower` | float | solMass | phys.mass;stat.value | Lower confidence level (16th percentile) of the primary mass |
| `semi_major_axis_upper` | float | mas | stat.error;phys.angSize.smajAxis | Upper confidence level (84th percentile) of the semi-major axis |
| `phot_g_mag_primary_origin` | char |  | meta.record | Origin of the G-band magnitude of the primary |
| `phot_g_mag_secondary_origin` | char |  | meta.record | Origin of the G-band magnitude of the secondary |
| `mass_secondary_upper` | float | solMass | phys.mass;stat.value | Upper confidence level (84th percentile) of the secondary mass |
| `mass_primary_upper` | float | solMass | phys.mass;stat.value | Upper confidence level (84th percentile) of the primary mass |
| `pseudocolour_primary_error` | float | um**-1 | stat.error;em.wavenumber | Standard error of the pseudocolour of the primary |
| `semi_major_axis` | double | mas | src.orbital;phys.angSize.smajAxis | semi-major axis of the relative orbit |
| `pos_ascending_node_error` | float | deg | stat.error;src.orbital.node | Standard error of the ascending node |
| `phot_g_mag_secondary_error` | float | mag | stat.error;phot.mag;em.opt | Standard error of the G-band magintude of the secondary |
| `astrometric_jitter_secondary_error` | float | mas | stat.fit.param | Astrometric jitter standard error of the secondary |
| `arg_periastron` | double | deg | src.orbital.periastron | Argument of periastron |
| `pseudocolour_secondary_error` | float | um**-1 | stat.error;em.wavenumber | Standard error of the pseudocolour of the secondary |
| `t_periastron` | double | d | time.epoch | Periastron epoch |
| `period` | double | d | time.period | Orbital Period |
| `phot_g_mag_primary_error` | float | mag | stat.error;phot.mag;em.opt | Standard error of the G-band magintude of the primary |
| `astrometric_jitter_primary` | float | mas | stat.fit.param | Astrometric jitter term of the primary |
| `arg_periastron_error` | float | deg | stat.error;src.orbital.periastron | Standard error of Argument of periastron |
| `inclination_error` | float | deg | stat.error;src.orbital.inclination | Standard error of Orbital inclination |
| `astrometric_jitter_secondary` | float | mas | stat.fit.param | Astrometric jitter term of the secondary |
| `t_periastron_error` | float | d | stat.error;time.epoch | Standard error of Periastron epoch |
| `pseudocolour_primary` | float | um**-1 | em.wavenumber | Astrometrically estimated pseudocolour of the primary |
| `eccentricity` | double |  | src.orbital.eccentricity | eccentricity |
| `astrometric_jitter_primary_error` | float | mas | stat.fit.param | Astrometric jitter standard error of the primary |
| `mass_secondary_lower` | float | solMass | phys.mass;stat.value | Lower confidence level (16th percentile) of the secondary mass |
| `semi_major_axis_lower` | float | mas | stat.error;phys.angSize.smajAxis | Lower confidence level (16th percentile) of the semi-major axis |
| `flag` | char |  | meta.record | Flag on the orbit quality |
| `mass_primary` | float | solMass | phys.mass | Primary mass |
| `mass_ratio` | double |  | phys.mass;arith.ratio | Mass ratio |
| `mass_secondary` | float | solMass | phys.mass | Secondary mass |
| `parallax` | double | mas | pos.parallax.trig | Parallax |
| `phot_g_mag_primary` | float | mag | phot.mag;em.opt | G-band magnitude of the primary |
| `phot_g_mag_secondary` | float | mag | phot.mag;em.opt | G-band magnitude of the secondary |
| `source_id` | long |  | meta.id;meta.main | Source Identifier for the primary source |
| `source_id_secondary` | long |  | meta.id | Source Identifier for the secondary source |

## gaiadr4.rv_combined_orbital_solutions

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `dev_dec` | float | mas | pos.eq.dec | Declination deviation |
| `parallax` | float | mas | pos.parallax.trig | Parallax |
| `t_periastron2_error_p` | float | d | stat.error;time.epoch | Upper error of periastron epoch of second companion |
| `argument_periastron2_error_m` | float | rad | stat.error;src.orbital.periastron | Lower error of argument of periastron of second companion |
| `eccentricity1` | double |  | src.orbital.eccentricity | eccentricity of first companion |
| `t_periastron2` | double | d | time.epoch | Periastron epoch of second companion |
| `pmdec_error_m` | float | mas.yr**-1 | stat.error;pos.pm;pos.eq.dec | Lower error of proper motion in Declination direction |
| `t_periastron1_error_p` | float | d | stat.error;time.epoch | Upper error of periastron epoch of first companion |
| `eccentricity2` | double |  | src.orbital.eccentricity | eccentricity of second companion |
| `inclination1` | double | rad | src.orbital.inclination | Inclination of first companion |
| `semi_major_axis2_error_m` | float | mas | stat.error;phys.angSize.smajAxis | Lower error of astrometric semi-major axis of second companion |
| `inclination2_error_m` | float | rad | stat.error;src.orbital.inclination | Lower error of inclination of second companion |
| `semi_major_axis1` | double | mas | phys.angSize.smajAxis | Astrometric semi-major axis of first companion |
| `inclination1_error_p` | float | rad | stat.error;src.orbital.inclination | Upper error of inclination of first companion |
| `longitude_node1_error_p` | float | rad | stat.error;src.orbital.node | Upper error of longitude of ascending node of first companion |
| `source_name` | char |  | meta.id | Common name of primary star |
| `longitude_node2_error_m` | float | rad | stat.error;src.orbital.node | Lower error of longitude of ascending node of second companion |
| `dev_ra_error_m` | float | mas | stat.error;pos.eq.ra | Lower error of Right Ascension deviation |
| `dev_ra` | float | mas | pos.eq.ra | Right Ascension deviation |
| `eccentricity2_error_p` | float |  | stat.error;src.orbital.eccentricity | Upper error of eccentricity of second companion |
| `eccentricity1_error_p` | float |  | stat.error;src.orbital.eccentricity | Upper error of eccentricity of first companion |
| `semi_major_axis2` | double | mas | src.orbital;phys.angSize.smajAxis | Astrometric semi-major axis of second companion |
| `parallax_error_m` | float | mas | stat.error;pos.parallax.trig | Lower error of parallax |
| `longitude_node1` | double | rad | src.orbital.node | Longitude of ascending node of first companion |
| `parallax_error_p` | float | mas | stat.error;pos.parallax.trig | Upper error of parallax |
| `argument_periastron2` | double | rad | src.orbital.periastron | Argument of periastron of second companion |
| `pmra` | double | mas.yr**-1 | pos.pm;pos.eq.ra | Proper motion in Right Ascension direction |
| `argument_periastron1_error_m` | float | rad | stat.error;src.orbital.periastron | Lower error of argument of periastron of first companion |
| `period2_error_m` | float | d | stat.error;time.period | Lower error of orbital period of second companion |
| `source_id` | long |  | meta.id;meta.main | Source identifier |
| `dev_dec_error_m` | float | mas | stat.error;pos.eq.dec | Lower error of Declination deviation |
| `pmdec` | double | mas.yr**-1 | pos.pm;pos.eq.dec | Proper motion in Declination direction |
| `t_periastron1` | double | d | time.epoch | Periastron epoch of first companion |
| `period1_error_m` | float | d | stat.error;time.period | Lower error of orbital period of first companion |
| `longitude_node1_error_m` | float | rad | stat.error;src.orbital.node | Lower error of longitude of ascending node of first companion |
| `pmra_error_m` | float | mas.yr**-1 | stat.error;pos.pm;pos.eq.ra | Lower error of proper motion in Right Ascension direction |
| `argument_periastron1` | double | rad | src.orbital.periastron | Argument of periastron of first companion |
| `argument_periastron1_error_p` | float | rad | stat.error;src.orbital.periastron | Upper error of argument of periastron of first companion |
| `argument_periastron2_error_p` | float | rad | stat.error;src.orbital.periastron | Upper error of argument of periastron of second companion |
| `dev_dec_error_p` | float | mas | stat.error;pos.eq.dec | Upper error of Declination deviation |
| `dev_ra_error_p` | float | mas | stat.error;pos.eq.ra | Upper error of Right Ascension deviation |
| `eccentricity1_error_m` | float |  | stat.error;src.orbital.eccentricity | Lower error of eccentricity of first companion |
| `eccentricity2_error_m` | float |  | stat.error;src.orbital.eccentricity | Lower error of eccentricity of second companion |
| `inclination1_error_m` | float | rad | stat.error;src.orbital.inclination | Lower error of inclination of first companion |
| `inclination2` | double | rad | src.orbital.inclination | Inclination of second companion |
| `inclination2_error_p` | float | rad | stat.error;src.orbital.inclination | Upper error of inclination of second companion |
| `longitude_node2` | double | rad | src.orbital.node | Longitude of ascending node of second companion |
| `longitude_node2_error_p` | float | rad | stat.error;src.orbital.node | Upper error of longitude of ascending node of second companion |
| `period1` | double | d | time.period | Orbital period of first companion |
| `period1_error_p` | float | d | stat.error;time.period | Upper error of orbital period of first companion |
| `period2` | double | d | time.period | Orbital period of second companion |
| `period2_error_p` | float | d | stat.error;time.period | Upper error of orbital period of second companion |
| `pmdec_error_p` | float | mas.yr**-1 | stat.error;pos.pm;pos.eq.dec | Upper error of proper motion in Declination direction |
| `pmra_error_p` | float | mas.yr**-1 | stat.error;pos.pm;pos.eq.ra | Upper error of proper motion in Right Ascension direction |
| `semi_major_axis1_error_m` | float | mas | stat.error;phys.angSize.smajAxis | Lower error of astrometric semi-major axis of first companion |
| `semi_major_axis1_error_p` | float | mas | stat.error;phys.angSize.smajAxis | Upper error of astrometric semi-major axis of first companion |
| `semi_major_axis2_error_p` | float | mas | stat.error;phys.angSize.smajAxis | Upper error of astrometric semi-major axis of second companion |
| `t_periastron1_error_m` | float | d | stat.error;time.epoch | Lower error of periastron epoch of first companion |
| `t_periastron2_error_m` | float | d | stat.error;time.epoch | Lower error of periastron epoch of second companion |

## gaiadr4.rv_constrained_multiple_systems

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `arg_per_rv2` | double | rad | src.orbital.periastron | RV argument of periastron of second companion |
| `arg_per_rv3_error_p` | float | rad | stat.error;src.orbital.periastron | Upper error of RV argument of periastron of third companion |
| `eccentricity2_error_m` | float |  | stat.error;src.orbital.eccentricity | Lower error of eccentricity of second companion |
| `p_rv4_error_m` | float | d | stat.error;time.period | Lower error of RV orbital period of fourth companion |
| `m_plan_rv_prov3` | char |  | meta | RV mass provenance: mass or mass*sin(i) of third companion |
| `accel_ra_error_m` | float | mas.yr**-2 | stat.error;phys.acceleration | Lower error of acceleration in RA |
| `param_ads_codes1` | char |  | meta.bib | RV parameter reference ADS code of first companion |
| `argument_periastron2` | double | rad | src.orbital.periastron | Argument of periastron of second companion |
| `b_thiele_innes1_error_p` | float | mas | stat.error;src.orbital | Upper error of Thiele-Innes element B of first companion |
| `arg_per_rv4` | double | rad | src.orbital.periastron | RV argument of periastron of fourth companion |
| `pmra_error_p` | float | mas.yr**-1 | stat.error;pos.pm;pos.eq.ra | Upper error of proper motion in Right Ascension direction |
| `m2_lower` | float | jupiterMass | phys.mass;stat.value | Mass of first companion assuming zero flux |
| `e_rv2_error_p` | float |  | stat.error;src.orbital.eccentricity | Upper error of RV eccentricity of second companion |
| `accel_ra` | float | mas.yr**-2 | phys.acceleration | Acceleration in RA |
| `inclination2_error_m` | float | rad | stat.error;src.orbital.inclination | Lower error of inclination of second companion |
| `g_thiele_innes1_error_p` | float | mas | stat.error;src.orbital | Upper error of Thiele-Innes element G of first companion |
| `g_thiele_innes2_error_p` | float | mas | stat.error;src.orbital | Upper error of Thiele-Innes element G of second companion |
| `p_rv2_error_m` | float | d | stat.error;time.period | Lower error of RV orbital period of second companion |
| `g_thiele_innes2_error_m` | float | mas | stat.error;src.orbital | Lower error of Thiele-Innes element G of second companion |
| `k_rv2_error_m` | float | m.s**-1 | stat.error;phys.veloc | Lower error of RV semi-amplitude of second companion |
| `k_rv2` | double | m.s**-1 | phys.veloc | RV semi-amplitude of second companion |
| `e_rv3_error_p` | float |  | stat.error;src.orbital.eccentricity | Upper error of RV eccentricity of third companion |
| `eccentricity1` | double |  | src.orbital.eccentricity | eccentricity of first companion |
| `source_id` | long |  | meta.id;meta.main | Source identifier |
| `longitude_node1` | double | rad | src.orbital.node | Longitude of ascending node of first companion |
| `dev_dec_error_p` | float | mas | stat.error;pos.eq.dec | Upper error of Declination deviation |
| `e_rv4_error_m` | float |  | stat.error;src.orbital.eccentricity | Lower error of RV eccentricity of fourth companion |
| `period2_error_m` | float | d | stat.error;time.period | Lower error of orbital period of second companion |
| `astrometric_jitter_error_m` | float | mas | stat.fit.param | Lower error of astrometric jitter |
| `m_plan_rv1` | double | jupiterMass | phys.mass | RV mass of first companion |
| `longitude_node2_error_p` | float | rad | stat.error;src.orbital.node | Upper error of longitude of ascending node of second companion |
| `t0_rv1` | double | d | time.epoch | RV epoch of periastron of first companion |
| `m_plan_rv2` | double | jupiterMass | phys.mass | RV mass of second companion |
| `k_rv2_error_p` | float | m.s**-1 | stat.error;phys.veloc | Upper error of RV semi-amplitude of second companion |
| `param_ids3` | char |  | meta.id | Letter identifier of the third companion |
| `e_rv2_error_m` | float |  | stat.error;src.orbital.eccentricity | Lower error of RV eccentricity of second companion |
| `parallax_error_m` | float | mas | stat.error;pos.parallax.trig | Lower error of parallax |
| `p_rv2_error_p` | float | d | stat.error;time.period | Upper error of RV orbital period of second companion |
| `astrometric_jitter` | double | mas | stat.fit.param | Astrometric jitter |
| `t0_rv3` | double | d | time.epoch | RV epoch of periastron of third companion |
| `semi_major_axis1_error_m` | float | mas | stat.error;phys.angSize.smajAxis | Lower error of astrometric semi-major axis of first companion |
| `semi_major_axis2_error_m` | float | mas | stat.error;phys.angSize.smajAxis | Lower error of astrometric semi-major axis of second companion |
| `arg_per_rv1_error_m` | float | rad | stat.error;src.orbital.periastron | Lower error of RV argument of periastron of first companion |
| `param_ids2` | char |  | meta.id | Letter identifier of the second companion |
| `dev_ra` | float | mas | pos.eq.ra | Right Ascension deviation |
| `deriv_accel_ra` | float | mas.yr**-3 | phys.acceleration | Acceleration time derivative in RA |
| `t_periastron1_error_m` | float | d | stat.error;time.epoch | Lower error of periastron epoch of first companion |
| `e_rv2` | double |  | src.orbital.eccentricity | RV eccentricity of second companion |
| `a_thiele_innes2` | double | mas | phys.angSize | Thiele-Innes element A of second companion |
| `f_thiele_innes1_error_p` | float | mas | stat.error;src.orbital | Upper error of Thiele-Innes element F of first companion |
| `param_ads_codes2` | char |  | meta.bib | Planetary parameter reference ADS code of second companion |
| `k_rv4_error_p` | float | m.s**-1 | stat.error;phys.veloc | Upper error of RV semi-amplitude of fourth companion |
| `k_rv3_error_m` | float | m.s**-1 | stat.error;phys.veloc | Lower error of RV semi-amplitude of third companion |
| `a0_rv4` | double | mas | phys.angSize.smajAxis | Astrometric semi-major axis derived from RV parameters of fourth companion |
| `m_plan_rv_prov2` | char |  | meta | RV mass provenance: mass or Mass*sin(i) of second companion |
| `astrometric_jitter_error_p` | float | mas | stat.fit.param | Upper error of astrometric jitter |
| `parallax` | float | mas | pos.parallax.trig | Parallax |
| `a_thiele_innes1_error_m` | float | mas | stat.error;src.orbital | Lower error of Thiele-Innes element A of first companion |
| `semi_major_axis1` | double | mas | phys.angSize.smajAxis | Astrometric semi-major axis of first companion |
| `f_thiele_innes2` | double | mas | phys.angSize | Thiele-Innes element F of second companion |
| `a_thiele_innes2_error_m` | float | mas | stat.error;src.orbital | Lower error of Thiele-Innes element A of second companion |
| `e_rv3` | double |  | src.orbital.eccentricity | RV eccentricity of third companion |
| `param_ids1` | char |  | meta.id | Letter identifier of the first companion |
| `argument_periastron1_error_p` | float | rad | stat.error;src.orbital.periastron | Upper error of argument of periastron of first companion |
| `inclination2_error_p` | float | rad | stat.error;src.orbital.inclination | Upper error of inclination of second companion |
| `t0_rv1_error_p` | float | d | stat.error;time.epoch | Upper error of RV epoch of periastron of first companion |
| `t0_rv2_error_m` | float | d | stat.error;time.epoch | Lower error of RV epoch of periastron of second companion |
| `dev_ra_error_p` | float | mas | stat.error;pos.eq.ra | Upper error of Right Ascension deviation |
| `t_periastron2` | double | d | time.epoch | Periastron epoch of second companion |
| `accel_dec_error_p` | float | mas.yr**-2 | stat.error;phys.acceleration | Upper error of acceleration in Dec |
| `dev_dec` | float | mas | pos.eq.dec | Declination deviation |
| `k_rv4` | double | m.s**-1 | phys.veloc | RV semi-amplitude of fourth companion |
| `e_rv4` | double |  | src.orbital.eccentricity | RV eccentricity of fourth companion |
| `e_rv4_error_p` | float |  | stat.error;src.orbital.eccentricity | Upper error of RV eccentricity of fourth companion |
| `b_thiele_innes2_error_m` | float | mas | stat.error;src.orbital | Lower error of Thiele-Innes element B of second companion |
| `p_rv2` | double | d | time.period | RV orbital period of second companion |
| `longitude_node2` | double | rad | src.orbital.node | Longitude of ascending node of second companion |
| `m_plan_rv3` | double | jupiterMass | phys.mass | RV mass of third companion |
| `t0_rv4` | double | d | time.epoch | RV epoch of periastron of fourth companion |
| `p_rv3_error_p` | float | d | stat.error;time.period | Upper error of RV orbital period of third companion |
| `deriv_accel_ra_error_m` | float | mas.yr**-3 | stat.error;phys.acceleration | Lower error of acceleration time derivative in RA |
| `m_star_rv` | double | solMass | phys.mass | RV primary mass |
| `f_thiele_innes1` | double | mas | phys.angSize | Thiele-Innes element F of first companion |
| `period2` | double | d | time.period | Orbital period of second companion |
| `semi_major_axis2` | double | mas | src.orbital;phys.angSize.smajAxis | Astrometric semi-major axis of second companion |
| `solution_type` | char |  | meta.note | NSS model adopted |
| `b_thiele_innes1` | double | mas | phys.angSize | Thiele-Innes element B of first companion |
| `g_thiele_innes1` | double | mas | phys.angSize | Thiele-Innes element G of first companion |
| `period1_error_p` | float | d | stat.error;time.period | Upper error of orbital period of first companion |
| `arg_per_rv4_error_m` | float | rad | stat.error;src.orbital.periastron | Lower error of RV argument of periastron of fourth companion |
| `p_rv1_error_m` | float | d | stat.error;time.period | Lower error of RV orbital period of first companion |
| `t_periastron2_error_m` | float | d | stat.error;time.epoch | Lower error of periastron epoch of second companion |
| `accel_dec` | float | mas.yr**-2 | phys.acceleration | Acceleration in Dec |
| `t0_rv4_error_m` | float | d | stat.error;time.epoch | Lower error of RV epoch of periastron of fourth companion |
| `b_thiele_innes1_error_m` | float | mas | stat.error;src.orbital | Lower error of Thiele-Innes element B of first companion |
| `m1` | float | solMass | phys.mass | Primary mass |
| `source_name` | char |  | meta.id | Common name of primary star |
| `eccentricity1_error_p` | float |  | stat.error;src.orbital.eccentricity | Upper error of eccentricity of first companion |
| `pmdec_error_m` | float | mas.yr**-1 | stat.error;pos.pm;pos.eq.dec | Lower error of proper motion in Declination direction |
| `arg_per_rv2_error_m` | float | rad | stat.error;src.orbital.periastron | Lower error of RV argument of periastron of second companion |
| `a0_rv1` | double | mas | phys.angSize.smajAxis | Astrometric semi-major axis derived from RV parameters of first companion |
| `arg_per_rv3` | double | rad | src.orbital.periastron | RV argument of periastron of third companion |
| `k_rv1` | double | m.s**-1 | phys.veloc | RV semi-amplitude of first companion |
| `dev_dec_error_m` | float | mas | stat.error;pos.eq.dec | Lower error of Declination deviation |
| `t0_rv3_error_m` | float | d | stat.error;time.epoch | Lower error of RV epoch of periastron of third companion |
| `argument_periastron1` | double | rad | src.orbital.periastron | Argument of periastron of first companion |
| `m_plan_rv_prov4` | char |  | meta | RV mass provenance: mass or mass*sin(i) of fourth companion |
| `deriv_accel_dec_error_m` | float | mas.yr**-3 | stat.error;phys.acceleration | Lower error of acceleration time derivative in Dec |
| `inclination1_error_m` | float | rad | stat.error;src.orbital.inclination | Lower error of inclination of first companion |
| `period1` | double | d | time.period | Orbital period of first companion |
| `g_thiele_innes1_error_m` | float | mas | stat.error;src.orbital | Lower error of Thiele-Innes element G of first companion |
| `pmdec` | double | mas.yr**-1 | pos.pm;pos.eq.dec | Proper motion in Declination direction |
| `pmra` | double | mas.yr**-1 | pos.pm;pos.eq.ra | Proper motion in Right Ascension direction |
| `combination_method` | char |  | meta.code | Combination of NSS solutions used |
| `a0_rv2` | double | mas | phys.angSize.smajAxis | Astrometric semi-major axis derived from RV parameters of second companion |
| `a0_rv3` | double | mas | phys.angSize.smajAxis | Astrometric semi-major axis derived from RV parameters of third companion |
| `accel_dec_error_m` | float | mas.yr**-2 | stat.error;phys.acceleration | Lower error of acceleration in Dec |
| `accel_ra_error_p` | float | mas.yr**-2 | stat.error;phys.acceleration | Upper error of acceleration in RA |
| `arg_per_rv1` | double | rad | src.orbital.periastron | RV argument of periastron of first companion |
| `arg_per_rv1_error_p` | float | rad | stat.error;src.orbital.periastron | Upper error of RV argument of periastron of first companion |
| `arg_per_rv2_error_p` | float | rad | stat.error;src.orbital.periastron | Upper error of RV argument of periastron of second companion |
| `arg_per_rv3_error_m` | float | rad | stat.error;src.orbital.periastron | Lower error of RV argument of periastron of third companion |
| `arg_per_rv4_error_p` | float | rad | stat.error;src.orbital.periastron | Upper error of RV argument of periastron of fourth companion |
| `argument_periastron1_error_m` | float | rad | stat.error;src.orbital.periastron | Lower error of argument of periastron of first companion |
| `argument_periastron2_error_m` | float | rad | stat.error;src.orbital.periastron | Lower error of argument of periastron of second companion |
| `argument_periastron2_error_p` | float | rad | stat.error;src.orbital.periastron | Upper error of argument of periastron of second companion |
| `a_thiele_innes1` | double | mas | phys.angSize | Thiele-Innes element A of first companion |
| `a_thiele_innes1_error_p` | float | mas | stat.error;src.orbital | Upper error of Thiele-Innes element A of first companion |
| `a_thiele_innes2_error_p` | float | mas | stat.error;src.orbital | Upper error of Thiele-Innes element A of second companion |
| `b_thiele_innes2` | double | mas | phys.angSize | Thiele-Innes element B of second companion |
| `b_thiele_innes2_error_p` | float | mas | stat.error;src.orbital | Upper error of Thiele-Innes element B of second companion |
| `deriv_accel_dec` | float | mas.yr**-3 | phys.acceleration | Acceleration time derivative in Dec |
| `deriv_accel_dec_error_p` | float | mas.yr**-3 | stat.error;phys.acceleration | Upper error of acceleration time derivative in Dec |
| `deriv_accel_ra_error_p` | float | mas.yr**-3 | stat.error;phys.acceleration | Upper error of acceleration time derivative in RA |
| `dev_ra_error_m` | float | mas | stat.error;pos.eq.ra | Lower error of Right Ascension deviation |
| `eccentricity1_error_m` | float |  | stat.error;src.orbital.eccentricity | Lower error of eccentricity of first companion |
| `eccentricity2` | double |  | src.orbital.eccentricity | eccentricity of second companion |
| `eccentricity2_error_p` | float |  | stat.error;src.orbital.eccentricity | Upper error of eccentricity of second companion |
| `e_rv1` | double |  | src.orbital.eccentricity | RV eccentricity of first companion |
| `e_rv1_error_m` | float |  | stat.error;src.orbital.eccentricity | Lower error of RV eccentricity of first companion |
| `e_rv1_error_p` | float |  | stat.error;src.orbital.eccentricity | Upper error of RV eccentricity of first companion |
| `e_rv3_error_m` | float |  | stat.error;src.orbital.eccentricity | Lower error of RV eccentricity of third companion |
| `fit_bic` | float |  | stat.fit | Bayesian information criterion (BIC) of the solution |
| `f_thiele_innes1_error_m` | float | mas | stat.error;src.orbital | Lower error of Thiele-Innes element F of first companion |
| `f_thiele_innes2_error_m` | float | mas | stat.error;src.orbital | Lower error of Thiele-Innes element F of second companion |
| `f_thiele_innes2_error_p` | float | mas | stat.error;src.orbital | Upper error of Thiele-Innes element F of second companion |
| `g_thiele_innes2` | double | mas | phys.angSize | Thiele-Innes element G of second companion |
| `inclination1` | double | rad | src.orbital.inclination | Inclination of first companion |
| `inclination1_error_p` | float | rad | stat.error;src.orbital.inclination | Upper error of inclination of first companion |
| `inclination2` | double | rad | src.orbital.inclination | Inclination of second companion |
| `k_rv1_error_m` | float | m.s**-1 | stat.error;phys.veloc | Lower error of RV semi-amplitude of first companion |
| `k_rv1_error_p` | float | m.s**-1 | stat.error;phys.veloc | Upper error of RV semi-amplitude of first companion |
| `k_rv3` | double | m.s**-1 | phys.veloc | RV semi-amplitude of third companion |
| `k_rv3_error_p` | float | m.s**-1 | stat.error;phys.veloc | Upper error of RV semi-amplitude of third companion |
| `k_rv4_error_m` | float | m.s**-1 | stat.error;phys.veloc | Lower error of RV semi-amplitude of fourth companion |
| `longitude_node1_error_m` | float | rad | stat.error;src.orbital.node | Lower error of longitude of ascending node of first companion |
| `longitude_node1_error_p` | float | rad | stat.error;src.orbital.node | Upper error of longitude of ascending node of first companion |
| `longitude_node2_error_m` | float | rad | stat.error;src.orbital.node | Lower error of longitude of ascending node of second companion |
| `m3_lower` | float | jupiterMass | phys.mass;stat.value | Mass of first companion assuming zero flux |
| `m_plan_rv4` | double | jupiterMass | phys.mass | RV mass of fourth companion |
| `m_plan_rv_prov1` | char |  | meta | RV mass provenance: mass or mass*sin(i) of first companion |
| `n_plan` | int |  | meta.number | Number of long-period giant planets orbiting the primary star |
| `parallax_error_p` | float | mas | stat.error;pos.parallax.trig | Upper error of parallax |
| `param_ads_codes3` | char |  | meta.bib | Planetary parameter reference ADS code of third companion |
| `param_ads_codes4` | char |  | meta.bib | Planetary parameter reference ADS code of fourth companion |
| `param_ids4` | char |  | meta.id | Letter identifier of the fourth planet |
| `period1_error_m` | float | d | stat.error;time.period | Lower error of orbital period of first companion |
| `period2_error_p` | float | d | stat.error;time.period | Upper error of orbital period of second companion |
| `pmdec_error_p` | float | mas.yr**-1 | stat.error;pos.pm;pos.eq.dec | Upper error of proper motion in Declination direction |
| `pmra_error_m` | float | mas.yr**-1 | stat.error;pos.pm;pos.eq.ra | Lower error of proper motion in Right Ascension direction |
| `p_rv1` | double | d | time.period | RV orbital period of first companion |
| `p_rv1_error_p` | float | d | stat.error;time.period | Upper error of RV orbital period of first companion |
| `p_rv3` | double | d | time.period | RV orbital period of third companion |
| `p_rv3_error_m` | float | d | stat.error;time.period | Lower error of RV orbital period of third companion |
| `p_rv4` | double | d | time.period | RV orbital period of fourth companion |
| `p_rv4_error_p` | float | d | stat.error;time.period | Upper error of RV orbital period of fourth companion |
| `semi_major_axis1_error_p` | float | mas | stat.error;phys.angSize.smajAxis | Upper error of astrometric semi-major axis of first companion |
| `semi_major_axis2_error_p` | float | mas | stat.error;phys.angSize.smajAxis | Upper error of astrometric semi-major axis of second companion |
| `t0_rv1_error_m` | float | d | stat.error;time.epoch | Lower error of RV epoch of periastron of first companion |
| `t0_rv2` | double | d | time.epoch | RV epoch of periastron of second companion |
| `t0_rv2_error_p` | float | d | stat.error;time.epoch | Upper error of RV epoch of periastron of second companion |
| `t0_rv3_error_p` | float | d | stat.error;time.epoch | Upper error of RV epoch of periastron of third companion |
| `t0_rv4_error_p` | float | d | stat.error;time.epoch | Upper error of RV epoch of periastron of fourth companion |
| `t_periastron1` | double | d | time.epoch | Periastron epoch of first companion |
| `t_periastron1_error_p` | float | d | stat.error;time.epoch | Upper error of periastron epoch of first companion |
| `t_periastron2_error_p` | float | d | stat.error;time.epoch | Upper error of periastron epoch of second companion |

## gaiadr4.rv_constrained_single_systems

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `p_rv` | double | d | time.period | RV orbital period |
| `m1` | float | solMass | phys.mass | Primary mass |
| `a0_rv` | double | mas | phys.angSize.smajAxis | Astrometric semi-major axis derived from RV parameters |
| `a_thiele_innes` | double | mas | phys.angSize | Thiele-Innes element A |
| `parallax_error_m` | float | mas | stat.error;pos.parallax.trig | Lower error of parallax |
| `combination_method` | char |  | meta.code | Combination of NSS solutions used |
| `a_thiele_innes_error_p` | float | mas | stat.error;src.orbital | Upper error of Thiele-Innes element A |
| `semi_major_axis_error_m` | float | mas | stat.error;phys.angSize.smajAxis | Lower error of astrometric semi-major axis |
| `arg_per_rv_error_p` | float | rad | stat.error;src.orbital.periastron | Upper error of RV argument of periastron |
| `dev_ra` | float | mas | pos.eq.ra | Right Ascension deviation |
| `deriv_accel_ra` | float | mas.yr**-3 | phys.acceleration | Acceleration time derivative in RA |
| `t_periastron_error_p` | float | d | stat.error;time.epoch | Upper error of periastron epoch |
| `parallax_error_p` | float | mas | stat.error;pos.parallax.trig | Upper error of parallax |
| `astrometric_jitter` | double | mas | stat.fit.param | Astrometric jitter |
| `f_thiele_innes_error_p` | float | mas | stat.error;src.orbital | Upper error of Thiele-Innes element F |
| `t_periastron_error_m` | float | d | stat.error;time.epoch | Lower error of periastron epoch |
| `a_thiele_innes_error_m` | float | mas | stat.error;src.orbital | Lower error of Thiele-Innes element A |
| `parallax` | float | mas | pos.parallax.trig | Parallax |
| `semi_major_axis` | double | mas | src.orbital;phys.angSize.smajAxis | Astrometric semi-major axis |
| `arg_per_rv` | double | rad | src.orbital.periastron | RV argument of periastron |
| `astrometric_jitter_error_m` | float | mas | stat.fit.param | Lower error of astrometric jitter |
| `eccentricity_error_m` | float |  | stat.error;src.orbital.eccentricity | Lower error of eccentricity |
| `source_name` | char |  | meta.id | Common name of primary star |
| `n_plan` | int |  | meta.number | Number of long-period giant planets orbiting the primary star |
| `pmra_error_m` | float | mas.yr**-1 | stat.error;pos.pm;pos.eq.ra | Lower error of proper motion in Right Ascension direction |
| `accel_ra_error_m` | float | mas.yr**-2 | stat.error;phys.acceleration | Lower error of acceleration in RA |
| `e_rv_error_p` | float |  | stat.error;src.orbital.eccentricity | Upper error of RV eccentricity |
| `accel_ra_error_p` | float | mas.yr**-2 | stat.error;phys.acceleration | Upper error of acceleration in RA |
| `arg_per_rv_error_m` | float | rad | stat.error;src.orbital.periastron | Lower error of RV argument of periastron |
| `t0_rv_error_m` | float | d | stat.error;time.epoch | Lower error of RV epoch of periastron |
| `deriv_accel_dec` | float | mas.yr**-3 | phys.acceleration | Acceleration time derivative in Dec |
| `b_thiele_innes_error_p` | float | mas | stat.error;src.orbital | Upper error of Thiele-Innes element B |
| `param_ads_codes` | char |  | meta.bib | Planetary parameter reference ADS code |
| `accel_ra` | float | mas.yr**-2 | phys.acceleration | Acceleration in RA |
| `pmra_error_p` | float | mas.yr**-1 | stat.error;pos.pm;pos.eq.ra | Upper error of proper motion in Right Ascension direction |
| `k_rv` | double | m.s**-1 | phys.veloc | RV semi-amplitude |
| `g_thiele_innes_error_p` | float | mas | stat.error;src.orbital | Upper error of Thiele-Innes element G |
| `k_rv_error_p` | float | m.s**-1 | stat.error;phys.veloc | Upper error of RV semi-amplitude |
| `longitude_node_error_m` | float | rad | stat.error;src.orbital.node | Lower error of longitude of ascending node |
| `source_id` | long |  | meta.id;meta.main | Source identifier |
| `longitude_node` | double | rad | src.orbital.node | Longitude of ascending node |
| `eccentricity` | double |  | src.orbital.eccentricity | eccentricity |
| `dev_dec_error_p` | float | mas | stat.error;pos.eq.dec | Upper error of Declination deviation |
| `m_star_rv` | double | solMass | phys.mass | RV primary mass |
| `p_rv_error_p` | float | d | stat.error;time.period | Upper error of RV orbital period |
| `pmdec_error_p` | float | mas.yr**-1 | stat.error;pos.pm;pos.eq.dec | Upper error of proper motion in Declination direction |
| `astrometric_jitter_error_p` | float | mas | stat.fit.param | Upper error of astrometric jitter |
| `period_error_p` | float | d | stat.error;time.period | Upper error of orbital period |
| `t0_rv_error_p` | float | d | stat.error;time.epoch | Upper error of RV epoch of periastron |
| `period_error_m` | float | d | stat.error;time.period | Lower error of orbital period |
| `accel_dec` | float | mas.yr**-2 | phys.acceleration | Acceleration in Dec |
| `b_thiele_innes_error_m` | float | mas | stat.error;src.orbital | Lower error of Thiele-Innes element B |
| `f_thiele_innes_error_m` | float | mas | stat.error;src.orbital | Lower error of Thiele-Innes element F |
| `param_ids` | char |  | meta.id | Letter identifier of the planet |
| `pmdec_error_m` | float | mas.yr**-1 | stat.error;pos.pm;pos.eq.dec | Lower error of proper motion in Declination direction |
| `eccentricity_error_p` | float |  | stat.error;src.orbital.eccentricity | Upper error of eccentricity |
| `longitude_node_error_p` | float | rad | stat.error;src.orbital.node | Upper error of longitude of ascending node |
| `t0_rv` | double | d | time.epoch | RV epoch of periastron |
| `dev_ra_error_m` | float | mas | stat.error;pos.eq.ra | Lower error of Right Ascension deviation |
| `argument_periastron` | double | rad | src.orbital.periastron | Argument of periastron |
| `dev_dec_error_m` | float | mas | stat.error;pos.eq.dec | Lower error of Declination deviation |
| `accel_dec_error_m` | float | mas.yr**-2 | stat.error;phys.acceleration | Lower error of acceleration in Dec |
| `deriv_accel_dec_error_m` | float | mas.yr**-3 | stat.error;phys.acceleration | Lower error of acceleration time derivative in Dec |
| `semi_major_axis_error_p` | float | mas | stat.error;phys.angSize.smajAxis | Upper error of astrometric semi-major axis |
| `period` | double | d | time.period | Orbital period |
| `inclination_error_m` | float | rad | stat.error;src.orbital.inclination | Lower error of inclination |
| `pmra` | double | mas.yr**-1 | pos.pm;pos.eq.ra | Proper motion in Right Ascension direction |
| `g_thiele_innes_error_m` | float | mas | stat.error;src.orbital | Lower error of Thiele-Innes element G |
| `pmdec` | double | mas.yr**-1 | pos.pm;pos.eq.dec | Proper motion in Declination direction |
| `deriv_accel_ra_error_p` | float | mas.yr**-3 | stat.error;phys.acceleration | Upper error of acceleration time derivative in RA |
| `argument_periastron_error_p` | float | rad | stat.error;src.orbital.periastron | Upper error of argument of periastron |
| `inclination_error_p` | float | rad | stat.error;src.orbital.inclination | Upper error of inclination |
| `e_rv` | double |  | src.orbital.eccentricity | RV eccentricity |
| `dev_ra_error_p` | float | mas | stat.error;pos.eq.ra | Upper error of Right Ascension deviation |
| `inclination` | double | rad | src.orbital.inclination | Inclination |
| `p_rv_error_m` | float | d | stat.error;time.period | Lower error of RV orbital period |
| `accel_dec_error_p` | float | mas.yr**-2 | stat.error;phys.acceleration | Upper error of acceleration in Dec |
| `dev_dec` | float | mas | pos.eq.dec | Declination deviation |
| `t_periastron` | double | d | time.epoch | Periastron epoch |
| `m_plan_rv_prov` | char |  | meta | RV companion mass provenance: mass or mass*sin(i) |
| `m2_lower` | float | jupiterMass | phys.mass;stat.value | Secondary mass assuming zero flux |
| `fit_bic` | float |  | stat.fit | Bayesian information criterion (BIC) of the solution |
| `deriv_accel_ra_error_m` | float | mas.yr**-3 | stat.error;phys.acceleration | Lower error of acceleration time derivative in RA |
| `argument_periastron_error_m` | float | rad | stat.error;src.orbital.periastron | Lower error of argument of periastron |
| `f_thiele_innes` | double | mas | phys.angSize | Thiele-Innes element F |
| `e_rv_error_m` | float |  | stat.error;src.orbital.eccentricity | Lower error of RV eccentricity |
| `k_rv_error_m` | float | m.s**-1 | stat.error;phys.veloc | Lower error of RV semi-amplitude |
| `deriv_accel_dec_error_p` | float | mas.yr**-3 | stat.error;phys.acceleration | Upper error of acceleration time derivative in Dec |
| `solution_type` | char |  | meta.note | NSS model adopted |
| `b_thiele_innes` | double | mas | phys.angSize | Thiele-Innes element B |
| `g_thiele_innes` | double | mas | phys.angSize | Thiele-Innes element G |
| `m_plan_rv` | double | jupiterMass | phys.mass | RV companion mass |

## gaiadr4.rvs_transit_description

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `ccd_invalid_reason` | unsignedByte |  | meta.code | why the CCD observation is invalid |
| `ccd_obs_times` | long | ns | time.epoch | array of CCD observation dates |
| `ccd_status` | long |  | meta.code | the status of the CCD observation |
| `ccd_used_in_combine` | boolean |  | meta.code.status | is the spectrum used in mean spectrum? |
| `is_ccd_valid` | boolean |  | meta.code.status | is the CCD observation valid? |
| `transit_id` | long |  | meta.id.assoc | transit identifier |
| `source_id` | long |  | meta.id;meta.main | source identifier |
| `solution_id` | long |  | meta.version | Solution Identifier |

## gaiadr4.rvs_two_body_orbit

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `center_of_mass_velocity` | float | km.s**-1 | spect.dopplerVeloc.opt | Radial velocity of the centre of mass |
| `semi_amplitude_primary` | float | km.s**-1 | spect.dopplerVeloc.opt | Semi-amplitude of the centre of mass |
| `rv_nb_combined_transits` | int |  | meta.number | number of combined transits |
| `source_id` | long |  | meta.id;meta.main | Source Identifier |
| `eccentricity_error` | float |  | stat.error;src.orbital.eccentricity | Standard error of eccentricity |
| `arg_periastron` | double | deg | src.orbital.periastron | Argument of periastron |
| `center_of_mass_velocity_error` | float | km.s**-1 | stat.error;spect.dopplerVeloc.opt | Standard error of the velocity of the centre of mass |
| `period` | double | d | time.period | Orbital period |
| `center_of_mass_vel_semi_ampl_corr` | float |  | stat.correlation | Correlation between the velocity and the semi-amplitude of the centre of mass |
| `eccentricity` | double |  | src.orbital.eccentricity | Eccentricity of the orbit |
| `inclination_error` | float | deg | stat.error;src.orbital.inclination | Standard error of orbital inclination |
| `max_line_integral_error` | float |  | stat.error;meta.modelled | Standard error of the maximum line integral |
| `inclination` | double | deg | src.orbital.inclination | Orbital inclination |
| `arg_periastron_error` | float | deg | stat.error;src.orbital.periastron | Standard error of argument of periastron |
| `max_line_integral` | float |  | stat.param;meta.modelled | Maximum line integral |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `semi_amplitude_primary_error` | float | km.s**-1 | stat.error;spect.dopplerVeloc.opt | Standard error on the semi-amplitude of the centre of mass |
| `t_periastron_error` | float | d | stat.error;time.epoch | Standard error on periastron epoch |
| `rv_nb_deblended_transits` | int |  | meta.number | number of valid transits that have undergone deblending |
| `t_periastron` | double | d | time.epoch | Periastron epoch |
| `period_error` | float | d | stat.error;time.period | Standard error of the orbital period |

## gaiadr4.science_alerts

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `name` | char |  | meta.id | Name of alert |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `source_id` | long |  | meta.id;meta.main | Unique source identifier (unique within a particular Data Release) |
| `transit_id` | long |  | meta.id | Alerting transit identifier |

## gaiadr4.spurious_signal

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `phot_g_freq_sde` | float |  | stat.snr | Signal Detection Efficiency (SDE) of the frequency identified by Generalised Least Squares period search on G FoV timeseries |
| `phot_g_corr_exf` | float |  | stat.correlation | G-band FoV photometry Spearman correlation with corrected flux excess factor |
| `astro_scanangle_ampl5` | float | mas | stat.fit.param | Amplitude of the K5 component of the K35 scan angle model fit to astrometric along-scan timeseries |
| `phot_g_scanangle_ampl2` | float | mag | stat.fit.param | Amplitude of the K2 component of the K024 scan angle model fit to G-band FoV photometry |
| `phot_g_scanangle_f2` | float |  | stat.fit.goodness | F2 of the K024 scan angle model fit to G-band FoV photometry |
| `astro_scanangle_red_chi2` | float |  | stat.fit.goodness | Reduced Chi2 of the K35 scan angle model fit to astrometric along-scan timeseries, used to rescale the covariances |
| `astro_scanangle_ampl3` | float | mas | stat.fit.param | Amplitude of the K3 component of the K35 scan angle model fit to astrometric along-scan timeseries |
| `source_id` | long |  | meta.id;meta.main | Unique source identifier |
| `astro_scanangle_sig35` | float |  | stat.snr | Significance of the combined K3 and K5 component of the K35 scan angle model fit to astrometric along-scan timeseries |
| `astro_circ_scanangle_freq_offset` | float | d**-1 | stat.value | Frequency offset of the circular orbit+K35 scan angle model periodogram, with respect to the circular-only model frequency |
| `phot_g_freq_ampl` | float |  | stat.value | Normalised amplitude of the frequency identified by Generalised Least Squares period search on G FoV timeseries |
| `phot_g_freq_fap` | float |  | stat.probability | Log10 of the False Alarm Probability (FAP) of the frequency identified by Generalised Least Squares period search on G FoV timeseries |
| `astro_circ_freq_fap` | float |  | stat.probability | Log10 of the False Alarm Probability (FAP) of the frequency identified by the circular orbital model periodogram |
| `astro_scanangle_ampl5_over_error` | float |  | stat.snr | Amplitude of the K5 component of the K35 scan angle model divided by its error |
| `astro_scanangle_ampl35_over_error` | float |  | stat.snr | Combined K3 and K5 component amplitude of the K35 scan angle model divided by its error |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `phot_g_n_obs_common_xp` | short |  | meta.number | Number of observations in common between FoV-G, BP and RP bands |
| `phot_g_scanangle_ampl24_over_error` | float |  | stat.snr | Combined K2 and K4 component amplitude of the K024 scan angle model divided by its error |
| `phot_g_scanangle_sig4` | float |  | stat.snr | Significance of the K4 component of the K024 scan angle model fit to G-band FoV photometry |
| `phot_g_scanangle_ampl4` | float | mag | stat.fit.param | Amplitude of the K4 component of the K024 scan angle model fit to G-band FoV photometry |
| `phot_g_scanangle_sig2` | float |  | stat.snr | Significance of the K2 component of the K024 scan angle model fit to G-band FoV photometry |
| `astro_circ_freq` | float | d**-1 | stat.value | Frequency identified by the circular orbital model periodogram on astrometric along-scan timeseries |
| `astro_circ_scanangle_freq_fap` | float |  | stat.probability | Log10 of the False Alarm Probability (FAP) of the frequency identified by the circular orbit +K35 scan-angle model periodogram |
| `astro_n_obs` | short |  | meta.number | Number of selected astrometric along-scan observations |
| `astro_scanangle_ampl35` | float | mas | stat.fit.param | Combined K3 and K5 component amplitude of the K35 scan angle model fit to astrometric along-scan timeseries |
| `astro_scanangle_ampl3_over_error` | float |  | stat.snr | Amplitude of the K3 component of the K35 scan angle model divided by its error |
| `astro_scanangle_f2` | float |  | stat.fit.goodness | F2 of the K35 scan angle model fit astrometric along-scan timeseries |
| `astro_scanangle_sig3` | float |  | stat.snr | Significance of the K3 component of the K35 scan angle model fit to astrometric along-scan timeseries |
| `astro_scanangle_sig5` | float |  | stat.snr | Significance of the K5 component of the K35 scan angle model fit to astrometric along-scan timeseries |
| `phot_g_corr_ipd` | float |  | stat.correlation | G-band FoV photometry Spearman correlation with IPD model |
| `phot_g_freq` | float | d**-1 | stat.value | Frequency identified by Generalised Least Squares period search on G FoV timeseries |
| `phot_g_n_obs` | short |  | meta.number | Number of selected observations of G FoV transits, used in the photometry frequency fields |
| `phot_g_n_obs_excl_epsl` | short |  | meta.number | Number of G-band FoV photometry observations excluding EPSL |
| `phot_g_scanangle_ampl24` | float | mag | stat.fit.param | Combined K2 and K4 component amplitude of the K024 scan angle model fit to G-band FoV photometry |
| `phot_g_scanangle_ampl2_over_error` | float |  | stat.snr | Amplitude of the K2 component of the K024 scan angle model divided by its error |
| `phot_g_scanangle_ampl4_over_error` | float |  | stat.snr | Amplitude of the K4 component of the K024 scan angle model divided by its error |
| `phot_g_scanangle_red_chi2` | float |  | stat.fit.goodness | Reduced Chi2 of the K024 scan angle model fit to G-band FoV photometry, used to rescale the covariances |
| `phot_g_scanangle_sig24` | float |  | stat.snr | Significance of the combined K2 and K4 component of the K024 scan angle model fit to G-band FoV photometry |

## gaiadr4.sso_alerts

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `alert_id` | char |  | meta.id | Alert Identifier |
| `transit_id` | long |  | meta.id | Transit Identifier |
| `solution_id` | long |  | meta.version | Solution Identifier |

## gaiadr4.sso_observation

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `y_gaia_geocentric` | double | AU | pos.cartesian.y;pos.geocentric | Geocentric y position of Gaia |
| `z_gaia` | double | AU | pos.cartesian.z;pos.barycenter | Barycentric z position of Gaia |
| `vy_gaia_geocentric` | double | AU.d**-1 | phys.veloc;pos.geocentric;pos.cartesian.y | Geocentric y velocity of Gaia |
| `x_gaia` | double | AU | pos.cartesian.x;pos.barycenter | Barycentric x position of Gaia |
| `vx_gaia` | double | AU.d**-1 | phys.veloc;pos.barycenter;pos.cartesian.x | Barycentric x velocity of Gaia |
| `ra` | double | deg | pos.eq.ra | Right ascension of the source |
| `epoch` | double | d | time.epoch | Gaiacentric epoch TCB(Gaia) |
| `vx_gaia_geocentric` | double | AU.d**-1 | phys.veloc;pos.geocentric;pos.cartesian.x | Geocentric x velocity of Gaia |
| `epoch_utc` | double | d | time.epoch | Gaiacentric TCB epoch converted to UTC |
| `ra_error_random` | double | mas | stat.error;pos.eq.ra | Standard error of right ascension, random |
| `z_gaia_geocentric` | double | AU | pos.cartesian.z;pos.geocentric | Geocentric z position of Gaia |
| `y_gaia` | double | AU | pos.cartesian.y;pos.barycenter | Barycentric y position of Gaia |
| `dec` | double | deg | pos.eq.dec | Declination of the source |
| `vz_gaia_geocentric` | double | AU.d**-1 | phys.veloc;pos.geocentric;pos.cartesian.z | Geocentric z velocity of Gaia |
| `vy_gaia` | double | AU.d**-1 | phys.veloc;pos.barycenter;pos.cartesian.y | Barycentric y velocity of Gaia |
| `dec_error_systematic` | double | mas | stat.error;pos.eq.dec | Standard error of declination, systematic |
| `dec_error_random` | double | mas | stat.error;pos.eq.dec | Standard error of declination, random |
| `ra_error_systematic` | double | mas | stat.error;pos.eq.ra | Standard error of right ascension, systematic |
| `vz_gaia` | double | AU.d**-1 | phys.veloc;pos.barycenter;pos.cartesian.z | Barycentric z velocity of Gaia |
| `x_gaia_geocentric` | double | AU | pos.cartesian.x;pos.geocentric | Geocentric x position of Gaia |
| `phase_angle` | float | deg | pos.phaseAng | Phase angle |
| `source_id` | long |  | meta.id;meta.main | Source identifier |
| `dec_orbit_residual` | double | mas | stat.fit.residual | Position residual with respect to orbital fit |
| `transit_id` | long |  | meta.id | Transit Identifier |
| `epoch_error` | double | d | stat.error;time.epoch | Error in Gaiacentric epoch |
| `fov` | short |  | instr.tel;instr.fov | Field of view |
| `rp_mag` | float | mag | phot.mag;em.opt.R | Integrated RP magnitude |
| `ra_dec_correlation_systematic` | double |  | stat.correlation;pos.eq | Correlation of ra and dec errors, systematic |
| `ra_dec_correlation_random` | double |  | stat.correlation;pos.eq | Correlation of ra and dec errors, random |
| `astrometric_outcome_transit` | long |  | meta.code.status | Result of processing the transit |
| `spectrophotometric_outcome_transit` | short |  | meta.code.status | Information on the use of the transit in BP and RP |
| `ac_pos_info` | int |  | meta.code.status | Image parameters determination source model in across-scan direction |
| `position_angle_scan` | double | deg | pos.posAng | Position angle of the scanning direction |
| `g_mag_reduced` | double | mag | phot.mag;em.opt | Magnitudes reduced at unit distance for the transit |
| `angular_size` | double | pixel | phys.angSize | Gaiacentric angular size |
| `ra_orbit_residual` | double | mas | stat.fit.residual | Position residual with respect to orbital fit |
| `g_mag` | double | mag | phot.mag;em.opt | Calibrated G mag |
| `level_of_confidence` | short |  | stat.likelihood | Level of confidence of the identification |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `obs_rejected_by_fit` | boolean |  | meta.code.status | Flag that indicates rejection of the observation in orbital fit |
| `astrometric_outcome_ccd` | long |  | meta.code.status | Result of processing the CCDs |
| `angular_size_error` | double | pixel | stat.error;phys.angSize | Gaiacentric angular size error |
| `al_orbit_residual` | double | mas | stat.fit.residual | Position residual with respect to orbital fit |
| `observation_id` | long |  | meta.id | Observation Identifier |
| `ac_orbit_residual` | double | mas | stat.fit.residual | Position residual with respect to orbital fit |
| `al_pos_info` | int |  | meta.code.status | Image parameters determination source model in along-scan direction |
| `bp_mag` | float | mag | phot.mag;em.opt.B | Integrated BP magnitude |
| `rp_flux` | float | 'electron'.s**-1 | phot.flux;em.opt.R | Integrated RP flux value of the transit |
| `rp_flux_error` | float | 'electron'.s**-1 | stat.error;phot.flux;em.opt.R | Error on the integrated RP flux |
| `bp_flux_error` | float | 'electron'.s**-1 | stat.error;phot.flux;em.opt.B | Error on the integrated BP flux |
| `g_flux` | double | 'electron'.s**-1 | phot.mag;stat.mean | Average calibrated G flux for the transit |
| `bp_flux` | float | 'electron'.s**-1 | phot.flux;em.opt.B | Integrated BP flux value of the transit |
| `g_flux_error` | double | 'electron'.s**-1 | stat.error;phot.flux | Error on the G flux |

## gaiadr4.sso_reflectance_spectrum

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `wavelength` | float | nm | em.wl | Internally-calibrated wavelength of reflectance spectrum |
| `reflectance_spectrum_error` | float |  | stat.error | Error in reflectance spectrum |
| `reflectance_spectrum_flag` | unsignedByte |  | meta.code.qual | Reflectance spectrum value flag |
| `reflectance_spectrum` | float |  | spect | Reflectance spectrum |
| `source_id` | long |  | meta.id;meta.main | Source identifier |
| `num_of_spectra` | int |  | meta.number | Number of epoch spectra used to compute the average |
| `solution_id` | long |  | meta.version | Solution Identifier |

## gaiadr4.sso_source

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `taxonomic_class_probabilities` | double |  | stat.probability | Probability of alternative classifications |
| `h_state_vector` | double |  | pos | Heliocentric State Vector at reference Epoch |
| `orbital_elements_var_covar_matrix` | double |  | stat.covariance | Variance-covariance matrix on elliptical elements at reference Epoch |
| `denomination` | char |  | meta.id.cross | Standard MPC denomination |
| `h_state_vector_var_covar_matrix` | double |  | stat.covariance | Covariance matrix of the State Vector |
| `number_mp` | long |  | meta.id.cross | Source number following MPC conventions |
| `ba_ratio2` | double |  | phys.size.axisRatio | b/a axial ratio second solution |
| `epoch_state_vector` | double | d | time.epoch | TCB epoch for the state vector |
| `type` | short |  | meta.code.class | Object type |
| `ca_ratio2` | double |  | phys.size.axisRatio | c/a axial ratio second solution |
| `source_id` | long |  | meta.id;meta.main | Source identifier |
| `phi0` | double |  | time.period.rotation;time.phase | Reference rotational phase |
| `mag_phase_slope_error` | double | mag.deg**-1 | stat.fit.param | Error in slope of mag-phase |
| `phot_inversion_flags` | short |  | meta.number | Flags on the results of the photometric inversion |
| `phot_inv_sol_residuals` | double | mag | stat.fit.residual | Average residuals of photometry inversion solution |
| `taxonomic_class` | short |  | meta.code.class | Asteroid taxonomic classification |
| `pole_lat` | double | deg | pos.ecliptic.lat | Pole latitude |
| `n_photometry_transits` | int |  | meta.number | Number of transits used for the photometric inversion |
| `ba_ratio_error` | double |  | stat.error;phys.size.axisRatio | Error in b/a axial ratio |
| `pole_long2` | double | deg | pos.ecliptic.lon | Pole Longitude second solution |
| `spin_period` | double | h | time.period.rotation | Rotation period |
| `pole_long_error` | double | deg | stat.error;pos.ecliptic.lon | Error in pole longitude |
| `ca_ratio` | double |  | phys.size.axisRatio | c/a axial ratio |
| `mag_phase_slope2` | double | mag.deg**-1 | stat.fit.param | Slope of mag-phase second solution |
| `n_observations` | int |  | meta.number | Number of observations |
| `pole_lat_error` | double | deg | stat.error;pos.ecliptic.lat | Error in pole latitude |
| `spin_period_error` | double | h | stat.error;time.period.rotation | Error in rotation period |
| `phi02` | double |  | time.period.rotation;time.phase | Reference rotational phase second solution |
| `mag_phase_slope` | double | mag.deg**-1 | stat.fit.param | Slope of mag-phase |
| `pole_lat2` | double | deg | pos.ecliptic.lat | Pole Latitude second solution |
| `pole_long` | double | deg | pos.ecliptic.lon | Pole longitude |
| `ba_ratio` | double |  | phys.size.axisRatio | b/a axial ratio |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `extrapolated_mag_error` | double | mag | phot.mag;em.opt | Error on the magnitude extrapolated at phase angle equal to zero |
| `extrapolated_mag` | double | mag | phot.mag;em.opt | Magnitude extrapolated at phase angle equal to zero |
| `n_observations_fit` | int |  | meta.number | Number of observations used for the orbital fit |
| `ref_epoch_phot` | double | d | time.epoch | Epoch of the first accepted transit of the object  selected for the computation of the photometric inversion |
| `n_spectra` | int |  | meta.number | Number of epoch spectra used to compute the average |
| `arc_length` | double | d | time.interval | Orbital arc length spanned by the observations |
| `ca_ratio_error` | double |  | stat.error;phys.size.axisRatio | Error in c/a axial ratio |

## gaiadr4.synthetic_photometry_gspc

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `u_sdss_flag` | boolean |  | meta.code.qual | Flag indicating if G mag and BP-RP colour of the source lie in the validated range |
| `b_jkc_flag` | boolean |  | meta.code.qual | Flag indicating if G mag and BP-RP colour of the source lie in the validated range |
| `b_jkc_flux_over_error` | float |  | stat.snr;phot.flux;em.opt.B | B flux in the Johnson-Kron-Cousins system divided by its error |
| `z_sdss_mag` | float | mag | phot.mag;em.opt.I | z magnitude in the SDSS system |
| `i_sdss_flag` | boolean |  | meta.code.qual | Flag indicating if G mag and BP-RP colour of the source lie in the validated range |
| `r_sdss_flux` | float | W.m**-2.nm**-1 | phot.flux;em.opt.R | r flux in the SDSS system |
| `b_jkc_mag` | float | mag | phot.mag;em.opt.B | B magnitude in the Johnson-Kron-Cousins system |
| `z_sdss_flux` | float | W.m**-2.nm**-1 | phot.flux;em.opt.I | z flux in the SDSS system |
| `g_sdss_flux_over_error` | float |  | stat.snr;phot.flux;em.opt.B | g flux in the SDSS system divided by its error |
| `v_jkc_flux_error` | float | W.m**-2.nm**-1 | stat.error;phot.flux;em.opt.V | Error on the V flux in the Johnson-Kron-Cousins system |
| `r_jkc_mag` | float | mag | phot.mag;em.opt.R | R magnitude in the Johnson-Kron-Cousins system |
| `r_jkc_flux_over_error` | float |  | stat.snr;phot.flux;em.opt.R | R flux in the Johnson-Kron-Cousins system divided by its error |
| `b_jkc_flux` | float | W.m**-2.nm**-1 | phot.flux;em.opt.B | B flux in the Johnson-Kron-Cousins system |
| `r_sdss_mag` | float | mag | phot.mag;em.opt.R | r magnitude in the SDSS system |
| `f814w_acswfc_flux_over_error` | float |  | stat.snr;phot.flux;em.opt.I | F814W flux in the HST ACS/WFC system divided by its error |
| `f814w_acswfc_flux` | float | W.m**-2.nm**-1 | phot.flux;em.opt.I | F814W flux in the HST ACS/WFC system |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `z_sdss_flux_error` | float | W.m**-2.nm**-1 | stat.error;phot.flux;em.opt.I | Error on the z flux in the SDSS system |
| `g_sdss_mag` | float | mag | phot.mag;em.opt.B | g magnitude in the SDSS system |
| `r_jkc_flux` | float | W.m**-2.nm**-1 | phot.flux;em.opt.R | R flux in the Johnson-Kron-Cousins system |
| `v_jkc_flag` | boolean |  | meta.code.qual | Flag indicating if G mag and BP-RP colour of the source lie in the validated range |
| `i_sdss_flux_error` | float | W.m**-2.nm**-1 | stat.error;phot.flux;em.opt.I | Error on the i flux in the SDSS system |
| `i_sdss_flux_over_error` | float |  | stat.snr;phot.flux;em.opt.I | i flux in the SDSS system divided by its error |
| `f606w_acswfc_flux` | float | W.m**-2.nm**-1 | phot.flux;em.opt.V | F606W flux in the HST ACS/WFC system |
| `i_sdss_flux` | float | W.m**-2.nm**-1 | phot.flux;em.opt.I | i flux in the SDSS system |
| `u_sdss_flux_over_error` | float |  | stat.snr;phot.flux;em.opt.U | u flux in the SDSS system divided by its error |
| `v_jkc_mag` | float | mag | phot.mag;em.opt.V | V magnitude in the Johnson-Kron-Cousins system |
| `u_jkc_mag` | float | mag | phot.mag;em.opt.U | U magnitude in the Johnson-Kron-Cousins system |
| `f606w_acswfc_flux_over_error` | float |  | stat.snr;phot.flux;em.opt.V | F606W flux in the HST ACS/WFC system divided by its error |
| `b_jkc_flux_error` | float | W.m**-2.nm**-1 | stat.error;phot.flux;em.opt.B | Error on the B flux in the Johnson-Kron-Cousins system |
| `u_jkc_flag` | boolean |  | meta.code.qual | Flag indicating if G mag and BP-RP colour of the source lie in the validated range |
| `i_sdss_mag` | float | mag | phot.mag;em.opt.I | i magnitude in the SDSS system |
| `f814w_acswfc_flag` | boolean |  | meta.code.qual | Flag indicating if G mag and BP-RP colour of the source lie in the validated range |
| `u_jkc_flux_over_error` | float |  | stat.snr;phot.flux;em.opt.U | U flux in the Johnson-Kron-Cousins system divided by its error |
| `r_sdss_flux_over_error` | float |  | stat.snr;phot.flux;em.opt.R | r flux in the SDSS system divided by its error |
| `g_sdss_flag` | boolean |  | meta.code.qual | Flag indicating if G mag and BP-RP colour of the source lie in the validated range |
| `i_jkc_flag` | boolean |  | meta.code.qual | Flag indicating if G mag and BP-RP colour of the source lie in the validated range |
| `f606w_acswfc_flag` | boolean |  | meta.code.qual | Flag indicating if G mag and BP-RP colour of the source lie in the validated range |
| `f606w_acswfc_flux_error` | float | W.m**-2.nm**-1 | stat.error;phot.flux;em.opt.V | Error on the F606W flux in the HST ACS/WFC system |
| `f606w_acswfc_mag` | float | mag | phot.mag;em.opt.V | F606W magnitude in the HST ACS/WFC system |
| `f814w_acswfc_flux_error` | float | W.m**-2.nm**-1 | stat.error;phot.flux;em.opt.I | Error on the F814W flux in the HST ACS/WFC system |
| `f814w_acswfc_mag` | float | mag | phot.mag;em.opt.I | F814W magnitude in the HST ACS/WFC system |
| `g_sdss_flux` | float | W.m**-2.nm**-1 | phot.flux;em.opt.B | g flux in the SDSS system |
| `g_sdss_flux_error` | float | W.m**-2.nm**-1 | stat.error;phot.flux;em.opt.B | Error on the g flux in the SDSS system |
| `i_jkc_flux` | float | W.m**-2.nm**-1 | phot.flux;em.opt.I | I flux in the Johnson-Kron-Cousins system |
| `i_jkc_flux_error` | float | W.m**-2.nm**-1 | stat.error;phot.flux;em.opt.I | Error on the I flux in the Johnson-Kron-Cousins system |
| `i_jkc_flux_over_error` | float |  | stat.snr;phot.flux;em.opt.I | I flux in the Johnson-Kron-Cousins system divided by its error |
| `i_jkc_mag` | float | mag | phot.mag;em.opt.I | I magnitude in the Johnson-Kron-Cousins system |
| `r_jkc_flag` | boolean |  | meta.code.qual | Flag indicating if G mag and BP-RP colour of the source lie in the validated range |
| `r_jkc_flux_error` | float | W.m**-2.nm**-1 | stat.error;phot.flux;em.opt.R | Error on the R flux in the Johnson-Kron-Cousins system |
| `r_sdss_flag` | boolean |  | meta.code.qual | Flag indicating if G mag and BP-RP colour of the source lie in the validated range |
| `r_sdss_flux_error` | float | W.m**-2.nm**-1 | stat.error;phot.flux;em.opt.R | Error on the r flux in the SDSS system |
| `source_id` | long |  | meta.id;meta.main | Unique source identifier (unique within a particular Data Release) |
| `u_jkc_flux` | float | W.m**-2.nm**-1 | phot.flux;em.opt.U | U flux in the Johnson-Kron-Cousins system |
| `u_jkc_flux_error` | float | W.m**-2.nm**-1 | stat.error;phot.flux;em.opt.U | Error on the U flux in the Johnson-Kron-Cousins system |
| `u_sdss_flux` | float | W.m**-2.nm**-1 | phot.flux;em.opt.U | u flux in the SDSS system |
| `u_sdss_flux_error` | float | W.m**-2.nm**-1 | stat.error;phot.flux;em.opt.U | Error on the u flux in the SDSS system |
| `u_sdss_mag` | float | mag | phot.mag;em.opt.U | u magnitude in the SDSS system |
| `v_jkc_flux` | float | W.m**-2.nm**-1 | phot.flux;em.opt.V | V flux in the Johnson-Kron-Cousins system |
| `v_jkc_flux_over_error` | float |  | stat.snr;phot.flux;em.opt.V | V flux in the Johnson-Kron-Cousins system divided by its error |
| `z_sdss_flag` | boolean |  | meta.code.qual | Flag indicating if G mag and BP-RP colour of the source lie in the validated range |
| `z_sdss_flux_over_error` | float |  | stat.snr;phot.flux;em.opt.I | z flux in the SDSS system divided by its error |

## gaiadr4.total_galactic_extinction_map

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `healpix_level` | short |  | pos.healpix | HEALPix level used |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `num_tracers_used` | int |  | meta.number | Number of tracers used |
| `a0_mean_absolute_deviation` | float | mag | phys.absorption.coeff | Mean Absolute Deviation of the extinction parameter |
| `status` | short |  | meta.code.status | Exit status for TGE |
| `a0_uncertainty` | float | mag | stat.error;phys.absorption.coeff | Uncertainty on the mean extinction parameter |
| `a0_max` | float | mag | phys.absorption.coeff;stat.max | Maximum value of the extinction parameter used for the HEALPix of interest |
| `healpix_id` | long |  | pos.healpix | HEALPix identification |
| `a0_min` | float | mag | phys.absorption.coeff;stat.min | Minimum value of the extinction parameter used for the HEALPix of interest |
| `a0_mean` | float | mag | phys.absorption.coeff;stat.mean | Mean extinction parameter |
| `a0_median` | float | mag | phys.absorption.coeff | Median extinction parameter |
| `a0_mode` | float | mag | phys.absorption.coeff | Mode of the distribution of the extinction parameter |
| `optimum_hpx_flag` | boolean |  | meta.code.class | Flag to indicate whether a given HEALPix level is the optimum (True) or not (False) |

## gaiadr4.total_galactic_extinction_map_opt

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `a0_median` | float | mag | phys.absorption.coeff | Median extinction parameter |
| `num_tracers_used` | int |  | meta.number | Number of tracers used |
| `healpix_id` | long |  | pos.healpix | HEALPix identification |
| `status` | short |  | meta.code.status | Exit status for TGE |
| `a0_mean` | float | mag | phys.absorption.coeff;stat.mean | Mean extinction parameter |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `a0_mode` | float | mag | phys.absorption.coeff | Mode of the distribution of the extinction parameter |
| `a0_mean_absolute_deviation` | float | mag | phys.absorption.coeff | Mean Absolute Deviation of the extinction parameter |
| `a0_uncertainty` | float | mag | stat.error;phys.absorption.coeff | Uncertainty on the mean extinction parameter |
| `optimum_hpx_level` | short |  | meta.code.class | Number indicating which HEALPix level was chosen to populate this HEALPix |

## gaiadr4.training_sources_dsc

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `true_class` | char |  | meta.code.class | Class label |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `mode_gaia_only` | boolean |  | meta.code.status | Boolean flag indicating if a source was used in the training and testing of DSC models using Gaia data only |
| `mode_gaia_ir` | boolean |  | meta.code.status | Boolean flag indicating if a source was used in the training and testing of DSC models using Gaia data and infrared photometry |
| `source_id` | long |  | meta.id;meta.main | Unique source identifier (unique within a particular Data Release) |

## gaiadr4.training_sources_uca_oa

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `uca_label` | char |  | meta.code.class | Source label used by the UCA module for training |
| `oa_label` | char |  | meta.code.class | Source label used by the OA module to generate neauron templates |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `source_id` | long |  | meta.id;meta.main | Unique source identifier (unique within a particular Data Release) |

## gaiadr4.uca_neuron_information

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `classlabel` | char |  | meta.code.class | Astronomical class estimated for the neuron |
| `hits` | int |  | meta.number | Number of sources populating the neuron |
| `intra_neuron_distance_max` | float |  | stat.value | Maximum squared Euclidean distance between each of the XP sources in the neuron and the neuron prototype |
| `distance_skew` | float |  | stat.value | Skewness value for the intra-neuron distance distribution |
| `neuron_id` | long |  | meta.id | Neuron identifier |
| `distance_fwhm_norm` | float |  | stat.value | Normalized FWHM value for the intra-neuron distance distribution |
| `som_id` | long |  | meta.id | Self-Organised Map identifier |
| `neuron_row_index` | short |  | meta.id | Row index of the neuron in the Self-Organised Map lattice |
| `intra_neuron_distance_std_dev` | float |  | stat.value | Standard deviation of the squared Euclidean distance between each of the XP sources in the neuron and the neuron prototype |
| `distance_kurtosis` | float |  | stat.value | Kurtosis value for the intra-neuron distance distribution |
| `intra_neuron_distance_mean` | float |  | stat.value | Mean value of the squared Euclidean distance between each of the XP sources in the neuron and the neuron prototype |
| `distance_percentile68` | float |  | stat.value | 68th percentile value for the intra-neuron distance distribution |
| `distance_percentile75` | float |  | stat.value | 75th percentile value for the intra-neuron distance distribution |
| `inter_neuron_distance_mean` | float |  | stat.value | Mean value of the squared Euclidean distance between the neuron XP prototype and the XP prototypes of its immediate neighbours |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `centroid_id` | long |  | meta.id | Identifier of the Gaia source that minimizes the classification distance to the neuron |
| `centroid_distance` | float |  | meta.id | Squared Euclidean distance between the centroid XP spectrum and the neuron XP prototype |
| `distance_fwhm` | float |  | stat.value | Full Width at Half Maximum value for the intra-neuron distance distribution |
| `distance_i_q_r` | float |  | stat.value | Inter-Quartile Range value for the intra-neuron distance distribution |
| `distance_percentile25` | float |  | stat.value | 25th percentile value for the intra-neuron distance distribution |
| `inter_neuron_distance_max` | float |  | stat.value | Maximum value of the squared Euclidean distance between the neuron XP prototype and the XP prototypes of its immediate neighbours |
| `inter_neuron_distance_min` | float |  | stat.value | Minimum value of the squared Euclidean distance between the neuron XP prototype and the XP prototypes of its immediate neighbours |
| `inter_neuron_distance_std_dev` | float |  | stat.value | Standard deviation of the squared Euclidean distance between the neuron XP prototype and the XP prototypes of its immediate neighbours |
| `intra_neuron_distance_min` | float |  | stat.value | Minimum squared Euclidean distance between each of the XP sources in the neuron and the neuron prototype |
| `neuron_column_index` | short |  | meta.id | Column index of the neuron in the Self-Organised Map lattice |
| `quality_category` | short |  | meta.code.qual | Quality category assigned to the neuron, where 0 corresponds to the most homogeneous neurons and 6 to the most heterogeneous ones |
| `distance_percentile50` | float |  | stat.value | 50th percentile value for the intra-neuron distance distribution |
| `distance_percentile95` | float |  | stat.value | 95th percentile value for the intra-neuron distance distribution |

## gaiadr4.uca_neuron_xp_spectra

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `som_id` | long |  | meta.id | Self-Organised Map identifier |
| `neuron_id` | long |  | meta.id | Neuron identifier |
| `xp_spectrum_prototype_wavelength` | float | nm | em.wl.central | Wavelength associated with the XP spectrum flux values |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `neuron_row_index` | short |  | meta.id | Row index of the neuron in the Self-Organised Map lattice |
| `neuron_column_index` | short |  | meta.id | Column index of the neuron in the Self-Organised Map lattice |
| `xp_spectrum_prototype_flux` | float |  | stat.fit.param | Normalised flux for the preprocessed XP spectrum that best represents the neuron |

## gaiadr4.vari_agn

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `qso_variability` | float |  | src.var | Quasar variability metric in the G band |
| `ratio_mid20` | float |  | phot.flux;arith.ratio | Flux percentile ratio mid20 |
| `ratio_mid80` | float |  | phot.flux;arith.ratio | Flux percentile ratio mid80 |
| `range_cumulative_sum` | float |  | stat.value | Range of cumulative sum |
| `max_deviation_over_median_mag` | float |  | phot.mag;arith.ratio | Maximum absolute deviation from the median magnitude over the median magnitude |
| `source_id` | long |  | meta.id;meta.main | Unique source identifier |
| `fractional_variability_g` | float |  | src.var.amplitude;em.opt | Fractional variability in the G band |
| `non_qso_variability` | float |  | src.var | Non-quasar variability metric in the G band |
| `trimmed_range_over_median_flux` | float |  | phot.flux;arith.ratio | Ratio of the difference between the 95th and 5th percentiles over the median flux |
| `ratio_mid35` | float |  | phot.flux;arith.ratio | Flux percentile ratio mid35 |
| `ratio_mid65` | float |  | phot.flux;arith.ratio | Flux percentile ratio mid65 |
| `structure_function_index` | float |  | src.var.index | Index of the first-order structure function in the G band |
| `beyond1std` | float |  | src.var | Percentage of points beyond one standard deviation from the magnitude weighted mean |
| `mean_variance` | float |  | src.var;stat.value | Variability index |
| `linear_trend` | float | mag | phot.mag | Slope of a linear fit to the light-curve in magnitude |
| `stetson_k` | float |  | src.var;stat.value | Stetson K index |
| `anderson_darling` | float |  | src.var | Anderson-Darling statistical test |
| `eta_e` | float |  | src.var;stat.value | Powerful index for quantifying variability |
| `fraction_obs_near_median_mag` | float |  | phot.mag;arith.ratio | Fraction of photometric FoV measurements within the one tenth of the total range of magnitude above and below the median magnitude in the G band |
| `g_skew` | float |  | src.var;stat.value | Robust measure of skew in the G band |
| `half_range_g` | float | mag | src.var;stat.value | Half the difference between the median of the maximum 5% and the median of the minimum 5% magnitudes |
| `max_slope` | float | mag | phot.mag | Maximum absolute magnitude slope between two consecutive observations |
| `pair_slope_trend` | float |  | phot.flux;arith.ratio | Ratio between all pairs of consecutive magnitude measurements that have positive slope minus those that have negative slope, and the total number of pairs |
| `ratio_mid50` | float |  | phot.flux;arith.ratio | Flux percentile ratio mid50 |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `stetson_l` | float |  | src.var;stat.value | Stetson L index |
| `structure_function_index_scatter` | float |  | stat.stdev | Standard deviation of the index of the structure function |

## gaiadr4.vari_cepheid

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `fund_freq1_harmonic_ampl_rv_error` | float | km.s**-1 | stat.error | Errors of the amplitudes of the Fourier model for the first frequency of the radial velocity curve |
| `multi_mode_best_classification` | char |  | meta.code.class;src.class | Best multi mode DCEP classification |
| `fund_freq1_harmonic_ampl_g_error` | float | mag | stat.error | Errors of the amplitudes of the Fourier model for the first frequency in the G band |
| `fund_freq1_harmonic_phase_grvs_error` | float | rad | stat.error | Errors of the phases of the Fourier model for the first frequency in the Grvs band |
| `type_best_classification` | char |  | meta.code.class;src.class | Best type classification estimate |
| `fund_freq1_harmonic_phase_rv_error` | float | rad | stat.error | Errors of the phases of the Fourier model for the first frequency of the radial velocity curve |
| `mode_best_classification` | char |  | meta.code.class;src.class | Best mode classification estimate |
| `fund_freq1_harmonic_ampl_grvs_error` | float | mag | stat.error | Errors of the amplitudes of the Fourier model for the first frequency in the Grvs band |
| `fund_freq1_harmonic_ampl_grvs` | float | mag | src.var.amplitude | Amplitudes of the Fourier model for the first frequency in the Grvs band |
| `fund_freq1_harmonic_ampl_rv` | float | km.s**-1 | src.var.amplitude | Amplitudes of the Fourier model for the first frequency of the radial velocity curve |
| `fund_freq1_harmonic_phase_g_error` | float | rad | stat.error | Errors of the phases of the Fourier model for the first frequency in the G band |
| `fund_freq1_harmonic_ampl_g` | float | mag | src.var.amplitude | Amplitudes of the Fourier model for the first frequency in the G band |
| `fund_freq1_harmonic_phase_g` | float | rad | stat.Fourier | Phases of the Fourier model for the first frequency in the G band |
| `fund_freq1_harmonic_phase_grvs` | float | rad | stat.Fourier | Phases of the Fourier model for the first frequency in the Grvs band |
| `fund_freq1_harmonic_phase_rv` | float | rad | stat.Fourier | Phases of the Fourier model for the first frequency of the radial velocity curve |
| `type2_best_sub_classification` | char |  | meta.code.class;src.class | Best subclassification estimate for the best type classification estimate |
| `epoch_grvs` | double | d | time.epoch;stat.max | Epoch of the maximum of the light curve in the Grvs band |
| `epoch_bp` | double | d | time.epoch;stat.max | Epoch of the maximum of the light curve in the BP band |
| `epoch_g` | double | d | time.epoch;stat.max | Epoch of the maximum of the light curve in the G band |
| `epoch_rp` | double | d | time.epoch;stat.max | Epoch of the maximum of the light curve in the RP band |
| `epoch_rv` | double | d | time.epoch;stat.min | Epoch of the minimum of the radial velocity curve |
| `epoch_g_error` | float | d | stat.error;time.epoch | Uncertainty on the epoch of the maximum in the G band |
| `source_orbital_period_error` | float | d | stat.error;time.period | Orbital period error for the binary Cepheid or RR Lyrae star |
| `uniformity_index_rp` | float |  | meta.number | Uniformity index in the RP band |
| `num_harmonics_for_p2_rv` | short |  | meta.number | Number of harmonics used to model the second periodicity of the radial velocity curve |
| `r31_g` | float |  | stat.Fourier | Fourier decomposition parameter A3/A1 (for G band) |
| `num_harmonics_for_p2_g` | short |  | meta.number | Number of harmonics used to model the second periodicity of the G-band light curve |
| `num_harmonics_for_p1_grvs` | short |  | meta.number | Number of harmonics used to model the first periodicity of the Grvs-band light curve |
| `phi21_rv_error` | float | rad | stat.error | Uncertainty on the parameter phi2 - 2*phi1 (for radial velocity curve) |
| `r31_grvs` | float |  | stat.Fourier | Fourier decomposition parameter A3/A1 (for Grvs band) |
| `r31_rv_error` | float |  | stat.error | Uncertainty on the parameter A3/A1 (for radial velocity curve) |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `peak_to_peak_g_error` | float | mag | stat.error;src.var.amplitude;em.opt | Uncertainty on the peak-to-peak amplitude in the G band |
| `peak_to_peak_rv` | float | km.s**-1 | spect.dopplerVeloc;stat.param | Peak-to-peak amplitude of the radial velocity curve |
| `lc_quality_flag_bp` | float |  | meta.number | Photometry quality flags for the BP band |
| `epoch_grvs_error` | float | d | stat.error;time.epoch | Uncertainty on the epoch of the maximum in the Grvs band |
| `num_harmonics_for_p1_g` | short |  | meta.number | Number of harmonics used to model the first periodicity of the G-band light curve |
| `int_average_bp` | float | mag | phot.mag;em.opt | Intensity-averaged magnitude in the BP band |
| `reference_time_rv` | double | d | time.epoch | Reference time of the Fourier modelled radial velocity curve |
| `reference_time_rp` | double | d | time.epoch | Reference time of the Fourier modelled RP-band light curve |
| `lc_quality_flag_grvs` | float |  | meta.number | Photometry quality flags for the Grvs band |
| `uniformity_index_bp` | float |  | meta.number | Uniformity index in the BP band |
| `orbit_eccentricity_error` | float |  | stat.error;src.orbital.eccentricity | Error on the fitted orbital eccentricity |
| `epoch_bp_error` | float | d | stat.error;time.epoch | Uncertainty on the epoch of the maximum in the BP band |
| `peak_to_peak_grvs` | float | mag | src.var.amplitude;em.opt | Peak-to-peak amplitude of the Grvs band light curve |
| `phi21_grvs` | float | rad | stat.Fourier | Fourier decomposition parameter phi2 - 2*phi1 (for Grvs band) |
| `num_clean_epochs_grvs` | short |  | meta.number | Number of Grvs epochs used in the fitting algorithm |
| `r21_grvs` | float |  | stat.Fourier | Fourier decomposition parameter A2/A1 (for Grvs band) |
| `orbit_tp_error` | float | d | stat.error;time.epoch | Error on the epoch of periastron passage |
| `metallicity_error` | float | 'dex' | stat.error;phys.abund.Z | Uncertainty of the metallicity parameter |
| `phi31_grvs_error` | float | rad | stat.error | Uncertainty on the parameter phi3 - 3*phi1 (for Grvs band) |
| `source_orbital_period` | float | d | time.period | Orbital period for the binary Cepheid or RR Lyrae star |
| `orbit_k` | float | km.s**-1 | stat.value | Semi-amplitude of the orbit |
| `orbit_tp` | double | d | time.epoch | Epoch of periastron passage |
| `num_clean_epochs_rv` | short |  | meta.number | Number of radial velocity epochs used in the fitting algorithm |
| `epoch_rp_error` | float | d | stat.error;time.epoch | Uncertainty on the epoch of the maximum in the RP band |
| `peak_to_peak_rp` | float | mag | src.var.amplitude | Peak-to-peak amplitude of the RP band light curve |
| `num_harmonics_for_p2_grvs` | short |  | meta.number | Number of harmonics used to model the second periodicity of the Grvs-band light curve |
| `reference_time_bp` | double | d | time.epoch | Reference time of the Fourier modelled BP-band light curve |
| `uniformity_index_grvs` | float |  | meta.number | Uniformity index in the Grvs band |
| `source_id` | long |  | meta.id;meta.main | Unique source identifier |
| `int_average_grvs` | float | mag | phot.mag;em.opt | Intensity-averaged magnitude in the Grvs band |
| `zp_mag_bp` | float | mag | phot.calib;em.opt.B | Zero point (mag) of the final model of the BP band light curve |
| `pf` | double | d | src.var;time.period | Period corresponding to the fundamental pulsation mode in the G-band time series |
| `phi31_g_error` | float | rad | stat.error | Uncertainty on the phi31 parameter in the G band: phi3 - 3*phi1 (for G band) |
| `phi31_rv_error` | float | rad | stat.error | Uncertainty on the parameter phi3 - 3*phi1 (for radial velocity curve) |
| `average_rv_error` | float | km.s**-1 | stat.error;spect.dopplerVeloc;stat.mean | Uncertainty on the mean radial velocity |
| `reference_time_grvs` | double | d | time.epoch | Reference time of the Fourier modelled Grvs-band light curve |
| `lc_quality_flag_rp` | float |  | meta.number | Photometry quality flags for the RP band |
| `peak_to_peak_bp_error` | float | mag | stat.error;src.var.amplitude | Uncertainty on the peak-to-peak amplitude in the BP band |
| `num_clean_epochs_g` | short |  | meta.number | Number of G FoV epochs used in the fitting algorithm |
| `phi21_g` | float | rad | stat.Fourier | Fourier decomposition parameter phi2 - 2*phi1 (for G band) |
| `int_average_grvs_error` | float | mag | stat.error;phot.mag;em.opt | Uncertainty on intensity-average magnitude in the Grvs band |
| `r31_g_error` | float |  | stat.error | Uncertainty on the r31 parameter A3/A1 (for G band) |
| `epoch_rv_error` | float | d | stat.error;time.epoch | Uncertainty on the epoch of the maximum in the radial velocity curve |
| `fund_freq2_error` | float | d**-1 | stat.Fourier | Error of the second frequency of the non-linear Fourier modelling in the G band |
| `g_absorption_error` | float | mag | stat.error;phys.absorption.gal | Error on the interstellar absorption in the G band |
| `p1_o_error` | float | d | stat.error;time.period | Uncertainty of the first overtone period |
| `orbit_omega` | float | deg | src.orbital.node | Argument of periastron |
| `r21_rv` | float |  | stat.Fourier | Fourier decomposition parameter A2/A1 (for radial velocity curve) |
| `peak_to_peak_rv_error` | float | km.s**-1 | stat.error | Uncertainty on the peak-to-peak amplitude in the radial velocity curve |
| `phi21_rv` | float | rad | stat.Fourier | Fourier decomposition parameter phi2 - 2*phi1 (for radial velocity curve) |
| `r31_grvs_error` | float |  | stat.error | Uncertainty on the parameter A3/A1 (for Grvs band) |
| `zp_rv` | float | km.s**-1 | spect.dopplerVeloc | Zero point (km/s) of the final model of the radial velocity curve |
| `r21_g` | float |  | stat.Fourier | Fourier decomposition parameter A2/A1 (for G band) |
| `int_average_g` | float | mag | phot.mag;em.opt | Intensity-averaged magnitude in the G band |
| `p2_o_error` | float | d | stat.error;time.period | Uncertainty on the period corresponding to the second overtone pulsation mode |
| `int_average_rp_error` | float | mag | stat.error;phot.mag | Uncertainty on intensity-average magnitude in the RP band |
| `average_rv` | float | km.s**-1 | spect.dopplerVeloc;stat.mean | Mean radial velocity |
| `fund_freq1` | double | d**-1 | stat.Fourier | First frequency of the non-linear Fourier modelling |
| `fund_freq1_error` | float | d**-1 | stat.Fourier | Error of the first frequency of the non-linear Fourier modelling |
| `fund_freq2` | double | d**-1 | stat.Fourier | Second frequency of the non-linear Fourier modelling in the G band |
| `g_absorption` | float | mag | phys.absorption.gal | Interstellar absorption in the G band |
| `int_average_bp_error` | float | mag | stat.error;phot.mag | Uncertainty on intensity-average magnitude in the BP band |
| `int_average_g_error` | float | mag | stat.error;phot.mag;em.opt | Uncertainty on the intensity-average magnitude in the G band |
| `int_average_rp` | float | mag | phot.mag;em.opt | Intensity-averaged magnitude in the RP band |
| `lc_quality_flag_g` | float |  | meta.number | Photometry quality flags for the G band |
| `num_clean_epochs_bp` | short |  | meta.number | Number of BP epochs used in the fitting algorithm |
| `num_clean_epochs_rp` | short |  | meta.number | Number of RP epochs used in the fitting algorithm |
| `num_harmonics_for_p1_rv` | short |  | meta.number | Number of harmonics used to model the first periodicity of the radial velocity curve |
| `orbit_eccentricity` | float |  | src.orbital.eccentricity | Eccentricity of the fitted orbit |
| `orbit_k_error` | float | km.s**-1 | stat.error;stat.value | Error on the semi-amplitude of the orbit |
| `orbit_omega_error` | float | deg | stat.error;src.orbital.node | Error on the argument of periastron |
| `p1_o` | double | d | src.var;time.period | Period corresponding to the first overtone pulsation mode in the G-band time series |
| `p2_o` | double | d | src.var;time.period | Period corresponding to the second overtone pulsation mode (for multi mode pulsators) in  the G-band time series |
| `peak_to_peak_bp` | float | mag | src.var.amplitude | Peak-to-peak amplitude of the BP band light curve |
| `peak_to_peak_g` | float | mag | src.var.amplitude;em.opt | Peak-to-peak amplitude of the G band light curve |
| `peak_to_peak_grvs_error` | float | mag | stat.error;src.var.amplitude;em.opt | Uncertainty on the peak-to-peak amplitude in the Grvs band |
| `peak_to_peak_rp_error` | float | mag | stat.error;src.var.amplitude | Uncertainty on the peak-to-peak amplitude in the RP band |
| `pf_error` | float | d | stat.error;time.period | Uncertainty of the pf period |
| `phi21_g_error` | float | rad | stat.error | Uncertainty on the phi21 parameter in the G band: phi2 - 2*phi1 (for G band) |
| `phi21_grvs_error` | float | rad | stat.error | Uncertainty on the parameter phi2 - 2*phi1 (for Grvs band) |
| `phi31_g` | float | rad | stat.Fourier | Fourier decomposition parameter phi3 - 3*phi1 (for G band) |
| `phi31_grvs` | float | rad | stat.Fourier | Fourier decomposition parameter phi3 - 3*phi1 (for Grvs band) |
| `phi31_rv` | float | rad | stat.Fourier | Fourier decomposition parameter phi3 - 3*phi1 (for radial velocity curve) |
| `phi_rise` | float |  | stat.value | Parameter measuring the skewness of the light curve |
| `r21_g_error` | float |  | stat.error | Uncertainty on the r21 parameter A2/A1 (for G band) |
| `r21_grvs_error` | float |  | stat.error | Uncertainty on the parameter A2/A1 (for Grvs band) |
| `r21_rv_error` | float |  | stat.error | Uncertainty on the parameter A2/A1 (for radial velocity curve) |
| `r31_rv` | float |  | stat.Fourier | Fourier decomposition parameter A3/A1 (for radial velocity curve) |
| `reference_time_g` | double | d | time.epoch | Reference time of the Fourier modelled G-band light curve |
| `rv_quality_flag` | float |  | meta.number | Quality flags for the radial velocity |
| `uniformity_index_g` | float |  | meta.number | Uniformity index in the G band |
| `uniformity_index_rv` | float |  | meta.number | Uniformity index in the radial velocity time series |
| `zp_mag_g` | float | mag | phot.calib;em.opt | Zero point (mag) of the final model of the G band light curve |
| `zp_mag_grvs` | float | mag | phot.calib;em.opt.I | Zero point (mag) of the final model of the Grvs band light curve |
| `zp_mag_rp` | float | mag | phot.calib;em.opt.R | Zero point (mag) of the final model of the RP band light curve |
| `metallicity` | float | 'dex' | phys.abund.Z | Metallicity of the star from the Fourier parameters of the light curve |

## gaiadr4.vari_classifier_feature

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `ls_frequency_fap_log10_g_fov` | float |  | stat.param;src.var.amplitude | Base-10 logarithm of false alarm probability in the G band at top frequency from least squares period search. |
| `model_phi31_g_fov` | float | rad | stat.Fourier | Phase offset phi3 - 3 * phi1 of Fourier parameters of G-band model at dominant frequency. |
| `model_a1_error_g_fov` | float | mag | stat.error;src.var.amplitude | Error of A1 Fourier parameter of G-band model at dominant frequency. |
| `ls_frequency_lk_statistic_g_fov` | float |  | stat.param;src.var.amplitude | Lafler-Kinman statistic in the G band at top frequency from least squares period search. |
| `model_half_a2_error_g_fov` | float | mag | stat.error;src.var.amplitude | Error of A2 Fourier parameter of G-band model at half dominant frequency. |
| `model_r31_g_fov` | float |  | stat.Fourier | Ratio A3/A1 of Fourier parameters of G-band model at dominant frequency. |
| `median_bp_minus_rp_r100_arcsec` | float | mag | phot.color;stat.median | Median BP-RP colour of all other sources within a 100 arcsecond radius of this source. |
| `ls_frequency_ls_power_bp` | float |  | stat.param;src.var.amplitude | Least squares periodogram power in the BP band at top frequency from least squares period search. |
| `model_phi21_g_fov` | float | rad | stat.Fourier | Phase offset phi2 - 2 * phi1 of Fourier parameters of G-band model at dominant frequency. |
| `ls_frequency_ls_power_g_fov` | float |  | src.var.amplitude | Least squares periodogram power in the G band at top frequency from least squares period search. |
| `model_half_r21_g_fov` | float |  | stat.Fourier | Ratio A2/A1 of Fourier parameters of G-band model at half dominant frequency. |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `model_a3_g_fov` | float | mag | src.var.amplitude | A3 Fourier parameter of G-band model at dominant frequency. |
| `model_half_a1_g_fov` | float | mag | src.var.amplitude | A1 Fourier parameter of G-band model at half dominant frequency. |
| `hybrid_frequency_ls_power_bp` | float |  | stat.param;src.var.amplitude | Least squares periodogram power in the BP band at top frequency from hybrid period search. |
| `ls_frequency_ls_power_rp` | float |  | stat.param;src.var.amplitude | Least squares periodogram power in the RP band at top frequency from least squares period search. |
| `hybrid_frequency_ls_power_rp` | float |  | stat.param;src.var.amplitude | Least squares periodogram power in the RP band at top frequency from hybrid period search. |
| `ls_frequency_lk_statistic_rp` | float |  | stat.param;src.var.amplitude | Lafler-Kinman statistic in the RP band at top frequency from least squares period search. |
| `hybrid_frequency_lk_statistic_bp` | float |  | stat.param;src.var.amplitude | Lafler-Kinman statistic in the BP band at top frequency from hybrid period search. |
| `model_a1_g_fov` | float | mag | src.var.amplitude | A1 Fourier parameter of G-band model at dominant frequency. |
| `model_r21_g_fov` | float |  | stat.Fourier | Ratio A2/A1 of Fourier parameters of G-band model at dominant frequency. |
| `model_half_r31_g_fov` | float |  | stat.Fourier | Ratio A3/A1 of Fourier parameters of G-band model at half dominant frequency. |
| `ls_frequency_lk_statistic_bp` | float |  | stat.param;src.var.amplitude | Lafler-Kinman statistic in the BP band at top frequency from least squares period search. |
| `model_half_phi21_g_fov` | float | rad | stat.Fourier | Phase offset phi2 - 2 * phi1 of Fourier parameters of G-band model at half dominant frequency. |
| `hybrid_frequency` | float | d**-1 | src.var;time.period | Top frequency from hybrid period search in cycles per day. |
| `source_density_r100_arcsec` | float |  | src.density | Source density in sources per square arcsecond measured within a 100 arcsecond radius of this source. |
| `ls_frequency_sde_g_fov` | float |  | stat.snr;src.var.amplitude | Signal detection efficiency in the G band at top frequency from least squares period search. |
| `model_half_a1_error_g_fov` | float | mag | stat.error;src.var.amplitude | Error of A1 Fourier parameter of G-band model at half dominant frequency. |
| `hybrid_frequency_lk_statistic_g_fov` | float |  | stat.param;src.var.amplitude | Lafler-Kinman statistic in the G band at top frequency from hybrid period search. |
| `model_half_a3_g_fov` | float | mag | src.var.amplitude | A3 Fourier parameter of G-band model at half dominant frequency. |
| `hybrid_frequency_ls_power_g_fov` | float |  | stat.param;src.var.amplitude | Least squares periodogram power in the G band at top frequency from hybrid period search. |
| `model_half_phi31_g_fov` | float | rad | stat.Fourier | Phase offset phi3 - 3 * phi1 of Fourier parameters of G-band model at half dominant frequency. |
| `hybrid_frequency_lk_statistic_rp` | float |  | stat.param;src.var.amplitude | Lafler-Kinman statistic in the RP band at top frequency from hybrid period search. |
| `model_a3_error_g_fov` | float | mag | stat.error;src.var.amplitude | Error of A3 Fourier parameter of G-band model at dominant frequency. |
| `model_half_frequency` | float | d**-1 | src.var;time.period | Frequency used for modelling at half the dominant frequency, in cycles per day. |
| `source_id` | long |  | meta.id;meta.main | Unique source identifier |
| `model_half_a3_error_g_fov` | float | mag | stat.error;src.var.amplitude | Error of A3 Fourier parameter of G-band model at half dominant frequency. |
| `model_a2_error_g_fov` | float | mag | stat.error;src.var.amplitude | Error of A2 Fourier parameter of G-band model at dominant frequency. |
| `model_half_a2_g_fov` | float | mag | src.var.amplitude | A2 Fourier parameter of G-band model at half dominant frequency. |
| `model_frequency` | float | d**-1 | src.var;time.period | Frequency used for modelling at dominant frequency, in cycles per day. |
| `ls_frequency` | float | d**-1 | src.var;time.period | Top frequency from least squares period search in cycles per day. |
| `median_bp_minus_g_fov_r100_arcsec` | float | mag | phot.color;stat.median | Median BP-G colour of all other sources within a 100 arcsecond radius of this source. |
| `model_a2_g_fov` | float | mag | src.var.amplitude | A2 Fourier parameter of G-band model at dominant frequency. |
| `median_g_fov_minus_rp_r100_arcsec` | float | mag | phot.color;stat.median | Median G-RP colour of all other sources within a 100 arcsecond radius of this source. |

## gaiadr4.vari_classifier_result

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `classifier_name` | char |  | meta.title | Classifier name used to produce this result |
| `classifier_best_class_name` | char |  | meta.code.class | Name of the best class from this classifier |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `prob_rrab` | float |  | stat.probability | Classifier probability of source being an RR Lyrae star in fundamental-mode pulsation. |
| `prob_gdor` | float |  | stat.probability | Classifier probability of source being a Gamma Doradus-type star |
| `prob_rs` | float |  | stat.probability | Classifier probability of source being an RS Canum Venaticorum-type star |
| `source_id` | long |  | meta.id;meta.main | Unique source identifier |
| `prob_other` | float |  | stat.probability | Classifier probability of source being some other type, possibly unknown; see documentation for classifier |
| `prob_l` | float |  | stat.probability | Classifier probability of source being a slow, irregular or insufficiently studied variable star |
| `classifier_best_class_prob` | float |  | stat.probability | Probability of the best class from this classifier |
| `prob_galaxy` | float |  | stat.probability | Classifier probability of source being a galaxy |
| `prob_solarlike` | float |  | stat.probability | Classifier probability of source being a star with solar-like variability due to flares, spots, or rotational modulation |
| `prob_acep` | float |  | stat.probability | Classifier probability of source being an anomalous Cepheid |
| `prob_ell` | float |  | stat.probability | Classifier probability of source being a rotating ellipsoidal star |
| `prob_acyg` | float |  | stat.probability | Classifier probability of source being an Alpha Cygni-type star |
| `used_in_training` | boolean |  | meta.code.status | Whether this source was used as a training instance for this classifier |
| `prob_be_gcas` | float |  | stat.probability | Classifier probability of source being a B-type emission line or Gamma Cassiopeiae-type star |
| `prob_cep` | float |  | stat.probability | Classifier probability of source being a Cepheid |
| `prob_s` | float |  | stat.probability | Classifier probability of source being a short timescale variable |
| `prob_ep` | float |  | stat.probability | Classifier probability of source being a star with a transiting planet |
| `prob_sdb` | float |  | stat.probability | Classifier probability of source being a subdwarf B-type variable star, such as V361 Hydrae or V1093 Herculis type |
| `prob_yso` | float |  | stat.probability | Classifier probability of source being a Young Stellar Object |
| `prob_lpv` | float |  | stat.probability | Classifier probability of source being a Long-Period Variable star of type semiregular, omicron Ceti (Mira), Small Amplitude Red Giant, or long secondary period |
| `prob_sn` | float |  | stat.probability | Classifier probability of source being a supernova |
| `prob_ecl` | float |  | stat.probability | Classifier probability of source being an eclipsing binary of type Beta Persei (Algol), Beta Lyrae, or W Ursae Majori |
| `prob_cp` | float |  | stat.probability | Classifier probability of source being a chemically peculiar variable star |
| `prob_sdor` | float |  | stat.probability | Classifier probability of source being an S Doradus-type star |
| `prob_rrd` | float |  | stat.probability | Classifier probability of source being an RR Lyrae star in double-mode pulsation. |
| `prob_cv` | float |  | stat.probability | Classifier probability of source being a cataclysmic variable |
| `prob_t2cep` | float |  | stat.probability | Classifier probability of source being a Type II Cepheid |
| `prob_rr` | float |  | stat.probability | Classifier probability of source being an RR Lyrae star |
| `prob_syst` | float |  | stat.probability | Classifier probability of source being a symbiotic variable star |
| `prob_rv` | float |  | stat.probability | Classifier probability of source being an RV Tauri-type variable star |
| `prob_acv` | float |  | stat.probability | Classifier probability of source being an Alpha2 Canum Venaticorum-type star |
| `prob_dsct_sxphe` | float |  | stat.probability | Classifier probability of source being a Delta Scuti or SX Phoenicis-type star |
| `prob_blazar` | float |  | stat.probability | Classifier probability of source being a blazar |
| `prob_ea_eb` | float |  | stat.probability | Classifier probability of source being a Beta Persei (Algol) or Beta Lyrae-type eclipsing binary |
| `prob_dcep` | float |  | stat.probability | Classifier probability of source being a Delta Cephei-type star (classical Cepheid) |
| `prob_blap` | float |  | stat.probability | Classifier probability of source being a blue large-amplitude pulsator |
| `prob_rcb` | float |  | stat.probability | Classifier probability of source being an R Coronae Borealis-type star |
| `prob_hb` | float |  | stat.probability | Classifier probability of source being a heartbeat star |
| `prob_rrc` | float |  | stat.probability | Classifier probability of source being an RR Lyrae star in first overtone pulsation. |
| `prob_arrd` | float |  | stat.probability | Classifier probability of source being an anomalous double-mode RR Lyrae star |
| `prob_sxari` | float |  | stat.probability | Classifier probability of source being an SX Arietis-type star |
| `prob_spb` | float |  | stat.probability | Classifier probability of source being a slowly pulsating B-type star |
| `prob_ew` | float |  | stat.probability | Classifier probability of source being a W Ursae Majoris-type eclipsing binary |
| `prob_wd` | float |  | stat.probability | Classifier probability of source being a White Dwarf of type ZZ Ceti (DAV, ZZA), V777 Herculis (DBV, ZZB), GW Virginis (DOV, ZZO), or non-pulsating |
| `prob_wr` | float |  | stat.probability | Classifier probability of source being a Wolf-Rayet star |
| `prob_n` | float |  | stat.probability | Classifier probability of source being a nova |
| `prob_agn` | float |  | stat.probability | Classifier probability of source being an Active Galactic Nucleus (including Quasars and Blazars). |
| `prob_m` | float |  | stat.probability | Classifier probability of source being an Omicron Ceti-type star (Mira). |
| `prob_bcep` | float |  | stat.probability | Classifier probability of source being a Beta Cephei-type star |
| `prob_microlensing` | float |  | stat.probability | Classifier probability of source being a star with a microlensing event |
| `prob_zzlep` | float |  | stat.probability | Classifier probability of source being a ZZ Leporis-type star |

## gaiadr4.vari_compact_companion

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `harmonic_model_params_bp` | float | mag | stat.Fourier | BP-band harmonics |
| `harmonic_model_params_rp_error` | float | mag | stat.Fourier | RP-band harmonics errors |
| `harmonic_model_params_bp_error` | float | mag | stat.Fourier | BP-band harmonics errors |
| `harmonic_model_params_rp` | float | mag | stat.Fourier | RP-band harmonics |
| `harmonic_model_params_g_error` | float | mag | stat.Fourier | G-band harmonics errors |
| `harmonic_model_params_g` | float | mag | stat.Fourier | G-band harmonics |
| `mod_min_mass_ratio` | float |  | phys.mass;arith.ratio | Modified minimum mass ratio |
| `t0_bp` | double | d | time.epoch | BP-band reference time |
| `period` | double | d | time.period | Orbital period |
| `alpha` | float |  | stat.fit.param | alpha ellipsoidal coefficient |
| `t0_g` | double | d | time.epoch | G-band reference time |
| `source_id` | long |  | meta.id;meta.main | Unique source identifier |
| `model_mean_g_error` | float | mag | stat.error | Harmonics model mean G-band magnitude error |
| `model_mean_g` | float | mag | phot.mag;stat.mean | Harmonics model mean G-band magnitude |
| `model_mean_rp_error` | float | mag | stat.error | Harmonics model mean RP-band magnitude error |
| `mod_min_mass_ratio_one_sigma` | float |  | phys.mass;arith.ratio | 15.9th percentile modified minimum mass ratio |
| `t0_g_error` | float | d | stat.error;time.epoch | G-band reference time error |
| `model_mean_bp` | float | mag | phot.mag;stat.mean | Harmonics model mean BP-band magnitude |
| `model_mean_rp` | float | mag | phot.mag;stat.mean | Harmonics model mean RP-band magnitude |
| `model_mean_bp_error` | float | mag | stat.error | Harmonics model mean BP-band magnitude error |
| `period_error` | float | d | stat.error;time.period | Orbital period error |
| `t0_rp_error` | float | d | stat.error;time.epoch | RP-band reference time error |
| `mod_min_mass_ratio_three_sigma` | float |  | phys.mass;arith.ratio | 0.135th percentile modified minimum mass ratio |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `t0_bp_error` | float | d | stat.error;time.epoch | BP-band reference time error |
| `t0_rp` | double | d | time.epoch | RP-band reference time |

## gaiadr4.vari_eclipsing_binary

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `model_type` | char |  | meta.code.class | Type of geometrical model of the light curve |
| `sample_classification` | char |  | src.class | String-based sample classification |
| `g_signal_to_noise` | float |  | stat.snr | G-band signal-to-noise estimate of the input data |
| `g_median` | float | mag | phot.mag;stat.median | G-band median magnitude of the input data |
| `geom_model_gaussian1_sigma_error` | float |  | stat.error | Uncertainty on standard deviation [phase] of Gaussian 1 component |
| `derived_primary_ecl_duration_error` | float |  | stat.error;time.duration | Primary eclipse: uncertainty on duration of primary eclipse |
| `derived_primary_ecl_depth` | float | mag | src.var.amplitude | Primary eclipse: depth |
| `reference_time` | double | d | time.epoch | Reference time used for the geometric model fit |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `geom_model_reference_level_error` | float | mag | stat.error;phot.mag;em.opt | Uncertainty on magnitude reference level of geometric model |
| `geom_model_cosine_half_period_amplitude` | float | mag | src.var.amplitude | Amplitude of the cosine component with half the period of the geometric model |
| `geom_model_gaussian2_phase` | float |  | time.phase | Phase of Gaussian 2 component |
| `geom_model_gaussian2_depth` | float | mag | src.var.amplitude | Magnitude depth of Gaussian2 component |
| `geom_model_gaussian1_depth_error` | float | mag | stat.error;src.var.amplitude | Uncertainty on magnitude depth of Gaussian 1 component |
| `frequency_error` | float | d**-1 | stat.error | Uncertainty of frequency |
| `geom_model_gaussian1_phase` | float |  | time.phase | Phase of the Gaussian 1 component |
| `derived_primary_ecl_duration` | float |  | time.duration | Primary eclipse: duration [phase fraction] |
| `geom_model_gaussian1_depth` | float | mag | src.var.amplitude | Magnitude depth of Gaussian 1 component |
| `bp_usable` | boolean |  | meta.code.status | True when photometric BP time series seems usable for modelling |
| `geom_model_gaussian2_phase_error` | float |  | stat.error;time.phase | Uncertainty on phase of Gaussian 2 component |
| `delta_global_ranking_rp_min_g` | float |  | stat.value | RP-G global ranking difference of partial refitted model in RP |
| `derived_secondary_ecl_duration` | float |  | time.duration | Secondary eclipse: duration [phase fraction] |
| `geom_model_gaussian2_sigma_error` | float |  | stat.error | Uncertainty on standard deviation [phase] of Gaussian 2 component |
| `derived_secondary_ecl_depth_error` | float | mag | stat.error;src.var.amplitude | Secondary eclipse: uncertainty on secondary eclipse depth |
| `classification_score` | float |  | stat.value | Input classification score of classifier that was used to select eclipsing binaries to process |
| `derived_primary_ecl_phase_error` | float |  | stat.error;time.phase | Primary eclipse: uncertainty on primary eclipse phase |
| `derived_secondary_ecl_phase` | float |  | time.phase | Secondary eclipse: phase at geometrically second deepest point |
| `source_id` | long |  | meta.id;meta.main | Unique source identifier |
| `num_model_parameters` | short |  | stat.fit.param | Number of free parameters of the geometric model |
| `frequency` | double | d**-1 | src.orbital | Frequency of geometric model of the eclipsing binary light curve |
| `geom_model_cosine_half_period_phase` | float |  | time.phase | Reference phase of the cosine component with half the period of the geometric model |
| `g_skewness` | float |  | stat.value | G-band skewness of the input data |
| `global_ranking` | float |  | stat.param | Number between 0 (worst) and 1 (best) |
| `delta_global_ranking_bp_min_g` | float |  | stat.value | BP-G global ranking difference of partial refitted model in BP |
| `derived_primary_ecl_depth_error` | float | mag | stat.error;src.var.amplitude | Primary eclipse: uncertainty on primary eclipse depth |
| `derived_primary_ecl_phase` | float |  | time.phase | Primary eclipse: phase at geometrically deepest point |
| `derived_secondary_ecl_depth` | float | mag | src.var.amplitude | Secondary eclipse: depth |
| `derived_secondary_ecl_duration_error` | float |  | stat.error;time.duration | Secondary eclipse: uncertainty on secondary eclipse duration |
| `derived_secondary_ecl_phase_error` | float |  | stat.error;time.phase | Secondary eclipse: uncertainty on secondary eclipse phase |
| `frequency_rv_consistency_flag` | short |  | meta.code.status | Flag if the frequency field is consistent with the dominant frequency found in radial velocity |
| `geom_model_cosine_half_period_amplitude_error` | float | mag | stat.error;src.var.amplitude | Uncertainty on amplitude of the cosine component |
| `geom_model_cosine_half_period_phase_error` | float |  | stat.error;time.phase | Uncertainty on reference phase of the cosine component |
| `geom_model_gaussian1_phase_error` | float |  | stat.error;time.phase | Uncertainty on phase of the Gaussian 1 component |
| `geom_model_gaussian1_sigma` | float |  | stat.stdev | Standard deviation [phase] of Gaussian 1 component |
| `geom_model_gaussian2_depth_error` | float | mag | stat.error;src.var.amplitude | Uncertainty on magnitude depth of Gaussian2 component |
| `geom_model_gaussian2_sigma` | float |  | stat.stdev | Standard deviation [phase] of Gaussian 2 component |
| `geom_model_reference_level` | float | mag | phot.mag;em.opt | Magnitude reference level of geometric model |
| `g_num_obs` | short |  | stat.value | G-band number of observations of the input data |
| `reduced_chi2` | float |  | stat.fit.chi2 | Reduced Chi2 of the geometrical model fit |
| `rp_usable` | boolean |  | meta.code.status | True when photometric RP time series seems usable for modelling |

## gaiadr4.vari_flaring_star

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `outliers_time` | double | d | meta.dataset;time | Times at which outliers occurs |
| `segments_end_time` | double | d | meta.dataset;time.end | Times at which segments end |
| `segments_start_time` | double | d | meta.dataset;time.start | Times at which segments start |
| `segments_colour_mag_slope_error` | float |  | stat.error;stat.fit.param | Colour-Magnitude Slope uncertainty in segments |
| `segments_colour_mag_intercept` | float |  | stat.fit.param | Colour-Magnitude Intercept in segments |
| `segments_quiet_bp_mean` | float | mag | phot.mag;em.opt.B | Quiet State BP magnitude in segment |
| `flares_bp_amplitude` | float | mag | src.var.amplitude;em.opt.B | BP Amplitude of flare events |
| `reference_segment` | unsignedByte |  | meta.number | Ordinal number of segments for detected flares |
| `flares_g_amplitude` | float | mag | src.var.amplitude;em.opt | G Amplitude of flare events |
| `segments_quiet_bp_mean_error` | float | mag | stat.error;phot.mag;em.opt.B | Error on quiet state BP magnitude in segment |
| `segments_quiet_rp_mean` | float | mag | phot.mag;em.opt.R | Quiet State RP magnitude in segment |
| `absolute_flux_bp` | float | 'electron'.s**-1 | phot.flux | Absolute fluxes of flares in the BP band |
| `flares_rp_amplitude_error` | float | mag | stat.error;src.var.amplitude;em.opt.R | Error on the RP amplitude of the flare events |
| `relative_flux_rp` | float |  | phot.flux;arith.ratio | Relative fluxes of flares in the RP band |
| `flares_bp_minus_rp_amplitude_error` | float | mag | stat.error;src.var.amplitude;phot.color | BP-RP amplitude uncertainties |
| `flares_rp_amplitude` | float | mag | src.var.amplitude;em.opt.R | RP Amplitude of flare events |
| `flares_g_amplitude_error` | float | mag | stat.error;src.var.amplitude;em.opt | Error on the G amplitude of the flare events |
| `segments_colour_mag_intercept_error` | float |  | stat.error;stat.fit.param | Colour-Magnitude Intercept uncertainty in segments |
| `segments_correlation_significance` | float |  | stat.correlation | Correlation coefficient significance in segments |
| `flares_bp_amplitude_error` | float | mag | stat.error;src.var.amplitude;em.opt.B | Error on the BP amplitude of the flare events |
| `segments_correlation_coefficient` | float |  | stat.correlation | Correlation coefficient in segments |
| `relative_flux_bp` | float |  | phot.flux;arith.ratio | Relative fluxes of flares in the BP band |
| `reference_model` | unsignedByte |  | meta.code.class | Model number used to compute quiet state |
| `relative_flux_g` | float |  | phot.flux;arith.ratio | Relative fluxes of flares in the G band |
| `segments_colour_mag_slope` | float |  | stat.fit.param | Colour-Magnitude Slope in segments |
| `flares_time` | double | d | time | Times at which flares occurred |
| `segments_quiet_g_mean_error` | float | mag | stat.error;phot.mag;em.opt | Error on quiet state G magnitude in segment |
| `segments_quiet_rp_mean_error` | float | mag | stat.error;phot.mag;em.opt.R | Error on quiet state RP magnitude in segment |
| `segments_quiet_g_mean` | float | mag | phot.mag;em.opt | Quiet State G magnitude in segment |
| `flares_bp_minus_rp_amplitude` | float | mag | src.var.amplitude;phot.color | BP-RP amplitudes of the flare events |
| `absolute_flux_rp` | float | 'electron'.s**-1 | phot.flux | Absolute fluxes of flares in the RP band |
| `absolute_flux_g` | float | 'electron'.s**-1 | phot.flux | Absolute fluxes of flares in the G band |
| `source_id` | long |  | meta.id;meta.main | Unique source identifier |
| `num_segments` | short |  | meta.number | Number of segments |
| `num_outliers` | short |  | meta.number | Number of outliers |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `num_flares` | short |  | meta.number | Number of flares detected |

## gaiadr4.vari_gvd_classifier_feature

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `gvd_probability` | float |  | stat.probability | GVD probability |
| `outlier_median_g_fov_pval` | float |  | stat.fit.param | G mag outlier median right-tailed p-value |
| `abbe_mag_g_fov_right_pval` | float |  | stat.fit.param | G mag right-tailed Abbe p-value |
| `iqr_mag_g_fov_pval` | float |  | stat.fit.param | G mag IQR right-tailed p-value |
| `reduced_chi_squared_mag_g_fov_pval` | float |  | stat.fit.goodness | G mag reduced chi-squared right-tailed p-value |
| `stetson_mag_bp_rp_pval` | float |  | stat.fit.param | BP vs RP double-band Stetson right-tailed p-value |
| `non_qso_prob` | float |  | src.var | Non-quasar variability metric |
| `source_id` | long |  | meta.id;meta.main | Unique source identifier |
| `log_std_dev_mag_g_fov` | float |  | stat.stdev;phot.mag | Log10 of the standard deviation of per-FoV G mag |
| `skewness_flux_g_fov_left_pval` | float |  | stat.fit.param | G flux left-tailed skewness p-value |
| `kurtosis_mag_g_fov_right_pval` | float |  | stat.fit.param | G mag right-tailed kurtosis p-value |
| `outlier_median_bp_rp_pval` | float |  | stat.fit.param | BP-RP colour mag outlier median right-tailed p-value |
| `spearman_bp_rp_pval` | float |  | stat.correlation | Spearman rank correlation right-tailed p-value between BP and RP time series |
| `spearman_g_ipd` | float |  | stat.correlation | Spearman rank correlation coefficient between G and IPD time series |
| `abbe_mag_g_fov_left_pval` | float |  | stat.fit.param | G mag left-tailed Abbe p-value |
| `log_std_dev_mag_g_ccd` | float |  | stat.stdev;phot.mag | Log10 of the standard deviation of per-CCD G mag |
| `median_mag_g_fov` | float | mag | phot.mag;stat.median | Median of G magnitudes |
| `skewness_mag_g_fov_left_pval` | float |  | stat.fit.param | G mag left-tailed skewness p-value |
| `std_dev_mag_bp_over_rp` | float |  | stat.stdev;arith.ratio | Ratio of the standard deviations in BP and RP mag |
| `skewness_mag_g_fov_right_pval` | float |  | stat.fit.param | G mag right-tailed skewness p-value |
| `outlier_median_g_rp_pval` | float |  | stat.fit.param | G-RP colour mag outlier median right-tailed p-value |
| `median_mag_rp` | float | mag | phot.mag;stat.median | Median of RP magnitudes |
| `kurtosis_mag_g_fov_left_pval` | float |  | stat.fit.param | G mag left-tailed kurtosis p-value |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `log_qso_var` | float |  | src.var | Quasar variability metric |
| `median_mag_bp_minus_rp` | float | mag | phot.color;stat.median | BP-RP colour mag using the medians of each band |
| `abbe_folded_mag_g_fov` | float |  | stat.fit.param | G-mag folded Abbe value |
| `stetson_mag_g_fov_pval` | float |  | stat.fit.param | G mag single-band Stetson right-tailed p-value |
| `is_primary` | float |  | meta.code.status | Flags photometric processing primary sources |
| `log_range_mag_g_fov` | float |  | stat.fit.param | Log10 of the difference between the highest and the lowest G mag |
| `pearson_bp_rp` | float |  | stat.correlation | Pearson correlation coefficient between BP and RP time series |

## gaiadr4.vari_long_period_variable

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `model_rv_amplitude` | float | km.s**-1 | src.var.amplitude | Amplitude in the Fourier Series model of the radial velocity time series |
| `model_phot_multiband_info` | int |  | meta.number | A four digit integer array indicating a compatible frequency detection in G, RP, BP, RV time series, respectively |
| `model_bp_phase_error` | float |  | stat.error;time.phase | Uncertainty on the phase in the Fourier Series model of the BP time series |
| `model_rv_amplitude_error` | float | km.s**-1 | stat.error;src.var.amplitude | Uncertainty on the amplitude in the Fourier Series model of the radial velocity time series |
| `model_g_phase_error` | float |  | stat.error;time.phase | Uncertainty on the phase in the Fourier Series model of the G FoV time series |
| `model_rp_phase_error` | float |  | stat.error;time.phase | Uncertainty on the phase in the Fourier Series model of the RP time series |
| `model_bp_amplitude_error` | float | mag | stat.error;src.var.amplitude | Uncertainty on the amplitude in the Fourier Series model of the BP time series |
| `model_rp_amplitude_error` | float | mag | stat.error;src.var.amplitude | Uncertainty on the amplitude in the Fourier Series model of the RP time series |
| `model_rv_phase_error` | float |  | stat.error;time.phase | Uncertainty on the phase in the Fourier Series model of the radial velocity time series |
| `model_rp_amplitude` | float | mag | src.var.amplitude | Amplitude in the Fourier Series model of the RP time series |
| `model_bp_amplitude` | float | mag | src.var.amplitude | Amplitude in the Fourier Series model of the BP time series |
| `chemical_type` | char |  | meta.code.class | Character indicating whether it is a O-rich or C-rich star |
| `model_rv_frequency` | double | d**-1 | src.var.pulse | Frequency in the Fourier Series model of the radial velocity time series |
| `model_bp_phase` | float |  | time.phase | Phase in the Fourier Series model of the BP time series |
| `model_rp_phase` | float |  | time.phase | Phase in the Fourier Series model of the RP time series |
| `model_phot_frequency` | double | d**-1 | src.var.pulse | Frequency in the Fourier Series model of the photometric time series (G FoV, RP, BP) |
| `model_g_phase` | float |  | time.phase | Phase in the Fourier Series model of the G FoV time series |
| `model_phot_frequency_error` | float | d**-1 | stat.error;src.var.pulse | Uncertainty on the frequency in the model of the photometric time series (G FoV, RP, BP) |
| `model_g_amplitude` | float | mag | src.var.amplitude | Amplitude in the Fourier Series model of the G FoV time series |
| `model_g_amplitude_error` | float | mag | stat.error;src.var.amplitude | Uncertainty on the amplitude in the Fourier Series model of the G FoV time series |
| `model_rv_frequency_error` | float | d**-1 | stat.error;src.var.pulse | Uncertainty on the frequency in the model of the radial velocity time series |
| `model_rv_phase` | float |  | time.phase | Phase in the Fourier Series model of the radial velocity time series |
| `model_rp_qr5_residuals` | float | mag | stat.fit.residual;phot.mag | Trimmed range of the RP residual time series |
| `model_rp_mean_mag` | float | mag | phot.mag;stat.mean | The constant term in the Fourier Series modeling the RP time series |
| `model_phot_num_frequencies` | short |  | meta.number | Number of frequencies included in the models of the photometric time series (G FoV, RP, BP) |
| `median_wl_rp_maximum` | float |  | em.wl;stat.max | Median of the pseudo-wavelengths of the maximum in RP spectra |
| `median_rp_flux_ratio_max_min` | float |  | phot.flux;arith.ratio | Median of the flux ratio between the highest maximum and the minimum between the two highest maxima |
| `model_g_mean_mag_error` | float | mag | stat.error;phot.mag | Uncertainty on the constant term in the Fourier Series modeling the G FoV time series |
| `model_rv_mean` | float | km.s**-1 | spect.dopplerVeloc;stat.mean | The constant term in the Fourier Series modeling the radial velocity time series |
| `model_g_mean_mag` | float | mag | phot.mag;stat.mean | The constant term in the Fourier Series modeling the G FoV time serie |
| `source_id` | long |  | meta.id;meta.main | Unique source identifier |
| `model_bp_qr5_residuals` | float | mag | stat.fit.residual;phot.mag | Trimmed range of the BP residual time series |
| `model_g_qr5_residuals` | float | mag | stat.fit.residual;phot.mag | Trimmed range of the G FoV residual time series |
| `median_wl_rp_minimum` | float |  | em.wl;stat.min | Median of the pseudo-wavelengths of the minimum in RP spectra located between the two highest maxima |
| `num_rp_spectra_two_valid_maxima` | short |  | meta.number | Number of RP spectra having valid pseudo-wavelength locations of the two highest peaks |
| `median_delta_wl_rp` | float |  | em.wl;stat.median | Median of the pseudo-wavelength separations between the two highest peaks in RP spectra |
| `model_rp_mean_mag_error` | float | mag | stat.error;phot.mag | Uncertainty on the constant term in the Fourier Series modeling the RP time series |
| `model_rv_num_frequencies` | short |  | meta.number | Number of frequencies included in the model of the radial velocity time series |
| `model_bp_mean_mag_error` | float | mag | stat.error;phot.mag | Uncertainty on the constant term in the Fourier Series modeling the BP time series |
| `num_rp_spectra_valid_abbe` | short |  | meta.number | Number of overall valid RP spectra, based on Abbe value |
| `model_reference_time` | float | d | time.epoch | Reference time used in the Fourier Series models of the time series (G FoV, RP, BP, and RV where applicable) |
| `model_bp_mean_mag` | float | mag | phot.mag;stat.mean | The constant term in the Fourier Series modeling the BP time series |
| `median_rp_flux_ratio_max_max` | float |  | phot.flux;arith.ratio | Median of the flux ratio between the two highest maxima |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `model_rv_mean_error` | float | km.s**-1 | stat.error;spect.dopplerVeloc | Uncertainty on the constant term in the Fourier Series modeling the radial velocity time series |
| `model_rv_qr5_residuals` | float | km.s**-1 | stat.fit.residual;spect.dopplerVeloc | Trimmed range of the radial velocity residual time series |
| `score_lpv` | short |  | meta.code.status | A score reflecting the consistency of periodicity detections |

## gaiadr4.vari_microlensing

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `paczynski0_chi2_dof` | float |  | stat.fit.chi2 | Reduced chi square of level 0 Paczynski fit |
| `paczynski2_rp0_error` | float | mag | stat.error;phot.mag;em.opt | Error of RP-band magnitude baseline (level 2) |
| `paczynski3_varpi_source_error` | float | mas | stat.error;pos.parallax | Error of source parallax from astrometric linear model |
| `paczynski2_u0` | double |  | stat.param | Impact parameter (level 2) |
| `paczynski1_fs_g_error` | float |  | stat.error | Error of blending factor in G-band (level 1) |
| `paczynski1_u0_error` | double |  | stat.error | Error of the impact parameter (level 1) |
| `paczynski0_u0` | double |  | stat.param | Impact parameter (level 0) |
| `paczynski3_delta_ra_source_error` | float | mas | stat.error;pos.angDistance | Error of source position offset in RA from astrometric linear model |
| `paczynski2_parallax_north_error` | float |  | stat.error | Error of North component of microlensing parallax (level 2) |
| `paczynski1_rp0_error` | float | mag | stat.error;phot.mag;em.opt.R | Error of RP-band magnitude baseline (level 1) |
| `paczynski2_te` | float | d | time.epoch | Event timescale (level 2) |
| `paczynski2_u0_error` | double |  | stat.error;stat.param | Error of the impact parameter (level 2) |
| `paczynski3_pmra_source_error` | float | mas.yr**-1 | stat.error;pos.pm | Error of source proper motion in RA from astrometric linear model |
| `paczynski1_g0` | float | mag | phot.mag;em.opt | G-band magnitude baseline (level 1) |
| `paczynski2_bp0_error` | float | mag | stat.error;phot.mag;em.opt | Error of BP-band magnitude baseline (level 2) |
| `source_id` | long |  | meta.id;meta.main | Unique source identifier |
| `paczynski1_fs_g` | float |  | stat.param | Blending factor in G-band (level 1) |
| `paczynski2_g0` | float | mag | phot.mag;stat.median | G-band magnitude baseline (level 2) |
| `paczynski3_chi2_dof` | float |  | stat.fit.chi2 | Reduced chi square of level 3 Paczynski linear fit to astrometric data |
| `paczynski2_te_error` | float | d | stat.error;time.epoch | Error of event timescale (level 2) |
| `paczynski0_rp0` | float | mag | phot.mag;em.opt.R | RP-band magnitude baseline (level 0) |
| `paczynski1_u0` | double |  | stat.param | Impact parameter (level 1) |
| `paczynski0_bp0` | float | mag | phot.mag;em.opt.B | BP-band magnitude baseline (level 0) |
| `paczynski1_te_error` | float | d | stat.error;time.epoch | Error of event timescale (level 1) |
| `paczynski3_flag_negative` | boolean |  | meta.code.status | Flag indicating if the negative solution was used in astrometric linear model |
| `paczynski3_pmdec_source` | float | mas.yr**-1 | pos.pm | Source proper motion in Dec from astrometric linear model |
| `paczynski2_parallax_east_error` | float |  | stat.error | Error of East component of microlensing parallax (level 2) |
| `paczynski0_u0_error` | double |  | stat.error | Error of the impact parameter (level 0) |
| `paczynski1_fs_rp` | float |  | stat.param | Blending factor in RP-band (level 1) |
| `paczynski0_te` | float | d | time.epoch | Event timescale (level 0) |
| `paczynski2_tmax` | double | d | time | Time of maximum amplification (level 2) |
| `paczynski1_te` | float | d | time.epoch | Event timescale (level 1) |
| `paczynski0_g0_error` | float | mag | stat.error;phot.mag;em.opt | Error of G-band magnitude baseline (level 0) |
| `paczynski1_fs_bp_error` | float |  | stat.error | Error of blending factor in BP-band (level 1) |
| `paczynski3_pmdec_source_error` | float | mas.yr**-1 | stat.error;pos.pm | Error of source proper motion in Dec from astrometric linear model |
| `paczynski0_te_error` | float | d | stat.error;time.epoch | Error of event timescale (level 0) |
| `paczynski2_parallax_north` | float |  | stat.param | North component of microlensing parallax (level 2) |
| `paczynski3_delta_ra_source` | float | mas | pos.angDistance | Source position offset in RA from astrometric linear model |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `paczynski2_rp0` | float | mag | phot.mag;stat.median | RP-band magnitude baseline (level 2) |
| `paczynski0_tmax_error` | double | d | stat.error | Error of time of maximum amplification (level 0) |
| `paczynski1_chi2` | float |  | stat.fit.chi2 | Chi square of level 1 Paczynski fit |
| `paczynski1_tmax_error` | double | d | stat.error;time | Error of time of maximum amplification (level 1) |
| `paczynski1_bp0_error` | float | mag | stat.error;phot.mag;em.opt.B | Error of BP-band magnitude baseline (level 1) |
| `paczynski0_bp0_error` | float | mag | stat.error;phot.mag;em.opt.B | Error of BP-band magnitude baseline (level 0) |
| `paczynski0_chi2` | float |  | stat.fit.chi2 | Chi square of level 0 Paczynski fit |
| `paczynski0_g0` | float | mag | phot.mag;em.opt | G-band magnitude baseline (level 0) |
| `paczynski0_rp0_error` | float | mag | stat.error;phot.mag;em.opt.R | Error of RP-band magnitude baseline (level 0) |
| `paczynski0_tmax` | double | d | time;stat.max | Time of maximum amplification (level 0) |
| `paczynski1_bp0` | float | mag | phot.mag;em.opt.B | BP-band magnitude baseline (level 1) |
| `paczynski1_chi2_dof` | float |  | stat.fit.chi2 | Reduced chi square of level 1 Paczynski fit |
| `paczynski1_fs_bp` | float |  | stat.param | Blending factor in BP-band (level 1) |
| `paczynski1_fs_rp_error` | float |  | stat.error | Error of blending factor in RP-band (level 1) |
| `paczynski1_g0_error` | float | mag | stat.error;phot.mag;em.opt | Error of G-band magnitude baseline (level 1) |
| `paczynski1_rp0` | float | mag | phot.mag;em.opt.R | RP-band magnitude baseline (level 1) |
| `paczynski1_tmax` | double | d | time;stat.max | Time of maximum amplification (level 1) |
| `paczynski2_bp0` | float | mag | phot.mag;stat.median | BP-band magnitude baseline (level 2) |
| `paczynski2_chi2` | float |  | phot.flux;stat.param | Chi square of level 2 Paczynski fit |
| `paczynski2_chi2_dof` | float |  | stat.error;phot.flux;stat.param | Reduced chi square of level 2 Paczynski fit |
| `paczynski2_g0_error` | float | mag | stat.error;phot.mag;em.opt | Error of G-band magnitude baseline (level 2) |
| `paczynski2_parallax_east` | float |  | stat.param | East component of microlensing parallax (level 2) |
| `paczynski2_t0_parallax` | double | d | stat.param;time.epoch | Moment of time for which the geocentric parallax model was calculated |
| `paczynski2_tmax_error` | double | d | stat.error;time | Error of time of maximum amplification (level 2) |
| `paczynski3_chi2` | float |  | stat.fit.chi2 | Chi square of level 3 Paczynski linear fit to astrometric data |
| `paczynski3_delta_dec_source` | float | mas | pos.angDistance | Source position offset in Dec from astrometric linear model |
| `paczynski3_delta_dec_source_error` | float | mas | stat.error;pos.angDistance | Error of source position offset in Dec from astrometric linear model |
| `paczynski3_einstein_radius` | float | mas | pos.angDistance | Einstein radius from astrometric linear model |
| `paczynski3_einstein_radius_error` | float | mas | stat.error;pos.angDistance | Error of the Einstein radius from astrometric linear model |
| `paczynski3_pmra_source` | float | mas.yr**-1 | pos.pm | Source proper motion in RA from astrometric linear model |
| `paczynski3_varpi_source` | float | mas | pos.parallax | Source parallax from astrometric linear model |

## gaiadr4.vari_planetary_transit

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `transit_period` | double | d | time.period | Most probable transit period |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `source_id` | long |  | meta.id;meta.main | Unique source identifier |
| `transit_depth` | float | mmag | phot.mag;src.var.amplitude | Transit depth |
| `transit_reference_time` | double | d | time | Mid-transit reference time |
| `num_in_transit` | short |  | meta.number | Number of in-transit observations |
| `transit_duration` | float | d | time.duration | Transit duration |

## gaiadr4.vari_pms_oscillator

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `pms_frequencies_g` | double | d**-1 | src.var.pulse | Final frequencies in the G band |
| `pms_frequencies_g_error` | float | d**-1 | stat.error;src.var.pulse | Final frequency errors in the G band |
| `pms_amplitudes_g` | float | mmag | src.var.amplitude | Final amplitudes in the G band |
| `membership_pms_osc` | char |  | src.class | Membership to the classes of PMS Oscillator |
| `pms_amplitudes_g_error` | float | mmag | stat.error;src.var.amplitude | Final amplitude errors in the G band |
| `pms_phases_g` | float | rad | time.phase | Final phases in the G band |
| `pms_phases_g_error` | float | rad | stat.error;time.phase | Final phase errors in the G band |
| `sn_freq_g` | float |  | stat.snr | Signal-To-Noise ratio for frequencies in the G band |
| `num_frequencies` | short |  | meta.number | Number of frequencies stored |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `source_id` | long |  | meta.id;meta.main | Unique source identifier |

## gaiadr4.vari_rad_vel_statistics

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `mean_obs_time_rv` | double | d | time.epoch;stat.mean | Mean observation time for radial velocity transits |
| `abbe_rv` | float |  | spect.dopplerVeloc.opt;stat.param | Abbe value for radial velocity transits |
| `skewness_rv` | float |  | spect.dopplerVeloc.opt;stat.param | Standardized unweighted radial velocity skewness |
| `median_rv` | float | km.s**-1 | spect.dopplerVeloc.opt;stat.median | Median radial velocity |
| `min_rv` | float | km.s**-1 | spect.dopplerVeloc.opt;stat.min | Minimum radial velocity |
| `iqr_rv` | float | km.s**-1 | spect.dopplerVeloc.opt;stat.param | Interquartile range for radial velocity transits |
| `source_id` | long |  | meta.id;meta.main | Unique source identifier |
| `max_rv` | float | km.s**-1 | spect.dopplerVeloc.opt;stat.max | Maximum radial velocity |
| `range_rv` | float | km.s**-1 | spect.dopplerVeloc.opt;arith.diff | Difference between the highest and lowest radial velocity transits |
| `trimmed_range_rv` | float | km.s**-1 | spect.dopplerVeloc.opt;arith.diff | Trimmed difference between the highest and lowest radial velocity transits |
| `std_dev_rv` | float | km.s**-1 | stat.stdev;spect.dopplerVeloc.opt | Square root of the unweighted radial velocity variance |
| `mean_rv` | float | km.s**-1 | spect.dopplerVeloc.opt;stat.mean | Mean radial velocity |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `mad_rv` | float | km.s**-1 | spect.dopplerVeloc.opt;stat.param | Median Absolute Deviation (MAD) for radial velocity transits |
| `kurtosis_rv` | float |  | spect.dopplerVeloc.opt;stat.param | Standardized unweighted radial velocity kurtosis |
| `num_selected_rv` | short |  | meta.number | Total number of radial velocity transits selected for variability analysis |
| `outlier_median_rv` | float |  | stat.fit.param | Greatest absolute deviation from the radial velocity median normalized by the error |
| `std_dev_over_rms_err_rv` | float |  | stat.snr | Signal-to-Noise radial velocity estimate |
| `stetson_rv` | float |  | src.var.index | Stetson radial velocity variability index |
| `time_duration_rv` | float | d | time.duration | Time duration of the time series for radial velocity transits |

## gaiadr4.vari_rotation_modulation

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `outliers_time` | double | d | meta.dataset;time | Times at which outliers occurs |
| `segments_start_time` | double | d | meta.dataset;time.start | Times at which segments start |
| `segments_end_time` | double | d | meta.dataset;time.end | Times at which segments end |
| `segments_rotation_period` | double | d | phys.veloc.rotat;time.period | Rotation period in segment |
| `segments_bp_rp_slope_error` | float |  | stat.error | Error on slope of regression fit of RP vs BP magnitudes in the segment |
| `segments_g_chi_square` | float |  | stat.fit.chi2 | Array of chisquares for linear models (G band) |
| `segments_bp_cos_term_error` | float | mag | stat.error | Errors on cosine terms in the BP band |
| `segments_g_sin_term` | float | mag | stat.fit.param | Coefficient of sine term of linear fit in segment in the G band |
| `segments_rp_activity_index_error` | float | mag | stat.error;src.var.amplitude | error on Activity index in segment (computed in RP band) |
| `segments_g_sin_term_error` | float | mag | stat.error | Errors on sine terms in the G band |
| `segments_bp_sin_term` | float | mag | stat.fit.param | Coefficient of sine term of linear fit in segment in the BP band |
| `segments_rp_a0_term_error` | float | mag | stat.error | Errors on constant terms in the RP band |
| `segments_bp_rp_slope` | float |  | stat.fit.param | Slope of regression fit of RP vs BP magnitudes in the segment |
| `segments_rp_cos_term_error` | float | mag | stat.error | Errors on cosine terms in the RP band |
| `segments_bp_a0_term_error` | float | mag | stat.error | Errors on constant terms in the BP band |
| `segments_g_cos_term_error` | float | mag | stat.error | Errors on cosine terms in the G band |
| `segments_rotation_period_fap` | float |  | stat.probability | FAP on rotation period in segment |
| `segments_g_cos_term` | float | mag | stat.fit.param | Coefficient of cosine term of linear fit in segment in the G band |
| `segments_bp_activity_index` | float | mag | src.var.amplitude | Activity Index in segment (computed in BP band) |
| `segments_colour_mag_intercept_error` | float |  | stat.error;stat.fit.param | Colour-Magnitude Intercept uncertainty in segments |
| `segments_bp_rp_corr_signif` | float |  | stat.fit.param | Significance associated with Pearson coefficient |
| `segments_g_a0_term` | float | mag | stat.fit.param | Constant term (A0) of linear fit in segment in the G band |
| `segments_rp_sin_term_error` | float | mag | stat.error | Errors on sine terms in the RP band |
| `segments_bp_chi_square` | float |  | stat.fit.chi2 | Array of chisquares for linear models (BP band) |
| `segments_rp_unspotted` | float | mag | phot.mag;em.opt.R | The unspotted RP mag in segment |
| `segments_rp_chi_square` | float |  | stat.fit.chi2 | Array of chisquares for linear models (RP band) |
| `segments_g_unspotted_error` | float | mag | stat.error;phot.mag;em.opt | The unspotted G mag uncertainties in segment |
| `segments_bp_unspotted` | float | mag | phot.mag;em.opt.B | The unspotted BP mag in segment |
| `segments_g_a0_term_error` | float | mag | stat.error | Errors on constant terms in the G band |
| `segments_bp_cos_term` | float | mag | stat.fit.param | Coefficient of cosine term of linear fit in segment in the BP band |
| `segments_correlation_significance` | float |  | stat.correlation | Correlation coefficient significance in segments |
| `segments_rp_activity_index` | float | mag | src.var.amplitude | Activity Index in segment (computed in RP band) |
| `segments_bp_unspotted_error` | float | mag | stat.error;phot.mag;em.opt.B | The unspotted BP mag uncertainties in segment |
| `segments_correlation_coefficient` | float |  | stat.correlation | Correlation coefficient in segments |
| `segments_bp_rp_intercept_error` | float | mag | stat.error | Error on intercept of regression fit of RP vs BP magnitudes in the segment |
| `segments_g_activity_index` | float | mag | src.var.amplitude | Activity Index in segment (computed in G band) |
| `segments_bp_a0_term` | float | mag | stat.fit.param | Constant term (A0) of linear fit in segment in the BP band |
| `segments_bp_activity_index_error` | float | mag | stat.error;src.var.amplitude | error on Activity index in segment (computed in BP band) |
| `segments_bp_rp_corr_coeff` | float |  | stat.correlation | Pearson coefficient between BP and RP in segment |
| `segments_bp_rp_intercept` | float | mag | stat.fit.param | Intercept of regression fit of RP vs BP magnitudes in the segment |
| `segments_bp_sin_term_error` | float | mag | stat.error | Errors on sine terms in the BP band |
| `segments_colour_mag_intercept` | float |  | stat.fit.param | Colour-Magnitude Intercept in segments |
| `segments_colour_mag_slope` | float |  | stat.fit.param | Colour-Magnitude Slope in segments |
| `segments_colour_mag_slope_error` | float |  | stat.error;stat.fit.param | Colour-Magnitude Slope uncertainty in segments |
| `segments_g_activity_index_error` | float | mag | stat.error;src.var.amplitude | error on Activity index in segment (computed in G band) |
| `segments_g_unspotted` | float | mag | phot.mag;em.opt | The unspotted G mags in segment |
| `segments_model_reference_time` | double | d | time.epoch | Time used as reference time for the period search procedure in the segment |
| `segments_rotation_period_error` | float | d | stat.error;phys.veloc.rotat;time.period | Rotation period uncertainty in segment |
| `segments_rp_a0_term` | float | mag | stat.fit.param | Constant term (A0) of linear fit in segment in the RP band |
| `segments_rp_cos_term` | float | mag | stat.fit.param | Coefficient of cosine term of linear fit in segment in the RP band |
| `segments_rp_sin_term` | float | mag | stat.fit.param | Coefficient of sine term of linear fit in segment in the RP band |
| `segments_rp_unspotted_error` | float | mag | stat.error;phot.mag;em.opt.R | The unspotted RP mag uncertainties in segment |
| `best_rotation_period` | double | d | phys.veloc.rotat;time.period | Best rotation period |
| `max_fit_amplitude` | float | mag | phot.mag;stat.max | Maximum amplitude among all sinusoids fitted to individual segments |
| `rv_period` | float | d | time.period | Period detected in the radial velocity time series |
| `g_unspotted` | float | mag | phot.mag;em.opt | Unspotted G mag |
| `bp_unspotted_error` | float | mag | stat.error;phot.mag;em.opt.B | Unspotted BP mag uncertainty |
| `min_chi_square` | float |  | stat.fit.chi2;stat.min | Minimum value of the chi-square statistics among all segments |
| `min_phase_coverage` | float |  | time.phase;stat.min | Minimum phase coverage among all valid segments |
| `rv_period_fap` | double |  | stat.probability | FAP associated with period from the radial velocity time series |
| `cycle_period_error` | float | d | stat.error;time.period | Error associated with the period from the stellar cycle |
| `num_segments` | short |  | meta.number | Number of segments |
| `g_unspotted_error` | float | mag | stat.error;em.opt;phot.mag | Unspotted G mag uncertainty |
| `rp_unspotted` | float | mag | phot.mag;em.opt.R | Unspotted RP mag |
| `source_id` | long |  | meta.id;meta.main | Unique source identifier |
| `max_chi_square` | float |  | stat.fit.chi2;stat.max | Maximum value of the chi-square statistics  among all valid segments |
| `bp_unspotted` | float | mag | phot.mag;em.opt.B | Unspotted BP mag |
| `max_activity_index_g` | float | mag | src.var.amplitude | The maximum Activity Index in the G band |
| `min_fit_amplitude` | float | mag | phot.mag;stat.min | Minimum amplitude among all sinusoids fitted to individual segments |
| `min_residuals_over_amplitude` | float |  | stat.fit.residual;stat.min | Minimum value of residuals over amplitude among all valid segments |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `cycle_period` | float | d | time.period | Period of the stellar cycle |
| `best_rotation_period_error` | float | d | stat.error;phys.veloc.rotat;time.period | Error on best rotation period |
| `best_rotation_period_fap` | double |  | stat.probability | Fap associated with the best rotation period |
| `cycle_period_fap` | double |  | stat.probability | FAP associated with the period from the stellar cycle |
| `max_activity_index_g_error` | float | mag | stat.error;src.var.amplitude | Error on maximum activity index in the G band |
| `max_phase_coverage` | float |  | time.phase;stat.max | Maximum phase coverage among all valid segments |
| `max_residuals_over_amplitude` | float |  | stat.fit.residual;stat.max | Maximum value of residuals over amplitude among all valid segments |
| `mean_fit_amplitude` | float | mag | phot.mag;stat.mean | Mean amplitude among all sinusoids fitted to individual segments |
| `num_outliers` | short |  | meta.number | Number of outliers |
| `num_valid_segments` | short |  | meta.number | Number of segments considered valid for deriving the best rotation period |
| `rp_unspotted_error` | float | mag | stat.error;phot.mag;em.opt.R | Unspotted RP mag uncertainty |
| `rv_period_error` | float | d | stat.error;time.period | Error associated with the period from the radial velocity time series |

## gaiadr4.vari_rrlyrae

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `fund_freq1_harmonic_phase_grvs_error` | float | rad | stat.error | Errors of the phases of the Fourier model for the first frequency in the Grvs band |
| `fund_freq1_harmonic_ampl_rv_error` | float | km.s**-1 | stat.error | Errors of the amplitudes of the Fourier model for the first frequency of the radial velocity curve |
| `fund_freq1_harmonic_ampl_g_error` | float | mag | stat.error | Errors of the amplitudes of the Fourier model for the first frequency in the G band |
| `best_classification` | char |  | meta.code.class;src.class | Best RR Lyrae classification estimate out of (RRC, RRAB, RRD) |
| `fund_freq1_harmonic_phase_grvs` | float | rad | stat.Fourier | Phases of the Fourier model for the first frequency in the Grvs band |
| `fund_freq1_harmonic_phase_rv` | float | rad | stat.Fourier | Phases of the Fourier model for the first frequency of the radial velocity curve |
| `fund_freq1_harmonic_ampl_grvs_error` | float | mag | stat.error | Errors of the amplitudes of the Fourier model for the first frequency in the Grvs band |
| `fund_freq1_harmonic_phase_rv_error` | float | rad | stat.error | Errors of the phases of the Fourier model for the first frequency of the radial velocity curve |
| `fund_freq1_harmonic_phase_g` | float | rad | stat.Fourier | Phases of the Fourier model for the first frequency in the G band |
| `fund_freq1_harmonic_ampl_grvs` | float | mag | src.var.amplitude | Amplitudes of the Fourier model for the first frequency in the Grvs band |
| `fund_freq1_harmonic_ampl_rv` | float | km.s**-1 | src.var.amplitude | Amplitudes of the Fourier model for the first frequency of the radial velocity curve |
| `fund_freq1_harmonic_ampl_g` | float | mag | src.var.amplitude | Amplitudes of the Fourier model for the first frequency in the G band |
| `fund_freq1_harmonic_phase_g_error` | float | rad | stat.error | Errors of the phases of the Fourier model for the first frequency in the G band |
| `epoch_rv` | double | d | time.epoch;stat.min | Epoch of the minimum of the radial velocity curve |
| `epoch_rp` | double | d | time.epoch;stat.max | Epoch of the maximum of the light curve in the RP band |
| `epoch_g` | double | d | time.epoch;stat.max | Epoch of the maximum of the light curve in the G band |
| `epoch_bp` | double | d | time.epoch;stat.max | Epoch of the maximum of the light curve in the BP band |
| `epoch_grvs` | double | d | time.epoch;stat.max | Epoch of the maximum of the light curve in the Grvs band |
| `num_harmonics_for_p1_grvs` | short |  | meta.number | Number of harmonics used to model the first periodicity of the Grvs-band light curve |
| `num_harmonics_for_p2_g` | short |  | meta.number | Number of harmonics used to model the second periodicity of the G-band light curve |
| `r31_g` | float |  | stat.Fourier | Fourier decomposition parameter A3/A1 (for G band) |
| `r31_rv_error` | float |  | stat.error | Uncertainty on the parameter A3/A1 (for radial velocity curve) |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `r31_grvs` | float |  | stat.Fourier | Fourier decomposition parameter A3/A1 (for Grvs band) |
| `phi21_rv_error` | float | rad | stat.error | Uncertainty on the parameter phi2 - 2*phi1 (for radial velocity curve) |
| `epoch_g_error` | float | d | stat.error;time.epoch | Uncertainty on the epoch of the maximum in the G band |
| `num_harmonics_for_p2_rv` | short |  | meta.number | Number of harmonics used to model the second periodicity of the radial velocity curve |
| `uniformity_index_rp` | float |  | meta.number | Uniformity index in the RP band |
| `int_average_rp` | float | mag | phot.mag;em.opt | Intensity-averaged magnitude in the RP band |
| `zp_mag_grvs` | float | mag | phot.calib;em.opt.I | Zero point (mag) of the final model of the Grvs band light curve |
| `lc_quality_flag_grvs` | float |  | meta.number | Photometry quality flags for the Grvs band |
| `reference_time_rp` | double | d | time.epoch | Reference time of the Fourier modelled RP-band light curve |
| `int_average_bp_error` | float | mag | stat.error;phot.mag | Uncertainty on intensity-average magnitude in the BP band |
| `uniformity_index_bp` | float |  | meta.number | Uniformity index in the BP band |
| `lc_quality_flag_bp` | float |  | meta.number | Photometry quality flags for the BP band |
| `peak_to_peak_rv` | float | km.s**-1 | spect.dopplerVeloc;stat.param | Peak-to-peak amplitude of the radial velocity curve |
| `peak_to_peak_g_error` | float | mag | stat.error;src.var.amplitude;em.opt | Uncertainty on the peak-to-peak amplitude in the G band |
| `reference_time_rv` | double | d | time.epoch | Reference time of the Fourier modelled radial velocity curve |
| `int_average_bp` | float | mag | phot.mag;em.opt | Intensity-averaged magnitude in the BP band |
| `num_harmonics_for_p1_g` | short |  | meta.number | Number of harmonics used to model the first periodicity of the G-band light curve |
| `epoch_grvs_error` | float | d | stat.error;time.epoch | Uncertainty on the epoch of the maximum in the Grvs band |
| `r21_grvs` | float |  | stat.Fourier | Fourier decomposition parameter A2/A1 (for Grvs band) |
| `average_rv` | float | km.s**-1 | spect.dopplerVeloc;stat.mean | Mean radial velocity |
| `metallicity_error` | float | 'dex' | stat.error;phys.abund.Z | Uncertainty of the metallicity parameter |
| `num_clean_epochs_bp` | short |  | meta.number | Number of BP epochs used in the fitting algorithm |
| `r21_grvs_error` | float |  | stat.error | Uncertainty on the parameter A2/A1 (for Grvs band) |
| `phi21_grvs_error` | float | rad | stat.error | Uncertainty on the parameter phi2 - 2*phi1 (for Grvs band) |
| `peak_to_peak_grvs` | float | mag | src.var.amplitude;em.opt | Peak-to-peak amplitude of the Grvs band light curve |
| `epoch_bp_error` | float | d | stat.error;time.epoch | Uncertainty on the epoch of the maximum in the BP band |
| `fund_freq1_error` | float | d**-1 | stat.Fourier | Error of the first frequency of the non-linear Fourier modelling |
| `phi_rise` | float |  | stat.value | Parameter measuring the skewness of the light curve |
| `num_clean_epochs_grvs` | short |  | meta.number | Number of Grvs epochs used in the fitting algorithm |
| `zp_mag_rp` | float | mag | phot.calib;em.opt.R | Zero point (mag) of the final model of the RP band light curve |
| `phi21_grvs` | float | rad | stat.Fourier | Fourier decomposition parameter phi2 - 2*phi1 (for Grvs band) |
| `zp_mag_g` | float | mag | phot.calib;em.opt | Zero point (mag) of the final model of the G band light curve |
| `num_harmonics_for_p1_rv` | short |  | meta.number | Number of harmonics used to model the first periodicity of the radial velocity curve |
| `mass_error` | float | solMass | stat.error;phys.mass | Error on the mass of the star |
| `reference_time_g` | double | d | time.epoch | Reference time of the Fourier modelled G-band light curve |
| `fund_freq2` | double | d**-1 | stat.Fourier | Second frequency of the non-linear Fourier modelling in the G band |
| `peak_to_peak_rp` | float | mag | src.var.amplitude | Peak-to-peak amplitude of the RP band light curve |
| `epoch_rp_error` | float | d | stat.error;time.epoch | Uncertainty on the epoch of the maximum in the RP band |
| `num_clean_epochs_rv` | short |  | meta.number | Number of radial velocity epochs used in the fitting algorithm |
| `peak_to_peak_rp_error` | float | mag | stat.error;src.var.amplitude | Uncertainty on the peak-to-peak amplitude in the RP band |
| `uniformity_index_g` | float |  | meta.number | Uniformity index in the G band |
| `phi31_grvs_error` | float | rad | stat.error | Uncertainty on the parameter phi3 - 3*phi1 (for Grvs band) |
| `fund_freq1` | double | d**-1 | stat.Fourier | First frequency of the non-linear Fourier modelling |
| `pf_error` | float | d | stat.error;time.period | Uncertainty of the pf period |
| `r31_rv` | float |  | stat.Fourier | Fourier decomposition parameter A3/A1 (for radial velocity curve) |
| `peak_to_peak_g` | float | mag | src.var.amplitude;em.opt | Peak-to-peak amplitude of the G band light curve |
| `rv_quality_flag` | float |  | meta.number | Quality flags for the radial velocity |
| `reference_time_bp` | double | d | time.epoch | Reference time of the Fourier modelled BP-band light curve |
| `num_harmonics_for_p2_grvs` | short |  | meta.number | Number of harmonics used to model the second periodicity of the Grvs-band light curve |
| `peak_to_peak_bp` | float | mag | src.var.amplitude | Peak-to-peak amplitude of the BP band light curve |
| `r21_g_error` | float |  | stat.error | Uncertainty on the r21 parameter A2/A1 (for G band) |
| `peak_to_peak_grvs_error` | float | mag | stat.error;src.var.amplitude;em.opt | Uncertainty on the peak-to-peak amplitude in the Grvs band |
| `source_id` | long |  | meta.id;meta.main | Unique source identifier |
| `uniformity_index_grvs` | float |  | meta.number | Uniformity index in the Grvs band |
| `r21_rv_error` | float |  | stat.error | Uncertainty on the parameter A2/A1 (for radial velocity curve) |
| `average_rv_error` | float | km.s**-1 | stat.error;spect.dopplerVeloc;stat.mean | Uncertainty on the mean radial velocity |
| `phi31_rv_error` | float | rad | stat.error | Uncertainty on the parameter phi3 - 3*phi1 (for radial velocity curve) |
| `lc_quality_flag_rp` | float |  | meta.number | Photometry quality flags for the RP band |
| `p1_o` | double | d | src.var;time.period | Period corresponding to the first overtone pulsation mode in the G-band time series |
| `phi31_rv` | float | rad | stat.Fourier | Fourier decomposition parameter phi3 - 3*phi1 (for radial velocity curve) |
| `blazhko_flag` | boolean |  | meta.record | Flag for the occurrence of the Blazhko effect |
| `reference_time_grvs` | double | d | time.epoch | Reference time of the Fourier modelled Grvs-band light curve |
| `int_average_grvs` | float | mag | phot.mag;em.opt | Intensity-averaged magnitude in the Grvs band |
| `g_absorption` | float | mag | phys.absorption.gal | Interstellar absorption in the G band |
| `phi31_g_error` | float | rad | stat.error | Uncertainty on the phi31 parameter in the G band: phi3 - 3*phi1 (for G band) |
| `uniformity_index_rv` | float |  | meta.number | Uniformity index in the radial velocity time series |
| `pf` | double | d | src.var;time.period | Period corresponding to the fundamental pulsation mode in the G-band time series |
| `zp_mag_bp` | float | mag | phot.calib;em.opt.B | Zero point (mag) of the final model of the BP band light curve |
| `p1_o_error` | float | d | stat.error;time.period | Uncertainty of the first overtone period |
| `g_absorption_error` | float | mag | stat.error;phys.absorption.gal | Error on the interstellar absorption in the G band |
| `r21_rv` | float |  | stat.Fourier | Fourier decomposition parameter A2/A1 (for radial velocity curve) |
| `int_average_grvs_error` | float | mag | stat.error;phot.mag;em.opt | Uncertainty on intensity-average magnitude in the Grvs band |
| `phi21_g` | float | rad | stat.Fourier | Fourier decomposition parameter phi2 - 2*phi1 (for G band) |
| `num_clean_epochs_g` | short |  | meta.number | Number of G FoV epochs used in the fitting algorithm |
| `phi31_g` | float | rad | stat.Fourier | Fourier decomposition parameter phi3 - 3*phi1 (for G band) |
| `fund_freq2_error` | float | d**-1 | stat.Fourier | Error of the second frequency of the non-linear Fourier modelling in the G band |
| `num_clean_epochs_rp` | short |  | meta.number | Number of RP epochs used in the fitting algorithm |
| `int_average_g` | float | mag | phot.mag;em.opt | Intensity-averaged magnitude in the G band |
| `int_average_rp_error` | float | mag | stat.error;phot.mag | Uncertainty on intensity-average magnitude in the RP band |
| `mass` | float | solMass | phys.mass | Mass of the star |
| `peak_to_peak_rv_error` | float | km.s**-1 | stat.error | Uncertainty on the peak-to-peak amplitude in the radial velocity curve |
| `r21_g` | float |  | stat.Fourier | Fourier decomposition parameter A2/A1 (for G band) |
| `r31_grvs_error` | float |  | stat.error | Uncertainty on the parameter A3/A1 (for Grvs band) |
| `phi21_rv` | float | rad | stat.Fourier | Fourier decomposition parameter phi2 - 2*phi1 (for radial velocity curve) |
| `epoch_rv_error` | float | d | stat.error;time.epoch | Uncertainty on the epoch of the maximum in the radial velocity curve |
| `int_average_g_error` | float | mag | stat.error;phot.mag;em.opt | Uncertainty on the intensity-average magnitude in the G band |
| `lc_quality_flag_g` | float |  | meta.number | Photometry quality flags for the G band |
| `peak_to_peak_bp_error` | float | mag | stat.error;src.var.amplitude | Uncertainty on the peak-to-peak amplitude in the BP band |
| `phi21_g_error` | float | rad | stat.error | Uncertainty on the phi21 parameter in the G band: phi2 - 2*phi1 (for G band) |
| `phi31_grvs` | float | rad | stat.Fourier | Fourier decomposition parameter phi3 - 3*phi1 (for Grvs band) |
| `r31_g_error` | float |  | stat.error | Uncertainty on the r31 parameter A3/A1 (for G band) |
| `zp_rv` | float | km.s**-1 | spect.dopplerVeloc | Zero point (km/s) of the final model of the radial velocity curve |
| `metallicity` | float | 'dex' | phys.abund.Z | Metallicity of the star from the Fourier parameters of the light curve |

## gaiadr4.vari_short_timescale

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `variogram_char_timescales` | float | d | time | Characteristic timescale(s) of variability |
| `variogram_values` | double | mag**2 | stat.value | Variogram values associated with the characteristic timescale(s) of variability |
| `variogram_num_points` | short |  | meta.number | Number of selected timescale(s) derived from the variogram |
| `frequency` | double | d**-1 | src.var.pulse | Frequency search result for either G CCD, G FoV, BP or RP photometry |
| `amplitude_estimate` | float | mag | src.var.amplitude;phot.mag;em.opt | Amplitude estimate of all per-CCD G-band photometry (95th quantile - 5th quantile) |
| `mean_of_fov_abbe_values` | float |  | stat.value | Mean of per-FoV Abbe values derived from per-CCD G-band photometry |
| `source_id` | long |  | meta.id;meta.main | Unique source identifier |
| `number_of_fov_transits` | short |  | meta.number | Number of FoV transits with more than 7 CCD measurements after time series cleaning |
| `solution_id` | long |  | meta.version | Solution Identifier |

## gaiadr4.vari_summary

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `mean_obs_time_g_fov` | double | d | time.epoch;stat.mean | Mean observation time for G FoV transits |
| `mean_obs_time_grvs` | double | d | time.epoch;stat.mean | Mean observation time for Grvs transits |
| `mean_mag_rp` | float | mag | phot.mag;stat.mean | Mean RP magnitude |
| `mean_obs_time_rp` | double | d | time.epoch;stat.mean | Mean observation time for RP observations |
| `mean_obs_time_bp` | double | d | time.epoch;stat.mean | Mean observation time for BP observations |
| `mean_obs_time_gccd` | double | d | time.epoch;stat.mean | Mean observation time for G CCD |
| `in_vari_short_timescale` | boolean |  | meta.record | Source is present in the variability table of short timescales |
| `in_vari_unsupervised` | boolean |  | meta.record | Source is present in the variability table of unsupervised classification |
| `in_vari_cepheid` | boolean |  | meta.record | Source is present in the variability table of Cepheids |
| `stetson_mag_grvs` | float |  | src.var.index | Stetson Grvs variability index |
| `range_mag_gccd` | float | mag | phot.mag;em.opt;arith.diff | Difference between the highest and lowest G CCD magnitudes |
| `in_vari_flaring_star` | boolean |  | meta.record | Source is present in the variability table of flaring stars |
| `iqr_mag_rp` | float | mag | stat.value;phot.mag;em.opt.R | Interquartile RP magnitude range |
| `mean_mag_grvs` | float | mag | phot.mag;stat.mean | Mean Grvs magnitude |
| `in_vari_yso` | boolean |  | meta.record | Source is present in the variability table of young stellar objects |
| `in_vari_long_period_variable` | boolean |  | meta.record | Source is present in the variability table of long-period variables |
| `pearson_mag_g_rp` | float |  | stat.correlation | Pearson correlation coefficient between G FoV and RP time series |
| `mean_mag_bp` | float | mag | phot.mag;stat.mean | Mean BP magnitude |
| `abbe_mag_rp` | float |  | stat.value;phot.mag;em.opt.R | Abbe value for RP observations |
| `min_mag_rp` | float | mag | phot.mag;stat.min | Minimum RP magnitude |
| `median_mag_bp` | float | mag | phot.mag;stat.median | Median BP magnitude |
| `iqr_mag_grvs` | float | mag | stat.value;phot.mag;em.opt | Interquartile range for Grvs transits |
| `in_vari_planetary_transit` | boolean |  | meta.record | Source is present in the variability table of planetary transits |
| `mad_mag_rp` | float | mag | stat.value;phot.mag;em.opt.R | Median Absolute Deviation (MAD) for RP observations |
| `std_dev_over_rms_err_mag_rp` | float |  | stat.snr | Signal-to-Noise RP estimate |
| `time_duration_rp` | float | d | time.duration | Time duration of the RP time series |
| `spearman_g_bp` | float |  | stat.correlation | Spearman rank correlation coefficient between G and BP time series |
| `std_dev_over_rms_err_mag_bp` | float |  | stat.snr | Signal-to-Noise BP estimate |
| `outlier_median_g_fov` | float |  | stat.fit.param | Greatest absolute deviation from the G FoV median normalized by the error |
| `in_vari_pms_oscillator` | boolean |  | meta.record | Source is present in the variability table of pre-main-sequence oscillators |
| `kurtosis_mag_rp` | float |  | stat.value;phot.mag;em.opt.R | Standardized unweighted RP magnitude kurtosis |
| `skewness_mag_grvs` | float |  | stat.value;phot.mag;em.opt | Standardized unweighted Grvs magnitude skewness |
| `in_vari_gvd_classifier_feature` | boolean |  | meta.record | Source is present in the variability table of GVD classifier features |
| `time_duration_bp` | float | d | time.duration | Time duration of the BP time series |
| `kurtosis_flux_g_fov` | float |  | stat.value;phot.flux;em.opt | Standardized unweighted G FoV flux kurtosis |
| `median_mag_gccd` | float | mag | phot.mag;stat.median | Median G CCD magnitude |
| `mad_mag_gccd` | float | mag | stat.value;phot.mag;em.opt | Median Absolute Deviation (MAD) for G CCD |
| `std_dev_mag_g_fov` | float | mag | stat.stdev;phot.mag;em.opt | Square root of the unweighted G FoV magnitude variance |
| `stetson_mag_g_rp` | float |  | src.var.index | Two-band (G FoV and RP) Stetson variability index |
| `abbe_mag_g_fov` | float |  | stat.value;phot.mag;em.opt | Abbe value for G FoV transits |
| `outlier_median_rp` | float |  | stat.fit.param | Greatest absolute deviation from the RP median normalized by the error |
| `mad_mag_grvs` | float | mag | stat.value;phot.mag;em.opt | Median Absolute Deviation (MAD) for Grvs transits |
| `max_mag_gccd` | float | mag | phot.mag;stat.max | Maximum G CCD magnitude |
| `mad_mag_g_fov` | float | mag | stat.value;phot.mag;em.opt | Median Absolute Deviation (MAD) for G FoV transits |
| `median_mag_grvs` | float | mag | phot.mag;stat.median | Median Grvs magnitude |
| `outlier_median_grvs` | float |  | stat.fit.param | Greatest absolute deviation from the Grvs median normalized by the error |
| `min_mag_grvs` | float | mag | phot.mag;stat.min | Minimum Grvs magnitude |
| `kurtosis_mag_bp` | float |  | stat.value;phot.mag;em.opt.B | Standardized unweighted BP magnitude kurtosis |
| `time_duration_grvs` | float | d | time.duration | Time duration of the time series for Grvs transits |
| `num_selected_rp` | short |  | meta.number | Total number of RP observations selected for variability analysis |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `iqr_mag_gccd` | float | mag | stat.value;phot.mag;em.opt | Interquartile range for G CCD |
| `kurtosis_mag_gccd` | float |  | stat.value;phot.mag;em.opt | Standardized unweighted G CCD magnitude kurtosis |
| `trimmed_range_mag_bp` | float | mag | phot.mag;em.opt.B;arith.diff | Trimmed difference between the highest and lowest BP magnitudes |
| `num_selected_grvs` | short |  | meta.number | Total number of Grvs transits selected for variability analysis |
| `kurtosis_mag_g_fov` | float |  | stat.value;phot.mag;em.opt | Standardized unweighted G FoV magnitude kurtosis |
| `kurtosis_flux_rp` | float |  | stat.value;phot.flux;em.opt.R | Standardized unweighted RP flux kurtosis |
| `abbe_mag_bp` | float |  | stat.value;phot.mag;em.opt.B | Abbe value for BP observations |
| `iqr_mag_bp` | float | mag | stat.value;phot.mag;em.opt.B | Interquartile BP magnitude range |
| `iqr_mag_g_fov` | float | mag | stat.value;phot.mag;em.opt | Interquartile range for G FoV transits |
| `std_dev_mag_grvs` | float | mag | stat.stdev;phot.mag;em.opt | Square root of the unweighted Grvs magnitude variance |
| `std_dev_over_rms_err_mag_g_fov` | float |  | stat.snr | Signal-to-Noise G FoV estimate |
| `skewness_flux_rp` | float |  | stat.value;phot.flux;em.opt.R | Standardized unweighted RP flux skewness |
| `mad_mag_bp` | float | mag | stat.value;phot.mag;em.opt.B | Median Absolute Deviation (MAD) for BP observations |
| `max_mag_rp` | float | mag | phot.mag;stat.max | Maximum RP magnitude |
| `max_mag_bp` | float | mag | phot.mag;stat.max | Maximum BP magnitude |
| `skewness_mag_gccd` | float |  | stat.value;phot.mag;em.opt | Standardized unweighted G CCD magnitude skewness |
| `skewness_mag_g_fov` | float |  | stat.value;phot.mag;em.opt | Standardized unweighted G FoV magnitude skewness |
| `kurtosis_flux_bp` | float |  | stat.value;phot.flux;em.opt.B | Standardized unweighted BP flux kurtosis |
| `min_mag_g_fov` | float | mag | phot.mag;stat.min | Minimum G FoV magnitude |
| `trimmed_range_mag_grvs` | float | mag | phot.mag;em.opt;arith.diff | Trimmed difference between the highest and lowest Grvs magnitudes |
| `mean_flux_rp` | float | 'electron'.s**-1 | phot.flux;stat.mean | Mean RP flux |
| `max_mag_g_fov` | float | mag | phot.mag;stat.max | Maximum G FoV magnitude |
| `abbe_mag_gccd` | float |  | stat.value;phot.mag;em.opt | Abbe value for G CCD |
| `range_mag_grvs` | float | mag | phot.mag;em.opt;arith.diff | Difference between the highest and lowest Grvs magnitudes |
| `std_dev_over_rms_err_mag_gccd` | float |  | stat.snr | Signal-to-Noise G CCD estimate |
| `stetson_mag_rp` | float |  | src.var.index | Stetson RP variability index |
| `time_duration_g_fov` | float | d | time.duration | Time duration of the time series for G FoV transits |
| `kurtosis_mag_grvs` | float |  | stat.value;phot.mag;em.opt | Standardized unweighted Grvs magnitude kurtosis |
| `std_dev_flux_rp` | float | 'electron'.s**-1 | stat.stdev;phot.flux;em.opt.R | Square root of the unweighted RP flux variance |
| `mean_mag_gccd` | float | mag | phot.mag;stat.mean | Mean G CCD magnitude |
| `min_mag_bp` | float | mag | phot.mag;stat.min | Minimum BP magnitude |
| `max_mag_grvs` | float | mag | phot.mag;stat.max | Maximum Grvs magnitude |
| `skewness_flux_bp` | float |  | stat.value;phot.flux;em.opt.B | Standardized unweighted BP flux skewness |
| `source_id` | long |  | meta.id;meta.main | Unique source identifier |
| `num_selected_gccd` | short |  | meta.number | Total number of G CCD selected for variability analysis |
| `median_flux_rp` | float | 'electron'.s**-1 | phot.flux;stat.median | Median RP flux |
| `abbe_mag_grvs` | float |  | stat.value;phot.mag;em.opt | Abbe value for Grvs transits |
| `in_vari_agn` | boolean |  | meta.record | Source is present in the variability table of AGNs |
| `in_vari_classifier_feature` | boolean |  | meta.record | Source is present in the variability table of classifier features |
| `in_vari_classifier_result` | boolean |  | meta.record | Source is present in the variability table of classifier results |
| `in_vari_compact_companion` | boolean |  | meta.record | Source is present in the variability table of compact companions |
| `in_vari_eclipsing_binary` | boolean |  | meta.record | Source is present in the variability table of eclipsing binaries |
| `in_vari_microlensing` | boolean |  | meta.record | Source is present in the variability table of microlensing |
| `in_vari_rotation_modulation` | boolean |  | meta.record | Source is present in the variability table of rotation modulation |
| `in_vari_rrlyrae` | boolean |  | meta.record | Source is present in the variability table of RR Lyrae stars |
| `mean_mag_g_fov` | float | mag | phot.mag;stat.mean | Mean G FoV magnitude |
| `median_mag_g_fov` | float | mag | phot.mag;stat.median | Median G FoV magnitude |
| `median_mag_rp` | float | mag | phot.mag;stat.median | Median RP magnitude |
| `min_mag_gccd` | float | mag | phot.mag;stat.min | Minimum G CCD magnitude |
| `num_selected_bp` | short |  | meta.number | Total number of BP observations selected for variability analysis |
| `num_selected_g_fov` | short |  | meta.number | Total number of G FOV transits selected for variability analysis |
| `outlier_median_bp` | float |  | stat.fit.param | Greatest absolute deviation from the BP median normalized by the error |
| `outlier_median_gccd` | float |  | stat.fit.param | Greatest absolute deviation from the G CCD median normalized by the error |
| `pearson_mag_bp_rp` | float |  | stat.correlation | Pearson correlation coefficient between BP and RP time series |
| `pearson_mag_g_bp` | float |  | stat.correlation | Pearson correlation coefficient between G FoV and BP time series |
| `range_mag_bp` | float | mag | phot.mag;em.opt.B;arith.diff | Difference between the highest and lowest BP magnitudes |
| `range_mag_g_fov` | float | mag | phot.mag;em.opt;arith.diff | Difference between the highest and lowest G FoV magnitudes |
| `range_mag_rp` | float | mag | phot.mag;em.opt.R;arith.diff | Difference between the highest and lowest RP magnitudes |
| `skewness_flux_g_fov` | float |  | stat.value;phot.flux;em.opt | Standardized unweighted G FoV flux skewness |
| `skewness_mag_bp` | float |  | stat.value;phot.mag;em.opt.B | Standardized unweighted BP magnitude skewness |
| `skewness_mag_rp` | float |  | stat.value;phot.mag;em.opt.R | Standardized unweighted RP magnitude skewness |
| `spearman_bp_rp` | float |  | stat.correlation | Spearman rank correlation coefficient between BP and RP time series |
| `spearman_g_rp` | float |  | stat.correlation | Spearman rank correlation coefficient between G and RP time series |
| `std_dev_mag_bp` | float | mag | stat.stdev;phot.mag;em.opt.B | Square root of the unweighted BP magnitude variance |
| `std_dev_mag_gccd` | float | mag | stat.stdev;phot.mag;em.opt | Square root of the unweighted G CCD magnitude variance |
| `std_dev_mag_rp` | float | mag | stat.stdev;phot.mag;em.opt.R | Square root of the unweighted RP magnitude variance |
| `std_dev_over_rms_err_mag_grvs` | float |  | stat.snr | Signal-to-Noise Grvs estimate |
| `stetson_mag_bp` | float |  | src.var.index | Stetson BP variability index |
| `stetson_mag_bp_rp` | float |  | src.var.index | Two-band (BP and RP) Stetson variability index |
| `stetson_mag_g_bp` | float |  | src.var.index | Two-band (G FoV and BP) Stetson variability index |
| `stetson_mag_g_fov` | float |  | src.var.index | Stetson G FoV variability index |
| `time_duration_gccd` | float | d | time.duration | Time duration of the time series for G CCD |
| `trimmed_range_mag_gccd` | float | mag | phot.mag;em.opt;arith.diff | Trimmed difference between the highest and lowest G CCD magnitudes |
| `trimmed_range_mag_g_fov` | float | mag | phot.mag;em.opt;arith.diff | Trimmed difference between the highest and lowest G FoV magnitudes |
| `trimmed_range_mag_rp` | float | mag | phot.mag;em.opt.R;arith.diff | Trimmed difference between the highest and lowest RP magnitudes |
| `mean_flux_bp` | float | 'electron'.s**-1 | phot.flux;stat.mean | Mean BP flux |
| `median_flux_g_fov` | float | 'electron'.s**-1 | phot.flux;stat.median | Median G FoV flux |
| `std_dev_flux_g_fov` | float | 'electron'.s**-1 | stat.stdev;phot.flux;em.opt | Square root of the unweighted G FoV flux variance |
| `mean_flux_g_fov` | float | 'electron'.s**-1 | phot.flux;stat.mean | Mean G FoV flux |
| `median_flux_bp` | float | 'electron'.s**-1 | phot.flux;stat.median | Median BP flux |
| `std_dev_flux_bp` | float | 'electron'.s**-1 | stat.stdev;phot.flux;em.opt.B | Square root of the unweighted BP flux variance |

## gaiadr4.vari_unsupervised

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `latent_coordinates` | float |  | stat.param | Latent space mean coordinates |
| `latent_coordinates_error` | float |  | stat.param | Latent space coordinates standard deviations |
| `model_name` | char |  | meta.id;meta.modelled | Name of the model used to compute the latent space coordinates |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `visualization_coordinate2` | float |  | stat.param | Visualization space mean coordinate 2 |
| `source_id` | long |  | meta.id;meta.main | Unique source identifier |
| `visualization_coordinate1_error` | float |  | stat.param | Visualization space coordinate 1 standard deviation |
| `visualization_coordinate1` | float |  | stat.param | Visualization space mean coordinate 1 |
| `visualization_coordinate2_error` | float |  | stat.param | Visualization space coordinate 2 standard deviation |

## gaiadr4.vari_yso

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `timescale_method_g` | char |  | time.creation | Method used to assign the variability timescale for the G band |
| `periodicity_asymmetry_class_g` | char |  | src.class | Variability class based on the Q-M indices for the G band |
| `colour_label` | char |  | src.class | Label of variability based on the G vs G-RP analysis |
| `correlation_gvs_g_rp` | float |  | stat.correlation | Spearman correlation between G and G-RP |
| `timescale_g` | float | d | time.scale | Variability timescale for the G band |
| `periodicity_index_g` | float |  | src.var | Periodicity (Q) index for the G band |
| `source_id` | long |  | meta.id;meta.main | Unique source identifier |
| `asymmetry_index_g` | float |  | src.var | Assymmetry (M) index for the G band |
| `slope_gvs_g_rp_error` | float |  | stat.error | Error of the slope in the G vs G-RP plane |
| `slope_gvs_g_rp` | float |  | stat.fit.param | Fitted slope in the G vs G-RP plane |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `amplitude_g` | float | mag | src.var.amplitude | Variability amplitude for the G band |

## gaiadr4.xp_summary

| Colonne | Type | Unité | UCD | Description |
| --- | --- | --- | --- | --- |
| `rp_n_deblended_transits` | short |  | meta.number | Number of deblended transits in RP |
| `bp_standard_deviation` | float | 'electron'.s**-1.pixel**-1 | stat.stdev | Standard deviation for the BP spectrum representation |
| `bp_n_relevant_bases` | short |  | meta.number | Number of bases that are relevant for the representation of this mean BP spectrum |
| `bp_n_measurements` | short |  | meta.number | Number of measurements used for the BP spectrum generation |
| `solution_id` | long |  | meta.version | Solution Identifier |
| `rp_standard_deviation` | float | 'electron'.s**-1.pixel**-1 | stat.stdev | Standard deviation for the RP spectrum representation |
| `rp_n_rejected_measurements` | short |  | meta.number | Number of rejected measurements in the RP spectrum generation |
| `rp_n_blended_transits` | short |  | meta.number | Number of blended transits in RP |
| `rp_n_reconstructed_transits` | short |  | meta.number | Number of reconstructed transits in RP |
| `bp_n_reconstructed_transits` | short |  | meta.number | Number of reconstructed transits in BP |
| `rp_n_measurements` | short |  | meta.number | Number of measurements used for the RP spectrum generation |
| `bp_n_rejected_measurements` | short |  | meta.number | Number of rejected measurements in the BP spectrum generation |
| `bp_n_transits` | short |  | meta.number | Number of transits contributing to the mean in BP |
| `rp_chi_squared` | float |  | stat.fit.chi2 | Chi squared for the RP spectrum representation |
| `rp_n_relevant_bases` | short |  | meta.number | Number of bases that are relevant for the representation of this mean RP spectrum |
| `rp_relative_shrinking` | float |  | stat.fit.param | Measure of the relative shrinking of the coefficient vector when truncation is applied for the mean RP spectrum |
| `rp_n_contaminated_transits` | short |  | meta.number | Number of contaminated transits in RP |
| `rp_n_transits` | short |  | meta.number | Number of transits contributing to the mean in RP |
| `bp_chi_squared` | float |  | stat.fit.chi2 | Chi squared for the BP spectrum representation |
| `source_id` | long |  | meta.id;meta.main | Unique source identifier (unique within a particular Data Release) |
| `bp_relative_shrinking` | float |  | stat.fit.param | Measure of the relative shrinking of the coefficient vector when truncation is applied for the mean BP spectrum |
| `bp_n_deblended_transits` | short |  | meta.number | Number of deblended transits in BP |
| `bp_n_contaminated_transits` | short |  | meta.number | Number of contaminated transits in BP |
| `spec_proc_flag` | short |  | meta.code.status | Source-level processing information |
| `bp_n_blended_transits` | short |  | meta.number | Number of blended transits in BP |
