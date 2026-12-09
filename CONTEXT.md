# CONTEXT

Ubiquitous language for `pyswisseph-rs` — Python bindings for the
[`swisseph-rs`](https://github.com/ninthhousestudios/swisseph-rs) crate via
PyO3 + maturin. PyPI name `pyswisseph-rs`, import name `swisseph_rs`.

## Glossary

**Transliteration source of truth** — `../swisseph.rs.dart/docs/api-surface.md`
(pinned to a swisseph-rs rev). Every public Python symbol mirrors exactly one
entry there. When the crate and the doc disagree, the doc is re-extracted, not
patched ad hoc.

**Spec shards** — task-aligned extracts of the monolith, vendored in
`docs/api-surface/` (see its README for the shard→task map). Implementation
sessions read only their shard, never the monolith (token economy). Shards
are regenerated on re-extraction; hand edits are limited to recording known
gaps.

**Mapping rule** — a uniform construct-level rule (Rust enum → PyO3 enum,
`bitflags` → IntFlag semantics, `Result` → exception, …) applied across the
whole surface. The PRD specifies the rules table, not per-function designs.

**Deviation** — an enumerated, deliberate exception to strict 1:1 mirroring.
Closed list; adding one requires updating this list and the PRD:
1. `JdTt`/`JdUt1` newtypes → plain `float` (stubs carry `typing.NewType` aliases).
2. `FictitiousId`/`AsteroidId`/`PlanetMoonId` → not exposed; `Body.asteroid()`
   et al. subsume them.
3. `Cow<EphemerisConfig>` returns collapse to owned copies.
4. `Error` enum → exception hierarchy (`SwissephError` base + `errors`
   submodule) instead of a mirrored class.
5. `Result<(T, CalcFlags)>` returns collapse to `T` with an added
   `flags_used: CalcFlags` field (applies to `CalcResult` and `Phenomena`).
6. `EphemerisConfig::set_sidereal_mode(&mut self, …)` is not exposed;
   frozen pyclasses prohibit `&mut self`. The functionality is available
   through `EphemerisConfig` constructor kwargs (`sidereal_mode`,
   `sidereal_t0`, `sidereal_ayan_t0`, `sidereal_bits`,
   `sidereal_t0_is_ut`).
7. `swisseph_rs.EMBEDDED_EPHE: bool` — top-level build constant with no Rust
   symbol behind it: it reports whether the `embedded-ephe` cargo feature
   (the SE3 built-in `sepl_12.se3` + `sepl_18.se3`, 1200–2400 CE) is compiled
   into the wheel. On in every published wheel (pyswisseph-rs/36); a
   `--no-default-features` build turns it off.
8. `EphemerisConfig()` defaults `ephemeris_source` to `SWISS` when
   `EMBEDDED_EPHE` is true (Rust `Default` is `Moshier`). Follows C SE3, where
   `SEFLG_MOSEPH` aliases the Swiss Ephemeris and the built-in data serves it
   with no files; a Moshier default would silently give lower-precision
   results than the C library being transliterated. Without the embedded data
   the Rust default stands.

**Top-level export rule** — `swisseph_rs`'s top-level namespace mirrors the
crate root `pub use` list exactly. Free functions live only in submodules
mirroring the Rust module tree (`swisseph_rs.date.julday`). `SwissephError`
is the one top-level name with no crate-root counterpart.

**Exception naming rule** — exception class name = Rust `Error` variant name,
verbatim, in `swisseph_rs.errors` (`errors.InvalidBody`, `errors.FileNotFound`,
`errors.CError`). No `-Error` suffixing, no special cases. All subclass
`SwissephError`; each carries the variant's fields as attributes; `str(exc)`
is the Rust `Display` output.

**Construction rule** — strict 1:1: `Ephemeris(EphemerisConfig(...))`. No
kwargs sugar on `Ephemeris`. `EphemerisConfig` is keyword-only, every field
defaulted to the Rust `Default` (except deviation 8), frozen after
construction.

**GIL rule** — every `Ephemeris` method and the constructor release the GIL
while Rust runs; pure-math free functions do not.

**Binding smoke test** — a pytest asserting a known-good spot value through a
wrapped function. Tests the binding layer (conversion, defaults, errors),
never re-derives astronomy — numerical truth is swisseph-rs's golden suite.

**Parity test** — dev-only differential test comparing outputs against C
Swiss Ephemeris 3 via Astrodienst's `pyswisseph3` package (import
`swisseph3`) within swisseph-rs's documented golden epsilons
(`docs/parity-oracle.md`).
Separate CI job; not part of the default test run.

**Spot value** — a hardcoded expected output (e.g. J2000 Sun longitude)
computed from the Rust crate itself, used by binding smoke tests.
