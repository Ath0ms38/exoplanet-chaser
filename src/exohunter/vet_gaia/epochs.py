"""Conversion des réponses DataLink (astrométrie, vitesses radiales) en séries numériques."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import numpy.typing as npt
from astropy.table import Table

from exohunter.config import Config
from exohunter.ingest.gaia import MissingColumnError
from exohunter.timescales import gaia_to_bjd_tdb

FloatArray = npt.NDArray[np.float64]
NS_PER_DAY = 86400e9
MAS_PER_DEG = 3.6e6


def _matrix(table: Table, col: str, width: int | None = None) -> FloatArray:
    """Colonne de tableaux (un par ligne) → matrice (n, k), valeurs masquées → NaN."""
    rows = []
    for v in table[col]:
        a = np.ma.array(v, dtype=np.float64, subok=False).filled(np.nan)
        rows.append(np.atleast_1d(np.asarray(a, dtype=np.float64)))
    if not rows:
        return np.zeros((0, width or 1))
    k = width or max(len(r) for r in rows)
    out = np.full((len(rows), k), np.nan)
    for i, r in enumerate(rows):
        out[i, : min(k, len(r))] = r[:k]
    return out


def _vector(table: Table, col: str) -> FloatArray:
    return np.asarray(
        np.ma.array(table[col], dtype=np.float64, subok=False).filled(np.nan), dtype=np.float64
    )


def _require(table: Table, cols: list[str], what: str) -> None:
    missing = [c for c in cols if c not in table.colnames]
    if missing:
        raise MissingColumnError(f"{what} : colonnes absentes ({', '.join(missing)})")


@dataclass(frozen=True)
class AstroEpochs:
    t_bjd: FloatArray
    w: FloatArray  # mas, le long du balayage
    w_err: FloatArray
    theta: FloatArray  # rad
    parallax_factor: FloatArray


def astrometry_epochs(table: Table, settings: Config, zero_point_jd: float) -> AstroEpochs:
    c = settings.require("gaia.epoch_astrometry.columns")
    cols = [
        c["time"],
        c["bary_corr"],
        c["pos_al"],
        c["pos_err_al"],
        c["scan_angle"],
        c["parallax_factor"],
        c["used"],
    ]
    _require(table, cols, "EPOCH_ASTROMETRY")
    t_ns = _matrix(table, c["time"])
    pos = _matrix(table, c["pos_al"])
    err = _matrix(table, c["pos_err_al"])
    ang = _matrix(table, c["scan_angle"])
    used = _matrix(table, c["used"]) > 0.5
    ok = used & np.isfinite(pos) & np.isfinite(err) & (err > 0) & np.isfinite(t_ns)
    n_ok = ok.sum(axis=1)
    keep = n_ok > 0
    wts = np.where(ok, 1.0 / np.where(ok, err, 1.0) ** 2, 0.0)
    sw = wts.sum(axis=1)
    with np.errstate(invalid="ignore", divide="ignore"):
        w = (np.where(ok, pos, 0.0) * wts).sum(axis=1) / sw
        w_err = 1.0 / np.sqrt(sw)
        t_mean = np.where(ok, t_ns, 0.0).sum(axis=1) / n_ok
        theta = np.radians(np.where(ok, ang, 0.0).sum(axis=1) / n_ok)
    bary = _vector(table, c["bary_corr"])
    t_gaia = (t_mean + np.nan_to_num(bary)) / NS_PER_DAY
    pf = _vector(table, c["parallax_factor"])
    if c.get("ra0") in table.colnames and c.get("dec0") in table.colnames:
        ra0, dec0 = _vector(table, c["ra0"]), _vector(table, c["dec0"])
        ref = int(np.argmax(keep)) if keep.any() else 0
        dra = (ra0 - ra0[ref]) * np.cos(np.radians(dec0[ref])) * MAS_PER_DEG
        ddec = (dec0 - dec0[ref]) * MAS_PER_DEG
        w = w + dra * np.sin(theta) + ddec * np.cos(theta)
    keep &= np.isfinite(w) & np.isfinite(t_gaia) & np.isfinite(pf)
    order = np.argsort(t_gaia[keep])
    return AstroEpochs(
        gaia_to_bjd_tdb(t_gaia[keep][order], zero_point_jd),
        w[keep][order],
        w_err[keep][order],
        theta[keep][order],
        pf[keep][order],
    )


@dataclass(frozen=True)
class RvEpochs:
    t_bjd: FloatArray
    rv: FloatArray  # km/s
    rv_err: FloatArray
    n_total: int


def rv_epochs(table: Table, settings: Config, zero_point_jd: float) -> RvEpochs:
    c = settings.require("gaia.epoch_rv.columns")
    _require(table, [c["time"], c["rv"], c["rv_err"], c["valid"]], "EPOCH_PARAMETERS_RVS_SINGLE")
    t = _vector(table, c["time"])
    rv = _vector(table, c["rv"])
    err = _vector(table, c["rv_err"])
    valid = np.asarray(np.ma.array(table[c["valid"]], dtype=bool, subok=False).filled(False))
    ok = valid & np.isfinite(t) & np.isfinite(rv) & np.isfinite(err) & (err > 0)
    order = np.argsort(t[ok])
    return RvEpochs(
        gaia_to_bjd_tdb(t[ok][order], zero_point_jd), rv[ok][order], err[ok][order], len(t)
    )
