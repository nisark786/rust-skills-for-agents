---
name: rust-debugging
description: "Diagnose unexplained Rust compiler failures, panics, hangs and environment-dependent regressions. Skip known borrow fixes or a planned dependency upgrade."
---

# Debugging in Rust

## Scope

Diagnose unexplained Rust compiler failures, panics, hangs and environment-dependent regressions. For known borrow fixes or a planned dependency upgrade, skip this workflow. Follow project instructions and the selected crate's edition, minimum Rust version, feature set and target. Match dependencies to the lockfile where available.

## Procedure

1. Capture the smallest failing command, full first diagnostic, toolchain, target, features, working directory and recent change. Remove secrets from shared logs.
2. Classify parse, type, link, runtime or environment failure. Use rustc --explain for reported codes, inspect the first relevant application frame for panics and map wait dependencies for hangs.
3. Form a falsifiable hypothesis. Vary one factor at a time, minimize the reproduction and fix the earliest confirmed cause. Preserve the failing configuration as a regression.

## Guardrails

Do not begin by deleting caches, changing the lockfile, suppressing diagnostics or upgrading the compiler. Avoid inventing a cause when evidence is incomplete.

When a project builds locally but fails in CI, read [the decision example and failure test](references/decision.md) before choosing an approach.

## Verification

Rerun the original command and a neighboring configuration. Report the causal evidence, remaining uncertainty and how the regression is covered.

Run the affected project's checks where available. Report the decision, changed behavior, commands and results, and any untested paths. For review-only requests, leave files untouched.
