"""TESS transit fit (batman + emcee) and derived quantities."""

from __future__ import annotations

import math
from collections.abc import Callable
from dataclasses import dataclass

import numpy as np

from exohunter.characterize.stellar import StellarParams
from exohunter.detect.lightcurve import FloatArray, phase
from exohunter.vetting import TestResult, Thresholds, Value, inconclusive, sigma_diff

MODULE = "characterize"
G_CGS = 6.674_30e-8
DAY = 86400.0
R_SUN_AU = 0.004_650_47
R_SUN_REARTH = 109.076
R_SUN_RJUP = 9.731
M_SUN_MJUP = 1047.57

NAMES = ["t0", "period", "rp", "b", "log_rho", "q1", "q2"]


@dataclass(frozen=True)
class Posterior:
    samples: dict[str, FloatArray]
    acceptance: float

    def summary(self, key: str) -> tuple[float, float, float]:
        q = np.percentile(self.samples[key], [16, 50, 84])
        return float(q[1]), float(q[1] - q[0]), float(q[2] - q[1])


def a_over_rs(rho: float | FloatArray, period: float | FloatArray) -> FloatArray:
    """a/R* from the stellar density (g/cm³) and the period (days), Kepler's third law."""
    return np.asarray(
        (G_CGS * np.asarray(rho) * (np.asarray(period) * DAY) ** 2 / (3 * math.pi)) ** (1 / 3)
    )


def t14_hours(
    period: float | FloatArray,
    k: float | FloatArray,
    b: float | FloatArray,
    a_rs: float | FloatArray,
) -> FloatArray:
    """Total transit duration T14 (hours), circular orbit (Seager and Mallén-Ornelas 2003).

    T14 = P/π · arcsin( √((1+k)² − b²) / (a/R* · sin i) ), with cos i = b / (a/R*). Cases
    with no transit (b > 1 + k) or unphysical ones give NaN.
    """
    p, kk, bb, a = (np.asarray(v, dtype=np.float64) for v in (period, k, b, a_rs))
    with np.errstate(invalid="ignore", divide="ignore"):
        sin_i = np.sqrt(1.0 - np.clip(bb / a, -1.0, 1.0) ** 2)
        chord = np.sqrt((1.0 + kk) ** 2 - bb**2)  # NaN if no transit
        arg = np.clip(chord / (a * sin_i), 0.0, 1.0)
        out = p / math.pi * np.arcsin(arg) * 24.0
    return np.asarray(np.where(np.isfinite(chord) & (a > 0), out, np.nan), dtype=np.float64)


class TransitModel:
    def __init__(self, time: FloatArray, exptime_d: float) -> None:
        import batman

        self._batman = batman
        self.time = time
        self.params = batman.TransitParams()
        p = self.params
        p.t0, p.per, p.rp, p.a, p.inc, p.ecc, p.w = 0.0, 1.0, 0.1, 10.0, 90.0, 0.0, 90.0
        p.limb_dark, p.u = "quadratic", [0.4, 0.2]
        ss = 7 if exptime_d > 0.01 else 1
        self.model = batman.TransitModel(
            p, time, supersample_factor=ss, exp_time=exptime_d if ss > 1 else 0.0
        )

    def flux(self, theta: FloatArray) -> FloatArray | None:
        t0, per, rp, b, log_rho, q1, q2 = theta
        a = float(a_over_rs(10**log_rho, per))
        if a <= 1 or b >= a:
            return None
        p = self.params
        p.t0, p.per, p.rp, p.a = t0, per, rp, a
        p.inc = math.degrees(math.acos(b / a))
        sq = math.sqrt(q1)
        p.u = [2 * sq * q2, sq * (1 - 2 * q2)]
        return np.asarray(self.model.light_curve(p), dtype=np.float64)


def log_prob_factory(
    model: TransitModel,
    flux: FloatArray,
    err: FloatArray,
    t0: float,
    period: float,
    duration: float,
) -> Callable[[FloatArray], float]:
    inv_var = 1.0 / err**2

    def log_prob(theta: FloatArray) -> float:
        t, p, rp, b, log_rho, q1, q2 = theta
        if not (abs(t - t0) < 0.5 * duration and abs(p / period - 1) < 0.01):
            return -np.inf
        if not (0 < rp < 1 and 0 <= b < 1 + rp and -3 < log_rho < 2 and 0 < q1 < 1 and 0 < q2 < 1):
            return -np.inf
        m = model.flux(theta)
        if m is None:
            return -np.inf
        r = flux - m
        return float(-0.5 * np.sum(r * r * inv_var))

    return log_prob


def fit_transit(
    time: FloatArray,
    flux: FloatArray,
    err: FloatArray,
    exptime_d: float,
    period: float,
    t0: float,
    duration: float,
    depth: float,
    th: Thresholds,
    rho_guess: float | None = None,
) -> Posterior:
    import emcee

    near = np.abs(phase(time, period, t0) * period) < 2.0 * duration
    t, f, e = time[near], flux[near], err[near]
    model = TransitModel(t, exptime_d)
    lp = log_prob_factory(model, f, e, t0, period, duration)
    rho0 = rho_guess if rho_guess and rho_guess > 0 else 1.0
    p0 = np.array([t0, period, math.sqrt(max(depth, 1e-5)), 0.3, math.log10(rho0), 0.4, 0.35])
    n_walk = th.i("mcmc_walkers")
    rng = np.random.default_rng(th.i("seed"))
    scale = np.array([duration * 0.02, period * 1e-5, 0.005, 0.05, 0.05, 0.05, 0.05])
    start = p0 + scale * rng.standard_normal((n_walk, len(p0)))
    start[:, 3] = np.abs(start[:, 3])
    start[:, 5:] = np.clip(start[:, 5:], 0.01, 0.99)
    sampler = emcee.EnsembleSampler(n_walk, len(p0), lp)
    sampler.random_state = np.random.RandomState(th.i("seed")).get_state()  # reproducible
    sampler.run_mcmc(start, th.i("mcmc_steps"), progress=False)
    chain = sampler.get_chain(discard=th.i("mcmc_burn"), flat=True)
    samples = {n: chain[:, i] for i, n in enumerate(NAMES)}
    return Posterior(samples, float(np.mean(sampler.acceptance_fraction)))


def derived(post: Posterior, star: StellarParams, albedo: float) -> list[Value]:
    s = post.samples
    rho = 10 ** s["log_rho"]
    a_rs = a_over_rs(rho, s["period"])
    out: dict[str, FloatArray] = {
        "rho_star_fit": rho,
        "a_rs": a_rs,
        "inc": np.degrees(np.arccos(s["b"] / a_rs)),
    }
    out["depth_fit"] = s["rp"] ** 2
    t14 = t14_hours(s["period"], s["rp"], s["b"], a_rs)
    t14 = t14[np.isfinite(t14)]
    if len(t14):
        out["t14"] = t14
    rng = np.random.default_rng(0)
    if star.radius:
        r = star.radius + (star.radius_err or 0) * rng.standard_normal(len(rho))
        out["Rp_rearth"] = s["rp"] * r * R_SUN_REARTH
        out["Rp_rjup"] = s["rp"] * r * R_SUN_RJUP
        out["a_au"] = a_rs * r * R_SUN_AU
    if star.teff:
        out["Teq"] = star.teff * np.sqrt(1 / (2 * a_rs)) * (1 - albedo) ** 0.25
    vals = []
    units = {
        "rho_star_fit": "g/cm3",
        "inc": "deg",
        "Rp_rearth": "Rearth",
        "Rp_rjup": "Rjup",
        "a_au": "AU",
        "Teq": "K",
        "depth_fit": "frac",
        "t14": "h",
    }
    for k, arr in out.items():
        q = np.percentile(arr, [16, 50, 84])
        vals.append(Value(k, float(q[1]), units.get(k), float(q[1] - q[0]), float(q[2] - q[1])))
    for k in ("rp", "b", "period", "t0"):
        med, lo, hi = post.summary(k)
        vals.append(Value(k, med, {"period": "d", "t0": "BJD_TDB"}.get(k), lo, hi))
    vals.append(Value("acceptance", post.acceptance))
    return vals


def as_dict(values: list[Value]) -> dict[str, Value]:
    return {v.name: v for v in values}


def rp_too_large(values: dict[str, Value], th: Thresholds) -> TestResult:
    v = values.get("Rp_rjup")
    if v is None or v.value is None:
        return inconclusive(MODULE, "rp_too_large", "stellar radius unknown")
    lower = v.value - (v.err_lo or 0)
    verdict = "fail" if lower > th.f("rp_max_rjup") else "pass"
    return TestResult("rp_too_large", MODULE, [Value("Rp_rjup_lower", lower, "Rjup")], verdict)


def density_mismatch(values: dict[str, Value], star: StellarParams, th: Thresholds) -> TestResult:
    v = values.get("rho_star_fit")
    cat = star.density
    if v is None or v.value is None or cat is None:
        return inconclusive(MODULE, "density_mismatch", "stellar density unknown")
    err_fit = 0.5 * ((v.err_lo or 0) + (v.err_hi or 0))
    sig = sigma_diff(v.value, err_fit, cat[0], cat[1])
    verdict = "fail" if sig > th.f("density_max_sigma") else "pass"
    return TestResult(
        "density_mismatch",
        MODULE,
        [Value("rho_star_catalog", cat[0], "g/cm3", cat[1], cat[1]), Value("sigma", sig, "sigma")],
        verdict,
    )


def period_alias(p_tess: float, p_input: float, th: Thresholds) -> TestResult:
    ratio = p_tess / p_input
    tol = th.f("period_alias_rel_tol")
    near = [k for k in (1 / 3, 0.5, 2.0, 3.0) if abs(ratio / k - 1) < tol]
    same = abs(ratio - 1) < tol
    verdict = "pass" if same else ("fail" if near else "inconclusive")
    note = (
        ""
        if same
        else (
            f"the input period is an alias (× {near[0]:.3g})"
            if near
            else "periods with no simple ratio"
        )
    )
    return TestResult("period_alias", MODULE, [Value("ratio", ratio)], verdict, note)


def mass_limit(m_companion_95_msun: float | None) -> list[Value]:
    if m_companion_95_msun is None:
        return []
    return [Value("Mp_95_mjup", m_companion_95_msun * M_SUN_MJUP, "Mjup")]
