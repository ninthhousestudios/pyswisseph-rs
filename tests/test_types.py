import pytest

from swisseph_rs.types import (
    CalendarType,
    SiderealMode,
    FictitiousBody,
    FileDataKind,
    PrecessionModel,
    NutationModel,
    DeltaTModel,
    SiderealTimeModel,
    BiasModel,
    JplHorMode,
    JplHoraMode,
    HouseSystem,
    EphemerisSource,
    FrameTransform,
    PrecessionDirection,
    Body,
    Epsilon,
    Nutation,
    DegreeParts,
    UtcComponents,
    FileData,
    UtcToJd,
)
from swisseph_rs.errors import InvalidBody, InvalidHouseSystem, InvalidSiderealMode


# ---------------------------------------------------------------------------
# int-enum round-trip (enums with TryFrom<i32>)
# ---------------------------------------------------------------------------

INT_ENUM_CASES = [
    (CalendarType, 0, "JULIAN"),
    (CalendarType, 1, "GREGORIAN"),
    (SiderealMode, 0, "FAGAN_BRADLEY"),
    (SiderealMode, 1, "LAHIRI"),
    (SiderealMode, 46, "LAHIRI_ICRC"),
    (SiderealMode, 255, "USER"),
    (FictitiousBody, 40, "CUPIDO"),
    (FictitiousBody, 58, "WALDEMATH"),
    (FileDataKind, 0, "PLANET"),
    (FileDataKind, 4, "PLANET_MOON"),
]


@pytest.mark.parametrize("cls,value,attr", INT_ENUM_CASES)
def test_int_enum_round_trip(cls, value, attr):
    instance = getattr(cls, attr)
    assert int(instance) == value
    assert cls(value) == instance


@pytest.mark.parametrize("cls,value,attr", INT_ENUM_CASES)
def test_int_enum_repr(cls, value, attr):
    instance = getattr(cls, attr)
    assert attr in repr(instance)


# ---------------------------------------------------------------------------
# repr-only enums (no TryFrom, classattr access only)
# ---------------------------------------------------------------------------

REPR_ENUM_CASES = [
    (PrecessionModel, 1, "IAU_1976"),
    (PrecessionModel, 9, "VONDRAK_2011"),
    (PrecessionModel, 12, "VONDRAK_OWEN"),
    (NutationModel, 4, "IAU_2000B"),
    (DeltaTModel, 5, "STEPHENSON_ETC_2016"),
    (DeltaTModel, 6, "STEPHENSON_ETC_2020"),
    (SiderealTimeModel, 4, "LONGTERM"),
    (BiasModel, 3, "IAU_2006"),
    (JplHorMode, 1, "LONG_AGREEMENT"),
    (JplHoraMode, 3, "V3"),
]


@pytest.mark.parametrize("cls,value,attr", REPR_ENUM_CASES)
def test_repr_enum_int(cls, value, attr):
    instance = getattr(cls, attr)
    assert int(instance) == value


@pytest.mark.parametrize("cls,value,attr", REPR_ENUM_CASES)
def test_repr_enum_equality(cls, value, attr):
    a = getattr(cls, attr)
    b = getattr(cls, attr)
    assert a == b


# ---------------------------------------------------------------------------
# Invalid int raises mapped error
# ---------------------------------------------------------------------------


def test_invalid_calendar_type():
    from swisseph_rs.errors import InvalidCalendarType

    with pytest.raises(InvalidCalendarType):
        CalendarType(99)


def test_invalid_sidereal_mode():
    with pytest.raises(InvalidSiderealMode):
        SiderealMode(999)


def test_invalid_fictitious_body():
    with pytest.raises(InvalidBody):
        FictitiousBody(999)


# ---------------------------------------------------------------------------
# SiderealMode.name()
# ---------------------------------------------------------------------------


def test_sidereal_mode_name_lahiri():
    assert SiderealMode.LAHIRI.name() == "Lahiri"


def test_sidereal_mode_name_user_is_none():
    assert SiderealMode.USER.name() is None


# ---------------------------------------------------------------------------
# HouseSystem
# ---------------------------------------------------------------------------

HOUSE_SYSTEM_CASES = [
    ("EQUAL", ord("A")),
    ("PLACIDUS", ord("P")),
    ("KOCH", ord("K")),
    ("WHOLE_SIGN", ord("W")),
    ("CAMPANUS", ord("C")),
    ("REGIOMONTANUS", ord("R")),
    ("APC", ord("Y")),
]


@pytest.mark.parametrize("attr,code", HOUSE_SYSTEM_CASES)
def test_house_system_round_trip(attr, code):
    instance = getattr(HouseSystem, attr)
    assert int(instance) == code
    assert HouseSystem(code) == instance


def test_house_system_to_char():
    assert HouseSystem.PLACIDUS.to_char() == "P"


def test_house_system_name():
    name = HouseSystem.PLACIDUS.name()
    assert isinstance(name, str)
    assert len(name) > 0


def test_house_system_invalid():
    with pytest.raises(InvalidHouseSystem):
        HouseSystem(ord("Z"))


# ---------------------------------------------------------------------------
# Enums without int conversion (classattr-only)
# ---------------------------------------------------------------------------


def test_ephemeris_source_variants():
    assert EphemerisSource.JPL == EphemerisSource.JPL
    assert EphemerisSource.JPL != EphemerisSource.SWISS
    assert EphemerisSource.JPL != EphemerisSource.MOSHIER


def test_ephemeris_source_repr():
    assert "JPL" in repr(EphemerisSource.JPL)


def test_frame_transform_variants():
    assert FrameTransform.J2000_TO_GCRS != FrameTransform.GCRS_TO_J2000


def test_precession_direction_variants():
    assert PrecessionDirection.J2000_TO_DATE != PrecessionDirection.DATE_TO_J2000


# ---------------------------------------------------------------------------
# Body
# ---------------------------------------------------------------------------


def test_body_unit_variant_raw_ids():
    assert Body.SUN.to_raw_id() == 0
    assert Body.MOON.to_raw_id() == 1
    assert Body.PLUTO.to_raw_id() == 9
    assert Body.EARTH.to_raw_id() == 14
    assert Body.ECLIPTIC_NUTATION.to_raw_id() == -1


def test_body_int_round_trip():
    assert int(Body.SUN) == 0
    assert Body(0) == Body.SUN
    assert Body(14) == Body.EARTH


def test_body_asteroid():
    b = Body.asteroid(433)
    assert b.to_raw_id() > 0
    assert "asteroid(433)" in repr(b)


def test_body_fictitious():
    b = Body.fictitious(40)
    assert b == Body(40)
    assert "fictitious(40)" in repr(b)


def test_body_planet_moon():
    b = Body.planet_moon(0)
    assert b.to_raw_id() > 0
    assert "planet_moon(0)" in repr(b)


def test_body_invalid_raw_id():
    with pytest.raises(InvalidBody):
        Body(-2)


def test_body_asteroid_invalid():
    with pytest.raises(InvalidBody):
        Body.asteroid(-1)


def test_body_repr_unit():
    assert repr(Body.SUN) == "Body.SUN"
    assert repr(Body.ECLIPTIC_NUTATION) == "Body.ECLIPTIC_NUTATION"


def test_body_hashable():
    s = {Body.SUN, Body.MOON, Body.SUN}
    assert len(s) == 2


# ---------------------------------------------------------------------------
# Small structs
# ---------------------------------------------------------------------------


def test_epsilon_constructor():
    import math

    e = Epsilon(math.pi / 6)
    assert abs(e.eps - math.pi / 6) < 1e-15
    assert abs(e.sin_eps - 0.5) < 1e-15
    assert abs(e.cos_eps - math.sqrt(3) / 2) < 1e-15


def test_epsilon_frozen():
    e = Epsilon(0.1)
    with pytest.raises(AttributeError):
        e.eps = 0.2


def test_nutation():
    n = Nutation(dpsi=0.001, deps=0.002)
    assert n.dpsi == 0.001
    assert n.deps == 0.002


def test_degree_parts():
    d = DegreeParts(degrees=10, minutes=30, seconds=45, second_fraction=0.123, sign=0)
    assert d.degrees == 10
    assert d.minutes == 30
    assert d.seconds == 45
    assert d.second_fraction == 0.123
    assert d.sign == 0


def test_degree_parts_frozen():
    d = DegreeParts(degrees=10, minutes=30, seconds=45, second_fraction=0.0, sign=0)
    with pytest.raises(AttributeError):
        d.degrees = 20


def test_utc_components():
    u = UtcComponents(year=2000, month=1, day=1, hour=12, minute=0, second=0.0)
    assert u.year == 2000
    assert u.month == 1
    assert u.second == 0.0


def test_file_data():
    f = FileData(path="/some/path.se1", start_jd=100.0, end_jd=200.0, denum=431)
    assert f.path == "/some/path.se1"
    assert f.start_jd == 100.0
    assert f.denum == 431


def test_utc_to_jd():
    u = UtcToJd(tt=2451545.0, ut1=2451544.9993)
    assert u.tt == 2451545.0
    assert abs(u.ut1 - 2451544.9993) < 1e-10


# ---------------------------------------------------------------------------
# Top-level imports
# ---------------------------------------------------------------------------


def test_top_level_body():
    from swisseph_rs import Body as TopBody

    assert TopBody.SUN == Body.SUN


def test_top_level_calendar_type():
    from swisseph_rs import CalendarType as TopCal

    assert TopCal.GREGORIAN == CalendarType.GREGORIAN
