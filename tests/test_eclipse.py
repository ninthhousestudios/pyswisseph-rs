import pytest

from swisseph_rs import (
    Body,
    CalcFlags,
    CalendarType,
    EclipseFlags,
    Ephemeris,
    EphemerisConfig,
    EclipseHow,
    EclipseWhere,
    LunarEclipseGlobal,
    LunarEclipseHow,
    LunarEclipseLocal,
    OccultGlobal,
    OccultLocal,
    SolarEclipseGlobal,
    SolarEclipseLocal,
)
from swisseph_rs.date import julday


@pytest.fixture
def eph():
    return Ephemeris(EphemerisConfig())


SWIEPH = CalcFlags(2)
ANY_TYPE = EclipseFlags(0)
TOTAL = EclipseFlags(4)

JD_2017_AUG_01 = 2457966.5
JD_2018_JAN_01 = 2458119.5

HOPKINSVILLE = (-87.4886, 36.8586, 0.0)
NYC = (-74.006, 40.7128, 0.0)


# ---------------------------------------------------------------------------
# Solar eclipse — global search (2017-08-21 Great American Eclipse)
# ---------------------------------------------------------------------------


class TestSolEclipseWhenGlob:
    def test_finds_2017_total(self, eph):
        r = eph.sol_eclipse_when_glob(JD_2017_AUG_01, SWIEPH, ANY_TYPE, False)
        assert isinstance(r, SolarEclipseGlobal)
        assert r.time_maximum == pytest.approx(2457987.2677404247, abs=1e-4)
        assert r.time_begin < r.time_maximum < r.time_end
        assert TOTAL in r.flags

    def test_type_mask_total(self, eph):
        r = eph.sol_eclipse_when_glob(JD_2017_AUG_01, SWIEPH, TOTAL, False)
        assert r.time_maximum == pytest.approx(2457987.2677404247, abs=1e-4)
        assert TOTAL in r.flags

    def test_backward_search(self, eph):
        r = eph.sol_eclipse_when_glob(JD_2017_AUG_01, SWIEPH, ANY_TYPE, True)
        assert r.time_maximum < JD_2017_AUG_01
        assert r.time_maximum == pytest.approx(2457811.120428727, abs=1e-4)

    def test_repr(self, eph):
        r = eph.sol_eclipse_when_glob(JD_2017_AUG_01, SWIEPH, ANY_TYPE, False)
        assert "SolarEclipseGlobal" in repr(r)

    def test_frozen(self, eph):
        r = eph.sol_eclipse_when_glob(JD_2017_AUG_01, SWIEPH, ANY_TYPE, False)
        with pytest.raises(AttributeError):
            r.time_maximum = 0.0


# ---------------------------------------------------------------------------
# Solar eclipse — where
# ---------------------------------------------------------------------------


class TestSolEclipseWhere:
    def test_central_line(self, eph):
        jd_max = 2457987.2677404247
        r = eph.sol_eclipse_where(jd_max, SWIEPH)
        assert isinstance(r, EclipseWhere)
        assert r.central_longitude == pytest.approx(-87.6567, abs=0.01)
        assert r.central_latitude == pytest.approx(36.9709, abs=0.01)
        assert TOTAL in r.flags


# ---------------------------------------------------------------------------
# Solar eclipse — how (local circumstances)
# ---------------------------------------------------------------------------


class TestSolEclipseHow:
    def test_magnitude_at_hopkinsville(self, eph):
        jd_max = 2457987.2677404247
        r = eph.sol_eclipse_how(jd_max, SWIEPH, HOPKINSVILLE)
        assert isinstance(r, EclipseHow)
        assert r.magnitude == pytest.approx(1.00967, abs=1e-3)
        assert r.obscuration > 1.0


# ---------------------------------------------------------------------------
# Solar eclipse — local search
# ---------------------------------------------------------------------------


class TestSolEclipseWhenLoc:
    def test_local_at_hopkinsville(self, eph):
        r = eph.sol_eclipse_when_loc(JD_2017_AUG_01, SWIEPH, HOPKINSVILLE, False)
        assert isinstance(r, SolarEclipseLocal)
        assert r.time_maximum == pytest.approx(2457987.2680994975, abs=1e-4)
        assert isinstance(r.attr, EclipseHow)
        assert r.attr.magnitude == pytest.approx(1.01447, abs=1e-3)
        assert r.time_first_contact < r.time_maximum < r.time_fourth_contact


# ---------------------------------------------------------------------------
# eclipse_how_at (raw internal)
# ---------------------------------------------------------------------------


class TestEclipseHowAt:
    def test_returns_eclipse_how(self, eph):
        r = eph.eclipse_how_at(2457987.2677404247, Body.SUN, None, SWIEPH, HOPKINSVILLE)
        assert isinstance(r, EclipseHow)
        assert r.magnitude > 0


# ---------------------------------------------------------------------------
# Lunar eclipse — global
# ---------------------------------------------------------------------------


class TestLunEclipseWhen:
    def test_finds_2018_jan_total(self, eph):
        r = eph.lun_eclipse_when(JD_2018_JAN_01, SWIEPH, ANY_TYPE, False)
        assert isinstance(r, LunarEclipseGlobal)
        assert r.time_maximum == pytest.approx(2458150.062373698, abs=1e-4)
        assert TOTAL in r.flags
        assert r.time_penumbral_begin < r.time_maximum < r.time_penumbral_end

    def test_backward(self, eph):
        r = eph.lun_eclipse_when(JD_2018_JAN_01, SWIEPH, ANY_TYPE, True)
        assert r.time_maximum < JD_2018_JAN_01


# ---------------------------------------------------------------------------
# Lunar eclipse — how (local circumstances)
# ---------------------------------------------------------------------------


class TestLunEclipseHow:
    def test_umbral_magnitude(self, eph):
        jd_max = 2458150.062373698
        r = eph.lun_eclipse_how(jd_max, SWIEPH, NYC)
        assert isinstance(r, LunarEclipseHow)
        assert r.umbral_magnitude == pytest.approx(1.31649, abs=1e-3)
        assert r.penumbral_magnitude > r.umbral_magnitude


# ---------------------------------------------------------------------------
# Lunar eclipse — local search
# ---------------------------------------------------------------------------


class TestLunEclipseWhenLoc:
    def test_local_at_nyc(self, eph):
        r = eph.lun_eclipse_when_loc(JD_2018_JAN_01, SWIEPH, NYC, False)
        assert isinstance(r, LunarEclipseLocal)
        assert r.time_maximum > JD_2018_JAN_01
        assert isinstance(r.attr, LunarEclipseHow)

    def test_repr(self, eph):
        r = eph.lun_eclipse_when_loc(JD_2018_JAN_01, SWIEPH, NYC, False)
        assert "LunarEclipseLocal" in repr(r)


# ---------------------------------------------------------------------------
# Occultation — global search
# ---------------------------------------------------------------------------


class TestLunOccultWhenGlob:
    def test_venus_occultation(self, eph):
        jd_start = julday(2023, 1, 1, 0.0, int(CalendarType.GREGORIAN))
        r = eph.lun_occult_when_glob(
            jd_start, Body.VENUS, None, SWIEPH, ANY_TYPE, False
        )
        assert isinstance(r, OccultGlobal)
        assert r.time_maximum == pytest.approx(2460027.938821287, abs=1e-4)
        assert r.time_begin < r.time_maximum < r.time_end


# ---------------------------------------------------------------------------
# Occultation — where
# ---------------------------------------------------------------------------


class TestLunOccultWhere:
    def test_venus_occultation_position(self, eph):
        jd_max = 2460027.938821287
        r = eph.lun_occult_where(jd_max, Body.VENUS, None, SWIEPH)
        assert isinstance(r, EclipseWhere)
        assert r.central_longitude == pytest.approx(59.275, abs=0.01)
        assert r.central_latitude == pytest.approx(9.632, abs=0.01)


# ---------------------------------------------------------------------------
# Occultation — local search
# ---------------------------------------------------------------------------


class TestLunOccultWhenLoc:
    def test_venus_local(self, eph):
        jd_start = julday(2023, 1, 1, 0.0, int(CalendarType.GREGORIAN))
        geopos = (59.0, 10.0, 0.0)
        r = eph.lun_occult_when_loc(jd_start, Body.VENUS, None, SWIEPH, geopos, False)
        assert isinstance(r, OccultLocal)
        assert isinstance(r.attr, EclipseHow)


# ---------------------------------------------------------------------------
# Gauquelin sector geometric
# ---------------------------------------------------------------------------


class TestGauquelinSectorGeometric:
    def test_basic(self, eph):
        r = eph.gauquelin_sector_geometric(
            2451545.0, Body.SUN, None, 0, SWIEPH, 0.0, 0.0
        )
        assert r == pytest.approx(9.91787, abs=1e-3)
        assert 1.0 <= r <= 36.0


# ---------------------------------------------------------------------------
# Submodule re-exports
# ---------------------------------------------------------------------------


class TestImports:
    def test_eclipse_submodule(self):
        from swisseph_rs.eclipse import (
            EclipseHow,
            EclipseWhere,
            LunarEclipseGlobal,
            LunarEclipseHow,
            LunarEclipseLocal,
            OccultGlobal,
            OccultLocal,
            SolarEclipseGlobal,
            SolarEclipseLocal,
        )

        assert EclipseHow is not None

    def test_top_level_reexport(self):
        import swisseph_rs

        assert hasattr(swisseph_rs, "EclipseWhere")
        assert hasattr(swisseph_rs, "OccultGlobal")
