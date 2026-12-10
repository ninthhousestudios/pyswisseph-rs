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

`pyswisseph3` 0.1.1 (the `parity` group floor) is C **3.00.01**, the same
tag swisseph-rs 0.4.1 ports. 0.1.0 was C 3.00.00; the suite covers the
3.00.01 changes that a Python caller can see, so it fails against 0.1.0:

- `TestFictitiousHeliocentric` / `TestFictitiousFromFile`: heliocentric
  speeds of the fictitious bodies.
- `TestHeliacal` / `TestHeliacalStars`: `heliacal_ut` event times, and the
  error beyond about 66° latitude.

## Data files: sefstars.txt and seorbel.txt

Neither C SE3 nor swisseph-rs builds in the fixed-star catalog or the
fictitious-body elements beyond Cupido–Isis. `tests/data/ephe/` holds
`sefstars.txt` and `seorbel.txt` from `aloistr/swisseph3` tag v3.00.01
(`ephe/`), and the `eph_files` fixture points both sides at that directory
(`set_ephe_path` in C, `EphemerisConfig(ephe_path=...)` in Rust). The
directory has no `sepl*` files, so planets still come from the built-in data.
Without the files both sides raise for a catalog star or a file-only
fictitious body; the suite checks that too. These files are test data only;
the wheel does not ship them.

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
