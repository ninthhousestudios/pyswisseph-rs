# SPDX-License-Identifier: AGPL-3.0-or-later
__all__ = [
    "BeyondEphemerisLimits",
    "CError",
    "CircumpolarBody",
    "EphemerisNotAvailable",
    "FileFormat",
    "FileNotFound",
    "InvalidBody",
    "InvalidCalendarType",
    "InvalidDeltaTModel",
    "InvalidDate",
    "InvalidHouseSystem",
    "InvalidLeapSecond",
    "InvalidPrecessionModel",
    "InvalidSiderealMode",
    "InvalidTime",
    "NoConvergence",
    "SiderealModeRequiresFixedStars",
    "SwissephError",
    "UnsupportedEphemeris",
    "UnsupportedFlags",
]

class SwissephError(Exception): ...

class InvalidBody(SwissephError):
    id: int

class UnsupportedFlags(SwissephError):
    flags: int

class InvalidHouseSystem(SwissephError):
    code: int

class InvalidSiderealMode(SwissephError):
    id: int

class InvalidCalendarType(SwissephError):
    id: int

class InvalidDeltaTModel(SwissephError):
    id: int

class InvalidPrecessionModel(SwissephError):
    id: int

class InvalidDate(SwissephError):
    year: int
    month: int
    day: float

class EphemerisNotAvailable(SwissephError):
    body: int
    source: str

class BeyondEphemerisLimits(SwissephError):
    jd_tt: float
    start: float
    end: float

class FileNotFound(SwissephError):
    path: str

class FileFormat(SwissephError):
    detail: str

class CircumpolarBody(SwissephError): ...

class InvalidTime(SwissephError):
    hour: int
    minute: int
    second: float

class InvalidLeapSecond(SwissephError):
    year: int
    month: int
    day: int

class UnsupportedEphemeris(SwissephError):
    source: str

class SiderealModeRequiresFixedStars(SwissephError):
    mode: int

class NoConvergence(SwissephError): ...

class CError(SwissephError):
    detail: str
