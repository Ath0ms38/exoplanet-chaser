"""Étapes du pipeline (modules 1 à 7 et 10), appelées par la ligne de commande.

Chaque étape ouvre une exécution (`runs`), traite les candidats un par un et écrit ses
résultats dans `metrics`. Une erreur de données sur un candidat est consignée (métrique
`<étape>_error`, verdict inconclusive) sans arrêter les autres.
"""

from __future__ import annotations

import json
import math
import multiprocessing as mp
import os
from collections.abc import Callable, Iterator, Sequence
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor, as_completed
from dataclasses import dataclass
from functools import partial
from pathlib import Path
from typing import Any, TypeVar

import duckdb
import httpx
import numpy as np
import numpy.typing as npt
from astropy.table import Table

from exohunter.characterize import fit as charfit
from exohunter.characterize.stellar import StellarParams
from exohunter.config import Config, ConfigError
from exohunter.context import DATA_ERRORS, Ctx
from exohunter.detect import lightcurve as lcmod
from exohunter.detect import search
from exohunter.ingest import gaia
from exohunter.ingest.cache import CacheMiss
from exohunter.ingest.catalogs import fetch_exofop_toi
from exohunter.ingest.tap import TapClient, TapError
from exohunter.ingest.tess import (
    LightCurve,
    PixelFile,
    TessClient,
    best_per_sector,
    read_cutout,
    read_lightcurve,
    read_pixelfile,
)
from exohunter.registry.crossmatch import propagate, separation_arcsec
from exohunter.store import Metric, Run, write_metrics
from exohunter.timescales import gaia_to_bjd_tdb
from exohunter.vet_gaia import epochs as gepochs
from exohunter.vet_gaia import tests as gtests
from exohunter.vet_tess import centroid as cmod
from exohunter.vet_tess import leo, photometric, triceratops_dr4
from exohunter.vetting import (
    TestResult,
    Thresholds,
    Value,
    hash_inputs,
    inconclusive,
    not_applicable,
)

Echo = Callable[[str], None]


# --------------------------------------------------------------------------- candidats


@dataclass(frozen=True)
class Cand:
    cand_id: str
    star_id: str
    gaia_id: int
    ra: float
    dec: float
    pmra: float | None
    pmdec: float | None
    g_mag: float | None
    period_in: float | None
    t0_in: float | None
    depth_in: float | None
    duration_in: float | None


def candidates(
    con: duckdb.DuckDBPyConnection,
    campaign: str,
    cand_ids: Sequence[str] | None = None,
    limit: int | None = None,
) -> list[Cand]:
    sql = (
        "SELECT c.cand_id, c.star_id, s.gaia_dr4_id, s.ra, s.dec, s.pmra, s.pmdec, s.phot_g_mean_mag, "
        "c.period_in, c.t0_in, c.depth_in, c.duration_in FROM candidates c JOIN stars s USING (star_id) "
        "WHERE c.campaign = ?"
    )
    params: list[Any] = [campaign]
    if cand_ids:
        sql += f" AND c.cand_id IN ({', '.join('?' for _ in cand_ids)})"
        params += list(cand_ids)
    rows = [Cand(*r) for r in con.execute(sql + " ORDER BY c.cand_id", params).fetchall()]
    if not rows:
        raise ConfigError(
            f"Aucun candidat pour la campagne {campaign} : lancer d'abord exohunter ingest"
        )
    return rows[:limit] if limit else rows


def depth_fraction(depth: float | None, unit: str) -> float | None:
    """Profondeur d'entrée → fraction de flux (`query.depth_unit` de la campagne)."""
    if depth is None:
        return None
    if unit == "mmag":
        return 1.0 - 10 ** (-0.4 * depth / 1000.0)
    if unit == "ppm":
        return depth * 1e-6
    if unit == "frac":
        return depth
    raise ConfigError(f"query.depth_unit inconnu : {unit}")


def tic_for(con: duckdb.DuckDBPyConnection, star_id: str) -> tuple[int | None, str]:
    row = con.execute(
        "SELECT tic_id, flag FROM crossmatch_latest WHERE star_id = ? ORDER BY rank LIMIT 1",
        [star_id],
    ).fetchone()
    if row is None:
        return None, "not_run"
    return (int(row[0]) if row[0] is not None else None), str(row[1])


def latest_value(
    con: duckdb.DuckDBPyConnection, cand_id: str, test: str, name: str
) -> tuple[float | None, str | None]:
    row = con.execute(
        "SELECT value, verdict FROM metrics_latest WHERE cand_id = ? AND test = ? AND name = ?",
        [cand_id, test, name],
    ).fetchone()
    return (None, None) if row is None else (row[0], row[1])


@dataclass(frozen=True)
class Eph:
    period: float
    t0: float
    duration: float
    depth: float | None
    source: str  # gaia, tess (recherche guidée) ou tess_full (recherche complète)

    @property
    def from_tess(self) -> bool:
        return self.source in ("tess", "tess_full")


def input_ephemeris(c: Cand, depth_unit: str) -> Eph | None:
    # Période absente, nulle ou non finie (TOI à transit unique : période 0 sur ExoFOP) :
    # pas d'éphéméride périodique.
    if c.period_in is None or c.t0_in is None or not math.isfinite(c.period_in) or c.period_in <= 0:
        return None
    dur = c.duration_in if c.duration_in and c.duration_in > 0 else 0.1
    return Eph(c.period_in, c.t0_in, dur, depth_fraction(c.depth_in, depth_unit), "input")


def tess_ephemeris(con: duckdb.DuckDBPyConnection, c: Cand, depth_unit: str) -> Eph | None:
    """Éphéméride TESS retenue par la détection, sinon celle d'entrée."""
    p, v = latest_value(con, c.cand_id, "tess_ephemeris", "period")
    if p is not None and v == "pass":
        vals = [
            latest_value(con, c.cand_id, "tess_ephemeris", k)[0]
            for k in ("t0", "duration", "depth")
        ]
        full = latest_value(con, c.cand_id, "tess_ephemeris", "from_full_search")[0]
        if vals[0] is not None and vals[1] is not None:
            return Eph(p, vals[0], vals[1], vals[2], "tess_full" if full else "tess")
    p, v = latest_value(con, c.cand_id, "guided_search", "period")
    if p is not None and v == "pass":
        t0 = latest_value(con, c.cand_id, "guided_search", "t0")[0]
        dur = latest_value(con, c.cand_id, "guided_search", "duration")[0]
        depth = latest_value(con, c.cand_id, "guided_search", "depth")[0]
        if t0 is not None and dur is not None:
            return Eph(p, t0, dur, depth, "tess")
    return input_ephemeris(c, depth_unit)


def write(
    con: duckdb.DuckDBPyConnection, run: Run, c: Cand, results: Sequence[TestResult], inputs: str
) -> None:
    metrics: list[Metric] = []
    for r in results:
        metrics += r.to_metrics(c.cand_id, c.star_id, inputs)
    write_metrics(con, run, metrics)


def record_error(
    con: duckdb.DuckDBPyConnection,
    run: Run,
    c: Cand,
    stage: str,
    exc: BaseException | Failure,
    echo: Echo,
) -> None:
    msg = (str(exc) if isinstance(exc, Failure) else f"{type(exc).__name__}: {exc}")[:500]
    write(
        con,
        run,
        c,
        [TestResult(f"{stage}_error", stage, [], "inconclusive", msg)],
        hash_inputs(msg),
    )
    echo(f"  {c.cand_id} : erreur ({msg})")


# --------------------------------------------------------------------------- calcul en parallèle


@dataclass(frozen=True)
class Failure:
    """Erreur de données survenue dans un processus de calcul (type et message seulement)."""

    kind: str
    message: str

    def __str__(self) -> str:
        return f"{self.kind}: {self.message}"


R = TypeVar("R")


def n_workers(ctx: Ctx) -> int:
    """Processus de calcul : EXOHUNTER_WORKERS, sinon compute.workers (0 = moitié des cœurs)."""
    raw = os.environ.get("EXOHUNTER_WORKERS") or ctx.settings.get("compute.workers", 1)
    n = int(raw)
    return n if n > 0 else max(1, (os.cpu_count() or 2) // 2)


THREAD_ENV = ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMBA_NUM_THREADS")


def _init_worker(threads: int) -> None:
    """Partage des cœurs : sans limite, chaque processus ouvrirait autant de fils d'algèbre
    linéaire que de cœurs (essai réel : charge 141 sur 16 cœurs, calcul 8 fois plus lent)."""
    from threadpoolctl import threadpool_limits

    threadpool_limits(limits=threads)
    search.TLS_THREADS = threads


def _guarded(fn: Callable[..., R], args: tuple[Any, ...]) -> R | Failure:
    try:
        return fn(*args)
    except DATA_ERRORS as exc:
        return Failure(type(exc).__name__, str(exc))


def compute_map(
    fn: Callable[..., R], jobs: Sequence[tuple[Any, ...]], workers: int
) -> Iterator[tuple[int, R | Failure]]:
    """Applique `fn` (fonction de module, sans base de données) à chaque tâche.

    Rend (indice, résultat) dans l'ordre d'achèvement ; une erreur de données devient un `Failure`,
    toute autre erreur arrête l'étape. Démarrage « spawn » : communication par tubes, sans socket.
    """
    if workers <= 1 or len(jobs) <= 1:
        for i, args in enumerate(jobs):
            yield i, _guarded(fn, args)
        return
    workers = min(workers, len(jobs))
    threads = max(1, (os.cpu_count() or 1) // workers)
    saved = {k: os.environ.get(k) for k in THREAD_ENV}
    os.environ.update({k: str(threads) for k in THREAD_ENV})  # hérité par les processus lancés
    try:
        with ProcessPoolExecutor(
            workers,
            mp_context=mp.get_context("spawn"),
            initializer=_init_worker,
            initargs=(threads,),
        ) as ex:
            futures = {ex.submit(_guarded, fn, args): i for i, args in enumerate(jobs)}
            for fut in as_completed(futures):
                yield futures[fut], fut.result()
    finally:
        for k, v in saved.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v


def save_figure(ctx: Ctx, cand_id: str, name: str, payload: dict[str, Any]) -> Path:
    out = ctx.path("paths.data") / "derived" / cand_id / f"{name}.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(payload))
    return out.relative_to(ctx.root)


def fold_payload(
    time: np.ndarray, flux: np.ndarray, eph: Eph, max_points: int = 4000
) -> dict[str, Any]:
    x = lcmod.phase(time, eph.period, eph.t0) * eph.period * 24.0  # heures
    sel = np.abs(x) < 3 * eph.duration * 24.0
    xs, ys = x[sel], flux[sel]
    edges = np.linspace(-3 * eph.duration * 24, 3 * eph.duration * 24, 61)
    idx = np.digitize(xs, edges)
    bx = [float(0.5 * (edges[i - 1] + edges[i])) for i in range(1, len(edges)) if (idx == i).any()]
    by = [float(np.median(ys[idx == i])) for i in range(1, len(edges)) if (idx == i).any()]
    step = max(1, len(xs) // max_points)
    return {
        "x_hours": xs[::step].tolist(),
        "y": ys[::step].tolist(),
        "bx": bx,
        "by": by,
        "period": eph.period,
        "source": eph.source,
    }


# --------------------------------------------------------------------------- module 1 : TESS


def tess_client(ctx: Ctx) -> TessClient:
    return TessClient(ctx.cache, ctx.settings.require_float("mast.min_interval_s"))


def tess_data(
    ctx: Ctx, tic: int, with_tpf: bool, coord: tuple[float, float] | None = None
) -> tuple[list[LightCurve], list[PixelFile]]:
    """Courbes de lumière et fichiers de pixels des mêmes secteurs.

    Pour un secteur sans fichier de pixels SPOC (étoile observée seulement dans les FFI),
    une imagette TESScut est découpée autour de `coord` (ra, dec en degrés) si elle est
    fournie et si `tess.ffi_cutouts` est vrai ; un secteur où la cible est au bord du
    capteur est ignoré.
    """
    client = tess_client(ctx)
    prods, _ = client.products(tic)
    keep = ctx.settings.require_int("tess.max_sectors")
    lc_prods = best_per_sector(prods, "lc")[-keep:]
    lcs = [read_lightcurve(client.download(p), p.author, p.sector) for p in lc_prods]
    tpfs: list[PixelFile] = []
    if with_tpf and ctx.settings.get("tess.download_tpf", True):
        sectors = {p.sector for p in lc_prods}
        for p in best_per_sector(prods, "tpf"):
            if p.sector in sectors:
                tpfs.append(read_pixelfile(client.download(p), p.sector))
        missing = sorted(sectors - {pf.sector for pf in tpfs})
        if missing and coord is not None and ctx.settings.get("tess.ffi_cutouts", False):
            ra, dec = coord
            covered = set(client.cutout_sectors(ra, dec))
            size = ctx.settings.require_int("tess.cutout_size_px")
            radius = ctx.settings.require_float("tess.cutout_aperture_radius_px")
            for sector in missing:
                if sector not in covered:
                    continue
                pf = read_cutout(client.cutout(ra, dec, sector, size), sector, radius)
                if pf is not None:
                    tpfs.append(pf)
            tpfs.sort(key=lambda pf: pf.sector)
    return lcs, tpfs


@dataclass(frozen=True)
class FetchTarget:
    cand_id: str
    gaia_id: int
    tic: int | None
    coord: tuple[float, float] | None = None  # (ra, dec) Gaia, pour les imagettes FFI


def fetch_targets(
    db_path: Path, campaign: str, cand_ids: Sequence[str] | None, limit: int | None
) -> list[FetchTarget]:
    """Liste des cibles lue en lecture seule ; la base est refermée aussitôt."""
    con = duckdb.connect(str(db_path), read_only=True)
    try:
        cands = candidates(con, campaign, cand_ids, limit)
        return [
            FetchTarget(c.cand_id, c.gaia_id, tic_for(con, c.star_id)[0], (c.ra, c.dec))
            for c in cands
        ]
    finally:
        con.close()


def fetch_tess(ctx: Ctx, targets: Sequence[FetchTarget], echo: Echo) -> int:
    """Remplit le cache TESS (mêmes fichiers que l'étape tess), sans toucher à la base."""
    failures = 0
    for i, t in enumerate(targets, 1):
        if t.tic is None:
            continue
        try:
            lcs, tpfs = tess_data(ctx, t.tic, with_tpf=True, coord=t.coord)
        except DATA_ERRORS + UNAVAILABLE as exc:
            failures += 1
            echo(
                f"  [{i}/{len(targets)}] {t.cand_id} TESS : erreur {type(exc).__name__}: {exc}"[
                    :300
                ]
            )
            continue
        echo(
            f"  [{i}/{len(targets)}] {t.cand_id} TIC {t.tic} : {len(lcs)} courbe(s), {len(tpfs)} pixels"
        )
    return failures


def fetch_gaia(ctx: Ctx, targets: Sequence[FetchTarget], echo: Echo) -> int:
    """Remplit le cache DataLink (photométrie, astrométrie, vitesses radiales par époque).

    Quelques requêtes simultanées (`gaia.datalink_concurrency`), débuts espacés par le même
    délai minimal que les autres appels ; arrêt après `gaia.datalink_max_failures` échecs de suite.
    """
    s = ctx.settings
    tap = ctx.tap()
    sch = ctx.schema(tap)
    max_fail = s.require_int("gaia.datalink_max_failures")
    jobs: list[tuple[FetchTarget, str, Callable[[], object]]] = []
    for t in targets:
        sid = t.gaia_id
        jobs.append(
            (t, "photométrie", partial(gaia.fetch_epoch_photometry, tap, ctx.cache, s, sch, sid))
        )
        for key in ("gaia.epoch_rv", "gaia.epoch_astrometry"):
            product = s.require_str(f"{key}.datalink_retrieval_type")
            jobs.append(
                (t, product, partial(gaia.fetch_datalink_product, ctx.cache, s, product, sid))
            )

    failures = streak = done = 0
    with ThreadPoolExecutor(s.require_int("gaia.datalink_concurrency")) as ex:
        futures = {ex.submit(fn): (t, p) for t, p, fn in jobs}
        for fut in as_completed(futures):
            t, p = futures[fut]
            done += 1
            try:
                fut.result()
                streak = 0
            except DATA_ERRORS + UNAVAILABLE as exc:
                failures += 1
                streak += 1
                echo(f"  {t.cand_id} {p} : erreur {type(exc).__name__}: {exc}"[:300])
                if streak >= max_fail:
                    echo(f"  DataLink : {streak} échecs de suite, arrêt du téléchargement Gaia")
                    for f in futures:
                        f.cancel()
                    break
            if done % 30 == 0:
                echo(f"  DataLink : {done}/{len(jobs)} produits")
    return failures


def stage_tess(
    ctx: Ctx, con: duckdb.DuckDBPyConnection, run: Run, cands: Sequence[Cand], echo: Echo
) -> None:
    for c in cands:
        tic, flag = tic_for(con, c.star_id)
        if tic is None:
            write(
                con,
                run,
                c,
                [not_applicable("ingest", "tess_data", f"pas de cible TIC ({flag})")],
                hash_inputs(flag),
            )
            continue
        try:
            lcs, tpfs = tess_data(ctx, tic, with_tpf=True, coord=(c.ra, c.dec))
        except DATA_ERRORS as exc:
            record_error(con, run, c, "tess", exc, echo)
            continue
        res = TestResult(
            "tess_data",
            "ingest",
            [
                Value("tic_id", float(tic)),
                Value("n_sectors", float(len(lcs))),
                Value("n_tpf", float(len(tpfs))),
                Value("n_points", float(sum(len(lc.time) for lc in lcs))),
            ],
            "pass" if lcs else "not_applicable",
            "" if lcs else "aucune courbe TESS",
        )
        write(con, run, c, [res], hash_inputs([lc.sha256 for lc in lcs], [t.sha256 for t in tpfs]))
        echo(f"  {c.cand_id} TIC {tic} : {len(lcs)} secteur(s), {len(tpfs)} fichier(s) de pixels")


# --------------------------------------------------------------------------- module 3 : détection


def pose_majoritaire(lcs: Sequence[LightCurve], sectors: npt.NDArray[np.int64]) -> float:
    """Temps de pose (jours) de la majorité des points utilisés, d'après leur secteur."""
    by_sector = {lc.sector: lc.exptime_d for lc in lcs}
    poses = [by_sector[int(s)] for s in sectors if int(s) in by_sector]
    return float(np.median(poses)) if poses else 2.0 / 1440.0


def prepare(lcs: Sequence[LightCurve], eph: Eph | None, th: Thresholds) -> lcmod.Prepared:
    dur = eph.duration if eph else 0.1
    window = lcmod.window_length(dur, th.f("min_window_d"), th.f("window_durations"))
    mask = None
    if eph is not None:
        t, *_ = lcmod.stitch(lcs)
        mask = lcmod.in_transit(t, eph.period, eph.t0, 1.5 * eph.duration)
    return lcmod.detrend(lcs, window, mask)


def bin_series(
    t: np.ndarray, f: np.ndarray, e: np.ndarray, width: float
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    idx = np.floor((t - t[0]) / width).astype(np.int64)
    _, inv, counts = np.unique(idx, return_inverse=True, return_counts=True)
    tb = np.bincount(inv, t) / counts
    fb = np.bincount(inv, f) / counts
    eb = np.sqrt(np.bincount(inv, e**2)) / counts
    return tb, fb, eb


def detect_one(
    prep: lcmod.Prepared, c: Cand, eph_in: Eph | None, th: Thresholds
) -> tuple[list[TestResult], Eph | None]:
    results: list[TestResult] = []
    t, f, e = prep.time, prep.flux, prep.flux_err
    found: Eph | None = None
    if eph_in is not None:
        dets = search.guided_search(
            t,
            f,
            e,
            eph_in.period,
            eph_in.duration,
            [float(k) for k in th.raw("alias_factors")],
            th.f("alias_window_frac"),
        )
        best = search.best(dets)
        if best is not None:
            ok = best.snr >= th.f("min_snr") and best.n_transits >= th.i("min_transits")
            results.append(
                TestResult(
                    "guided_search",
                    "detect",
                    [
                        Value("period", best.period, "d"),
                        Value("t0", best.t0, "BJD_TDB"),
                        Value("duration", best.duration, "d"),
                        Value("depth", best.depth, "frac", best.depth_err, best.depth_err),
                        Value("snr", best.snr),
                        Value("n_transits", float(best.n_transits)),
                        Value("alias_factor", best.alias_factor),
                    ],
                    "pass" if ok else "fail",
                    "" if ok else "signal trop faible ou trop peu de transits dans TESS",
                )
            )
            if ok:
                found = Eph(best.period, best.t0, best.duration, best.depth, "tess")
    else:
        results.append(not_applicable("detect", "guided_search", "pas d'éphéméride d'entrée"))
    if found is None:
        durs = sorted({eph_in.duration if eph_in else 0.1, 0.05, 0.1, 0.2, 0.3})
        mono = search.mono_search(t, f, durs)
        ok = mono.snr >= th.f("mono_min_snr")
        results.append(
            TestResult(
                "monotransit",
                "detect",
                [
                    Value("t_mid", mono.t0, "BJD_TDB"),
                    Value("duration", mono.duration, "d"),
                    Value("depth", mono.depth, "frac"),
                    Value("snr", mono.snr),
                ],
                "pass" if ok else "fail",
            )
        )
    method = str(th.raw("full_search"))
    if method != "none":
        tb, fb, eb = bin_series(t, f, e, max(prep.exptime_d, 10.0 / 1440.0))
        p_cap = th.f("full_search_period_max_d")
        full = (
            search.tls_search(tb, fb, eb, p_cap)
            if method == "tls"
            else search.bls_full_search(tb, fb, eb, period_max=p_cap)
        )
        ratio = full.period / eph_in.period if eph_in else float("nan")
        results.append(
            TestResult(
                "tls_search",
                "detect",
                [
                    Value("period", full.period, "d"),
                    Value("t0", full.t0, "BJD_TDB"),
                    Value("depth", full.depth, "frac"),
                    Value("snr", full.snr),
                    Value("sde", full.sde),
                    Value("period_ratio_to_input", ratio),
                ],
                "not_applicable",
                f"recherche complète ({method}), informative",
            )
        )
        found = reconcile(results, found, full, th)
    if found is not None:
        results.append(
            TestResult(
                "tess_ephemeris",
                "detect",
                [
                    Value("period", found.period, "d"),
                    Value("t0", found.t0, "BJD_TDB"),
                    Value("duration", found.duration, "d"),
                    Value("depth", found.depth, "frac"),
                    Value("from_full_search", 1.0 if found.source == "tess_full" else 0.0),
                ],
                "pass",
                "période de la recherche complète TESS (différente de Gaia)"
                if found.source == "tess_full"
                else "période de la recherche guidée (compatible avec Gaia)",
            )
        )
    return results, found


def same_period(p1: float, p2: float, factors: Sequence[float], tol: float) -> bool:
    return any(abs(p1 / (k * p2) - 1) < tol for k in factors)


def reconcile(
    results: list[TestResult], found: Eph | None, full: search.Detection, th: Thresholds
) -> Eph | None:
    """La recherche complète TESS tranche quand elle voit un signal significatif.

    Sur de vraies données, la période Gaia DR4 est souvent un alias (7 planètes connues
    sur 9 lors de l'essai du 5 décembre 2026) : un « succès » de la recherche guidée peut
    alors venir de morceaux de transits repliés à une mauvaise période.
    """
    if full.sde is None or not np.isfinite(full.sde) or full.sde < th.f("full_min_sde"):
        return found
    tol = th.f("period_match_rel_tol")
    if found is not None and same_period(full.period, found.period, [1 / 3, 0.5, 1, 2, 3], tol):
        return found
    note = (
        f"signal TESS plus significatif à P = {full.period:.6f} j (SDE {full.sde:.1f}) : "
        "la période Gaia est probablement un alias"
    )
    for i, r in enumerate(results):
        if r.test == "guided_search" and r.verdict == "pass":
            results[i] = TestResult(r.test, r.module, r.values, "inconclusive", note)
    return Eph(full.period, full.t0, full.duration, full.depth, "tess_full")


@dataclass(frozen=True)
class DetectOut:
    results: list[TestResult]
    found: Eph | None
    sha256: tuple[str, ...]
    fold: dict[str, Any] | None


def detect_compute(ctx: Ctx, c: Cand, tic: int, eph_in: Eph | None) -> DetectOut | None:
    """Calcul de la détection pour une cible (processus de calcul) ; None sans courbe TESS."""
    th = Thresholds(ctx.thresholds, "detect")
    lcs, _ = tess_data(ctx, tic, with_tpf=False)
    if not lcs:
        return None
    prep = prepare(lcs, None, th)
    results, found = detect_one(prep, c, eph_in, th)
    if found is not None:  # second passage : tendance calculée sans les transits trouvés
        prep = prepare(lcs, found, th)
        results, found = detect_one(prep, c, eph_in, th)
    fold = fold_payload(prep.time, prep.flux, found) if found else None
    return DetectOut(results, found, prep.sha256, fold)


def stage_detect(
    ctx: Ctx,
    con: duckdb.DuckDBPyConnection,
    run: Run,
    cands: Sequence[Cand],
    depth_unit: str,
    echo: Echo,
) -> None:
    todo: list[tuple[Cand, Eph | None]] = []
    jobs: list[tuple[Any, ...]] = []
    for c in cands:
        tic, _ = tic_for(con, c.star_id)
        if tic is None:
            write(
                con,
                run,
                c,
                [not_applicable("detect", "guided_search", "pas de cible TIC")],
                hash_inputs("no-tic"),
            )
            continue
        eph_in = input_ephemeris(c, depth_unit)
        todo.append((c, eph_in))
        jobs.append((ctx, c, tic, eph_in))
    # Un seul processus : TLS occupe déjà tous les cœurs sur une étoile (essai réel, 10 étoiles :
    # 171 s en série, 191 s sur 8 processus). Même chemin de code que characterize.
    for i, out in compute_map(detect_compute, jobs, 1):
        c, eph_in = todo[i]
        if isinstance(out, Failure):
            record_error(con, run, c, "detect", out, echo)
            continue
        if out is None:
            write(
                con,
                run,
                c,
                [not_applicable("detect", "guided_search", "aucune courbe TESS")],
                hash_inputs(jobs[i][2]),
            )
            continue
        results = out.results
        if out.fold is not None:
            fig = save_figure(ctx, c.cand_id, "tess_fold", out.fold)
            results = [
                TestResult(
                    r.test,
                    r.module,
                    r.values,
                    r.verdict,
                    r.notes,
                    fig if r.test == "guided_search" else None,
                )
                for r in results
            ]
        write(con, run, c, results, hash_inputs(out.sha256, eph_in, ctx.thresholds.get("detect")))
        status = {r.test: r.verdict for r in results}
        echo(f"  {c.cand_id} : {status}")


# --------------------------------------------------------------------------- paramètres stellaires


class DataLinkUnavailable(RuntimeError):
    """DataLink a échoué trop souvent dans cette étape."""


T = TypeVar("T")

# Indisponibilité d'un service (pas une erreur de configuration : celles-ci arrêtent l'étape).
UNAVAILABLE = (CacheMiss, TapError, httpx.HTTPError)


def optional_fetch(what: str, fn: Callable[[], T], echo: Echo) -> tuple[T | None, str | None]:
    """Requête groupée dont l'échec rend les tests concernés non concluants au lieu d'arrêter."""
    try:
        return fn(), None
    except UNAVAILABLE as exc:
        msg = f"{what} indisponible : {type(exc).__name__}: {exc}"[:300]
        echo(f"  attention : {msg}")
        return None, msg


def stellar_params(
    ctx: Ctx, tap: TapClient | None, sch: gaia.Schema, ids: Sequence[int], echo: Echo
) -> dict[int, StellarParams]:
    """Paramètres stellaires (ap_xp) ; vide si le service est indisponible (tests → non concluants)."""
    s = ctx.settings
    table, _ = optional_fetch(
        "paramètres stellaires (ap_xp)",
        lambda: gaia.fetch_by_ids(
            tap,
            ctx.cache,
            sch,
            s.require_str("gaia.ap_table"),
            "source_id",
            list(s.require("gaia.ap_columns")),
            ids,
            s.require_int("gaia.batch_size"),
            "ap_xp",
        )[0],
        echo,
    )
    out: dict[int, StellarParams] = {}
    if table is not None:
        for row in table:
            out[int(row["source_id"])] = StellarParams.from_row({k: row[k] for k in table.colnames})
    return out


# --------------------------------------------------------------------------- module 4 : TESS


def epoch_year(bjd: np.ndarray) -> float:
    return 2000.0 + (float(np.mean(bjd)) - 2451545.0) / 365.25


def stage_vet_tess(
    ctx: Ctx,
    con: duckdb.DuckDBPyConnection,
    run: Run,
    cands: Sequence[Cand],
    depth_unit: str,
    stars: dict[int, StellarParams],
    neighbours: dict[str, list[triceratops_dr4.Neighbour]] | None,
    echo: Echo,
    bright: dict[str, list[tuple[float, float, float]]] | None = None,
) -> None:
    th = Thresholds(ctx.thresholds, "vet_tess")
    thd = Thresholds(ctx.thresholds, "detect")
    gaia_epoch = ctx.settings.require_float("crossmatch.gaia_epoch")
    tic_epoch = ctx.settings.require_float("crossmatch.tic_epoch")
    for c in cands:
        tic, _ = tic_for(con, c.star_id)
        eph = tess_ephemeris(con, c, depth_unit)
        if tic is None or eph is None:
            write(
                con,
                run,
                c,
                [not_applicable("vet_tess", "odd_even", "pas de cible TIC ou d'éphéméride")],
                hash_inputs("none"),
            )
            continue
        try:
            lcs, tpfs = tess_data(ctx, tic, with_tpf=True, coord=(c.ra, c.dec))
            if not lcs:
                write(
                    con,
                    run,
                    c,
                    [not_applicable("vet_tess", "odd_even", "aucune courbe TESS")],
                    hash_inputs(tic),
                )
                continue
            prep = prepare(lcs, eph, thd)
            t, f = prep.time, prep.flux
            results = [
                photometric.odd_even(t, f, eph.period, eph.t0, eph.duration, th, prep.sector),
                photometric.secondary_eclipse(t, f, eph.period, eph.t0, eph.duration, th),
                photometric.v_shape(t, f, eph.period, eph.t0, eph.duration, th),
            ]
            positions = [
                propagate(c.ra, c.dec, c.pmra, c.pmdec, gaia_epoch, epoch_year(pf.time))
                for pf in tpfs
            ]
            results.append(
                cmod.centroid_offset(
                    tpfs,
                    positions,
                    eph.period,
                    eph.t0,
                    eph.duration,
                    th,
                    (bright or {}).get(c.cand_id, []),
                )
            )
            nbs = (bright or {}).get(c.cand_id)
            results.append(
                inconclusive("vet_tess", "source_psf", "voisines Gaia indisponibles")
                if nbs is None
                else cmod.source_test(
                    tpfs, positions, eph.period, eph.t0, eph.duration, eph.depth, th, nbs
                )
            )
            star = stars.get(c.gaia_id)
            results += leo.run(
                prep, tic, eph.period, eph.t0, eph.duration, star.leo_star() if star else None
            )
            if neighbours is not None:
                x = lcmod.phase(t, eph.period, eph.t0) * eph.period
                near = np.abs(x) < 3 * eph.duration
                results.append(
                    triceratops_dr4.run(
                        tic,
                        [pf.sector for pf in tpfs],
                        [cmod.aperture_pixels(pf) for pf in tpfs],
                        x[near],
                        f[near],
                        float(np.std(f[~lcmod.in_transit(t, eph.period, eph.t0, eph.duration)])),
                        eph.period,
                        float(eph.depth or 0.0),
                        neighbours.get(c.cand_id, []),
                        gaia_epoch,
                        tic_epoch,
                        th,
                        exptime_d=pose_majoritaire(lcs, prep.sector[near]),
                    )
                )
        except DATA_ERRORS as exc:
            record_error(con, run, c, "vet_tess", exc, echo)
            continue
        write(
            con,
            run,
            c,
            results,
            hash_inputs(prep.sha256, [p.sha256 for p in tpfs], eph, ctx.thresholds.get("vet_tess")),
        )
        echo(f"  {c.cand_id} : " + ", ".join(f"{r.test}={r.verdict}" for r in results))


# --------------------------------------------------------------------------- module 5 : Gaia


def neighbour_rows(table: Table, c: Cand) -> list[Any]:
    return [r for r in table if int(r["source_id"]) != c.gaia_id]


def _finite_or_none(x: float) -> float | None:
    return x if math.isfinite(x) else None


def bright_neighbours(
    ctx: Ctx, tap: TapClient | None, sch: gaia.Schema, cands: Sequence[Cand], echo: Echo
) -> dict[str, list[tuple[float, float, float]]]:
    """Voisines DR4 (est, nord en secondes d'arc, ΔG) dans le cône du test des voisines."""
    radius = Thresholds(ctx.thresholds, "vet_gaia").f("neighbour_radius_arcsec")
    out: dict[str, list[tuple[float, float, float]]] = {}
    for c in cands:

        def fetch(c: Cand = c) -> list[triceratops_dr4.Neighbour]:
            return gaia_neighbours(ctx, tap, sch, c, radius, "gaia_cone")

        nbs, _ = optional_fetch(f"voisines Gaia de {c.cand_id}", fetch, echo)
        if nbs is None or c.g_mag is None:
            continue
        cosd = math.cos(math.radians(c.dec))
        out[c.cand_id] = [
            ((n.ra - c.ra) * cosd * 3600.0, (n.dec - c.dec) * 3600.0, n.g_mag - c.g_mag)
            for n in nbs
            if math.isfinite(n.g_mag)
        ]
    return out


def gaia_neighbours(
    ctx: Ctx, tap: TapClient | None, sch: gaia.Schema, c: Cand, radius_arcsec: float, product: str
) -> list[triceratops_dr4.Neighbour]:
    """Voisins DR4 (hors la cible) dans un cône, avec mouvements propres et couleur."""
    s = ctx.settings
    table, _ = gaia.cone_query(
        tap,
        ctx.cache,
        sch,
        s.require_str("gaia.source_table"),
        list(s.require("gaia.neighbour_columns")),
        c.ra,
        c.dec,
        radius_arcsec,
        product,
    )
    out = []
    for r in neighbour_rows(table, c):
        v = {
            k: float(gaia._floats([r[k]])[0])
            for k in ("ra", "dec", "pmra", "pmdec", "phot_g_mean_mag", "bp_rp")
        }
        out.append(
            triceratops_dr4.Neighbour(
                int(r["source_id"]),
                v["ra"],
                v["dec"],
                _finite_or_none(v["pmra"]),
                _finite_or_none(v["pmdec"]),
                v["phot_g_mean_mag"],
                _finite_or_none(v["bp_rp"]),
            )
        )
    return out


def stage_vet_gaia(
    ctx: Ctx,
    con: duckdb.DuckDBPyConnection,
    run: Run,
    cands: Sequence[Cand],
    depth_unit: str,
    tap: TapClient | None,
    sch: gaia.Schema,
    stars: dict[int, StellarParams],
    echo: Echo,
) -> dict[str, list[triceratops_dr4.Neighbour]]:
    """Tests Gaia ; renvoie aussi les voisins DR4 de chaque candidat (pour TRICERATOPS)."""
    s = ctx.settings
    th = Thresholds(ctx.thresholds, "vet_gaia")
    zp = s.require_float("gaia.time_zero_point_jd")
    ids = [c.gaia_id for c in cands]
    batch = s.require_int("gaia.batch_size")
    static, static_err = optional_fetch(
        "indicateurs statiques (gaia_source)",
        lambda: gaia.fetch_by_ids(
            tap,
            ctx.cache,
            sch,
            s.require_str("gaia.source_table"),
            "source_id",
            list(s.require("gaia.static_columns")),
            ids,
            batch,
            "gaia_source_static",
        )[0],
        echo,
    )
    static_by: dict[int, dict[str, float]] = {}
    if static is not None:
        for r in static:
            static_by[int(r["source_id"])] = {k: gaia._floats([r[k]])[0] for k in static.colnames}
    nss, nss_err = optional_fetch(
        "orbites NSS",
        lambda: gaia.fetch_by_ids(
            tap,
            ctx.cache,
            sch,
            s.require_str("gaia.nss_table"),
            "source_id",
            list(s.require("gaia.nss_columns")),
            ids,
            batch,
            "nss_two_body_orbit",
        )[0],
        echo,
    )
    nss_by: dict[int, list[float]] = {}
    for r in nss if nss is not None else []:
        p = gaia._floats([r["period"]])[0]
        if np.isfinite(p):
            nss_by.setdefault(int(r["source_id"]), []).append(float(p))
    static_missing = static_err or nss_err
    radius = th.f("neighbour_radius_arcsec")
    bands_cfg: dict[str, dict[str, str]] = dict(s.require("gaia.epoch_photometry.bands"))
    all_neigh: dict[str, list[triceratops_dr4.Neighbour]] = {}
    max_fail = s.require_int("gaia.datalink_max_failures")
    dl_errors: list[str] = []

    def datalink(*args: Any, fetch: Callable[..., Any] = gaia.fetch_datalink_product) -> Any:
        """DataLink avec disjoncteur : après `max_fail` échecs réseau, plus d'appel dans l'étape."""
        if len(dl_errors) >= max_fail:
            raise DataLinkUnavailable(
                f"DataLink coupé après {len(dl_errors)} échecs ({dl_errors[-1]})"
            )
        try:
            return fetch(*args)
        except httpx.HTTPError as exc:
            dl_errors.append(f"{type(exc).__name__}: {exc}"[:150])
            if len(dl_errors) == max_fail:
                echo(
                    f"  attention : DataLink indisponible, appels suivants ignorés ({dl_errors[-1]})"
                )
            raise

    def run_tests(
        c: Cand,
        eph_g: Eph,
        eph_t: Eph | None,
        star: StellarParams | None,
        results: list[TestResult],
        hashes: list[str],
    ) -> None:
        def guarded(test: str, fn: Callable[[], TestResult]) -> None:
            try:
                results.append(fn())
            except DATA_ERRORS as exc:
                results.append(
                    inconclusive(
                        "vet_gaia",
                        test,
                        f"données indisponibles : {type(exc).__name__}: {exc}"[:300],
                    )
                )

        # Repliement des données Gaia à la période TESS quand elle existe : la période
        # Gaia DR4 est souvent un alias (essai réel du 5 décembre 2026).
        eph_f = eph_t if eph_t is not None else eph_g

        def rv() -> TestResult:
            cols = s.require("gaia.epoch_rv.columns")
            table, cached = datalink(
                ctx.cache,
                s,
                s.require_str("gaia.epoch_rv.datalink_retrieval_type"),
                c.gaia_id,
                [cols["time"], cols["rv"]],
            )
            hashes.append(cached.sha256)
            return gtests.rv_fold(
                gepochs.rv_epochs(table, s, zp),
                eph_f.period,
                eph_f.t0,
                star.mass if star else None,
                th,
            )

        def photocenter() -> TestResult:
            table, cached = datalink(
                ctx.cache,
                s,
                s.require_str("gaia.epoch_astrometry.datalink_retrieval_type"),
                c.gaia_id,
            )
            hashes.append(cached.sha256)
            return gtests.photocenter_fold(
                gepochs.astrometry_epochs(table, s, zp), eph_f.period, eph_f.t0, eph_f.duration, th
            )

        def chromatic() -> TestResult:
            table, cached = datalink(
                tap, ctx.cache, s, sch, c.gaia_id, fetch=gaia.fetch_epoch_photometry
            )
            hashes.append(cached.sha256)
            bands = {}
            for b, cols in bands_cfg.items():
                tg, mag = gaia.band_series(table, cols["time"], cols["mag"])
                bands[b] = (gaia_to_bjd_tdb(tg, zp), mag)
            res = gtests.chromatic(bands, eph_f.period, eph_f.t0, eph_f.duration, th)
            if "G" in bands:
                t_g, m_g = bands["G"]
                fl = 10 ** (-0.4 * (m_g - np.median(m_g)))
                fig = save_figure(ctx, c.cand_id, "gaia_fold", fold_payload(t_g, fl, eph_g, 10000))
                res = TestResult(res.test, res.module, res.values, res.verdict, res.notes, fig)
            return res

        def neigh() -> TestResult:
            nbs = gaia_neighbours(ctx, tap, sch, c, radius, "gaia_cone")
            all_neigh[c.cand_id] = nbs
            hashes.append(hash_inputs([(n.source_id, n.g_mag) for n in nbs]))
            rows = [
                gtests.NeighbourRow(
                    n.source_id, separation_arcsec(c.ra, c.dec, n.ra, n.dec), n.g_mag
                )
                for n in nbs
            ]
            depth = eph_t.depth if eph_t and eph_t.depth is not None else eph_g.depth
            return gtests.neighbours(
                c.g_mag if c.g_mag is not None else float("nan"), rows, depth, th
            )

        guarded("rv_fold", rv)
        guarded("photocenter_fold", photocenter)
        guarded("chromatic", chromatic)
        guarded("neighbours", neigh)

    for c in cands:
        eph_t = tess_ephemeris(con, c, depth_unit)
        eph_g = input_ephemeris(c, depth_unit) or eph_t
        if eph_g is None:
            write(
                con,
                run,
                c,
                [not_applicable("vet_gaia", "static_indicators", "pas d'éphéméride")],
                hash_inputs("none"),
            )
            continue
        results: list[TestResult] = []
        hashes: list[str] = []
        row = {
            k: (None if not np.isfinite(v) else float(v))
            for k, v in static_by.get(c.gaia_id, {}).items()
        }
        if static_missing:
            results.append(inconclusive("vet_gaia", "static_indicators", static_missing))
        elif c.gaia_id not in static_by:
            results.append(
                inconclusive("vet_gaia", "static_indicators", "source absente de gaia_source")
            )
        else:
            results.append(
                gtests.static_indicators(row, nss_by.get(c.gaia_id, []), eph_g.period, th)
            )
        star = stars.get(c.gaia_id)

        run_tests(c, eph_g, eph_t, star, results, hashes)
        write(con, run, c, results, hash_inputs(hashes, eph_g, ctx.thresholds.get("vet_gaia")))
        echo(f"  {c.cand_id} : " + ", ".join(f"{r.test}={r.verdict}" for r in results))
    return all_neigh


# --------------------------------------------------------------------------- module 6 : caractérisation


def characterize_compute(
    ctx: Ctx, tic: int, eph: Eph, star: StellarParams
) -> tuple[charfit.Posterior, tuple[str, ...]]:
    """Ajustement MCMC du transit (processus de calcul) : (échantillons, empreinte des données)."""
    th = Thresholds(ctx.thresholds, "characterize")
    thd = Thresholds(ctx.thresholds, "detect")
    lcs, _ = tess_data(ctx, tic, with_tpf=False)
    prep = prepare(lcs, eph, thd)
    dens = star.density
    post = charfit.fit_transit(
        prep.time,
        prep.flux,
        prep.flux_err,
        prep.exptime_d,
        eph.period,
        eph.t0,
        eph.duration,
        float(eph.depth or 1e-3),
        th,
        dens[0] if dens else None,
    )
    return post, prep.sha256


def stage_characterize(
    ctx: Ctx,
    con: duckdb.DuckDBPyConnection,
    run: Run,
    cands: Sequence[Cand],
    depth_unit: str,
    stars: dict[int, StellarParams],
    echo: Echo,
) -> None:
    th = Thresholds(ctx.thresholds, "characterize")
    todo: list[tuple[Cand, Eph, StellarParams]] = []
    jobs: list[tuple[Any, ...]] = []
    for c in cands:
        tic, _ = tic_for(con, c.star_id)
        eph = tess_ephemeris(con, c, depth_unit)
        star = stars.get(c.gaia_id, StellarParams(None, None, None, None, None, None, None))
        if tic is None or eph is None or not eph.from_tess:
            write(
                con,
                run,
                c,
                [not_applicable("characterize", "transit_fit", "pas de transit TESS détecté")],
                hash_inputs("none"),
            )
            continue
        todo.append((c, eph, star))
        jobs.append((ctx, tic, eph, star))
    for i, out in compute_map(characterize_compute, jobs, n_workers(ctx)):
        c, eph, star = todo[i]
        if isinstance(out, Failure):
            record_error(con, run, c, "characterize", out, echo)
            continue
        post, sha = out
        values = charfit.derived(post, star, th.f("albedo"))
        m95, _ = latest_value(con, c.cand_id, "rv_fold", "M_companion_95")
        values += charfit.mass_limit(m95)
        vd = charfit.as_dict(values)
        results = [
            TestResult("transit_fit", "characterize", values, "pass"),
            charfit.rp_too_large(vd, th),
            charfit.density_mismatch(vd, star, th),
        ]
        if c.period_in:
            results.append(charfit.period_alias(eph.period, c.period_in, th))
        write(
            con,
            run,
            c,
            results,
            hash_inputs(sha, eph, star, ctx.thresholds.get("characterize")),
        )
        rp = vd.get("Rp_rearth")
        echo(
            f"  {c.cand_id} : ajusté"
            + (f", Rp médian {rp.value:.3g} R⊕" if rp and rp.value else "")
        )


# --------------------------------------------------------------------------- ensembles de référence (module 7)


def parse_coord(ra: object, dec: object) -> tuple[float, float]:
    from astropy.coordinates import SkyCoord

    sra, sdec = str(ra).strip(), str(dec).strip()
    if ":" in sra:
        sc = SkyCoord(sra, sdec, unit=("hourangle", "deg"))
        return float(sc.ra.deg), float(sc.dec.deg)
    return float(sra), float(sdec)


def stage_reference_ingest(
    ctx: Ctx,
    con: duckdb.DuckDBPyConnection,
    run: Run,
    camp: Config,
    tap: TapClient | None,
    sch: gaia.Schema,
    limit: int | None,
    echo: Echo,
) -> int:
    """Campagne de référence : TOI étiquetés (CP/KP = planète, FP = faux positif) → registre."""
    from exohunter.registry import load
    from exohunter.store import utcnow

    s = ctx.settings
    cols = camp.require("toi_columns")
    snapshot = camp.get("toi_snapshot")
    import datetime as dt

    toi, cached = fetch_exofop_toi(ctx.cache, dt.date.fromisoformat(snapshot) if snapshot else None)
    missing = [v for v in cols.values() if v not in toi.colnames]
    if missing:
        raise gaia.MissingColumnError(f"Colonnes absentes de la table TOI : {', '.join(missing)}")
    pos = set(s.require("reference.positive_dispositions"))
    neg = set(s.require("reference.negative_dispositions"))
    per_class = limit or s.require_int("reference.per_class")
    rng = np.random.default_rng(s.require_int("reference.seed"))
    chosen: list[tuple[Any, int]] = []
    seen_tic: set[int] = set()
    for label, disp in ((1, pos), (0, neg)):
        rows = [r for r in toi if str(r[cols["disposition"]]).strip() in disp]
        order = rng.permutation(len(rows))
        n = 0
        for i in order:
            r = rows[int(i)]
            tic = int(r[cols["tic"]])
            if tic in seen_tic:
                continue
            seen_tic.add(tic)
            chosen.append((r, label))
            n += 1
            if n >= per_class:
                break
    name = camp.require_str("name")
    source_cols = list(s.require("gaia.source_columns"))
    gaia_epoch = s.require_float("crossmatch.gaia_epoch")
    tic_epoch = s.require_float("crossmatch.tic_epoch")
    added = 0
    for r, label in chosen:
        ra, dec = parse_coord(r[cols["ra"]], r[cols["dec"]])
        table, _ = gaia.cone_query(
            tap,
            ctx.cache,
            sch,
            s.require_str("gaia.source_table"),
            source_cols,
            ra,
            dec,
            5.0,
            "gaia_cone_toi",
        )
        if len(table) == 0:
            continue
        seps = []
        for g in table:
            gra, gdec = propagate(
                float(g["ra"]),
                float(g["dec"]),
                gaia._floats([g["pmra"]])[0],
                gaia._floats([g["pmdec"]])[0],
                gaia_epoch,
                tic_epoch,
            )
            seps.append(separation_arcsec(ra, dec, gra, gdec))
        best = table[int(np.argmin(seps)) : int(np.argmin(seps)) + 1]
        star_ids = load.upsert_stars(con, best, "source_id")
        sid = star_ids[int(best["source_id"][0])]
        if con.execute(
            "SELECT 1 FROM candidates WHERE campaign = ? AND star_id = ?", [name, sid]
        ).fetchone():
            continue
        n = load._next_id(con, "candidates", "cand_id", "EH-")
        cand_id = f"EH-{n:06d}"
        now = utcnow()
        dur_h = load._f(r[cols["duration_hours"]])
        con.execute(
            "INSERT INTO candidates VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            [
                cand_id,
                sid,
                name,
                f"TOI {r[cols['toi']]}",
                load._f(r[cols["period"]]),
                load._f(r[cols["t0"]]),
                load._f(r[cols["depth_ppm"]]),
                dur_h / 24.0 if dur_h else None,
                "ingested",
                now,
                now,
            ],
        )
        con.execute(
            "INSERT INTO labels VALUES (?, ?, ?) ON CONFLICT DO NOTHING",
            [cand_id, label, f"ExoFOP {cached.path.stem} {r[cols['disposition']]}"],
        )
        con.execute(
            "INSERT INTO crossmatch VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
            [sid, int(r[cols["tic"]]), "toi", float(min(seps)), None, 1, "unique", run.run_id],
        )
        added += 1
        echo(f"  {cand_id} ← TOI {r[cols['toi']]} (étiquette {label}, séparation {min(seps):.2f}″)")
    return added


# --------------------------------------------------------------------------- module 10 : nouveauté


def stage_novelty(
    ctx: Ctx,
    con: duckdb.DuckDBPyConnection,
    cands: Sequence[Cand],
    depth_unit: str,
    tap: TapClient | None,
    sch: gaia.Schema,
    echo: Echo,
) -> dict[str, str]:
    from exohunter import novelty
    from exohunter.store import utcnow

    s = ctx.settings
    client = novelty.NoveltyClient(ctx.cache, s)
    toi, toi_err = optional_fetch("TOI ExoFOP", lambda: fetch_exofop_toi(ctx.cache)[0], echo)
    ctoi, ctoi_err = optional_fetch("CTOI ExoFOP", lambda: client.ctoi()[0], echo)
    known_tab, known_err = optional_fetch(
        "gaia_exoplanet_candidates",
        lambda: gaia.fetch_by_ids(
            tap,
            ctx.cache,
            sch,
            "gaiadr4.gaia_exoplanet_candidates",
            "source_id",
            ["source_id", "known_system"],
            [c.gaia_id for c in cands],
            s.require_int("gaia.batch_size"),
            "gaia_exoplanet_candidates",
        )[0],
        echo,
    )
    known = novelty.known_systems(known_tab) if known_tab is not None else {}
    errors = {"exofop_toi": toi_err, "exofop_ctoi": ctoi_err, "gaia_dr4_known_system": known_err}
    gaia_epoch = s.require_float("crossmatch.gaia_epoch")
    tic_epoch = s.require_float("crossmatch.tic_epoch")
    out: dict[str, str] = {}
    for c in cands:
        tic, _ = tic_for(con, c.star_id)
        ra, dec = propagate(c.ra, c.dec, c.pmra, c.pmdec, gaia_epoch, tic_epoch)
        eph = tess_ephemeris(con, c, depth_unit)
        target = novelty.Target(c.cand_id, tic, ra, dec, eph.period if eph else c.period_in)
        hits = novelty.check(client, target, toi, ctoi, known.get(c.gaia_id), errors)
        now = utcnow()
        sql = "INSERT INTO novelty (cand_id, catalog, match_id, separation_arcsec, status, checked_at, detail) VALUES (?, ?, ?, ?, ?, ?, ?)"
        con.executemany(
            sql,
            [
                [c.cand_id, h.catalog, h.match_id, h.separation_arcsec, h.status, now, h.detail]
                for h in hits
            ],
        )
        summary = novelty.summarise(hits)
        con.execute(sql, [c.cand_id, "summary", None, None, summary, now, None])
        out[c.cand_id] = summary
        echo(f"  {c.cand_id} : {summary}")
    return out


# --------------------------------------------------------------------------- module 7 : combinaison


def labelled(
    con: duckdb.DuckDBPyConnection, campaign: str
) -> tuple[list[str], list[str], np.ndarray]:
    rows = con.execute(
        "SELECT c.cand_id, c.star_id, l.label FROM candidates c JOIN labels l USING (cand_id) WHERE c.campaign = ? ORDER BY c.cand_id",
        [campaign],
    ).fetchall()
    return [r[0] for r in rows], [r[1] for r in rows], np.asarray([float(r[2]) for r in rows])


def stage_combine(
    ctx: Ctx,
    con: duckdb.DuckDBPyConnection,
    run: Run,
    reference: str,
    targets: Sequence[Cand],
    echo: Echo,
) -> dict[str, Any]:
    import joblib

    from exohunter.combine import features, model

    th = Thresholds(ctx.thresholds, "combine")
    ids, stars_, y = labelled(con, reference)
    if len(ids) < 20:
        raise ConfigError(
            f"Ensemble de référence {reference} : {len(ids)} exemples étiquetés (20 au minimum)"
        )
    x = features.feature_matrix(con, ids)
    trained = model.train(
        x,
        y,
        stars_,
        features.FEATURES,
        th.f("test_fraction"),
        th.f("calibration_fraction"),
        th.i("seed"),
    )
    out_dir = ctx.path("paths.data") / "models"
    out_dir.mkdir(parents=True, exist_ok=True)
    joblib.dump(trained, out_dir / f"{trained.version}.joblib")
    xt = features.feature_matrix(con, [c.cand_id for c in targets])
    p, lo, hi = trained.predict(xt)
    fh = hash_inputs(xt)
    con.executemany(
        "INSERT INTO scores VALUES (?, ?, ?, ?, ?, ?, ?)",
        [
            [c.cand_id, float(p[i]), float(lo[i]), float(hi[i]), trained.version, fh, run.run_id]
            for i, c in enumerate(targets)
        ],
    )
    report = dict(
        trained.report, model_version=trained.version, reference=reference, n_scored=len(targets)
    )
    rep = ctx.path("paths.reports") / f"calibration_{reference}.json"
    rep.parent.mkdir(parents=True, exist_ok=True)
    rep.write_text(json.dumps(report, indent=2, ensure_ascii=False))
    echo(
        f"  modèle {trained.version} : Brier {report['brier']:.3f}, AUC {report['auc']}, {len(targets)} candidats notés"
    )
    return report


# --------------------------------------------------------------------------- statut final


def stage_verdict(
    ctx: Ctx, con: duckdb.DuckDBPyConnection, run: Run, cands: Sequence[Cand], echo: Echo
) -> dict[str, int]:
    from exohunter.verdict import decide

    th = Thresholds(ctx.thresholds, "verdict")
    rule = f"v{ctx.thresholds.get('version')}-{ctx.thresholds.digest()[:8]}"
    counts: dict[str, int] = {}
    for c in cands:
        rows = con.execute(
            "SELECT test, verdict, metric_id FROM metrics_latest WHERE cand_id = ? AND name = 'verdict'",
            [c.cand_id],
        ).fetchall()
        verdicts = {t: (v, m) for t, v, m in rows}
        srow = con.execute(
            "SELECT p_planet, p_interval_lo, p_interval_hi, model_version FROM scores_latest WHERE cand_id = ?",
            [c.cand_id],
        ).fetchone()
        score = (float(srow[0]), float(srow[1]), float(srow[2])) if srow else None
        d = decide(verdicts, score, th)
        just = list(d.justifying) + ([f"score:{srow[3]}"] if srow else [])
        con.execute(
            "INSERT INTO verdicts VALUES (?, ?, ?, ?, ?)",
            [c.cand_id, d.status, rule, just, run.run_id],
        )
        con.execute("UPDATE candidates SET status = ? WHERE cand_id = ?", [d.status, c.cand_id])
        counts[d.status] = counts.get(d.status, 0) + 1
    echo("  " + ", ".join(f"{k} {v}" for k, v in sorted(counts.items())))
    return counts


# --------------------------------------------------------------------------- modules 8 et 9 : agents


def stage_agents(
    ctx: Ctx,
    con: duckdb.DuckDBPyConnection,
    run: Run,
    cands: Sequence[Cand],
    client: Any,
    echo: Echo,
) -> None:
    from exohunter.agents import llm, verifier
    from exohunter.store import utcnow

    th = Thresholds(ctx.thresholds, "agents")
    for c in cands:
        known = [
            r[0]
            for r in con.execute(
                "SELECT metric_id FROM metrics_latest WHERE cand_id = ?", [c.cand_id]
            ).fetchall()
        ]
        try:
            summ = llm.write_summary(client, con, c.cand_id, th)
            chk = verifier.check(summ.text, known, [c.cand_id])
            con.execute(
                "INSERT INTO agent_texts VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                [
                    c.cand_id,
                    "orchestrator",
                    summ.text,
                    chk.ok,
                    "\n".join(chk.problems),
                    summ.model,
                    run.run_id,
                    utcnow(),
                ],
            )
            crit = llm.critique(client, con, c.cand_id, summ.text, th)
            text = llm.skeptic_to_text(crit.text)
            chk2 = verifier.check(text, known, [c.cand_id])
            con.execute(
                "INSERT INTO agent_texts VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                [
                    c.cand_id,
                    "skeptic",
                    text,
                    chk2.ok,
                    "\n".join(chk2.problems),
                    crit.model,
                    run.run_id,
                    utcnow(),
                ],
            )
        except (llm.AgentError, json.JSONDecodeError) as exc:
            echo(f"  {c.cand_id} : agent arrêté ({exc})")
            continue
        echo(
            f"  {c.cand_id} : synthèse {'vérifiée' if chk.ok else 'REJETÉE'}, contre-expertise "
            f"{'vérifiée' if chk2.ok else 'REJETÉE'} ({summ.tool_calls + crit.tool_calls} appels d'outils)"
        )


# --------------------------------------------------------------------------- croisement par identifiants


def dr2_query(t4: str, t3: str, ids: Sequence[int]) -> str:
    return (
        f"SELECT n4.source_id, n4.probable_match, n3.dr2_source_id FROM {t4} AS n4 "
        f"JOIN {t3} AS n3 ON n3.dr3_source_id = n4.dr3_source_id "
        f"WHERE n4.source_id IN ({', '.join(str(int(i)) for i in ids)})"
    )


def dr2_map(
    ctx: Ctx, tap: TapClient | None, sch: gaia.Schema, gaia_ids: Sequence[int]
) -> dict[int, list[int]]:
    """DR4 → DR3 (gaiadr4.dr3_neighbourhood) → DR2 (gaiadr3.dr2_neighbourhood).

    Les correspondances marquées `probable_match` sont préférées quand il y en a.
    """
    s = ctx.settings
    t4 = s.require_str("crossmatch.dr3_neighbourhood_table")
    t3 = s.require_str("crossmatch.dr2_neighbourhood_table")
    sch.require_columns(t4, ["source_id", "dr3_source_id", "probable_match"])
    out: dict[int, list[tuple[int, bool]]] = {}
    ids = sorted({int(i) for i in gaia_ids})
    batch = s.require_int("gaia.batch_size")
    for start in range(0, len(ids), batch):
        chunk = ids[start : start + batch]
        query = dr2_query(t4, t3, chunk)
        table, _ = gaia.run_cached(tap, ctx.cache, "dr4_to_dr2", query)
        for r in table:
            pm = str(r["probable_match"]).strip().lower() in ("1", "true", "t")
            out.setdefault(int(r["source_id"]), []).append((int(r["dr2_source_id"]), pm))
    result: dict[int, list[int]] = {}
    for sid, pairs in out.items():
        probable = [d for d, p in pairs if p]
        result[sid] = sorted(set(probable or [d for d, _ in pairs]))
    return result
