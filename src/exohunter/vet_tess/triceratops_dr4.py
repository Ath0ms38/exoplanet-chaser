"""TRICERATOPS (Giacalone et al. 2021) avec les voisins de Gaia DR4.

TRICERATOPS prend ses voisins dans le TIC (positions DR2). `add_star` place une étoile
ajoutée à la position de la cible : pour les voisins DR4 absents du TIC, on corrige
ensuite leur position en pixels à partir d'une transformation affine (ciel → pixels)
ajustée sur les étoiles du TIC déjà présentes.

Le paquet (extra `vetting`) télécharge lui-même le TIC et les imagettes TESScut :
ce test demande le réseau et vaut not_applicable hors ligne.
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
    """Magnitude TESS depuis G et BP−RP (relation du TIC v8, Stassun et al. 2019)."""
    if bp_rp is None or not math.isfinite(bp_rp):
        return None
    c = bp_rp
    return g - 0.00522555 * c**3 + 0.0891337 * c**2 - 0.633923 * c + 0.0324473


def sky_to_pixel_affine(
    dra: npt.NDArray[np.float64], ddec: npt.NDArray[np.float64], dpix: npt.NDArray[np.float64]
) -> npt.NDArray[np.float64] | None:
    """Matrice 2×2 telle que dpix ≈ [dra*, ddec] @ M (moindres carrés, sans translation)."""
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
    """Ajoute les voisins DR4 absents du TIC ; renvoie (ajoutés, ignorés faute de couleur)."""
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
    """Probabilité totale de chaque scénario TRICERATOPS (somme sur les étoiles).

    TP : planète sur la cible ; EB, EBx2P : binaire à éclipses sur la cible ; PTP, PEB… :
    compagnon lié non résolu ; STP, SEB… : compagnon lié, transit sur le compagnon ;
    DTP, DEB… : étoile d'avant-plan non résolue ; BTP, BEB… : étoile de fond non résolue ;
    NTP, NEB… : voisine connue (somme sur toutes les voisines).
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
    """FPP et NFPP de TRICERATOPS.

    `exptime_d` : temps de pose des points (jours). TRICERATOPS suppose 2 min par défaut ;
    pour les FFI (10 ou 30 min, 200 s), le modèle doit être intégré sur la pose, sinon la
    forme du transit (entrée, sortie) est mal comparée aux scénarios d'éclipse rasante.
    """
    if factory is None:
        if offline():
            return not_applicable(
                MODULE, TEST, "TRICERATOPS télécharge ses données : réseau requis"
            )
        try:
            from triceratops.triceratops import target
        except Exception:
            return not_applicable(
                MODULE, TEST, "TRICERATOPS non installé (uv sync --extra vetting)"
            )
        factory = target
    if not sectors:
        return not_applicable(MODULE, TEST, "aucun secteur TESS")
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
    except Exception as exc:  # bibliothèque externe : toute erreur rend le test non concluant
        return inconclusive(MODULE, TEST, f"échec de TRICERATOPS : {exc}")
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
