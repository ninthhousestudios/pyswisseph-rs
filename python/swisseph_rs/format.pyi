# SPDX-License-Identifier: AGPL-3.0-or-later
__all__ = ["cs2degstr", "cs2lonlatstr", "cs2timestr", "csroundsec"]

def csroundsec(x: int) -> int:
    """Round centisecond angle to nearest arcsecond with zodiac-boundary guard.

    Alias: ``swe_csroundsec``
    """
    ...

def cs2timestr(t: int, sep: str, suppress_zero: bool) -> str:
    """Format centisecond angle as time string.

    Alias: ``swe_cs2timestr``
    """
    ...

def cs2lonlatstr(t: int, pchar: str, mchar: str) -> str:
    """Format centisecond angle as longitude/latitude string.

    Alias: ``swe_cs2lonlatstr``
    """
    ...

def cs2degstr(t: int) -> str:
    """Format centisecond angle as degrees-within-sign.

    Alias: ``swe_cs2degstr``
    """
    ...
