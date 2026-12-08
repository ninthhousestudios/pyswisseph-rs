import pathlib

import pytest

from swisseph_rs.config import AstroModels, EphemerisConfig, TopoPosition
from swisseph_rs.flags import SiderealBits
from swisseph_rs.types import (
    BiasModel,
    DeltaTModel,
    EphemerisSource,
    JplHorMode,
    JplHoraMode,
    NutationModel,
    PrecessionModel,
    SiderealMode,
    SiderealTimeModel,
)


# ---------------------------------------------------------------------------
# TopoPosition
# ---------------------------------------------------------------------------


def test_topo_keyword_only():
    t = TopoPosition(longitude=13.4, latitude=52.5, altitude=34.0)
    assert t.longitude == 13.4
    assert t.latitude == 52.5
    assert t.altitude == 34.0


def test_topo_positional_rejected():
    with pytest.raises(TypeError):
        TopoPosition(13.4, 52.5, 34.0)


def test_topo_frozen():
    t = TopoPosition(longitude=0.0, latitude=0.0, altitude=0.0)
    with pytest.raises(AttributeError):
        t.longitude = 1.0


def test_topo_repr():
    t = TopoPosition(longitude=13.4, latitude=52.5, altitude=34.0)
    r = repr(t)
    assert "TopoPosition" in r
    assert "13.4" in r
    assert "52.5" in r
    assert "34" in r


# ---------------------------------------------------------------------------
# AstroModels
# ---------------------------------------------------------------------------


def test_astro_models_defaults():
    a = AstroModels()
    assert a.delta_t == DeltaTModel.STEPHENSON_ETC_2020
    assert a.prec_longterm == PrecessionModel.VONDRAK_2011
    assert a.prec_shortterm == PrecessionModel.VONDRAK_2011
    assert a.nutation == NutationModel.IAU_2000B
    assert a.bias == BiasModel.IAU_2006
    assert a.jplhor_mode == JplHorMode.LONG_AGREEMENT
    assert a.jplhora_mode == JplHoraMode.V3
    assert a.sidereal_time == SiderealTimeModel.LONGTERM


def test_astro_models_override():
    a = AstroModels(nutation=NutationModel.IAU_2000A)
    assert a.nutation == NutationModel.IAU_2000A
    assert a.delta_t == DeltaTModel.STEPHENSON_ETC_2020


def test_astro_models_frozen():
    a = AstroModels()
    with pytest.raises(AttributeError):
        a.delta_t = DeltaTModel.STEPHENSON_1997


def test_astro_models_repr():
    r = repr(AstroModels())
    assert "AstroModels" in r
    assert "DeltaTModel" in r


# ---------------------------------------------------------------------------
# EphemerisConfig — defaults match Rust Default
# ---------------------------------------------------------------------------


def test_config_default_matches_rust():
    c = EphemerisConfig()
    assert c.ephemeris_source == EphemerisSource.MOSHIER
    assert c.ephe_path is None
    assert c.jpl_filename is None
    assert c.sidereal_mode is None
    assert c.sidereal_t0 == 0.0
    assert c.sidereal_ayan_t0 == 0.0
    assert int(c.sidereal_bits) == 0
    assert c.sidereal_t0_is_ut is False
    assert c.topographic is None
    assert isinstance(c.astro_models, AstroModels)
    assert c.astro_models.delta_t == DeltaTModel.STEPHENSON_ETC_2020
    assert c.tidal_acceleration is None
    assert c.delta_t_userdef is None
    assert c.extra_leap_seconds == []
    assert c.leap_seconds_file is None
    assert c.asteroid_numbers == []
    assert c.planet_moon_numbers == []


# ---------------------------------------------------------------------------
# EphemerisConfig — frozen
# ---------------------------------------------------------------------------


def test_config_frozen():
    c = EphemerisConfig()
    with pytest.raises(AttributeError):
        c.ephemeris_source = EphemerisSource.SWISS
    with pytest.raises(AttributeError):
        c.sidereal_t0 = 1.0


# ---------------------------------------------------------------------------
# EphemerisConfig — path handling
# ---------------------------------------------------------------------------


def test_config_ephe_path_str():
    c = EphemerisConfig(ephe_path="/tmp/ephe")
    assert isinstance(c.ephe_path, pathlib.Path)
    assert c.ephe_path == pathlib.Path("/tmp/ephe")


def test_config_ephe_path_pathlike():
    c = EphemerisConfig(ephe_path=pathlib.PurePosixPath("/tmp/ephe"))
    assert isinstance(c.ephe_path, pathlib.Path)
    assert c.ephe_path == pathlib.Path("/tmp/ephe")


def test_config_leap_seconds_file_path():
    c = EphemerisConfig(leap_seconds_file="/tmp/leaps.dat")
    assert isinstance(c.leap_seconds_file, pathlib.Path)
    assert c.leap_seconds_file == pathlib.Path("/tmp/leaps.dat")


# ---------------------------------------------------------------------------
# EphemerisConfig — keyword construction
# ---------------------------------------------------------------------------


def test_config_keyword_only():
    with pytest.raises(TypeError):
        EphemerisConfig(EphemerisSource.SWISS)


def test_config_custom_fields():
    topo = TopoPosition(longitude=13.4, latitude=52.5, altitude=34.0)
    models = AstroModels(nutation=NutationModel.IAU_1980)
    c = EphemerisConfig(
        ephemeris_source=EphemerisSource.SWISS,
        ephe_path="/data/ephe",
        jpl_filename="de441.eph",
        sidereal_mode=SiderealMode.LAHIRI,
        sidereal_t0=2451545.0,
        sidereal_ayan_t0=23.85,
        sidereal_bits=SiderealBits.ECL_T0,
        sidereal_t0_is_ut=True,
        topographic=topo,
        astro_models=models,
        tidal_acceleration=25.82,
        delta_t_userdef=0.001,
        extra_leap_seconds=[2024, 2028],
        leap_seconds_file="/data/leaps.dat",
        asteroid_numbers=[433, 4],
        planet_moon_numbers=[9501],
    )
    assert c.ephemeris_source == EphemerisSource.SWISS
    assert c.ephe_path == pathlib.Path("/data/ephe")
    assert c.jpl_filename == "de441.eph"
    assert c.sidereal_mode == SiderealMode.LAHIRI
    # For standard modes, set_sidereal_mode populates t0/ayan_t0 from the
    # mode's lookup table (user-provided values only apply to mode 255).
    assert c.sidereal_t0 == 2435553.5
    assert c.sidereal_ayan_t0 == pytest.approx(23.245524743, abs=1e-9)
    assert c.sidereal_bits == SiderealBits.ECL_T0
    assert c.sidereal_t0_is_ut is False
    assert c.topographic.longitude == 13.4
    assert c.astro_models.nutation == NutationModel.IAU_1980
    assert c.tidal_acceleration == 25.82
    assert c.delta_t_userdef == 0.001
    assert c.extra_leap_seconds == [2024, 2028]
    assert c.leap_seconds_file == pathlib.Path("/data/leaps.dat")
    assert c.asteroid_numbers == [433, 4]
    assert c.planet_moon_numbers == [9501]


def test_config_repr():
    r = repr(EphemerisConfig())
    assert "EphemerisConfig" in r
    assert "EphemerisSource.MOSHIER" in r


# ---------------------------------------------------------------------------
# Top-level re-exports
# ---------------------------------------------------------------------------


def test_top_level_reexport():
    import swisseph_rs

    assert swisseph_rs.EphemerisConfig is EphemerisConfig
    assert swisseph_rs.TopoPosition is TopoPosition
    assert swisseph_rs.AstroModels is AstroModels
