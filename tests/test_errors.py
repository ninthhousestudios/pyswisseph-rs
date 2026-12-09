import pytest

from swisseph_rs.errors import (
    SwissephError,
    InvalidBody,
    UnsupportedFlags,
    InvalidHouseSystem,
    InvalidSiderealMode,
    InvalidCalendarType,
    InvalidDeltaTModel,
    InvalidPrecessionModel,
    InvalidDate,
    EphemerisNotAvailable,
    BeyondEphemerisLimits,
    FileNotFound,
    FileFormat,
    CircumpolarBody,
    InvalidTime,
    InvalidLeapSecond,
    UnsupportedEphemeris,
    SiderealModeRequiresFixedStars,
    NoConvergence,
    CError,
    _raise_variant,
)
from swisseph_rs import SwissephError as TopLevelSwissephError

VARIANT_SPEC = {
    "InvalidBody": {
        "cls": InvalidBody,
        "message": "invalid body ID: 999",
        "attrs": {"id": 999},
    },
    "UnsupportedFlags": {
        "cls": UnsupportedFlags,
        "message": "unsupported flags: CalcFlags(0x0)",
        "attrs": {"flags": 0},
    },
    "InvalidHouseSystem": {
        "cls": InvalidHouseSystem,
        "message": "invalid house system: 'Z'",
        "attrs": {"code": 90},
    },
    "InvalidSiderealMode": {
        "cls": InvalidSiderealMode,
        "message": "invalid sidereal mode: 999",
        "attrs": {"id": 999},
    },
    "InvalidCalendarType": {
        "cls": InvalidCalendarType,
        "message": "invalid calendar type: 99",
        "attrs": {"id": 99},
    },
    "InvalidDeltaTModel": {
        "cls": InvalidDeltaTModel,
        "message": "invalid delta-T model: 99",
        "attrs": {"id": 99},
    },
    "InvalidPrecessionModel": {
        "cls": InvalidPrecessionModel,
        "message": "invalid precession model: 99",
        "attrs": {"id": 99},
    },
    "InvalidDate": {
        "cls": InvalidDate,
        "message": "invalid date: 2000-13-1",
        "attrs": {"year": 2000, "month": 13, "day": 1.0},
    },
    "EphemerisNotAvailable": {
        "cls": EphemerisNotAvailable,
        "message": "ephemeris not available for Sun from Jpl",
        "attrs": {"body": 0, "source": "Jpl"},
    },
    "BeyondEphemerisLimits": {
        "cls": BeyondEphemerisLimits,
        "message": "JD 0 outside ephemeris range [100, 200]",
        "attrs": {"jd_tt": 0.0, "start": 100.0, "end": 200.0},
    },
    "FileNotFound": {
        "cls": FileNotFound,
        "message": "file not found: /missing/ephe.se1",
        "attrs": {"path": "/missing/ephe.se1"},
    },
    "FileFormat": {
        "cls": FileFormat,
        "message": "file format error: corrupt header",
        "attrs": {"detail": "corrupt header"},
    },
    "CircumpolarBody": {
        "cls": CircumpolarBody,
        "message": "body is circumpolar (no rise/set)",
        "attrs": {},
    },
    "InvalidTime": {
        "cls": InvalidTime,
        "message": "invalid time: 25:0:0",
        "attrs": {"hour": 25, "minute": 0, "second": 0.0},
    },
    "InvalidLeapSecond": {
        "cls": InvalidLeapSecond,
        "message": "no leap second on 2000-06-15",
        "attrs": {"year": 2000, "month": 6, "day": 15},
    },
    "UnsupportedEphemeris": {
        "cls": UnsupportedEphemeris,
        "message": "ephemeris source Jpl is not yet supported",
        "attrs": {"source": "Jpl"},
    },
    "SiderealModeRequiresFixedStars": {
        "cls": SiderealModeRequiresFixedStars,
        "message": "sidereal mode FaganBradley requires the fixed-star subsystem (not yet implemented)",
        "attrs": {"mode": 0},
    },
    "NoConvergence": {
        "cls": NoConvergence,
        "message": "iterative search failed to converge",
        "attrs": {},
    },
    "CError": {
        "cls": CError,
        "message": "something went wrong",
        "attrs": {"detail": "something went wrong"},
    },
}

VARIANTS = list(VARIANT_SPEC.keys())


@pytest.mark.parametrize("variant", VARIANTS)
def test_variant_subclasses_swisseph_error(variant):
    with pytest.raises(SwissephError):
        _raise_variant(variant)


@pytest.mark.parametrize("variant", VARIANTS)
def test_variant_maps_to_correct_class(variant):
    with pytest.raises(VARIANT_SPEC[variant]["cls"]):
        _raise_variant(variant)


@pytest.mark.parametrize("variant", VARIANTS)
def test_variant_message_matches_display(variant):
    expected = VARIANT_SPEC[variant]["message"]
    with pytest.raises(SwissephError) as exc_info:
        _raise_variant(variant)
    assert str(exc_info.value) == expected


@pytest.mark.parametrize("variant", VARIANTS)
def test_variant_attributes(variant):
    spec = VARIANT_SPEC[variant]
    with pytest.raises(spec["cls"]) as exc_info:
        _raise_variant(variant)
    for attr, expected in spec["attrs"].items():
        actual = getattr(exc_info.value, attr)
        assert actual == expected, f"{variant}.{attr}: {actual!r} != {expected!r}"


def test_top_level_swisseph_error_catches_all():
    for v in VARIANTS:
        with pytest.raises(TopLevelSwissephError):
            _raise_variant(v)


def test_real_api_path_invalid_calendar():
    from swisseph_rs.date import julday

    with pytest.raises(InvalidCalendarType) as exc_info:
        julday(2000, 1, 1, 12.0, 99)
    assert exc_info.value.id == 99
    assert str(exc_info.value) == "invalid calendar type: 99"
