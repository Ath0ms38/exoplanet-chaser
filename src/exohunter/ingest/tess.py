"""TESS data (module 1): SPOC 2-min, TESS-SPOC and QLP light curves, pixel files.

The products are searched on MAST and then downloaded once into the cache (raw
bytes). Dates are converted from BTJD to BJD_TDB (rule 9).

Stars observed only in the full-frame images (FFI) have no SPOC pixel file:
a cutout is then made from the FFIs by MAST's TESScut service
(`TessClient.cutout`, `read_cutout`), in the same format as the pixel files.
"""

from __future__ import annotations

import io
import json
import zipfile
from collections.abc import Sequence
from dataclasses import dataclass
from typing import Any

import httpx
import numpy as np
import numpy.typing as npt
from astropy.io import fits
from astropy.table import Table
from astropy.wcs import WCS

from exohunter.ingest.cache import Cache, CachedFile
from exohunter.ingest.tap import USER_AGENT, Throttle
from exohunter.timescales import btjd_to_bjd_tdb

MAST_DOWNLOAD = "https://mast.stsci.edu/api/v0.1/Download/file"
TESSCUT = "https://mast.stsci.edu/tesscut/api/v0.1"
# Science area of a TESS CCD (SPOC numbering, starting at 1): columns 45 to 2092,
# rows 1 to 2048. Beyond that: pre- and post-scan columns, with no sky light.
SCIENCE_COL_MIN, SCIENCE_COL_MAX = 45, 2092
SCIENCE_ROW_MIN, SCIENCE_ROW_MAX = 1, 2048
AUTHOR_PRIORITY = {"SPOC": 0, "TESS-SPOC": 1, "QLP": 2}
FloatArray = npt.NDArray[np.float64]


@dataclass(frozen=True)
class Product:
    author: str
    sector: int
    kind: str  # "lc" or "tpf"
    filename: str
    uri: str


@dataclass(frozen=True)
class LightCurve:
    author: str
    sector: int
    time: FloatArray  # BJD_TDB
    flux: FloatArray  # normalised (median = 1)
    flux_err: FloatArray
    exptime_d: float
    sha256: str


@dataclass(frozen=True)
class PixelFile:
    sector: int
    time: FloatArray  # BJD_TDB
    flux: FloatArray  # (n, ny, nx)
    flux_err: FloatArray
    aperture: npt.NDArray[np.bool_]  # (ny, nx)
    wcs: WCS
    sha256: str
    col0: int = 0  # CCD column of pixel (0, 0) of the cutout (header 1CRV4P)
    row0: int = 0  # CCD row (2CRV4P)


def _serialise(table: Table) -> bytes:
    keep = [
        c for c in table.colnames if table[c].dtype.kind in "biufUS" or table[c].dtype.kind == "O"
    ]
    out = Table()
    for c in keep:
        col = table[c]
        out[c] = [str(v) for v in col] if col.dtype.kind == "O" else col
    buf = io.BytesIO()
    out.write(buf, format="votable")
    return buf.getvalue()


class TessClient:
    def __init__(self, cache: Cache, min_interval_s: float = 0.5) -> None:
        self.cache = cache
        self.throttle = Throttle(min_interval_s)

    def products(self, tic_id: int) -> tuple[list[Product], CachedFile]:
        """List of TESS products (light curves and pixels) for a TIC target, cached."""

        def fetch() -> bytes:
            from astroquery.mast import Observations

            self.throttle.wait()
            obs = Observations.query_criteria(
                target_name=str(int(tic_id)),
                dataproduct_type="timeseries",
                provenance_name=list(AUTHOR_PRIORITY),
            )
            if len(obs) == 0:
                return _serialise(Table(names=["obs_id"], dtype=[str]))
            self.throttle.wait()
            prods = Observations.get_product_list(obs)
            cols = ["obs_id", "dataURI", "productFilename", "productSubGroupDescription"]
            prods = prods[[c for c in cols if c in prods.colnames]]
            joined = []
            prov = {
                str(o["obs_id"]): (str(o["provenance_name"]), int(o["sequence_number"]))
                for o in obs
            }
            for p in prods:
                author, sector = prov.get(str(p["obs_id"]), ("", -1))
                joined.append((str(p["dataURI"]), str(p["productFilename"]), author, sector))
            return _serialise(
                Table(rows=joined, names=["uri", "filename", "author", "sector"])
                if joined
                else Table(names=["uri"], dtype=[str])
            )

        origin = {
            "service": "MAST Observations",
            "tic": int(tic_id),
            "authors": list(AUTHOR_PRIORITY),
        }
        cached = self.cache.get_or_fetch(
            "mast", "tess_products", f"tic{int(tic_id)}", "vot", fetch, origin
        )
        table = Table.read(io.BytesIO(cached.read_bytes()), format="votable")
        return parse_products(table), cached

    def download(self, product: Product) -> CachedFile:
        def fetch() -> bytes:
            self.throttle.wait()
            resp = httpx.get(
                MAST_DOWNLOAD,
                params={"uri": product.uri},
                headers={"User-Agent": USER_AGENT},
                timeout=300,
                follow_redirects=True,
            )
            resp.raise_for_status()
            return resp.content

        return self.cache.get_or_fetch(
            "mast", "tess_files", product.filename, "fits", fetch, {"uri": product.uri}
        )

    def _get(self, url: str, params: dict[str, str]) -> bytes:
        self.throttle.wait()
        resp = httpx.get(
            url,
            params=params,
            headers={"User-Agent": USER_AGENT},
            timeout=600,
            follow_redirects=True,  # the cutout is served from an S3 bucket (303 redirect)
        )
        resp.raise_for_status()
        return resp.content

    def cutout_sectors(self, ra: float, dec: float) -> list[int]:
        """Sectors whose FFIs cover the position (TESScut service), cached."""
        params = {"ra": f"{ra:.6f}", "dec": f"{dec:.6f}", "radius": "0m"}
        cached = self.cache.get_or_fetch(
            "mast",
            "tesscut_sectors",
            f"{ra:.6f}_{dec:+.6f}",
            "json",
            lambda: self._get(f"{TESSCUT}/sector", params),
            {"service": "TESScut", "url": f"{TESSCUT}/sector", "params": params},
        )
        return sorted({int(r["sector"]) for r in json.loads(cached.read_bytes())["results"]})

    def cutout(self, ra: float, dec: float, sector: int, size_px: int) -> CachedFile:
        """FFI cutout of size_px × size_px pixels centred on (ra, dec), zip archive cached."""
        params = {
            "ra": f"{ra:.6f}",
            "dec": f"{dec:.6f}",
            "y": str(size_px),
            "x": str(size_px),
            "sector": str(sector),
        }
        return self.cache.get_or_fetch(
            "mast",
            "tesscut",
            f"s{sector:04d}_{ra:.6f}_{dec:+.6f}_{size_px}px",
            "zip",
            lambda: self._get(f"{TESSCUT}/astrocut", params),
            {"service": "TESScut", "url": f"{TESSCUT}/astrocut", "params": params},
        )


def parse_products(table: Table) -> list[Product]:
    out: list[Product] = []
    if "filename" not in table.colnames:
        return out
    for row in table:
        name = str(row["filename"])
        author = str(row["author"])
        if author not in AUTHOR_PRIORITY:
            continue
        if name.endswith("lc.fits"):
            kind = "lc"
        elif name.endswith("tp.fits"):
            kind = "tpf"
        else:
            continue
        out.append(Product(author, int(row["sector"]), kind, name, str(row["uri"])))
    return out


def best_per_sector(products: Sequence[Product], kind: str) -> list[Product]:
    """One product per sector, following the priority SPOC > TESS-SPOC > QLP."""
    best: dict[int, Product] = {}
    for p in products:
        if p.kind != kind:
            continue
        cur = best.get(p.sector)
        if cur is None or AUTHOR_PRIORITY[p.author] < AUTHOR_PRIORITY[cur.author]:
            best[p.sector] = p
    return [best[s] for s in sorted(best)]


def _col(data: Any, *names: str) -> FloatArray | None:
    cols = {c.upper(): c for c in data.columns.names}
    for n in names:
        if n in cols:
            return np.asarray(data[cols[n]], dtype=np.float64)
    return None


def read_lightcurve(cached: CachedFile, author: str, sector: int) -> LightCurve:
    with fits.open(io.BytesIO(cached.read_bytes()), memmap=False) as hdul:
        data = hdul[1].data
        hdr = hdul[1].header
        time = _col(data, "TIME")
        flux = _col(data, "PDCSAP_FLUX", "KSPSAP_FLUX", "SAP_FLUX")
        err = _col(data, "PDCSAP_FLUX_ERR", "KSPSAP_FLUX_ERR", "SAP_FLUX_ERR")
        quality = _col(data, "QUALITY")
        if time is None or flux is None:
            raise ValueError(f"{cached.path.name}: TIME/flux columns missing")
        if err is None:
            err = np.full_like(flux, np.nan)
        ok = np.isfinite(time) & np.isfinite(flux)
        if quality is not None:
            ok &= quality == 0
        timedel = float(hdr.get("TIMEDEL", np.nan))
    t, f, e = time[ok], flux[ok], err[ok]
    if len(t) == 0:
        raise ValueError(f"{cached.path.name}: no valid measurement")
    med = float(np.nanmedian(f))
    e = np.where(np.isfinite(e), e, np.nanstd(f))
    exptime = timedel if np.isfinite(timedel) else float(np.nanmedian(np.diff(t)))
    return LightCurve(author, sector, btjd_to_bjd_tdb(t), f / med, e / med, exptime, cached.sha256)


def read_pixelfile(cached: CachedFile, sector: int) -> PixelFile:
    with fits.open(io.BytesIO(cached.read_bytes()), memmap=False) as hdul:
        data = hdul[1].data
        time = np.asarray(data["TIME"], dtype=np.float64)
        flux = np.asarray(data["FLUX"], dtype=np.float64)
        err = np.asarray(data["FLUX_ERR"], dtype=np.float64)
        quality = np.asarray(data["QUALITY"])
        ap = np.asarray(hdul[2].data)
        wcs = WCS(hdul[2].header)
        col0 = int(hdul[1].header.get("1CRV4P", 0))
        row0 = int(hdul[1].header.get("2CRV4P", 0))
    ok = np.isfinite(time) & (quality == 0) & np.isfinite(flux).any(axis=(1, 2))
    aperture = (ap & 2) > 0  # bit 2: pixel of the SPOC optimal aperture
    return PixelFile(
        sector,
        btjd_to_bjd_tdb(time[ok]),
        flux[ok],
        err[ok],
        aperture,
        wcs,
        cached.sha256,
        col0,
        row0,
    )


def ffi_aperture(
    shape: tuple[int, int], x0: float, y0: float, valid: npt.NDArray[np.bool_], radius: float
) -> npt.NDArray[np.bool_]:
    """Circular aperture (pixel centres within `radius` pixels of the target).

    Approximation of the circular apertures of QLP and TESS-SPOC on the FFIs, whose
    exact pixels are not published with the light curve; used for TRICERATOPS.
    """
    yy, xx = np.mgrid[0 : shape[0], 0 : shape[1]]
    return np.asarray(((xx - x0) ** 2 + (yy - y0) ** 2 <= radius**2) & valid)


def read_cutout(
    cached: CachedFile, sector: int, aperture_radius_px: float = 1.5, min_edge_px: int = 2
) -> PixelFile | None:
    """TESScut cutout → PixelFile, or None if the target is too close to the CCD edge.

    A pixel is valid if it is within the CCD science area (from 1CRV4P and
    2CRV4P, the CCD column and row of pixel (0, 0)), finite and non-zero throughout the series.
    Edge pixels outside the area are not necessarily 0 (noise of a few tenths of an electron
    per second, sectors 57 and 77 of TIC 388560514): the geometry alone is authoritative. The
    invalid pixels are set to NaN; the target (cutout centre, RA_OBJ/DEC_OBJ) must be at least
    `min_edge_px` pixels from any invalid pixel.
    """
    with zipfile.ZipFile(io.BytesIO(cached.read_bytes())) as zf:
        names = [n for n in zf.namelist() if n.endswith(".fits")]
        if len(names) != 1:
            raise ValueError(f"unexpected TESScut archive: {zf.namelist()}")
        raw = zf.read(names[0])
    with fits.open(io.BytesIO(raw), memmap=False) as hdul:
        data = hdul[1].data
        time = np.asarray(data["TIME"], dtype=np.float64)
        flux = np.asarray(data["FLUX"], dtype=np.float64)
        err = np.asarray(data["FLUX_ERR"], dtype=np.float64)
        quality = np.asarray(data["QUALITY"])
        wcs = WCS(hdul[2].header)
        ra, dec = float(hdul[0].header["RA_OBJ"]), float(hdul[0].header["DEC_OBJ"])
        col0 = int(hdul[1].header.get("1CRV4P", 0))
        row0 = int(hdul[1].header.get("2CRV4P", 0))
    ok = np.isfinite(time) & (quality == 0) & np.isfinite(flux).any(axis=(1, 2))
    flux, err, time = flux[ok], err[ok], time[ok]
    if not len(time):
        return None
    ny, nx = flux.shape[1:]
    cols = col0 + np.arange(nx)
    rows = row0 + np.arange(ny)
    in_science = ((rows >= SCIENCE_ROW_MIN) & (rows <= SCIENCE_ROW_MAX))[:, None] & (
        (cols >= SCIENCE_COL_MIN) & (cols <= SCIENCE_COL_MAX)
    )[None, :]
    valid = np.asarray(in_science & np.any(flux != 0.0, axis=0) & np.isfinite(flux).all(axis=0))
    flux[:, ~valid] = np.nan
    err[:, ~valid] = np.nan
    x0, y0 = (float(v) for v in wcs.world_to_pixel_values(ra, dec))
    ix, iy = int(np.round(x0)), int(np.round(y0))
    m = min_edge_px
    if not (
        m <= ix < nx - m
        and m <= iy < ny - m
        and valid[iy - m : iy + m + 1, ix - m : ix + m + 1].all()
    ):
        return None
    return PixelFile(
        sector,
        btjd_to_bjd_tdb(time),
        flux,
        err,
        ffi_aperture(valid.shape, x0, y0, valid, aperture_radius_px),
        wcs,
        cached.sha256,
        col0,
        row0,
    )
