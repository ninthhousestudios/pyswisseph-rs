# Parity oracle

The parity suite (`tests/test_parity.py`, marker `parity`, deselected by
default) diffs pyswisseph-rs against **C Swiss Ephemeris 3** through
Astrodienst's official Python wrapper, PyPI
[`pyswisseph3`](https://pypi.org/project/pyswisseph3/) (import name
`swisseph3`, repo `aloistr/pyswisseph3`). It sits in the `parity` dependency
group:

```bash
uv run --group parity maturin develop --uv
uv run --group parity pytest -q -m parity
```

Expected result: every parity test passes, no xfails. Tolerances are the
swisseph-rs golden-testing epsilons listed at the top of the test file.

## Oracle version

`pyswisseph3` 0.1.0 is C **3.00.00**; swisseph-rs 0.4.1 ports **3.00.01**.
Between the two tags nothing the suite exercises changes (3.00.01 is
thread-local storage, a precession-matrix cache, built-in-file handling on
macOS, heliacal latitude limits and fictitious-body heliocentric speeds;
`git diff v3.00.00 v3.00.01` in the swisseph3 checkout). If the suite grows to
cover heliacal events or fictitious bodies, wait for a 3.00.01 `pyswisseph3`
or expect those to differ.

The test module refuses to run against a 2.x oracle (`swe.version` must start
with `3.`): against C 2.10.x the SE3 changes show up as speed, eclipse and
Delta T failures that are not bugs.

## Ephemeris source: both sides on the embedded SE3 data

In SE3 `SEFLG_MOSEPH` is an alias for the Swiss Ephemeris; C never runs
Moshier. With no files on the path it uses the compiled-in `sepl_12.se3` +
`sepl_18.se3` (1200–2400 CE). pyswisseph-rs does the same by default
(CONTEXT.md deviation 8); the tests still build every `Ephemeris` through
`_cfg()`, which sets `EphemerisSource.SWISS` explicitly and requires
`swisseph_rs.EMBEDDED_EPHE`, so a slim build cannot quietly compare Moshier.
All test dates lie inside 1200–2400; a date outside it would need
`sepl*.se1`/`.se3` files on both sides.

The C side is reset with `set_ephe_path("")` before each test. A non-empty
`SE_EPHE_PATH` in the environment overrides that in C (not in Rust), so unset
it when running the suite.

## Wrapper differences from 2.x pyswisseph

- `houses()` returns 13 cusps (index 0 unused), like the C array, where
  pyswisseph 2.x returned 12.
- `mooncross_node_ut()` is correct; pyswisseph 2.10.3.2 called the ET
  function. The suite now compares it directly.
