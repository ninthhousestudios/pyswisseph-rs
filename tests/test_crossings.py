import pytest

from swisseph_rs import (
    Body,
    CalcFlags,
    Ephemeris,
    EphemerisConfig,
    MoonCrossing,
)
from swisseph_rs import crossings


@pytest.fixture
def eph():
    return Ephemeris(EphemerisConfig())


SWIEPH = CalcFlags(2)
JD_2024 = 2460310.5  # 2024-01-01 00:00 UT


# ---------------------------------------------------------------------------
# solcross / solcross_ut — Aries ingress
# ---------------------------------------------------------------------------


class TestSolcross:
    def test_aries_ingress_ut(self, eph):
        r = eph.solcross_ut(0.0, JD_2024, SWIEPH)
        assert r == pytest.approx(2460389.629447253, abs=1e-4)
        assert r > JD_2024

    def test_aries_ingress_tt(self, eph):
        r = eph.solcross(0.0, JD_2024, SWIEPH)
        assert r == pytest.approx(2460389.6302467845, abs=1e-4)

    def test_ut_and_tt_differ(self, eph):
        ut = eph.solcross_ut(0.0, JD_2024, SWIEPH)
        tt = eph.solcross(0.0, JD_2024, SWIEPH)
        assert ut != tt
        assert abs(ut - tt) < 0.01  # delta-T is ~69s


# ---------------------------------------------------------------------------
# mooncross / mooncross_ut
# ---------------------------------------------------------------------------


class TestMooncross:
    def test_moon_aries_ut(self, eph):
        r = eph.mooncross_ut(0.0, JD_2024, SWIEPH)
        assert r == pytest.approx(2460325.7003653934, abs=1e-4)
        assert r > JD_2024


# ---------------------------------------------------------------------------
# mooncross_node / mooncross_node_ut
# ---------------------------------------------------------------------------


class TestMooncrossNode:
    def test_node_crossing(self, eph):
        r = eph.mooncross_node_ut(JD_2024, SWIEPH)
        assert isinstance(r, MoonCrossing)
        assert r.jd == pytest.approx(2460314.286586689, abs=1e-4)
        assert r.longitude == pytest.approx(200.9558, abs=0.01)
        assert abs(r.latitude) < 1e-6

    def test_node_tt(self, eph):
        r = eph.mooncross_node(JD_2024, SWIEPH)
        assert isinstance(r, MoonCrossing)
        assert r.jd > JD_2024

    def test_repr(self, eph):
        r = eph.mooncross_node_ut(JD_2024, SWIEPH)
        assert "MoonCrossing" in repr(r)

    def test_frozen(self, eph):
        r = eph.mooncross_node_ut(JD_2024, SWIEPH)
        with pytest.raises(AttributeError):
            r.jd = 0.0


# ---------------------------------------------------------------------------
# helio_cross / helio_cross_ut
# ---------------------------------------------------------------------------


class TestHelioCross:
    def test_jupiter_forward(self, eph):
        r = eph.helio_cross_ut(Body.JUPITER, 0.0, JD_2024, SWIEPH, 1)
        assert r == pytest.approx(2464140.104403876, abs=1e-3)
        assert r > JD_2024

    def test_jupiter_backward(self, eph):
        r = eph.helio_cross_ut(Body.JUPITER, 0.0, JD_2024, SWIEPH, -1)
        assert r == pytest.approx(2459808.98467223, abs=1e-3)
        assert r < JD_2024


# ---------------------------------------------------------------------------
# Free functions (crossings submodule)
# ---------------------------------------------------------------------------


class TestFreeFunctions:
    def test_solcross_ut_matches_method(self, eph):
        method = eph.solcross_ut(0.0, JD_2024, SWIEPH)
        free = crossings.solcross_ut(eph, 0.0, JD_2024, SWIEPH)
        assert free == method

    def test_mooncross_node_ut_matches_method(self, eph):
        method = eph.mooncross_node_ut(JD_2024, SWIEPH)
        free = crossings.mooncross_node_ut(eph, JD_2024, SWIEPH)
        assert free.jd == method.jd

    def test_helio_cross_ut_matches_method(self, eph):
        method = eph.helio_cross_ut(Body.JUPITER, 0.0, JD_2024, SWIEPH, 1)
        free = crossings.helio_cross_ut(eph, Body.JUPITER, 0.0, JD_2024, SWIEPH, 1)
        assert free == method

    def test_solcross_free(self, eph):
        r = crossings.solcross(eph, 0.0, JD_2024, SWIEPH)
        assert r > JD_2024

    def test_mooncross_free(self, eph):
        r = crossings.mooncross(eph, 0.0, JD_2024, SWIEPH)
        assert r > JD_2024

    def test_mooncross_ut_free(self, eph):
        r = crossings.mooncross_ut(eph, 0.0, JD_2024, SWIEPH)
        assert r > JD_2024

    def test_mooncross_node_free(self, eph):
        r = crossings.mooncross_node(eph, JD_2024, SWIEPH)
        assert isinstance(r, MoonCrossing)

    def test_helio_cross_free(self, eph):
        r = crossings.helio_cross(eph, Body.JUPITER, 0.0, JD_2024, SWIEPH, 1)
        assert r > JD_2024


# ---------------------------------------------------------------------------
# Imports
# ---------------------------------------------------------------------------


class TestImports:
    def test_top_level_reexport(self):
        import swisseph_rs

        assert hasattr(swisseph_rs, "MoonCrossing")

    def test_crossings_submodule(self):
        from swisseph_rs.crossings import (
            MoonCrossing,
            helio_cross,
            helio_cross_ut,
            mooncross,
            mooncross_node,
            mooncross_node_ut,
            mooncross_ut,
            solcross,
            solcross_ut,
        )

        assert solcross is not None
