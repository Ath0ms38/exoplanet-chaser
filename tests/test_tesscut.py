"""FFI cutouts (TESScut): reading, CCD edge, aperture, offline cache."""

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


def _cutout_zip(
    n: int = 11,
    dead_cols: int = 0,
    centre: float = 5.0,
    col0: int = 1000,
    row0: int = 500,
    border_noise: bool = False,
) -> bytes:
    """Simulated TESScut archive: n × n pixels, target at pixel `centre`, dead columns on the right.

    `border_noise`: the pixels outside the science area (CCD columns > 2092) contain a
    small non-zero noise, as in the real cutouts, instead of 0.
    """
    rng = np.random.default_rng(1)
    t = 2000.0 + np.arange(200) * 0.02
    flux = 100.0 + rng.normal(0, 1, (len(t), n, n))
    flux[:, int(centre), int(centre)] += 1000.0
    if dead_cols:
        flux[:, :, n - dead_cols :] = 0.0  # outside the science area: 0 everywhere
    if border_noise:
        off = col0 + np.arange(n) > 2092
        flux[:, :, off] = rng.normal(0, 0.3, (len(t), n, int(off.sum())))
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
    pix.header["1CRV4P"] = col0
    pix.header["2CRV4P"] = row0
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
    assert pf.sector == 16 and pf.flux.shape == (195, 11, 11)  # 5 frames with quality ≠ 0 removed
    assert np.isnan(pf.flux[:, :, 9:]).all() and np.isfinite(pf.flux[:, :, :9]).all()
    assert pf.aperture.sum() == 9 and pf.aperture[5, 5]  # disc of 1.5 pixels: 3 × 3
    assert (pf.col0, pf.row0) == (1000, 500)
    # BTJD → BJD_TDB; the first kept cadence is the 6th (quality ≠ 0 before it).
    assert pf.time[0] == pytest.approx(2457000.0 + 2000.1, abs=0.001)


def test_read_cutout_rejects_target_at_detector_edge(tmp_path: Path) -> None:
    # Target 1 pixel from a dead column: sector skipped (real case of sector 57 of TIC 388560514).
    assert tess.read_cutout(_cached(tmp_path, _cutout_zip(dead_cols=5)), 16) is None  # type: ignore[arg-type]


def test_read_cutout_rejects_off_detector_pixels_with_noise(tmp_path: Path) -> None:
    # Real case of sector 57 of TIC 388560514: first CCD column 2090, target at pixel 6;
    # the columns beyond 2092 contain a faint noise (not exactly 0).
    payload = _cutout_zip(n=13, centre=6.0, col0=2090, border_noise=True)
    assert tess.read_cutout(_cached(tmp_path, payload), 57) is None  # type: ignore[arg-type]


def test_read_cutout_masks_pixels_outside_science_area(tmp_path: Path) -> None:
    # Cutout that extends 2 columns past the science area, target far from the edge.
    payload = _cutout_zip(n=11, centre=4.0, col0=2084, border_noise=True)
    pf = tess.read_cutout(_cached(tmp_path, payload), 16)  # type: ignore[arg-type]
    assert pf is not None
    assert np.isnan(pf.flux[:, :, 9:]).all() and np.isfinite(pf.flux[:, :, :9]).all()
    assert not pf.aperture[:, 9:].any()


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
