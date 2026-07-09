# Enforcement ledger

Total routing of every architectural claim in the PRD (yojana pyswisseph-rs/1),
seeded 2026-07-07 by vidhi-sutra-seed. A claim with no row is a routing bug.

Buckets: (a) live sutra constraint · (b) deferred sutra constraint ·
(c) CLAUDE.md invariant / review checklist · (d) test-asserted · manual (task).

| # | Claim (quote) | Source | Bucket | Mechanism | Status |
|---|---|---|---|---|---|
| 1 | "The swisseph-ffi C-ABI surface — ignored entirely" | PRD §Out of Scope; ADR 0001 | (a) | `no-swisseph-ffi` (forbidden_external) | live, binding (53 files), zero violations — confirmed checkpoint 3 (task 22) |
| 2 | "errors … the deep module every other slice routes through"; single Error→PyErr conversion | PRD §Impl | (c) | CLAUDE.md § Invariants; review checklist | routed → CLAUDE.md |
| 3 | "no module-global state"; frozen pyclasses; stateless | PRD §Solution, §Impl | (c) | CLAUDE.md § Invariants | routed → CLAUDE.md |
| 4 | "every Ephemeris method + constructor releases the GIL; pure-math free functions do not" | PRD §Impl | (d) | threading proof asserts release; per-method discipline echoed in CLAUDE.md | test (task 24) |
| 5 | "Strict 1:1 … deviations are a closed enumerated list" | PRD §Impl; ADR 0002 | manual | line-by-line audit vs api-surface.md at checkpoint 3 | done (task 22, commit 759d311): 5 issues found and fixed, 2 deviations added to CONTEXT.md closed list |
| 6 | "Top-level export rule: mirror the crate-root pub use list exactly" | PRD §Impl | (d) | namespace check + stubtest in CI | test (task 23) |
| 7 | Python shell holds no logic — re-exports, py.typed, stubs only | PRD §Impl | (c) | CLAUDE.md § Invariants (content discipline, not a dependency shape) | routed → CLAUDE.md |
| 8 | "dev workflow is uv-only" | PRD §Impl | (c) | CLAUDE.md § Process | routed → CLAUDE.md |
| 9 | "tests target the binding layer only … never re-derives astronomy" | PRD §Testing | (c) | CLAUDE.md § Testing discipline | routed → CLAUDE.md |
| 10 | "parity suite … excluded from the default run" | PRD §Testing | (d) | marker-gated parity job | test (task 25) |
| 11 | "version single-sourced from Cargo.toml" | PRD §Impl | manual | scaffold acceptance criterion | manual (task 2) |
| 12 | "abi3-py311 … wheel matrix … trusted publishing" | PRD §Impl | manual | CI workflows + release verification | manual (tasks 3, 28) |
| 13 | AGPL statically linked → new Rust deps must be AGPL-compatible | PRD §Impl | (c) | CLAUDE.md § Invariants | routed → CLAUDE.md |
| 14 | No import cycles inside the wrapper crate | skill default | (a) | `wrapper-no-cycles` (no_cycles, src/**) + builtin workspace cycle detector | enforced via builtin (named-constraint scope broken in sutra — sutra/238); src registration cycle + Python `__init__` re-export chain waived with rationale |
| 15 | Fan-in guardrails on wrapper modules | skill default | (a) | `wrapper-fan-in` (max_fan_in, threshold=7) | live, binding (18 files) since sutra/237 landed; 4 designed hubs waived (types 20, ephemeris 13, errors 10, flags 9) |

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
- Checkpoint 3 (task 22, 2026-07-09): **vidhi-sutra-tend done** — no deferred
  triggers remained. Rows 1/14/15 statuses refreshed: import-edge tracking
  (sutra/237) landed, so no-swisseph-ffi and wrapper-fan-in now bind for real
  (18 src files; 4 designed-hub waivers: types/ephemeris/errors/flags).
  Drift: src registration cycle ephemeris↔heliacal↔phenomena caught by the
  builtin cycle detector, reviewed and waived at task 22 (structural, no
  runtime circularity). New sutra bug found: scoped no_cycles constraints
  never bind (sutra/238) — wrapper-no-cycles carries an expected
  dead_constraint warning until that fix lands; builtin detector covers it
  meanwhile. No new constraints: surface is complete, hubs already governed,
  no new external crates (still pyo3 + swisseph-rs only). Convention triage:
  FCA output all structural tautologies again, nothing promoted/deprecated.
  Next tend moment: release-readiness review (task 27), after the
  integration caps (23-25) land.
- New track PRDs: append rows and constraints additively; never regenerate.
- Rebinding events check rows off (edit Status column in place).
