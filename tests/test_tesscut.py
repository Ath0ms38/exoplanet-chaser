"""Imagettes FFI (TESScut) : lecture, bord du capteur, ouverture, cache hors ligne."""

from __future__ import annotations

import io
import json
import zipfile
from pathlib import Path

import numpy as np
import pytest
from astropy.io import fits

from exohunter.ingest import tess
from exohunter.ingest.cache import OFFLINE_ENV, Cache
from tests.synth import wcs

RA, DEC = 150.0, 20.0


def _cutout_zip(n: int = 11, dead_cols: int = 0, centre: float = 5.0) -> bytes:
    """Archive TESScut simulée : n × n pixels, cible au pixel `centre`, colonnes mortes à droite."""
    rng = np.random.default_rng(1)
    t = 2000.0 + np.arange(200) * 0.02
    flux = 100.0 + rng.normal(0, 1, (len(t), n, n))
    flux[:, int(centre), int(centre)] += 1000.0
    if dead_cols:
        flux[:, :, n - dead_cols :] = 0.0  # hors de la zone scientifique : 0 partout
    quality = np.zeros(len(t), dtype=np.int32)
    quality[:5] = 128
    cols = fits.ColDefs(
        [
            fits.Column("TIME", "D", array=t),
            fits.Column("FLUX", f"{n * n}E", dim=f"({n},{n})", array=flux.astype(np.float32)),
            fits.Column(
                "FLUX_ERR", f"{n * n}E", dim=f"({n},{n})", array=np.ones_like(flux, np.float32)
            ),
            fits.Column("QUALITY", "J", array=quality),
        ]
    )
    pix = fits.BinTableHDU.from_columns(cols)
    pix.header["1CRV4P"] = 1000
    pix.header["2CRV4P"] = 500
    prim = fits.PrimaryHDU()
    prim.header["RA_OBJ"] = RA
    prim.header["DEC_OBJ"] = DEC
    ap = fits.ImageHDU(np.ones((n, n), np.int32), header=wcs(RA, DEC, crpix=centre).to_header())
    buf = io.BytesIO()
    fits.HDUList([prim, pix, ap]).writeto(buf)
    out = io.BytesIO()
    with zipfile.ZipFile(out, "w") as zf:
        zf.writestr("tess-s0016-1-1_cut.fits", buf.getvalue())
    return out.getvalue()


def _cached(tmp_path: Path, payload: bytes) -> object:
    return Cache(tmp_path).get_or_fetch("mast", "tesscut", "x", "zip", lambda: payload, {})


def test_read_cutout_masks_dead_pixels_and_builds_aperture(tmp_path: Path) -> None:
    pf = tess.read_cutout(_cached(tmp_path, _cutout_zip(dead_cols=2)), 16, 1.5)  # type: ignore[arg-type]
    assert pf is not None
    assert pf.sector == 16 and pf.flux.shape == (195, 11, 11)  # 5 cadences de qualité ≠ 0 retirées
    assert np.isnan(pf.flux[:, :, 9:]).all() and np.isfinite(pf.flux[:, :, :9]).all()
    assert pf.aperture.sum() == 9 and pf.aperture[5, 5]  # disque de 1,5 pixel : 3 × 3
    assert (pf.col0, pf.row0) == (1000, 500)
    # BTJD → BJD_TDB ; la première cadence gardée est la 6e (qualité ≠ 0 avant).
    assert pf.time[0] == pytest.approx(2457000.0 + 2000.1, abs=0.001)


def test_read_cutout_rejects_target_at_detector_edge(tmp_path: Path) -> None:
    # Cible à 1 pixel d'une colonne morte : secteur ignoré (cas réel du secteur 57 de TIC 388560514).
    assert tess.read_cutout(_cached(tmp_path, _cutout_zip(dead_cols=5)), 16) is None  # type: ignore[arg-type]


def test_cutout_client_reads_from_cache_offline(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    cache = Cache(tmp_path)
    key = f"{RA:.6f}_{DEC:+.6f}"
    sectors = {"results": [{"sector": "0016"}, {"sector": "0057"}]}
    cache.get_or_fetch(
        "mast", "tesscut_sectors", key, "json", lambda: json.dumps(sectors).encode(), {}
    )
    cache.get_or_fetch("mast", "tesscut", f"s0016_{key}_11px", "zip", lambda: _cutout_zip(), {})
    monkeypatch.setenv(OFFLINE_ENV, "1")
    client = tess.TessClient(cache, 0.0)
    assert client.cutout_sectors(RA, DEC) == [16, 57]
    pf = tess.read_cutout(client.cutout(RA, DEC, 16, 11), 16)
    assert pf is not None and pf.aperture[5, 5]
