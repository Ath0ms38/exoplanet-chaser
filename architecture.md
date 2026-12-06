# Gaia DR4 × TESS Exoplanet Chaser — architecture specification

> Document intended for a coding agent. It describes the context, scope, architecture, steps, the validation of each step, the success criteria and how results are delivered.
> Written on 5 December 2026, three days after the release of Gaia DR4 (2 December 2026).
> Revised on 5 December 2026: facts checked against the DR4 papers (arXiv 2612.*), the ESA pages and the tool repositories; corrections to the data model and the steps.
> Implemented on 5 December 2026: modules 1 to 11 written and tested offline on simulated data. Deliberate deviations: agents use the Messages API rather than the Claude Agent SDK (budget control and a log of every call); an unavailable service (DataLink, TAP, catalogue) makes the affected tests "inconclusive" instead of stopping the step; `labels` and `agent_texts` tables added. See `docs/verification_2026-12-05.md` for what still has to be checked on real data.

---

## 0. Rules for the coding agent (read first)

1. **No scientific number comes from a language model.** Every number shown or written (period, radius, probability, test metric) is produced by code, stored in the database with its provenance, and cited by its identifier.
2. **Do not invent anything about the data.** The Gaia DR4 table and column names marked `TO VERIFY` must be confirmed by querying the archive's TAP schema before they are coded. When in doubt, the code fails explicitly rather than guessing.
3. **Immutable raw data.** Every downloaded file is written once to `data/raw/`, with its SHA-256 fingerprint, and never modified. Everything else is recomputed.
4. **Politeness towards the archives.** Source-by-source queries, local cache, a queue with delay and resume. Never a bulk download of the per-epoch tables (`all_source_astrometry`, `all_source_photometry`, `all_source_rvs`; total volume of the order of tens of TB, exact figure `TO VERIFY`).
5. **Reproducibility.** Fixed random seeds, pinned versions (`uv.lock`), every run records the code version (Git hash) in its results; a run on a modified Git tree is refused unless the explicit `--allow-dirty` option is given, and the hash is then suffixed `-dirty`.
6. **Vocabulary.** The system produces **candidates**, never "discoveries" or "confirmed planets".
7. **Nothing leaves without a human.** No automatic submission to ExoFOP, arXiv, Zenodo or anywhere else. The system prepares the files; a person reviews and sends them.
8. **Automated tests.** Every module has `pytest` tests that run offline on fixtures (small frozen data files in `tests/fixtures/`).
9. **Explicit time scales.** Gaia dates are in TCB, TESS dates in TDB (BTJD = BJD_TDB − 2457000). Every date goes through `src/exohunter/timescales.py` and is stored in BJD_TDB; no constant is subtracted anywhere else in the code.

---

## 1. Context

### 1.1 The scientific problem

TESS has produced more than 7,500 transiting planet candidates (more than 8,000 entries on ExoFOP; the NASA Exoplanet Archive listed 4,823 unconfirmed TESS candidates on 8 October 2026), many of which are neither confirmed nor refuted. The bottleneck is **vetting**: telling a real planet from a false positive (eclipsing binary, background binary blended with the target, triple system, instrumental artefact). TESS pixels are 21″ wide, so an invisible nearby star can produce the dip.

### 1.2 What Gaia DR4 changes

For the first time, Gaia DR4 publishes **epoch-by-epoch measurements** over 66 months (July 2014 to January 2020):

| Product | Use in this project |
| --- | --- |
| `gaia_source` (~2 billion of the 2.8 billion sources, reference epoch J2017.5 TCB; consolidated astrophysical parameters, exact columns `TO VERIFY`) | RUWE, multiplicity indicators, stellar parameters |
| `all_source_astrometry` (per-epoch astrometry, 96 columns on TAP; detailed content to be read in `docs/gaia_dr4_schema.md`) | Photocentre test during transits; orbits |
| Per-epoch G, BP, RP photometry: **DataLink only** (`EPOCH_PHOTOMETRY` product, `RELEASE=Gaia DR4`), one row per pass with per-band columns (`g_obs_time`, `g_mag`, `bp_*`, `rp_*`), rejected measurement = NaN; the TAP table `all_source_photometry` only contains per-source statistics. ~70 G observations per source on average according to Binnenfeld 2026, 60.5 according to the DR4 variability paper; fewer in BP and RP | Independent transits, chromaticity, extending the time baseline of ephemerides |
| Per-epoch radial velocities (`all_source_rvs`, G_RVS ≲ 14; nearly half flagged invalid; **the number of valid epochs per source peaks at 2**) | Limit on the mass of a companion, for a minority of bright targets |
| NSS orbits, including 150,830 solutions from the exoplanet pipeline (Sahlmann 2026) | Known companions |
| `gaiadr4.gaia_exoplanet_candidates` (~9,600 candidates: ~8,200 astrometric, 1,007 transit, 40 radial velocity; method readable from the Gaia identifier prefix Gaia-ASOI / Gaia-TROI / Gaia-RVOI, column `TO VERIFY`) | Targets and novelty check |
| `gaiadr4.vari_planetary_transit` (1,007 sources; columns `transit_period` [d], `transit_reference_time` [BJD(TCB) − 2455197.5], `transit_depth` [mmag], `transit_duration` [d], `num_in_transit`: mean 13, minimum 3; **no column distinguishes the 362 new candidates**) | Main source for populations P1 and P2 |
| `residual_image` (~7 million bright sources G < 13, averaged over epochs) | Uncatalogued neighbours |

The table and column names above were confirmed against the archive's real schema on 5 December 2026 (`exohunter schema`, `docs/gaia_dr4_schema.md`; details in `docs/verification_2026-12-05.md`). Per-epoch dates and `transit_reference_time` are in **BJD(TCB) − 2455197.5** (DR4 documentation); the TDB − TCB offset is about −20 s over the covered period.

Key references:
- Binnenfeld et al. 2026, *Gaia Data Release 4: New transiting planet candidates and Gaia's view of known exoplanets*, A&A, doi:10.1051/0004-6361/202662746 (arXiv:2612.03385) — **362 new transit candidates** (448 sources with no counterpart, 86 of them discarded after checking), not validated; 155 show repeated dips in TESS apertures, 52 of them with a period agreeing to within 0.1%; comparison made at aperture level. Note: the ESA page announces 488 new transit detections; we use the paper's figure (362, repeated by the DR4 content paper) and flag the discrepancy.
- Gaia Collaboration, Ségransan et al. 2026, arXiv:2612.06171 — brown dwarf desert; main astrometric pitfall: "twin binaries".
- Sahlmann et al. 2026, arXiv:2612.02820 — DR4 astrometric orbit pipeline (150,830 solutions).
- Blomme et al. 2026, arXiv:2612.04042 — DR4 per-epoch radial velocities.
- Gaia Collaboration 2026, arXiv:2612.06191 — DR4 content and properties (table names, epochs, resolution).
- Existing tools to reuse: LEO-Vetter (Kunimoto et al. 2025, AJ 170, 280, arXiv:2509.10619; DOI `TO VERIFY`; GPL-3.0 licence), TRICERATOPS (Giacalone et al. 2021, doi:10.3847/1538-3881/abc6af), `lightkurve`, `wotan`, `transitleastsquares`.
- Existing scores: ExoMiner++ on TESS 2-min data (Valizadegan et al. 2025, arXiv:2502.09790) and ExoMiner++ 2.0 on FFIs (arXiv:2601.14877); download location of the catalogues `TO VERIFY`.

### 1.3 The project's thesis

Build a **transit candidate vetter and characteriser** that adds a layer of Gaia DR4 tests to the classic TESS tests, computes the orbit and size of the candidates, and presents the user with a reasoned ranking. A layer of AI agents orchestrates the work and writes the dossiers, without ever producing numbers.

---

## 2. Scope

### 2.1 Populations handled (in priority order)

| Priority | Population | Size | Source |
| --- | --- | --- | --- |
| P1 | New Gaia DR4 transit candidates (Binnenfeld 2026) | 362 | List from the paper (CDS table or appendix, `TO VERIFY`) supplied as CSV (`query.id_list`), ephemerides read from `gaiadr4.vari_planetary_transit`. The selection cannot be reproduced from the archive alone: an empty `gaia_exoplanet_candidates.known_system` gives 490 sources, 414 without `comments = REJECTED`, 411 without REJECTED or REVIEW |
| P2 | All Gaia DR4 transit candidates | 1,007 | `gaiadr4.vari_planetary_transit` (all rows) |
| P3 | Unresolved TESS candidates (TOI status PC, CTOI) | Several thousand | ExoFOP tables (public CSVs) |
| P4 | Published TESS monotransits and duotransits | ~100 | Published lists (e.g. Hawthorn et al. 2024) |
| P5 | Gaia DR4 astrometric candidates (TESS transit search) | ~8,200 | `gaiadr4.gaia_exoplanet_candidates` |

**Expected reach of the Gaia tests by population.** With ~70 G epochs, the number of in-transit epochs is about `70 × D / P`, i.e. ~2 for a typical TESS candidate (P = 3 d, D = 2.5 h). The module 5 tests will therefore most often be `not_applicable` for P3 and P4; they are fully useful for P1 and P2 (transits detected by Gaia, hence enough in-transit epochs by construction). The radial velocity test only applies to a minority of bright targets with enough valid epochs.

The system must be **generic**: any entry with a Gaia DR4 identifier or a TIC, and at least one ephemeris or a search window, can be processed. Populations are "campaigns" configured in `configs/campaigns/*.yaml`.

### 2.2 In scope

- Ingestion and caching of Gaia DR4, TESS and ExoFOP data.
- Unified candidate registry with Gaia DR4 ↔ TIC crossmatch.
- Transit detection and recovery in TESS.
- A battery of TESS and Gaia DR4 vetting tests.
- Characterisation: orbit, radius, temperature, mass or mass limit.
- Calibrated probabilistic combination.
- Novelty check.
- Agent layer (orchestrator, skeptic).
- Delivery: per-candidate HTML dossiers, dashboard, CSV and CTOI exports.

### 2.3 Out of scope (v1)

- Ground-based observations, ground-based radial velocities, high-resolution imaging.
- Any claim of planetary confirmation.
- Automatic submission to ExoFOP or elsewhere.
- Training a new deep neural network on TESS light curves (we reuse the published scores from the ExoMiner++ 2-min and FFI catalogues, see §1.2).
- Complete download of a large Gaia table.

---

## 3. Architecture

### 3.1 Overview

```mermaid
flowchart TB
  subgraph Sources
    G[Gaia DR4 - ESA archive]
    T[TESS - MAST]
    C[Catalogues - ExoFOP, SIMBAD, VSX, NASA Exoplanet Archive]
  end
  subgraph Deterministic_pipeline
    M1[1 Ingestion and cache]
    M2[2 Candidate registry]
    M3[3 TESS detection]
    M4[4 TESS tests]
    M5[5 Gaia DR4 tests]
    M6[6 Characterisation, orbit and size]
    M7[7 Probabilistic combination]
  end
  subgraph Agents
    A1[8 Orchestrator]
    A2[9 Skeptic]
    A3[10 Novelty check]
  end
  R[11 Delivery - dossiers, dashboard, exports]
  H{Human review}
  G --> M1
  T --> M1
  C --> M1
  M1 --> M2
  M2 --> M3
  M3 --> M4
  M3 --> M5
  M3 --> M6
  M4 --> M7
  M5 --> M7
  M6 --> M7
  A1 -. drives .-> M2
  M7 --> A1
  A1 --> A2
  A1 --> A3
  A1 --> R
  M7 --> R
  R --> H
```

Central principle: **the pipeline computes, the agents reason**. The agents read the metrics database and call tools from an allow-list; they write no number and no threshold.

### 3.2 Repository layout

The repository root is the `exoplanet-chaser/` folder; the Python package is called `exohunter` (`src/` layout).

```
exoplanet-chaser/
├── pyproject.toml
├── uv.lock
├── README.md
├── architecture.md
├── .github/workflows/ci.yml
├── docs/
│   └── gaia_dr4_schema.md        # generated on first run
├── reports/                      # phase validation reports (HTML)
├── configs/
│   ├── default.yaml              # paths, thresholds, budgets
│   ├── thresholds.yaml           # frozen (pre-registered) thresholds
│   └── campaigns/
│       ├── gaia_dr4_new_362.yaml
│       ├── gaia_dr4_transits.yaml
│       ├── tess_toi_pc.yaml
│       └── reference_sets.yaml
├── src/exohunter/
│   ├── ingest/                   # module 1
│   │   ├── gaia.py               # TAP, DataLink, cache
│   │   ├── tess.py               # lightkurve, TESScut
│   │   └── catalogs.py           # ExoFOP, SIMBAD, VSX, NEA
│   ├── registry/                 # module 2
│   │   ├── crossmatch.py
│   │   └── models.py             # Candidate, Ephemeris
│   ├── detect/                   # module 3
│   ├── vet_tess/                 # module 4
│   ├── vet_gaia/                 # module 5
│   │   ├── rv_fold.py
│   │   ├── photocenter_fold.py
│   │   ├── chromatic.py
│   │   └── neighbours.py
│   ├── characterize/             # module 6
│   ├── combine/                  # module 7
│   ├── agents/                   # modules 8 to 10
│   │   ├── mcp_server.py         # tools exposed to the agents
│   │   ├── orchestrator.py
│   │   ├── skeptic.py
│   │   └── novelty.py
│   ├── report/                   # module 11
│   │   ├── dossier.py
│   │   ├── dashboard.py
│   │   └── templates/
│   ├── store.py                  # DuckDB + Parquet
│   ├── timescales.py             # TCB/TDB, BJD, BTJD conversions
│   ├── gaia_period.py            # minimal BLS search (phase 0 gate)
│   └── cli.py                    # `exohunter` entry point
├── tests/
│   ├── fixtures/
│   └── test_*.py
├── data/                         # ignored by Git
│   ├── raw/
│   ├── interim/
│   ├── reference/                # frozen reference sets (section 6.1)
│   └── results/
└── site/                         # generated HTML dashboard
```

### 3.3 Technology stack

| Need | Choice |
| --- | --- |
| Language | Python ≥ 3.11, dependencies managed with `uv` |
| Command-line interface | `typer` |
| Data access | `astroquery` (Gaia TAP + DataLink, MAST), `lightkurve`, `pyvo` |
| Storage | Parquet (files) + DuckDB (queries) |
| TESS signal | `wotan`, `transitleastsquares`, `numpy`, `astropy` |
| Existing vetting | LEO-Vetter (+ `transit-diffImage` for the pixel tests), TRICERATOPS (via a wrapper, see module 4) |
| Transit fitting | `batman` + `emcee` (or `juliet`) |
| Combination | `scikit-learn` or `xgboost`, `MAPIE` (conformal prediction) |
| Pipeline | CLI steps + a `status` column in the database until phase 2; Snakemake afterwards if the volume requires it |
| Agents | `anthropic` SDK (Messages API, `claude-opus-5-5`, hand-written tool loop logged in `agent_log`); the same tools, read-only, exposed by a local MCP server (`exohunter mcp`) |
| Delivery | Jinja2 + Plotly (static HTML, works without a server) |
| Quality | `pytest`, `ruff`, `mypy` |

### 3.4 Data model

All tables live in `data/results/exohunter.duckdb`.

**`runs`** — one row per execution of a step: `run_id` (PK, `R-<timestamp>-<short hash>`), `stage`, `campaign`, `code_version`, `config_hash`, `started_at`, `finished_at`.

**`stars`** — one row per star (several candidates can share a star: TOI .01, .02…)

| Column | Type | Description |
| --- | --- | --- |
| `star_id` | TEXT PK | Stable internal identifier (`ST-000001`) |
| `gaia_dr4_id` | BIGINT | Gaia DR4 identifier (reference source) |
| `ra`, `dec` | DOUBLE | Position at epoch J2017.5 (TCB) |
| `pmra`, `pmdec`, `parallax` | DOUBLE | For position propagation |
| `phot_g_mean_mag` | DOUBLE | |

Star-level quantities (RUWE, stellar parameters) are `metrics` attached to the `star_id`, not copied into every candidate.

**`candidates`** — one row per candidate

| Column | Type | Description |
| --- | --- | --- |
| `cand_id` | TEXT PK | Stable internal identifier (`EH-000001`) |
| `star_id` | TEXT FK | Assumed host star |
| `campaign` | TEXT | Originating campaign |
| `source_ref` | TEXT | Origin (paper, table, DOI) |
| `period_in`, `t0_in`, `depth_in`, `duration_in` | DOUBLE | Input ephemeris if known (`t0_in` in BJD_TDB) |
| `status` | TEXT | `new`, `ingested`, `crossmatched`, `detected`, `vetted`, `characterized`, `scored`, `reviewed` |
| `created_at`, `updated_at` | TIMESTAMP | |

**`crossmatch`** — Gaia DR4 ↔ TIC matches, all kept

| Column | Type | Description |
| --- | --- | --- |
| `star_id` | TEXT FK | |
| `tic_id` | BIGINT | Proposed TIC identifier (NULL if no match) |
| `method` | TEXT | `id` (identifier chain) or `position` |
| `sep_arcsec` | DOUBLE | Separation after propagation |
| `delta_mag` | DOUBLE | Magnitude difference (G vs. the TIC's GAIAmag) |
| `rank` | INTEGER | 1 = best match |
| `flag` | TEXT | `unique`, `ambiguous`, `missing` |
| `run_id` | TEXT FK | |

**`metrics`** — one row per test or computation result and per run

| Column | Type | Description |
| --- | --- | --- |
| `metric_id` | TEXT | Identifier cited in the dossiers (`M-EH-000001-rv_fold-K_max`) |
| `run_id` | TEXT FK | Run that produced it; primary key = (`metric_id`, `run_id`) |
| `cand_id` | TEXT FK | NULL for a star-level quantity |
| `star_id` | TEXT FK | |
| `module` | TEXT | `vet_tess`, `vet_gaia`, `characterize`… |
| `test` | TEXT | Name of the test |
| `name` | TEXT | Name of the quantity |
| `value`, `err_lo`, `err_hi` | DOUBLE | Value and uncertainties |
| `unit` | TEXT | astropy unit |
| `verdict` | TEXT | `pass`, `fail`, `inconclusive`, `not_applicable` |
| `figure_path` | TEXT | Associated figure |
| `inputs_hash` | TEXT | Fingerprint of the input data |
| `code_version` | TEXT | Git hash |
| `computed_at` | TIMESTAMP | |

The `metrics_latest` view keeps, for each `metric_id`, the row from the most recent run; the dossiers cite `metric_id` and show the `run_id` in the provenance. A new run never overwrites an old one.

**`scores`** — output of module 7: `cand_id`, `p_planet`, `p_interval_lo`, `p_interval_hi`, `model_version`, `features_hash`, `run_id`.

**`verdicts`** — final status: `cand_id`, `final_status` (`robust_candidate`, `likely_false_positive`, `undetermined`), `rule_version`, `justifying_metrics` (list of `metric_id`), `run_id`. The rule that produces this status from `p_planet` and the test verdicts is written in `configs/thresholds.yaml`, never in the code.

**`novelty`** — `cand_id`, `catalog`, `match_id`, `separation_arcsec`, `status` (`known_planet`, `known_toi`, `known_eb`, `none`), `checked_at`.

**`agent_log`** — every tool call by an agent: input, output, duration, tokens.

### 3.5 Common interface of a test

```python
@dataclass(frozen=True)
class TestResult:
    test: str
    metrics: list[Metric]  # at least one numeric value
    verdict: Literal["pass", "fail", "inconclusive", "not_applicable"]
    figure_path: Path | None
    notes: str  # short text, generated by the code, not by an LLM


class VettingTest(Protocol):
    name: str
    version: str

    def applies_to(self, cand: Candidate, ctx: DataContext) -> bool: ...
    def run(self, cand: Candidate, ctx: DataContext, thresholds: Thresholds) -> TestResult: ...
```

Each test is a pure function of its inputs: the same data and the same thresholds give the same result. Thresholds are read from `configs/thresholds.yaml`, never hard-coded.

---

## 4. Module descriptions

### Module 1 — Ingestion and cache

- `ingest/gaia.py`: asynchronous TAP queries in batches of source_id; per-epoch series (astrometry, photometry, radial velocities) via TAP on the `all_source_*` tables or via DataLink depending on what the archive offers (`TO VERIFY`). Discover and record the exact DR4 table and column names in `docs/gaia_dr4_schema.md` on first run (`exohunter schema`), by querying `TAP_SCHEMA`. Any required column that is missing makes the command fail with an explicit message.
- `ingest/tess.py`: SPOC 2-min light curves, TESS-SPOC and QLP for FFIs, pixel files (TPF) or TESScut cutouts.
- `ingest/catalogs.py`: ExoFOP TOI and CTOI tables, NASA Exoplanet Archive, SIMBAD, VSX, TESS eclipsing binary catalogue.
- Cache: deterministic path per source and product, SHA-256 fingerprint, timestamp, original URL (`.meta.json` file next to each file). With `EXOHUNTER_OFFLINE=1`, a miss in the cache is an error, never a download.

### Module 2 — Registry and crossmatch

- Read a campaign → insert into `candidates`.
- Gaia DR4 ↔ TIC crossmatch, by two routes:
  1. **By identifiers** (preferred): TIC v8 stores the Gaia DR2 identifier (column `GAIA`). Chain: `gaiadr4.dr3_neighbourhood` (DR4 → DR3, exists, columns `source_id`, `dr3_source_id`, `probable_match`…), then `gaiadr3.dr2_neighbourhood` (DR3 → DR2), then the TIC. Not yet wired in phase 0; the position route is enough for the gate.
  2. **By position** (fallback): propagate positions with proper motions from J2017.5 (DR4) to J2000 (epoch of the TIC positions); search radius and maximum magnitude difference are configurable.
- Result in the `crossmatch` table: all matches are kept, ranked; status `unique`, `ambiguous` (several plausible matches) or `missing`.

### Module 3 — TESS detection

- Cleaning: quality mask, `wotan` detrending (biweight, window ≥ 3 × expected duration).
- If an input ephemeris exists: guided search around the input period and its aliases (P/2, 2P, P/3, 3P).
- Otherwise: full `transitleastsquares` search.
- Monotransit mode: search for isolated events (matched filter on the residuals).
- Outputs: period, T0, depth, duration, SNR, number of transits, sectors used.

### Module 4 — TESS tests

| Test | Principle | Typical failure |
| --- | --- | --- |
| Odd/even | Depths of the even and odd transits | Eclipsing binary at 2P |
| Secondary eclipse | Dip at phase 0.5 | Eclipsing binary |
| V shape | Ingress/egress ratio over total duration | Grazing binary |
| Difference-image centroid | Shift of the light centre during transit | Neighbour more than one pixel away |
| LEO-Vetter | Flux + pixel battery (pixel tests via `transit-diffImage`, TESS only) | Systematics, neighbours |
| TRICERATOPS | FPP and NFPP with the neighbours from Gaia DR4 | Blending scenarios |

**TRICERATOPS note.** The tool builds its neighbour list from the TIC (itself based on Gaia DR2), within a radius of 10 TESS pixels; it does not accept an externally supplied neighbour list, and its `add_star(ID, Tmag, bound)` method places the added star at the target's position. To use the DR4 neighbours at their true positions, write a wrapper (`vet_tess/triceratops_dr4.py`) that replaces the neighbour table and their pixel coordinates after initialisation, and test it against the default behaviour on a target with no new neighbour. Phase 1 work.

**Licence note.** LEO-Vetter is under GPL-3.0: the repository takes this into account if it is ever distributed.

### Module 5 — Gaia DR4 tests (the core of the novelty)

For each test: expected number of in-transit Gaia epochs `N_in ≈ N_obs × D / P` (D = duration, P = period), computed on the real epoch dates converted to BJD_TDB (rule 9). If `N_in` is below the configured threshold, the verdict is `not_applicable`.

1. **Static indicators**: RUWE, multiple-peak indicators, presence of an NSS solution. Indicative only, never disqualifying on their own.
2. **Folded radial velocities** (`rv_fold.py`): keep only the per-epoch velocities flagged valid; if their number is below the configured threshold, verdict `not_applicable` (the most frequent case: in DR4 the number of valid epochs per source peaks at 2). Otherwise, fold on the TESS ephemeris, fit a sinusoid at fixed phase, deduce K (or an upper limit K_max), then the companion mass by numerically solving the **full mass function**:
   `(M_c sin i)³ / (M_* + M_c)² = P K³ (1 − e²)^(3/2) / (2πG)`, with e = 0 by default and sin i ≈ 1 (transit).
   The approximation `M_c ≪ M_*` is forbidden here, because it is wrong precisely in the case being sought (stellar companion). Fails if the lower bound of the compatible mass exceeds the configured stellar threshold.
3. **Folded photocentre** (`photocenter_fold.py`): compare the position along the scan during and outside transit. For an unresolved neighbour at a distance ρ and a dip of depth δ, the expected shift is `Δθ ≈ ρ × δ`. Test the significance against the out-of-transit distribution; take into account the scan angle of each epoch. The test is only valid for neighbours unresolved by Gaia; DR4 gives no single limiting separation (depending on separation and scan angle, a pair can be resolved, partially resolved or blended). The domain of validity is therefore **measured in phase 2**, not assumed.
4. **Chromaticity** (`chromatic.py`): depth in BP versus RP over the in-transit epochs; a significant difference beyond the limb-darkening effect flags a blended binary of a different colour.
5. **Neighbours and residual images** (`neighbours.py`): list of DR4 sources within the TESS aperture, contamination flux, flagging of structures in the residual image; feeds TRICERATOPS.

### Module 6 — Characterisation (orbit and size)

| Quantity | Method |
| --- | --- |
| Ephemeris (P, T0) and next transits | Joint fit of TESS + Gaia photometric epochs (2014–2026 baseline); uncertainty propagation for the following 2 years |
| Rp/R*, a/R*, b, i | `batman` fit + `emcee` MCMC, limb darkening with a prior depending on Teff and log g |
| R*, M*, Teff | Gaia DR4 astrophysical parameters (`TO VERIFY`), otherwise TIC |
| Planet radius | `Rp = (Rp/R*) × R*` |
| Stellar density from the transit | `ρ* = (3π / (G P²)) × (a/R*)³` |
| Equilibrium temperature | `Teq = Teff × sqrt(R* / (2a)) × (1 − A)^(1/4)`, adjustable albedo A (default 0.3) |
| Mass | Upper limit via test 2 of module 5; mass via the Gaia astrometric orbit if a solution exists (sensitivity mainly between 300 and 3,000 days); joint astrometry + transit fit (the transit imposes i ≈ 90°) |

**Consistency tests produced by this module** (stored in `metrics` as tests):
- `rp_too_large`: planet radius above the configured threshold (proposed: 2 Jupiter radii) → probably a star.
- `density_mismatch`: difference between the transit ρ* and the Gaia ρ* beyond N sigma → probably a neighbour or the wrong host star.
- `period_alias`: the Gaia period and the TESS period only agree on an alias.

### Module 7 — Probabilistic combination

- Inputs: metrics from modules 4, 5, 6 (and the ExoMiner++ score if one exists for the target).
- Model: gradient boosting, isotonic calibration, intervals by conformal prediction.
- Training: reference sets (section 6.1), split by star, cross-validation.
- Outputs: `p_planet` and interval; global and per-candidate feature importance.

### Module 8 — Orchestrator agent

- MCP tools exposed (allow-list): `list_candidates`, `get_candidate`, `run_stage(stage, cand_id)`, `get_metrics(cand_id)`, `render_dossier(cand_id)`, `search_novelty(cand_id)`.
- Tasks: plan the steps per candidate, rerun a failed step, write the dossier summary.
- Constraints: cannot modify `thresholds.yaml` nor write to `metrics`; cap on iterations and tokens per candidate (configurable).
- Every number in the written text is written as `{{metric:M-…}}` and replaced by the rendering engine; a checker blocks any dossier containing a number not linked to a metric.

### Module 9 — Skeptic agent

- Receives the dossier, lists the false-positive scenarios that are still plausible, and can request extra tests from a fixed menu.
- Cannot change a verdict; its opinion is added to the dossier in an "Objections" section.

### Module 10 — Novelty check

- Real queries (never from memory): ExoFOP TOI and CTOI, NASA Exoplanet Archive, Gaia DR3 and DR4 tables, Binnenfeld 2026 lists, SIMBAD, VSX, TESS binaries catalogue; ADS or arXiv search by position and identifiers.
- Output in the `novelty` table, with links to the sources.

### Module 11 — Delivery

See section 7.

---

## 5. Project phases, validation and gate criteria

Each phase ends with a **gate**: the next phase does not start until its criteria are met. The numeric thresholds below are **proposed targets**; the user validates or adjusts them, then they are frozen in `configs/thresholds.yaml` before phase 4.

### Phase 0 — Foundation and getting to grips with the data (≈ 1 week)

Work:
- Git repository, skeleton, CI (`pytest`, `ruff`, `mypy`), `exohunter` CLI.
- Minimal module 1 on 10 sources; documentation of the real DR4 schema in `docs/gaia_dr4_schema.md`.
- `timescales.py`: conversion of Gaia dates (TCB) to BJD_TDB, tested.
- Module 2 on the 362 candidates.
- `gaia_period.py`: minimal period search (`astropy` BLS, `BoxLeastSquares`) on the per-epoch G photometry, around the published period. This is not module 5: it only serves to validate the ingestion of the series and the date conversion.

Validation:
- `exohunter ingest --campaign gaia_dr4_new_362 --limit 10` downloads, caches and re-reads without network on the second run (`EXOHUNTER_OFFLINE=1`), with the same fingerprints.
- Gaia ↔ TIC crossmatch: report `reports/crossmatch_362.html` listing matches, ambiguities and absences.
- Reproduction of 3 candidates from Binnenfeld 2026: their periods recovered by `exohunter gaia-period` from the DR4 epochs, compared with the period in `vari_planetary_transit`.

Gate criteria:
- 100% of the 362 candidates have an explicit crossmatch status (unique, ambiguous or missing).
- The 3 reproduced periods agree with the paper to within 0.1%.
- Unit tests green offline.

### Phase 1 — TESS pipeline and reference sets (≈ 2 weeks)

Work:
- Modules 3 and 4.
- Construction of the reference sets (section 6.1).
- Minimal orchestrator (launches the steps, no writing).

Validation:
- On the reference planets: period recovered, depth consistent.
- On the reference false positives: rejection rate per test and combined.
- Injection-recovery curves (depth × period) published in `reports/injection_tess.html`.

Gate criteria (proposed targets):
- Period recovered to within 0.1% for ≥ 95% of the reference planets with ≥ 2 TESS transits.
- At least 90% of the reference planets kept by the TESS tests.
- Rejection rate of the reference false positives measured and documented (no target set before measurement).

### Phase 2 — Gaia DR4 tests and measuring their power (≈ 2 weeks)

Work:
- Complete module 5.
- Simulations: injection of transits and blended binaries into real Gaia series (same sampling, same noise).

Validation:
- For each Gaia test: power curve (detection rate of a false positive) as a function of magnitude, depth, period and separation ρ.
- Application to the reference sets: separation of planets / false positives, test by test.

Gate criteria:
- Each Gaia test has a documented domain of validity (magnitudes, depths, separations).
- A test that does not separate better than chance on the references is disabled and the report says so.
- The radial velocity test rejects the reference stellar-mass binaries **within its domain** (number of valid epochs ≥ threshold, G_RVS ≲ 14; proposed target: ≥ 90%). The report gives the size of this domain: it is expected to be small.

### Phase 3 — Characterisation and combination (≈ 1 to 2 weeks)

Work:
- Modules 6 and 7.

Validation:
- Reference planets: radii and periods compared with the NASA Exoplanet Archive values.
- Combination: reliability curve (calibration), empirical coverage of the conformal intervals.

Gate criteria (proposed targets):
- Planet radius consistent at 2 sigma with the published value for ≥ 80% of the reference planets.
- Coverage of the conformal intervals within ± 3 points of the nominal level.
- Contribution of the Gaia layer measured: performance with and without the module 5 tests.

### Phase 4 — Campaign on the 362 candidates (≈ 2 weeks)

Work:
- Pre-registration: freeze `thresholds.yaml`, Git tag, archive ready for a dated Zenodo deposit. The deposit itself is made by a person (rule 7).
- Full run, module 10 (novelty), modules 8 and 11 (dossiers and dashboard).
- Human review of all the top-ranked candidates.

Validation:
- No dossier passes the number checker if it contains an unlinked number.
- Each candidate has a novelty status from real queries.

Success criteria:
- 362 dossiers generated, one final status per candidate (`robust_candidate`, `likely_false_positive`, `undetermined`) with the list of tests that justify it.
- CSV export of the catalogue and a file in CTOI format ready for review.
- Draft research note generated from the tables (no number typed by hand).

### Phase 5 — Extension (after the campaign)

- Skeptic agent (module 9).
- Campaigns P2 to P5 (section 2.1).
- Periodic run on the new TESS sectors.

Gate criterion for each new campaign: same checks as in phase 4, thresholds unchanged or a new pre-registered version.

---

## 6. Evaluation

### 6.1 Reference sets

| Set | Content | Source |
| --- | --- | --- |
| Positives | TOIs with status CP or KP | ExoFOP |
| Negatives | TOIs with status FP; binaries from the TESS EB catalogue | ExoFOP, TESS EB catalogue |
| Gaia reference | 436 sources of the "known planets" group in Binnenfeld 2026 | Appendix of the paper (`TO VERIFY`) |
| Injections | Simulated transits in real TESS light curves; simulated binaries on real neighbours; same simulations in the Gaia series | Generated by the code, fixed seeds |

Training/test split **by star**. The sets are frozen in `data/reference/` with their extraction date.

### 6.2 Tracked metrics

- Rate of true planets kept, rate of false positives rejected, per test and combined.
- Reliability curve and Brier score of `p_planet`.
- Empirical coverage of the conformal intervals.
- Contribution of each test (ablation).
- For the agents: rate of dossiers blocked by the number checker, tokens and iterations per candidate.

---

## 7. Delivering results to the user

The user is not a developer: everything must be viewable in a browser, without a server, by opening `site/index.html`. Command: `exohunter report --campaign <name>`.

### 7.1 Campaign dashboard (`site/index.html`)

1. **Funnel**: number of candidates at each step (entered, crossmatched, detected in TESS, surviving the TESS tests, surviving the Gaia tests, robust candidates).
2. **Candidate table**, sortable and filterable: identifier, TIC, Gaia DR4, period, planet radius, Teq, `p_planet` with interval, novelty status, final verdict, link to the dossier.
3. **Radius–period diagram** of the candidates, coloured by `p_planet`, with the known planets in a greyed background.
4. **Test matrix**: candidates in rows, tests in columns, cells coloured by verdict (pass, fail, inconclusive, not applicable).
5. **Validation panel**: metrics from phases 1 to 3 (planets kept, false positives rejected, calibration), so the user knows how far to trust the ranking.

### 7.2 Per-candidate dossier (`site/candidates/EH-xxxxxx.html`)

1. **Header**: verdict, `p_planet` and interval, novelty status, one summary sentence written by the agent (numbers linked to metrics).
2. **Identity**: identifiers, position, magnitude, stellar parameters and their source.
3. **TESS signal**: full light curve, folded curve with the fitted model, odd and even transits side by side, secondary eclipse zone.
4. **Pixels**: difference image and centroid shift, Gaia neighbours overlaid on the TESS aperture.
5. **Gaia DR4**: per-epoch photometry folded on the TESS ephemeris (G, BP, RP), folded radial velocities with the mass limit, photocentre shift in and out of transit.
6. **Characterisation**: table of parameters (P, T0, Rp, a, i, b, Teq, mass limit or value) with uncertainties; next transit windows over 12 months.
7. **Test table**: name, value, threshold, verdict, link to the figure.
8. **Objections** from the skeptic agent (phase 5).
9. **Provenance**: source files, fingerprints, code version, computation date.

### 7.3 Exports

- `data/results/<campaign>/catalog.csv`: one row per candidate, all the quantities of section 7.1.
- `data/results/<campaign>/ctoi_draft.csv`: draft in ExoFOP's CTOI format (exact format `TO VERIFY` on ExoFOP).
- `data/results/<campaign>/note_draft.md`: draft research note, tables and figures generated by the code.

---

## 8. Known risks

| Risk | Safeguard in the code |
| --- | --- |
| Few in-transit Gaia epochs | Computation of `N_in` and verdict `not_applicable` below the threshold; power curves in phase 2 |
| Few valid radial velocities (peak at 2 epochs per source) | Threshold on valid epochs, verdict `not_applicable`, size of the domain published |
| Mixing of time scales (TCB, TDB, offsets) | Single `timescales.py` module, dedicated tests, rule 9 |
| TRICERATOPS neighbours come from the TIC (Gaia DR2) | Wrapper that injects the DR4 neighbours, tested in phase 1 |
| Diverging numbers between sources (362 versus 488 new transits) | Cite the paper, flag the discrepancy, code only what the archive returns |
| Twin binaries and spurious Gaia orbits | Adopt the published quality criteria (Ségransan 2026); tests on known binaries |
| Poorly known DR4 schema | Schema discovery on first run, explicit failure if a column is missing |
| Archive rate limits | Queue, delays, resume, cache |
| Agent errors | Tool allow-list, number checker, caps, full log |
| Scientific competition | Deliver phase 4 quickly; dated pre-registration on Zenodo |

---

## 9. Definition of "done" for v1

- [ ] Phases 0 to 4 have passed their gates, with the validation reports in `reports/`.
- [ ] `exohunter run --campaign gaia_dr4_new_362` replays the whole campaign from the cache, without network, and produces identical results.
- [ ] `site/index.html` opens in a browser and contains the dashboard, the 362 dossiers and the validation panel.
- [ ] The CSV and CTOI exports and the draft note exist and have not been modified by hand.
- [ ] The README explains in English, for a non-developer, how to install, run a campaign and read the results.
