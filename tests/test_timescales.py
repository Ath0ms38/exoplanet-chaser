from __future__ import annotations

import numpy as np

from exohunter.timescales import (
    BTJD_OFFSET,
    bjd_tdb_to_btjd,
    bjd_tdb_to_gaia,
    btjd_to_bjd_tdb,
    gaia_to_bjd_tdb,
    julian_year_to_jd,
)

ZP = 2455197.5  # origine DR3 (J2010.0 TCB), utilisée ici seulement comme valeur de test


def test_tdb_minus_tcb_is_about_minus_20_seconds_in_2017() -> None:
    t_gaia = np.array([julian_year_to_jd(2017.5) - ZP])
    bjd_tdb = gaia_to_bjd_tdb(t_gaia, ZP)
    offset_s = (bjd_tdb[0] - (ZP + t_gaia[0])) * 86400.0
    assert -21.0 < offset_s < -19.0


def test_offset_grows_with_time() -> None:
    t = np.array([julian_year_to_jd(2014.6), julian_year_to_jd(2020.0)]) - ZP
    off = (gaia_to_bjd_tdb(t, ZP) - (ZP + t)) * 86400.0
    assert off[1] < off[0]  # TDB − TCB devient plus négatif (≈ −0,49 s/an)
    assert abs((off[1] - off[0]) / 5.4 + 0.489) < 0.01


def test_round_trip_sub_millisecond() -> None:
    t = np.linspace(1660.0, 3670.0, 50)
    back = bjd_tdb_to_gaia(gaia_to_bjd_tdb(t, ZP), ZP)
    assert np.max(np.abs(back - t)) * 86400.0 < 1e-3


def test_btjd() -> None:
    assert bjd_tdb_to_btjd(np.array([2459000.5]))[0] == 2000.5
    assert btjd_to_bjd_tdb(np.array([0.0]))[0] == BTJD_OFFSET
