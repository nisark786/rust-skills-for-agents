---
name: rust-async
description: "Reason about Rust futures, pinning, wakers, cancellation and executor-independent async design. Skip Tokio runtime tuning or synchronous threads."
---

# Async in Rust

## Scope

Reason about Rust futures, pinning, wakers, cancellation and executor-independent async design. For Tokio runtime tuning or synchronous threads, skip this workflow. Follow project instructions and the selected crate's edition, minimum Rust version, feature set and target. Match dependencies to the lockfile where available.

## Procedure

1. Draw the future's states, values retained across each await, wake sources and visible effects. Identify who drives it and who can drop it.
2. Prefer async fn and existing combinators. For manual poll, return Pending only with a path to wake the latest waker. Coordinate registration and readiness checks to avoid a missed wakeup.
3. For cancellation keep recoverable progress outside a disposable future or use an explicit commit protocol. Use safe pin projection and preserve required Send bounds.

## Guardrails

Do not block in poll, spin on Pending, move pinned !Unpin data or assume a dropped future reverses I/O. Destructors cannot await cleanup.

When a notification races with waker registration, read [the decision example and failure test](references/decision.md) before choosing an approach.

## Verification

Drive immediate-ready, pending-then-ready and early drop paths. Check wakeups and externally visible progress after cancellation.

Run the affected project's checks where available. Report the decision, changed behavior, commands and results, and any untested paths. For review-only requests, leave files untouched.
