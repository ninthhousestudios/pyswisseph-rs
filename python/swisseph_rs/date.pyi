# SPDX-License-Identifier: AGPL-3.0-or-later
from typing import NewType

from swisseph_rs.ephemeris import Ephemeris
from swisseph_rs.types import UtcComponents, UtcToJd

JdTt = NewType("JdTt", float)
JdUt1 = NewType("JdUt1", float)

__all__ = [
    "LEAP_SECONDS",
    "date_conversion",
    "day_of_week",
    "jdet_to_utc",
    "jdut1_to_utc",
    "julday",
    "revjul",
    "utc_time_zone",
    "utc_to_jd",
]

LEAP_SECONDS: tuple[int, ...]

def julday(year: int, month: int, day: int, hour: float, cal: int) -> float:
    """Convert calendar date to Julian Day.

    Alias: ``swe_julday``
    """
    ...

def revjul(jd: float, cal: int) -> tuple[int, int, int, float]:
    """Convert Julian Day to calendar date components (year, month, day, hour).

    Alias: ``swe_revjul``
    """
    ...

def date_conversion(year: int, month: int, day: int, hour: float, cal: int) -> float:
    """Validate and convert a calendar date to Julian Day (rejects e.g. Feb 30).

    Alias: ``swe_date_conversion``
    """
    ...

def day_of_week(jd: float) -> int:
    """Day of the week: 0=Monday .. 6=Sunday.

    Alias: ``swe_day_of_week``
    """
    ...

def utc_time_zone(utc: UtcComponents, tz_offset: float) -> UtcComponents:
    """Shift UTC date/time by a time-zone offset (hours, east positive).

    Alias: ``swe_utc_time_zone``
    """
    ...

def utc_to_jd(utc: UtcComponents, cal: int, eph: Ephemeris) -> UtcToJd:
    """Convert UTC date/time to Julian Day (TT and UT1).

    Alias: ``swe_utc_to_jd``
    """
    ...

def jdet_to_utc(jd_tt: float, cal: int, eph: Ephemeris) -> UtcComponents:
    """Convert Julian Day (TT) to UTC date/time.

    Alias: ``swe_jdet_to_utc``
    """
    ...

def jdut1_to_utc(jd_ut: float, cal: int, eph: Ephemeris) -> UtcComponents:
    """Convert Julian Day (UT1) to UTC date/time.

    Alias: ``swe_jdut1_to_utc``
    """
    ...
