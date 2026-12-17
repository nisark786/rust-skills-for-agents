---
name: rust-refactoring
description: "Restructure existing Rust code while preserving observable behavior and contracts. Skip new features or a review without edits."
---

# Refactoring in Rust

## Scope

Restructure existing Rust code while preserving observable behavior and contracts. For new features or a review without edits, skip this workflow. Follow project instructions and the selected crate's edition, minimum Rust version, feature set and target. Match dependencies to the lockfile where available.

## Procedure

1. Freeze a baseline using callers, current tests and a small characterization case. Record output order, side effects, ownership, errors and drop timing.
2. Extract the smallest seam first. Keep renames, moves and behavioral changes separable. Preserve public import paths through re-exports when appropriate.
3. Migrate callers incrementally. Reassess borrow scopes, destructor timing and iterator laziness after each extraction. Remove dead paths only after checking feature-gated uses.

## Guardrails

Do not mask a changed contract by rewriting expected results or mix broad formatting churn with a targeted refactor.

When a loop becomes an iterator pipeline, read [the decision example and failure test](references/decision.md) before choosing an approach.

## Verification

Run the same cases before and after. Compare output, errors and effect counts. Compile affected targets and inspect the diff for public API drift.

Run the affected project's checks where available. Report the decision, changed behavior, commands and results, and any untested paths. For review-only requests, leave files untouched.
