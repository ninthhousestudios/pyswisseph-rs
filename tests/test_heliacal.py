import pytest

from swisseph_rs import (
    Body,
    CalcFlags,
    Ephemeris,
    EphemerisConfig,
    HeliacalAngleResult,
    HeliacalEvent,
    HeliacalEventType,
    HeliacalFlags,
    HeliacalPheno,
    VisLimitResult,
)
from swisseph_rs.heliacal import (
    bcity,
    default_heliacal_parameters,
    kelvin,
    object_to_body,
    sun_ra,
    tolower_string_star,
)


@pytest.fixture
def eph():
    return Ephemeris(EphemerisConfig())


MOSEPH = CalcFlags(4)
HELFLAG = HeliacalFlags(0)
J2000 = 2451545.0

CAIRO = [30.05, 30.05, 0.0]
DATM_DEFAULT = [0.0, 0.0, 0.0, 0.0]
DOBS_DEFAULT = [0.0, 0.0, 0.0, 0.0, 0.0, 0.0]


# ---------------------------------------------------------------------------
# HeliacalEventType enum
# ---------------------------------------------------------------------------


class TestHeliacalEventType:
    def test_variants(self):
        assert int(HeliacalEventType.MORNING_FIRST) == 1
        assert int(HeliacalEventType.EVENING_LAST) == 2
        assert int(HeliacalEventType.EVENING_FIRST) == 3
        assert int(HeliacalEventType.MORNING_LAST) == 4
        assert int(HeliacalEventType.ACRONYMCHAL_RISING) == 5
        assert int(HeliacalEventType.ACRONYMCHAL_SETTING) == 6

    def test_construct_from_int(self):
        e = HeliacalEventType(1)
        assert e == HeliacalEventType.MORNING_FIRST

    def test_invalid_int_raises(self):
        with pytest.raises(Exception):
            HeliacalEventType(99)

    def test_repr(self):
        r = repr(HeliacalEventType.MORNING_FIRST)
        assert "MORNING_FIRST" in r


# ---------------------------------------------------------------------------
# heliacal_ut — Venus heliacal rising
# ---------------------------------------------------------------------------


class TestHeliacalUt:
    def test_venus_morning_first(self, eph):
        ev = eph.heliacal_ut(
            J2000,
            CAIRO,
            DATM_DEFAULT,
            DOBS_DEFAULT,
            "venus",
            HeliacalEventType.MORNING_FIRST,
            MOSEPH,
            HELFLAG,
        )
        assert isinstance(ev, HeliacalEvent)
        assert ev.start_visible == pytest.approx(2452002.635, abs=0.01)
        assert ev.optimum_visibility > ev.start_visible
        assert ev.end_visible > ev.optimum_visibility

    def test_frozen(self, eph):
        ev = eph.heliacal_ut(
            J2000,
            CAIRO,
            DATM_DEFAULT,
            DOBS_DEFAULT,
            "venus",
            HeliacalEventType.MORNING_FIRST,
            MOSEPH,
            HELFLAG,
        )
        with pytest.raises(AttributeError):
            ev.start_visible = 0.0

    def test_repr(self, eph):
        ev = eph.heliacal_ut(
            J2000,
            CAIRO,
            DATM_DEFAULT,
            DOBS_DEFAULT,
            "venus",
            HeliacalEventType.MORNING_FIRST,
            MOSEPH,
            HELFLAG,
        )
        assert "HeliacalEvent(" in repr(ev)


# ---------------------------------------------------------------------------
# vis_limit_mag
# ---------------------------------------------------------------------------


class TestVisLimitMag:
    def test_venus_spot_values(self, eph):
        vlm = eph.vis_limit_mag(
            J2000,
            CAIRO,
            DATM_DEFAULT,
            DOBS_DEFAULT,
            "venus",
            MOSEPH,
            HELFLAG,
        )
        assert isinstance(vlm, VisLimitResult)
        assert vlm.limiting_magnitude == pytest.approx(-7.375, abs=0.01)
        assert vlm.magnitude_object == pytest.approx(-4.066, abs=0.01)
        assert vlm.below_horizon is False
        assert vlm.altitude_object > 0.0

    def test_frozen(self, eph):
        vlm = eph.vis_limit_mag(
            J2000,
            CAIRO,
            DATM_DEFAULT,
            DOBS_DEFAULT,
            "venus",
            MOSEPH,
            HELFLAG,
        )
        with pytest.raises(AttributeError):
            vlm.limiting_magnitude = 0.0


# ---------------------------------------------------------------------------
# heliacal_pheno_ut
# ---------------------------------------------------------------------------


class TestHeliacalPhenoUt:
    def test_venus_returns_pheno(self, eph):
        pheno = eph.heliacal_pheno_ut(
            J2000,
            CAIRO,
            DATM_DEFAULT,
            DOBS_DEFAULT,
            "venus",
            HeliacalEventType.MORNING_FIRST,
            MOSEPH,
            HELFLAG,
        )
        assert isinstance(pheno, HeliacalPheno)
        assert isinstance(pheno.elongation, float)
        assert isinstance(pheno.magn_o, float)

    def test_all_28_fields(self, eph):
        pheno = eph.heliacal_pheno_ut(
            J2000,
            CAIRO,
            DATM_DEFAULT,
            DOBS_DEFAULT,
            "venus",
            HeliacalEventType.MORNING_FIRST,
            MOSEPH,
            HELFLAG,
        )
        fields = [
            "tc_altitude",
            "tc_apparent_altitude",
            "gc_altitude",
            "azimuth_object",
            "tc_sun_altitude",
            "sun_azimuth",
            "tav_act",
            "arcv_act",
            "daz_act",
            "arcl_act",
            "kact",
            "min_tav",
            "t_first_vr",
            "t_best_vr",
            "t_last_vr",
            "t_best_yallop",
            "w_moon",
            "q_yallop",
            "q_crit",
            "par_o",
            "magn_o",
            "rise_o",
            "rise_s",
            "lag",
            "t_vis_vr",
            "l_moon",
            "elongation",
            "illumination",
        ]
        for f in fields:
            assert isinstance(getattr(pheno, f), float), f"{f} is not float"

    def test_frozen(self, eph):
        pheno = eph.heliacal_pheno_ut(
            J2000,
            CAIRO,
            DATM_DEFAULT,
            DOBS_DEFAULT,
            "venus",
            HeliacalEventType.MORNING_FIRST,
            MOSEPH,
            HELFLAG,
        )
        with pytest.raises(AttributeError):
            pheno.elongation = 0.0


# ---------------------------------------------------------------------------
# heliacal_angle
# ---------------------------------------------------------------------------


class TestHeliacalAngle:
    def test_returns_result(self, eph):
        r = eph.heliacal_angle(
            J2000,
            CAIRO,
            DATM_DEFAULT,
            DOBS_DEFAULT,
            HELFLAG,
            -4.0,
            90.0,
            270.0,
            180.0,
            -10.0,
        )
        assert isinstance(r, HeliacalAngleResult)
        assert isinstance(r.optimal_altitude, float)
        assert isinstance(r.arcus_visionis, float)
        assert isinstance(r.sun_altitude_diff, float)

    def test_frozen(self, eph):
        r = eph.heliacal_angle(
            J2000,
            CAIRO,
            DATM_DEFAULT,
            DOBS_DEFAULT,
            HELFLAG,
            -4.0,
            90.0,
            270.0,
            180.0,
            -10.0,
        )
        with pytest.raises(AttributeError):
            r.arcus_visionis = 0.0


# ---------------------------------------------------------------------------
# Free functions — naming / utility
# ---------------------------------------------------------------------------


class TestFreeFunctions:
    def test_object_to_body_planet(self):
        b = object_to_body("venus")
        assert b == Body.VENUS

    def test_object_to_body_star_returns_none(self):
        assert object_to_body("sirius") is None

    def test_tolower_string_star(self):
        result = tolower_string_star("SIRIUS,alCMa")
        assert result == "sirius,alCMa"

    def test_default_heliacal_parameters(self):
        datm, dobs = default_heliacal_parameters(
            [0.0, 0.0, 0.0, 0.0],
            CAIRO,
            [0.0, 0.0, 0.0, 0.0, 0.0, 0.0],
            HELFLAG,
        )
        assert datm[0] != 0.0  # pressure default filled
        assert dobs[1] != 0.0  # Snellen ratio default filled

    def test_kelvin(self):
        assert kelvin(20.0) == pytest.approx(293.15)

    def test_bcity_clamps(self):
        assert bcity(-1.0) == 0.0
        assert bcity(5.0) == 5.0

    def test_sun_ra(self):
        ra = sun_ra(J2000)
        assert ra == pytest.approx(279.3, abs=1.0)
