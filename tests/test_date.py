"""Tests for the date/time binding layer."""

import pytest

from swisseph_rs import Ephemeris, EphemerisConfig, date, errors, sidereal_time
from swisseph_rs.types import UtcComponents, UtcToJd

GREGORIAN = 1
JULIAN = 0
J2000 = 2451545.0


@pytest.fixture()
def eph():
    return Ephemeris(EphemerisConfig())


# ---------------------------------------------------------------------------
# julday (tracer bullet, kept for completeness)
# ---------------------------------------------------------------------------


def test_julday_j2000():
    assert date.julday(2000, 1, 1, 12.0, GREGORIAN) == J2000


# ---------------------------------------------------------------------------
# revjul
# ---------------------------------------------------------------------------


class TestRevjul:
    def test_j2000_gregorian(self):
        year, month, day, hour = date.revjul(J2000, GREGORIAN)
        assert (year, month, day) == (2000, 1, 1)
        assert hour == pytest.approx(12.0)

    def test_round_trip(self):
        jd = date.julday(1985, 7, 15, 6.5, GREGORIAN)
        year, month, day, hour = date.revjul(jd, GREGORIAN)
        assert (year, month, day) == (1985, 7, 15)
        assert hour == pytest.approx(6.5, abs=1e-6)

    def test_julian_calendar(self):
        jd = date.julday(-4712, 1, 1, 12.0, JULIAN)
        year, month, day, hour = date.revjul(jd, JULIAN)
        assert (year, month, day) == (-4712, 1, 1)
        assert hour == pytest.approx(12.0)


# ---------------------------------------------------------------------------
# date_conversion
# ---------------------------------------------------------------------------


class TestDateConversion:
    def test_valid_date(self):
        jd = date.date_conversion(2000, 1, 1, 12.0, GREGORIAN)
        assert jd == J2000

    def test_invalid_date_raises(self):
        with pytest.raises(errors.InvalidDate) as exc_info:
            date.date_conversion(2000, 2, 30, 0.0, GREGORIAN)
        e = exc_info.value
        assert e.year == 2000
        assert e.month == 2

    def test_feb_29_leap_year(self):
        jd = date.date_conversion(2000, 2, 29, 0.0, GREGORIAN)
        assert isinstance(jd, float)

    def test_feb_29_non_leap_raises(self):
        with pytest.raises(errors.InvalidDate):
            date.date_conversion(2001, 2, 29, 0.0, GREGORIAN)


# ---------------------------------------------------------------------------
# day_of_week
# ---------------------------------------------------------------------------


class TestDayOfWeek:
    def test_j2000_saturday(self):
        assert date.day_of_week(J2000) == 5

    def test_returns_int(self):
        assert isinstance(date.day_of_week(J2000), int)

    def test_range(self):
        for offset in range(7):
            dow = date.day_of_week(J2000 + offset)
            assert 0 <= dow <= 6


# ---------------------------------------------------------------------------
# utc_time_zone
# ---------------------------------------------------------------------------


class TestUtcTimeZone:
    def test_shift_west(self):
        utc = UtcComponents(2000, 1, 1, 12, 0, 0.0)
        result = date.utc_time_zone(utc, -5.0)
        assert result.hour == 17
        assert result.day == 1

    def test_shift_east_rollover(self):
        utc = UtcComponents(2000, 1, 1, 2, 0, 0.0)
        result = date.utc_time_zone(utc, 5.0)
        assert result.hour == 21
        assert result.day == 31
        assert result.month == 12
        assert result.year == 1999

    def test_returns_utc_components(self):
        utc = UtcComponents(2000, 1, 1, 12, 0, 0.0)
        result = date.utc_time_zone(utc, 0.0)
        assert isinstance(result, UtcComponents)


# ---------------------------------------------------------------------------
# utc_to_jd
# ---------------------------------------------------------------------------


class TestUtcToJd:
    def test_basic(self, eph):
        utc = UtcComponents(2000, 1, 1, 12, 0, 0.0)
        result = date.utc_to_jd(utc, GREGORIAN, eph)
        assert isinstance(result, UtcToJd)
        assert result.tt == pytest.approx(2451545.0007428704, abs=1e-8)
        assert result.ut1 == pytest.approx(2451545.00000411, abs=1e-8)

    def test_tt_gt_ut1(self, eph):
        utc = UtcComponents(2000, 1, 1, 12, 0, 0.0)
        result = date.utc_to_jd(utc, GREGORIAN, eph)
        assert result.tt > result.ut1

    def test_invalid_date_raises(self, eph):
        utc = UtcComponents(2000, 2, 30, 0, 0, 0.0)
        with pytest.raises(errors.InvalidDate):
            date.utc_to_jd(utc, GREGORIAN, eph)

    def test_invalid_time_raises(self, eph):
        utc = UtcComponents(2000, 1, 1, 25, 0, 0.0)
        with pytest.raises(errors.InvalidTime) as exc_info:
            date.utc_to_jd(utc, GREGORIAN, eph)
        assert exc_info.value.hour == 25

    def test_leap_second(self, eph):
        utc = UtcComponents(2016, 12, 31, 23, 59, 60.5)
        result = date.utc_to_jd(utc, GREGORIAN, eph)
        assert result.tt == pytest.approx(2457754.500794954, abs=1e-8)

    def test_invalid_leap_second_raises(self, eph):
        utc = UtcComponents(2000, 6, 30, 23, 59, 60.5)
        with pytest.raises(errors.InvalidLeapSecond) as exc_info:
            date.utc_to_jd(utc, GREGORIAN, eph)
        assert exc_info.value.year == 2000


# ---------------------------------------------------------------------------
# jdet_to_utc / jdut1_to_utc — round-trip
# ---------------------------------------------------------------------------


class TestJdetToUtc:
    def test_round_trip(self, eph):
        utc = UtcComponents(2000, 1, 1, 12, 0, 0.0)
        jd = date.utc_to_jd(utc, GREGORIAN, eph)
        back = date.jdet_to_utc(jd.tt, GREGORIAN, eph)
        assert back.year == 2000
        assert back.month == 1
        assert back.day == 1
        assert back.hour == 12
        assert back.minute == 0
        assert back.second == pytest.approx(0.0, abs=1e-6)

    def test_leap_second_round_trip(self, eph):
        utc = UtcComponents(2016, 12, 31, 23, 59, 60.5)
        jd = date.utc_to_jd(utc, GREGORIAN, eph)
        back = date.jdet_to_utc(jd.tt, GREGORIAN, eph)
        assert back.year == 2016
        assert back.month == 12
        assert back.day == 31
        assert back.hour == 23
        assert back.minute == 59
        assert back.second == pytest.approx(60.5, abs=1e-3)


class TestJdut1ToUtc:
    def test_round_trip(self, eph):
        utc = UtcComponents(2000, 1, 1, 12, 0, 0.0)
        jd = date.utc_to_jd(utc, GREGORIAN, eph)
        back = date.jdut1_to_utc(jd.ut1, GREGORIAN, eph)
        assert back.year == 2000
        assert back.month == 1
        assert back.day == 1
        assert back.hour == 12
        assert back.second == pytest.approx(0.0, abs=1e-6)


# ---------------------------------------------------------------------------
# LEAP_SECONDS constant
# ---------------------------------------------------------------------------


class TestLeapSeconds:
    def test_count(self):
        assert len(date.LEAP_SECONDS) == 27

    def test_first(self):
        assert date.LEAP_SECONDS[0] == 19720630

    def test_last(self):
        assert date.LEAP_SECONDS[-1] == 20161231

    def test_immutable(self):
        assert isinstance(date.LEAP_SECONDS, tuple)


# ---------------------------------------------------------------------------
# Ephemeris time methods
# ---------------------------------------------------------------------------


class TestTimeEqu:
    def test_j2000(self, eph):
        val = eph.time_equ(J2000)
        assert val == pytest.approx(-0.002281427250049875, abs=1e-8)

    def test_returns_float(self, eph):
        assert isinstance(eph.time_equ(J2000), float)


class TestLmtToLat:
    def test_zero_longitude(self, eph):
        val = eph.lmt_to_lat(J2000, 0.0)
        assert val == pytest.approx(2451544.9977185726, abs=1e-8)

    def test_returns_float(self, eph):
        assert isinstance(eph.lmt_to_lat(J2000, 0.0), float)


class TestLatToLmt:
    def test_zero_longitude(self, eph):
        val = eph.lat_to_lmt(J2000, 0.0)
        assert val == pytest.approx(2451545.00228218, abs=1e-6)

    def test_round_trip_at_greenwich(self, eph):
        lat = eph.lmt_to_lat(J2000, 0.0)
        lmt = eph.lat_to_lmt(lat, 0.0)
        assert lmt == pytest.approx(J2000, abs=1e-8)


# ---------------------------------------------------------------------------
# Sidereal time
# ---------------------------------------------------------------------------


class TestSiderealTime:
    def test_j2000(self):
        cfg = EphemerisConfig()
        val = sidereal_time.sidereal_time(J2000, cfg)
        assert val == pytest.approx(18.697138162535065, abs=1e-8)

    def test_returns_float(self):
        cfg = EphemerisConfig()
        assert isinstance(sidereal_time.sidereal_time(J2000, cfg), float)

    def test_range(self):
        cfg = EphemerisConfig()
        val = sidereal_time.sidereal_time(J2000, cfg)
        assert 0.0 <= val < 24.0


class TestSiderealTime0:
    def test_j2000(self):
        cfg = EphemerisConfig()
        val = sidereal_time.sidereal_time0(J2000, 23.44, 0.001, cfg)
        assert val == pytest.approx(18.69743603284781, abs=1e-8)

    def test_range(self):
        cfg = EphemerisConfig()
        val = sidereal_time.sidereal_time0(J2000, 23.44, 0.001, cfg)
        assert 0.0 <= val < 24.0
