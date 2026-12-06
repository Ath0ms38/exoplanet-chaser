"""Full phase 0 run, offline, on synthetic cached data."""

from __future__ import annotations

import io
import math
import zipfile
from pathlib import Path

import numpy as np
import pytest
import yaml
from astropy.table import Table
from typer.testing import CliRunner

from exohunter import pipeline
from exohunter.cli import app
from exohunter.config import Config
from exohunter.ingest import gaia
from exohunter.ingest.cache import OFFLINE_ENV, Cache
from tests.conftest import git, schema_table, votable_bytes

ZP = 2455197.5
SOURCES = {  # source_id: (ra, dec, G, period)
    101: (150.0, 20.0, 11.0, 2.5),
    102: (200.0, -30.0, 12.0, 4.1),
    103: (250.0, 45.0, 13.0, 1.7),
}


def _edit_yaml(path: Path, edits: dict[str, object]) -> None:
    data = yaml.safe_load(path.read_text())
    for dotted, value in edits.items():
        node = data
        *parents, last = dotted.split(".")
        for p in parents:
            node = node[p]
        node[last] = value
    path.write_text(yaml.safe_dump(data, allow_unicode=True, sort_keys=False))


def _lightcurve(period: float, seed: int) -> tuple[np.ndarray, np.ndarray]:
    rng = np.random.default_rng(seed)
    t = np.sort(rng.uniform(1660.0, 3670.0, 220))  # days since ZP
    phase = ((t - 1700.1 + 0.5 * period) % period) - 0.5 * period
    mag = 12.0 + 0.02 * (np.abs(phase) < 0.07) + rng.normal(0, 0.001, len(t))
    return t, mag


def _zip(payload: bytes) -> bytes:
    """Simulated DataLink response: zip archive containing a VOTable (ESA archive format)."""
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as zf:
        zf.writestr("EPOCH_PHOTOMETRY-Gaia DR4 1.xml", payload)
    return buf.getvalue()


@pytest.fixture
def ready(project: Path) -> Path:
    """Project configured as for DR4 (DataLink, wide layout), cache pre-filled."""
    root = project
    camp_path = root / "configs/campaigns/gaia_dr4_new_362.yaml"
    (root / "configs/campaigns/ids.csv").write_text(
        "source_id\n" + "\n".join(map(str, sorted(SOURCES))) + "\n"
    )
    _edit_yaml(
        camp_path,
        {"query.id_list": "configs/campaigns/ids.csv", "expected_count": 3},
    )
    _edit_yaml(
        root / "configs/default.yaml",
        {"gaia.min_interval_s": 0.0, "mast.min_interval_s": 0.0},
    )
    git(root, "add", ".")
    git(root, "commit", "-qm", "configure")

    settings = Config.load(root / "configs/default.yaml")
    campaign = Config.load(camp_path)
    cache = Cache(root / "data/raw")
    sch_table = schema_table(
        {
            "gaiadr4.vari_planetary_transit": [
                ("source_id", ""),
                ("transit_period", "d"),
                ("transit_reference_time", "d"),
                ("transit_depth", "mmag"),
                ("transit_duration", "d"),
            ],
            "gaiadr4.gaia_source": [
                (c, "")
                for c in dict.fromkeys(
                    [
                        *settings.require("gaia.source_columns"),
                        *settings.require("gaia.static_columns"),
                        *settings.require("gaia.neighbour_columns"),
                    ]
                )
            ],
            "gaiadr4.nss_two_body_orbit": [(c, "") for c in settings.require("gaia.nss_columns")],
            "gaiadr4.ap_xp": [(c, "") for c in settings.require("gaia.ap_columns")],
            "gaiadr4.gaia_exoplanet_candidates": [("source_id", ""), ("known_system", "")],
            "gaiadr4.dr3_neighbourhood": [
                ("source_id", ""),
                ("dr3_source_id", ""),
                ("probable_match", ""),
            ],
        }
    )
    cache.get_or_fetch(
        "gaia",
        "tap_schema",
        gaia.schema_key("gaiadr4"),
        "vot",
        lambda: votable_bytes(sch_table),
        {},
    )
    sch = gaia.Schema.from_table(sch_table, "x")

    ids = sorted(SOURCES)
    cand = Table(
        {
            "source_id": ids,
            "transit_period": [SOURCES[i][3] for i in ids],
            "transit_reference_time": [1700.1] * 3,
            "transit_depth": [20.0] * 3,
            "transit_duration": [0.14] * 3,
        }
    )
    q = gaia.campaign_query(campaign, sch, gaia.campaign_ids(campaign, root))
    cache.get_or_fetch(
        "gaia",
        "campaign_gaia_dr4_new_362",
        gaia.query_key(q),
        "vot",
        lambda: votable_bytes(cand),
        {},
    )

    src = Table(
        {
            "source_id": ids,
            "ra": [SOURCES[i][0] for i in ids],
            "dec": [SOURCES[i][1] for i in ids],
            "pmra": [0.0] * 3,
            "pmdec": [0.0] * 3,
            "parallax": [5.0] * 3,
            "phot_g_mean_mag": [SOURCES[i][2] for i in ids],
        }
    )
    cols = settings.require("gaia.source_columns")
    sq = (
        f"SELECT {', '.join(cols)} FROM gaiadr4.gaia_source "
        f"WHERE source_id IN ({', '.join(map(str, ids))}) ORDER BY source_id"
    )
    cache.get_or_fetch(
        "gaia", "gaia_source", gaia.query_key(sq), "vot", lambda: votable_bytes(src), {}
    )

    # Identifier route: 101 and 102 have a DR2 identifier, 103 does not.
    dq = pipeline.dr2_query("gaiadr4.dr3_neighbourhood", "gaiadr3.dr2_neighbourhood", ids)
    dmap = Table(
        {"source_id": [101, 102], "probable_match": [True, True], "dr2_source_id": [5101, 5102]}
    )
    cache.get_or_fetch(
        "gaia", "dr4_to_dr2", gaia.query_key(dq), "vot", lambda: votable_bytes(dmap), {}
    )

    for n, sid in enumerate(ids):
        t, m = _lightcurve(SOURCES[sid][3], seed=n)
        m[::17] = np.nan  # rejected measurements: NaN, as in DR4
        ep = Table({"source_id": [sid] * len(t), "g_obs_time": t, "g_mag": m})
        payload = _zip(votable_bytes(ep))
        cache.get_or_fetch(
            "gaia",
            "epoch_photometry_datalink",
            gaia.epoch_key(sid),
            "bin",
            lambda payload=payload: payload,
            {},
        )
    return root


def _tic_for(ra: float, dec: float) -> Table:
    """101: one match; 102: two (ambiguous); 103: none."""

    def row(tid: int, dra: float, g: float) -> tuple[object, ...]:
        return (
            tid,
            ra + dra / 3600 / math.cos(math.radians(dec)),
            dec,
            0.0,
            0.0,
            g - 0.3,
            g,
            "1",
            "",
            "",
            "STAR",
        )

    names = [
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
    sid = next(
        k for k, v in SOURCES.items() if v[0] == pytest.approx(ra) and v[1] == pytest.approx(dec)
    )
    g = SOURCES[sid][2]
    rows = {101: [row(9001, 0.3, g)], 102: [row(9002, 0.2, g), row(9003, 1.5, g + 0.5)], 103: []}[
        sid
    ]
    if not rows:
        return Table(
            names=names, dtype=[int, float, float, float, float, float, float, str, str, str, str]
        )
    return Table(rows=rows, names=names)


def test_phase0_offline(ready: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(ready)
    runner = CliRunner()

    monkeypatch.setenv(OFFLINE_ENV, "1")
    res = runner.invoke(app, ["ingest", "--campaign", "gaia_dr4_new_362", "--limit", "10"])
    assert res.exit_code == 0, res.output
    assert "3 new candidate(s)" in res.output
    res = runner.invoke(app, ["ingest", "--campaign", "gaia_dr4_new_362"])
    assert res.exit_code == 0, res.output
    assert "0 new candidate(s)" in res.output  # idempotent

    # Crossmatch: the TIC is simulated; no network access (sockets blocked by pytest-socket).
    monkeypatch.delenv(OFFLINE_ENV)
    from astroquery.mast import Catalogs

    monkeypatch.setattr(
        Catalogs,
        "query_region",
        lambda coord, radius, catalog: _tic_for(coord.ra.deg, coord.dec.deg),
    )

    def by_dr2(catalog: str, GAIA: list[str]) -> Table:
        # The TIC only knows the DR2 identifier of 101: 102 falls back to the position route.
        t = _tic_for(SOURCES[101][0], SOURCES[101][1])
        t["GAIA"] = ["5101"]
        return t if "5101" in GAIA else t[:0]

    monkeypatch.setattr(Catalogs, "query_criteria", by_dr2)
    res = runner.invoke(app, ["crossmatch", "--campaign", "gaia_dr4_new_362"])
    assert res.exit_code == 0, res.output
    assert "2/3 stars linked to DR2" in res.output
    assert "ambiguous (position) 1, missing (position) 1, unique (id) 1" in res.output

    monkeypatch.setenv(OFFLINE_ENV, "1")
    res = runner.invoke(app, ["report", "crossmatch", "--campaign", "gaia_dr4_new_362"])
    assert res.exit_code == 0, res.output
    html = (ready / "reports/crossmatch_gaia_dr4_new_362.html").read_text()
    assert "criterion met" in html and "9003" in html

    res = runner.invoke(app, ["gaia-period", "--campaign", "gaia_dr4_new_362", "--n", "3"])
    assert res.exit_code == 0, res.output
    assert "3/3 periods recovered" in res.output


def test_dirty_tree_refused(ready: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(ready)
    monkeypatch.setenv(OFFLINE_ENV, "1")
    (ready / "configs/thresholds.yaml").write_text(
        "version: 0\nfrozen: false\nphase0: {period_rel_tol: 0.5}\n"
    )
    res = CliRunner().invoke(app, ["ingest", "--campaign", "gaia_dr4_new_362"])
    assert res.exit_code == 2
    assert "uncommitted changes" in res.output


def test_missing_362_list_stops_with_clear_message(
    project: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Without the list from the paper, the P1 campaign stops instead of guessing the selection."""
    sch_table = schema_table(
        {
            "gaiadr4.vari_planetary_transit": [
                ("source_id", ""),
                ("transit_period", "d"),
                ("transit_reference_time", "d"),
                ("transit_depth", "mmag"),
                ("transit_duration", "d"),
            ]
        }
    )
    Cache(project / "data/raw").get_or_fetch(
        "gaia",
        "tap_schema",
        gaia.schema_key("gaiadr4"),
        "vot",
        lambda: votable_bytes(sch_table),
        {},
    )
    # The repository configuration now points to the reconstructed list: remove it here.
    camp = project / "configs/campaigns/gaia_dr4_new_362.yaml"
    camp.write_text(
        camp.read_text().replace("id_list: data/reference/gaia_dr4_new_362.csv", "id_list: null")
    )
    monkeypatch.chdir(project)
    monkeypatch.setenv(OFFLINE_ENV, "1")
    res = CliRunner().invoke(app, ["ingest", "--campaign", "gaia_dr4_new_362", "--allow-dirty"])
    assert res.exit_code == 2
    assert "query.id_list" in res.output and "TO VERIFY" in res.output
