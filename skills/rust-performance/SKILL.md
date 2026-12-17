---
name: rust-performance
description: "Profile Rust CPU, latency, throughput, memory or allocation regressions and evaluate optimizations. Skip untested performance speculation or general code style."
---

# Performance in Rust

## Scope

Profile Rust CPU, latency, throughput, memory or allocation regressions and evaluate optimizations. For untested performance speculation or general code style, skip this workflow. Follow project instructions and the selected crate's edition, minimum Rust version, feature set and target. Match dependencies to the lockfile where available.

## Procedure

1. Define the user-visible metric, workload, correctness oracle, release profile, hardware and noise budget. Save a reproducible baseline before modifying code.
2. Choose CPU sampling for hot code, allocation profiling for heap churn, and queue or I/O timings for waiting. Separate cold start from steady state.
3. Change one measured bottleneck. Repeat equivalent trials with the same compiler, features and inputs. Report absolute values, dispersion, throughput and trade-offs relevant to the metric.

## Guardrails

Never claim speedups from debug builds, one noisy run or eliminated work. Do not introduce unsafe code, weaker validation or new caches without evidence and a correctness argument.

When an allocation fix appears faster on a microbenchmark, read [the decision example and failure test](references/decision.md) before choosing an approach.

## Verification

Check outputs against baseline, compare small and production-sized inputs, include worst-case behavior and state when a difference is within measurement noise.

Run the affected project's checks where available. Report the decision, changed behavior, commands and results, and any untested paths. For review-only requests, leave files untouched.
