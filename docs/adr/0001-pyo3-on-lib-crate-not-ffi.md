# 0001 — Wrap the `swisseph` lib crate directly via PyO3, not `swisseph-ffi`

Status: accepted (2026-07-07)

## Context

The swisseph-rs workspace already ships `swisseph-ffi`, a C-ABI cdylib used by
the Dart bindings (swisseph.dart / swisseph.rs.dart). An obvious path for
Python bindings is to wrap that existing ABI with ctypes or cffi — no new Rust
code, one shared native layer across languages.

But the C ABI's shape is dictated by `dart:ffi`: flattened out-params, caller
-provided error string buffers, nullable pointers, opaque handles. Every one of
those would have to be un-flattened again on the Python side to produce a
usable API — reconstructing exceptions from error buffers, structs from
out-params, enums from raw ints. ctypes/cffi also have no first-class
prebuilt-wheel story; distributing a cdylib + Python shim is strictly more
awkward than a maturin wheel.

## Decision

Build a PyO3 extension module (`pyswisseph-rs`, import name `swisseph_rs`)
that depends on the `swisseph-rs` crate from crates.io directly. maturin
builds and publishes abi3 wheels. The `swisseph-ffi` surface is ignored
entirely.

## Consequences

- Native Python exceptions, keyword arguments, real classes, and type stubs —
  no round-trip through a C ABI designed for another language's FFI.
- The GIL can be released around calls because `Ephemeris` is `Send + Sync`
  in Rust — invisible through a C ABI without extra plumbing.
- Cost: a new Rust wrapper crate to maintain, compiled per platform. Accepted:
  the wrapper is thin (mapping rules, no logic) and maturin-action makes the
  wheel matrix boilerplate.
- Rejected alternative: ctypes/cffi over `swisseph-ffi` — zero new Rust, but
  awkward Python ergonomics, double marshalling, and no pip-installable
  prebuilt-wheel story.

Also recorded in yojana task swisseph-rs/142.
