---
name: rust-tokio
description: "Manage Tokio tasks, select loops, bounded channels, blocking work and graceful shutdown in Rust. Skip executor-independent Future implementations or Rayon kernels."
---

# Tokio in Rust

## Scope

Manage Tokio tasks, select loops, bounded channels, blocking work and graceful shutdown in Rust. For executor-independent Future implementations or Rayon kernels, skip this workflow. Follow project instructions and the selected crate's edition, minimum Rust version, feature set and target. Match dependencies to the lockfile where available.

## Procedure

1. Map each task to a supervisor, capacity limit, cancellation signal, error consumer and shutdown deadline. Inspect runtime flavor and enabled Tokio features.
2. Prefer scoped concurrency when work can share a lifetime. For spawned tasks bound admission before spawning and observe both JoinError and the task result. Separate short synchronous critical sections from awaits.
3. On shutdown stop admission, signal workers, drain or reject queued work explicitly and join within a budget. Check cancellation safety of every select branch. Bound spawn_blocking and plan cooperative stopping for work already running.

## Guardrails

Dropping a JoinHandle detaches the task. Do not assume abort stops a running blocking closure or that a timeout undoes a write. Never hold a blocking lock over await.

When a timeout competes with a partially completed read, read [the decision example and failure test](references/decision.md) before choosing an approach.

## Verification

Test cancellation mid-operation, saturated capacity, worker panic and shutdown with outstanding senders. Assert every accepted job has a defined outcome and no task silently detaches.

Run the affected project's checks where available. Report the decision, changed behavior, commands and results, and any untested paths. For review-only requests, leave files untouched.
