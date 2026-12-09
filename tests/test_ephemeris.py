import pytest

import swisseph_rs
from swisseph_rs import (
    Body,
    CalcFlags,
    CalcResult,
    Ephemeris,
    EphemerisConfig,
    EphemerisSource,
)
from swisseph_rs.types import FileDataKind

# Tests of Moshier behaviour (and spot values computed with it) name the
# source explicitly: the default is SWISS when the embedded ephemeris is in.
MOSHIER = EphemerisConfig(ephemeris_source=EphemerisSource.MOSHIER)


# ---------------------------------------------------------------------------
# Ephemeris — Moshier construction (no data files)
# ---------------------------------------------------------------------------


def test_moshier_construction():
    eph = Ephemeris(MOSHIER)
    assert isinstance(eph, Ephemeris)


def test_moshier_construction_explicit():
    cfg = EphemerisConfig(ephemeris_source=EphemerisSource.MOSHIER)
    eph = Ephemeris(cfg)
    assert isinstance(eph, Ephemeris)


# ---------------------------------------------------------------------------
# Ephemeris — Swiss construction error path
# ---------------------------------------------------------------------------


def test_embedded_ephe_compiled_in():
    # Every published wheel ships the SE3 built-in ephemeris (pyswisseph-rs/36).
    assert swisseph_rs.EMBEDDED_EPHE is True


@pytest.mark.skipif(not swisseph_rs.EMBEDDED_EPHE, reason="needs embedded-ephe")
def test_default_source_uses_embedded_swiss():
    # Deviation 8: with the built-in ephemeris, the default source is SWISS,
    # as in C SE3, so a default Ephemeris gives Swiss results.
    r = Ephemeris(EphemerisConfig()).calc(J2000, Body.SUN, CalcFlags.SPEED)
    assert CalcFlags.SWIEPH in r.flags_used


@pytest.mark.skipif(not swisseph_rs.EMBEDDED_EPHE, reason="needs embedded-ephe")
def test_swiss_without_ephe_path_uses_embedded():
    eph = Ephemeris(EphemerisConfig(ephemeris_source=EphemerisSource.SWISS))
    r = eph.calc(J2000, Body.SUN, CalcFlags.SWIEPH | CalcFlags.SPEED)
    assert CalcFlags.SWIEPH in r.flags_used
    assert abs(r.data[0] - 280.3689) < 1e-3


@pytest.mark.skipif(not swisseph_rs.EMBEDDED_EPHE, reason="needs embedded-ephe")
def test_swiss_embedded_out_of_range_raises():
    from swisseph_rs.errors import BeyondEphemerisLimits

    eph = Ephemeris(EphemerisConfig(ephemeris_source=EphemerisSource.SWISS))
    with pytest.raises(BeyondEphemerisLimits):
        eph.calc(J2000 + 600 * 365.25, Body.SUN, CalcFlags.SWIEPH)  # ~2600 CE


@pytest.mark.skipif(swisseph_rs.EMBEDDED_EPHE, reason="slim build only")
def test_swiss_missing_ephe_path_raises():
    cfg = EphemerisConfig(ephemeris_source=EphemerisSource.SWISS)
    with pytest.raises(Exception):
        Ephemeris(cfg)


def test_swiss_bad_path_raises():
    cfg = EphemerisConfig(
        ephemeris_source=EphemerisSource.SWISS,
        ephe_path="/nonexistent/path/to/ephe",
    )
    with pytest.raises(Exception):
        Ephemeris(cfg)


# ---------------------------------------------------------------------------
# Ephemeris.config()
# ---------------------------------------------------------------------------


def test_config_roundtrip():
    cfg = EphemerisConfig(tidal_acceleration=25.82)
    eph = Ephemeris(cfg)
    returned = eph.config()
    assert isinstance(returned, EphemerisConfig)
    assert returned.ephemeris_source == cfg.ephemeris_source


# ---------------------------------------------------------------------------
# Ephemeris.effective_config() — fallback cascade observable
# ---------------------------------------------------------------------------


def test_effective_config_no_override():
    cfg = MOSHIER
    eph = Ephemeris(cfg)
    eff = eph.effective_config(CalcFlags(0), cfg)
    assert eff.ephemeris_source == EphemerisSource.MOSHIER


def test_effective_config_swiss_falls_back_to_moshier():
    cfg = MOSHIER
    eph = Ephemeris(cfg)
    eff = eph.effective_config(CalcFlags.SWIEPH, cfg)
    assert eff.ephemeris_source == EphemerisSource.MOSHIER


def test_effective_config_jpl_falls_back_to_moshier():
    cfg = MOSHIER
    eph = Ephemeris(cfg)
    eff = eph.effective_config(CalcFlags.JPLEPH, cfg)
    assert eff.ephemeris_source == EphemerisSource.MOSHIER


# ---------------------------------------------------------------------------
# Ephemeris.leap_seconds()
# ---------------------------------------------------------------------------


def test_leap_seconds_returns_list():
    eph = Ephemeris(EphemerisConfig())
    ls = eph.leap_seconds()
    assert isinstance(ls, list)
    assert len(ls) > 0
    assert all(isinstance(v, int) for v in ls)


# ---------------------------------------------------------------------------
# Ephemeris.delta_t()
# ---------------------------------------------------------------------------


def test_delta_t_j2000():
    eph = Ephemeris(EphemerisConfig())
    dt = eph.delta_t(2451545.0)
    assert isinstance(dt, float)
    assert 0.0 < dt < 1.0


def test_delta_t_varies_with_epoch():
    eph = Ephemeris(EphemerisConfig())
    dt_2000 = eph.delta_t(2451545.0)
    dt_1900 = eph.delta_t(2415020.0)
    assert dt_2000 != dt_1900


# ---------------------------------------------------------------------------
# Ephemeris.get_planet_name()
# ---------------------------------------------------------------------------


def test_get_planet_name_sun():
    eph = Ephemeris(EphemerisConfig())
    assert eph.get_planet_name(Body.SUN) == "Sun"


def test_get_planet_name_moon():
    eph = Ephemeris(EphemerisConfig())
    assert eph.get_planet_name(Body.MOON) == "Moon"


def test_get_planet_name_chiron():
    eph = Ephemeris(EphemerisConfig())
    assert eph.get_planet_name(Body.CHIRON) == "Chiron"


# ---------------------------------------------------------------------------
# CalcResult — frozen pyclass
# ---------------------------------------------------------------------------


def test_calc_result_type_in_module():
    assert CalcResult.__module__ == "swisseph_rs.ephemeris"


# ---------------------------------------------------------------------------
# FileDataKind — enum values
# ---------------------------------------------------------------------------


def test_file_data_kind_values():
    assert int(FileDataKind.PLANET) == 0
    assert int(FileDataKind.MOON) == 1
    assert int(FileDataKind.MAIN_ASTEROID) == 2
    assert int(FileDataKind.ASTEROID) == 3
    assert int(FileDataKind.PLANET_MOON) == 4


def test_file_data_kind_equality():
    assert FileDataKind.PLANET == FileDataKind.PLANET
    assert FileDataKind.PLANET != FileDataKind.MOON


# ---------------------------------------------------------------------------
# Ephemeris.file_data() — Moshier has no files
# ---------------------------------------------------------------------------


def test_file_data_moshier_returns_none():
    eph = Ephemeris(MOSHIER)
    result = eph.file_data(FileDataKind.PLANET, 2451545.0)
    assert result is None


# ---------------------------------------------------------------------------
# Ephemeris.file_data_for_body() — Moshier has no files
# ---------------------------------------------------------------------------


def test_file_data_for_body_moshier_returns_none():
    eph = Ephemeris(MOSHIER)
    result = eph.file_data_for_body(Body.SUN, 2451545.0)
    assert result is None


# ---------------------------------------------------------------------------
# Ephemeris — frozen
# ---------------------------------------------------------------------------


def test_ephemeris_frozen():
    eph = Ephemeris(EphemerisConfig())
    with pytest.raises(AttributeError):
        eph.inner = None


# ---------------------------------------------------------------------------
# Ephemeris.__repr__
# ---------------------------------------------------------------------------


def test_ephemeris_repr():
    eph = Ephemeris(MOSHIER)
    r = repr(eph)
    assert "Ephemeris" in r
    assert "MOSHIER" in r


# ---------------------------------------------------------------------------
# Top-level re-exports
# ---------------------------------------------------------------------------


def test_top_level_reexport_ephemeris():
    import swisseph_rs

    assert swisseph_rs.Ephemeris is Ephemeris
    assert swisseph_rs.CalcResult is CalcResult


def test_submodule_reexport():
    from swisseph_rs.ephemeris import Ephemeris as EphFromSub

    assert EphFromSub is Ephemeris


def test_file_data_kind_from_types_accepted():
    from swisseph_rs.types import FileDataKind as FDK

    eph = Ephemeris(MOSHIER)
    result = eph.file_data(FDK.PLANET, 2451545.0)
    assert result is None


# ---------------------------------------------------------------------------
# Ephemeris.calc() — spot values
# ---------------------------------------------------------------------------

J2000 = 2451545.0


def test_calc_sun_longitude():
    eph = Ephemeris(MOSHIER)
    r = eph.calc(J2000, Body.SUN, CalcFlags.SPEED)
    assert isinstance(r, CalcResult)
    assert abs(r.data[0] - 280.368166558278) < 1e-6


def test_calc_moon_longitude():
    eph = Ephemeris(MOSHIER)
    r = eph.calc(J2000, Body.MOON, CalcFlags.SPEED)
    assert abs(r.data[0] - 223.3148945942656) < 1e-6


def test_calc_mars_no_speed():
    eph = Ephemeris(MOSHIER)
    r = eph.calc(J2000, Body.MARS, CalcFlags(0))
    assert abs(r.data[0] - 327.9627402812649) < 1e-6
    assert r.data[3] == 0.0
    assert r.data[4] == 0.0
    assert r.data[5] == 0.0


def test_calc_true_node():
    eph = Ephemeris(MOSHIER)
    r = eph.calc(J2000, Body.TRUE_NODE, CalcFlags.SPEED)
    assert abs(r.data[0] - 123.95332911114139) < 1e-6


def test_calc_equatorial():
    eph = Ephemeris(MOSHIER)
    r = eph.calc(J2000, Body.SUN, CalcFlags.SPEED | CalcFlags.EQUATORIAL)
    assert abs(r.data[0] - 281.2775703742019) < 1e-6
    assert abs(r.data[1] - (-23.03248395049781)) < 1e-6


def test_calc_swiss_flag_on_moshier_raises():
    """SE3: no silent fallback. Swiss requested on a Moshier ephemeris (no Swiss
    files loaded) raises instead of computing with Moshier."""
    from swisseph_rs.errors import EphemerisNotAvailable

    eph = Ephemeris(MOSHIER)
    with pytest.raises(EphemerisNotAvailable):
        eph.calc(J2000, Body.SUN, CalcFlags.SWIEPH | CalcFlags.SPEED)


def test_calc_returns_six_tuple():
    eph = Ephemeris(EphemerisConfig())
    r = eph.calc(J2000, Body.SUN, CalcFlags.SPEED)
    assert isinstance(r.data, tuple)
    assert len(r.data) == 6
    assert all(isinstance(v, float) for v in r.data)


# ---------------------------------------------------------------------------
# Ephemeris.calc() — error paths
# ---------------------------------------------------------------------------


@pytest.mark.skipif(swisseph_rs.EMBEDDED_EPHE, reason="embedded .se3 carries Chiron")
def test_calc_chiron_moshier_raises():
    from swisseph_rs.errors import EphemerisNotAvailable

    eph = Ephemeris(MOSHIER)
    with pytest.raises(EphemerisNotAvailable):
        eph.calc(J2000, Body.CHIRON, CalcFlags.SPEED)


@pytest.mark.skipif(not swisseph_rs.EMBEDDED_EPHE, reason="needs embedded-ephe")
def test_calc_chiron_from_embedded_on_moshier():
    # Main asteroids load from the embedded .se3 regardless of source.
    eph = Ephemeris(MOSHIER)
    r = eph.calc(J2000, Body.CHIRON, CalcFlags.SPEED)
    assert abs(r.data[0] - 251.6175) < 1e-3


# ---------------------------------------------------------------------------
# Ephemeris.calc_ut() — spot values
# ---------------------------------------------------------------------------


def test_calc_ut_sun():
    eph = Ephemeris(MOSHIER)
    r = eph.calc_ut(J2000, Body.SUN, CalcFlags.SPEED)
    assert isinstance(r, CalcResult)
    assert abs(r.data[0] - 280.36891967534336) < 1e-6


def test_calc_ut_differs_from_calc():
    """calc_ut applies delta_t internally, so the result differs from calc at the same JD."""
    eph = Ephemeris(EphemerisConfig())
    r_tt = eph.calc(J2000, Body.SUN, CalcFlags.SPEED)
    r_ut = eph.calc_ut(J2000, Body.SUN, CalcFlags.SPEED)
    assert r_tt.data[0] != r_ut.data[0]


# ---------------------------------------------------------------------------
# Ephemeris.calc_pctr() — error paths (Moshier not supported)
# ---------------------------------------------------------------------------


# ---------------------------------------------------------------------------
# Ephemeris.calc_with_config() / calc_ut_with_config()
# ---------------------------------------------------------------------------


def test_calc_with_config_matches_calc():
    cfg = EphemerisConfig()
    eph = Ephemeris(cfg)
    r = eph.calc(J2000, Body.SUN, CalcFlags.SPEED)
    r_wc = eph.calc_with_config(J2000, Body.SUN, CalcFlags.SPEED, cfg)
    assert abs(r.data[0] - r_wc.data[0]) < 1e-12


def test_calc_with_config_override():
    eph = Ephemeris(EphemerisConfig())
    cfg_other = EphemerisConfig(tidal_acceleration=25.82)
    r = eph.calc_with_config(J2000, Body.SUN, CalcFlags.SPEED, cfg_other)
    assert isinstance(r, CalcResult)


def test_calc_ut_with_config_matches_calc_ut():
    cfg = EphemerisConfig()
    eph = Ephemeris(cfg)
    r = eph.calc_ut(J2000, Body.SUN, CalcFlags.SPEED)
    r_wc = eph.calc_ut_with_config(J2000, Body.SUN, CalcFlags.SPEED, cfg)
    assert abs(r.data[0] - r_wc.data[0]) < 1e-12


# ---------------------------------------------------------------------------
# Ephemeris.calc_pctr() — error paths (Moshier not supported)
# ---------------------------------------------------------------------------


def test_calc_pctr_moshier_raises():
    from swisseph_rs.errors import CError

    eph = Ephemeris(MOSHIER)
    with pytest.raises(CError):
        eph.calc_pctr(J2000, Body.MOON, Body.SUN, CalcFlags.SPEED)


def test_calc_pctr_same_body_raises():
    from swisseph_rs.errors import CError

    eph = Ephemeris(EphemerisConfig())
    with pytest.raises(CError):
        eph.calc_pctr(J2000, Body.SUN, Body.SUN, CalcFlags.SPEED)
