# SPDX-License-Identifier: AGPL-3.0-or-later
from swisseph_rs.flags import SplitDegFlags
from swisseph_rs.types import DegreeParts, SiderealMode

__all__ = [
    "OWEN_T0S",
    "armc_to_mc",
    "cartesian_to_polar",
    "cartesian_to_polar_with_speed",
    "chebyshev_deriv",
    "chebyshev_eval",
    "cotrans",
    "cotrans_with_speed",
    "cross_prod",
    "csnorm",
    "d2l",
    "difcs2n",
    "difcsn",
    "diff_degrees",
    "diff_degrees_norm",
    "diff_radians",
    "dot_prod_unit",
    "find_maximum",
    "find_zero",
    "midpoint_degrees",
    "midpoint_radians",
    "mod_2pi",
    "mods3600",
    "normalize_degrees",
    "normalize_radians",
    "owen_chebyshev_basis",
    "owen_t0_icof",
    "polar_to_cartesian",
    "polar_to_cartesian_with_speed",
    "poly_eval",
    "rotate_x",
    "rotate_x_sincos",
    "split_degrees",
    "split_degrees_for_mode",
]

OWEN_T0S: tuple[float, ...]

def normalize_degrees(x: float) -> float: ...
def normalize_radians(x: float) -> float: ...
def mod_2pi(x: float) -> float: ...
def mods3600(x: float) -> float: ...
def diff_degrees_norm(p1: float, p2: float) -> float: ...
def diff_degrees(p1: float, p2: float) -> float: ...
def diff_radians(p1: float, p2: float) -> float: ...
def midpoint_degrees(x1: float, x0: float) -> float: ...
def midpoint_radians(x1: float, x0: float) -> float: ...
def csnorm(p: int) -> int: ...
def difcsn(p1: int, p2: int) -> int: ...
def difcs2n(p1: int, p2: int) -> int: ...
def d2l(x: float) -> int: ...
def chebyshev_eval(x: float, coeffs: list[float]) -> float: ...
def chebyshev_deriv(x: float, coeffs: list[float]) -> float: ...
def poly_eval(coeffs: list[float], x: float) -> float: ...
def cross_prod(
    a: tuple[float, float, float], b: tuple[float, float, float]
) -> tuple[float, float, float]: ...
def dot_prod_unit(
    x: tuple[float, float, float], y: tuple[float, float, float]
) -> float: ...
def rotate_x(
    pos: tuple[float, float, float], eps: float
) -> tuple[float, float, float]: ...
def rotate_x_sincos(
    pos: tuple[float, float, float], sineps: float, coseps: float
) -> tuple[float, float, float]: ...
def cartesian_to_polar(
    x: tuple[float, float, float],
) -> tuple[float, float, float]: ...
def polar_to_cartesian(
    l: tuple[float, float, float],
) -> tuple[float, float, float]: ...
def cartesian_to_polar_with_speed(
    x: tuple[float, float, float, float, float, float],
) -> tuple[float, float, float, float, float, float]: ...
def polar_to_cartesian_with_speed(
    l: tuple[float, float, float, float, float, float],
) -> tuple[float, float, float, float, float, float]: ...
def cotrans(
    xpo: tuple[float, float, float], eps: float
) -> tuple[float, float, float]: ...
def cotrans_with_speed(
    xpo: tuple[float, float, float, float, float, float], eps: float
) -> tuple[float, float, float, float, float, float]: ...
def split_degrees(ddeg: float, flags: SplitDegFlags) -> DegreeParts:
    """Decompose a degree value into sign/degrees/minutes/seconds.

    Alias: ``swe_split_deg``
    """
    ...

def split_degrees_for_mode(
    ddeg: float, flags: SplitDegFlags, sidereal_mode: SiderealMode | None
) -> DegreeParts: ...
def find_maximum(
    y00: float, y11: float, y2: float, dx: float
) -> tuple[float, float]: ...
def find_zero(
    y00: float, y11: float, y2: float, dx: float
) -> tuple[float, float] | None: ...
def armc_to_mc(armc_deg: float, eps_deg: float) -> float: ...
def owen_t0_icof(jd: float) -> tuple[float, int]: ...
def owen_chebyshev_basis(
    jd: float,
) -> tuple[
    int, tuple[float, float, float, float, float, float, float, float, float, float]
]: ...
