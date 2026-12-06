"""Centroid of the difference image (out of transit − in transit) on the TESS pixel files."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass

import astropy.units as u
import numpy as np
import numpy.typing as npt
from astropy.coordinates import SkyCoord

from exohunter.detect.lightcurve import FloatArray, epoch_index, in_transit
from exohunter.ingest.tess import PixelFile
from exohunter.vetting import TestResult, Thresholds, Value, inconclusive, not_applicable

MODULE = "vet_tess"
TESS_PIXEL_ARCSEC = 21.0


def centroid(
    image: FloatArray, around: tuple[float, float] | None = None, half: int = 2
) -> tuple[float, float]:
    """Flux-weighted centroid (positive values); (x = column, y = row)."""
    img = np.where(np.isfinite(image), image, 0.0)
    ny, nx = img.shape
    if around is None:
        iy, ix = np.unravel_index(int(np.argmax(img)), img.shape)
        x0, y0 = int(ix), int(iy)
    else:
        x0, y0 = int(np.round(around[0])), int(np.round(around[1]))
    ys = slice(max(0, y0 - half), min(ny, y0 + half + 1))
    xs = slice(max(0, x0 - half), min(nx, x0 + half + 1))
    sub = np.clip(img[ys, xs], 0.0, None)
    tot = float(sub.sum())
    if tot <= 0:
        return float("nan"), float("nan")
    yy, xx = np.mgrid[ys, xs]
    return float((xx * sub).sum() / tot), float((yy * sub).sum() / tot)


def difference_images(
    pf: PixelFile, period: float, t0: float, duration: float
) -> list[tuple[FloatArray, FloatArray]]:
    """(difference image, out-of-transit image) for each observed transit."""
    out = []
    t = pf.time
    intr = in_transit(t, period, t0, duration)
    near = in_transit(t, period, t0, 3.0 * duration) & ~in_transit(t, period, t0, 1.5 * duration)
    ep = epoch_index(t, period, t0)
    for e in np.unique(ep[intr]):
        i_in = intr & (ep == e)
        i_out = near & (ep == e)
        if i_in.sum() < 3 or i_out.sum() < 3:
            continue
        img_in = np.nanmean(pf.flux[i_in], axis=0)
        img_out = np.nanmean(pf.flux[i_out], axis=0)
        out.append((img_out - img_in, img_out))
    return out


def target_pixel(pf: PixelFile, ra: float, dec: float) -> tuple[float, float]:
    x, y = pf.wcs.world_to_pixel(SkyCoord(ra, dec, unit="deg"))
    return float(x), float(y)


def sky_offset(pf: PixelFile, ra: float, dec: float, cx: float, cy: float) -> tuple[float, float]:
    """Offset (east, north) in arcseconds between the centroid (pixels) and the target.

    Offsets combine on the sky: the pixel orientation changes from one sector
    to the next, so an average in pixels would be meaningless.
    """
    w = pf.wcs.pixel_to_world(cx, cy)
    target = SkyCoord(ra, dec, unit="deg")
    dra, ddec = target.spherical_offsets_to(w)
    return float(dra.to_value("arcsec")), float(ddec.to_value("arcsec"))


def centroid_offset(
    pixelfiles: Sequence[PixelFile],
    positions: Sequence[tuple[float, float]],
    period: float,
    t0: float,
    duration: float,
    th: Thresholds,
    bright: Sequence[tuple[float, float, float]] = (),
) -> TestResult:
    """Offset between the difference-image centroid and the target's Gaia position.

    `positions`: (ra, dec) of the target propagated to the epoch of each pixel file.
    Each offset is converted to (east, north) on the sky before averaging; the uncertainty
    comes from the transit-to-transit scatter.

    `bright`: neighbours (east, north in arcseconds, ΔG relative to the target). A
    significant offset pointing toward a brighter neighbour, farther away than the offset
    itself, is the known bias of the flux-weighted centroid (real case TOI-5330, neighbour
    G = 9.6 at 45″): the verdict is then "inconclusive" instead of "fail".
    """
    offsets: list[tuple[float, float]] = []
    for pf, (ra, dec) in zip(pixelfiles, positions, strict=True):
        for diff, _ in difference_images(pf, period, t0, duration):
            # Window centred on the peak of the difference image (not on the target):
            # otherwise an offset of more than two pixels would be truncated.
            cx, cy = centroid(diff)
            if np.isfinite(cx):
                offsets.append(sky_offset(pf, ra, dec, cx, cy))
    if not pixelfiles:
        return not_applicable(MODULE, "centroid_offset", "no pixel file")
    if len(offsets) < 2:
        return inconclusive(
            MODULE,
            "centroid_offset",
            "fewer than two usable transits",
            n_transits=float(len(offsets)),
        )
    arr = np.asarray(offsets)  # already in arcseconds (east, north)
    mean = arr.mean(axis=0)
    err = arr.std(axis=0, ddof=1) / np.sqrt(len(arr))
    off = float(np.hypot(*mean))
    err_tot = float(np.hypot(*err)) or float("inf")
    sig = off / err_tot
    big = off > th.f("centroid_min_offset_arcsec")
    verdict = "fail" if big and sig > th.f("centroid_max_sigma") else "pass"
    note = ""
    if verdict == "fail":
        culprit = toward_bright(mean, bright, th)
        if culprit is not None:
            verdict = "inconclusive"
            note = (
                f"offset pointing toward a brighter neighbour (ΔG = {culprit[2]:+.2f}, "
                f"at {float(np.hypot(culprit[0], culprit[1])):.0f}″): probable centroid bias; "
                "to be confirmed by a PSF fit"
            )
    return TestResult(
        "centroid_offset",
        MODULE,
        [
            Value("offset_arcsec", off, "arcsec", err_tot, err_tot),
            Value("offset_east", float(mean[0]), "arcsec"),
            Value("offset_north", float(mean[1]), "arcsec"),
            Value("sigma", sig, "sigma"),
            Value("n_transits", float(len(arr))),
        ],
        verdict,
        note,
        extra={"offsets_arcsec_east_north": arr.tolist()},
    )


def toward_bright(
    offset: npt.NDArray[np.float64], bright: Sequence[tuple[float, float, float]], th: Thresholds
) -> tuple[float, float, float] | None:
    """Brighter neighbour in the direction of the offset, beyond it, or None."""
    off = float(np.hypot(*offset))
    if off == 0:
        return None
    max_angle = np.radians(th.f("centroid_bright_angle_deg"))
    for east, north, dg in sorted(bright, key=lambda b: b[2]):
        sep = float(np.hypot(east, north))
        if dg > th.f("centroid_bright_max_dmag") or sep <= off:
            continue
        cos = (offset[0] * east + offset[1] * north) / (off * sep)
        if np.arccos(np.clip(cos, -1.0, 1.0)) <= max_angle:
            return east, north, dg
    return None


# --------------------------------------------------------------------------- which star varies?


@dataclass(frozen=True)
class SectorStack:
    """Mean images of a sector: difference (out − in transit), out of transit, noise."""

    diff: FloatArray
    out: FloatArray
    noise: FloatArray
    n_transits: int


def sector_stack(pf: PixelFile, period: float, t0: float, duration: float) -> SectorStack | None:
    t = pf.time
    intr = in_transit(t, period, t0, duration)
    near = in_transit(t, period, t0, 3.0 * duration) & ~in_transit(t, period, t0, 1.5 * duration)
    ep = epoch_index(t, period, t0)
    used = [
        e
        for e in np.unique(ep[intr])
        if (intr & (ep == e)).sum() >= 3 and (near & (ep == e)).sum() >= 3
    ]
    if not used:
        return None
    sel_in = intr & np.isin(ep, used)
    sel_out = near & np.isin(ep, used)
    img_in = np.nanmean(pf.flux[sel_in], axis=0)
    img_out = np.nanmean(pf.flux[sel_out], axis=0)
    var = (
        np.nanmean(pf.flux_err[sel_in] ** 2, axis=0) / sel_in.sum()
        + np.nanmean(pf.flux_err[sel_out] ** 2, axis=0) / sel_out.sum()
    )
    return SectorStack(img_out - img_in, img_out, np.sqrt(var), len(used))


def gaussian_psf(shape: tuple[int, int], x0: float, y0: float, sigma: float) -> FloatArray:
    """Gaussian profile integrating to 1 (approximation of the TESS PSF, width measured per sector)."""
    yy, xx = np.mgrid[0 : shape[0], 0 : shape[1]]
    g = np.exp(-((xx - x0) ** 2 + (yy - y0) ** 2) / (2.0 * sigma**2))
    return np.asarray(g / (2.0 * np.pi * sigma**2), dtype=np.float64)


def _lsq(
    columns: Sequence[FloatArray], data: FloatArray, w: FloatArray
) -> tuple[FloatArray, FloatArray, float]:
    """Weighted least squares; returns (coefficients, errors, χ²). A constant background is included."""
    ok = np.isfinite(data) & np.isfinite(w) & (w > 0)
    a = np.stack([np.ones(ok.sum()), *[c[ok] for c in columns]], axis=1) * w[ok][:, None]
    b = data[ok] * w[ok]
    coef, *_ = np.linalg.lstsq(a, b, rcond=None)
    r = b - a @ coef
    cov = np.linalg.pinv(a.T @ a)
    return coef, np.sqrt(np.clip(np.diag(cov), 0, None)), float(r @ r)


def psf_width(
    stack: SectorStack, stars_xy: Sequence[tuple[float, float]], grid: FloatArray
) -> float:
    """Gaussian width (pixels) that best describes the out-of-transit image with all the stars."""
    w = 1.0 / np.maximum(np.sqrt(np.abs(stack.out)), 1e-9)  # Poisson-type weighting
    shape = stack.out.shape
    chi = [
        _lsq(
            [gaussian_psf(shape, x, y, sg).ravel() for x, y in stars_xy],
            stack.out.ravel(),
            w.ravel(),
        )[2]
        for sg in grid
    ]
    return float(grid[int(np.argmin(chi))])


def source_test(
    pixelfiles: Sequence[PixelFile],
    positions: Sequence[tuple[float, float]],
    period: float,
    t0: float,
    duration: float,
    depth: float | None,
    th: Thresholds,
    neighbours: Sequence[tuple[float, float, float]] = (),
) -> TestResult:
    """Which star produces the flux drop? Comparison of hypotheses on the difference image.

    For the target and each Gaia neighbour (east, north in arcseconds, ΔG) bright enough to
    produce the observed depth by being fully eclipsed, the difference image is
    fitted by a Gaussian PSF placed at that star's position (free amplitude and background,
    per sector). The PSF width is measured on the out-of-transit image of the same
    sector. The χ² add up over the sectors; they are divided by the reduced χ² of the
    best model when it exceeds 1 (underestimated noise, imperfect PSF).

    Does not replace the centroid test: it complements it where a bright neighbour biases
    the flux-weighted centroid.
    """
    test = "source_psf"
    if not pixelfiles:
        return not_applicable(MODULE, test, "no pixel file")
    dmax = th.f("psf_neighbour_max_dmag")
    if depth is not None and 0 < depth < 1:
        dmax = min(dmax, -2.5 * float(np.log10(depth)) + 0.5)
    stars = [(0.0, 0.0, 0.0), *[n for n in neighbours if n[2] <= dmax]]
    grid = np.asarray(th.raw("psf_sigma_grid_px"), dtype=np.float64)
    grid = np.linspace(grid[0], grid[1], 21)
    chi2 = np.zeros(len(stars))
    npix = 0
    n_tr = 0
    amps: list[list[tuple[float, float]]] = [[] for _ in stars]  # (amplitude, error) per sector
    for pf, (ra, dec) in zip(pixelfiles, positions, strict=True):
        st = sector_stack(pf, period, t0, duration)
        if st is None:
            continue
        target = SkyCoord(ra, dec, unit="deg")
        xy = []
        for east, north, _ in stars:
            sc = target.spherical_offsets_by(east * u.arcsec, north * u.arcsec)
            x, y = pf.wcs.world_to_pixel(sc)
            xy.append((float(x), float(y)))
        sigma = psf_width(st, xy, grid)
        w = (1.0 / st.noise).ravel()
        for k, (x, y) in enumerate(xy):
            coef, err, c2 = _lsq(
                [gaussian_psf(st.diff.shape, x, y, sigma).ravel()], st.diff.ravel(), w
            )
            chi2[k] += c2
            amps[k].append((float(coef[1]), float(err[1])))
        npix += int(np.isfinite(st.diff).sum())
        n_tr += st.n_transits
    if not amps[0]:
        return inconclusive(MODULE, test, "no usable transit in the pixel files")
    dof = max(npix - 2 * len(amps[0]), 1)
    scale = max(float(np.min(chi2)) / dof, 1.0)
    dchi = (chi2 - chi2[0]) / scale  # < 0: star k explains it better than the target
    best = int(np.argmin(dchi))
    margin = (
        float(-dchi[best]) if best else float(np.sort(dchi)[1]) if len(dchi) > 1 else float("inf")
    )
    a = np.asarray(amps[best])  # drop of the selected star, per sector
    wa = 1.0 / a[:, 1] ** 2
    snr = float((a[:, 0] * wa).sum() / np.sqrt(wa.sum()))
    values = [
        Value("snr_best", snr),
        Value("n_hypotheses", float(len(stars))),
        Value("best_is_target", 1.0 if best == 0 else 0.0),
        Value("delta_chi2", margin),
        Value("chi2_scale", scale),
        Value("n_transits", float(n_tr)),
    ]
    if best:
        e, n, dg = stars[best]
        values += [
            Value("best_east", e, "arcsec"),
            Value("best_north", n, "arcsec"),
            Value("best_dG", dg, "mag"),
        ]
    extra = {
        "delta_chi2_by_star": [
            [s[0], s[1], s[2], float(d)] for s, d in zip(stars, dchi, strict=True)
        ]
    }
    if snr < th.f("psf_min_snr"):
        return TestResult(
            test, MODULE, values, "inconclusive", "drop too weak in the pixels", extra=extra
        )
    if best and margin >= th.f("psf_dchi2_fail"):
        e, n, dg = stars[best]
        note = f"the drop comes from the neighbour at {np.hypot(e, n):.0f}″ (ΔG = {dg:+.2f})"
        return TestResult(test, MODULE, values, "fail", note, extra=extra)
    if best:
        return TestResult(
            test,
            MODULE,
            values,
            "inconclusive",
            "target and neighbour barely distinguished",
            extra=extra,
        )
    note = "" if len(stars) > 1 else "no neighbour bright enough"
    return TestResult(test, MODULE, values, "pass", note, extra=extra)


def aperture_pixels(pf: PixelFile) -> npt.NDArray[np.int64]:
    """Aperture pixels in absolute CCD coordinates [column, row] (TRICERATOPS format)."""
    ys, xs = np.nonzero(pf.aperture)
    return np.stack([xs + pf.col0, ys + pf.row0], axis=1).astype(np.int64)
