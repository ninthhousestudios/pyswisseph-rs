import pytest

from swisseph_rs.flags import (
    CalcFlags,
    SiderealBits,
    NodApsMethod,
    EclipseFlags,
    RiseSetFlags,
    SplitDegFlags,
    HeliacalFlags,
    VisLimFlags,
)

ALL_FLAG_TYPES = [
    CalcFlags,
    SiderealBits,
    NodApsMethod,
    EclipseFlags,
    RiseSetFlags,
    SplitDegFlags,
    HeliacalFlags,
    VisLimFlags,
]

CALC_FLAGS_CONSTANTS = {
    "JPLEPH": 1,
    "SWIEPH": 2,
    "MOSEPH": 4,
    "HELCTR": 8,
    "TRUEPOS": 16,
    "J2000": 32,
    "NONUT": 64,
    "SPEED3": 128,
    "SPEED": 256,
    "NOGDEFL": 512,
    "NOABERR": 1024,
    "EQUATORIAL": 2048,
    "XYZ": 4096,
    "RADIANS": 8192,
    "BARYCTR": 16384,
    "TOPOCTR": 32768,
    "SIDEREAL": 65536,
    "ICRS": 131072,
    "DPSIDEPS_1980": 262144,
    "JPLHOR_APPROX": 524288,
    "CENTER_BODY": 1048576,
    "ASTROMETRIC": 1536,
    "DEFAULTEPH": 2,
}

SIDEREAL_BITS_CONSTANTS = {
    "ECL_T0": 256,
    "SSY_PLANE": 512,
    "USER_UT": 1024,
    "ECL_DATE": 2048,
    "NO_PREC_OFFSET": 4096,
    "PREC_ORIG": 8192,
}

NODE_BITS_CONSTANTS = {
    "MEAN": 1,
    "OSCU": 2,
    "OSCU_BAR": 4,
    "FOPOINT": 256,
}

ECLIPSE_FLAGS_CONSTANTS = {
    "CENTRAL": 1,
    "NONCENTRAL": 2,
    "TOTAL": 4,
    "ANNULAR": 8,
    "PARTIAL": 16,
    "HYBRID": 32,
    "PENUMBRAL": 64,
    "VISIBLE": 128,
    "MAX_VISIBLE": 256,
    "PARTBEG_VISIBLE": 512,
    "TOTBEG_VISIBLE": 1024,
    "TOTEND_VISIBLE": 2048,
    "PARTEND_VISIBLE": 4096,
    "PENUMBBEG_VISIBLE": 8192,
    "PENUMBEND_VISIBLE": 16384,
    "OCC_BEG_DAYLIGHT": 8192,
    "OCC_END_DAYLIGHT": 16384,
    "ONE_TRY": 32768,
    "ALLTYPES_SOLAR": 63,
    "ALLTYPES_LUNAR": 84,
}

RISE_SET_FLAGS_CONSTANTS = {
    "RISE": 1,
    "SET": 2,
    "MTRANSIT": 4,
    "ITRANSIT": 8,
    "GEOCTR_NO_ECL_LAT": 128,
    "DISC_CENTER": 256,
    "NO_REFRACTION": 512,
    "CIVIL_TWILIGHT": 1024,
    "NAUTIC_TWILIGHT": 2048,
    "ASTRO_TWILIGHT": 4096,
    "DISC_BOTTOM": 8192,
    "FIXED_DISC_SIZE": 16384,
    "FORCE_SLOW": 32768,
    "HINDU_RISING": 896,
    "ASTROLOGICAL_RISING": 768,
}

SPLIT_DEG_FLAGS_CONSTANTS = {
    "ROUND_SEC": 1,
    "ROUND_MIN": 2,
    "ROUND_DEG": 4,
    "ZODIACAL": 8,
    "KEEP_SIGN": 16,
    "KEEP_DEG": 32,
    "NAKSHATRA": 1024,
}

HELIACAL_FLAGS_CONSTANTS = {
    "LONG_SEARCH": 128,
    "HIGH_PRECISION": 256,
    "OPTICAL_PARAMS": 512,
    "NO_DETAILS": 1024,
    "SEARCH_1_PERIOD": 2048,
    "VISLIM_DARK": 4096,
    "VISLIM_NOMOON": 8192,
    "VISLIM_PHOTOPIC": 16384,
    "VISLIM_SCOTOPIC": 32768,
    "AV": 65536,
    "AVKIND_VR": 65536,
    "AVKIND_PTO": 131072,
    "AVKIND_MIN7": 262144,
    "AVKIND_MIN9": 524288,
    "AVKIND": 983040,
}

VIS_LIM_FLAGS_CONSTANTS = {
    "SCOTOPIC": 1,
    "MIXED": 2,
}

ALL_CONSTANTS = [
    (CalcFlags, CALC_FLAGS_CONSTANTS),
    (SiderealBits, SIDEREAL_BITS_CONSTANTS),
    (NodApsMethod, NODE_BITS_CONSTANTS),
    (EclipseFlags, ECLIPSE_FLAGS_CONSTANTS),
    (RiseSetFlags, RISE_SET_FLAGS_CONSTANTS),
    (SplitDegFlags, SPLIT_DEG_FLAGS_CONSTANTS),
    (HeliacalFlags, HELIACAL_FLAGS_CONSTANTS),
    (VisLimFlags, VIS_LIM_FLAGS_CONSTANTS),
]


@pytest.mark.parametrize(
    "cls,constants",
    ALL_CONSTANTS,
    ids=lambda x: x.__name__ if hasattr(x, "__name__") else "",
)
def test_constant_values(cls, constants):
    for name, expected in constants.items():
        attr = getattr(cls, name)
        assert int(attr) == expected, (
            f"{cls.__name__}.{name}: {int(attr)} != {expected}"
        )


@pytest.mark.parametrize(
    "cls,constants",
    ALL_CONSTANTS,
    ids=lambda x: x.__name__ if hasattr(x, "__name__") else "",
)
def test_int_round_trip(cls, constants):
    for name, value in constants.items():
        from_int = cls(value)
        assert int(from_int) == value
        assert from_int == getattr(cls, name)


# --- CalcFlags operator tests (representative for all types) ---


def test_or_operator():
    combined = CalcFlags.SPEED | CalcFlags.SWIEPH
    assert int(combined) == 256 | 2


def test_and_operator():
    combined = CalcFlags.SPEED | CalcFlags.SWIEPH
    assert int(combined & CalcFlags.SPEED) == 256


def test_xor_operator():
    combined = CalcFlags.SPEED | CalcFlags.SWIEPH
    assert int(combined ^ CalcFlags.SPEED) == 2


def test_invert_operator():
    inverted = ~CalcFlags(0)
    assert int(inverted) == 0xFFFFFFFF


def test_contains():
    combined = CalcFlags.SPEED | CalcFlags.SWIEPH
    assert CalcFlags.SPEED in combined
    assert CalcFlags.SWIEPH in combined
    assert CalcFlags.MOSEPH not in combined


def test_bool():
    assert bool(CalcFlags.SPEED)
    assert not bool(CalcFlags(0))


def test_eq():
    assert CalcFlags.SPEED == CalcFlags(256)
    assert CalcFlags.SPEED != CalcFlags.SWIEPH


def test_hash():
    s = {CalcFlags.SPEED, CalcFlags.SWIEPH, CalcFlags(256)}
    assert len(s) == 2


def test_repr():
    assert repr(CalcFlags.SPEED) == "CalcFlags(0x100)"
    assert repr(CalcFlags(0)) == "CalcFlags(0x0)"


# --- Combo constants ---


def test_calc_flags_astrometric():
    assert CalcFlags.ASTROMETRIC == (CalcFlags.NOABERR | CalcFlags.NOGDEFL)


def test_calc_flags_defaulteph():
    assert CalcFlags.DEFAULTEPH == CalcFlags.SWIEPH


def test_eclipse_flags_alltypes_solar():
    manual = (
        EclipseFlags.CENTRAL
        | EclipseFlags.NONCENTRAL
        | EclipseFlags.TOTAL
        | EclipseFlags.ANNULAR
        | EclipseFlags.PARTIAL
        | EclipseFlags.HYBRID
    )
    assert EclipseFlags.ALLTYPES_SOLAR == manual


def test_eclipse_flags_alltypes_lunar():
    manual = EclipseFlags.TOTAL | EclipseFlags.PARTIAL | EclipseFlags.PENUMBRAL
    assert EclipseFlags.ALLTYPES_LUNAR == manual


def test_rise_set_flags_hindu_rising():
    manual = (
        RiseSetFlags.DISC_CENTER
        | RiseSetFlags.NO_REFRACTION
        | RiseSetFlags.GEOCTR_NO_ECL_LAT
    )
    assert RiseSetFlags.HINDU_RISING == manual


def test_heliacal_flags_avkind():
    manual = (
        HeliacalFlags.AVKIND_VR
        | HeliacalFlags.AVKIND_PTO
        | HeliacalFlags.AVKIND_MIN7
        | HeliacalFlags.AVKIND_MIN9
    )
    assert HeliacalFlags.AVKIND == manual


def test_eclipse_flags_dual_meaning():
    assert EclipseFlags.OCC_BEG_DAYLIGHT == EclipseFlags.PENUMBBEG_VISIBLE
    assert EclipseFlags.OCC_END_DAYLIGHT == EclipseFlags.PENUMBEND_VISIBLE


def test_heliacal_flags_av_alias():
    assert HeliacalFlags.AV == HeliacalFlags.AVKIND_VR


# --- Top-level imports ---


def test_top_level_imports():
    from swisseph_rs import (  # noqa: F401
        CalcFlags,
        EclipseFlags,
        HeliacalFlags,
        RiseSetFlags,
        SiderealBits,
        SplitDegFlags,
        VisLimFlags,
    )

    assert int(CalcFlags.SPEED) == 256
