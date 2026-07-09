# Wrapping cookbook

Extracted from the checkpoint-1 foundations (tasks 3-8) for wave-2/3 sessions.
Read this + your shard; if something is missing, fix this doc rather than
widening your reads.

## GIL-release wrapper (Ephemeris methods)

Every `Ephemeris` method releases the GIL around the Rust call. The pattern:

```rust
fn method_name(&self, py: Python<'_>, arg: &PyWrapper) -> PyResult<ReturnWrapper> {
    let rust_arg = arg.0;  // or convert via Into/From
    let result = py
        .allow_threads(|| self.inner.method_name(rust_arg))
        .map_err(|e| crate::errors::to_pyerr(py, e))?;
    Ok(ReturnWrapper::from(result))
}
```

Key details:
- Convert Python wrappers → Rust types **before** `allow_threads`.
- Convert Rust results → Python wrappers **after** `allow_threads`.
- If the Rust method returns a reference (e.g. `&EphemerisConfig`), clone
  inside the closure: `py.allow_threads(|| self.inner.config().clone())`.
- Free functions (pure math, no `&self` on Ephemeris) do NOT release the GIL.

## Error conversion

All Rust `Error` → Python exception routing goes through the single seam:

```rust
crate::errors::to_pyerr(py, e)
```

Never construct a `swisseph_rs.errors.*` exception ad hoc. The `to_pyerr`
function maps every `swisseph::Error` variant to its Python counterpart and
sets structured attributes.

Usage: `.map_err(|e| crate::errors::to_pyerr(py, e))?` on any `Result`.

## Pyclass conventions

All pyclasses are `#[pyclass(frozen)]`. No mutable state, no setters.

### Enum wrappers (newtype around Rust enum)

Two macros in `types.rs`:

- **`int_enum_pyclass!`** — for `#[repr(i32)]` enums with `TryFrom<i32>`.
  Produces `#[new]` that validates via `TryFrom`, classattr constants, `__int__`,
  `__repr__`. Use when the Rust enum has a numeric discriminant and the Python
  user should be able to construct from an int.

- **`repr_enum_pyclass!`** — for `#[repr(i32)]` enums without a public Python
  constructor. Classattr-only access. Use for model-selection enums
  (`PrecessionModel`, etc.) where construction from raw int is not part of
  the API.

### Bitflags wrappers

`bitflag_pyclass!` in `flags.rs`. Wraps a `u32` with `__or__`, `__and__`,
`__xor__`, `__invert__`, `__contains__`, `__bool__`, `__int__`, `__repr__`.
Add new flag types by invoking the macro with the constant name/value pairs.

### Small structs

`#[pyclass(frozen, get_all)]` with a `#[new]` that takes all fields.
Implement `From<RustType>` for the wrapper (Rust → Python) and
`From<&Wrapper>` for the Rust type (Python → Rust) when bidirectional
conversion is needed. See `Epsilon`, `Nutation`, `DegreeParts` in `types.rs`.

## Module registration

Every `src/*.rs` module exposes `pub fn register(m: &Bound<'_, PyModule>)`.
`lib.rs` calls each, creates submodules, and registers them in `sys.modules`.
Top-level types also get `m.add_class` on the root module for the crate-root
re-export rule.

## Python shell

`python/swisseph_rs/<module>.py` re-exports from `swisseph_rs._native.<module>`.
No logic — re-exports, `__all__`, and stubs only. `__init__.py` re-exports
top-level names + submodule imports.

## Test conventions

- One `tests/test_<module>.py` per Rust module.
- Test the binding layer: construction, attribute access, round-trips,
  frozen enforcement, error mapping, repr format.
- Spot values come from the Rust crate, not C docs.
- Never re-derive astronomy — that's swisseph-rs's golden suite.

## Worked example: adding a new Ephemeris method

Given a spec shard entry like:
```
pub fn some_method(&self, body: Body, jd: f64, flags: CalcFlags) -> Result<SomeResult>;
```

1. **Rust wrapper** (`src/ephemeris.rs`):
```rust
fn some_method(
    &self,
    py: Python<'_>,
    body: &Body,
    jd: f64,
    flags: &CalcFlags,
) -> PyResult<SomeResult> {
    let rust_body = body.0;
    let rust_flags = swisseph::CalcFlags::from_bits_retain(flags.0);
    py.allow_threads(|| self.inner.some_method(rust_body, jd, rust_flags))
        .map(SomeResult::from)
        .map_err(|e| crate::errors::to_pyerr(py, e))
}
```

2. **Result struct** (if new): add to `src/types.rs` or `src/ephemeris.rs`
   with `#[pyclass(frozen, get_all)]` + `From<swisseph::SomeResult>`.

3. **Python shell**: add re-export to the relevant
   `python/swisseph_rs/<module>.py`.

4. **Test**: binding smoke test in `tests/test_<module>.py` — construct
   `Ephemeris(EphemerisConfig())`, call the method with known inputs, assert
   the result type and a spot value.
