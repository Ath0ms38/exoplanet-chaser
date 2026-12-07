"""Time-scale conversions (rule 9).

Gaia dates its measurements in TCB, at the solar-system barycentre, counted in days
from an origin (DR3 and DR4: JD 2455197.5 TCB, `gaia.time_zero_point_jd`; for DR4 confirmed by
Binnenfeld et al. 2026, Sect. 2: epochs "expressed as BJD(TCB) − 2455197.5 d"). TESS uses BTJD = BJD_TDB − 2457000. The whole pipeline stores
BJD_TDB. TDB − TCB ≈ −20 s over the 2014–2020 period.
"""

from __future__ import annotations

import numpy as np
import numpy.typing as npt
from astropy.time import Time

BTJD_OFFSET = 2457000.0

FloatArray = npt.NDArray[np.float64]


def gaia_to_bjd_tdb(t_gaia: npt.ArrayLike, zero_point_jd: float) -> FloatArray:
    """Gaia dates (days since `zero_point_jd`, barycentric TCB) → BJD_TDB."""
    t = np.asarray(t_gaia, dtype=np.float64)
    # Two components (integer + fraction) to keep sub-millisecond precision.
    tcb = Time(np.full_like(t, zero_point_jd), t, format="jd", scale="tcb")
    tdb = tcb.tdb
    return np.asarray(tdb.jd1, dtype=np.float64) + np.asarray(tdb.jd2, dtype=np.float64)


def bjd_tdb_to_gaia(bjd_tdb: npt.ArrayLike, zero_point_jd: float) -> FloatArray:
    """Inverse of `gaia_to_bjd_tdb`."""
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
    """Julian epoch (e.g. 2017.5) → JD."""
    return 2451545.0 + (year - 2000.0) * 365.25
