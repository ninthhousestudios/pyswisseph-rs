import pytest

from swisseph_rs.errors import (
    SwissephError,
    InvalidBody,
    UnsupportedFlags,
    InvalidHouseSystem,
    InvalidSiderealMode,
    InvalidCalendarType,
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
    CError,
    _raise_variant,
)
from swisseph_rs import SwissephError as TopLevelSwissephError

VARIANTS = [
    "InvalidBody",
    "UnsupportedFlags",
    "InvalidHouseSystem",
    "InvalidSiderealMode",
    "InvalidCalendarType",
    "InvalidDate",
    "EphemerisNotAvailable",
    "BeyondEphemerisLimits",
    "FileNotFound",
    "FileFormat",
    "CircumpolarBody",
    "InvalidTime",
    "InvalidLeapSecond",
    "UnsupportedEphemeris",
    "SiderealModeRequiresFixedStars",
    "CError",
]

VARIANT_CLASSES = {
    "InvalidBody": InvalidBody,
    "UnsupportedFlags": UnsupportedFlags,
    "InvalidHouseSystem": InvalidHouseSystem,
    "InvalidSiderealMode": InvalidSiderealMode,
    "InvalidCalendarType": InvalidCalendarType,
    "InvalidDate": InvalidDate,
    "EphemerisNotAvailable": EphemerisNotAvailable,
    "BeyondEphemerisLimits": BeyondEphemerisLimits,
    "FileNotFound": FileNotFound,
    "FileFormat": FileFormat,
    "CircumpolarBody": CircumpolarBody,
    "InvalidTime": InvalidTime,
    "InvalidLeapSecond": InvalidLeapSecond,
    "UnsupportedEphemeris": UnsupportedEphemeris,
    "SiderealModeRequiresFixedStars": SiderealModeRequiresFixedStars,
    "CError": CError,
}


@pytest.mark.parametrize("variant", VARIANTS)
def test_variant_subclasses_swisseph_error(variant):
    with pytest.raises(SwissephError):
        _raise_variant(variant)


@pytest.mark.parametrize("variant", VARIANTS)
def test_variant_maps_to_correct_class(variant):
    with pytest.raises(VARIANT_CLASSES[variant]):
        _raise_variant(variant)


@pytest.mark.parametrize("variant", VARIANTS)
def test_variant_message_nonempty(variant):
    with pytest.raises(SwissephError) as exc_info:
        _raise_variant(variant)
    assert str(exc_info.value), f"{variant} should have a non-empty message"


def test_top_level_swisseph_error_catches_all():
    for v in VARIANTS:
        with pytest.raises(TopLevelSwissephError):
            _raise_variant(v)


def test_invalid_body_attributes():
    with pytest.raises(InvalidBody) as exc_info:
        _raise_variant("InvalidBody")
    assert exc_info.value.id == 999
    assert "999" in str(exc_info.value)


def test_invalid_date_attributes():
    with pytest.raises(InvalidDate) as exc_info:
        _raise_variant("InvalidDate")
    assert exc_info.value.year == 2000
    assert exc_info.value.month == 13
    assert exc_info.value.day == 1.0


def test_beyond_ephemeris_limits_attributes():
    with pytest.raises(BeyondEphemerisLimits) as exc_info:
        _raise_variant("BeyondEphemerisLimits")
    assert exc_info.value.jd_tt == 0.0
    assert exc_info.value.start == 100.0
    assert exc_info.value.end == 200.0


def test_file_not_found_attributes():
    with pytest.raises(FileNotFound) as exc_info:
        _raise_variant("FileNotFound")
    assert exc_info.value.path == "/missing/ephe.se1"


def test_cerror_attributes():
    with pytest.raises(CError) as exc_info:
        _raise_variant("CError")
    assert exc_info.value.detail == "something went wrong"


def test_invalid_time_attributes():
    with pytest.raises(InvalidTime) as exc_info:
        _raise_variant("InvalidTime")
    assert exc_info.value.hour == 25
    assert exc_info.value.minute == 0
    assert exc_info.value.second == 0.0


def test_invalid_leap_second_attributes():
    with pytest.raises(InvalidLeapSecond) as exc_info:
        _raise_variant("InvalidLeapSecond")
    assert exc_info.value.year == 2000
    assert exc_info.value.month == 6
    assert exc_info.value.day == 15


def test_real_api_path_invalid_calendar():
    from swisseph_rs.date import julday

    with pytest.raises(InvalidCalendarType) as exc_info:
        julday(2000, 1, 1, 12.0, 99)
    assert exc_info.value.id == 99
