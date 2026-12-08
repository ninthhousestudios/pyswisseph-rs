# api-surface shards

Task-aligned extracts of `../../../swisseph.rs.dart/docs/api-surface.md`
(the transliteration monolith), pinned to swisseph-rs rev `14a1df683525`
(= crates.io 0.1.0). Shards are generated artifacts: on a crate upgrade,
re-extract the monolith first, then regenerate shards; never hand-edit a
shard except to record a known gap.

**Upgrade delta 0.1.0 → 0.1.8 (recorded, not re-extracted).** The monolith
upstream is itself still pinned to `14a1df683525`, and the public surface
delta across those eight patch releases is a single enum variant, so the
shards were not regenerated. The one affected shard (`errors.md`) carries an
inline amendment note. Full delta: `Error::NoConvergence` added; no other
public item added, removed, or resignatured. Behavioral-only changes (no
signature impact): the crossing searches gained an iteration cap and can now
return `NoConvergence` instead of looping; `TryFrom<u8> for HouseSystem`
accepts lowercase letters; the `.se1` asteroid / planet-moon calc path was
fixed. Re-extract properly on the next minor bump.

**Upgrade delta → 0.3.0 (recorded inline).** The monolith upstream now
pins 0.3.0 but deliberately omits core-only additions not exposed over FFI.
Two are mirrored here as inline amendments: `math::split_degrees_for_mode`
(`math-format-azalt.md`) and `EphemerisConfig.delta_t_table` +
`deltat::table::DeltaTTable` (`config.md`). New `constants` items
(`FNAME_DE441`, `DE_NUMBER`, `TIDAL_STEPHENSON_2020`) are not mirrored: the
`constants` module is a pipeline internal outside the transliteration scope.

Scope (inherited from the monolith): the crate-root re-exported public API
plus documented free-function modules. Pipeline-internal `pub mod`s are
excluded. The monolith's FFI section (swisseph-ffi) is deliberately not
sharded — out of scope per ADR 0001.

Note: annotations like `(→ lib/src/types/, task /23)` inside shard bodies
are swisseph.rs.dart's Dart-side task routing (all completed there) —
ignore them. The authoritative task for a shard is the `Implementing task:
pyswisseph-rs/N` line in its header.

| Shard | Implementing task | Contents |
|---|---|---|
| `errors.md` | /4 | `Error` enum |
| `flags.md` | /5 | `CalcFlags` + all bitflags types |
| `types.md` | /6 | `Body`, all enums, newtypes, small structs |
| `config.md` | /7 | `EphemerisConfig`, `TopoPosition`, `AstroModels` |
| `lifecycle.md` | /8 | `Ephemeris` construction/introspection, `CalcResult` |
| `positions.md` | /10 | `calc` / `calc_ut` / `calc_pctr` (+ fixstar methods, duplicated in stars) |
| `houses.md` | /11 | houses methods, `HouseResult`/`AscMc`, free fns |
| `ayanamsa.md` | /12 | ayanamsa methods + free fns |
| `date-time.md` | /13 | `date` free fns, `Ephemeris` time methods (⚠ sidereal_time gap noted inline) |
| `math-format-azalt.md` | /14 | `math`, `format`, `azalt` modules + methods |
| `eclipses.md` | /16 | eclipse/occultation families + result structs |
| `riseset.md` | /17 | `rise_trans` family, `RiseSetResult` |
| `crossings.md` | /18 | crossing families, `MoonCrossing`, free fns |
| `phenomena.md` | /19 | `pheno`, `nod_aps`, orbital elements + structs |
| `heliacal.md` | /20 | heliacal suite + detail section + result structs |
| `stars.md` | /21 | fixstar methods, `Star`/`StarCatalog`, stars free fns |
