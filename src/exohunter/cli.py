"""Point d'entrée `exohunter`."""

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

app = typer.Typer(
    help="Vérificateur de candidats de transit TESS avec Gaia DR4.", no_args_is_help=True
)
report_app = typer.Typer(help="Rapports HTML.", no_args_is_help=True)
app.add_typer(report_app, name="report")

AllowDirty = Annotated[
    bool,
    typer.Option("--allow-dirty", help="Accepter un dépôt Git modifié (résultats marqués -dirty)."),
]
CampaignOpt = Annotated[
    str, typer.Option("--campaign", "-c", help="Nom de la campagne (configs/campaigns).")
]


@app.command()
@handled
def schema() -> None:
    """Découvre le schéma réel de Gaia DR4 et l'écrit dans docs/gaia_dr4_schema.md."""
    ctx = Ctx.build(allow_dirty=True, need_version=False)
    tap = ctx.tap()
    prefix = ctx.settings.require_str("gaia.schema_prefix")
    found, cached = gaia.fetch_schema(tap, ctx.cache, prefix)
    out = ctx.root / ctx.settings.require_str("paths.docs") / "gaia_dr4_schema.md"
    gaia.write_schema_markdown(found, cached, out)
    typer.echo(f"{len(found.tables)} tables écrites dans {out}")
    wanted = [
        ctx.settings.get("gaia.source_table"),
        ctx.settings.get("gaia.epoch_photometry.table"),
        "gaiadr4.vari_planetary_transit",
        "gaiadr4.gaia_exoplanet_candidates",
    ]
    for t in [w for w in wanted if w]:
        mark = "présente" if t.lower() in found.tables else "ABSENTE"
        typer.echo(f"  {t} : {mark}")


@app.command()
@handled
def ingest(
    campaign: CampaignOpt,
    limit: Annotated[
        int | None, typer.Option(help="Ne traiter que les N premières sources.")
    ] = None,
    epochs: Annotated[
        bool, typer.Option(help="Télécharger aussi la photométrie par époque.")
    ] = True,
    allow_dirty: AllowDirty = False,
) -> None:
    """Télécharge (ou relit du cache) la liste, gaia_source et les séries ; remplit le registre."""
    ctx = Ctx.build(allow_dirty)
    camp = load_campaign(campaign, ctx.root)
    tap = ctx.tap()
    sch = ctx.schema(tap)
    if camp.get("kind") == "toi_reference":
        with ctx.run("ingest", camp) as (con, run):
            added = pipeline.stage_reference_ingest(
                ctx, con, run, camp, tap, sch, limit, typer.echo
            )
        typer.echo(f"Registre : {added} candidat(s) de référence ajouté(s) pour {campaign}")
        return
    cand_list, list_file = gaia.fetch_campaign_list(tap, ctx.cache, camp, sch, ctx.root)
    cols = gaia.campaign_columns(camp)
    if limit is not None:
        cand_list = cand_list[:limit]
    ids = [int(v) for v in cand_list[cols.id_column]]
    typer.echo(
        f"Liste : {len(ids)} sources "
        f"(fichier {list_file.path.name}, sha256 {list_file.sha256[:12]})"
    )

    sources, files = gaia.fetch_sources(tap, ctx.cache, ctx.settings, sch, ids)
    typer.echo(f"gaia_source : {len(sources)} lignes en {len(files)} lot(s)")

    if epochs:
        for n, sid in enumerate(ids, 1):
            table, cached = gaia.fetch_epoch_photometry(tap, ctx.cache, ctx.settings, sch, sid)
            typer.echo(
                f"  [{n}/{len(ids)}] {sid} : {len(table)} ligne(s), sha256 {cached.sha256[:12]}"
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
    typer.echo(f"Registre : {added} nouveau(x) candidat(s) pour {campaign}")


@app.command()
@handled
def crossmatch(campaign: CampaignOpt, allow_dirty: AllowDirty = False) -> None:
    """Croise les étoiles de la campagne avec le TIC : par identifiants (DR4 → DR3 → DR2),
    puis par position si la première voie ne donne pas de correspondance unique."""
    ctx = Ctx.build(allow_dirty)
    camp = load_campaign(campaign, ctx.root)
    if camp.get("kind") == "toi_reference":
        typer.echo(
            "Campagne de référence : la cible TIC vient de la table des TOI (déjà enregistrée)."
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
            typer.echo(f"Voie par identifiants : {len(dr2)}/{len(stars)} étoiles reliées à DR2")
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
    typer.echo("Statuts : " + ", ".join(f"{k} {v}" for k, v in sorted(counts.items())))


@app.command("gaia-period")
@handled
def gaia_period(
    campaign: CampaignOpt,
    cand: Annotated[
        list[str] | None, typer.Option("--cand", help="Identifiant EH-… (répétable).")
    ] = None,
    n: Annotated[int, typer.Option(help="Sinon, les N premiers candidats de la campagne.")] = 3,
    allow_dirty: AllowDirty = False,
) -> None:
    """Retrouve la période publiée par BLS sur la photométrie G par époque (porte de la phase 0)."""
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
            raise ConfigError("Aucun candidat : lancer d'abord exohunter ingest")
        passed = 0
        for cand_id, star_id, gid, period in rows:
            if period is None:
                raise ConfigError(
                    f"{cand_id} n'a pas de période d'entrée : renseigner query.columns.period"
                )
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
                f"{cand_id} (Gaia {gid}) : P_pub = {period:.6f} j, "
                f"P_bls = {res.best_period:.6f} j, écart = {res.rel_diff:.2e}, "
                f"{res.n_in_transit}/{res.n_points} époques en transit → {verdict}"
            )
    typer.echo(f"{passed}/{len(rows)} périodes retrouvées à {tol:.1%} près")


CandOpt = Annotated[list[str] | None, typer.Option("--cand", help="Identifiant EH-… (répétable).")]
LimitOpt = Annotated[int | None, typer.Option(help="Ne traiter que les N premiers candidats.")]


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
        typer.echo(f"{name} : {len(cands)} candidat(s), exécution {run.run_id}")
        return fn(ctx, con, run, cands, depth_unit)


@app.command()
@handled
def fetch(
    campaign: CampaignOpt,
    cand: CandOpt = None,
    limit: LimitOpt = None,
    tess_files: Annotated[bool, typer.Option("--tess/--no-tess", help="Fichiers TESS")] = True,
    gaia_files: Annotated[
        bool, typer.Option("--gaia/--no-gaia", help="Séries Gaia par époque (DataLink)")
    ] = True,
) -> None:
    """Téléchargement seul : remplit le cache sans garder la base ouverte.

    Les autres commandes peuvent tourner pendant ce temps ; les étapes tess et vet-gaia relisent
    ensuite le cache en quelques secondes. N'écrit aucun résultat.
    """
    ctx = Ctx.build(allow_dirty=True, need_version=False)
    targets = pipeline.fetch_targets(ctx.db_path, campaign, cand, limit)
    typer.echo(f"fetch : {len(targets)} cible(s) ; base refermée")
    failures = 0
    if tess_files:
        failures += pipeline.fetch_tess(ctx, targets, typer.echo)
    if gaia_files:
        failures += pipeline.fetch_gaia(ctx, targets, typer.echo)
    typer.echo(f"fetch terminé : {failures} échec(s)")


@app.command()
@handled
def tess(
    campaign: CampaignOpt,
    cand: CandOpt = None,
    limit: LimitOpt = None,
    allow_dirty: AllowDirty = False,
) -> None:
    """Module 1 : télécharge (ou relit) les courbes TESS et fichiers de pixels de chaque cible TIC."""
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
    """Module 3 : recherche guidée (période d'entrée et alias), recherche complète, monotransit."""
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
    """Module 5 : indicateurs statiques, vitesses radiales, photocentre, chromatisme, voisins."""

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
    triceratops: Annotated[bool, typer.Option(help="Lancer TRICERATOPS (réseau, lent).")] = False,
    allow_dirty: AllowDirty = False,
) -> None:
    """Module 4 : pair/impair, éclipse secondaire, forme en V, centroïde, LEO-Vetter, TRICERATOPS."""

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
    """Module 6 : ajustement batman + emcee, rayon, densité, température, tests de cohérence."""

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
    """Module 10 : recherche dans ExoFOP (TOI, CTOI), exoplanet.eu, Gaia DR4, SIMBAD, VSX, binaires TESS."""

    def fn(ctx: Ctx, con: Any, run: Any, cands: Any, u: str) -> None:
        tap = ctx.tap()
        pipeline.stage_novelty(ctx, con, cands, u, tap, ctx.schema(tap), typer.echo)

    _stage("novelty", campaign, cand, limit, allow_dirty, fn)


@app.command()
@handled
def combine(
    campaign: CampaignOpt,
    reference: Annotated[
        str, typer.Option(help="Campagne de référence étiquetée.")
    ] = "tess_reference",
    allow_dirty: AllowDirty = False,
) -> None:
    """Module 7 : apprend sur la référence (découpage par étoile), calibre, note la campagne."""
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
    """Statut final de chaque candidat selon la règle versionnée de thresholds.yaml."""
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
    """Modules 8 et 9 : synthèse et contre-expertise par Claude (API payante ; textes vérifiés)."""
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
    """Serveur MCP local (stdio), en lecture seule sur la base."""
    ctx = Ctx.build(allow_dirty=True, need_version=False)
    from exohunter.agents.mcp_server import build_server

    build_server(ctx.db_path).run("stdio")


@app.command()
@handled
def run(
    campaign: CampaignOpt,
    limit: LimitOpt = None,
    reference: Annotated[
        str | None, typer.Option(help="Campagne de référence pour le module 7.")
    ] = None,
    with_agents: Annotated[
        bool, typer.Option("--agents", help="Lancer aussi les agents (payant).")
    ] = False,
    triceratops: Annotated[bool, typer.Option(help="Lancer TRICERATOPS.")] = False,
    allow_dirty: AllowDirty = False,
) -> None:
    """Toutes les étapes dans l'ordre, chacune avec sa propre exécution."""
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
    """Écrit reports/crossmatch_<campagne>.html."""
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
        f"{out} : {data['total']} candidats — unique {c['unique']}, ambigu {c['ambiguous']}, "
        f"absent {c['missing']}, non traité {c['not_run']}"
    )


@report_app.command("site")
@handled
def report_site(campaign: CampaignOpt) -> None:
    """Module 11 : site/index.html, dossiers par candidat, exports (catalog, ctoi_draft, note)."""
    from exohunter.report.site import write_site

    ctx = Ctx.build(allow_dirty=True, need_version=False)
    load_campaign(campaign, ctx.root)
    con = connect(ctx.db_path)
    try:
        info = write_site(con, ctx.root, campaign, ctx.root / "site")
    finally:
        con.close()
    typer.echo(
        f"site/index.html : {info['n']} candidats — "
        + ", ".join(f"{k} {v}" for k, v in sorted(info["counts"].items()))
    )


validate_app = typer.Typer(help="Rapports de validation.", no_args_is_help=True)
app.add_typer(validate_app, name="validate")


@validate_app.command("injection")
@handled
def validate_injection(
    campaign: CampaignOpt,
    n_stars: Annotated[int, typer.Option(help="Étoiles (courbes en cache) utilisées.")] = 10,
    n_per_cell: Annotated[int, typer.Option(help="Injections par case.")] = 10,
) -> None:
    """Injection-récupération de transits dans de vraies courbes TESS (en cache)."""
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
        raise ConfigError("Aucune courbe TESS en cache : lancer d'abord exohunter tess")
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
        "Injection-récupération TESS",
        [
            f"{len(stars)} étoiles réelles (courbes en cache), {n_per_cell} injections par case, recherche guidée à la période injectée."
        ],
        [
            {
                "title": "Taux de récupération",
                "headers": ["Période (j)", "Rp/R*", "Récupérés", "Taux"],
                "rows": rows,
            }
        ],
        "voir runs",
    )
    typer.echo(f"{out}")


@validate_app.command("gaia")
@handled
def validate_gaia(
    n_trials: Annotated[int, typer.Option(help="Tirages par configuration.")] = 50,
) -> None:
    """Puissance et fausses alarmes des tests photocentre et vitesses radiales (simulations)."""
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
    # Moins de permutations pour la simulation (indiqué dans le rapport).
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
                "title": f"Photocentre — P = {period:g} j, durée {duration * 24:.1f} h",
                "note": "Échantillonnage synthétique (70 passages, 0,5 mas par passage, 200 permutations) : vraies époques DataLink non vérifiées.",
                "headers": [
                    "Déplacement pendant le transit (mas)",
                    "Taux de « fail »",
                    "Époques en transit",
                ],
                "rows": [[f"{s:g}", f"{f:.0%}", n] for s, f, n in res],
            }
        )
    for mc, label in [(0.3, "binaire (0,3 M☉)"), (0.001, "planète (≈ 1 MJ)")]:
        res_rv = validate.rv_power([2, 4, 6, 10, 20], mc, 1.0, 3.0, 1.0, n_trials, th, seed)
        tables.append(
            {
                "title": f"Vitesses radiales — compagnon {label}, P = 3 j, σ = 1 km/s",
                "headers": ["Époques valides", "pass", "fail", "inconclusive", "not_applicable"],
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
        "Puissance des tests Gaia (simulations)",
        [
            "Fraction des tirages classés « fail » selon le signal injecté ; la ligne à 0 mas donne le taux de fausses alarmes.",
            "Le test RV n'est applicable qu'au-delà de rv_min_valid_epochs époques valides (Blomme et al. 2026 : le plus souvent 2).",
        ],
        tables,
        "voir runs",
    )
    typer.echo(f"{out}")


@validate_app.command("calibration")
@handled
def validate_calibration(reference: Annotated[str, typer.Option()] = "tess_reference") -> None:
    """Courbe de fiabilité et scores du modèle du module 7 (après exohunter combine)."""
    import json

    from exohunter import validate

    ctx = Ctx.build(allow_dirty=True, need_version=False)
    src = ctx.path("paths.reports") / f"calibration_{reference}.json"
    if not src.exists():
        raise ConfigError(f"{src} absent : lancer d'abord exohunter combine")
    rep = json.loads(src.read_text())
    out = src.with_suffix(".html")
    validate.render(
        out,
        f"Calibration — modèle {rep['model_version']}",
        [
            f"Apprentissage {rep['n_train']}, calibration {rep['n_calibration']}, test {rep['n_test']} candidats ; "
            f"étoiles disjointes entre les trois : {'oui' if rep['groups_disjoint'] else 'NON'}.",
            f"Score de Brier {rep['brier']:.3f} ; AUC {rep['auc'] if rep['auc'] is None else round(rep['auc'], 3)} ; "
            f"largeur moyenne de l'intervalle de Venn-Abers {rep['interval_width_mean']:.3f}.",
        ],
        [
            {
                "title": "Fiabilité (échantillon de test)",
                "headers": ["p prédite (moyenne)", "fraction de planètes", "candidats"],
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
