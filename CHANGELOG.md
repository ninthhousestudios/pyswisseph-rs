# Changelog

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
