from __future__ import annotations

from pathlib import Path

import numpy as np
import pytest
from astropy.table import Table

from exohunter.config import Config, UnverifiedValueError
from exohunter.ingest import gaia
from exohunter.ingest.cache import Cache
from exohunter.ingest.gaia import MissingColumnError, Schema
from tests.conftest import schema_table, votable_bytes

SCHEMA = schema_table(
    {
        "gaiadr4.vari_planetary_transit": [("source_id", ""), ("period", "d"), ("group", "")],
        "gaiadr4.gaia_source": [("source_id", ""), ("ra", "deg")],
    }
)


def campaign(where: str | None, require_where: bool) -> Config:
    return Config(
        {
            "name": "c",
            "query": {
                "table": "gaiadr4.vari_planetary_transit",
                "id_column": "source_id",
                "where": where,
                "id_list": None,
                "require_where": require_where,
                "columns": {"period": "period", "t0": None, "depth": None, "duration": None},
            },
        },
        "c.yaml",
    )


def test_schema_require_columns_and_units() -> None:
    sch = Schema.from_table(SCHEMA, "x")
    sch.require_columns("GAIADR4.GAIA_SOURCE", ["SOURCE_ID", "ra"])
    with pytest.raises(MissingColumnError, match="dec"):
        sch.require_columns("gaiadr4.gaia_source", ["dec"])
    with pytest.raises(MissingColumnError, match="Table missing"):
        sch.require_table("gaiadr4.nope")
    sch.require_unit("gaiadr4.vari_planetary_transit", "period", ["d", "day"])
    with pytest.raises(MissingColumnError, match="Unexpected unit"):
        sch.require_unit("gaiadr4.gaia_source", "ra", ["d"])


def test_campaign_query_requires_where_when_flagged() -> None:
    sch = Schema.from_table(SCHEMA, "x")
    with pytest.raises(UnverifiedValueError):
        gaia.campaign_query(campaign(None, True), sch)
    q = gaia.campaign_query(campaign("group = 'new'", True), sch)
    assert q == (
        "SELECT source_id, period FROM gaiadr4.vari_planetary_transit "
        "WHERE (group = 'new') ORDER BY source_id"
    )
    assert "WHERE" not in gaia.campaign_query(campaign(None, False), sch)
    q = gaia.campaign_query(campaign("group = 'new'", True), sch, [3, 1])
    assert q.endswith("WHERE (group = 'new') AND source_id IN (3, 1) ORDER BY source_id")
    q = gaia.campaign_query(campaign(None, True), sch, [5])
    assert "WHERE source_id IN (5)" in q


def test_schema_markdown(tmp_path: Path) -> None:
    cache = Cache(tmp_path / "raw")
    cached = cache.get_or_fetch(
        "gaia", "tap_schema", gaia.schema_key("gaiadr4"), "vot", lambda: votable_bytes(SCHEMA), {}
    )
    sch, cached2 = gaia.fetch_schema(None, cache, "gaiadr4")
    out = tmp_path / "docs" / "s.md"
    gaia.write_schema_markdown(sch, cached2, out)
    text = out.read_text()
    assert cached.sha256 in text
    assert "## gaiadr4.vari_planetary_transit" in text
    assert "| `period` | double | d |" in text


def epoch_settings(layout: str, reject: str | None = None) -> Config:
    return Config(
        {
            "gaia": {
                "epoch_photometry": {
                    "layout": layout,
                    "band": "G",
                    "columns": {"time": "t", "mag": "m", "band": "b", "reject": reject},
                }
            }
        },
        "d.yaml",
    )


def test_extract_series_long_layout() -> None:
    table = Table(
        {
            "t": [3.0, 1.0, 2.0, 4.0],
            "m": [12.0, 12.1, 12.2, np.nan],
            "b": ["G", "G", "BP", "G"],
            "rej": [False, False, False, False],
        }
    )
    s = gaia.extract_series(table, epoch_settings("long", "rej"), 7, "sha")
    assert list(s.t_gaia) == [1.0, 3.0]  # sorted, G band only, NaN removed
    assert list(s.mag) == [12.1, 12.0]


def test_extract_series_arrays_layout() -> None:
    table = Table(
        rows=[([1.0, 2.0, 3.0], [12.0, 12.1, 12.2], [False, True, False])], names=["t", "m", "rej"]
    )
    s = gaia.extract_series(table, epoch_settings("arrays", "rej"), 7, "sha")
    assert list(s.t_gaia) == [1.0, 3.0]


def test_extract_series_requires_layout() -> None:
    with pytest.raises(UnverifiedValueError):
        gaia.extract_series(
            Table(), Config({"gaia": {"epoch_photometry": {"layout": None}}}, "d"), 1, "s"
        )


def test_extract_series_wide_layout_drops_nan() -> None:
    table = Table({"g_obs_time": [2.0, 1.0, 3.0], "g_mag": [12.0, 12.1, np.nan]})
    cfg = Config(
        {
            "gaia": {
                "epoch_photometry": {
                    "layout": "wide",
                    "band": "G",
                    "columns": {"time": "g_obs_time", "mag": "g_mag", "reject": None},
                }
            }
        },
        "d",
    )
    s = gaia.extract_series(table, cfg, 1, "sha")
    assert list(s.t_gaia) == [1.0, 2.0]


def test_parse_datalink_payload_zip_and_plain() -> None:
    import io
    import zipfile

    payload = votable_bytes(Table({"g_obs_time": [1.0], "g_mag": [12.0]}))
    assert len(gaia.parse_datalink_payload(payload)) == 1
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as zf:
        zf.writestr("a.xml", payload)
    assert gaia.parse_datalink_payload(buf.getvalue()).colnames == ["g_obs_time", "g_mag"]
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as zf:
        zf.writestr("a.xml", payload)
        zf.writestr("b.xml", payload)
    with pytest.raises(ValueError):
        gaia.parse_datalink_payload(buf.getvalue())


def test_votable_columns_lowercased() -> None:
    from exohunter.ingest.tap import votable_to_table

    t = votable_to_table(votable_bytes(Table({"SOURCE_ID": [1], "Ra": [2.0]})))
    assert t.colnames == ["source_id", "ra"]
