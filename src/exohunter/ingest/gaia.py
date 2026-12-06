"""Accès à Gaia DR4 : schéma, listes de candidats, gaia_source, photométrie par époque.

Tous les noms de tables et de colonnes viennent de la configuration et sont
vérifiés contre le schéma découvert (`TAP_SCHEMA`) avant toute requête.
"""

from __future__ import annotations

import datetime as dt
import hashlib
import io
import zipfile
from collections.abc import Callable, Iterable, Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import httpx
import numpy as np
import numpy.typing as npt
from astropy.table import Table, vstack
from tenacity import retry, retry_if_exception, stop_after_attempt, wait_exponential

from exohunter.config import Config, ConfigError
from exohunter.ingest.cache import Cache, CachedFile
from exohunter.ingest.tap import (
    USER_AGENT,
    TapClient,
    Throttle,
    adql_quote,
    retryable,
    votable_to_table,
)

SOURCE = "gaia"
# Sérialisation XML en clair (TABLEDATA) : le format binaire de l'archive ESA contient
# des caractères non ASCII dans des champs « char », illisibles par astropy.
TAP_FORMAT = "votable_plain"


class MissingColumnError(RuntimeError):
    """Colonne ou table attendue absente du schéma réel de l'archive."""


# --------------------------------------------------------------------------- schéma


@dataclass(frozen=True)
class ColumnInfo:
    name: str
    datatype: str
    unit: str
    ucd: str
    description: str


class Schema:
    """Schéma découvert : {table: {colonne: ColumnInfo}} (noms en minuscules)."""

    def __init__(self, tables: dict[str, dict[str, ColumnInfo]], sha256: str) -> None:
        self.tables = tables
        self.sha256 = sha256

    @classmethod
    def from_table(cls, table: Table, sha256: str) -> Schema:
        tables: dict[str, dict[str, ColumnInfo]] = {}
        for row in table:
            tname = str(row["table_name"]).strip().lower()
            cname = str(row["column_name"]).strip().lower()
            info = ColumnInfo(
                name=cname,
                datatype=_text(row["datatype"]),
                unit=_text(row["unit"]),
                ucd=_text(row["ucd"]),
                description=_text(row["description"]),
            )
            tables.setdefault(tname, {})[cname] = info
        return cls(tables, sha256)

    def require_table(self, table: str) -> dict[str, ColumnInfo]:
        key = table.lower()
        if key not in self.tables:
            close = [t for t in self.tables if key.split(".")[-1] in t][:5]
            hint = f" Tables proches : {', '.join(close)}" if close else ""
            raise MissingColumnError(f"Table absente du schéma DR4 : {table}.{hint}")
        return self.tables[key]

    def require_columns(self, table: str, columns: Iterable[str]) -> None:
        cols = self.require_table(table)
        missing = [c for c in columns if c.lower() not in cols]
        if missing:
            raise MissingColumnError(
                f"Colonnes absentes de {table} : {', '.join(missing)}. "
                "Corrigez la configuration d'après docs/gaia_dr4_schema.md."
            )

    def require_unit(self, table: str, column: str, allowed: Iterable[str]) -> None:
        """Vérifie l'unité déclarée d'une colonne ; échoue si elle est absente ou inattendue."""
        cols = self.require_table(table)
        info = cols.get(column.lower())
        if info is None:
            raise MissingColumnError(f"Colonne absente de {table} : {column}")
        ok = {a.lower() for a in allowed}
        if info.unit.lower() not in ok:
            raise MissingColumnError(
                f"Unité inattendue pour {table}.{column} : « {info.unit} » "
                f"(attendu : {', '.join(sorted(ok))})"
            )


def _rel(path: Path) -> str:
    try:
        return str(path.resolve().relative_to(Path.cwd().resolve()))
    except ValueError:
        return path.name


def _text(value: object) -> str:
    if value is None or np.ma.is_masked(value):
        return ""
    return str(value).strip()


def schema_query(prefix: str) -> str:
    return (
        "SELECT table_name, column_name, datatype, unit, ucd, description "
        "FROM TAP_SCHEMA.columns "
        f"WHERE table_name LIKE {adql_quote(prefix + '.%')}"
    )


def fetch_schema(tap: TapClient | None, cache: Cache, prefix: str) -> tuple[Schema, CachedFile]:
    query = schema_query(prefix)

    def fetch() -> bytes:
        if tap is None:
            raise RuntimeError("Client TAP requis pour télécharger le schéma")
        return tap.run_async(query, TAP_FORMAT)

    origin = {"url": tap.url if tap else None, "adql": query, "format": TAP_FORMAT}
    cached = cache.get_or_fetch(SOURCE, "tap_schema", schema_key(prefix), "vot", fetch, origin)
    table = votable_to_table(cached.read_bytes())
    return Schema.from_table(table, cached.sha256), cached


def write_schema_markdown(schema: Schema, cached: CachedFile, out: Path) -> None:
    lines = [
        "# Schéma réel de Gaia DR4 (découvert automatiquement)",
        "",
        "> Généré par `exohunter schema` à partir de `TAP_SCHEMA.columns`. "
        "Ne pas modifier à la main.",
        f"> Fichier source : `{_rel(cached.path)}` — SHA-256 `{cached.sha256}`.",
        f"> Téléchargé le {cached.meta.get('fetched_at', '?')} ; généré le "
        f"{dt.datetime.now(dt.UTC).isoformat()}.",
        "",
        f"{len(schema.tables)} tables, {sum(len(c) for c in schema.tables.values())} colonnes.",
        "",
        "## Tables",
        "",
    ]
    for tname in sorted(schema.tables):
        lines.append(f"- [`{tname}`](#{tname.replace('.', '')}) ({len(schema.tables[tname])})")
    for tname in sorted(schema.tables):
        lines += ["", f"## {tname}", "", "| Colonne | Type | Unité | UCD | Description |"]
        lines.append("| --- | --- | --- | --- | --- |")
        for col in schema.tables[tname].values():
            desc = col.description.replace("|", "\\|").replace("\n", " ")
            if len(desc) > 200:
                desc = desc[:197] + "..."
            lines.append(f"| `{col.name}` | {col.datatype} | {col.unit} | {col.ucd} | {desc} |")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")


# --------------------------------------------------------------------------- requêtes


def query_key(query: str) -> str:
    """Clé de cache d'une requête : empreinte du format et du texte ADQL."""
    return hashlib.sha256(f"{TAP_FORMAT}\n{query}".encode()).hexdigest()[:16]


def schema_key(prefix: str) -> str:
    return f"{prefix}-{TAP_FORMAT}"


def epoch_key(source_id: int) -> str:
    return f"{int(source_id)}-{TAP_FORMAT}"


def run_cached(
    tap: TapClient | None, cache: Cache, product: str, query: str
) -> tuple[Table, CachedFile]:
    def fetch() -> bytes:
        if tap is None:
            raise RuntimeError("Client TAP requis")
        return tap.run_async(query, TAP_FORMAT)

    origin = {"url": tap.url if tap else None, "adql": query, "format": TAP_FORMAT}
    cached = cache.get_or_fetch(SOURCE, product, query_key(query), "vot", fetch, origin)
    return votable_to_table(cached.read_bytes()), cached


@dataclass(frozen=True)
class CampaignColumns:
    id_column: str
    period: str | None
    t0: str | None
    depth: str | None
    duration: str | None

    def selected(self) -> list[str]:
        cols = [self.id_column]
        cols += [c for c in (self.period, self.t0, self.depth, self.duration) if c]
        return cols


def campaign_columns(campaign: Config) -> CampaignColumns:
    return CampaignColumns(
        id_column=campaign.require_str("query.id_column"),
        period=campaign.get("query.columns.period"),
        t0=campaign.get("query.columns.t0"),
        depth=campaign.get("query.columns.depth"),
        duration=campaign.get("query.columns.duration"),
    )


def campaign_ids(campaign: Config, root: Path) -> list[int] | None:
    """Identifiants listés dans `query.id_list` (CSV avec une colonne `id_column`), sinon None."""
    rel = campaign.get("query.id_list")
    if not rel:
        return None
    path = root / rel
    if not path.exists():
        raise ConfigError(f"query.id_list : fichier absent ({path})")
    id_col = campaign.require_str("query.id_column")
    table = Table.read(path, format="csv")
    if id_col not in table.colnames:
        raise ConfigError(f"{path} : colonne {id_col} absente")
    return sorted({int(v) for v in table[id_col]})


def campaign_query(campaign: Config, schema: Schema, ids: Sequence[int] | None = None) -> str:
    table = campaign.require_str("query.table")
    cols = campaign_columns(campaign)
    schema.require_columns(table, cols.selected())
    clauses: list[str] = []
    where = campaign.get("query.where")
    if where:
        clauses.append(f"({where})")
    if ids is not None:
        if not ids:
            raise ConfigError("query.id_list est vide")
        clauses.append(f"{cols.id_column} IN ({', '.join(str(int(i)) for i in ids)})")
    if campaign.get("query.require_where", False) and not clauses:
        # Ni filtre ni liste : la sélection n'est pas encore confirmée (règle 2).
        campaign.require("query.id_list")
    sql = f"SELECT {', '.join(cols.selected())} FROM {table}"
    if clauses:
        sql += " WHERE " + " AND ".join(clauses)
    return sql + f" ORDER BY {cols.id_column}"


def fetch_campaign_list(
    tap: TapClient | None, cache: Cache, campaign: Config, schema: Schema, root: Path
) -> tuple[Table, CachedFile]:
    query = campaign_query(campaign, schema, campaign_ids(campaign, root))
    return run_cached(tap, cache, f"campaign_{campaign.require_str('name')}", query)


def fetch_by_ids(
    tap: TapClient | None,
    cache: Cache,
    schema: Schema,
    table: str,
    id_col: str,
    cols: Sequence[str],
    source_ids: Sequence[int],
    batch: int,
    product: str,
) -> tuple[Table, list[CachedFile]]:
    """Lignes de `table` pour `source_ids`, par lots ; colonnes vérifiées contre le schéma."""
    cols = list(cols)
    schema.require_columns(table, cols)
    parts: list[Table] = []
    files: list[CachedFile] = []
    ids = sorted({int(i) for i in source_ids})
    for start in range(0, len(ids), batch):
        chunk = ids[start : start + batch]
        query = (
            f"SELECT {', '.join(cols)} FROM {table} "
            f"WHERE {id_col} IN ({', '.join(str(i) for i in chunk)}) ORDER BY {id_col}"
        )
        part, cached = run_cached(tap, cache, product, query)
        parts.append(part)
        files.append(cached)
    if not parts:
        return Table(names=cols), files
    return vstack(parts, metadata_conflicts="silent"), files


def fetch_sources(
    tap: TapClient | None,
    cache: Cache,
    settings: Config,
    schema: Schema,
    source_ids: Sequence[int],
) -> tuple[Table, list[CachedFile]]:
    """Lignes de gaia_source pour `source_ids`, par lots de `gaia.batch_size`."""
    return fetch_by_ids(
        tap,
        cache,
        schema,
        settings.require_str("gaia.source_table"),
        settings.require_str("gaia.source_id_column"),
        list(settings.require("gaia.source_columns")),
        source_ids,
        settings.require_int("gaia.batch_size"),
        "gaia_source",
    )


def cone_query(
    tap: TapClient | None,
    cache: Cache,
    schema: Schema,
    table: str,
    cols: Sequence[str],
    ra: float,
    dec: float,
    radius_arcsec: float,
    product: str,
) -> tuple[Table, CachedFile]:
    """Sources de `table` dans un cône (ADQL CONTAINS/POINT/CIRCLE), en cache."""
    cols = list(cols)
    schema.require_columns(table, [*cols, "ra", "dec"])
    query = (
        f"SELECT {', '.join(cols)} FROM {table} WHERE 1 = CONTAINS(POINT('ICRS', ra, dec), "
        f"CIRCLE('ICRS', {ra:.8f}, {dec:.8f}, {radius_arcsec / 3600.0:.8f}))"
    )
    return run_cached(tap, cache, product, query)


# --------------------------------------------------------------------------- photométrie par époque


@dataclass(frozen=True)
class EpochSeries:
    source_id: int
    t_gaia: npt.NDArray[np.float64]  # jours depuis gaia.time_zero_point_jd (TCB)
    mag: npt.NDArray[np.float64]
    band: str
    sha256: str


def _epoch_columns(settings: Config) -> list[str]:
    layout = settings.require_str("gaia.epoch_photometry.layout")
    cols = [
        settings.require_str("gaia.epoch_photometry.columns.time"),
        settings.require_str("gaia.epoch_photometry.columns.mag"),
    ]
    if layout == "long":
        cols.append(settings.require_str("gaia.epoch_photometry.columns.band"))
    elif layout not in ("wide", "arrays"):
        raise ConfigError(f"gaia.epoch_photometry.layout inconnu : {layout}")
    reject = settings.get("gaia.epoch_photometry.columns.reject")
    if reject:
        cols.append(reject)
    return cols


def parse_datalink_payload(data: bytes) -> Table:
    """Réponse DataLink brute (VOTable, ou archive zip contenant un VOTable) → table."""
    if data[:2] == b"PK":
        with zipfile.ZipFile(io.BytesIO(data)) as zf:
            members = [n for n in zf.namelist() if not n.endswith("/")]
            if len(members) != 1:
                raise ValueError(f"Archive DataLink : 1 fichier attendu, {len(members)} trouvés")
            data = zf.read(members[0])
    return votable_to_table(data)


_DATALINK_THROTTLE = Throttle(1.0)


def _fetch_datalink(
    settings: Config, source_id: int, retrieval_type: str | None = None
) -> tuple[Callable[[], bytes], dict[str, Any]]:
    url = settings.require_str("gaia.epoch_photometry.datalink_url")
    params = {
        "RETRIEVAL_TYPE": retrieval_type
        or settings.require_str("gaia.epoch_photometry.datalink_retrieval_type"),
        "RELEASE": settings.require_str("gaia.epoch_photometry.datalink_release"),
        "ID": str(int(source_id)),
        # « INDIVIDUAL » est refusé depuis DR4 (erreur 500 lue le 6 décembre 2026).
        "DATA_STRUCTURE": settings.require_str("gaia.epoch_photometry.datalink_data_structure"),
        "FORMAT": TAP_FORMAT,
        "VALID_DATA": "false",
    }

    _DATALINK_THROTTLE.min_interval_s = settings.require_float("gaia.min_interval_s")

    @retry(
        retry=retry_if_exception(retryable),
        stop=stop_after_attempt(settings.require_int("gaia.max_retries")),
        wait=wait_exponential(multiplier=2, max=60),
        reraise=True,
    )
    def fetch() -> bytes:
        _DATALINK_THROTTLE.wait()
        resp = httpx.post(
            url,
            data=params,
            headers={"User-Agent": USER_AGENT},
            timeout=120,
            follow_redirects=True,
        )
        resp.raise_for_status()
        return resp.content

    return fetch, {"url": url, "params": params}


def fetch_datalink_product(
    cache: Cache,
    settings: Config,
    retrieval_type: str,
    source_id: int,
    required: Sequence[str] = (),
) -> tuple[Table, CachedFile]:
    """Produit DataLink quelconque (EPOCH_ASTROMETRY, EPOCH_PARAMETERS_RVS_SINGLE, ...)."""
    fetch, origin = _fetch_datalink(settings, source_id, retrieval_type)
    cached = cache.get_or_fetch(
        SOURCE, f"datalink_{retrieval_type.lower()}", epoch_key(source_id), "bin", fetch, origin
    )
    table = parse_datalink_payload(cached.read_bytes())
    missing = [c for c in required if c not in table.colnames]
    if missing:
        raise MissingColumnError(
            f"Colonnes absentes de la réponse DataLink {retrieval_type} : {', '.join(missing)}"
        )
    return table, cached


def fetch_epoch_photometry(
    tap: TapClient | None, cache: Cache, settings: Config, schema: Schema, source_id: int
) -> tuple[Table, CachedFile]:
    """Photométrie par époque d'une seule source (requête source par source, règle 4).

    Accès `datalink` (cas de DR4 : produit EPOCH_PHOTOMETRY) ou `tap` (table configurée).
    La réponse brute de l'archive est mise en cache telle quelle.
    """
    access = settings.require_str("gaia.epoch_photometry.access")
    cols = _epoch_columns(settings)
    if access == "datalink":
        fetch, origin = _fetch_datalink(settings, source_id)
        cached = cache.get_or_fetch(
            SOURCE, "epoch_photometry_datalink", epoch_key(source_id), "bin", fetch, origin
        )
        table = parse_datalink_payload(cached.read_bytes())
        missing = [c for c in cols if c not in table.colnames]
        if missing:
            raise MissingColumnError(
                f"Colonnes absentes de la réponse DataLink : {', '.join(missing)}"
            )
        return table, cached
    if access != "tap":
        raise ConfigError(f"gaia.epoch_photometry.access inconnu : {access}")
    table_name = settings.require_str("gaia.epoch_photometry.table")
    id_col = settings.require_str("gaia.epoch_photometry.id_column")
    schema.require_columns(table_name, [id_col, *cols])
    query = (
        f"SELECT {', '.join([id_col, *cols])} FROM {table_name} WHERE {id_col} = {int(source_id)}"
    )

    def fetch_tap() -> bytes:
        if tap is None:
            raise RuntimeError("Client TAP requis")
        return tap.run_async(query, TAP_FORMAT)

    origin = {"url": tap.url if tap else None, "adql": query, "format": TAP_FORMAT}
    cached = cache.get_or_fetch(
        SOURCE, "epoch_photometry", epoch_key(source_id), "vot", fetch_tap, origin
    )
    return votable_to_table(cached.read_bytes()), cached


def _floats(values: object) -> npt.NDArray[np.float64]:
    """Tableau numpy brut (pas une colonne astropy), valeurs masquées → NaN."""
    arr = np.ma.array(values, dtype=np.float64, subok=False)
    return np.array(arr.filled(np.nan), dtype=np.float64)


def _bools(values: object) -> npt.NDArray[np.bool_]:
    """Booléens bruts ; une valeur masquée compte comme vraie (mesure rejetée par prudence)."""
    arr = np.ma.array(values, dtype=bool, subok=False)
    return np.array(arr.filled(True), dtype=bool)


def extract_series(table: Table, settings: Config, source_id: int, sha256: str) -> EpochSeries:
    """Extrait la série d'une bande (gaia.epoch_photometry.band) selon la disposition configurée."""
    layout = settings.require_str("gaia.epoch_photometry.layout")
    band = settings.require_str("gaia.epoch_photometry.band")
    tcol = settings.require_str("gaia.epoch_photometry.columns.time")
    mcol = settings.require_str("gaia.epoch_photometry.columns.mag")
    reject = settings.get("gaia.epoch_photometry.columns.reject")

    if layout == "wide":
        # Une ligne par passage, colonnes propres à la bande (DR4 : g_obs_time, g_mag) ;
        # une mesure rejetée vaut NaN.
        t = _floats(table[tcol])
        m = _floats(table[mcol])
        if reject:
            keep = ~_bools(table[reject])
            t, m = t[keep], m[keep]
    elif layout == "long":
        bcol = settings.require_str("gaia.epoch_photometry.columns.band")
        sel = np.array([str(b).strip().upper() == band.upper() for b in table[bcol]], dtype=bool)
        if reject:
            sel &= ~_bools(table[reject])
        t = _floats(table[tcol])[sel]
        m = _floats(table[mcol])[sel]
    else:
        if len(table) != 1:
            raise ValueError(f"Disposition arrays : 1 ligne attendue, {len(table)} reçues")
        t = _floats(table[tcol][0])
        m = _floats(table[mcol][0])
        if reject:
            rej = _bools(table[reject][0])
            t, m = t[~rej], m[~rej]

    ok = np.isfinite(t) & np.isfinite(m)
    order = np.argsort(t[ok])
    return EpochSeries(source_id, t[ok][order], m[ok][order], band, sha256)


def band_series(
    table: Table, time_col: str, mag_col: str
) -> tuple[npt.NDArray[np.float64], npt.NDArray[np.float64]]:
    """Série (temps Gaia, magnitude) d'une bande en disposition « wide », NaN retirés, triée."""
    if time_col not in table.colnames or mag_col not in table.colnames:
        raise MissingColumnError(f"Colonnes {time_col}/{mag_col} absentes de la réponse")
    t = _floats(table[time_col])
    m = _floats(table[mag_col])
    ok = np.isfinite(t) & np.isfinite(m)
    order = np.argsort(t[ok])
    return t[ok][order], m[ok][order]
