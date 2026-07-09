import pytest

from swisseph_rs import (
    CalcFlags,
    CalcResult,
    Ephemeris,
    EphemerisConfig,
    Star,
    StarCatalog,
)
from swisseph_rs import stars


@pytest.fixture
def eph():
    return Ephemeris(EphemerisConfig())


SWIEPH = CalcFlags(2)
JD_J2000 = 2451545.0


# ---------------------------------------------------------------------------
# Ephemeris.fixstar2 — Spica (built-in reference star)
# ---------------------------------------------------------------------------


class TestFixstar2:
    def test_spica_position(self, eph):
        name, r = eph.fixstar2("Spica", JD_J2000, SWIEPH)
        assert name == "Spica,alVir"
        assert isinstance(r, CalcResult)
        assert r.data[0] == pytest.approx(203.8361450794, abs=1e-6)
        assert r.data[1] == pytest.approx(-2.0542853423, abs=1e-6)

    def test_mula_position(self, eph):
        name, r = eph.fixstar2("Mula", JD_J2000, SWIEPH)
        assert name == "Mula,laSco"
        assert r.data[0] == pytest.approx(264.5761030153, abs=1e-6)

    def test_case_insensitive(self, eph):
        _, r1 = eph.fixstar2("Spica", JD_J2000, SWIEPH)
        _, r2 = eph.fixstar2("spica", JD_J2000, SWIEPH)
        assert r1.data[0] == r2.data[0]

    def test_unknown_star_raises(self, eph):
        with pytest.raises(Exception, match="star not found"):
            eph.fixstar2("Nonexistent", JD_J2000, SWIEPH)


# ---------------------------------------------------------------------------
# Ephemeris.fixstar2_ut
# ---------------------------------------------------------------------------


class TestFixstar2Ut:
    def test_spica_ut(self, eph):
        name, r = eph.fixstar2_ut("Spica", JD_J2000, SWIEPH)
        assert name == "Spica,alVir"
        assert r.data[0] == pytest.approx(203.8361451820, abs=1e-6)

    def test_tt_and_ut_differ(self, eph):
        _, rt = eph.fixstar2("Spica", JD_J2000, SWIEPH)
        _, ru = eph.fixstar2_ut("Spica", JD_J2000, SWIEPH)
        assert rt.data[0] != ru.data[0]
        assert abs(rt.data[0] - ru.data[0]) < 0.001


# ---------------------------------------------------------------------------
# Ephemeris.fixstar2_with_config
# ---------------------------------------------------------------------------


class TestFixstar2WithConfig:
    def test_matches_default(self, eph):
        cfg = eph.config()
        _, r1 = eph.fixstar2("Spica", JD_J2000, SWIEPH)
        _, r2 = eph.fixstar2_with_config("Spica", JD_J2000, SWIEPH, cfg)
        assert r1.data[0] == r2.data[0]


# ---------------------------------------------------------------------------
# Ephemeris.fixstar2_mag — catalog lookup only
# ---------------------------------------------------------------------------


class TestFixstar2Mag:
    def test_unknown_star_raises(self, eph):
        with pytest.raises(Exception, match="star not found"):
            eph.fixstar2_mag("Nonexistent")


# ---------------------------------------------------------------------------
# Star type
# ---------------------------------------------------------------------------


class TestStar:
    def test_builtin_fields(self):
        s = stars.builtin_star("Spica")
        assert s is not None
        assert s.name == "Spica"
        assert s.bayer == "alVir"
        assert s.epoch == 0.0
        assert s.mag == pytest.approx(0.97, abs=0.01)
        assert s.ra == pytest.approx(3.5133171952, abs=1e-6)
        assert s.de == pytest.approx(-0.1948017737, abs=1e-6)

    def test_repr_named(self):
        s = stars.builtin_star("Spica")
        assert "Star(" in repr(s)
        assert "Spica" in repr(s)
        assert "alVir" in repr(s)

    def test_frozen(self):
        s = stars.builtin_star("Spica")
        with pytest.raises(AttributeError):
            s.name = "x"

    def test_mula(self):
        s = stars.builtin_star("Mula")
        assert s.name == "Mula"
        assert s.bayer == "laSco"
        assert s.mag == pytest.approx(1.62, abs=0.01)


# ---------------------------------------------------------------------------
# builtin_star free function
# ---------------------------------------------------------------------------


class TestBuiltinStar:
    def test_returns_star(self):
        s = stars.builtin_star("Spica")
        assert isinstance(s, Star)

    def test_returns_none_for_unknown(self):
        assert stars.builtin_star("Nonexistent") is None

    def test_known_builtins(self):
        for name in ["Spica", "Revati", "Pushya", "Mula"]:
            assert stars.builtin_star(name) is not None


# ---------------------------------------------------------------------------
# load_catalog / StarCatalog
# ---------------------------------------------------------------------------


class TestStarCatalog:
    def test_empty_catalog(self):
        cat = stars.load_catalog()
        assert isinstance(cat, StarCatalog)
        assert cat.n_real() == 0
        assert cat.n_named() == 0

    def test_empty_records(self):
        cat = stars.load_catalog()
        assert cat.bayer_records == []
        assert cat.named_records == []

    def test_search_empty_raises(self):
        cat = stars.load_catalog()
        with pytest.raises(Exception, match="star not found"):
            cat.search("Spica")

    def test_repr(self):
        cat = stars.load_catalog()
        assert "StarCatalog(" in repr(cat)
        assert "n_real=0" in repr(cat)


# ---------------------------------------------------------------------------
# Imports
# ---------------------------------------------------------------------------


class TestImports:
    def test_top_level_reexport(self):
        import swisseph_rs

        assert hasattr(swisseph_rs, "Star")
        assert hasattr(swisseph_rs, "StarCatalog")

    def test_stars_submodule(self):
        from swisseph_rs.stars import (
            Star,
            StarCatalog,
            builtin_star,
            load_catalog,
        )

        assert Star is not None
        assert builtin_star is not None
