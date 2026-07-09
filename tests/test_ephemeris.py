import pytest

from swisseph_rs import (
    Body,
    CalcFlags,
    CalcResult,
    Ephemeris,
    EphemerisConfig,
    EphemerisSource,
)
from swisseph_rs.types import FileData, FileDataKind


# ---------------------------------------------------------------------------
# Ephemeris — Moshier construction (no data files)
# ---------------------------------------------------------------------------


def test_moshier_construction():
    eph = Ephemeris(EphemerisConfig())
    assert isinstance(eph, Ephemeris)


def test_moshier_construction_explicit():
    cfg = EphemerisConfig(ephemeris_source=EphemerisSource.MOSHIER)
    eph = Ephemeris(cfg)
    assert isinstance(eph, Ephemeris)


# ---------------------------------------------------------------------------
# Ephemeris — Swiss construction error path
# ---------------------------------------------------------------------------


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
    assert returned.ephemeris_source == EphemerisSource.MOSHIER


# ---------------------------------------------------------------------------
# Ephemeris.effective_config() — fallback cascade observable
# ---------------------------------------------------------------------------


def test_effective_config_no_override():
    cfg = EphemerisConfig()
    eph = Ephemeris(cfg)
    eff = eph.effective_config(CalcFlags(0), cfg)
    assert eff.ephemeris_source == EphemerisSource.MOSHIER


def test_effective_config_swiss_falls_back_to_moshier():
    cfg = EphemerisConfig()
    eph = Ephemeris(cfg)
    eff = eph.effective_config(CalcFlags.SWIEPH, cfg)
    assert eff.ephemeris_source == EphemerisSource.MOSHIER


def test_effective_config_jpl_falls_back_to_moshier():
    cfg = EphemerisConfig()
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
    eph = Ephemeris(EphemerisConfig())
    result = eph.file_data(FileDataKind.PLANET, 2451545.0)
    assert result is None


# ---------------------------------------------------------------------------
# Ephemeris.file_data_for_body() — Moshier has no files
# ---------------------------------------------------------------------------


def test_file_data_for_body_moshier_returns_none():
    eph = Ephemeris(EphemerisConfig())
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
    eph = Ephemeris(EphemerisConfig())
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

    eph = Ephemeris(EphemerisConfig())
    result = eph.file_data(FDK.PLANET, 2451545.0)
    assert result is None
