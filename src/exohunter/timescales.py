"""Conversions d'échelles de temps (règle 9).

Gaia date ses mesures en TCB, au barycentre du système solaire, comptées en jours
depuis une origine (DR3 : JD 2455197,5 TCB ; DR4 : `gaia.time_zero_point_jd`,
À VÉRIFIER). TESS utilise BTJD = BJD_TDB − 2457000. Tout le pipeline stocke
des BJD_TDB. TDB − TCB ≈ −20 s sur la période 2014–2020.
"""

from __future__ import annotations

import numpy as np
import numpy.typing as npt
from astropy.time import Time

BTJD_OFFSET = 2457000.0

FloatArray = npt.NDArray[np.float64]


def gaia_to_bjd_tdb(t_gaia: npt.ArrayLike, zero_point_jd: float) -> FloatArray:
    """Dates Gaia (jours depuis `zero_point_jd`, TCB barycentrique) → BJD_TDB."""
    t = np.asarray(t_gaia, dtype=np.float64)
    # Deux composantes (entier + fraction) pour garder la précision sub-milliseconde.
    tcb = Time(np.full_like(t, zero_point_jd), t, format="jd", scale="tcb")
    tdb = tcb.tdb
    return np.asarray(tdb.jd1, dtype=np.float64) + np.asarray(tdb.jd2, dtype=np.float64)


def bjd_tdb_to_gaia(bjd_tdb: npt.ArrayLike, zero_point_jd: float) -> FloatArray:
    """Inverse de `gaia_to_bjd_tdb`."""
    jd = np.asarray(bjd_tdb, dtype=np.float64)
    tcb = Time(jd, format="jd", scale="tdb").tcb
    return (np.asarray(tcb.jd1, dtype=np.float64) - zero_point_jd) + np.asarray(
        tcb.jd2, dtype=np.float64
    )


def bjd_tdb_to_btjd(bjd_tdb: npt.ArrayLike) -> FloatArray:
    return np.asarray(bjd_tdb, dtype=np.float64) - BTJD_OFFSET


def btjd_to_bjd_tdb(btjd: npt.ArrayLike) -> FloatArray:
    return np.asarray(btjd, dtype=np.float64) + BTJD_OFFSET


def julian_year_to_jd(year: float) -> float:
    """Époque julienne (ex. 2017.5) → JD."""
    return 2451545.0 + (year - 2000.0) * 365.25
