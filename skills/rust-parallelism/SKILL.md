---
name: rust-parallelism
description: "Parallelize Rust CPU workloads with Rayon, chunking and deterministic reductions. Skip I/O concurrency or general service tuning."
---

# Parallelism in Rust

## Scope

Parallelize Rust CPU workloads with Rayon, chunking and deterministic reductions. For I/O concurrency or general service tuning, skip this workflow. Follow project instructions and the selected crate's edition, minimum Rust version, feature set and target. Match dependencies to the lockfile where available.

## Procedure

1. Measure the sequential release workload and separate compute from I/O. Record core budget, input size, memory bandwidth and ordering requirements.
2. Use independent chunks, par_iter or disjoint par_iter_mut where appropriate. Prefer thread-local accumulation with a valid identity and associative merge. Preserve order explicitly when needed.
3. Bound thread pools in shared processes and benchmark a sequential cutoff. Account for nested runtimes and floating-point sensitivity to merge order.

## Guardrails

Avoid per-item global locks, concurrent unordered side effects and assuming an arbitrary reduction gives bit-identical floating-point output.

When a histogram is slower after parallelization, read [the decision example and failure test](references/decision.md) before choosing an approach.

## Verification

Compare with a serial oracle over empty, uneven and large inputs at one and multiple thread counts. Report release timing, variance and peak memory where relevant.

Run the affected project's checks where available. Report the decision, changed behavior, commands and results, and any untested paths. For review-only requests, leave files untouched.
