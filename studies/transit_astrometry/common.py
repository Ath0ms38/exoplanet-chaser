"""Outils communs de l'étude de faisabilité « astrométrie Gaia DR4 guidée par le transit »."""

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
    """Requête ADQL mise en cache (data/raw/gaia/<product>/), réponse brute conservée."""
    client = tap()
    key = hashlib.sha256(query.encode()).hexdigest()[:16]

    def fetch() -> bytes:
        if client is None:
            raise RuntimeError("réseau requis")
        return client.run_async(query, "votable")

    cached = CTX.cache.get_or_fetch("gaia", product, key, "vot", fetch, {"adql": query})
    table = Table.read(io.BytesIO(cached.read_bytes()), format="votable")
    for name in table.colnames:
        if name != name.lower():
            table.rename_column(name, name.lower())
    return table


EU_URL = "http://voparis-tap-planeto.obspm.fr/tap/sync"


def eu_query(query: str, product: str) -> Table:
    """Requête ADQL à exoplanet.eu (service TAP de l'Observatoire de Paris), mise en cache."""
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
