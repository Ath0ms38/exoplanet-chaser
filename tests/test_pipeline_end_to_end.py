"""Étapes 1 à 11 hors ligne : TESS simulé en cache, Gaia et catalogues absents (→ non concluant)."""

from __future__ import annotations

import io
from pathlib import Path

import duckdb
import numpy as np
import pytest
from astropy.io import fits
from astropy.table import Table
from typer.testing import CliRunner

from exohunter.cli import app
from exohunter.ingest.cache import OFFLINE_ENV, Cache
from tests.conftest import git, votable_bytes
from tests.test_cli_end_to_end import SOURCES, _edit_yaml, _tic_for
from tests.test_cli_end_to_end import ready as ready

ZP = 2455197.5


def _tess_fits(seed: int) -> bytes:
    """Secteur simulé : transit de 1,8 % à la période et à l'époque Gaia de la source 101."""
    period = SOURCES[101][3]
    t0 = ZP + 1700.1
    rng = np.random.default_rng(seed)
    t = np.arange(2459000.0, 2459027.0, 2.0 / 1440)
    ph = ((t - t0 + 0.5 * period) % period) - 0.5 * period
    flux = 1 - 0.018 * (np.abs(ph) < 0.07) + rng.normal(0, 1e-3, len(t))
    cols = [
        fits.Column("TIME", "D", array=t - 2457000.0),
        fits.Column("PDCSAP_FLUX", "E", array=1000 * flux),
        fits.Column("PDCSAP_FLUX_ERR", "E", array=np.full(len(t), 1.0)),
        fits.Column("QUALITY", "J", array=np.zeros(len(t), dtype=int)),
    ]
    hdu = fits.BinTableHDU.from_columns(cols)
    hdu.header["TIMEDEL"] = 2.0 / 1440
    buf = io.BytesIO()
    fits.HDUList([fits.PrimaryHDU(), hdu]).writeto(buf)
    return buf.getvalue()


def test_full_pipeline_offline(ready: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    root = ready
    _edit_yaml(
        root / "configs/thresholds.yaml",
        {
            "characterize.mcmc_walkers": 16,
            "characterize.mcmc_steps": 300,
            "characterize.mcmc_burn": 150,
        },
    )
    _edit_yaml(root / "configs/default.yaml", {"tess.download_tpf": False})
    git(root, "commit", "-qam", "seuils de test")

    cache = Cache(root / "data/raw")
    prods = Table(
        {
            "uri": ["mast:TESS/x_lc.fits"],
            "filename": ["x_lc.fits"],
            "author": ["SPOC"],
            "sector": [60],
        }
    )
    cache.get_or_fetch("mast", "tess_products", "tic9001", "vot", lambda: votable_bytes(prods), {})
    cache.get_or_fetch("mast", "tess_files", "x_lc.fits", "fits", lambda: _tess_fits(0), {})

    monkeypatch.chdir(root)
    runner = CliRunner()
    monkeypatch.setenv(OFFLINE_ENV, "1")
    assert runner.invoke(app, ["ingest", "--campaign", "gaia_dr4_new_362"]).exit_code == 0
    monkeypatch.delenv(OFFLINE_ENV)
    from astroquery.mast import Catalogs

    monkeypatch.setattr(
        Catalogs,
        "query_region",
        lambda coord, radius, catalog: _tic_for(coord.ra.deg, coord.dec.deg),
    )
    monkeypatch.setattr(
        Catalogs, "query_criteria", lambda catalog, GAIA: _tic_for(*SOURCES[101][:2])[:0]
    )
    assert runner.invoke(app, ["crossmatch", "--campaign", "gaia_dr4_new_362"]).exit_code == 0

    monkeypatch.setenv(OFFLINE_ENV, "1")
    outputs = {}
    res = runner.invoke(app, ["fetch", "--campaign", "gaia_dr4_new_362"])
    assert res.exit_code == 0, res.output
    assert "fetch terminé" in res.output and "TIC 9001 : 1 courbe(s)" in res.output
    for cmd in ["tess", "detect", "vet-gaia", "vet-tess", "characterize", "novelty", "verdict"]:
        res = runner.invoke(app, [cmd, "--campaign", "gaia_dr4_new_362"])
        assert res.exit_code == 0, f"{cmd}\n{res.output}"
        outputs[cmd] = res.output
    res = runner.invoke(app, ["report", "site", "--campaign", "gaia_dr4_new_362"])
    assert res.exit_code == 0, res.output

    con = duckdb.connect(str(root / "data/results/exohunter.duckdb"), read_only=True)

    def metric(test: str, name: str) -> float | None:
        row = con.execute(
            "SELECT m.value FROM metrics_latest m JOIN candidates c ON c.cand_id = m.cand_id "
            "JOIN stars s ON s.star_id = c.star_id WHERE s.gaia_dr4_id = 101 AND m.test = ? AND m.name = ?",
            [test, name],
        ).fetchone()
        return None if row is None else row[0]

    assert metric("tess_data", "n_sectors") == 1
    assert metric("guided_search", "period") == pytest.approx(2.5, rel=1e-3)
    assert metric("guided_search", "snr") > 50
    assert metric("odd_even", "verdict") == 1.0  # pass
    assert metric("transit_fit", "rp") == pytest.approx(np.sqrt(0.018), rel=0.15)
    statuses = dict(
        con.execute(
            "SELECT s.gaia_dr4_id, v.final_status FROM verdicts_latest v "
            "JOIN candidates c ON c.cand_id = v.cand_id JOIN stars s ON s.star_id = c.star_id"
        ).fetchall()
    )
    # Sans score calibré, aucun candidat n'est « robuste » ; 102 et 103 n'ont pas de TIC unique.
    assert statuses[101] == "a_suivre"
    assert set(statuses) == {101, 102, 103}
    novelty = con.execute(
        "SELECT DISTINCT status FROM novelty_latest WHERE catalog = 'summary'"
    ).fetchall()
    assert novelty == [("nouveau_incomplet",)]  # catalogues injoignables hors ligne
    site = root / "site"
    assert (site / "index.html").exists()
    assert len(list((site / "candidates").glob("*.html"))) == 3


@pytest.mark.parametrize("period", [0.0, -1.0, float("nan"), None])
def test_input_ephemeris_rejects_missing_period(period: float | None) -> None:
    """Un TOI à transit unique a une période 0 sur ExoFOP : pas d'éphéméride (division par 0)."""
    from exohunter.pipeline import Cand, input_ephemeris

    c = Cand("EH-1", "S-1", 1, 10.0, 20.0, None, None, 12.0, period, 2459000.0, 1000.0, 0.1)
    assert input_ephemeris(c, "ppm") is None
    ok = Cand("EH-1", "S-1", 1, 10.0, 20.0, None, None, 12.0, 3.0, 2459000.0, 1000.0, 0.1)
    eph = input_ephemeris(ok, "ppm")
    assert eph is not None and eph.period == 3.0
