# Enforcement ledger

Total routing of every architectural claim in the PRD (yojana pyswisseph-rs/1),
seeded 2026-07-07 by vidhi-sutra-seed. A claim with no row is a routing bug.

Buckets: (a) live sutra constraint · (b) deferred sutra constraint ·
(c) CLAUDE.md invariant / review checklist · (d) test-asserted · manual (task).

| # | Claim (quote) | Source | Bucket | Mechanism | Status |
|---|---|---|---|---|---|
| 1 | "The swisseph-ffi C-ABI surface — ignored entirely" | PRD §Out of Scope; ADR 0001 | (a) | `no-swisseph-ffi` (forbidden_external) | live (inert glob until scaffold — expected `dead_constraint` info) |
| 2 | "errors … the deep module every other slice routes through"; single Error→PyErr conversion | PRD §Impl | (c) | CLAUDE.md § Invariants; review checklist | routed → CLAUDE.md |
| 3 | "no module-global state"; frozen pyclasses; stateless | PRD §Solution, §Impl | (c) | CLAUDE.md § Invariants | routed → CLAUDE.md |
| 4 | "every Ephemeris method + constructor releases the GIL; pure-math free functions do not" | PRD §Impl | (d) | threading proof asserts release; per-method discipline echoed in CLAUDE.md | test (task 24) |
| 5 | "Strict 1:1 … deviations are a closed enumerated list" | PRD §Impl; ADR 0002 | manual | line-by-line audit vs api-surface.md at checkpoint 3 | manual (task 22) |
| 6 | "Top-level export rule: mirror the crate-root pub use list exactly" | PRD §Impl | (d) | namespace check + stubtest in CI | test (task 23) |
| 7 | Python shell holds no logic — re-exports, py.typed, stubs only | PRD §Impl | (c) | CLAUDE.md § Invariants (content discipline, not a dependency shape) | routed → CLAUDE.md |
| 8 | "dev workflow is uv-only" | PRD §Impl | (c) | CLAUDE.md § Process | routed → CLAUDE.md |
| 9 | "tests target the binding layer only … never re-derives astronomy" | PRD §Testing | (c) | CLAUDE.md § Testing discipline | routed → CLAUDE.md |
| 10 | "parity suite … excluded from the default run" | PRD §Testing | (d) | marker-gated parity job | test (task 25) |
| 11 | "version single-sourced from Cargo.toml" | PRD §Impl | manual | scaffold acceptance criterion | manual (task 2) |
| 12 | "abi3-py311 … wheel matrix … trusted publishing" | PRD §Impl | manual | CI workflows + release verification | manual (tasks 3, 28) |
| 13 | AGPL statically linked → new Rust deps must be AGPL-compatible | PRD §Impl | (c) | CLAUDE.md § Invariants | routed → CLAUDE.md |
| 14 | No import cycles inside the wrapper crate | skill default | (a) | `wrapper-no-cycles` (no_cycles, src/**) | live (inert — sutra lacks Rust import-edge tracking; sutra/237) |
| 15 | Fan-in guardrails on wrapper modules | skill default | (a) | `wrapper-fan-in` (max_fan_in, threshold=7) | live (inert — same limitation; sutra/237) |

## Maintenance

- Guard from first commit: blocking rules are live the moment code exists.
- Per-task review: `sutra_review` runs in vidhi-review; bucket-(c) items are
  review-checklist material.
- First review checkpoint (task 9, 2026-07-09): **vidhi-sutra-tend done** —
  trigger #15 fired (fan-in, threshold=7); #14 confirmed live but inert
  (sutra/237 — Rust import-edge tracking). Python __init__ cycle waived
  (structural false positive). FCA convention triage: 27 conventions, all
  structural tautologies, nothing promoted/deprecated. Zero drift.
  Next tend moment at checkpoint 3 (task 22).
- New track PRDs: append rows and constraints additively; never regenerate.
- Rebinding events check rows off (edit Status column in place).
