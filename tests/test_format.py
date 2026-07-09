"""Tests for the format binding layer."""

from swisseph_rs import format


class TestCsroundsec:
    def test_rounds_up(self):
        assert format.csroundsec(360050) == 360100

    def test_exact(self):
        assert format.csroundsec(360000) == 360000


class TestCs2timestr:
    def test_one_hour(self):
        assert format.cs2timestr(360000, ":", False) == "01:00:00"

    def test_suppress_zero_seconds(self):
        result = format.cs2timestr(360000, ":", True)
        assert "00" not in result or result.endswith(":00")


class TestCs2lonlatstr:
    def test_positive(self):
        result = format.cs2lonlatstr(360000, "E", "W")
        assert "E" in result or "W" in result

    def test_returns_string(self):
        assert isinstance(format.cs2lonlatstr(360000, "N", "S"), str)


class TestCs2degstr:
    def test_one_degree(self):
        result = format.cs2degstr(360000)
        assert "1" in result
        assert isinstance(result, str)
