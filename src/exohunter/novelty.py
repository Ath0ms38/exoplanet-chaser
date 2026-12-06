"""Module 10: is the candidate already known?

Catalogues queried (raw answers cached): ExoFOP TOI and CTOI,
exoplanet.eu (TAP), Gaia DR4 (gaia_exoplanet_candidates.known_system), SIMBAD, VSX,
the TESS eclipsing-binary catalogue. The matching functions are pure.
"""

from __future__ import annotations

import datetime as dt
import io
import math
from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass

import httpx
import numpy as np
from astropy.table import Table

from exohunter.config import Config
from exohunter.ingest.cache import Cache, CachedFile
from exohunter.ingest.tap import USER_AGENT, Throttle
from exohunter.registry.crossmatch import separation_arcsec

PLANET_DISPOSITIONS = {"CP", "KP", "PC", "APC"}
MATCHED = {"match", "period_match"}
INFO_ONLY = {"simbad"}


@dataclass(frozen=True)
class Target:
    cand_id: str
    tic_id: int | None
    ra: float  # J2000 (catalogue epoch)
    dec: float
    period: float | None


@dataclass(frozen=True)
class Hit:
    catalog: str
    match_id: str | None
    separation_arcsec: float | None
    status: str  # match, period_match, no_match, error
    detail: str = ""


def _col(table: Table, *names: str) -> str | None:
    lower = {c.lower(): c for c in table.colnames}
    for n in names:
        if n.lower() in lower:
            return str(lower[n.lower()])
    return None


def _float(v: object) -> float | None:
    try:
        x = float(v)  # type: ignore[arg-type]
    except (TypeError, ValueError):
        return None
    return x if math.isfinite(x) else None


def period_compatible(p1: float | None, p2: float | None, tol: float) -> bool:
    if not p1 or not p2:
        return False
    r = p1 / p2
    return any(abs(r / k - 1) < tol for k in (1 / 3, 0.5, 1.0, 2.0, 3.0))


def match_table(
    target: Target,
    table: Table,
    catalog: str,
    id_cols: Sequence[str],
    radius_arcsec: float,
    period_tol: float,
    tic_cols: Sequence[str] = (),
    ra_cols: Sequence[str] = ("ra", "RAJ2000", "_RA"),
    dec_cols: Sequence[str] = ("dec", "DEJ2000", "_DE"),
    period_cols: Sequence[str] = (),
    extra_cols: Sequence[str] = (),
) -> list[Hit]:
    """Matches by TIC identifier (if possible) or by position, with a period check."""
    id_c = _col(table, *id_cols)
    tic_c = _col(table, *tic_cols) if tic_cols else None
    ra_c, dec_c = _col(table, *ra_cols), _col(table, *dec_cols)
    per_c = _col(table, *period_cols) if period_cols else None
    extra = [c for c in (_col(table, e) for e in extra_cols) if c]
    hits: list[Hit] = []
    for row in table:
        sep = None
        by_tic = (
            tic_c is not None
            and target.tic_id is not None
            and _float(row[tic_c]) == float(target.tic_id)
        )
        if ra_c and dec_c:
            ra, dec = _float(row[ra_c]), _float(row[dec_c])
            if ra is not None and dec is not None:
                sep = separation_arcsec(target.ra, target.dec, ra, dec)
        if not by_tic and (sep is None or sep > radius_arcsec):
            continue
        per = _float(row[per_c]) if per_c else None
        status = "period_match" if period_compatible(per, target.period, period_tol) else "match"
        detail = "; ".join(f"{c}={row[c]}" for c in extra)
        if per is not None:
            detail = f"P={per:.6g} d" + (f"; {detail}" if detail else "")
        hits.append(Hit(catalog, str(row[id_c]) if id_c else None, sep, status, detail))
    return hits or [Hit(catalog, None, None, "no_match")]


def summarise(hits: Sequence[Hit]) -> str:
    """Novelty status: connu, deja_signale, variable_connue, nouveau (or incomplete)."""
    # Only real matches count (neither "error" nor "info", cf. SIMBAD).
    by = {h.catalog: h for h in hits if h.status in MATCHED}
    # SIMBAD is informative only: its outage does not make the result incomplete.
    incomplete = any(h.status == "error" and h.catalog not in INFO_ONLY for h in hits)
    # VSX type EP = host star of a known transiting exoplanet.
    vsx_planet = any(
        h.catalog == "vsx" and h.status in MATCHED and "Type=EP" in h.detail for h in hits
    )
    if "exoplanet_eu" in by or "gaia_dr4_known_system" in by or vsx_planet:
        return "connu"
    if "exofop_toi" in by or "exofop_ctoi" in by:
        return "deja_signale"
    if "vsx" in by or "tess_eb" in by:
        return "variable_connue"
    return "nouveau_incomplet" if incomplete else "nouveau"


# --------------------------------------------------------------------------- catalogue access


class NoveltyClient:
    def __init__(self, cache: Cache, settings: Config) -> None:
        self.cache = cache
        self.s = settings
        self.throttle = Throttle(settings.require_float("mast.min_interval_s"))
        self.today = dt.datetime.now(dt.UTC).date().isoformat()

    def _http_csv(
        self,
        source: str,
        product: str,
        key: str,
        url: str,
        params: dict[str, str] | None = None,
        fmt: str = "csv",
    ) -> tuple[Table, CachedFile]:
        def fetch() -> bytes:
            self.throttle.wait()
            r = httpx.get(
                url,
                params=params,
                headers={"User-Agent": USER_AGENT},
                timeout=180,
                follow_redirects=True,
            )
            if r.status_code == 403 and "cloudflare" in r.text.lower():
                raise RuntimeError(f"{source} refuses automated access (Cloudflare page, HTTP 403)")
            r.raise_for_status()
            return r.content

        ext = "vot" if fmt == "votable" else fmt
        cached = self.cache.get_or_fetch(
            source, product, key, ext, fetch, {"url": url, "params": params}
        )
        return Table.read(io.BytesIO(cached.read_bytes()), format=fmt), cached

    def ctoi(self) -> tuple[Table, CachedFile]:
        return self._http_csv(
            "exofop", "ctoi", self.today, self.s.require_str("novelty.exofop_ctoi_url")
        )

    def exoplanet_eu_cone(
        self, ra: float, dec: float, radius_arcsec: float
    ) -> tuple[Table, CachedFile]:
        """Extrasolar Planets Encyclopaedia (exoplanet.eu), TAP service of the Paris
        Observatory. Replaces the NASA Exoplanet Archive, which refuses automated clients."""
        adql = (
            "SELECT target_name, star_name, ra, dec, period, detection_type, publication_status "
            f"FROM {self.s.require_str('novelty.exoplanet_eu_table')} WHERE 1 = CONTAINS("
            f"POINT('ICRS', ra, dec), CIRCLE('ICRS', {ra:.6f}, {dec:.6f}, {radius_arcsec / 3600:.6f}))"
        )
        key = f"{ra:.5f}_{dec:+.5f}_{radius_arcsec:g}"
        return self._http_csv(
            "exoplanet_eu",
            "epn_core_cone",
            key,
            self.s.require_str("novelty.exoplanet_eu_tap_url"),
            {"REQUEST": "doQuery", "LANG": "ADQL", "QUERY": adql, "FORMAT": "votable"},
            fmt="votable",
        )

    def _votable(
        self,
        source: str,
        product: str,
        key: str,
        fetch_table: Callable[[], Table | None],
        origin: dict[str, object],
    ) -> Table:
        def fetch() -> bytes:
            self.throttle.wait()
            t = fetch_table()
            t = t if t is not None else Table()
            out = Table(t, masked=True)
            for name in out.colnames:
                if out[name].dtype.kind == "O":
                    out[name] = [str(v) for v in out[name]]
            buf = io.BytesIO()
            out.write(buf, format="votable")
            return buf.getvalue()

        cached = self.cache.get_or_fetch(source, product, key, "vot", fetch, origin)
        return Table.read(io.BytesIO(cached.read_bytes()), format="votable")

    def vizier_cone(self, catalog: str, ra: float, dec: float, radius_arcsec: float) -> Table:
        server = self.s.require_str("novelty.vizier_server")

        def get() -> Table | None:
            import astropy.units as u
            from astropy.coordinates import SkyCoord
            from astroquery.vizier import Vizier

            res = Vizier(
                catalog=catalog,
                columns=["*", "_RAJ2000", "_DEJ2000"],
                row_limit=50,
                vizier_server=server,
            ).query_region(SkyCoord(ra * u.deg, dec * u.deg), radius=radius_arcsec * u.arcsec)
            return res[0] if len(res) else None

        key = f"{ra:.5f}_{dec:+.5f}_{radius_arcsec:g}"
        return self._votable(
            "vizier",
            catalog.replace("/", "_"),
            key,
            get,
            {
                "catalog": catalog,
                "server": server,
                "ra": ra,
                "dec": dec,
                "radius_arcsec": radius_arcsec,
            },
        )

    def simbad_cone(self, ra: float, dec: float, radius_arcsec: float) -> Table:
        def get() -> Table | None:
            import astropy.units as u
            from astropy.coordinates import SkyCoord
            from astroquery.simbad import Simbad

            # Mirrors tried in order (the CDS was down on 6 December 2026;
            # simbad.idia.ac.za was answering).
            servers = self.s.get("novelty.simbad_servers", None) or [None]
            last: Exception | None = None
            for server in servers:
                s = Simbad()
                if server:
                    s.server = str(server)
                try:
                    # add_votable_fields already queries the server: keep it inside the try,
                    # otherwise an outage of the first server prevents trying the mirrors.
                    s.add_votable_fields("otype")
                    return s.query_region(
                        SkyCoord(ra * u.deg, dec * u.deg), radius=radius_arcsec * u.arcsec
                    )
                except Exception as exc:  # server unavailable: next mirror
                    last = exc
            assert last is not None
            raise last

        key = f"{ra:.5f}_{dec:+.5f}_{radius_arcsec:g}"
        return self._votable(
            "simbad", "cone", key, get, {"ra": ra, "dec": dec, "radius_arcsec": radius_arcsec}
        )


def _need(table: Table | None, err: str | None) -> Table:
    if table is None:
        raise RuntimeError(err or "catalogue unavailable")
    return table


def check(
    client: NoveltyClient,
    target: Target,
    toi: Table | None,
    ctoi: Table | None,
    gaia_known_system: str | None,
    errors: Mapping[str, str | None] | None = None,
) -> list[Hit]:
    """`toi`/`ctoi` set to None (with a message in `errors`): catalogue unreachable → error status."""
    errors = errors or {}
    s = client.s
    radius = s.require_float("novelty.match_radius_arcsec")
    tol = s.require_float("novelty.period_rel_tol")
    hits: list[Hit] = []

    def guarded(name: str, fn: Callable[[], list[Hit]]) -> None:
        try:
            hits.extend(fn())
        except Exception as exc:  # a catalogue that is down must not block the others
            hits.append(Hit(name, None, None, "error", str(exc)[:200]))

    guarded(
        "exofop_toi",
        lambda: match_table(
            target,
            _need(toi, errors.get("exofop_toi")),
            "exofop_toi",
            ["TOI"],
            radius,
            tol,
            tic_cols=["TIC ID"],
            ra_cols=["RA"],
            dec_cols=["Dec"],
            period_cols=["Period (days)"],
            extra_cols=["TFOPWG Disposition"],
        ),
    )
    guarded(
        "exofop_ctoi",
        lambda: match_table(
            target,
            _need(ctoi, errors.get("exofop_ctoi")),
            "exofop_ctoi",
            ["CTOI"],
            radius,
            tol,
            tic_cols=["TIC ID"],
            ra_cols=["RA"],
            dec_cols=["Dec"],
            period_cols=["Period (days)"],
        ),
    )
    guarded(
        "exoplanet_eu",
        lambda: match_table(
            target,
            client.exoplanet_eu_cone(target.ra, target.dec, radius)[0],
            "exoplanet_eu",
            ["target_name"],
            radius,
            tol,
            period_cols=["period"],
            extra_cols=["publication_status", "detection_type"],
        ),
    )
    if errors.get("gaia_dr4_known_system"):
        hits.append(
            Hit("gaia_dr4_known_system", None, None, "error", str(errors["gaia_dr4_known_system"]))
        )
    elif gaia_known_system:
        hits.append(Hit("gaia_dr4_known_system", gaia_known_system, 0.0, "match"))
    else:
        hits.append(Hit("gaia_dr4_known_system", None, None, "no_match"))
    simbad_r = s.require_float("novelty.simbad_radius_arcsec")
    guarded(
        "simbad",
        lambda: match_table(
            target,
            client.simbad_cone(target.ra, target.dec, simbad_r),
            "simbad",
            ["main_id", "MAIN_ID"],
            simbad_r,
            tol,
            extra_cols=["otype", "OTYPE"],
        ),
    )
    guarded(
        "vsx",
        lambda: match_table(
            target,
            client.vizier_cone(s.require_str("novelty.vizier_vsx"), target.ra, target.dec, radius),
            "vsx",
            ["Name"],
            radius,
            tol,
            period_cols=["Period"],
            extra_cols=["Type"],
        ),
    )
    guarded(
        "tess_eb",
        lambda: match_table(
            target,
            client.vizier_cone(
                s.require_str("novelty.vizier_tess_eb"), target.ra, target.dec, radius
            ),
            "tess_eb",
            ["TIC"],
            radius,
            tol,
            tic_cols=["TIC"],
            period_cols=["Per", "Period"],
        ),
    )
    # SIMBAD: we only keep the object itself (not a novelty detection).
    return [
        h
        if h.catalog != "simbad"
        else Hit(
            h.catalog,
            h.match_id,
            h.separation_arcsec,
            "info" if h.status in MATCHED else h.status,
            h.detail,
        )
        for h in hits
    ]


def known_systems(table: Table) -> dict[int, str]:
    """source_id → known_system (empty string = unknown, cf. check of 2026-12-05)."""
    out: dict[int, str] = {}
    for row in table:
        ks = row["known_system"]
        if ks is None or np.ma.is_masked(ks) or not str(ks).strip():
            continue
        out[int(row["source_id"])] = str(ks).strip()
    return out
