# exohunter — Gaia DR4 × TESS exoplanet hunter

exohunter vets transiting-planet **candidates** by combining data from the TESS satellite with Gaia's fourth data release (DR4, 2 December 2026). It never claims a "discovery": it computes tests, stores them in a database and presents a reasoned ranking for people to review.

The full specification (in French) is in [`architecture-chasseur-exoplanetes.md`](architecture-chasseur-exoplanetes.md). Reports in `reports/` and code comments are also in French.

> **Current status (6 December 2026):** all modules are written and tested offline (117 tests, 5 of them on real data). The pipeline has been run on real Gaia DR4 and TESS data; results are summarised under "Results" below. Before trusting any real result, read "What still needs checking".

## Results (6 December 2026)

These are **candidates and checks, not discoveries**. The numbers come from the files in `reports/`, produced by the scripts in `studies/`.

1. **Survey of TESS Objects of Interest (TOIs) with Gaia DR4 astrometry** ([`reports/releve_toi_astrometrie.md`](reports/releve_toi_astrometrie.md)): 8 TESS planet candidates (TOI-933.01, 4807.01, 2605.01, 454.01, 6806.01, 2596.01, 5394.01, 6225.01) have a companion of stellar mass in the Gaia orbit solutions; no new planet.
2. **Reverse search** (predicting TESS transits from Gaia astrometric orbits, [`reports/faisabilite_astrometrie_transit.md`](reports/faisabilite_astrometrie_transit.md)): negative result; with DR4, too few transits are expected in TESS data.
3. **The 362 new Gaia DR4 transit candidates** (Binnenfeld et al. 2026, arXiv:2612.03385; list rebuilt in [`data/reference/gaia_dr4_new_362.csv`](data/reference/gaia_dr4_new_362.csv) by `studies/make_list_362.py`):
   - quick TESS check at the Gaia period ([`reports/gaia362_verification_rapide.csv`](reports/gaia362_verification_rapide.csv)): 78 seen by TESS (33 at exactly the Gaia period), 145 absent although a signal was expected, 102 without a TESS light curve, 35 inconclusive, 2 errors. Known weakness: systematics at the start and end of TESS sectors can mimic a single transit;
   - Gaia radial-velocity scatter ([`reports/gaia362_vitesses_gaia.csv`](reports/gaia362_vitesses_gaia.csv)): calibrated on 319 confirmed planet hosts, it is only conclusive for bright stars (per-epoch errors < 5 km/s); for fainter stars an "excess" scatter also appears in genuine planet hosts;
   - comparison with an independent public analysis (`studies/gaia_transits/compare_community.py`).
4. **Candidate TIC 388560514 = Gaia-TROI-00943** (Gaia DR4 2008099972007162368): transit found by Gaia, recovered in TESS (sectors 16, 17, 24). Period 2.756 d, radius ≈ 1.0 R_J around a Sun-like star. It passes the odd/even, secondary-eclipse, V-shape, stellar-density and LEO-Vetter tests, and both pixel-level tests (TESScut full-frame cut-outs; the target is preferred over all 54 neighbours). It appears in none of the catalogues checked (TOI, CTOI, exoplanet.eu, SIMBAD, VSX, TESS and Gaia eclipsing binaries). **Limitations:** mass not measured (a brown dwarf or a very low-mass star is still possible), crowded field, TRICERATOPS still running, no follow-up observations. Not submitted to ExoFOP.

## Installation

You need [uv](https://docs.astral.sh/uv/) and Git.

```sh
uv sync --all-groups                                     # minimum
uv sync --all-groups --extra vetting --extra agents      # + LEO-Vetter, TRICERATOPS, Claude agents
```

## Step 1: confirm the actual Gaia DR4 schema

Any value that could not be confirmed is `null` in `configs/`, marked "À VÉRIFIER" (to be checked). While a required value is `null`, the command that needs it stops with a clear message instead of guessing.

1. `uv run exohunter schema` writes [`docs/gaia_dr4_schema.md`](docs/gaia_dr4_schema.md) (every DR4 table and column). The log [`docs/verification_2026-12-05.md`](docs/verification_2026-12-05.md) records what is confirmed and what is missing.
2. The list of the 362 new candidates (from the tables of Binnenfeld et al. 2026) is rebuilt from the paper's LaTeX source by `studies/make_list_362.py` and set in `configs/campaigns/gaia_dr4_new_362.yaml` (`query.id_list`). The `gaia_dr4_transits` campaign (all 1,007 Gaia transit candidates) works without it.
3. Commit configuration changes with Git: every result records the code version.

## Step 2: run the pipeline

All at once:

```sh
uv run exohunter run --campaign gaia_dr4_transits --limit 10
```

Or step by step (same order as `run`):

| Command | What it does |
| --- | --- |
| `ingest` | candidate list, `gaia_source`, Gaia photometric time series (cached) |
| `crossmatch` | Gaia star ↔ TESS target (TIC), by identifier then by position |
| `tess` | TESS light curves and pixel files (MAST, cached); full-frame cut-outs (TESScut) when no pixel file exists |
| `detect` | transit search in TESS: at the Gaia period and its aliases, then a full search, then single transits |
| `vet-gaia` | Gaia tests: RUWE and orbits, radial velocities, photocentre, colour, neighbours |
| `vet-tess` | TESS tests: odd/even, secondary eclipse, V shape, centroid, PSF source test, LEO-Vetter; add `--triceratops` (slow, needs network) |
| `characterize` | transit fit (batman + emcee): radius, density, temperature, consistency |
| `novelty` | is the candidate already known? (ExoFOP TOI/CTOI, exoplanet.eu, Gaia, SIMBAD, VSX, TESS eclipsing binaries) |
| `combine` | calibrated probability with an interval (needs the reference set, below) |
| `verdict` | final status according to the rule in `configs/thresholds.yaml` |
| `agents` | summary and skeptical review written by Claude (paid, optional) |
| `report site` | HTML site of the results |

Every command accepts `--campaign`, and most accept `--cand EH-000001` (one candidate) or `--limit N`. A test that cannot be computed (service unavailable, too little data) is recorded as "inconclusive" or "not applicable", with the reason; it is never made up.

### Reference set (for `combine`)

The calibrated probability is learned from TOIs whose nature is known (confirmed planets CP/KP, false positives FP):

```sh
uv run exohunter ingest --campaign tess_reference
uv run exohunter run --campaign tess_reference          # same tests on the reference set
uv run exohunter run --campaign gaia_dr4_transits --reference tess_reference
```

Without a reference set, no candidate can become a "robust candidate": it stays "to follow up".

## Step 3: read the results

- `site/index.html`: table of all candidates (filters, sorting), opens in a browser without a server. Each candidate has its own page (`site/candidates/EH-….html`): plots, every test with its values, novelty, agent texts.
- Final statuses (the labels are in French in the code and site):
  - **candidat_robuste** (robust candidate): no critical test failed and a high calibrated probability (lower bound ≥ 0.7);
  - **faux_positif_probable** (likely false positive): a critical test failed, or a low probability;
  - **non_detecte_tess** (not detected by TESS): the transit does not appear in TESS;
  - **a_suivre** (to follow up): everything else.
- `site/exports/`: `catalog.csv` (everything), `ctoi_draft.csv` and `note_draft.md` (**drafts**; read `ctoi_draft_LISEZMOI.txt`).
- `reports/`: cross-match report and validation reports (`uv run exohunter validate injection|gaia|calibration`).
- Every value is in `data/results/exohunter.duckdb`, with the run (`run_id`) and code version that produced it. A new run never deletes anything: the database keeps the history and shows the latest value.

## Claude agents (optional, paid)

`exohunter agents` (or `run --agents`) asks Claude (`claude-opus-5-5`) to write a summary for each candidate, then a skeptical second opinion.

- **No numbers written by the model:** the agent cites values through placeholders (`{{metric:M-…}}`) that the code replaces with the value from the database. A text containing a hand-written number is rejected and not shown.
- Access: `ant auth login   # or set ANTHROPIC_API_KEY`. If Claude Code reports that its own login (`/login`) is expiring or has expired, run `/login` again before continuing; otherwise Claude Code may switch to that login without asking, which sends the conversation to the Console organisation and bills it there.
- If `claude-opus-5-5` is overloaded, the API may answer with another model (`agents.fallbacks: default` in `configs/thresholds.yaml`; set it to `null` to forbid this). The model actually used is stored with each text.
- Budget per candidate: `agents.max_iterations` and `agents.max_output_tokens_total`. Every call is logged (table `agent_log`).

`exohunter mcp` starts a local read-only MCP server on the database, to query results from Claude Code: `claude mcp add exohunter -- uv run --directory "$PWD" exohunter mcp`.

## What still needs checking (before trusting a real result)

- The list of 362 is rebuilt from the paper's tables, and its counts match the paper (1,007 Gaia transit candidates − 559 in the paper's master table − 86 vetted out = 362); a list published by the authors would be better.
- **Gaia DataLink** (astrometric, radial-velocity and G/BP/RP photometric time series): works since 6 December 2026 with `DATA_STRUCTURE=DATAMODEL_STANDARD` (the old value `INDIVIDUAL` is rejected). Columns confirmed on the real HAT-P-25 files (49 valid velocities, 78 astrometric epochs, 79 G measurements). As expected, the photocentre test is almost always "not applicable" (2 in-transit epochs for HAT-P-25). The service was intermittently down (503) on 6 December 2026.
- The photocentre test uses a simplified astrometric model (5 parameters); its real power is measured with `validate gaia`.
- The ExoFOP CTOI upload format (`ctoi_draft.csv`): compare with the official template before any manual submission.
- **The Gaia DR4 period is often an alias** (7 of 9 known planets in the real-data trial). When TESS sees a significant signal at another period, the TESS period is used for the tests; the candidate page says so.
- The centroid test is a flux-weighted centroid: near a brighter neighbour it is biased towards it, and is then "inconclusive". The `source_psf` test (PSF fit to the difference image) complements it.
- Stars observed only in full-frame images (FFI): pixel-level tests use TESScut cut-outs (`tess.ffi_cutouts`); the aperture given to TRICERATOPS is an approximate disc (`tess.cutout_aperture_radius_px`), not QLP's exact aperture.
- Services: the NASA Exoplanet Archive refuses automated clients (replaced by exoplanet.eu); the main CDS site returned 404 on 6 December 2026 (VizieR goes through the Harvard mirror, setting `novelty.vizier_server`; SIMBAD goes through the mirrors in `novelty.simbad_servers`, including simbad.idia.ac.za).

## Ground rules

- Downloaded files go into `data/raw/`, once, with their SHA-256 hash; they are never modified. `EXOHUNTER_OFFLINE=1` forbids all network access (only the cache is read).
- A command refuses to run if the code has uncommitted changes in Git (`--allow-dirty` to override; results are then marked `-dirty`).
- Thresholds are in `configs/thresholds.yaml` (`frozen: false` until they are pre-registered).
- Nothing is sent automatically to ExoFOP, arXiv or Zenodo.

## For developers

```sh
uv run ruff check . && uv run ruff format --check . && uv run mypy src && uv run pytest
```

Tests run offline (network access blocked) on simulated data, including a full `ingest → report site` run, and on small extracts of real data in `tests/fixtures/real/` (HAT-P-25, TOI-5330, a rotational variable; provenance and hashes in `provenance.json`, can be regenerated with `extract.py`).

## Licence

Code under the MIT licence (see [`LICENSE`](LICENSE)). Gaia (ESA) and TESS (MAST) data keep their own terms of use and citation requirements.
