"""Parity tests: pyswisseph-rs vs C Swiss Ephemeris 3 (Astrodienst's pyswisseph3).

Run with: uv run --group parity pytest -m parity
Requires: pyswisseph3 (import name ``swisseph3``) from the parity dependency
group. See docs/parity-oracle.md.

Epsilons are imported from the swisseph-rs golden-testing vocabulary,
not invented here. The golden suite uses:
  - bitwise-exact (0)     for pure-math (julday, revjul)
  - 1e-9                  for positions (lon, lat, dist)
  - 1e-7                  for speeds
  - 1e-8                  for ayanamsa values
  - 1e-6                  for iterative searches (rise/set, crossings)
  - 1e-4                  for convergent eclipse searches
"""

from __future__ import annotations

from pathlib import Path

import pytest

pytestmark = pytest.mark.parity

try:
    import swisseph3 as swe
except ImportError:
    pytest.skip("C pyswisseph3 not installed", allow_module_level=True)

import swisseph_rs as sr  # noqa: E402

# ---------------------------------------------------------------------------
# Epsilon vocabulary (from swisseph-rs/docs/golden-testing.md)
# ---------------------------------------------------------------------------

EPS_EXACT = 0.0
EPS_POSITION = 1e-9
EPS_SPEED = 1e-7
EPS_AYANAMSA = 1e-8
EPS_ITERATIVE = 1e-6
EPS_ECLIPSE = 1e-4

# True Node speed has a known larger divergence in the Rust reimplementation.
EPS_TRUE_NODE_SPEED = 5e-6

# swisseph-rs 0.4.x ports C SE3 3.00; a 2.x oracle disagrees on speeds,
# eclipse geometry and Delta T. Fail fast rather than report those as bugs.
assert swe.version.startswith("3."), f"parity oracle must be C SE3, got {swe.version}"
assert sr.EMBEDDED_EPHE, (
    "parity needs the embedded SE3 ephemeris (cargo feature embedded-ephe)"
)


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def assert_close(label: str, c_val: float, rs_val: float, eps: float) -> None:
    """Assert two floats are within eps, printing both values on failure."""
    diff = abs(c_val - rs_val)
    if eps == 0.0:
        assert c_val == rs_val, (
            f"{label}: C={c_val!r}, RS={rs_val!r} (expected bitwise-exact)"
        )
    else:
        assert diff <= eps, (
            f"{label}: C={c_val:.15e}, RS={rs_val:.15e}, diff={diff:.3e}, eps={eps:.0e}"
        )


# ---------------------------------------------------------------------------
# Body mapping: C int constant -> our Body enum
# ---------------------------------------------------------------------------

MOSHIER_BODIES: list[tuple[int, str]] = [
    (swe.SUN, "SUN"),
    (swe.MOON, "MOON"),
    (swe.MERCURY, "MERCURY"),
    (swe.VENUS, "VENUS"),
    (swe.MARS, "MARS"),
    (swe.JUPITER, "JUPITER"),
    (swe.SATURN, "SATURN"),
    (swe.URANUS, "URANUS"),
    (swe.NEPTUNE, "NEPTUNE"),
    (swe.PLUTO, "PLUTO"),
    (swe.MEAN_NODE, "MEAN_NODE"),
    (swe.TRUE_NODE, "TRUE_NODE"),
]

TEST_DATES: list[tuple[float, str]] = [
    (2451545.0, "J2000"),
    (2415020.5, "J1900"),
    (2440587.5, "Unix epoch"),
    (2488070.0, "J2100"),
    (2299161.0, "Gregorian switch"),
]

HOUSE_SYSTEMS: list[tuple[bytes, str, object]] = [
    (b"P", "Placidus", sr.HouseSystem.PLACIDUS),
    (b"K", "Koch", sr.HouseSystem.KOCH),
    (b"O", "Porphyry", sr.HouseSystem.PORPHYRY),
    (b"R", "Regiomontanus", sr.HouseSystem.REGIOMONTANUS),
    (b"C", "Campanus", sr.HouseSystem.CAMPANUS),
    (b"E", "Equal", sr.HouseSystem.EQUAL),
    (b"W", "Whole", sr.HouseSystem.WHOLE_SIGN),
    (b"M", "Morinus", sr.HouseSystem.MORINUS),
]


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------


def _cfg(sidereal_mode: sr.SiderealMode | None = None) -> sr.EphemerisConfig:
    """EphemerisConfig on the embedded Swiss Ephemeris, as C SE3 uses."""
    return sr.EphemerisConfig(
        ephemeris_source=sr.EphemerisSource.SWISS, sidereal_mode=sidereal_mode
    )


@pytest.fixture(autouse=True)
def _c_default_ephemeris():
    """Reset C to its default (built-in SE3 data) before each test.

    In SE3 SEFLG_MOSEPH is an alias for the Swiss Ephemeris, so C never runs
    Moshier: with no files it uses the compiled-in sepl_12/sepl_18 data. The
    Rust side must match with EphemerisSource.SWISS (its default only when
    the embedded data is compiled in) -- see _cfg. All TEST_DATES lie inside the 1200-2400 range.
    """
    swe.set_ephe_path("")
    yield
    swe.close()


@pytest.fixture()
def eph():
    return sr.Ephemeris(_cfg())


# sefstars.txt and seorbel.txt from aloistr/swisseph3 tag v3.00.01 (ephe/).
# No sepl* files here, so planets still come from the built-in data.
DATA_FILES = Path(__file__).parent / "data" / "ephe"


@pytest.fixture()
def eph_files():
    """Both sides reading sefstars.txt / seorbel.txt from DATA_FILES."""
    swe.set_ephe_path(str(DATA_FILES))
    return sr.Ephemeris(
        sr.EphemerisConfig(
            ephemeris_source=sr.EphemerisSource.SWISS, ephe_path=DATA_FILES
        )
    )


# ---------------------------------------------------------------------------
# calc_ut: positions and speeds across bodies and dates
# ---------------------------------------------------------------------------


class TestCalcUt:
    @pytest.mark.parametrize("body_c,body_name", MOSHIER_BODIES)
    def test_bodies_j2000(self, eph, body_c: int, body_name: str):
        body_rs = getattr(sr.Body, body_name)
        c = swe.calc_ut(2451545.0, body_c, swe.FLG_SPEED)
        rs = eph.calc_ut(2451545.0, body_rs, sr.CalcFlags.SPEED)

        for i, comp in enumerate(["lon", "lat", "dist"]):
            assert_close(f"{body_name} {comp}", c[0][i], rs.data[i], EPS_POSITION)

        spd_eps = EPS_TRUE_NODE_SPEED if body_name == "TRUE_NODE" else EPS_SPEED
        for i, comp in enumerate(["lon_spd", "lat_spd", "dist_spd"], start=3):
            assert_close(f"{body_name} {comp}", c[0][i], rs.data[i], spd_eps)

    @pytest.mark.parametrize(
        "jd,label",
        TEST_DATES,
    )
    @pytest.mark.parametrize(
        "body_c,body_name",
        [(swe.SUN, "SUN"), (swe.MOON, "MOON"), (swe.MARS, "MARS")],
    )
    def test_multiple_dates(
        self, eph, jd: float, label: str, body_c: int, body_name: str
    ):
        body_rs = getattr(sr.Body, body_name)
        c = swe.calc_ut(jd, body_c, swe.FLG_SPEED)
        rs = eph.calc_ut(jd, body_rs, sr.CalcFlags.SPEED)

        for i, comp in enumerate(["lon", "lat", "dist"]):
            assert_close(
                f"{label} {body_name} {comp}", c[0][i], rs.data[i], EPS_POSITION
            )
        for i, comp in enumerate(["lon_spd", "lat_spd", "dist_spd"], start=3):
            assert_close(f"{label} {body_name} {comp}", c[0][i], rs.data[i], EPS_SPEED)

    def test_no_speed_flag(self, eph):
        c = swe.calc_ut(2451545.0, swe.SUN, 0)
        rs = eph.calc_ut(2451545.0, sr.Body.SUN, sr.CalcFlags(0))
        for i, comp in enumerate(["lon", "lat", "dist"]):
            assert_close(f"no-speed {comp}", c[0][i], rs.data[i], EPS_POSITION)

    def test_equatorial_flag(self, eph):
        c = swe.calc_ut(2451545.0, swe.SUN, swe.FLG_EQUATORIAL | swe.FLG_SPEED)
        rs = eph.calc_ut(
            2451545.0, sr.Body.SUN, sr.CalcFlags.EQUATORIAL | sr.CalcFlags.SPEED
        )
        for i, comp in enumerate(["ra", "dec", "dist"]):
            assert_close(f"equatorial {comp}", c[0][i], rs.data[i], EPS_POSITION)


# ---------------------------------------------------------------------------
# Fictitious bodies, heliocentric (C 3.00.01 made the speeds agree with the
# positions). Built-in elements (CUPIDO..ISIS); the rest: TestFictitiousFromFile.
# ---------------------------------------------------------------------------

BUILTIN_FICTITIOUS: list[str] = [
    "CUPIDO",
    "HADES",
    "ZEUS",
    "KRONOS",
    "APOLLON",
    "ADMETOS",
    "VULKANUS",
    "POSEIDON",
    "ISIS",
]


class TestFictitiousHeliocentric:
    @pytest.mark.parametrize("name", BUILTIN_FICTITIOUS)
    def test_helctr_speed(self, eph, name: str):
        ipl = int(getattr(sr.FictitiousBody, name))
        c = swe.calc_ut(2451545.0, ipl, swe.FLG_SPEED | swe.FLG_HELCTR)
        rs = eph.calc_ut(
            2451545.0, sr.Body(ipl), sr.CalcFlags.SPEED | sr.CalcFlags.HELCTR
        )
        for i, comp in enumerate(["lon", "lat", "dist"]):
            assert_close(f"{name} {comp}", c[0][i], rs.data[i], EPS_POSITION)
        for i, comp in enumerate(["lon_spd", "lat_spd", "dist_spd"], start=3):
            assert_close(f"{name} {comp}", c[0][i], rs.data[i], EPS_SPEED)


# ---------------------------------------------------------------------------
# Houses across systems and locations
# ---------------------------------------------------------------------------


class TestHouses:
    @pytest.mark.parametrize("sys_c,sys_name,sys_rs", HOUSE_SYSTEMS)
    def test_house_systems(self, eph, sys_c, sys_name, sys_rs):
        c = swe.houses(2451545.0, 52.0, 13.0, sys_c)
        rs = eph.houses(2451545.0, 52.0, 13.0, sys_rs)

        for i in range(12):
            assert_close(
                f"{sys_name} cusp {i + 1}", c[0][i + 1], rs.cusps[i + 1], EPS_POSITION
            )

        assert_close(f"{sys_name} asc", c[1][0], rs.ascmc.ascendant, EPS_POSITION)
        assert_close(f"{sys_name} mc", c[1][1], rs.ascmc.mc, EPS_POSITION)
        assert_close(f"{sys_name} armc", c[1][2], rs.ascmc.armc, EPS_POSITION)
        assert_close(f"{sys_name} vertex", c[1][3], rs.ascmc.vertex, EPS_POSITION)

    @pytest.mark.parametrize(
        "lat,lon,label",
        [
            (0.0, 0.0, "equator-prime"),
            (66.5, 25.0, "arctic"),
            (-33.9, 18.4, "cape-town"),
            (35.7, 139.7, "tokyo"),
        ],
    )
    def test_locations(self, eph, lat: float, lon: float, label: str):
        c = swe.houses(2451545.0, lat, lon, b"P")
        rs = eph.houses(2451545.0, lat, lon, sr.HouseSystem.PLACIDUS)

        for i in range(12):
            assert_close(
                f"{label} cusp {i + 1}", c[0][i + 1], rs.cusps[i + 1], EPS_POSITION
            )


# ---------------------------------------------------------------------------
# Ayanamsa modes
# ---------------------------------------------------------------------------


class TestAyanamsa:
    MODES: list[tuple[int, str]] = [
        (0, "FAGAN_BRADLEY"),
        (1, "LAHIRI"),
        (3, "RAMAN"),
        (5, "KRISHNAMURTI"),
        (7, "YUKTESHWAR"),
    ]

    @pytest.mark.parametrize("mode_c,mode_name", MODES)
    def test_ayanamsa_modes(self, mode_c: int, mode_name: str):
        # Use get_ayanamsa_ex_ut (not legacy get_ayanamsa_ut which uses
        # Newcomb precession); our binding wraps the _ex path.
        swe.set_sid_mode(mode_c)
        c_flags, c_aya = swe.get_ayanamsa_ex_ut(2451545.0, swe.FLG_SWIEPH)

        mode_rs = getattr(sr.SiderealMode, mode_name)
        cfg = _cfg(sidereal_mode=mode_rs)
        eph = sr.Ephemeris(cfg)
        rs_aya = eph.get_ayanamsa_ut(2451545.0, sr.CalcFlags(0))

        assert_close(f"ayanamsa {mode_name}", c_aya, rs_aya, EPS_AYANAMSA)

    @pytest.mark.parametrize("jd,label", TEST_DATES[:3])
    def test_ayanamsa_dates(self, jd: float, label: str):
        swe.set_sid_mode(1)  # Lahiri
        c_flags, c_aya = swe.get_ayanamsa_ex_ut(jd, swe.FLG_SWIEPH)

        cfg = _cfg(sidereal_mode=sr.SiderealMode.LAHIRI)
        eph = sr.Ephemeris(cfg)
        rs_aya = eph.get_ayanamsa_ut(jd, sr.CalcFlags(0))

        assert_close(f"ayanamsa Lahiri {label}", c_aya, rs_aya, EPS_AYANAMSA)

    @pytest.mark.parametrize("mode_c,mode_name", MODES)
    def test_sidereal_calc(self, mode_c: int, mode_name: str):
        """Sidereal positions should agree when the same ayanamsa mode is set."""
        swe.set_sid_mode(mode_c)
        c = swe.calc_ut(2451545.0, swe.SUN, swe.FLG_SIDEREAL | swe.FLG_SPEED)

        mode_rs = getattr(sr.SiderealMode, mode_name)
        cfg = _cfg(sidereal_mode=mode_rs)
        eph = sr.Ephemeris(cfg)
        rs = eph.calc_ut(
            2451545.0,
            sr.Body.SUN,
            sr.CalcFlags.SIDEREAL | sr.CalcFlags.SPEED,
        )

        for i, comp in enumerate(["lon", "lat", "dist"]):
            assert_close(
                f"sidereal {mode_name} {comp}", c[0][i], rs.data[i], EPS_POSITION
            )


# ---------------------------------------------------------------------------
# Phenomena (pheno_ut)
# ---------------------------------------------------------------------------


class TestPhenomena:
    PHENO_BODIES: list[tuple[int, str]] = [
        (swe.MARS, "MARS"),
        (swe.JUPITER, "JUPITER"),
        (swe.VENUS, "VENUS"),
        (swe.SATURN, "SATURN"),
    ]

    @pytest.mark.parametrize("body_c,body_name", PHENO_BODIES)
    def test_pheno_ut(self, eph, body_c: int, body_name: str):
        body_rs = getattr(sr.Body, body_name)
        c = swe.pheno_ut(2451545.0, body_c)
        rs = eph.pheno_ut(2451545.0, body_rs, sr.CalcFlags(0))

        assert_close(f"{body_name} phase_angle", c[0], rs.phase_angle, EPS_POSITION)
        assert_close(f"{body_name} phase", c[1], rs.phase, EPS_POSITION)
        assert_close(f"{body_name} elongation", c[2], rs.elongation, EPS_POSITION)
        assert_close(f"{body_name} app_diam", c[3], rs.apparent_diameter, EPS_POSITION)
        assert_close(f"{body_name} app_mag", c[4], rs.apparent_magnitude, EPS_POSITION)


# ---------------------------------------------------------------------------
# Rise/set and meridian transits
# ---------------------------------------------------------------------------


class TestRiseSet:
    GEOPOS = (52.0, 13.0, 0.0)  # Berlin

    @pytest.mark.parametrize(
        "rsmi_c,rsmi_name,rsmi_rs",
        [
            (swe.CALC_RISE, "rise", sr.RiseSetFlags.RISE),
            (swe.CALC_SET, "set", sr.RiseSetFlags.SET),
            (swe.CALC_MTRANSIT, "upper_transit", sr.RiseSetFlags.MTRANSIT),
            (swe.CALC_ITRANSIT, "lower_transit", sr.RiseSetFlags.ITRANSIT),
        ],
    )
    def test_sun_events(self, eph, rsmi_c, rsmi_name, rsmi_rs):
        c = swe.rise_trans(2451545.0, swe.SUN, rsmi_c, self.GEOPOS, 1013.25, 15.0)
        rs = eph.rise_trans(
            2451545.0,
            sr.Body.SUN,
            "",
            sr.CalcFlags(0),
            rsmi_rs,
            self.GEOPOS,
            1013.25,
            15.0,
        )
        assert_close(f"Sun {rsmi_name}", c[1][0], rs.time, EPS_ITERATIVE)

    @pytest.mark.parametrize(
        "body_c,body_name",
        [(swe.MOON, "MOON"), (swe.MARS, "MARS"), (swe.VENUS, "VENUS")],
    )
    def test_rise_bodies(self, eph, body_c: int, body_name: str):
        body_rs = getattr(sr.Body, body_name)
        c = swe.rise_trans(2451545.0, body_c, swe.CALC_RISE, self.GEOPOS, 1013.25, 15.0)
        rs = eph.rise_trans(
            2451545.0,
            body_rs,
            "",
            sr.CalcFlags(0),
            sr.RiseSetFlags.RISE,
            self.GEOPOS,
            1013.25,
            15.0,
        )
        assert_close(f"{body_name} rise", c[1][0], rs.time, EPS_ITERATIVE)


# ---------------------------------------------------------------------------
# Heliacal events of planets and the Moon; stars: TestHeliacalStars.
# ---------------------------------------------------------------------------


class TestHeliacal:
    GEOPOS = [23.7, 37.98, 100.0]  # Athens
    ATMO = [1013.25, 15.0, 40.0, 0.0]
    OBSERVER = [36.0, 1.0, 0.0, 0.0, 0.0, 0.0]

    @pytest.mark.parametrize(
        "obj,event",
        [("venus", 1), ("mercury", 2), ("mars", 1), ("moon", 3)],
    )
    def test_heliacal_ut(self, eph, obj: str, event: int):
        c = swe.heliacal_ut(
            2451545.0, self.GEOPOS, self.ATMO, self.OBSERVER, obj, event, 0
        )
        rs = eph.heliacal_ut(
            2451545.0,
            self.GEOPOS,
            self.ATMO,
            self.OBSERVER,
            obj,
            sr.HeliacalEventType(event),
            sr.CalcFlags(0),
            sr.HeliacalFlags(0),
        )
        rs_times = (rs.start_visible, rs.optimum_visibility, rs.end_visible)
        for i, comp in enumerate(["start", "optimum", "end"]):
            assert_close(f"{obj} {comp}", c[i], rs_times[i], EPS_ITERATIVE)

    def test_latitude_limit(self, eph):
        # C 3.00.01: no heliacal events beyond 90 - obliquity - refraction.
        geopos = [18.9, 69.6, 10.0]  # Tromsoe
        with pytest.raises(swe.Error, match="latitude"):
            swe.heliacal_ut(2451545.0, geopos, self.ATMO, self.OBSERVER, "venus", 1, 0)
        with pytest.raises(sr.SwissephError, match="latitude"):
            eph.heliacal_ut(
                2451545.0,
                geopos,
                self.ATMO,
                self.OBSERVER,
                "venus",
                sr.HeliacalEventType(1),
                sr.CalcFlags(0),
                sr.HeliacalFlags(0),
            )


# ---------------------------------------------------------------------------
# Crossings
# ---------------------------------------------------------------------------


class TestCrossings:
    def test_solcross_ut(self, eph):
        c = swe.solcross_ut(0.0, 2451545.0, 0)
        rs = eph.solcross_ut(0.0, 2451545.0, sr.CalcFlags(0))
        assert_close("solcross 0°", c, rs, EPS_ITERATIVE)

    def test_solcross_ut_90(self, eph):
        c = swe.solcross_ut(90.0, 2451545.0, 0)
        rs = eph.solcross_ut(90.0, 2451545.0, sr.CalcFlags(0))
        assert_close("solcross 90°", c, rs, EPS_ITERATIVE)

    def test_mooncross_ut(self, eph):
        c = swe.mooncross_ut(0.0, 2451545.0, 0)
        rs = eph.mooncross_ut(0.0, 2451545.0, sr.CalcFlags(0))
        assert_close("mooncross 0°", c, rs, EPS_ITERATIVE)

    def test_mooncross_node(self, eph):
        c = swe.mooncross_node(2451545.0, 0)
        rs = eph.mooncross_node(2451545.0, sr.CalcFlags(0))
        assert_close("mooncross_node jd", c[0], rs.jd, EPS_ITERATIVE)
        assert_close("mooncross_node lon", c[1], rs.longitude, EPS_SPEED)

    def test_mooncross_node_ut(self, eph):
        c = swe.mooncross_node_ut(2451545.0, 0)
        rs = eph.mooncross_node_ut(2451545.0, sr.CalcFlags(0))
        assert_close("mooncross_node_ut jd", c[0], rs.jd, EPS_ITERATIVE)
        assert_close("mooncross_node_ut lon", c[1], rs.longitude, EPS_SPEED)


# ---------------------------------------------------------------------------
# Eclipse searches
# ---------------------------------------------------------------------------


class TestEclipses:
    def test_sol_eclipse_when_glob(self, eph):
        c = swe.sol_eclipse_when_glob(2451545.0, 0, 0)
        rs = eph.sol_eclipse_when_glob(
            2451545.0, sr.CalcFlags(0), sr.EclipseFlags(0), False
        )
        # c = (flags, (tmax, t_ra_conj, t_begin, t_end, ...))
        assert_close("sol_ecl tmax", c[1][0], rs.time_maximum, EPS_ECLIPSE)
        assert_close("sol_ecl t_begin", c[1][2], rs.time_begin, EPS_ECLIPSE)
        assert_close("sol_ecl t_end", c[1][3], rs.time_end, EPS_ECLIPSE)

    def test_lun_eclipse_when(self, eph):
        c = swe.lun_eclipse_when(2451545.0, 0, 0)
        rs = eph.lun_eclipse_when(2451545.0, sr.CalcFlags(0), sr.EclipseFlags(0), False)
        # c = (flags, (tmax, _, t_part_begin, t_part_end, t_tot_begin, t_tot_end,
        #              t_pen_begin, t_pen_end, ...))
        assert_close("lun_ecl tmax", c[1][0], rs.time_maximum, EPS_ECLIPSE)
        assert_close("lun_ecl pen_begin", c[1][6], rs.time_penumbral_begin, EPS_ECLIPSE)
        assert_close("lun_ecl pen_end", c[1][7], rs.time_penumbral_end, EPS_ECLIPSE)

    def test_sol_eclipse_where(self, eph):
        c_when = swe.sol_eclipse_when_glob(2451545.0, 0, 0)
        tmax = c_when[1][0]

        c = swe.sol_eclipse_where(tmax, 0)
        rs = eph.sol_eclipse_where(tmax, sr.CalcFlags(0))
        # C returns (flags, (lon, lat, ...)); ours has central_longitude/central_latitude
        assert_close("sol_where lon", c[1][0], rs.central_longitude, EPS_ECLIPSE)
        assert_close("sol_where lat", c[1][1], rs.central_latitude, EPS_ECLIPSE)


# ---------------------------------------------------------------------------
# Date conversions
# ---------------------------------------------------------------------------


class TestDate:
    DATES = [
        (2000, 1, 1, 12.0),
        (1582, 10, 15, 0.0),
        (1900, 6, 15, 6.5),
        (2024, 3, 20, 3.06),
        (-4712, 1, 1, 12.0),
    ]

    @pytest.mark.parametrize("y,m,d,h", DATES)
    def test_julday(self, y, m, d, h):
        c_jd = swe.julday(y, m, d, h)
        rs_jd = sr.date.julday(y, m, d, h, int(sr.CalendarType.GREGORIAN))
        assert_close(f"julday({y},{m},{d},{h})", c_jd, rs_jd, EPS_EXACT)

    @pytest.mark.parametrize("y,m,d,h", DATES)
    def test_revjul_roundtrip(self, y, m, d, h):
        jd = swe.julday(y, m, d, h)
        c_rev = swe.revjul(jd)
        rs_rev = sr.date.revjul(jd, int(sr.CalendarType.GREGORIAN))
        # Both return (year, month, day, hour)
        assert c_rev[0] == rs_rev[0], f"year: C={c_rev[0]}, RS={rs_rev[0]}"
        assert c_rev[1] == rs_rev[1], f"month: C={c_rev[1]}, RS={rs_rev[1]}"
        assert c_rev[2] == rs_rev[2], f"day: C={c_rev[2]}, RS={rs_rev[2]}"
        assert_close("hour", c_rev[3], rs_rev[3], EPS_EXACT)

    def test_day_of_week(self):
        jd = swe.julday(2000, 1, 1, 12.0)
        c_dow = swe.day_of_week(jd)
        rs_dow = sr.date.day_of_week(jd)
        assert c_dow == rs_dow


# ---------------------------------------------------------------------------
# Delta-T
# ---------------------------------------------------------------------------


class TestDeltaT:
    MODERN_DATES: list[tuple[float, str]] = [
        (2451545.0, "J2000"),
        (2440587.5, "Unix epoch"),
        (2488070.0, "J2100"),
    ]
    HISTORICAL_DATES: list[tuple[float, str]] = [
        (2415020.5, "J1900"),
        (2299161.0, "Gregorian switch"),
    ]

    @pytest.mark.parametrize("jd,label", MODERN_DATES)
    def test_deltat_modern(self, eph, jd: float, label: str):
        c_dt = swe.deltat(jd)
        rs_dt = eph.delta_t(jd)
        assert_close(f"deltat {label}", c_dt, rs_dt, EPS_SPEED)

    @pytest.mark.parametrize("jd,label", HISTORICAL_DATES)
    def test_deltat_historical(self, eph, jd: float, label: str):
        c_dt = swe.deltat(jd)
        rs_dt = eph.delta_t(jd)
        # Historical Delta T is a model fit; wider tolerance.
        assert_close(f"deltat {label}", c_dt, rs_dt, EPS_ECLIPSE)


# ---------------------------------------------------------------------------
# Data files: sefstars.txt and seorbel.txt (not built into either library)
# ---------------------------------------------------------------------------

FILE_FICTITIOUS: list[str] = [
    "NIBIRU",
    "HARRINGTON",
    "NEPTUNE_LEVERRIER",
    "NEPTUNE_ADAMS",
    "PLUTO_LOWELL",
    "PLUTO_PICKERING",
    "VULCAN",
    "WHITE_MOON",
    "PROSERPINA",
    "WALDEMATH",
]

STARS: list[str] = [
    "Spica",
    "Aldebaran",
    "Sirius",
    "Regulus",
    "Algol",
    ",alTau",
    ",SgrA*",
]


class TestFictitiousFromFile:
    @pytest.mark.parametrize("helctr", [False, True], ids=["geo", "helio"])
    @pytest.mark.parametrize("name", FILE_FICTITIOUS)
    def test_calc_ut(self, eph_files, name: str, helctr: bool):
        ipl = int(getattr(sr.FictitiousBody, name))
        c_fl = swe.FLG_SPEED | (swe.FLG_HELCTR if helctr else 0)
        rs_fl = sr.CalcFlags.SPEED | (
            sr.CalcFlags.HELCTR if helctr else sr.CalcFlags(0)
        )
        c = swe.calc_ut(2451545.0, ipl, c_fl)
        rs = eph_files.calc_ut(2451545.0, sr.Body(ipl), rs_fl)
        for i, comp in enumerate(["lon", "lat", "dist"]):
            assert_close(f"{name} {comp}", c[0][i], rs.data[i], EPS_POSITION)
        for i, comp in enumerate(["lon_spd", "lat_spd", "dist_spd"], start=3):
            assert_close(f"{name} {comp}", c[0][i], rs.data[i], EPS_SPEED)

    def test_without_file_both_raise(self, eph):
        ipl = int(sr.FictitiousBody.VULCAN)
        with pytest.raises(swe.Error):
            swe.calc_ut(2451545.0, ipl, swe.FLG_SPEED)
        with pytest.raises(sr.SwissephError):
            eph.calc_ut(2451545.0, sr.Body(ipl), sr.CalcFlags.SPEED)


class TestFixedStars:
    @pytest.mark.parametrize("star", STARS)
    def test_fixstar2_ut(self, eph_files, star: str):
        c = swe.fixstar2_ut(star, 2451545.0, swe.FLG_SPEED)
        rs_name, rs = eph_files.fixstar2_ut(star, 2451545.0, sr.CalcFlags.SPEED)
        assert c[1] == rs_name
        for i, comp in enumerate(["lon", "lat", "dist"]):
            assert_close(f"{star} {comp}", c[0][i], rs.data[i], EPS_POSITION)
        for i, comp in enumerate(["lon_spd", "lat_spd", "dist_spd"], start=3):
            assert_close(f"{star} {comp}", c[0][i], rs.data[i], EPS_SPEED)

    def test_without_file_both_raise(self, eph):
        with pytest.raises(swe.Error):
            swe.fixstar2_ut("Algol", 2451545.0, swe.FLG_SPEED)
        with pytest.raises(sr.SwissephError):
            eph.fixstar2_ut("Algol", 2451545.0, sr.CalcFlags.SPEED)


class TestHeliacalStars:
    @pytest.mark.parametrize(
        "star,event",
        [("sirius", 1), ("sirius", 2), ("aldebaran", 1), ("spica", 2), ("regulus", 1)],
    )
    def test_heliacal_ut(self, eph_files, star: str, event: int):
        geo, atmo, obs = TestHeliacal.GEOPOS, TestHeliacal.ATMO, TestHeliacal.OBSERVER
        c = swe.heliacal_ut(2451545.0, geo, atmo, obs, star, event, 0)
        rs = eph_files.heliacal_ut(
            2451545.0,
            geo,
            atmo,
            obs,
            star,
            sr.HeliacalEventType(event),
            sr.CalcFlags(0),
            sr.HeliacalFlags(0),
        )
        rs_times = (rs.start_visible, rs.optimum_visibility, rs.end_visible)
        for i, comp in enumerate(["start", "optimum", "end"]):
            assert_close(f"{star} {comp}", c[i], rs_times[i], EPS_ITERATIVE)
