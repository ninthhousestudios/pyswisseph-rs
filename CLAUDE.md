# pyswisseph-rs — agent operating instructions

Python bindings for the `swisseph-rs` crate via PyO3 + maturin. PyPI name
`pyswisseph-rs`, import name `swisseph_rs`. The spec is the task-aligned
shard set in `docs/api-surface/` (vendored from the monolith in
swisseph.rs.dart — see `docs/api-surface/README.md`); the rules that govern
how it maps to Python are in `CONTEXT.md`; the load-bearing decisions are
`docs/adr/0001` and `0002`. Enforcement routing of every architectural
claim: `docs/enforcement-ledger.md`.

## Session entry recipe (token discipline — follow it)

An implementation-slice session reads, in full and in this order:

1. Its yojana task (acceptance criteria + context_refs),
2. This file and `CONTEXT.md`,
3. `docs/wrapping-cookbook.md` (exists after checkpoint 1),
4. Its own spec shard from `docs/api-surface/` (named in the task's
   context_refs).

Do **NOT** read the PRD, the full api-surface monolith in swisseph.rs.dart,
the swisseph-rs Rust source, or sibling wrapper modules to infer
conventions. If the cookbook plus your shard are insufficient to implement
your slice, that is a bug in those docs: fix the doc as part of your slice,
don't widen the read. (Exception: a shard that flags a known gap tells you
exactly what to consult.)

## Invariants (bucket-c: not machine-enforced — hold the line in review)

- **Strict 1:1 transliteration.** Every public Python symbol mirrors exactly
  one api-surface.md entry. Deviations only via the closed list in CONTEXT.md;
  adding one means updating CONTEXT.md and the PRD, not just doing it.
- **No global state.** No module-level mutable state, no set-then-call
  patterns, all pyclasses frozen. The stateless design is the reason this
  package exists.
- **Single error seam.** All Rust `Error` → Python exception conversion goes
  through the one conversion function in the errors module. Never construct a
  swisseph exception ad hoc elsewhere.
- **GIL discipline.** Every `Ephemeris` method and the constructor release the
  GIL around the Rust call; pure-math free functions do not. New methods copy
  the established wrapper pattern.
- **Python shell holds no logic.** `python/swisseph_rs/` contains re-exports,
  `py.typed`, and stubs only. Behavior lives in Rust.
- **License boundary.** The wheel statically links AGPL code. Any new Rust
  dependency must be AGPL-compatible.

## Process

- **uv only, never pip.** Dev loop: `uv sync`, `uv run maturin develop --uv`,
  `uv run pytest`.
- Local development against the sibling crate checkout goes through a
  git-ignored `[patch.crates-io]`; committed builds pin crates.io versions.

## Testing discipline

- Tests cover the **binding layer only** — conversion, defaults, error
  mapping, GIL/threading. Never re-derive astronomy here; numerical truth is
  swisseph-rs's golden suite.
- Spot values are computed from the Rust crate itself, not copied from C docs.
- The parity suite (vs C pyswisseph) is marker-gated and excluded from the
  default run.
