"""Croisement Gaia DR4 ↔ TIC : fonctions pures (sans réseau ni base).

Deux voies :
- par identifiants (DR4 → DR2 → TIC), prioritaire ;
- par position, après propagation des mouvements propres de J2017.5 (DR4)
  vers J2000 (positions du TIC v8).
Toutes les correspondances plausibles sont gardées ; le statut est
`unique`, `ambiguous` ou `missing`.
"""

from __future__ import annotations

import math
from collections.abc import Sequence
from dataclasses import dataclass

from exohunter.registry.models import Star

MAS_PER_DEG = 3.6e6
EXCLUDED_DISPOSITIONS = {"ARTIFACT", "SPLIT", "DUPLICATE"}


@dataclass(frozen=True)
class TicRow:
    tic_id: int
    ra: float
    dec: float
    gaia_mag: float | None
    gaia_dr2_id: int | None
    disposition: str | None


@dataclass(frozen=True)
class Match:
    tic_id: int | None
    method: str  # "id" ou "position"
    sep_arcsec: float | None
    delta_mag: float | None
    rank: int
    flag: str  # "unique", "ambiguous", "missing"


def propagate(
    ra: float,
    dec: float,
    pmra: float | None,
    pmdec: float | None,
    from_epoch: float,
    to_epoch: float,
) -> tuple[float, float]:
    """Propagation linéaire dans le plan tangent (suffisante sur ~20 ans hors des pôles).

    `pmra` inclut le facteur cos(dec), en mas/an. Sans mouvement propre connu,
    la position est rendue inchangée.
    """
    if pmra is None or pmdec is None or math.isnan(pmra) or math.isnan(pmdec):
        return ra, dec
    dt = to_epoch - from_epoch
    new_dec = dec + pmdec * dt / MAS_PER_DEG
    cosd = math.cos(math.radians(dec))
    new_ra = ra + (pmra * dt / MAS_PER_DEG) / max(cosd, 1e-9)
    return new_ra % 360.0, new_dec


def separation_arcsec(ra1: float, dec1: float, ra2: float, dec2: float) -> float:
    """Séparation angulaire (formule de Vincenty, stable pour les petits angles)."""
    l1, b1, l2, b2 = map(math.radians, (ra1, dec1, ra2, dec2))
    dl = l2 - l1
    num = math.hypot(
        math.cos(b2) * math.sin(dl),
        math.cos(b1) * math.sin(b2) - math.sin(b1) * math.cos(b2) * math.cos(dl),
    )
    den = math.sin(b1) * math.sin(b2) + math.cos(b1) * math.cos(b2) * math.cos(dl)
    return math.degrees(math.atan2(num, den)) * 3600.0


def _usable(row: TicRow) -> bool:
    return (row.disposition or "").strip().upper() not in EXCLUDED_DISPOSITIONS


def _measure(
    star: Star, row: TicRow, gaia_epoch: float, tic_epoch: float
) -> tuple[float, float | None]:
    ra, dec = propagate(star.ra, star.dec, star.pmra, star.pmdec, gaia_epoch, tic_epoch)
    sep = separation_arcsec(ra, dec, row.ra, row.dec)
    dmag = None
    if star.phot_g_mean_mag is not None and row.gaia_mag is not None:
        dmag = star.phot_g_mean_mag - row.gaia_mag
    return sep, dmag


def match_by_id(
    star: Star, tic_rows: Sequence[TicRow], gaia_epoch: float, tic_epoch: float
) -> list[Match]:
    """`tic_rows` : entrées TIC dont l'identifiant DR2 correspond à l'étoile (déjà filtrées)."""
    usable = [r for r in tic_rows if _usable(r)]
    if not usable:
        return [Match(None, "id", None, None, 1, "missing")]
    flag = "unique" if len(usable) == 1 else "ambiguous"
    measured = [(r, *_measure(star, r, gaia_epoch, tic_epoch)) for r in usable]
    measured.sort(key=lambda x: x[1])
    return [
        Match(r.tic_id, "id", sep, dmag, i + 1, flag) for i, (r, sep, dmag) in enumerate(measured)
    ]


def match_by_position(
    star: Star,
    tic_rows: Sequence[TicRow],
    radius_arcsec: float,
    max_delta_mag: float,
    gaia_epoch: float,
    tic_epoch: float,
) -> list[Match]:
    kept: list[tuple[TicRow, float, float | None]] = []
    for row in tic_rows:
        if not _usable(row):
            continue
        sep, dmag = _measure(star, row, gaia_epoch, tic_epoch)
        if sep > radius_arcsec:
            continue
        if dmag is not None and abs(dmag) > max_delta_mag:
            continue
        kept.append((row, sep, dmag))
    if not kept:
        return [Match(None, "position", None, None, 1, "missing")]
    kept.sort(key=lambda x: x[1])
    flag = "unique" if len(kept) == 1 else "ambiguous"
    return [
        Match(r.tic_id, "position", sep, dmag, i + 1, flag) for i, (r, sep, dmag) in enumerate(kept)
    ]


def overall_flag(matches: Sequence[Match]) -> str:
    flags = {m.flag for m in matches}
    if "ambiguous" in flags:
        return "ambiguous"
    if "unique" in flags:
        return "unique"
    return "missing"
