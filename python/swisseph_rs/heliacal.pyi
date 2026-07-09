# SPDX-License-Identifier: AGPL-3.0-or-later
from typing import Never, Self, final

from swisseph_rs.ephemeris import Ephemeris
from swisseph_rs.flags import CalcFlags, HeliacalFlags, RiseSetFlags, VisLimFlags
from swisseph_rs.types import Body

__all__ = [
    "HeliacalAngleResult",
    "HeliacalEvent",
    "HeliacalEventType",
    "HeliacalPheno",
    "VisLimitResult",
    "airmass",
    "app_alt_from_topo_alt",
    "azalt_cart",
    "bcity",
    "bday",
    "bm",
    "bn",
    "bsky",
    "btwi",
    "calc_rise_and_set",
    "cva",
    "default_heliacal_parameters",
    "deltam",
    "distance_angle",
    "find_conjunct_sun",
    "get_acronychal_day",
    "get_asc_obl_with_sun",
    "get_heliacal_day",
    "get_heliacal_details",
    "heliacal_angle",
    "heliacal_angle_core",
    "heliacal_pheno_ut",
    "heliacal_ut",
    "hour_angle",
    "ka",
    "kelvin",
    "koz",
    "kr",
    "kt",
    "kw",
    "magnitude",
    "moon_phase",
    "moons_brightness",
    "my_rise_trans",
    "object_loc",
    "object_to_body",
    "optic_factor",
    "pres_e_from_pres_s",
    "pupil_dia",
    "rise_set",
    "sun_ra",
    "tanh_manual",
    "temp_e_from_temp_s",
    "time_limit_invisible",
    "time_optimum_visibility",
    "tolower_string_star",
    "topo_alt_from_app_alt",
    "topo_arc_visionis",
    "topo_arcus_visionis",
    "vis_lim_magn",
    "vis_limit_mag",
    "xext",
    "xlay",
]

@final
class HeliacalEventType:
    MORNING_FIRST: HeliacalEventType
    EVENING_LAST: HeliacalEventType
    EVENING_FIRST: HeliacalEventType
    MORNING_LAST: HeliacalEventType
    ACRONYMCHAL_RISING: HeliacalEventType
    ACRONYMCHAL_SETTING: HeliacalEventType
    def __new__(cls, value: int) -> Self: ...
    def __int__(self) -> int: ...

@final
class VisLimitResult:
    limiting_magnitude: float
    altitude_object: float
    azimuth_object: float
    altitude_sun: float
    azimuth_sun: float
    altitude_moon: float
    azimuth_moon: float
    magnitude_object: float
    vision: VisLimFlags
    below_horizon: bool
    def __new__(cls, _: Never, /) -> Self: ...

@final
class HeliacalAngleResult:
    optimal_altitude: float
    arcus_visionis: float
    sun_altitude_diff: float
    def __new__(cls, _: Never, /) -> Self: ...

@final
class HeliacalPheno:
    tc_altitude: float
    tc_apparent_altitude: float
    gc_altitude: float
    azimuth_object: float
    tc_sun_altitude: float
    sun_azimuth: float
    tav_act: float
    arcv_act: float
    daz_act: float
    arcl_act: float
    kact: float
    min_tav: float
    t_first_vr: float
    t_best_vr: float
    t_last_vr: float
    t_best_yallop: float
    w_moon: float
    q_yallop: float
    q_crit: float
    par_o: float
    magn_o: float
    rise_o: float
    rise_s: float
    lag: float
    t_vis_vr: float
    l_moon: float
    elongation: float
    illumination: float
    def __new__(cls, _: Never, /) -> Self: ...
    def as_array(self) -> list[float]: ...

@final
class HeliacalEvent:
    start_visible: float
    optimum_visibility: float
    end_visible: float
    def __new__(cls, _: Never, /) -> Self: ...

def object_to_body(name: str) -> Body | None: ...
def tolower_string_star(name: str) -> str: ...
def default_heliacal_parameters(
    datm: list[float], dgeo: list[float], dobs: list[float], helflag: HeliacalFlags
) -> tuple[list[float], list[float]]: ...
def tanh_manual(x: float) -> float: ...
def kelvin(temp: float) -> float: ...
def topo_alt_from_app_alt(app_alt: float, temp_e: float, pres_e: float) -> float: ...
def app_alt_from_topo_alt(
    topo_alt: float, temp_e: float, pres_e: float, helflag: HeliacalFlags
) -> float: ...
def hour_angle(topo_alt: float, topo_decl: float, lat: float) -> float: ...
def distance_angle(
    lat_a: float, long_a: float, lat_b: float, long_b: float
) -> float: ...
def temp_e_from_temp_s(temp_s: float, height_eye: float, lapse: float) -> float: ...
def pres_e_from_pres_s(temp_s: float, press: float, height_eye: float) -> float: ...
def kw(height_eye: float, temp_s: float, rh: float) -> float: ...
def koz(alt_s: float, sunra: float, lat: float) -> float: ...
def kr(alt_s: float, height_eye: float) -> float: ...
def ka(
    alt_s: float,
    sunra: float,
    lat: float,
    height_eye: float,
    temp_s: float,
    rh: float,
    vr: float,
) -> float: ...
def kt(
    alt_s: float,
    sunra: float,
    lat: float,
    height_eye: float,
    temp_s: float,
    rh: float,
    vr: float,
    ext_type: int,
) -> float: ...
def airmass(app_alt_o: float, press: float) -> float: ...
def xext(scale_h: float, zend: float, press: float) -> float: ...
def xlay(scale_h: float, zend: float, press: float) -> float: ...
def deltam(
    alt_o: float,
    alt_s: float,
    sunra: float,
    lat: float,
    height_eye: float,
    datm: list[float],
    helflag: HeliacalFlags,
) -> float: ...
def cva(b: float, sn: float, helflag: HeliacalFlags) -> float: ...
def pupil_dia(age: float, b: float) -> float: ...
def optic_factor(
    bback: float,
    k_x: float,
    dobs: list[float],
    is_moon: bool,
    type_factor: int,
    helflag: HeliacalFlags,
) -> float: ...
def moons_brightness(dist: float, phasemoon: float) -> float: ...
def moon_phase(alt_m: float, azi_m: float, alt_s: float, azi_s: float) -> float: ...
def bn(
    alt_o: float,
    jdn_days_ut: float,
    alt_s: float,
    sunra: float,
    lat: float,
    height_eye: float,
    datm: list[float],
    helflag: HeliacalFlags,
) -> float: ...
def bm(
    alt_o: float,
    azi_o: float,
    alt_m: float,
    azi_m: float,
    alt_s: float,
    azi_s: float,
    sunra: float,
    lat: float,
    height_eye: float,
    datm: list[float],
    helflag: HeliacalFlags,
) -> float: ...
def btwi(
    alt_o: float,
    azi_o: float,
    alt_s: float,
    azi_s: float,
    sunra: float,
    lat: float,
    height_eye: float,
    datm: list[float],
    helflag: HeliacalFlags,
) -> float: ...
def bday(
    alt_o: float,
    azi_o: float,
    alt_s: float,
    azi_s: float,
    sunra: float,
    lat: float,
    height_eye: float,
    datm: list[float],
    helflag: HeliacalFlags,
) -> float: ...
def bcity(value: float) -> float: ...
def bsky(
    alt_o: float,
    azi_o: float,
    alt_m: float,
    azi_m: float,
    jdn_days_ut: float,
    alt_s: float,
    azi_s: float,
    sunra: float,
    lat: float,
    height_eye: float,
    datm: list[float],
    helflag: HeliacalFlags,
) -> float: ...
def sun_ra(jdn_days_ut: float) -> float: ...
def vis_lim_magn(
    dobs: list[float],
    alt_o: float,
    azi_o: float,
    alt_m: float,
    azi_m: float,
    jdn_days_ut: float,
    alt_s: float,
    azi_s: float,
    sunra: float,
    lat: float,
    height_eye: float,
    datm: list[float],
    helflag: HeliacalFlags,
) -> tuple[float, VisLimFlags]: ...
def topo_arc_visionis(
    magn: float,
    dobs: list[float],
    alt_o: float,
    azi_o: float,
    alt_m: float,
    azi_m: float,
    jdn_days_ut: float,
    azi_s: float,
    sunra: float,
    lat: float,
    height_eye: float,
    datm: list[float],
    helflag: HeliacalFlags,
) -> float: ...
def heliacal_angle_core(
    magn: float,
    dobs: list[float],
    azi_o: float,
    alt_m: float,
    azi_m: float,
    jdn_days_ut: float,
    azi_s: float,
    dgeo: list[float],
    datm: list[float],
    helflag: HeliacalFlags,
) -> HeliacalAngleResult: ...
def object_loc(
    eph: Ephemeris,
    jd_ut: float,
    dgeo: list[float],
    datm: list[float],
    object_name: str,
    angle: int,
    epheflag: CalcFlags,
    helflag: HeliacalFlags,
) -> float: ...
def azalt_cart(
    eph: Ephemeris,
    jd_ut: float,
    dgeo: list[float],
    datm: list[float],
    object_name: str,
    epheflag: CalcFlags,
    helflag: HeliacalFlags,
) -> tuple[float, float, float, float, float, float]: ...
def magnitude(
    eph: Ephemeris,
    jd_ut: float,
    dgeo: list[float],
    object_name: str,
    epheflag: CalcFlags,
    helflag: HeliacalFlags,
) -> float: ...
def calc_rise_and_set(
    eph: Ephemeris,
    tjd_start: float,
    ipl: Body,
    dgeo: list[float],
    datm: list[float],
    eventflag: RiseSetFlags,
    epheflag: CalcFlags,
    helflag: HeliacalFlags,
) -> float: ...
def my_rise_trans(
    eph: Ephemeris,
    tjd: float,
    ipl: Body,
    starname: str | None,
    eventtype: RiseSetFlags,
    epheflag: CalcFlags,
    helflag: HeliacalFlags,
    dgeo: list[float],
    datm: list[float],
) -> float: ...
def rise_set(
    eph: Ephemeris,
    jdn_days_ut: float,
    dgeo: list[float],
    datm: list[float],
    object_name: str,
    rs_event: RiseSetFlags,
    epheflag: CalcFlags,
    helflag: HeliacalFlags,
    rim: int,
) -> float: ...
def vis_limit_mag(
    eph: Ephemeris,
    tjd_ut: float,
    dgeo: list[float],
    datm: list[float],
    dobs: list[float],
    object_name: str,
    epheflag: CalcFlags,
    helflag: HeliacalFlags,
) -> VisLimitResult:
    """Limiting visual magnitude of an object at ``tjd_ut`` (UT1).

    Alias: ``swe_vis_limit_mag``
    """
    ...

def topo_arcus_visionis(
    tjd_ut: float,
    dgeo: list[float],
    datm: list[float],
    dobs: list[float],
    helflag: HeliacalFlags,
    mag: float,
    azi_obj: float,
    alt_obj: float,
    azi_sun: float,
    azi_moon: float,
    alt_moon: float,
) -> float:
    """Topocentric arcus visionis at ``tjd_ut`` (UT1), degrees.

    Alias: ``swe_topo_arcus_visionis``
    """
    ...

def heliacal_angle(
    tjd_ut: float,
    dgeo: list[float],
    datm: list[float],
    dobs: list[float],
    helflag: HeliacalFlags,
    mag: float,
    azi_obj: float,
    azi_sun: float,
    azi_moon: float,
    alt_moon: float,
) -> HeliacalAngleResult:
    """Heliacal angle (optimal altitude / arcus visionis) at ``tjd_ut`` (UT1).

    Alias: ``swe_heliacal_angle``
    """
    ...

def heliacal_pheno_ut(
    eph: Ephemeris,
    tjd_ut: float,
    dgeo: list[float],
    datm: list[float],
    dobs: list[float],
    object_name: str,
    event: HeliacalEventType,
    epheflag: CalcFlags,
    helflag: HeliacalFlags,
) -> HeliacalPheno:
    """Heliacal phenomena report at ``tjd_ut`` (UT1).

    Alias: ``swe_heliacal_pheno_ut``
    """
    ...

def find_conjunct_sun(
    eph: Ephemeris,
    tjd_start: float,
    ipl: Body,
    epheflag: CalcFlags,
    type_event: int,
) -> float: ...
def get_asc_obl_with_sun(
    eph: Ephemeris,
    tjd_start: float,
    ipl: Body,
    starname: str | None,
    epheflag: CalcFlags,
    evtyp: int,
    dperiod: float,
    dgeo: list[float],
) -> float: ...
def get_heliacal_day(
    eph: Ephemeris,
    tjd: float,
    dgeo: list[float],
    datm: list[float],
    dobs: list[float],
    object_name: str,
    epheflag: CalcFlags,
    helflag: HeliacalFlags,
    type_event: int,
) -> float: ...
def get_acronychal_day(
    eph: Ephemeris,
    tjd: float,
    dgeo: list[float],
    datm: list[float],
    dobs: list[float],
    object_name: str,
    epheflag: CalcFlags,
    helflag: HeliacalFlags,
    type_event: int,
) -> float: ...
def time_optimum_visibility(
    eph: Ephemeris,
    tjd: float,
    dgeo: list[float],
    datm: list[float],
    dobs: list[float],
    object_name: str,
    epheflag: CalcFlags,
    helflag: HeliacalFlags,
) -> tuple[float, bool]: ...
def time_limit_invisible(
    eph: Ephemeris,
    tjd: float,
    dgeo: list[float],
    datm: list[float],
    dobs: list[float],
    object_name: str,
    epheflag: CalcFlags,
    helflag: HeliacalFlags,
    direct: float,
) -> tuple[bool, float]:
    """Returns ``(uncertain, tret)`` — the boundary time beyond which the object
    becomes invisible, and whether the result is uncertain due to a
    scotopic/photopic vision-mode transition.
    """
    ...

def get_heliacal_details(
    eph: Ephemeris,
    tday: float,
    dgeo: list[float],
    datm: list[float],
    dobs: list[float],
    object_name: str,
    epheflag: CalcFlags,
    helflag: HeliacalFlags,
    type_event: int,
) -> tuple[float, float, float]: ...
def heliacal_ut(
    eph: Ephemeris,
    tjd_start_ut: float,
    dgeo: list[float],
    datm: list[float],
    dobs: list[float],
    object_name: str,
    event: HeliacalEventType,
    epheflag: CalcFlags,
    helflag: HeliacalFlags,
) -> HeliacalEvent:
    """Finds the next heliacal event after ``tjd_start_ut`` (UT1).

    Alias: ``swe_heliacal_ut``
    """
    ...
