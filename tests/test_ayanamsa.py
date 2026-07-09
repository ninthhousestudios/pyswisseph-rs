"""Tests for the ayanamsa binding layer (Ephemeris methods + free functions)."""

import pytest

from swisseph_rs import (
    AstroModels,
    CalcFlags,
    Ephemeris,
    EphemerisConfig,
    SiderealMode,
    ayanamsa,
    errors,
)

J2000 = 2451545.0
FLAGS_EMPTY = CalcFlags(0)

FIXED_STAR_MODES = frozenset(
    {
        SiderealMode.GAL_CENT_0_SAG,
        SiderealMode.TRUE_CITRA,
        SiderealMode.TRUE_REVATI,
        SiderealMode.TRUE_PUSHYA,
        SiderealMode.GAL_CENT_RGILBRAND,
        SiderealMode.GAL_EQU_IAU1958,
        SiderealMode.GAL_EQU_TRUE,
        SiderealMode.GAL_EQU_MULA,
        SiderealMode.TRUE_MULA,
        SiderealMode.GAL_CENT_MULA_WILHELM,
        SiderealMode.TRUE_SHEORAN,
        SiderealMode.GAL_CENT_COCHRANE,
    }
)


def _eph(mode):
    return Ephemeris(EphemerisConfig(sidereal_mode=mode))


# ---------------------------------------------------------------------------
# Ephemeris methods — spot values
# ---------------------------------------------------------------------------


class TestEphemerisGetAyanamsaEx:
    def test_lahiri(self):
        val = _eph(SiderealMode.LAHIRI).get_ayanamsa_ex(J2000, FLAGS_EMPTY)
        assert val == pytest.approx(23.853222456319372, abs=1e-8)

    def test_fagan_bradley(self):
        val = _eph(SiderealMode.FAGAN_BRADLEY).get_ayanamsa_ex(J2000, FLAGS_EMPTY)
        assert val == pytest.approx(24.736430097045456, abs=1e-8)

    def test_krishnamurti(self):
        val = _eph(SiderealMode.KRISHNAMURTI).get_ayanamsa_ex(J2000, FLAGS_EMPTY)
        assert val == pytest.approx(23.756370142936987, abs=1e-8)

    def test_returns_float(self):
        val = _eph(SiderealMode.LAHIRI).get_ayanamsa_ex(J2000, FLAGS_EMPTY)
        assert isinstance(val, float)


class TestEphemerisGetAyanamsa:
    def test_lahiri(self):
        val = _eph(SiderealMode.LAHIRI).get_ayanamsa(J2000)
        assert val == pytest.approx(23.8570923254552, abs=1e-8)

    def test_fagan_bradley(self):
        val = _eph(SiderealMode.FAGAN_BRADLEY).get_ayanamsa(J2000)
        assert val == pytest.approx(24.740299966181283, abs=1e-8)


class TestEphemerisGetAyanamsaUt:
    def test_lahiri(self):
        val = _eph(SiderealMode.LAHIRI).get_ayanamsa_ut(J2000, FLAGS_EMPTY)
        assert val == pytest.approx(23.853222486029065, abs=1e-8)

    def test_differs_from_tt(self):
        eph = _eph(SiderealMode.LAHIRI)
        tt_val = eph.get_ayanamsa_ex(J2000, FLAGS_EMPTY)
        ut_val = eph.get_ayanamsa_ut(J2000, FLAGS_EMPTY)
        assert tt_val != ut_val


class TestEphemerisGetAyanamsaExWithConfig:
    def test_config_override(self):
        eph = _eph(SiderealMode.LAHIRI)
        cfg_fb = EphemerisConfig(sidereal_mode=SiderealMode.FAGAN_BRADLEY)
        val = eph.get_ayanamsa_ex_with_config(J2000, FLAGS_EMPTY, cfg_fb)
        fb_direct = _eph(SiderealMode.FAGAN_BRADLEY).get_ayanamsa_ex(J2000, FLAGS_EMPTY)
        assert val == pytest.approx(fb_direct, abs=1e-12)


# ---------------------------------------------------------------------------
# User sidereal mode — custom parameters round-trip
# ---------------------------------------------------------------------------


class TestUserMode:
    def test_round_trip(self):
        cfg = EphemerisConfig(
            sidereal_mode=SiderealMode.USER,
            sidereal_t0=2415020.0,
            sidereal_ayan_t0=22.46,
        )
        eph = Ephemeris(cfg)
        val = eph.get_ayanamsa(J2000)
        assert val == pytest.approx(23.856580999554467, abs=1e-8)

    def test_different_params_differ(self):
        cfg_a = EphemerisConfig(
            sidereal_mode=SiderealMode.USER,
            sidereal_t0=2415020.0,
            sidereal_ayan_t0=22.46,
        )
        cfg_b = EphemerisConfig(
            sidereal_mode=SiderealMode.USER,
            sidereal_t0=2415020.0,
            sidereal_ayan_t0=23.0,
        )
        val_a = Ephemeris(cfg_a).get_ayanamsa(J2000)
        val_b = Ephemeris(cfg_b).get_ayanamsa(J2000)
        assert val_a != val_b


# ---------------------------------------------------------------------------
# All sidereal modes — callable or correct error
# ---------------------------------------------------------------------------


ALL_MODES = [SiderealMode(i) for i in range(47)]


class TestAllModes:
    @pytest.mark.parametrize(
        "mode", [m for m in ALL_MODES if m not in FIXED_STAR_MODES]
    )
    def test_non_fixstar_modes_return_float(self, mode):
        val = _eph(mode).get_ayanamsa(J2000)
        assert isinstance(val, float)

    @pytest.mark.parametrize("mode", [m for m in ALL_MODES if m in FIXED_STAR_MODES])
    def test_fixstar_modes_raise(self, mode):
        with pytest.raises(errors.SiderealModeRequiresFixedStars):
            _eph(mode).get_ayanamsa(J2000)


# ---------------------------------------------------------------------------
# Free functions
# ---------------------------------------------------------------------------


class TestFreeGetAyanamsaEx:
    def test_lahiri(self):
        cfg = EphemerisConfig(sidereal_mode=SiderealMode.LAHIRI)
        val = ayanamsa.get_ayanamsa_ex(cfg, J2000, FLAGS_EMPTY, AstroModels())
        assert val == pytest.approx(23.8570923254552, abs=1e-8)

    def test_fixstar_mode_raises(self):
        cfg = EphemerisConfig(sidereal_mode=SiderealMode.GAL_CENT_0_SAG)
        with pytest.raises(errors.SiderealModeRequiresFixedStars):
            ayanamsa.get_ayanamsa_ex(cfg, J2000, FLAGS_EMPTY, AstroModels())


class TestFreeGetAyaCorrection:
    def test_lahiri(self):
        cfg = EphemerisConfig(sidereal_mode=SiderealMode.LAHIRI)
        val = ayanamsa.get_aya_correction(cfg, FLAGS_EMPTY, AstroModels())
        assert val == pytest.approx(-3.621159464728407e-05, abs=1e-10)

    def test_returns_float(self):
        cfg = EphemerisConfig(sidereal_mode=SiderealMode.FAGAN_BRADLEY)
        val = ayanamsa.get_aya_correction(cfg, FLAGS_EMPTY, AstroModels())
        assert isinstance(val, float)


class TestFreeGetAyanamsaExNut:
    def test_lahiri(self):
        cfg = EphemerisConfig(sidereal_mode=SiderealMode.LAHIRI)
        val = ayanamsa.get_ayanamsa_ex_nut(cfg, J2000, FLAGS_EMPTY, AstroModels())
        assert val == pytest.approx(23.853222456319372, abs=1e-8)


class TestFreeGetAyanamsaWithSpeed:
    def test_lahiri(self):
        cfg = EphemerisConfig(sidereal_mode=SiderealMode.LAHIRI)
        aya_deg, speed = ayanamsa.get_ayanamsa_with_speed(
            cfg, J2000, FLAGS_EMPTY, AstroModels()
        )
        assert aya_deg == pytest.approx(23.8570923254552, abs=1e-8)
        assert speed == pytest.approx(3.824476380032138e-05, abs=1e-12)

    def test_returns_tuple(self):
        cfg = EphemerisConfig(sidereal_mode=SiderealMode.LAHIRI)
        result = ayanamsa.get_ayanamsa_with_speed(
            cfg, J2000, FLAGS_EMPTY, AstroModels()
        )
        assert isinstance(result, tuple)
        assert len(result) == 2
