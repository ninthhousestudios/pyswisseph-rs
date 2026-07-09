"""Verify that a downstream mypy --strict snippet type-checks.

This test writes a small Python file that imports from swisseph_rs
and uses typed APIs, then runs mypy --strict on it. Failures here
mean the stubs have drifted from what mypy expects.
"""

import subprocess
import sys
import textwrap
from pathlib import Path


def test_mypy_strict_snippet(tmp_path: Path) -> None:
    snippet = tmp_path / "check.py"
    snippet.write_text(
        textwrap.dedent("""\
        from swisseph_rs import (
            Body,
            CalcFlags,
            CalendarType,
            EphemerisConfig,
            Ephemeris,
            HouseSystem,
            SiderealMode,
            BiasModel,
            DeltaTModel,
            Epsilon,
            Nutation,
            DegreeParts,
            UtcComponents,
            UtcToJd,
            FileData,
            FileDataKind,
            FrameTransform,
            PrecessionDirection,
            PrecessionModel,
            NutationModel,
            SiderealTimeModel,
            JplHorMode,
            JplHoraMode,
            SwissephError,
        )
        from swisseph_rs import date, types

        sun: Body = Body.SUN
        flags: CalcFlags = CalcFlags.SPEED
        cal: CalendarType = CalendarType.GREGORIAN
        house: HouseSystem = HouseSystem.PLACIDUS
        sid: SiderealMode = SiderealMode.LAHIRI
        bias: BiasModel = BiasModel.NONE
        dt_model: DeltaTModel = DeltaTModel.STEPHENSON_ETC_2016
        ft: FrameTransform = FrameTransform.J2000_TO_GCRS
        pd: PrecessionDirection = PrecessionDirection.J2000_TO_DATE

        eps: Epsilon = Epsilon(0.4)
        nut: Nutation = Nutation(0.001, -0.002)
        deg: DegreeParts = DegreeParts(23, 26, 21, 0.448, 1)
        utc: UtcComponents = UtcComponents(2000, 1, 1, 12, 0, 0.0)
        utc_jd: UtcToJd = UtcToJd(2451545.0, 2451544.9993)
        fd: FileData = FileData("/path", 0.0, 100.0, 431)

        jd: float = date.julday(2000, 1, 1, 12.0, int(cal))
        """)
    )
    result = subprocess.run(
        [sys.executable, "-m", "mypy", "--strict", str(snippet)],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, (
        f"mypy --strict failed:\\n{result.stdout}\\n{result.stderr}"
    )


def test_mypy_rejects_non_constructible(tmp_path: Path) -> None:
    """Non-constructible pyclasses must be rejected by mypy."""
    snippet = tmp_path / "check_neg.py"
    snippet.write_text(
        textwrap.dedent("""\
        from swisseph_rs.ephemeris import CalcResult, RiseSetResult
        from swisseph_rs.eclipse import EclipseWhere
        x = CalcResult()
        y = RiseSetResult()
        z = EclipseWhere()
        """)
    )
    result = subprocess.run(
        [sys.executable, "-m", "mypy", "--strict", str(snippet)],
        capture_output=True,
        text=True,
    )
    assert result.returncode != 0, (
        "mypy should reject construction of non-constructible pyclasses"
    )
    assert "CalcResult" in result.stdout or "call-arg" in result.stdout
