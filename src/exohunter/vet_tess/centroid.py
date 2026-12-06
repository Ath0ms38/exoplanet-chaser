"""Centroïde de l'image de différence (hors transit − en transit) sur les fichiers de pixels TESS."""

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
    """Centroïde pondéré par le flux (valeurs positives) ; (x = colonne, y = ligne)."""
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
    """(image de différence, image hors transit) pour chaque transit observé."""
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
    """Décalage (est, nord) en secondes d'arc entre le centroïde (pixels) et la cible.

    Les décalages se combinent sur le ciel : l'orientation des pixels change d'un secteur
    à l'autre, et une moyenne en pixels n'aurait pas de sens.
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
    """Décalage entre le centroïde de l'image de différence et la position Gaia de la cible.

    `positions` : (ra, dec) de la cible propagés à l'époque de chaque fichier de pixels.
    Chaque décalage est converti en (est, nord) sur le ciel avant la moyenne ; l'incertitude
    vient de la dispersion transit par transit.

    `bright` : voisines (est, nord en secondes d'arc, ΔG par rapport à la cible). Un décalage
    significatif dirigé vers une voisine plus brillante, plus loin que le décalage lui-même,
    est le biais connu du centroïde pondéré par le flux (cas réel TOI-5330, voisine G = 9,6 à
    45″) : le verdict est alors « inconclusive » au lieu de « fail ».
    """
    offsets: list[tuple[float, float]] = []
    for pf, (ra, dec) in zip(pixelfiles, positions, strict=True):
        for diff, _ in difference_images(pf, period, t0, duration):
            # Fenêtre centrée sur le pic de l'image de différence (pas sur la cible) :
            # sinon un décalage de plus de deux pixels serait tronqué.
            cx, cy = centroid(diff)
            if np.isfinite(cx):
                offsets.append(sky_offset(pf, ra, dec, cx, cy))
    if not pixelfiles:
        return not_applicable(MODULE, "centroid_offset", "aucun fichier de pixels")
    if len(offsets) < 2:
        return inconclusive(
            MODULE,
            "centroid_offset",
            "moins de deux transits exploitables",
            n_transits=float(len(offsets)),
        )
    arr = np.asarray(offsets)  # déjà en secondes d'arc (est, nord)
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
                f"décalage dirigé vers une voisine plus brillante (ΔG = {culprit[2]:+.2f}, "
                f"à {float(np.hypot(culprit[0], culprit[1])):.0f}″) : biais probable du centroïde ; "
                "à confirmer par un ajustement de PSF"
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
    """Voisine plus brillante dans la direction du décalage, au-delà de celui-ci, ou None."""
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


# --------------------------------------------------------------------------- quelle étoile varie ?


@dataclass(frozen=True)
class SectorStack:
    """Images moyennes d'un secteur : différence (hors − en transit), hors transit, bruit."""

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
    """Profil gaussien intégré à 1 (approximation de la PSF TESS, largeur mesurée par secteur)."""
    yy, xx = np.mgrid[0 : shape[0], 0 : shape[1]]
    g = np.exp(-((xx - x0) ** 2 + (yy - y0) ** 2) / (2.0 * sigma**2))
    return np.asarray(g / (2.0 * np.pi * sigma**2), dtype=np.float64)


def _lsq(
    columns: Sequence[FloatArray], data: FloatArray, w: FloatArray
) -> tuple[FloatArray, FloatArray, float]:
    """Moindres carrés pondérés ; rend (coefficients, erreurs, χ²). Un fond constant est inclus."""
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
    """Largeur gaussienne (pixels) qui décrit le mieux l'image hors transit avec toutes les étoiles."""
    w = 1.0 / np.maximum(np.sqrt(np.abs(stack.out)), 1e-9)  # pondération de type Poisson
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
    """Quelle étoile produit la baisse de flux ? Comparaison d'hypothèses sur l'image de différence.

    Pour la cible et chaque voisine Gaia (est, nord en secondes d'arc, ΔG) assez brillante pour
    produire la profondeur observée en s'éclipsant entièrement, l'image de différence est
    ajustée par une PSF gaussienne placée à la position de cette étoile (amplitude et fond
    libres, par secteur). La largeur de la PSF est mesurée sur l'image hors transit du même
    secteur. Les χ² s'additionnent sur les secteurs ; ils sont divisés par le χ² réduit du
    meilleur modèle quand il dépasse 1 (bruit sous-estimé, PSF imparfaite).

    Ne remplace pas le test du centroïde : il le complète là où une voisine brillante biaise
    le centroïde pondéré par le flux.
    """
    test = "source_psf"
    if not pixelfiles:
        return not_applicable(MODULE, test, "aucun fichier de pixels")
    dmax = th.f("psf_neighbour_max_dmag")
    if depth is not None and 0 < depth < 1:
        dmax = min(dmax, -2.5 * float(np.log10(depth)) + 0.5)
    stars = [(0.0, 0.0, 0.0), *[n for n in neighbours if n[2] <= dmax]]
    grid = np.asarray(th.raw("psf_sigma_grid_px"), dtype=np.float64)
    grid = np.linspace(grid[0], grid[1], 21)
    chi2 = np.zeros(len(stars))
    npix = 0
    n_tr = 0
    amps: list[list[tuple[float, float]]] = [[] for _ in stars]  # (amplitude, erreur) par secteur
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
        return inconclusive(MODULE, test, "aucun transit exploitable dans les fichiers de pixels")
    dof = max(npix - 2 * len(amps[0]), 1)
    scale = max(float(np.min(chi2)) / dof, 1.0)
    dchi = (chi2 - chi2[0]) / scale  # < 0 : l'étoile k explique mieux que la cible
    best = int(np.argmin(dchi))
    margin = (
        float(-dchi[best]) if best else float(np.sort(dchi)[1]) if len(dchi) > 1 else float("inf")
    )
    a = np.asarray(amps[best])  # baisse de l'étoile retenue, par secteur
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
            test, MODULE, values, "inconclusive", "baisse trop faible dans les pixels", extra=extra
        )
    if best and margin >= th.f("psf_dchi2_fail"):
        e, n, dg = stars[best]
        note = f"la baisse vient de la voisine à {np.hypot(e, n):.0f}″ (ΔG = {dg:+.2f})"
        return TestResult(test, MODULE, values, "fail", note, extra=extra)
    if best:
        return TestResult(
            test, MODULE, values, "inconclusive", "cible et voisine peu distinguées", extra=extra
        )
    note = "" if len(stars) > 1 else "aucune voisine assez brillante"
    return TestResult(test, MODULE, values, "pass", note, extra=extra)


def aperture_pixels(pf: PixelFile) -> npt.NDArray[np.int64]:
    """Pixels de l'ouverture en coordonnées CCD absolues [colonne, ligne] (format TRICERATOPS)."""
    ys, xs = np.nonzero(pf.aperture)
    return np.stack([xs + pf.col0, ys + pf.row0], axis=1).astype(np.int64)
