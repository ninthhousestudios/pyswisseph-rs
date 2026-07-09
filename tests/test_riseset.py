import pytest

from swisseph_rs import (
    Body,
    CalcFlags,
    CalendarType,
    Ephemeris,
    EphemerisConfig,
    RiseSetFlags,
    RiseSetResult,
)
from swisseph_rs.date import julday
from swisseph_rs.errors import CircumpolarBody


@pytest.fixture
def eph():
    return Ephemeris(EphemerisConfig())


SWIEPH = CalcFlags(2)
RISE = RiseSetFlags(1)
SET = RiseSetFlags(2)
MTRANSIT = RiseSetFlags(4)

JD_J2000 = 2451545.0
LONDON = (-0.1278, 51.5074, 0.0)


# ---------------------------------------------------------------------------
# rise_trans — sunrise / sunset
# ---------------------------------------------------------------------------


class TestRiseTrans:
    def test_sunrise_london_j2000(self, eph):
        r = eph.rise_trans(
            JD_J2000, Body.SUN, None, SWIEPH, RISE, LONDON, 1013.25, 10.0
        )
        assert isinstance(r, RiseSetResult)
        assert r.time == pytest.approx(2451545.8375522913, abs=1e-4)
        assert r.time > JD_J2000

    def test_sunset_london_j2000(self, eph):
        r = eph.rise_trans(JD_J2000, Body.SUN, None, SWIEPH, SET, LONDON, 1013.25, 10.0)
        assert r.time == pytest.approx(2451545.16778644, abs=1e-4)

    def test_moonrise(self, eph):
        r = eph.rise_trans(
            JD_J2000, Body.MOON, None, SWIEPH, RISE, LONDON, 1013.25, 10.0
        )
        assert r.time == pytest.approx(2451545.656810881, abs=1e-4)

    def test_meridian_transit(self, eph):
        r = eph.rise_trans(
            JD_J2000, Body.SUN, None, SWIEPH, MTRANSIT, LONDON, 1013.25, 10.0
        )
        assert r.time == pytest.approx(2451545.0026374646, abs=1e-4)

    def test_sunrise_before_sunset(self, eph):
        rise = eph.rise_trans(
            JD_J2000, Body.SUN, None, SWIEPH, RISE, LONDON, 1013.25, 10.0
        )
        sset = eph.rise_trans(
            rise.time, Body.SUN, None, SWIEPH, SET, LONDON, 1013.25, 10.0
        )
        assert sset.time > rise.time

    def test_repr(self, eph):
        r = eph.rise_trans(
            JD_J2000, Body.SUN, None, SWIEPH, RISE, LONDON, 1013.25, 10.0
        )
        assert "RiseSetResult" in repr(r)

    def test_frozen(self, eph):
        r = eph.rise_trans(
            JD_J2000, Body.SUN, None, SWIEPH, RISE, LONDON, 1013.25, 10.0
        )
        with pytest.raises(AttributeError):
            r.time = 0.0


# ---------------------------------------------------------------------------
# rise_trans_true_hor
# ---------------------------------------------------------------------------


class TestRiseTransTrueHor:
    def test_sunrise_zero_horizon(self, eph):
        r = eph.rise_trans_true_hor(
            JD_J2000, Body.SUN, None, SWIEPH, RISE, LONDON, 1013.25, 10.0, 0.0
        )
        assert r.time == pytest.approx(2451545.837552309, abs=1e-4)

    def test_elevated_horizon_delays_sunrise(self, eph):
        normal = eph.rise_trans_true_hor(
            JD_J2000, Body.SUN, None, SWIEPH, RISE, LONDON, 1013.25, 10.0, 0.0
        )
        elevated = eph.rise_trans_true_hor(
            JD_J2000, Body.SUN, None, SWIEPH, RISE, LONDON, 1013.25, 10.0, 5.0
        )
        assert elevated.time > normal.time
        assert elevated.time == pytest.approx(2451545.8701326847, abs=1e-4)


# ---------------------------------------------------------------------------
# Circumpolar error
# ---------------------------------------------------------------------------


class TestCircumpolar:
    def test_sun_at_north_pole_summer(self, eph):
        jd_summer = julday(2024, 6, 21, 12.0, int(CalendarType.GREGORIAN))
        north_pole = (0.0, 89.0, 0.0)
        with pytest.raises(CircumpolarBody):
            eph.rise_trans(
                jd_summer, Body.SUN, None, SWIEPH, SET, north_pole, 1013.25, 10.0
            )

    def test_circumpolar_true_hor(self, eph):
        jd_summer = julday(2024, 6, 21, 12.0, int(CalendarType.GREGORIAN))
        north_pole = (0.0, 89.0, 0.0)
        with pytest.raises(CircumpolarBody):
            eph.rise_trans_true_hor(
                jd_summer, Body.SUN, None, SWIEPH, SET, north_pole, 1013.25, 10.0, 0.0
            )


# ---------------------------------------------------------------------------
# Imports
# ---------------------------------------------------------------------------


class TestImports:
    def test_top_level_reexport(self):
        import swisseph_rs

        assert hasattr(swisseph_rs, "RiseSetResult")

    def test_ephemeris_submodule(self):
        from swisseph_rs.ephemeris import RiseSetResult

        assert RiseSetResult is not None
