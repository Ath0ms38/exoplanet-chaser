"""Registry objects (module 2)."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Star:
    star_id: str
    gaia_dr4_id: int
    ra: float  # degrees, J2017.5
    dec: float
    pmra: float | None  # mas/yr, includes cos(dec)
    pmdec: float | None
    parallax: float | None
    phot_g_mean_mag: float | None


@dataclass(frozen=True)
class Ephemeris:
    period: float | None  # days
    t0: float | None  # BJD_TDB
    depth: float | None
    duration: float | None  # days


@dataclass(frozen=True)
class Candidate:
    cand_id: str
    star_id: str
    campaign: str
    source_ref: str
    ephemeris: Ephemeris
    status: str
