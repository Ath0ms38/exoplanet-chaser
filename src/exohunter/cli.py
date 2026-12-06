"""`exohunter` entry point."""

from __future__ import annotations

import hashlib
from collections.abc import Sequence
from typing import Annotated, Any

import typer

from exohunter import pipeline
from exohunter.config import ConfigError, load_campaign
from exohunter.context import Ctx, handled
from exohunter.gaia_period import bls_period_check
from exohunter.ingest import gaia
from exohunter.ingest.catalogs import TicClient
from exohunter.registry import crossmatch as xm
from exohunter.registry import load
from exohunter.report import crossmatch as xm_report
from exohunter.store import Metric, connect, write_metrics
from exohunter.timescales import gaia_to_bjd_tdb

app = typer.Typer(help="Vetting of TESS transit candidates with Gaia DR4.", no_args_is_help=True)
report_app = typer.Typer(help="HTML reports.", no_args_is_help=True)
app.add_typer(report_app, name="report")

AllowDirty = Annotated[
    bool,
    typer.Option("--allow-dirty", help="Accept a modified Git repository (results marked -dirty)."),
]
CampaignOpt = Annotated[
    str, typer.Option("--campaign", "-c", help="Campaign name (configs/campaigns).")
]


@app.command()
@handled
def schema() -> None:
    """Discover the real Gaia DR4 schema and write it to docs/gaia_dr4_schema.md."""
    ctx = Ctx.build(allow_dirty=True, need_version=False)
    tap = ctx.tap()
    prefix = ctx.settings.require_str("gaia.schema_prefix")
    found, cached = gaia.fetch_schema(tap, ctx.cache, prefix)
    out = ctx.root / ctx.settings.require_str("paths.docs") / "gaia_dr4_schema.md"
    gaia.write_schema_markdown(found, cached, out)
    typer.echo(f"{len(found.tables)} tables written to {out}")
    wanted = [
        ctx.settings.get("gaia.source_table"),
        ctx.settings.get("gaia.epoch_photometry.table"),
        "gaiadr4.vari_planetary_transit",
        "gaiadr4.gaia_exoplanet_candidates",
    ]
    for t in [w for w in wanted if w]:
        mark = "present" if t.lower() in found.tables else "MISSING"
        typer.echo(f"  {t}: {mark}")


@app.command()
@handled
def ingest(
    campaign: CampaignOpt,
    limit: Annotated[int | None, typer.Option(help="Only process the first N sources.")] = None,
    epochs: Annotated[bool, typer.Option(help="Also download the per-epoch photometry.")] = True,
    allow_dirty: AllowDirty = False,
) -> None:
    """Download (or re-read from cache) the list, gaia_source and the series; fill the registry."""
    ctx = Ctx.build(allow_dirty)
    camp = load_campaign(campaign, ctx.root)
    tap = ctx.tap()
    sch = ctx.schema(tap)
    if camp.get("kind") == "toi_reference":
        with ctx.run("ingest", camp) as (con, run):
            added = pipeline.stage_reference_ingest(
                ctx, con, run, camp, tap, sch, limit, typer.echo
            )
        typer.echo(f"Registry: {added} reference candidate(s) added for {campaign}")
        return
    cand_list, list_file = gaia.fetch_campaign_list(tap, ctx.cache, camp, sch, ctx.root)
    cols = gaia.campaign_columns(camp)
    if limit is not None:
        cand_list = cand_list[:limit]
    ids = [int(v) for v in cand_list[cols.id_column]]
    typer.echo(
        f"List: {len(ids)} sources (file {list_file.path.name}, sha256 {list_file.sha256[:12]})"
    )

    sources, files = gaia.fetch_sources(tap, ctx.cache, ctx.settings, sch, ids)
    typer.echo(f"gaia_source: {len(sources)} rows in {len(files)} batch(es)")

    if epochs:
        for n, sid in enumerate(ids, 1):
            table, cached = gaia.fetch_epoch_photometry(tap, ctx.cache, ctx.settings, sch, sid)
            typer.echo(
                f"  [{n}/{len(ids)}] {sid}: {len(table)} row(s), sha256 {cached.sha256[:12]}"
            )

    with ctx.run("ingest", camp) as (con, _run):
        star_ids = load.upsert_stars(
            con, sources, ctx.settings.require_str("gaia.source_id_column")
        )
        added = load.register_candidates(
            con,
            camp,
            cols,
            cand_list,
            star_ids,
            sch,
            lambda: ctx.settings.require_float("gaia.time_zero_point_jd"),
        )
    typer.echo(f"Registry: {added} new candidate(s) for {campaign}")


@app.command()
@handled
def crossmatch(campaign: CampaignOpt, allow_dirty: AllowDirty = False) -> None:
    """Cross-match the campaign stars with the TIC: by identifiers (DR4 → DR3 → DR2),
    then by position if the first route does not give a unique match."""
    ctx = Ctx.build(allow_dirty)
    camp = load_campaign(campaign, ctx.root)
    if camp.get("kind") == "toi_reference":
        typer.echo(
            "Reference campaign: the TIC target comes from the TOI table (already recorded)."
        )
        return
    s = ctx.settings
    gaia_epoch = s.require_float("crossmatch.gaia_epoch")
    tic_epoch = s.require_float("crossmatch.tic_epoch")
    radius = s.require_float("crossmatch.radius_arcsec")
    max_dmag = s.require_float("crossmatch.max_delta_mag")
    tic = TicClient(ctx.cache, s.require_float("mast.min_interval_s"))
    counts: dict[str, int] = {}
    with ctx.run("crossmatch", camp) as (con, run):
        stars = load.campaign_stars(con, campaign)
        dr2: dict[int, list[int]] = {}
        by_dr2: dict[int, list[xm.TicRow]] = {}
        if s.get("crossmatch.id_route", False):
            tap = ctx.tap()
            dr2 = pipeline.dr2_map(ctx, tap, ctx.schema(tap), [st.gaia_dr4_id for st in stars])
            all_dr2 = sorted({d for ds in dr2.values() for d in ds})
            if all_dr2:
                table, _ = tic.by_gaia_dr2(all_dr2)
                for row in load.tic_rows(table):
                    if row.gaia_dr2_id is not None:
                        by_dr2.setdefault(row.gaia_dr2_id, []).append(row)
            typer.echo(f"Identifier route: {len(dr2)}/{len(stars)} stars linked to DR2")
        for n, star in enumerate(stars, 1):
            matches: list[xm.Match] = []
            if star.gaia_dr4_id in dr2:
                rows = [r for d in dr2[star.gaia_dr4_id] for r in by_dr2.get(d, [])]
                matches = xm.match_by_id(star, rows, gaia_epoch, tic_epoch)
            if not matches or xm.overall_flag(matches) != "unique":
                table, _ = tic.cone(star.ra, star.dec, radius + 5.0)
                matches = xm.match_by_position(
                    star, load.tic_rows(table), radius, max_dmag, gaia_epoch, tic_epoch
                )
            flag = load.write_crossmatch(con, run, star.star_id, matches)
            load.mark_status(con, campaign, star.star_id, "crossmatched")
            key = f"{flag} ({matches[0].method})"
            counts[key] = counts.get(key, 0) + 1
            if n % 25 == 0 or n == len(stars):
                typer.echo(f"  {n}/{len(stars)}")
    typer.echo("Statuses: " + ", ".join(f"{k} {v}" for k, v in sorted(counts.items())))


@app.command("gaia-period")
@handled
def gaia_period(
    campaign: CampaignOpt,
    cand: Annotated[
        list[str] | None, typer.Option("--cand", help="EH-… identifier (repeatable).")
    ] = None,
    n: Annotated[int, typer.Option(help="Otherwise, the first N candidates of the campaign.")] = 3,
    allow_dirty: AllowDirty = False,
) -> None:
    """Recover the published period with BLS on the per-epoch G photometry (phase 0 gate)."""
    ctx = Ctx.build(allow_dirty)
    camp = load_campaign(campaign, ctx.root)
    s = ctx.settings
    zero_point = s.require_float("gaia.time_zero_point_jd")
    tol = ctx.thresholds.require_float("phase0.period_rel_tol")
    tap = ctx.tap()
    sch = ctx.schema(tap)
    with ctx.run("gaia_period", camp) as (con, run):
        sql = (
            "SELECT c.cand_id, c.star_id, s.gaia_dr4_id, c.period_in FROM candidates c "
            "JOIN stars s USING (star_id) WHERE c.campaign = ?"
        )
        params: list[Any] = [campaign]
        if cand:
            sql += f" AND c.cand_id IN ({', '.join('?' for _ in cand)})"
            params += cand
        sql += " ORDER BY c.cand_id"
        rows = con.execute(sql, params).fetchall()
        if not cand:
            rows = rows[:n]
        if not rows:
            raise ConfigError("No candidate: run exohunter ingest first")
        passed = 0
        for cand_id, star_id, gid, period in rows:
            if period is None:
                raise ConfigError(f"{cand_id} has no input period: set query.columns.period")
            table, cached = gaia.fetch_epoch_photometry(tap, ctx.cache, s, sch, int(gid))
            series = gaia.extract_series(table, s, int(gid), cached.sha256)
            t_bjd = gaia_to_bjd_tdb(series.t_gaia, zero_point)
            res = bls_period_check(
                t_bjd,
                series.mag,
                float(period),
                s.require_float("gaia_period.window_frac"),
                s.require_int("gaia_period.n_periods"),
                [float(d) for d in s.require("gaia_period.durations_d")],
            )
            verdict = "pass" if res.rel_diff <= tol else "fail"
            passed += verdict == "pass"
            inputs = hashlib.sha256(f"{cached.sha256}:{period}:{zero_point}".encode()).hexdigest()

            values = [
                ("P_bls", res.best_period, "d", verdict),
                ("P_rel_diff", res.rel_diff, None, verdict),
                ("n_points", float(res.n_points), None, "not_applicable"),
                ("n_in_transit", float(res.n_in_transit), None, "not_applicable"),
            ]
            write_metrics(
                con,
                run,
                [
                    Metric(cand_id, star_id, "phase0", "gaia_period", name, val, v, inputs, unit)
                    for name, val, unit, v in values
                ],
            )
            typer.echo(
                f"{cand_id} (Gaia {gid}): P_pub = {period:.6f} d, "
                f"P_bls = {res.best_period:.6f} d, difference = {res.rel_diff:.2e}, "
                f"{res.n_in_transit}/{res.n_points} epochs in transit → {verdict}"
            )
    typer.echo(f"{passed}/{len(rows)} periods recovered within {tol:.1%}")


CandOpt = Annotated[list[str] | None, typer.Option("--cand", help="EH-… identifier (repeatable).")]
LimitOpt = Annotated[int | None, typer.Option(help="Only process the first N candidates.")]


def _stage(
    name: str,
    campaign: str,
    cand: Sequence[str] | None,
    limit: int | None,
    allow_dirty: bool,
    fn: Any,
) -> Any:
    ctx = Ctx.build(allow_dirty)
    camp = load_campaign(campaign, ctx.root)
    depth_unit = camp.require_str("query.depth_unit")
    with ctx.run(name, camp) as (con, run):
        cands = pipeline.candidates(con, campaign, cand, limit)
        typer.echo(f"{name}: {len(cands)} candidate(s), run {run.run_id}")
        return fn(ctx, con, run, cands, depth_unit)


@app.command()
@handled
def fetch(
    campaign: CampaignOpt,
    cand: CandOpt = None,
    limit: LimitOpt = None,
    tess_files: Annotated[bool, typer.Option("--tess/--no-tess", help="TESS files")] = True,
    gaia_files: Annotated[
        bool, typer.Option("--gaia/--no-gaia", help="Per-epoch Gaia series (DataLink)")
    ] = True,
) -> None:
    """Download only: fill the cache without keeping the database open.

    Other commands can run in the meantime; the tess and vet-gaia stages then re-read
    the cache in a few seconds. Writes no result.
    """
    ctx = Ctx.build(allow_dirty=True, need_version=False)
    targets = pipeline.fetch_targets(ctx.db_path, campaign, cand, limit)
    typer.echo(f"fetch: {len(targets)} target(s); database closed")
    failures = 0
    if tess_files:
        failures += pipeline.fetch_tess(ctx, targets, typer.echo)
    if gaia_files:
        failures += pipeline.fetch_gaia(ctx, targets, typer.echo)
    typer.echo(f"fetch finished: {failures} failure(s)")


@app.command()
@handled
def tess(
    campaign: CampaignOpt,
    cand: CandOpt = None,
    limit: LimitOpt = None,
    allow_dirty: AllowDirty = False,
) -> None:
    """Module 1: download (or re-read) the TESS light curves and pixel files of each TIC target."""
    _stage(
        "tess",
        campaign,
        cand,
        limit,
        allow_dirty,
        lambda ctx, con, run, cands, _u: pipeline.stage_tess(ctx, con, run, cands, typer.echo),
    )


@app.command()
@handled
def detect(
    campaign: CampaignOpt,
    cand: CandOpt = None,
    limit: LimitOpt = None,
    allow_dirty: AllowDirty = False,
) -> None:
    """Module 3: guided search (input period and aliases), full search, monotransit."""
    _stage(
        "detect",
        campaign,
        cand,
        limit,
        allow_dirty,
        lambda ctx, con, run, cands, u: pipeline.stage_detect(ctx, con, run, cands, u, typer.echo),
    )


def _stars(ctx: Ctx, cands: Sequence[pipeline.Cand]) -> tuple[Any, Any, dict[int, Any]]:
    tap = ctx.tap()
    sch = ctx.schema(tap)
    return tap, sch, pipeline.stellar_params(ctx, tap, sch, [c.gaia_id for c in cands], typer.echo)


@app.command("vet-gaia")
@handled
def vet_gaia(
    campaign: CampaignOpt,
    cand: CandOpt = None,
    limit: LimitOpt = None,
    allow_dirty: AllowDirty = False,
) -> None:
    """Module 5: static indicators, radial velocities, photocentre, chromaticity, neighbours."""

    def fn(ctx: Ctx, con: Any, run: Any, cands: Any, u: str) -> None:
        tap, sch, stars = _stars(ctx, cands)
        pipeline.stage_vet_gaia(ctx, con, run, cands, u, tap, sch, stars, typer.echo)

    _stage("vet_gaia", campaign, cand, limit, allow_dirty, fn)


@app.command("vet-tess")
@handled
def vet_tess(
    campaign: CampaignOpt,
    cand: CandOpt = None,
    limit: LimitOpt = None,
    triceratops: Annotated[bool, typer.Option(help="Run TRICERATOPS (network, slow).")] = False,
    allow_dirty: AllowDirty = False,
) -> None:
    """Module 4: odd/even, secondary eclipse, V shape, centroid, LEO-Vetter, TRICERATOPS."""

    def fn(ctx: Ctx, con: Any, run: Any, cands: Any, u: str) -> None:
        tap, sch, stars = _stars(ctx, cands)
        neigh = None
        if triceratops:
            neigh = {}
            for c in cands:
                neigh[c.cand_id] = pipeline.gaia_neighbours(
                    ctx, tap, sch, c, 10 * 21.0, "gaia_cone_triceratops"
                )
        bright = pipeline.bright_neighbours(ctx, tap, sch, cands, typer.echo)
        pipeline.stage_vet_tess(ctx, con, run, cands, u, stars, neigh, typer.echo, bright)

    _stage("vet_tess", campaign, cand, limit, allow_dirty, fn)


@app.command()
@handled
def characterize(
    campaign: CampaignOpt,
    cand: CandOpt = None,
    limit: LimitOpt = None,
    allow_dirty: AllowDirty = False,
) -> None:
    """Module 6: batman + emcee fit, radius, density, temperature, consistency tests."""

    def fn(ctx: Ctx, con: Any, run: Any, cands: Any, u: str) -> None:
        _, _, stars = _stars(ctx, cands)
        pipeline.stage_characterize(ctx, con, run, cands, u, stars, typer.echo)

    _stage("characterize", campaign, cand, limit, allow_dirty, fn)


@app.command()
@handled
def novelty(
    campaign: CampaignOpt,
    cand: CandOpt = None,
    limit: LimitOpt = None,
    allow_dirty: AllowDirty = False,
) -> None:
    """Module 10: search in ExoFOP (TOI, CTOI), exoplanet.eu, Gaia DR4, SIMBAD, VSX, TESS binaries."""

    def fn(ctx: Ctx, con: Any, run: Any, cands: Any, u: str) -> None:
        tap = ctx.tap()
        pipeline.stage_novelty(ctx, con, cands, u, tap, ctx.schema(tap), typer.echo)

    _stage("novelty", campaign, cand, limit, allow_dirty, fn)


@app.command()
@handled
def combine(
    campaign: CampaignOpt,
    reference: Annotated[str, typer.Option(help="Labelled reference campaign.")] = "tess_reference",
    allow_dirty: AllowDirty = False,
) -> None:
    """Module 7: train on the reference (split by star), calibrate, score the campaign."""
    _stage(
        "combine",
        campaign,
        None,
        None,
        allow_dirty,
        lambda ctx, con, run, cands, _u: pipeline.stage_combine(
            ctx, con, run, reference, cands, typer.echo
        ),
    )


@app.command()
@handled
def verdict(campaign: CampaignOpt, allow_dirty: AllowDirty = False) -> None:
    """Final status of each candidate according to the versioned rule in thresholds.yaml."""
    _stage(
        "verdict",
        campaign,
        None,
        None,
        allow_dirty,
        lambda ctx, con, run, cands, _u: pipeline.stage_verdict(ctx, con, run, cands, typer.echo),
    )


@app.command()
@handled
def agents(
    campaign: CampaignOpt,
    cand: CandOpt = None,
    limit: LimitOpt = None,
    allow_dirty: AllowDirty = False,
) -> None:
    """Modules 8 and 9: summary and second opinion by Claude (paid API; texts verified)."""
    from exohunter.agents.llm import AgentError, make_client

    try:
        client = make_client()
    except AgentError as exc:
        raise ConfigError(str(exc)) from exc
    _stage(
        "agents",
        campaign,
        cand,
        limit,
        allow_dirty,
        lambda ctx, con, run, cands, _u: pipeline.stage_agents(
            ctx, con, run, cands, client, typer.echo
        ),
    )


@app.command()
def mcp() -> None:
    """Local MCP server (stdio), read-only on the database."""
    ctx = Ctx.build(allow_dirty=True, need_version=False)
    from exohunter.agents.mcp_server import build_server

    build_server(ctx.db_path).run("stdio")


@app.command()
@handled
def run(
    campaign: CampaignOpt,
    limit: LimitOpt = None,
    reference: Annotated[str | None, typer.Option(help="Reference campaign for module 7.")] = None,
    with_agents: Annotated[
        bool, typer.Option("--agents", help="Also run the agents (paid).")
    ] = False,
    triceratops: Annotated[bool, typer.Option(help="Run TRICERATOPS.")] = False,
    allow_dirty: AllowDirty = False,
) -> None:
    """All stages in order, each with its own run."""
    steps: list[tuple[str, Any]] = [
        (
            "ingest",
            lambda: ingest(campaign=campaign, limit=limit, epochs=False, allow_dirty=allow_dirty),
        ),
        ("crossmatch", lambda: crossmatch(campaign=campaign, allow_dirty=allow_dirty)),
        ("tess", lambda: tess(campaign=campaign, cand=None, limit=limit, allow_dirty=allow_dirty)),
        (
            "detect",
            lambda: detect(campaign=campaign, cand=None, limit=limit, allow_dirty=allow_dirty),
        ),
        (
            "vet-gaia",
            lambda: vet_gaia(campaign=campaign, cand=None, limit=limit, allow_dirty=allow_dirty),
        ),
        (
            "vet-tess",
            lambda: vet_tess(
                campaign=campaign,
                cand=None,
                limit=limit,
                triceratops=triceratops,
                allow_dirty=allow_dirty,
            ),
        ),
        (
            "characterize",
            lambda: characterize(
                campaign=campaign, cand=None, limit=limit, allow_dirty=allow_dirty
            ),
        ),
        (
            "novelty",
            lambda: novelty(campaign=campaign, cand=None, limit=limit, allow_dirty=allow_dirty),
        ),
    ]
    if reference:
        steps.append(
            (
                "combine",
                lambda: combine(campaign=campaign, reference=reference, allow_dirty=allow_dirty),
            )
        )
    steps.append(("verdict", lambda: verdict(campaign=campaign, allow_dirty=allow_dirty)))
    if with_agents:
        steps.append(
            (
                "agents",
                lambda: agents(campaign=campaign, cand=None, limit=limit, allow_dirty=allow_dirty),
            )
        )
    steps.append(("report site", lambda: report_site(campaign=campaign)))
    for name, step in steps:
        typer.secho(f"== {name}", bold=True)
        step()


@report_app.command("crossmatch")
@handled
def report_crossmatch(campaign: CampaignOpt) -> None:
    """Write reports/crossmatch_<campaign>.html."""
    ctx = Ctx.build(allow_dirty=True, need_version=False)
    camp = load_campaign(campaign, ctx.root)
    out = ctx.root / ctx.settings.require_str("paths.reports") / f"crossmatch_{campaign}.html"
    con = connect(ctx.db_path)
    try:
        data = xm_report.render(con, campaign, camp.get("expected_count"), out)
    finally:
        con.close()
    c = data["counts"]
    typer.echo(
        f"{out}: {data['total']} candidates — unique {c['unique']}, ambiguous {c['ambiguous']}, "
        f"missing {c['missing']}, not run {c['not_run']}"
    )


@report_app.command("site")
@handled
def report_site(campaign: CampaignOpt) -> None:
    """Module 11: site/index.html, one dossier per candidate, exports (catalog, ctoi_draft, note)."""
    from exohunter.report.site import write_site

    ctx = Ctx.build(allow_dirty=True, need_version=False)
    load_campaign(campaign, ctx.root)
    con = connect(ctx.db_path)
    try:
        info = write_site(con, ctx.root, campaign, ctx.root / "site")
    finally:
        con.close()
    typer.echo(
        f"site/index.html: {info['n']} candidates — "
        + ", ".join(f"{k} {v}" for k, v in sorted(info["counts"].items()))
    )


validate_app = typer.Typer(help="Validation reports.", no_args_is_help=True)
app.add_typer(validate_app, name="validate")


@validate_app.command("injection")
@handled
def validate_injection(
    campaign: CampaignOpt,
    n_stars: Annotated[int, typer.Option(help="Stars used (light curves in cache).")] = 10,
    n_per_cell: Annotated[int, typer.Option(help="Injections per cell.")] = 10,
) -> None:
    """Injection-recovery of transits in real TESS light curves (in cache)."""
    from exohunter import validate
    from exohunter.vetting import Thresholds

    ctx = Ctx.build(allow_dirty=True, need_version=False)
    con = connect(ctx.db_path)
    try:
        stars = []
        for c in pipeline.candidates(con, campaign):
            tic, _ = pipeline.tic_for(con, c.star_id)
            if tic is None:
                continue
            try:
                lcs, _ = pipeline.tess_data(ctx, tic, with_tpf=False)
            except Exception:
                continue
            if lcs:
                stars.append(lcs)
            if len(stars) >= n_stars:
                break
    finally:
        con.close()
    if not stars:
        raise ConfigError("No TESS light curve in cache: run exohunter tess first")
    th = Thresholds(ctx.thresholds, "detect")
    periods, radii = [1.0, 3.0, 10.0, 30.0], [0.01, 0.02, 0.05, 0.1]
    cells = validate.injection_recovery(
        stars, periods, radii, n_per_cell, th, ctx.thresholds.require_int("characterize.seed")
    )
    rows = [
        [f"{c.period:g}", f"{c.rp:g}", f"{c.recovered}/{c.total}", f"{c.recovered / c.total:.0%}"]
        for c in cells
    ]
    out = ctx.path("paths.reports") / f"injection_{campaign}.html"
    validate.render(
        out,
        "TESS injection-recovery",
        [
            f"{len(stars)} real stars (light curves in cache), {n_per_cell} injections per cell, guided search at the injected period."
        ],
        [
            {
                "title": "Recovery rate",
                "headers": ["Period (d)", "Rp/R*", "Recovered", "Rate"],
                "rows": rows,
            }
        ],
        "see runs",
    )
    typer.echo(f"{out}")


@validate_app.command("gaia")
@handled
def validate_gaia(
    n_trials: Annotated[int, typer.Option(help="Draws per configuration.")] = 50,
) -> None:
    """Power and false alarms of the photocentre and radial-velocity tests (simulations)."""
    from dataclasses import replace

    import numpy as np

    from exohunter import validate
    from exohunter.vetting import Thresholds

    ctx = Ctx.build(allow_dirty=True, need_version=False)
    th = Thresholds(ctx.thresholds, "vet_gaia")
    th_fast = Thresholds(ctx.thresholds, "vet_gaia")
    seed = th.i("seed")
    rng = np.random.default_rng(seed)
    base = validate.synthetic_astrometry(rng, 70, 0.5)
    # Fewer permutations for the simulation (stated in the report).
    th_fast.cfg = type(ctx.thresholds)(
        {
            **ctx.thresholds.as_dict(),
            "vet_gaia": {**ctx.thresholds.as_dict()["vet_gaia"], "photocenter_n_permutations": 200},
        },
        "validation",
    )
    tables = []
    for period, duration in [(1.5, 0.08), (5.0, 0.12), (15.0, 0.2)]:
        res = validate.photocenter_power(
            replace(base), period, duration, [0.0, 0.5, 1.0, 2.0, 5.0], n_trials, th_fast, seed
        )
        tables.append(
            {
                "title": f"Photocentre — P = {period:g} d, duration {duration * 24:.1f} h",
                "note": "Synthetic sampling (70 scans, 0.5 mas per scan, 200 permutations): real DataLink epochs not checked.",
                "headers": [
                    "Shift during transit (mas)",
                    '"fail" rate',
                    "Epochs in transit",
                ],
                "rows": [[f"{s:g}", f"{f:.0%}", n] for s, f, n in res],
            }
        )
    for mc, label in [(0.3, "binary (0.3 M☉)"), (0.001, "planet (≈ 1 MJ)")]:
        res_rv = validate.rv_power([2, 4, 6, 10, 20], mc, 1.0, 3.0, 1.0, n_trials, th, seed)
        tables.append(
            {
                "title": f"Radial velocities — {label} companion, P = 3 d, σ = 1 km/s",
                "headers": ["Valid epochs", "pass", "fail", "inconclusive", "not_applicable"],
                "rows": [
                    [
                        n,
                        *(
                            f"{d[k]:.0%}"
                            for k in ("pass", "fail", "inconclusive", "not_applicable")
                        ),
                    ]
                    for n, d in res_rv
                ],
            }
        )
    out = ctx.path("paths.reports") / "gaia_power.html"
    validate.render(
        out,
        "Power of the Gaia tests (simulations)",
        [
            'Fraction of draws classified "fail" depending on the injected signal; the 0 mas row gives the false-alarm rate.',
            "The RV test is only applicable beyond rv_min_valid_epochs valid epochs (Blomme et al. 2026: most often 2).",
        ],
        tables,
        "see runs",
    )
    typer.echo(f"{out}")


@validate_app.command("calibration")
@handled
def validate_calibration(reference: Annotated[str, typer.Option()] = "tess_reference") -> None:
    """Reliability curve and scores of the module 7 model (after exohunter combine)."""
    import json

    from exohunter import validate

    ctx = Ctx.build(allow_dirty=True, need_version=False)
    src = ctx.path("paths.reports") / f"calibration_{reference}.json"
    if not src.exists():
        raise ConfigError(f"{src} not found: run exohunter combine first")
    rep = json.loads(src.read_text())
    out = src.with_suffix(".html")
    validate.render(
        out,
        f"Calibration — model {rep['model_version']}",
        [
            f"Training {rep['n_train']}, calibration {rep['n_calibration']}, test {rep['n_test']} candidates; "
            f"stars disjoint across the three: {'yes' if rep['groups_disjoint'] else 'NO'}.",
            f"Brier score {rep['brier']:.3f}; AUC {rep['auc'] if rep['auc'] is None else round(rep['auc'], 3)}; "
            f"mean width of the Venn-Abers interval {rep['interval_width_mean']:.3f}.",
        ],
        [
            {
                "title": "Reliability (test sample)",
                "headers": ["predicted p (mean)", "fraction of planets", "candidates"],
                "rows": [
                    [f"{b['p_mean']:.2f}", f"{b['frac_pos']:.2f}", int(b["n"])]
                    for b in rep["reliability"]
                ],
            }
        ],
        rep["model_version"],
    )
    typer.echo(f"{out}")


if __name__ == "__main__":
    app()
