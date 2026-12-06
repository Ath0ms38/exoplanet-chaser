"""Catalogues externes : TIC (MAST) et table des TOI d'ExoFOP."""

from __future__ import annotations

import datetime as dt
import io
from collections.abc import Sequence

import astropy.units as u
import httpx
from astropy.coordinates import SkyCoord
from astropy.table import Table

from exohunter.ingest.cache import Cache, CachedFile, sha256_bytes
from exohunter.ingest.tap import USER_AGENT, Throttle

TIC_COLUMNS = [
    "ID",
    "ra",
    "dec",
    "pmRA",
    "pmDEC",
    "Tmag",
    "GAIAmag",
    "GAIA",
    "disposition",
    "duplicate_id",
    "objType",
]

EXOFOP_TOI_URL = "https://exofop.ipac.caltech.edu/tess/download_toi.php?sort=toi&output=csv"


def _table_bytes(table: Table) -> bytes:
    keep = [c for c in TIC_COLUMNS if c in table.colnames]
    buf = io.BytesIO()
    out = Table(table[keep], masked=True)
    for name in out.colnames:
        if out[name].dtype.kind == "O":
            out[name] = [str(v) if v is not None else "" for v in out[name]]
    out.write(buf, format="votable")
    return buf.getvalue()


def _read(cached: CachedFile) -> Table:
    return Table.read(io.BytesIO(cached.read_bytes()), format="votable")


class TicClient:
    """Requêtes TIC via astroquery.mast, mises en cache (format VOTable re-sérialisé)."""

    def __init__(self, cache: Cache, min_interval_s: float = 0.5) -> None:
        self.cache = cache
        self.throttle = Throttle(min_interval_s)

    def by_gaia_dr2(self, dr2_ids: Sequence[int]) -> tuple[Table, CachedFile]:
        ids = sorted({str(int(i)) for i in dr2_ids})
        key = f"dr2_{len(ids)}_{sha256_bytes(','.join(ids).encode())[:16]}"

        def fetch() -> bytes:
            from astroquery.mast import Catalogs

            self.throttle.wait()
            return _table_bytes(Catalogs.query_criteria(catalog="Tic", GAIA=ids))

        origin = {"service": "MAST Catalogs.query_criteria", "catalog": "Tic", "GAIA": ids}
        cached = self.cache.get_or_fetch("mast", "tic_by_gaia_dr2", key, "vot", fetch, origin)
        return _read(cached), cached

    def cone(self, ra: float, dec: float, radius_arcsec: float) -> tuple[Table, CachedFile]:
        key = f"cone_{ra:.6f}_{dec:+.6f}_{radius_arcsec:g}"

        def fetch() -> bytes:
            from astroquery.mast import Catalogs

            self.throttle.wait()
            coord = SkyCoord(ra * u.deg, dec * u.deg)
            return _table_bytes(
                Catalogs.query_region(coord, radius=radius_arcsec * u.arcsec, catalog="TIC")
            )

        origin = {
            "service": "MAST Catalogs.query_region",
            "catalog": "TIC",
            "ra": ra,
            "dec": dec,
            "radius_arcsec": radius_arcsec,
        }
        cached = self.cache.get_or_fetch("mast", "tic_cone", key, "vot", fetch, origin)
        return _read(cached), cached


def fetch_exofop_toi(cache: Cache, snapshot: dt.date | None = None) -> tuple[Table, CachedFile]:
    """Instantané quotidien de la table des TOI d'ExoFOP (CSV public)."""
    day = (snapshot or dt.datetime.now(dt.UTC).date()).isoformat()

    def fetch() -> bytes:
        resp = httpx.get(
            EXOFOP_TOI_URL, headers={"User-Agent": USER_AGENT}, timeout=120, follow_redirects=True
        )
        resp.raise_for_status()
        return resp.content

    cached = cache.get_or_fetch("exofop", "toi", day, "csv", fetch, {"url": EXOFOP_TOI_URL})
    return Table.read(io.BytesIO(cached.read_bytes()), format="csv"), cached
