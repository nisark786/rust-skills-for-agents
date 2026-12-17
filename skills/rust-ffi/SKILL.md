---
name: rust-ffi
description: "Design Rust C ABI boundaries, pointer ownership, callbacks and foreign resource teardown. Skip pure Rust unsafe internals or JavaScript bindings."
---

# Ffi in Rust

## Scope

Design Rust C ABI boundaries, pointer ownership, callbacks and foreign resource teardown. For pure Rust unsafe internals or JavaScript bindings, skip this workflow. Follow project instructions and the selected crate's edition, minimum Rust version, feature set and target. Match dependencies to the lockfile where available.

## Procedure

1. Read both declarations, calling convention, target widths, allocator ownership, thread rules, nullability, symbol exports and unwind contract. Check the project's edition.
2. Use ABI-compatible representations and explicit pointer-length contracts. Validate checkable conditions before constructing references. State what foreign callers must guarantee about validity, aliasing and lifetime.
3. Confine unsafe work to narrow wrappers. Pair allocation and release on the correct side. Provide a panic policy compatible with the ABI and build profile. Quiesce callbacks before freeing context.

## Guardrails

Do not expose Rust String or Vec layout as C, turn arbitrary integers directly into Rust enums, or assume catch_unwind catches aborts. Never let a panic escape a non-unwinding boundary.

When a foreign API allows null for an empty byte buffer, read [the decision example and failure test](references/decision.md) before choosing an approach.

## Verification

Compile a minimal foreign caller with the matching header. Verify layout, null and empty conventions, error translation, one-time release and callback teardown within the documented contract.

Run the affected project's checks where available. Report the decision, changed behavior, commands and results, and any untested paths. For review-only requests, leave files untouched.
