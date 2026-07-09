"""Tests for the azalt binding layer (free functions + Ephemeris methods)."""

import pytest

from swisseph_rs import Ephemeris, EphemerisConfig, azalt

J2000 = 2451545.0
ZURICH = [8.55, 47.37, 400.0]


# ---------------------------------------------------------------------------
# Refraction
# ---------------------------------------------------------------------------


class TestRefrac:
    def test_true_to_app(self):
        val = azalt.refrac(10.0, 1013.25, 15.0, azalt.RefracDir.TRUE_TO_APP)
        assert val == pytest.approx(10.088848271817637, abs=1e-8)

    def test_app_to_true_round_trip(self):
        app = azalt.refrac(10.0, 1013.25, 15.0, azalt.RefracDir.TRUE_TO_APP)
        back = azalt.refrac(app, 1013.25, 15.0, azalt.RefracDir.APP_TO_TRUE)
        assert back == pytest.approx(10.0, abs=0.01)


class TestRefracExtended:
    def test_returns_five_floats(self):
        result = azalt.refrac_extended(
            10.0, 400.0, 1013.25, 15.0, 0.0065, azalt.RefracDir.TRUE_TO_APP
        )
        assert isinstance(result, tuple)
        assert len(result) == 5
        for v in result:
            assert isinstance(v, float)


# ---------------------------------------------------------------------------
# Free azalt / azalt_rev
# ---------------------------------------------------------------------------


class TestFreeAzalt:
    def test_returns_three_floats(self):
        result = azalt.azalt(
            azalt.AzAltDir.ECL_TO_HOR,
            0.0,
            23.44,
            ZURICH,
            1013.25,
            15.0,
            0.0065,
            [100.0, 20.0],
        )
        assert isinstance(result, tuple)
        assert len(result) == 3


class TestFreeAzaltRev:
    def test_returns_two_floats(self):
        result = azalt.azalt_rev(
            azalt.HorDir.HOR_TO_ECL,
            0.0,
            23.44,
            47.37,
            [180.0, 45.0],
        )
        assert isinstance(result, tuple)
        assert len(result) == 2


# ---------------------------------------------------------------------------
# Ephemeris methods
# ---------------------------------------------------------------------------


class TestEphemerisAzalt:
    def test_spot_value(self):
        eph = Ephemeris(EphemerisConfig())
        az, true_alt, app_alt = eph.azalt(
            J2000,
            azalt.AzAltDir.ECL_TO_HOR,
            ZURICH,
            1013.25,
            15.0,
            0.0065,
            [100.0, 20.0],
        )
        assert az == pytest.approx(184.47046806109626, abs=1e-6)
        assert true_alt == pytest.approx(0.5228678484763677, abs=1e-6)
        assert app_alt == pytest.approx(0.9289042228735109, abs=1e-6)

    def test_refraction_makes_apparent_higher(self):
        eph = Ephemeris(EphemerisConfig())
        _, true_alt, app_alt = eph.azalt(
            J2000,
            azalt.AzAltDir.ECL_TO_HOR,
            ZURICH,
            1013.25,
            15.0,
            0.0065,
            [100.0, 20.0],
        )
        assert app_alt >= true_alt


class TestEphemerisAzaltRev:
    def test_round_trip(self):
        eph = Ephemeris(EphemerisConfig())
        az, true_alt, _ = eph.azalt(
            J2000,
            azalt.AzAltDir.ECL_TO_HOR,
            ZURICH,
            1013.25,
            15.0,
            0.0065,
            [100.0, 20.0],
        )
        lon, lat = eph.azalt_rev(
            J2000,
            azalt.HorDir.HOR_TO_ECL,
            ZURICH,
            [az, true_alt],
        )
        assert lon == pytest.approx(100.0, abs=1e-6)
        assert lat == pytest.approx(20.0, abs=1e-6)


# ---------------------------------------------------------------------------
# Direction enum repr
# ---------------------------------------------------------------------------


class TestEnumRepr:
    def test_refrac_dir_repr(self):
        assert "TRUE_TO_APP" in repr(azalt.RefracDir.TRUE_TO_APP)

    def test_azalt_dir_repr(self):
        assert "ECL_TO_HOR" in repr(azalt.AzAltDir.ECL_TO_HOR)

    def test_hor_dir_repr(self):
        assert "HOR_TO_ECL" in repr(azalt.HorDir.HOR_TO_ECL)
