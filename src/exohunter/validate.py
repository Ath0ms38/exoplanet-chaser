"""Rapports de validation : injection-récupération (TESS), puissance des tests Gaia, calibration.

Les simulations sont déterministes (graine dans thresholds.yaml) et n'utilisent aucun réseau :
elles partent de données déjà en cache, ou d'un échantillonnage synthétique explicitement signalé.
"""

from __future__ import annotations

import datetime as dt
import math
from collections.abc import Sequence
from dataclasses import dataclass, replace
from pathlib import Path
from typing import Any

import numpy as np

from exohunter.detect import lightcurve as lcmod
from exohunter.detect import search
from exohunter.ingest.tess import LightCurve
from exohunter.vet_gaia import tests as gtests
from exohunter.vet_gaia.epochs import AstroEpochs, RvEpochs
from exohunter.vetting import Thresholds

FloatArray = np.ndarray


def render(
    path: Path,
    title: str,
    intro: Sequence[str],
    tables: Sequence[dict[str, Any]],
    code_version: str,
) -> None:
    from exohunter.report.site import _env

    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        _env()
        .get_template("validation.html.j2")
        .render(
            title=title,
            intro=intro,
            tables=tables,
            code_version=code_version,
            generated_at=dt.datetime.now(dt.UTC).strftime("%Y-%m-%d %H:%M UTC"),
        )
    )


# --------------------------------------------------------------------------- injection-récupération


def inject(lc: LightCurve, period: float, t0: float, rp: float, a_rs: float) -> LightCurve:
    from exohunter.characterize.fit import TransitModel

    model = TransitModel(lc.time, lc.exptime_d)
    rho = 3 * math.pi * a_rs**3 / (6.674_30e-8 * (period * 86400) ** 2)
    flux = model.flux(np.array([t0, period, rp, 0.3, math.log10(rho), 0.36, 0.3]))
    if flux is None:
        return lc
    return replace(lc, flux=lc.flux * flux)


@dataclass(frozen=True)
class Cell:
    period: float
    rp: float
    recovered: int
    total: int


def injection_recovery(
    stars: Sequence[Sequence[LightCurve]],
    periods: Sequence[float],
    radii: Sequence[float],
    n_per_cell: int,
    th_detect: Thresholds,
    seed: int,
) -> list[Cell]:
    rng = np.random.default_rng(seed)
    cells = []
    for p in periods:
        for rp in radii:
            ok = tot = 0
            for _ in range(n_per_cell):
                lcs = stars[int(rng.integers(len(stars)))]
                t_start = min(float(np.min(lc.time)) for lc in lcs)
                t0 = t_start + float(rng.uniform(0, p))
                a_rs = (p / 365.25) ** (2 / 3) * 215.0  # étoile de type solaire
                dur = p / (math.pi * a_rs)
                injected = [inject(lc, p, t0, rp, a_rs) for lc in lcs]
                window = lcmod.window_length(
                    dur, th_detect.f("min_window_d"), th_detect.f("window_durations")
                )
                prep = lcmod.detrend(injected, window)
                dets = search.guided_search(
                    prep.time,
                    prep.flux,
                    prep.flux_err,
                    p,
                    dur,
                    [1.0],
                    th_detect.f("alias_window_frac"),
                )
                best = search.best(dets)
                tot += 1
                if (
                    best is not None
                    and best.snr >= th_detect.f("min_snr")
                    and best.n_transits >= th_detect.i("min_transits")
                    and abs(best.period / p - 1) < 0.01
                ):
                    ok += 1
            cells.append(Cell(p, rp, ok, tot))
    return cells


# --------------------------------------------------------------------------- puissance des tests Gaia


def synthetic_astrometry(rng: np.random.Generator, n: int, sigma_mas: float) -> AstroEpochs:
    """Échantillonnage synthétique (≈ 66 mois, angles de balayage uniformes) quand les vraies
    époques DataLink ne sont pas disponibles — signalé comme tel dans le rapport."""
    t = np.sort(rng.uniform(2456863.5, 2458869.5, n))
    theta = rng.uniform(0, 2 * np.pi, n)
    pf = rng.uniform(-1, 1, n)
    w = rng.normal(0, sigma_mas, n)
    return AstroEpochs(t, w, np.full(n, sigma_mas), theta, pf)


def photocenter_power(
    base: AstroEpochs,
    period: float,
    duration: float,
    shifts_mas: Sequence[float],
    n_trials: int,
    th: Thresholds,
    seed: int,
) -> list[tuple[float, float, int]]:
    """Fraction de « fail » du test photocentre pour un déplacement donné pendant le transit
    (0 mas → taux de fausses alarmes)."""
    rng = np.random.default_rng(seed)
    out = []
    for shift in shifts_mas:
        fails = 0
        n_in = 0
        for _ in range(n_trials):
            t0 = float(base.t_bjd[0] + rng.uniform(0, period))
            intr = lcmod.in_transit(base.t_bjd, period, t0, duration)
            n_in = int(intr.sum())
            ang = rng.uniform(0, 2 * np.pi)
            w = rng.normal(0, base.w_err) + intr * shift * (
                np.sin(base.theta) * np.cos(ang) + np.cos(base.theta) * np.sin(ang)
            )
            res = gtests.photocenter_fold(replace(base, w=w), period, t0, duration, th)
            fails += res.verdict == "fail"
        out.append((shift, fails / n_trials, n_in))
    return out


def rv_power(
    n_epochs: Sequence[int],
    companion_msun: float,
    m_star: float,
    period: float,
    sigma_kms: float,
    n_trials: int,
    th: Thresholds,
    seed: int,
) -> list[tuple[int, dict[str, float]]]:
    """Répartition des verdicts du test RV selon le nombre d'époques valides."""
    rng = np.random.default_rng(seed)
    g, msun, day = 6.674_30e-11, 1.988_409_87e30, 86400.0
    mc, ms = companion_msun * msun, m_star * msun
    k = (2 * math.pi * g / (period * day)) ** (1 / 3) * mc / (ms + mc) ** (2 / 3) / 1e3
    out = []
    for n in n_epochs:
        counts = {"pass": 0.0, "fail": 0.0, "inconclusive": 0.0, "not_applicable": 0.0}
        for _ in range(n_trials):
            t = np.sort(rng.uniform(2456863.5, 2458869.5, n))
            t0 = float(t[0])
            rv = -k * np.sin(2 * np.pi * (t - t0) / period) + rng.normal(0, sigma_kms, n)
            res = gtests.rv_fold(RvEpochs(t, rv, np.full(n, sigma_kms), n), period, t0, m_star, th)
            counts[res.verdict] += 1
        out.append((n, {k_: v / n_trials for k_, v in counts.items()}))
    return out
