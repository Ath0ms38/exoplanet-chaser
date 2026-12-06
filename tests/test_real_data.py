"""Tests sur de vraies données (tests/fixtures/real, provenance dans provenance.json).

HAT-P-25 b (planète confirmée, P = 3,65281 j), TOI-5330 (candidat ExoFOP) et la source
Gaia DR4 87821330900896256 (variable par rotation dans VSX, aucun transit dans TESS).
Les valeurs attendues sont celles observées lors de l'essai réel des 5 et 6 décembre 2026.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pytest

from exohunter.config import load_settings, load_thresholds
from exohunter.detect import search
from exohunter.ingest import gaia
from exohunter.ingest.tess import LightCurve
from exohunter.pipeline import Eph, prepare, reconcile
from exohunter.timescales import gaia_to_bjd_tdb
from exohunter.vet_gaia import epochs as gep
from exohunter.vet_gaia import tests as gt
from exohunter.vet_tess import photometric
from exohunter.vetting import TestResult, Thresholds
from tests.conftest import ROOT

FIX = Path(__file__).parent / "fixtures" / "real"
SETTINGS = load_settings(ROOT)
TH = load_thresholds(ROOT)
ZP = SETTINGS.require_float("gaia.time_zero_point_jd")
HATP25 = (3.65278, 2458793.1393, 0.115)  # éphéméride TESS (ajustement du pipeline)


def _lightcurves(name: str) -> list[LightCurve]:
    d = np.load(FIX / f"{name}_tess.npz")
    out = []
    for s in np.unique(d["sector"]):
        m = d["sector"] == s
        out.append(
            LightCurve(
                "fixture",
                int(s),
                d["time"][m],
                d["flux"][m].astype(float),
                d["flux_err"][m].astype(float),
                10.0 / 1440.0,
                f"{name}-{s}",
            )
        )
    return out


def _gaia(product: str) -> object:
    return gaia.parse_datalink_payload((FIX / f"hatp25_gaia_epoch_{product}.vot").read_bytes())


def test_real_datalink_formats() -> None:
    """Colonnes réelles des produits DataLink DR4 (DATA_STRUCTURE=DATAMODEL_STANDARD)."""
    ph = _gaia("photometry")
    counts = {
        b: len(gaia.band_series(ph, c["time"], c["mag"])[0])  # type: ignore[arg-type]
        for b, c in SETTINGS.require("gaia.epoch_photometry.bands").items()
    }
    assert counts == {"G": 79, "BP": 76, "RP": 74}
    astro = gep.astrometry_epochs(_gaia("astrometry"), SETTINGS, ZP)  # type: ignore[arg-type]
    assert len(astro.w) == 78
    assert astro.t_bjd.min() > 2456800 and astro.t_bjd.max() < 2458900  # mission 2014–2020
    assert float(np.median(astro.w_err)) < 0.1  # mas
    rv = gep.rv_epochs(_gaia("rv"), SETTINGS, ZP)  # type: ignore[arg-type]
    assert (len(rv.rv), rv.n_total) == (49, 49)


def test_real_gaia_tests_hatp25() -> None:
    th = Thresholds(TH, "vet_gaia")
    p, t0, dur = HATP25
    rv = gt.rv_fold(gep.rv_epochs(_gaia("rv"), SETTINGS, ZP), p, t0, 1.0, th)  # type: ignore[arg-type]
    assert rv.verdict == "pass"  # compagnon stellaire exclu
    m95 = next(v.value for v in rv.values if v.name == "M_companion_95")
    assert m95 is not None and m95 < 0.01  # Msun ; HAT-P-25 b ≈ 0,0005 Msun
    astro = gep.astrometry_epochs(_gaia("astrometry"), SETTINGS, ZP)  # type: ignore[arg-type]
    assert gt.photocenter_fold(astro, p, t0, dur, th).verdict == "not_applicable"  # 2 époques
    ph = _gaia("photometry")
    bands = {}
    for b, c in SETTINGS.require("gaia.epoch_photometry.bands").items():
        t, m = gaia.band_series(ph, c["time"], c["mag"])  # type: ignore[arg-type]
        bands[b] = (gaia_to_bjd_tdb(t, ZP), m)
    chrom = gt.chromatic(bands, p, t0, dur, th)
    assert chrom.verdict == "pass"
    depth_g = next(v.value for v in chrom.values if v.name == "depth_G")
    assert depth_g == pytest.approx(0.0143, abs=0.002)


def test_real_gaia_alias_resolved_by_tess() -> None:
    """HAT-P-25 : période Gaia DR4 0,65926 j (alias), vraie période 3,65281 j."""
    thd = Thresholds(TH, "detect")
    prep = prepare(_lightcurves("hatp25"), None, thd)
    dets = search.guided_search(
        prep.time,
        prep.flux,
        prep.flux_err,
        0.65926,
        0.0292,
        [float(k) for k in thd.raw("alias_factors")],
        thd.f("alias_window_frac"),
    )
    guided = search.best(dets)
    assert guided is not None and guided.snr > thd.f("min_snr")  # faux succès à un alias
    full = search.tls_search(prep.time, prep.flux, prep.flux_err, 40.0)
    results = [TestResult("guided_search", "detect", [], "pass")]
    eph = reconcile(
        results, Eph(guided.period, guided.t0, guided.duration, guided.depth, "tess"), full, thd
    )
    assert eph is not None and eph.source == "tess_full"
    assert eph.period == pytest.approx(3.65281, rel=5e-4)
    assert results[0].verdict == "inconclusive"


def test_real_odd_even_within_sectors_toi5330() -> None:
    thd, th = Thresholds(TH, "detect"), Thresholds(TH, "vet_tess")
    eph = Eph(4.630417652570208, 2458796.3155212807, 0.17166, 0.0097, "tess")
    prep = prepare(_lightcurves("toi5330"), eph, thd)
    res = photometric.odd_even(
        prep.time, prep.flux, eph.period, eph.t0, eph.duration, th, prep.sector
    )
    values = {v.name: v.value for v in res.values}
    assert res.verdict == "pass"
    assert values["n_sectors"] == 8
    assert values["sigma"] is not None and values["sigma"] < 1.5


def test_real_rotator_has_no_transit_at_gaia_period() -> None:
    thd = Thresholds(TH, "detect")
    prep = prepare(_lightcurves("rotator_eh3"), None, thd)
    dets = search.guided_search(
        prep.time,
        prep.flux,
        prep.flux_err,
        1.45917,
        0.0665,
        [float(k) for k in thd.raw("alias_factors")],
        thd.f("alias_window_frac"),
    )
    best = search.best(dets)
    assert best is not None and best.snr < thd.f("min_snr")
