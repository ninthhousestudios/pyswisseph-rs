import pathlib

import pytest

from swisseph_rs import EMBEDDED_EPHE, Ephemeris
from swisseph_rs.config import AstroModels, DeltaTTable, EphemerisConfig, TopoPosition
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
    assert a.prec_longterm == PrecessionModel.VONDRAK_OWEN
    assert a.prec_shortterm == PrecessionModel.VONDRAK_OWEN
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
    # Deviation 8 (CONTEXT.md): SWISS when the embedded ephemeris is compiled
    # in, else the Rust default (MOSHIER).
    expected = EphemerisSource.SWISS if EMBEDDED_EPHE else EphemerisSource.MOSHIER
    assert c.ephemeris_source == expected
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


@pytest.mark.parametrize(
    "kwarg", [{"extra_leap_seconds": [2024]}, {"leap_seconds_file": "/tmp/leaps.dat"}]
)
def test_config_leap_second_fields_removed(kwarg):
    # The leap-second table is fixed (date.LEAP_SECONDS); SE3 dropped
    # seleapsec.txt and the config knobs that fed it.
    with pytest.raises(TypeError):
        EphemerisConfig(**kwarg)
    c = EphemerisConfig()
    assert not hasattr(c, "extra_leap_seconds")
    assert not hasattr(c, "leap_seconds_file")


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
    assert c.asteroid_numbers == [433, 4]
    assert c.planet_moon_numbers == [9501]


def test_config_repr():
    r = repr(EphemerisConfig())
    assert "EphemerisConfig" in r
    source = "SWISS" if EMBEDDED_EPHE else "MOSHIER"
    assert f"ephemeris_source=EphemerisSource.{source}" in r


# ---------------------------------------------------------------------------
# Top-level re-exports
# ---------------------------------------------------------------------------


def test_top_level_reexport():
    import swisseph_rs

    assert swisseph_rs.EphemerisConfig is EphemerisConfig
    assert swisseph_rs.TopoPosition is TopoPosition
    assert swisseph_rs.AstroModels is AstroModels


# ---------------------------------------------------------------------------
# DeltaTTable / EphemerisConfig.delta_t_table
# ---------------------------------------------------------------------------

_TABLE_START = 1620


def test_delta_t_table_parse_overrides_year():
    t = DeltaTTable.parse(b"# comment\n2027 75.0\n")
    values = t.values()
    assert isinstance(values, list)
    assert values[0] == 124.0  # built-in 1620 entry survives
    assert values[2027 - _TABLE_START] == 75.0


def test_delta_t_table_builtin_ends_2027():
    # SE3 3.00 table: last built-in year is 2027 (swisseph-rs 0.4.0).
    assert len(DeltaTTable.parse(b"").values()) == 2027 - _TABLE_START + 1


def test_delta_t_table_parse_custom_base():
    t = DeltaTTable.parse(b"1621 5.0\n", [1.0, 2.0, 3.0])
    assert t.values()[:3] == [1.0, 5.0, 3.0]
    assert DeltaTTable.parse(b"", None) == DeltaTTable.parse(b"")


def test_delta_t_table_load_custom_base(tmp_path: pathlib.Path):
    (tmp_path / "swe_deltat.txt").write_text("1621 5.0\n")
    loaded = DeltaTTable.load(tmp_path, [1.0, 2.0, 3.0])
    assert loaded is not None
    assert loaded.values()[:3] == [1.0, 5.0, 3.0]


def test_delta_t_table_eq_and_hash():
    a = DeltaTTable.parse(b"")
    b = DeltaTTable.parse(b"# only a comment\n")
    assert a == b
    assert hash(a) == hash(b)
    assert a != DeltaTTable.parse(b"2027 75.0\n")


def test_delta_t_table_frozen():
    t = DeltaTTable.parse(b"")
    with pytest.raises(AttributeError):
        t.values = []


def test_delta_t_table_load(tmp_path: pathlib.Path):
    assert DeltaTTable.load(tmp_path) is None
    (tmp_path / "swe_deltat.txt").write_text("2027 75.0\n")
    loaded = DeltaTTable.load(tmp_path)
    assert loaded == DeltaTTable.parse(b"2027 75.0\n")


def test_delta_t_table_repr():
    assert repr(DeltaTTable.parse(b"")).startswith("DeltaTTable(years=1620..=")


def test_config_delta_t_table_default_none():
    assert EphemerisConfig().delta_t_table is None
    assert "delta_t_table=None" in repr(EphemerisConfig())


def test_config_delta_t_table_round_trips_through_ephemeris():
    t = DeltaTTable.parse(b"2027 75.0\n")
    cfg = EphemerisConfig(delta_t_table=t)
    assert cfg.delta_t_table == t
    assert Ephemeris(cfg).config().delta_t_table == t


def test_ephemeris_fills_delta_t_table_from_ephe_path(tmp_path: pathlib.Path):
    (tmp_path / "sedeltat.txt").write_text("2027 75.0\n")
    eph = Ephemeris(EphemerisConfig(ephe_path=tmp_path))
    assert eph.config().delta_t_table == DeltaTTable.parse(b"2027 75.0\n")
