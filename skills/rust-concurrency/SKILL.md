---
name: rust-concurrency
description: "Coordinate Rust threads, channels, shared state, atomic ordering and lock lifetimes. Skip async runtime orchestration or data parallel map operations."
---

# Concurrency in Rust

## Scope

Coordinate Rust threads, channels, shared state, atomic ordering and lock lifetimes. For async runtime orchestration or data parallel map operations, skip this workflow. Follow project instructions and the selected crate's edition, minimum Rust version, feature set and target. Match dependencies to the lockfile where available.

## Procedure

1. List threads, shared invariants, critical sections, lock order, blocking points and termination conditions. Identify the operation that must appear atomic.
2. Prefer scoped threads for borrowed work and a bounded channel when one owner can serialize changes. Use a Mutex for compound invariants, considering RwLock only with measured read contention.
3. For atomics state what each operation synchronizes. Relaxed is appropriate for independent counters with no publication role. For a limited counter, use a checked atomic update or guard the whole check and decrement under one lock. A separate load and subtract can race or underflow. Document poison recovery and close all sender clones before waiting for receiver termination.

## Guardrails

Do not hold unrelated locks during callbacks, blocking sends or joins. Arc shares ownership and does not make arbitrary inner mutation safe. Avoid undocumented lock-free protocols.

When two transfers acquire the same locks in opposite order, read [the decision example and failure test](references/decision.md) before choosing an approach.

## Verification

Test concurrent contenders, shutdown and failure while holding state. Use barriers or an existing Loom model for interleavings and time-bound deadlock tests.

Run the affected project's checks where available. Report the decision, changed behavior, commands and results, and any untested paths. For review-only requests, leave files untouched.
