"""TRICERATOPS (Giacalone et al. 2021) with the Gaia DR4 neighbours.

TRICERATOPS takes its neighbours from the TIC (DR2 positions). `add_star` places an added
star at the position of the target: for DR4 neighbours missing from the TIC, their pixel
position is then corrected using an affine transformation (sky → pixels)
fitted on the TIC stars already present.

The package (`vetting` extra) downloads the TIC and the TESScut cutouts itself:
this test needs the network and is not_applicable offline.
"""

from __future__ import annotations

import math
from collections.abc import Callable, Sequence
from dataclasses import dataclass
from typing import Any

import numpy as np
import numpy.typing as npt

from exohunter.ingest.cache import offline
from exohunter.registry.crossmatch import propagate, separation_arcsec
from exohunter.vetting import TestResult, Thresholds, Value, inconclusive, not_applicable

MODULE = "vet_tess"
TEST = "triceratops"


@dataclass(frozen=True)
class Neighbour:
    source_id: int
    ra: float  # J2017.5
    dec: float
    pmra: float | None
    pmdec: float | None
    g_mag: float
    bp_rp: float | None


def tess_mag(g: float, bp_rp: float | None) -> float | None:
    """TESS magnitude from G and BP−RP (TIC v8 relation, Stassun et al. 2019)."""
    if bp_rp is None or not math.isfinite(bp_rp):
        return None
    c = bp_rp
    return g - 0.00522555 * c**3 + 0.0891337 * c**2 - 0.633923 * c + 0.0324473


def sky_to_pixel_affine(
    dra: npt.NDArray[np.float64], ddec: npt.NDArray[np.float64], dpix: npt.NDArray[np.float64]
) -> npt.NDArray[np.float64] | None:
    """2×2 matrix such that dpix ≈ [dra*, ddec] @ M (least squares, no translation)."""
    if len(dra) < 3:
        return None
    a = np.stack([dra, ddec], axis=1)
    m, *_ = np.linalg.lstsq(a, dpix, rcond=None)
    return np.asarray(m, dtype=np.float64)


def add_dr4_neighbours(
    target: Any,
    neighbours: Sequence[Neighbour],
    gaia_epoch: float,
    tic_epoch: float,
    match_arcsec: float = 2.0,
) -> tuple[int, int]:
    """Add the DR4 neighbours missing from the TIC; returns (added, skipped for lack of colour)."""
    stars = target.stars
    ra_t, dec_t = float(stars["ra"].values[0]), float(stars["dec"].values[0])
    cosd = math.cos(math.radians(dec_t))
    tic_pos = list(zip(stars["ra"].values, stars["dec"].values, strict=True))
    dra = (np.asarray(stars["ra"].values, dtype=float) - ra_t) * cosd * 3600.0
    ddec = (np.asarray(stars["dec"].values, dtype=float) - dec_t) * 3600.0
    affines = []
    for pix in target.pix_coords:
        n = len(dra)
        affines.append(sky_to_pixel_affine(dra[1:n], ddec[1:n], (pix[1:n] - pix[0])))
    added = skipped = 0
    for nb in neighbours:
        ra, dec = propagate(nb.ra, nb.dec, nb.pmra, nb.pmdec, gaia_epoch, tic_epoch)
        if any(separation_arcsec(ra, dec, float(r), float(d)) < match_arcsec for r, d in tic_pos):
            continue
        tmag = tess_mag(nb.g_mag, nb.bp_rp)
        if tmag is None:
            skipped += 1
            continue
        target.add_star(ID=f"DR4-{nb.source_id}", Tmag=tmag, bound=False)
        idx = len(target.stars) - 1
        target.stars.loc[idx, "ra"] = ra
        target.stars.loc[idx, "dec"] = dec
        offset = np.array([(ra - ra_t) * cosd * 3600.0, (dec - dec_t) * 3600.0])
        for k, m in enumerate(affines):
            if m is not None:
                target.pix_coords[k][-1] = target.pix_coords[k][0] + offset @ m
        added += 1
    return added, skipped


def scenario_probs(probs: Any) -> dict[str, float]:
    """Total probability of each TRICERATOPS scenario (sum over the stars).

    TP: planet on the target; EB, EBx2P: eclipsing binary on the target; PTP, PEB…:
    unresolved bound companion; STP, SEB…: bound companion, transit on the companion;
    DTP, DEB…: unresolved foreground star; BTP, BEB…: unresolved background star;
    NTP, NEB…: known neighbour (sum over all neighbours).
    """
    if probs is None or not hasattr(probs, "groupby"):
        return {}
    try:
        sums = probs.groupby("scenario")["prob"].sum()
    except KeyError:
        return {}
    return {str(k): float(v) for k, v in sums.items()}


def run(
    tic_id: int,
    sectors: Sequence[int],
    apertures: Sequence[npt.NDArray[np.int64]],
    phase_time: npt.NDArray[np.float64],
    flux: npt.NDArray[np.float64],
    flux_err: float,
    period: float,
    depth: float,
    neighbours: Sequence[Neighbour],
    gaia_epoch: float,
    tic_epoch: float,
    th: Thresholds,
    factory: Callable[..., Any] | None = None,
    exptime_d: float = 2.0 / 1440.0,
) -> TestResult:
    """FPP and NFPP from TRICERATOPS.

    `exptime_d`: exposure time of the points (days). TRICERATOPS assumes 2 min by default;
    for FFIs (10 or 30 min, 200 s), the model must be integrated over the exposure, otherwise
    the transit shape (ingress, egress) is poorly compared with the grazing-eclipse scenarios.
    """
    if factory is None:
        if offline():
            return not_applicable(MODULE, TEST, "TRICERATOPS downloads its data: network required")
        try:
            from triceratops.triceratops import target
        except Exception:
            return not_applicable(
                MODULE, TEST, "TRICERATOPS not installed (uv sync --extra vetting)"
            )
        factory = target
    if not sectors:
        return not_applicable(MODULE, TEST, "no TESS sector")
    try:
        tgt = factory(ID=int(tic_id), sectors=np.asarray(sectors))
        added, skipped = add_dr4_neighbours(tgt, neighbours, gaia_epoch, tic_epoch)
        tgt.calc_depths(tdepth=depth, all_ap_pixels=list(apertures))
        tgt.calc_probs(
            time=phase_time,
            flux_0=flux,
            flux_err_0=flux_err,
            P_orb=period,
            verbose=0,
            exptime=float(exptime_d),
            nsamples=th.i("triceratops_nsamples"),
            parallel=bool(th.raw("triceratops_parallel")),
        )
        fpp, nfpp = float(tgt.FPP), float(tgt.NFPP)
        by_scenario = scenario_probs(getattr(tgt, "probs", None))
    except Exception as exc:  # external library: any error makes the test inconclusive
        return inconclusive(MODULE, TEST, f"TRICERATOPS failed: {exc}")
    if fpp < th.f("triceratops_fpp_max") and nfpp < th.f("triceratops_nfpp_max"):
        verdict = "pass"
    elif fpp > th.f("triceratops_likely_fpp_max"):
        verdict = "fail"
    else:
        verdict = "inconclusive"
    return TestResult(
        TEST,
        MODULE,
        [
            Value("FPP", fpp),
            Value("NFPP", nfpp),
            Value("dr4_neighbours_added", float(added)),
            Value("dr4_neighbours_skipped", float(skipped)),
            Value("exptime", float(exptime_d) * 1440.0, "min"),
            *[Value(f"prob_{k}", v) for k, v in by_scenario.items()],
        ],
        verdict,
    )
