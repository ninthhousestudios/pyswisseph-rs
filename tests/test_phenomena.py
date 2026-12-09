import pytest

from swisseph_rs import (
    Body,
    CalcFlags,
    Ephemeris,
    EphemerisConfig,
    NodApsMethod,
    NodesApsides,
    OrbitalElements,
    Phenomena,
)


@pytest.fixture
def eph():
    return Ephemeris(EphemerisConfig())


MOSEPH = CalcFlags(4)
J2000 = 2451545.0


# ---------------------------------------------------------------------------
# Phenomena (pheno / pheno_ut)
# ---------------------------------------------------------------------------


class TestPheno:
    def test_venus_spot_values(self, eph):
        p = eph.pheno(J2000, Body.VENUS, MOSEPH)
        assert isinstance(p, Phenomena)
        assert p.phase_angle == pytest.approx(58.9242, abs=1e-3)
        assert p.phase == pytest.approx(0.7581, abs=1e-3)
        assert p.elongation == pytest.approx(38.8496, abs=1e-3)
        assert p.apparent_diameter == pytest.approx(0.004075, abs=1e-5)
        assert p.apparent_magnitude == pytest.approx(-4.0661, abs=1e-3)
        assert p.horizontal_parallax == 0.0

    def test_moon_horizontal_parallax(self, eph):
        p = eph.pheno(J2000, Body.MOON, MOSEPH)
        assert p.horizontal_parallax == pytest.approx(0.9081, abs=1e-3)
        assert p.apparent_magnitude == pytest.approx(-8.565, abs=1e-2)

    def test_flags_used_returned(self, eph):
        p = eph.pheno(J2000, Body.VENUS, MOSEPH)
        assert isinstance(p.flags_used, CalcFlags)

    def test_pheno_ut_returns_phenomena(self, eph):
        p = eph.pheno_ut(J2000, Body.VENUS, MOSEPH)
        assert isinstance(p, Phenomena)
        assert p.phase_angle == pytest.approx(58.92, abs=0.1)

    def test_pheno_with_config(self, eph):
        p = eph.pheno_with_config(J2000, Body.VENUS, MOSEPH, EphemerisConfig())
        assert isinstance(p, Phenomena)
        assert p.elongation == pytest.approx(38.85, abs=0.1)

    def test_pheno_ut_with_config(self, eph):
        p = eph.pheno_ut_with_config(J2000, Body.VENUS, MOSEPH, EphemerisConfig())
        assert isinstance(p, Phenomena)

    def test_frozen(self, eph):
        p = eph.pheno(J2000, Body.VENUS, MOSEPH)
        with pytest.raises(AttributeError):
            p.phase_angle = 0.0

    def test_repr(self, eph):
        p = eph.pheno(J2000, Body.VENUS, MOSEPH)
        r = repr(p)
        assert "Phenomena(" in r
        assert "phase_angle=" in r


# ---------------------------------------------------------------------------
# Nodes & apsides (nod_aps / nod_aps_ut)
# ---------------------------------------------------------------------------


class TestNodAps:
    def test_mars_mean_nodes(self, eph):
        mean = NodApsMethod.MEAN
        n = eph.nod_aps(J2000, Body.MARS, MOSEPH, mean)
        assert isinstance(n, NodesApsides)
        assert n.ascending[0] == pytest.approx(7.6738, abs=1e-3)
        assert n.descending[0] == pytest.approx(248.8808, abs=1e-3)
        assert n.perihelion[0] == pytest.approx(313.2886, abs=1e-3)

    def test_mars_osculating(self, eph):
        oscu = NodApsMethod.OSCU
        n = eph.nod_aps(J2000, Body.MARS, MOSEPH, oscu)
        assert isinstance(n, NodesApsides)
        assert n.ascending[0] == pytest.approx(7.6767, abs=1e-3)

    def test_nod_aps_ut(self, eph):
        mean = NodApsMethod.MEAN
        n = eph.nod_aps_ut(J2000, Body.MARS, MOSEPH, mean)
        assert isinstance(n, NodesApsides)
        assert n.ascending[0] == pytest.approx(7.67, abs=0.1)

    def test_tuple_fields_are_6_element(self, eph):
        mean = NodApsMethod.MEAN
        n = eph.nod_aps(J2000, Body.MARS, MOSEPH, mean)
        assert len(n.ascending) == 6
        assert len(n.descending) == 6
        assert len(n.perihelion) == 6
        assert len(n.aphelion) == 6

    def test_method_variants(self):
        assert NodApsMethod.MEAN.__int__() == 1
        assert NodApsMethod.OSCU.__int__() == 2
        assert NodApsMethod.OSCU_BAR.__int__() == 4
        assert NodApsMethod.FOPOINT.__int__() == 256

    def test_frozen(self, eph):
        mean = NodApsMethod.MEAN
        n = eph.nod_aps(J2000, Body.MARS, MOSEPH, mean)
        with pytest.raises(AttributeError):
            n.ascending = (0.0,) * 6

    def test_repr(self, eph):
        mean = NodApsMethod.MEAN
        n = eph.nod_aps(J2000, Body.MARS, MOSEPH, mean)
        r = repr(n)
        assert "NodesApsides(" in r


# ---------------------------------------------------------------------------
# Orbital elements (get_orbital_elements)
# ---------------------------------------------------------------------------


class TestOrbitalElements:
    def test_mars_spot_values(self, eph):
        oe = eph.get_orbital_elements(J2000, Body.MARS, MOSEPH)
        assert isinstance(oe, OrbitalElements)
        assert oe.semi_major_axis == pytest.approx(1.5237, abs=1e-3)
        assert oe.eccentricity == pytest.approx(0.0933, abs=1e-3)
        assert oe.inclination == pytest.approx(1.8499, abs=1e-3)
        assert oe.sidereal_period == pytest.approx(1.8809, abs=1e-3)
        assert oe.mean_daily_motion == pytest.approx(0.5240, abs=1e-3)

    def test_all_fields_populated(self, eph):
        oe = eph.get_orbital_elements(J2000, Body.MARS, MOSEPH)
        for field in [
            "semi_major_axis",
            "eccentricity",
            "inclination",
            "ascending_node",
            "arg_perihelion",
            "perihelion_lon",
            "mean_anomaly",
            "true_anomaly",
            "eccentric_anomaly",
            "mean_longitude",
            "sidereal_period",
            "mean_daily_motion",
            "tropical_period",
            "synodic_period",
            "perihelion_passage",
            "perihelion_distance",
            "aphelion_distance",
        ]:
            val = getattr(oe, field)
            assert isinstance(val, float), f"{field} is not float"

    def test_frozen(self, eph):
        oe = eph.get_orbital_elements(J2000, Body.MARS, MOSEPH)
        with pytest.raises(AttributeError):
            oe.semi_major_axis = 0.0

    def test_repr(self, eph):
        oe = eph.get_orbital_elements(J2000, Body.MARS, MOSEPH)
        r = repr(oe)
        assert "OrbitalElements(" in r
        assert "a=" in r


# ---------------------------------------------------------------------------
# orbit_max_min_true_distance
# ---------------------------------------------------------------------------


class TestOrbitDistance:
    def test_mars_distances(self, eph):
        dmax, dmin, dtrue = eph.orbit_max_min_true_distance(J2000, Body.MARS, MOSEPH)
        assert dmax == pytest.approx(2.6760, abs=1e-3)
        assert dmin == pytest.approx(0.3728, abs=1e-3)
        assert dtrue == pytest.approx(1.8496, abs=1e-3)
        assert dmin < dtrue < dmax

    def test_returns_tuple(self, eph):
        result = eph.orbit_max_min_true_distance(J2000, Body.MARS, MOSEPH)
        assert isinstance(result, tuple)
        assert len(result) == 3
