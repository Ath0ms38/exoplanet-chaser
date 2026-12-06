from __future__ import annotations

import io
from pathlib import Path
from typing import Any

import numpy as np
import pytest
from astropy.io import fits
from astropy.table import Table

from exohunter import novelty, validate
from exohunter.ingest import tess
from exohunter.ingest.cache import Cache
from exohunter.report.site import write_site
from exohunter.vet_gaia.epochs import AstroEpochs
from tests.synth import T_START, lightcurve, seeded_db, thresholds

TGT = novelty.Target("EH-1", 42, 150.0, 20.0, 3.0)


def test_match_table_by_tic_position_and_period() -> None:
    toi = Table(
        {
            "TOI": ["101.01", "202.01"],
            "TIC ID": [42, 7],
            "RA": [10.0, 150.0 + 5 / 3600],
            "Dec": [10.0, 20.0],
            "Period (days)": [6.0, 11.0],
            "TFOPWG Disposition": ["PC", "FP"],
        }
    )
    hits = novelty.match_table(
        TGT,
        toi,
        "exofop_toi",
        ["TOI"],
        21.0,
        0.01,
        tic_cols=["TIC ID"],
        ra_cols=["RA"],
        dec_cols=["Dec"],
        period_cols=["Period (days)"],
        extra_cols=["TFOPWG Disposition"],
    )
    assert [h.match_id for h in hits] == ["101.01", "202.01"]
    assert hits[0].status == "period_match"  # same TIC, double period
    assert hits[1].status == "match" and hits[1].separation_arcsec == pytest.approx(
        5 * np.cos(np.radians(20)), rel=0.01
    )
    assert "TFOPWG Disposition=FP" in hits[1].detail
    none = novelty.match_table(TGT, toi[:0], "exofop_toi", ["TOI"], 21.0, 0.01)
    assert none[0].status == "no_match"


def test_summarise_precedence() -> None:
    H = novelty.Hit
    assert (
        novelty.summarise([H("exoplanet_eu", "x", 1, "match"), H("vsx", "v", 1, "match")])
        == "connu"
    )
    assert novelty.summarise([H("exofop_ctoi", "c", 1, "match")]) == "deja_signale"
    assert novelty.summarise([H("tess_eb", "e", 1, "period_match")]) == "variable_connue"
    assert (
        novelty.summarise([H("vsx", "HAT-P-25", 1, "period_match", "P=3.65 d; Type=EP")]) == "connu"
    )
    assert novelty.summarise([H("vsx", "X", 1, "match", "Type=ROT")]) == "variable_connue"
    assert novelty.summarise([H("vsx", None, None, "no_match")]) == "nouveau"
    assert novelty.summarise([H("vsx", None, None, "error")]) == "nouveau_incomplet"
    assert novelty.summarise([H("simbad", "HD 1", 1, "info")]) == "nouveau"
    assert novelty.summarise([H("simbad", None, None, "error")]) == "nouveau"  # informative only


def test_known_systems_skips_empty() -> None:
    t = Table({"source_id": [1, 2, 3], "known_system": ["", "HD 1", "  "]})
    assert novelty.known_systems(t) == {2: "HD 1"}


def _fits_lc() -> bytes:
    n = 50
    cols = [
        fits.Column("TIME", "D", array=np.linspace(1000, 1010, n)),
        fits.Column("PDCSAP_FLUX", "E", array=np.full(n, 200.0)),
        fits.Column("PDCSAP_FLUX_ERR", "E", array=np.full(n, 2.0)),
        fits.Column("QUALITY", "J", array=np.r_[np.zeros(n - 5), np.ones(5)].astype(int)),
    ]
    hdu = fits.BinTableHDU.from_columns(cols)
    hdu.header["TIMEDEL"] = 2.0 / 1440
    buf = io.BytesIO()
    fits.HDUList([fits.PrimaryHDU(), hdu]).writeto(buf)
    return buf.getvalue()


def test_tess_products_and_lightcurve(tmp_path: Path) -> None:
    table = Table(
        {
            "filename": ["a_lc.fits", "b_lc.fits", "c_tp.fits", "d_dvt.fits", "e_lc.fits"],
            "author": ["QLP", "SPOC", "SPOC", "SPOC", "ELEANOR"],
            "sector": [5, 5, 5, 5, 6],
            "uri": ["u1", "u2", "u3", "u4", "u5"],
        }
    )
    prods = tess.parse_products(table)
    assert len(prods) == 3  # dvt and unknown author ignored
    best = tess.best_per_sector(prods, "lc")
    assert [(p.author, p.sector) for p in best] == [("SPOC", 5)]
    cached = Cache(tmp_path).get_or_fetch("mast", "lc", "x", "fits", _fits_lc, {})
    lc = tess.read_lightcurve(cached, "SPOC", 5)
    assert len(lc.time) == 45  # QUALITY ≠ 0 rejected
    assert lc.time[0] == pytest.approx(1000 + 2457000.0)
    assert np.allclose(lc.flux, 1.0) and np.allclose(lc.flux_err, 0.01)


def test_site_renders_dossier_and_exports(tmp_path: Path) -> None:
    con: Any = seeded_db(tmp_path / "t.duckdb")
    con.execute(
        "INSERT INTO agent_texts VALUES ('EH-000001', 'orchestrator', "
        "'Radius: {{metric:M-EH-000001-transit_fit-Rp_rearth}}.', true, '', 'claude-opus-5-5', "
        "(SELECT max(run_id) FROM runs), now())"
    )
    con.execute(
        "INSERT INTO agent_texts VALUES ('EH-000001', 'skeptic', 'The radius is 9.', false, "
        "'number written outside a marker', 'claude-opus-5-5', (SELECT max(run_id) FROM runs), now())"
    )
    out = tmp_path / "site"
    (out).mkdir()
    (out / "plotly.min.js").write_text("// test")  # avoids writing 4 MB
    write_site(con, tmp_path, "c1", out)
    dossier = (out / "candidates/EH-000001.html").read_text()
    assert "robust candidate" in dossier
    assert "2.31" in dossier  # value rendered from the database
    assert "The radius is 9." not in dossier  # rejected text not displayed
    assert "EH-000001" in (out / "index.html").read_text()
    catalog = (out / "exports/catalog.csv").read_text()
    assert catalog.splitlines()[0].startswith("cand_id,gaia_dr4_id")
    assert "TO VERIFY" in (out / "exports/ctoi_draft_README.txt").read_text()
    assert (out / "exports/note_draft.md").read_text().startswith("# Draft")


def test_validation_helpers(tmp_path: Path) -> None:
    lc = lightcurve(trend=False, days=27.0)
    injected = validate.inject(lc, 3.0, T_START + 1.0, 0.1, 10.0)
    assert injected.flux.min() < 0.995 and np.allclose(
        np.median(injected.flux), np.median(lc.flux), atol=1e-3
    )
    rv = validate.rv_power([2, 15], 0.3, 1.0, 2.0, 0.5, 5, thresholds("vet_gaia"), seed=1)
    assert rv[0][1]["not_applicable"] == 1.0  # two epochs: out of range
    assert rv[1][1]["fail"] == 1.0  # stellar companion detected
    base: AstroEpochs = validate.synthetic_astrometry(np.random.default_rng(0), 200, 0.2)
    pw = validate.photocenter_power(
        base, 1.3, 0.2, [0.0], 2, thresholds("vet_gaia", photocenter_n_permutations=200 * 5), seed=2
    )
    assert pw[0][0] == 0.0 and 0.0 <= pw[0][1] <= 1.0
    out = tmp_path / "v.html"
    validate.render(out, "Test", ["intro"], [{"title": "t", "columns": ["a"], "rows": [[1]]}], "v0")
    assert "Test" in out.read_text()


def test_simbad_falls_back_to_mirror(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Outage of the first server as soon as add_votable_fields runs (real CDS case, 6 December 2026)."""
    import astroquery.simbad

    from exohunter.config import Config

    tried: list[str] = []

    class FakeSimbad:
        server = "simbad.cds.unistra.fr"

        def add_votable_fields(self, *fields: str) -> None:
            tried.append(self.server)
            if self.server == "simbad.cds.unistra.fr":
                raise RuntimeError("404 capabilities")

        def query_region(self, coord: object, radius: object) -> Table:
            return Table({"main_id": ["TYC 1"], "otype": ["*"]})

    monkeypatch.setattr(astroquery.simbad, "Simbad", FakeSimbad)
    settings = Config(
        {
            "mast": {"min_interval_s": 0.0},
            "novelty": {"simbad_servers": ["simbad.cds.unistra.fr", "simbad.idia.ac.za"]},
        },
        "test",
    )
    t = novelty.NoveltyClient(Cache(tmp_path), settings).simbad_cone(150.0, 20.0, 5.0)
    assert tried == ["simbad.cds.unistra.fr", "simbad.idia.ac.za"]
    assert list(t["main_id"]) == ["TYC 1"]
