"""Tests for the math binding layer."""

import pytest

from swisseph_rs import SplitDegFlags, math
from swisseph_rs.types import DegreeParts, SiderealMode


class TestNormalization:
    def test_normalize_degrees_positive(self):
        assert math.normalize_degrees(370.0) == pytest.approx(10.0)

    def test_normalize_degrees_negative(self):
        assert math.normalize_degrees(-10.0) == pytest.approx(350.0)

    def test_normalize_radians(self):

        val = math.normalize_radians(7.0)
        assert 0.0 <= val < 6.283185307179587

    def test_mod_2pi(self):
        val = math.mod_2pi(7.0)
        assert 0.0 <= val < 6.283185307179587


class TestDifference:
    def test_diff_degrees_across_zero(self):
        assert math.diff_degrees(10.0, 350.0) == pytest.approx(20.0)

    def test_diff_degrees_norm(self):
        assert math.diff_degrees_norm(10.0, 350.0) == pytest.approx(20.0)

    def test_diff_radians(self):
        val = math.diff_radians(0.1, 6.2)
        assert -3.142 < val < 3.142

    def test_midpoint_degrees(self):
        assert math.midpoint_degrees(10.0, 350.0) == pytest.approx(0.0)

    def test_midpoint_radians(self):
        val = math.midpoint_radians(0.1, 6.2)
        assert 0.0 <= val < 6.283185307179587


class TestCentisecond:
    DEG360 = 360 * 3600 * 100  # 129_600_000

    def test_csnorm(self):
        val = math.csnorm(self.DEG360 + 100)
        assert 0 <= val < self.DEG360

    def test_difcsn(self):
        val = math.difcsn(100, self.DEG360 - 100)
        assert 0 <= val < self.DEG360

    def test_difcs2n(self):
        val = math.difcs2n(100, self.DEG360 - 100)
        assert -(self.DEG360 // 2) <= val < (self.DEG360 // 2)


class TestD2l:
    def test_positive_half_away(self):
        assert math.d2l(2.5) == 3

    def test_negative_half_away(self):
        assert math.d2l(-2.5) == -3


class TestCotrans:
    def test_ecliptic_to_equatorial(self):
        lon, lat, dist = math.cotrans([100.0, 20.0, 1.0], 23.44)
        assert lon == pytest.approx(99.40530006863973, abs=1e-8)
        assert lat == pytest.approx(-3.1140927520555644, abs=1e-8)
        assert dist == pytest.approx(1.0, abs=1e-10)


class TestCartesianPolar:
    def test_round_trip(self):
        cart = (1.0, 0.5, 0.3)
        lon, lat, dist = math.cartesian_to_polar(cart)
        x, y, z = math.polar_to_cartesian([lon, lat, dist])
        assert x == pytest.approx(cart[0], abs=1e-10)
        assert y == pytest.approx(cart[1], abs=1e-10)
        assert z == pytest.approx(cart[2], abs=1e-10)


class TestSplitDegrees:
    def test_basic(self):
        parts = math.split_degrees(123.456, SplitDegFlags(0))
        assert isinstance(parts, DegreeParts)
        assert parts.degrees == 123
        assert parts.minutes == 27
        assert parts.seconds == 21
        assert parts.sign == 1

    def test_zodiacal(self):
        # ZODIACAL = 8: degrees reduced to within-sign (0-29), sign = zodiac index
        parts = math.split_degrees(123.456, SplitDegFlags(8))
        assert parts.degrees == 3  # 123 % 30 = 3
        assert parts.sign == 4  # Leo (0=Ari, 1=Tau, 2=Gem, 3=Can, 4=Leo)


class TestSplitDegreesForMode:
    # Spot values from swisseph-rs 0.3.0: NAKSHATRA splits into 13°20' units;
    # TrueSheoran shifts the input by 3°20' (10° -> start of nakshatra 1).
    def test_none_matches_split_degrees(self):
        f = SplitDegFlags.NAKSHATRA
        assert repr(math.split_degrees_for_mode(10.0, f, None)) == repr(
            math.split_degrees(10.0, f)
        )

    def test_sheoran_shift(self):
        parts = math.split_degrees_for_mode(
            10.0, SplitDegFlags.NAKSHATRA, SiderealMode.TRUE_SHEORAN
        )
        assert isinstance(parts, DegreeParts)
        assert (parts.sign, parts.degrees, parts.minutes) == (1, 0, 0)

    def test_non_sheoran_mode_unshifted(self):
        parts = math.split_degrees_for_mode(
            10.0, SplitDegFlags.NAKSHATRA, SiderealMode.LAHIRI
        )
        assert (parts.sign, parts.degrees) == (0, 10)


class TestFindMaximum:
    def test_returns_tuple(self):
        dx, y = math.find_maximum(1.0, 3.0, 1.0, 1.0)
        assert isinstance(dx, float)
        assert isinstance(y, float)


class TestFindZero:
    def test_has_root(self):
        result = math.find_zero(1.0, -1.0, 1.0, 1.0)
        assert result is not None
        x1, x2 = result
        assert x1 == pytest.approx(-0.2928932188134524, abs=1e-10)
        assert x2 == pytest.approx(-1.7071067811865475, abs=1e-10)

    def test_no_root(self):
        result = math.find_zero(10.0, 10.0, 10.1, 1.0)
        assert result is None


class TestCrossProd:
    def test_orthogonal(self):
        x, y, z = math.cross_prod([1.0, 0.0, 0.0], [0.0, 1.0, 0.0])
        assert z == pytest.approx(1.0)
        assert x == pytest.approx(0.0, abs=1e-15)
        assert y == pytest.approx(0.0, abs=1e-15)


class TestOwenT0s:
    def test_count(self):
        assert len(math.OWEN_T0S) == 5

    def test_first(self):
        assert math.OWEN_T0S[0] == -3392455.5

    def test_immutable(self):
        assert isinstance(math.OWEN_T0S, tuple)


class TestPolyEval:
    def test_linear(self):
        assert math.poly_eval([1.0, 2.0], 3.0) == pytest.approx(7.0)


class TestArmcToMc:
    def test_at_zero(self):
        assert math.armc_to_mc(0.0, 23.44) == pytest.approx(0.0, abs=1e-10)
