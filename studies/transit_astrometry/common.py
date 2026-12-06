"""Shared tools for the feasibility study "transit-guided Gaia DR4 astrometry"."""

from __future__ import annotations

import hashlib
import io

import httpx
from astropy.table import Table

from exohunter.context import Ctx
from exohunter.ingest.tap import USER_AGENT, TapClient

CTX = Ctx.build(allow_dirty=True, need_version=False)


def tap() -> TapClient | None:
    return CTX.tap()


def adql(query: str, product: str) -> Table:
    """Cached ADQL query (data/raw/gaia/<product>/), raw response kept."""
    client = tap()
    key = hashlib.sha256(query.encode()).hexdigest()[:16]

    def fetch() -> bytes:
        if client is None:
            raise RuntimeError("network required")
        return client.run_async(query, "votable")

    cached = CTX.cache.get_or_fetch("gaia", product, key, "vot", fetch, {"adql": query})
    table = Table.read(io.BytesIO(cached.read_bytes()), format="votable")
    for name in table.colnames:
        if name != name.lower():
            table.rename_column(name, name.lower())
    return table


EU_URL = "http://voparis-tap-planeto.obspm.fr/tap/sync"


def eu_query(query: str, product: str) -> Table:
    """Cached ADQL query to exoplanet.eu (Paris Observatory TAP service)."""
    key = hashlib.sha256(query.encode()).hexdigest()[:16]

    def fetch() -> bytes:
        r = httpx.get(
            EU_URL,
            params={"REQUEST": "doQuery", "LANG": "ADQL", "QUERY": query, "FORMAT": "votable"},
            headers={"User-Agent": USER_AGENT},
            timeout=180,
        )
        r.raise_for_status()
        return r.content

    cached = CTX.cache.get_or_fetch("exoplanet_eu", product, key, "vot", fetch, {"adql": query})
    return Table.read(io.BytesIO(cached.read_bytes()), format="votable")
