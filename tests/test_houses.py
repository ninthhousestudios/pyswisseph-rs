import pytest

from swisseph_rs import (
    AscMc,
    Body,
    CalcFlags,
    Ephemeris,
    EphemerisConfig,
    HouseResult,
    HouseSystem,
)
from swisseph_rs.houses import house_pos, houses_armc

J2000 = 2451545.0
LONDON_LAT = 51.5
LONDON_LON = 0.0


# ---------------------------------------------------------------------------
# Ephemeris.houses() — Placidus spot values
# ---------------------------------------------------------------------------


def test_houses_placidus_cusps():
    eph = Ephemeris(EphemerisConfig())
    r = eph.houses(J2000, LONDON_LAT, LONDON_LON, HouseSystem.PLACIDUS)
    assert isinstance(r, HouseResult)
    assert abs(r.cusps[1] - 24.287305086198067) < 1e-6
    assert abs(r.cusps[10] - 279.61108780028457) < 1e-6


def test_houses_placidus_ascmc():
    eph = Ephemeris(EphemerisConfig())
    r = eph.houses(J2000, LONDON_LAT, LONDON_LON, HouseSystem.PLACIDUS)
    assert isinstance(r.ascmc, AscMc)
    assert abs(r.ascmc.ascendant - 24.287305086198067) < 1e-6
    assert abs(r.ascmc.mc - 279.61108780028457) < 1e-6
    assert abs(r.ascmc.armc - 280.457072438026) < 1e-6
    assert abs(r.ascmc.vertex - 188.47110559952188) < 1e-6


def test_houses_cusps_length():
    eph = Ephemeris(EphemerisConfig())
    r = eph.houses(J2000, LONDON_LAT, LONDON_LON, HouseSystem.PLACIDUS)
    assert len(r.cusps) == 37
    assert len(r.cusp_speeds) == 37


# ---------------------------------------------------------------------------
# Ephemeris.houses() — Whole Sign spot values
# ---------------------------------------------------------------------------


def test_houses_whole_sign():
    eph = Ephemeris(EphemerisConfig())
    r = eph.houses(J2000, LONDON_LAT, LONDON_LON, HouseSystem.WHOLE_SIGN)
    assert abs(r.cusps[1] - 0.0) < 1e-6
    assert abs(r.cusps[2] - 30.0) < 1e-6
    assert abs(r.cusps[3] - 60.0) < 1e-6


# ---------------------------------------------------------------------------
# Ephemeris.houses() — Koch spot values
# ---------------------------------------------------------------------------


def test_houses_koch():
    eph = Ephemeris(EphemerisConfig())
    r = eph.houses(J2000, LONDON_LAT, LONDON_LON, HouseSystem.KOCH)
    assert abs(r.cusps[1] - 24.287305086198067) < 1e-6


# ---------------------------------------------------------------------------
# Ephemeris.houses() — Gauquelin (36 cusps)
# ---------------------------------------------------------------------------


def test_houses_gauquelin_36_cusps():
    eph = Ephemeris(EphemerisConfig())
    r = eph.houses(J2000, LONDON_LAT, LONDON_LON, HouseSystem.GAUQUELIN)
    assert abs(r.cusps[1] - 24.287305086198067) < 1e-6
    assert abs(r.cusps[36] - 40.21742011720177) < 1e-6


# ---------------------------------------------------------------------------
# Ephemeris.houses_ex2() — speeds populated
# ---------------------------------------------------------------------------


def test_houses_ex2_cusp_speeds():
    eph = Ephemeris(EphemerisConfig())
    r = eph.houses_ex2(
        J2000, CalcFlags(0), LONDON_LAT, LONDON_LON, HouseSystem.PLACIDUS
    )
    assert isinstance(r, HouseResult)
    assert abs(r.cusp_speeds[1] - 789.3094943560917) < 1e-3
    assert isinstance(r.ascmc_speeds, AscMc)
    assert abs(r.ascmc_speeds.ascendant - 789.3094943560917) < 1e-3


# ---------------------------------------------------------------------------
# Ephemeris.houses_ex() — same result as houses_ex2
# ---------------------------------------------------------------------------


def test_houses_ex_matches_ex2():
    eph = Ephemeris(EphemerisConfig())
    r_ex = eph.houses_ex(
        J2000, CalcFlags(0), LONDON_LAT, LONDON_LON, HouseSystem.PLACIDUS
    )
    r_ex2 = eph.houses_ex2(
        J2000, CalcFlags(0), LONDON_LAT, LONDON_LON, HouseSystem.PLACIDUS
    )
    assert r_ex.cusps[1] == r_ex2.cusps[1]
    assert r_ex.ascmc.ascendant == r_ex2.ascmc.ascendant


# ---------------------------------------------------------------------------
# AscMc.as_array()
# ---------------------------------------------------------------------------


def test_ascmc_as_array():
    eph = Ephemeris(EphemerisConfig())
    r = eph.houses(J2000, LONDON_LAT, LONDON_LON, HouseSystem.PLACIDUS)
    arr = r.ascmc.as_array()
    assert isinstance(arr, list)
    assert len(arr) == 8
    assert arr[0] == r.ascmc.ascendant
    assert arr[1] == r.ascmc.mc
    assert arr[2] == r.ascmc.armc


# ---------------------------------------------------------------------------
# house_pos free function
# ---------------------------------------------------------------------------


def test_house_pos():
    eph = Ephemeris(EphemerisConfig())
    r = eph.houses(J2000, LONDON_LAT, LONDON_LON, HouseSystem.PLACIDUS)
    pos = house_pos(r.ascmc.armc, LONDON_LAT, 23.44, HouseSystem.PLACIDUS, [280.0, 0.0])
    assert isinstance(pos, float)
    assert abs(pos - 10.021953100095265) < 1e-6


def test_house_pos_sundec_optional():
    eph = Ephemeris(EphemerisConfig())
    r = eph.houses(J2000, LONDON_LAT, LONDON_LON, HouseSystem.PLACIDUS)
    pos = house_pos(r.ascmc.armc, LONDON_LAT, 23.44, HouseSystem.PLACIDUS, [280.0, 0.0])
    assert 1.0 <= pos <= 13.0


# ---------------------------------------------------------------------------
# houses_armc free function
# ---------------------------------------------------------------------------


def test_houses_armc():
    eph = Ephemeris(EphemerisConfig())
    r = eph.houses(J2000, LONDON_LAT, LONDON_LON, HouseSystem.PLACIDUS)
    ra = houses_armc(r.ascmc.armc, LONDON_LAT, 23.44, HouseSystem.PLACIDUS)
    assert isinstance(ra, HouseResult)
    assert abs(ra.cusps[1] - 24.290650458905073) < 1e-6


# ---------------------------------------------------------------------------
# gauquelin_sector (geometric, imeth=0)
# ---------------------------------------------------------------------------


def test_gauquelin_sector_geometric():
    eph = Ephemeris(EphemerisConfig())
    gs = eph.gauquelin_sector(
        J2000, Body.SUN, None, CalcFlags(0), 0, [0.0, LONDON_LAT, 0.0], 0.0, 0.0
    )
    assert isinstance(gs, float)
    assert abs(gs - 9.871873208343288) < 1e-6


def test_gauquelin_sector_invalid_imeth():
    from swisseph_rs.errors import CError

    eph = Ephemeris(EphemerisConfig())
    with pytest.raises(CError):
        eph.gauquelin_sector(
            J2000, Body.SUN, None, CalcFlags(0), 99, [0.0, 51.5, 0.0], 0.0, 0.0
        )


# ---------------------------------------------------------------------------
# Top-level re-exports
# ---------------------------------------------------------------------------


def test_top_level_reexports():
    import swisseph_rs

    assert swisseph_rs.AscMc is AscMc
    assert swisseph_rs.HouseResult is HouseResult


def test_submodule_reexports():
    from swisseph_rs.houses import AscMc as A
    from swisseph_rs.houses import HouseResult as H

    assert A is AscMc
    assert H is HouseResult


# ---------------------------------------------------------------------------
# Repr
# ---------------------------------------------------------------------------


def test_ascmc_repr():
    eph = Ephemeris(EphemerisConfig())
    r = eph.houses(J2000, LONDON_LAT, LONDON_LON, HouseSystem.PLACIDUS)
    s = repr(r.ascmc)
    assert "AscMc" in s
    assert "ascendant" in s


def test_house_result_repr():
    eph = Ephemeris(EphemerisConfig())
    r = eph.houses(J2000, LONDON_LAT, LONDON_LON, HouseSystem.PLACIDUS)
    s = repr(r)
    assert "HouseResult" in s
