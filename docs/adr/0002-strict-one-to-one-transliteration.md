# 0002 — Strict 1:1 transliteration with a closed deviation list

Status: accepted (2026-07-07)

## Context

Python bindings conventionally "Pythonize": reshape returns into dataclasses,
add named accessors over positional arrays, offer kwargs sugar on
constructors. Each such reshaping is a bespoke design decision, a divergence
from the source of truth, and a place for drift when upstream changes.

The Dart bindings (swisseph.rs.dart) solved this with transliteration
discipline: every public symbol mirrors exactly one entry in
`docs/api-surface.md`, extracted from a pinned swisseph-rs rev. That doc
already exists and covers the full surface.

## Decision

The Python API mirrors the Rust public API 1:1, governed by uniform
construct-level mapping rules (see CONTEXT.md) rather than per-function
design. `api-surface.md` is the spec. Concretely:

- `Ephemeris(EphemerisConfig(...))` — no kwargs sugar on `Ephemeris`.
- `CalcResult.data` stays a positional 6-tuple; no `.longitude` accessors.
- Exception class name = `Error` variant name, verbatim, in
  `swisseph_rs.errors` — no `-Error` suffixing (this also sidesteps the
  builtin `FileNotFoundError` shadow).
- Top-level namespace = the crate root `pub use` list; free functions stay in
  submodules mirroring the Rust module tree.

Deviations are allowed only where a Rust construct is a compile-time device
with no runtime meaning in Python, and only via the closed, enumerated list
in CONTEXT.md (currently: JD newtypes → float, body-ID newtypes folded into
`Body` constructors, `Cow` → owned copy, `Error` enum → exception hierarchy).

## Consequences

- PRD, implementation, review, and stubs all reduce to "apply the table to
  the doc" — mechanical to build and to verify, cheap to keep in sync with
  upstream releases.
- Python users coming from C `pyswisseph` or the Rust crate find the same
  names and shapes; docstrings carry the `swe_*` aliases.
- Cost: the API is less idiomatic than a hand-designed Python library —
  positional `data[0]` instead of `.longitude`. Accepted; convenience layers
  can be built *on top* later without forking the core surface.
- Rejected alternative: fully reshaped idiomatic API — nicer to consume, but
  every function needs a bespoke mapping decision, api-surface.md stops being
  the direct spec, and drift surface grows with every upstream change.
