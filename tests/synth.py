"""Données synthétiques communes aux tests (aucun accès réseau)."""

from __future__ import annotations

import numpy as np
from astropy.wcs import WCS

from exohunter.config import Config, load_thresholds
from exohunter.detect.lightcurve import epoch_index, in_transit
from exohunter.ingest.tess import LightCurve, PixelFile
from exohunter.vetting import Thresholds
from tests.conftest import ROOT

T_START = 2459000.0


def thresholds(section: str, **override: object) -> Thresholds:
    cfg = load_thresholds(ROOT)
    data = cfg.as_dict()
    data[section] = {**data[section], **override}
    return Thresholds(Config(data, "test"), section)


def lightcurve(
    period: float = 3.0,
    t0: float = T_START + 1.0,
    duration: float = 0.12,
    depth: float = 0.004,
    odd_depth: float | None = None,
    secondary: float = 0.0,
    noise: float = 0.0008,
    days: float = 54.0,
    cadence: float = 2.0 / 1440,
    seed: int = 0,
    sector: int = 1,
    trend: bool = True,
) -> LightCurve:
    rng = np.random.default_rng(seed)
    t = np.arange(T_START, T_START + days, cadence)
    t = t[~((t > T_START + 13.0) & (t < T_START + 14.0))]  # trou de transfert de données
    flux = np.ones_like(t)
    intr = in_transit(t, period, t0, duration)
    ep = epoch_index(t, period, t0)
    d = np.where((ep % 2 == 1) & (odd_depth is not None), odd_depth or 0.0, depth)
    flux[intr] -= d[intr]
    if secondary:
        flux[in_transit(t, period, t0 + period / 2, duration)] -= secondary
    if trend:
        flux *= 1 + 0.002 * np.sin(2 * np.pi * (t - T_START) / 9.0)
    flux += rng.normal(0, noise, len(t))
    return LightCurve(
        "SPOC", sector, t, flux, np.full_like(t, noise), cadence, f"sha-{sector}-{seed}"
    )


def wcs(ra: float = 150.0, dec: float = 20.0, crpix: float = 5.0) -> WCS:
    w = WCS(naxis=2)
    w.wcs.ctype = ["RA---TAN", "DEC--TAN"]
    w.wcs.crval = [ra, dec]
    w.wcs.crpix = [crpix + 1, crpix + 1]  # 1-indexé
    w.wcs.cdelt = [-21.0 / 3600, 21.0 / 3600]
    return w


def pixelfile(
    period: float,
    t0: float,
    duration: float,
    depth: float,
    source_dx: float = 0.0,
    n: int = 11,
    seed: int = 0,
) -> PixelFile:
    """Imagette 11×11 : cible au centre (5, 5), voisine à +3 px ; le transit est porté par la
    cible (source_dx = 0) ou par la voisine (source_dx = 3)."""
    rng = np.random.default_rng(seed)
    t = np.arange(T_START, T_START + 27.0, 10.0 / 1440)
    yy, xx = np.mgrid[0:n, 0:n]

    def psf(x0: float, y0: float) -> np.ndarray:
        return np.exp(-((xx - x0) ** 2 + (yy - y0) ** 2) / (2 * 0.8**2))

    target, neighbour = 1000.0 * psf(5, 5), 400.0 * psf(8, 5)
    intr = in_transit(t, period, t0, duration)
    flux = np.empty((len(t), n, n))
    for i in range(len(t)):
        f_t = 1 - (depth if intr[i] and source_dx == 0 else 0.0)
        f_n = 1 - (depth * 1000 / 400 if intr[i] and source_dx != 0 else 0.0)
        flux[i] = target * f_t + neighbour * f_n + rng.normal(0, 0.5, (n, n))
    ap = np.zeros((n, n), dtype=bool)
    ap[4:7, 4:7] = True
    return PixelFile(1, t, flux, np.full_like(flux, 0.5), ap, wcs(), "sha-tpf", 100, 200)


def seeded_db(path: object) -> object:
    """Base DuckDB avec un candidat complet (métriques, score, verdict, nouveauté)."""
    from pathlib import Path

    from exohunter.store import connect, start_run, utcnow, write_metrics
    from exohunter.vetting import TestResult, Value

    con = connect(Path(str(path)))
    run = start_run(con, "test", "c1", "v0", "h")
    now = utcnow()
    con.execute("INSERT INTO stars VALUES ('ST-000001', 101, 150.0, 20.0, 0, 0, 5.0, 11.0)")
    con.execute(
        "INSERT INTO candidates VALUES ('EH-000001', 'ST-000001', 'c1', 'x', 3.0, ?, 0.004, 0.12, "
        "'a_suivre', ?, ?)",
        [T_START + 1.0, now, now],
    )
    results = [
        TestResult("odd_even", "vet_tess", [Value("sigma", 0.8, "sigma")], "pass"),
        TestResult(
            "transit_fit", "characterize", [Value("Rp_rearth", 2.31, "Rearth", 0.1, 0.12)], "pass"
        ),
    ]
    ms = [m for r in results for m in r.to_metrics("EH-000001", "ST-000001", "h")]
    write_metrics(con, run, ms)
    con.execute(
        "INSERT INTO scores VALUES ('EH-000001', 0.82, 0.75, 0.88, 'gb-x', 'f', ?)", [run.run_id]
    )
    con.execute(
        "INSERT INTO verdicts VALUES ('EH-000001', 'candidat_robuste', 'v1', ['M-EH-000001-odd_even-verdict'], ?)",
        [run.run_id],
    )
    con.execute(
        "INSERT INTO novelty (cand_id, catalog, match_id, separation_arcsec, status, checked_at, detail) "
        "VALUES ('EH-000001', 'exofop_toi', NULL, NULL, 'no_match', ?, '')",
        [now],
    )
    return con
