# Changelog

## 0.3.0 — Unreleased

Upgrade to **swisseph-rs 0.4.x**, a port of **Swiss Ephemeris SE3**.

### Breaking

- `EphemerisConfig` drops `extra_leap_seconds` and `leap_seconds_file`
  (removed upstream in swisseph-rs 0.4.0): the leap-second table is fixed
  (`date.LEAP_SECONDS`) and SE3 no longer reads `seleapsec.txt`. Passing
  either keyword now raises `TypeError`. `Ephemeris.leap_seconds()` stays and
  returns the built-in table.
- Delta T values after 2022 changed (the built-in table now ends in 2027), so
  `*_ut` results for recent dates shift slightly.

## 0.2.0 — 2026-12-08

Upgrade to **swisseph-rs 0.3.0**, a port of **Swiss Ephemeris C 2.10.04**
(was 2.10.03). Results now match C 2.10.04: the full parity suite passes
against a 2.10.04 build of C pyswisseph (see `docs/parity-oracle.md`).

### Breaking

- `houses.sidereal_houses_trad` takes a new trailing positional
  `ayanamsa_rate` (deg/day). Every cusp/angle speed except ARMC is shifted by
  it. Pass `0.0` to keep the old behaviour.
- `houses.sidereal_houses_ecl_t0` / `houses.sidereal_houses_ssypl` take a new
  `nonut: bool` after `tjde` (the caller's `NONUT` flag, used for the
  frame-speed samples).

### Added

- `DeltaTModel.STEPHENSON_ETC_2020` (Morrison, Stephenson, Hohenkerk &
  Zawilski 2020), int value 6.
- `errors.InvalidDeltaTModel` (attribute `id`).
- `math.split_degrees_for_mode(ddeg, flags, sidereal_mode)`: `split_degrees`
  with an explicit sidereal mode (only `NAKSHATRA` reads it; `TRUE_SHEORAN`
  shifts by 3°20').
- `config.DeltaTTable` (`load`, `parse`, `values`) and
  `EphemerisConfig(delta_t_table=...)`. `Ephemeris` fills it from
  `swe_deltat.txt` / `sedeltat.txt` in `ephe_path` when unset, and
  `Ephemeris.config().delta_t_table` now reports the loaded table.
- Upstream `Error` and `EphemerisSource` are now non-exhaustive. An error
  variant added upstream before it gets its own class surfaces as the base
  `SwissephError`.

### Changed results (C 2.10.04 behaviour)

- **Default Delta T model is now `STEPHENSON_ETC_2020`** (was
  `STEPHENSON_ETC_2016`). `AstroModels()` / `EphemerisConfig()` defaults
  change. So does every `*_ut` result before 1962: the Moon moves by up to
  ~100", and at the Gregorian switch (JD 2299161) Delta T changes by ~19 s.
  Delta T extrapolation past the table also changed: at J2100 it differs by
  ~0.3 s, which moves the Moon by ~0.2".
  Pass `AstroModels(delta_t=DeltaTModel.STEPHENSON_ETC_2016)` for the old
  pre-1962 curve.
- Default tidal acceleration is DE441's, and the default JPL file is
  `de441.eph`.
- `swe_deltat.txt` / `sedeltat.txt` found in `ephe_path` are read as a
  user Delta T table.
- `.se1` file selection and fallback follow C 2.10.04.
- Duplicate fixed-star names resolve to the first catalogue record.
- `SplitDegFlags.NAKSHATRA` now takes effect in `math.split_degrees` (it was
  silently ignored).
- `.se1` / JPL past the file's coverage fall back to Moshier inside the
  Moshier window and raise outside it, as C does (no more short
  extrapolation past `.se1` coverage).
- `nod_aps` rejects `Body.INTP_APOGEE` / `INTP_PERIGEE` with `InvalidBody`.
- House cusp speeds: `houses` / `houses_ex` now return zero speeds, as C's
  `swe_houses` / `swe_houses_ex` do. Read speeds from `houses_ex2`, whose
  speeds are now analytic (sidereal modes subtract the ayanamsa rate; Whole
  Sign and 0° Aries cusp speeds are 0; `RADIANS` scales speeds too; the
  30000 °/day cap is gone). Several house systems have edge-case position
  fixes (APC near the equator, Sunshine southern charts, Gauquelin fallback,
  Horizon special points). For the full list, see the swisseph-rs CHANGELOG
  § 0.3.0.

## 0.1.2 — 2026-08-29

Upgrade to **swisseph-rs 0.2.1**. No breaking changes to the Python API; only
upstream numerics change.

- `fixstar2_ut` now returns the plausibilized retflag in `flags_used` (upstream
  0.2.1). Previously it echoed the raw input flags, dropping the resolved
  ephemeris bit and `NONUT` for sidereal — disagreeing with `calc_ut` for the
  same input and with C's `swe_fixstar2_ut` retflag. It now matches both
  (e.g. `SPEED` → `SWIEPH|SPEED`, `SIDEREAL|SPEED` →
  `SIDEREAL|SPEED|NONUT|SWIEPH`). Positions are unchanged. `fixstar2` (TT) still
  echoes the raw input, faithful to C's `swe_fixstar2`.
- House cusps/angles at extreme latitudes are fixed upstream (0.2.0): divergent
  cusp/angle speeds near the ecliptic–horizon tangency are now capped and an
  extreme-latitude edge case is corrected.

## 0.1.1 — 2026-07-27

Upgrade to **swisseph-rs 0.1.8**. Additive on the public surface; no breaking
changes to the Python API.

- New exception `errors.NoConvergence`, mapping the new upstream
  `Error::NoConvergence`. The crossing searches (`solcross`, `solcross_ut`,
  `mooncross`, `mooncross_ut`, `mooncross_node`, `mooncross_node_ut`,
  `helio_cross`, `helio_cross_ut`) now raise it when iterative refinement fails
  to converge; previously the upstream Newton loop could spin indefinitely on
  DE441 Moon data at Chebyshev segment boundaries.
- `HouseSystem(code)` now accepts lowercase ASCII house-system letters as well
  as uppercase, following the upstream `TryFrom<u8>` widening.
- `Ephemeris.calc`/`calc_ut` for asteroid and planet-moon bodies under the
  Swiss (`.se1`) backend are fixed upstream: numbered asteroids above
  `i16::MAX` no longer parse to negative IDs, main-belt asteroid and
  planet-moon offset math is now wired into the `.se1` provider, and
  `get_orbital_elements` normalizes asteroid aliases.

## 0.1.0 — 2026-07-09

Initial release.

- Wraps **swisseph-rs 0.1.0** (C Swiss Ephemeris 2.10.03 semantics,
  api-surface rev `14a1df68`)
- Covers: `calc`/`calc_ut`, `calc_pctr`, `fixstar2`/`fixstar2_ut`/`fixstar2_mag`,
  `houses`/`houses_ex`/`house_pos`, `get_ayanamsa_ut`/`get_ayanamsa_ex`,
  `pheno_ut`, `rise_trans`, `nod_aps_ut`, `sol_eclipse_when_glob`/
  `sol_eclipse_where`/`sol_eclipse_when_loc`, `lun_eclipse_when`/
  `lun_eclipse_when_loc`, `solcross_ut`/`mooncross_ut`/`mooncross_node_ut`,
  `get_orbital_elements`, `heliacal_ut`/`heliacal_pheno_ut`/`vis_limit_mag`,
  `azalt`/`azalt_rev`/`refrac`, `julday`/`revjul`/`utc_to_jd`/
  `jdet_to_utc`/`day_of_week`/`date_conversion`/`delta_t`, `split_degrees`/
  `degnorm`/`difdegn`/`difdeg2n`/`radnorm`/`difrad2n`/`cotrans`/`cotrans_sp`,
  `sidereal_time`, `cs2degstr`/`cs2timestr`/`cs2lonstr`/`cs2latstr`
- Stateless, GIL-releasing design: all configuration via frozen
  `EphemerisConfig`, all methods safe for concurrent `ThreadPoolExecutor` use
- Full `.pyi` stubs with `py.typed` marker
- Moshier, Swiss, and JPL ephemeris backends supported
