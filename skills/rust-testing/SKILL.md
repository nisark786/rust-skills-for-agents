---
name: rust-testing
description: "Design Rust unit, integration, property, regression and deterministic async tests. Skip performance benchmarks or a read-only review."
---

# Testing in Rust

## Scope

Design Rust unit, integration, property, regression and deterministic async tests. For performance benchmarks or a read-only review, skip this workflow. Follow project instructions and the selected crate's edition, minimum Rust version, feature set and target. Match dependencies to the lockfile where available.

## Procedure

1. Identify the public behavior and the smallest input that distinguishes correct from broken behavior. Read existing test helpers, feature gates and CI test selection.
2. Use a unit test for local invariants, an integration test for public behavior, and a real disposable dependency for driver-specific semantics. Use generated cases with a simple oracle for broad input spaces.
3. Control clocks, random seeds, temporary paths and task interleavings. Preserve minimized failures as regression cases. Include boundary, error and cleanup paths.

## Guardrails

Avoid arbitrary sleeps, assertions that duplicate the implementation and tests that depend on execution order or shared production state. Do not weaken expectations just to turn a run green.

When a race test is flaky, read [the decision example and failure test](references/decision.md) before choosing an approach.

## Verification

For a fix, reproduce failure before the change when practical, then run the targeted and related suites. Check the intended tests actually ran and report filtered or ignored cases.

Run the affected project's checks where available. Report the decision, changed behavior, commands and results, and any untested paths. For review-only requests, leave files untouched.
