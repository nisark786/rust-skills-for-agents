---
name: rust-patterns
description: "Model Rust state transitions, newtypes, builders and typestate invariants. Skip async task management or crate layout."
---

# Patterns in Rust

## Scope

Model Rust state transitions, newtypes, builders and typestate invariants. For async task management or crate layout, skip this workflow. Follow project instructions and the selected crate's edition, minimum Rust version, feature set and target. Match dependencies to the lockfile where available.

## Procedure

1. Write the valid states, transitions and invalid combinations. Separate states known at compile time from states read from outside the process.
2. Use a newtype for one validated concept, an enum for runtime alternatives and a consuming transition for compile-time sequencing. Use a builder only when configuration combinations justify it.
3. Keep fields private and enforce invariants at constructors, deserialization and conversion boundaries. Decide whether failed transitions return the original state for recovery.

## Guardrails

Avoid encoding independent options as an exponential family of types or exposing unchecked constructors that bypass validation.

When drafts can be published only after validation, read [the decision example and failure test](references/decision.md) before choosing an approach.

## Verification

Test each valid edge and at least one forbidden edge. For typestate compile a valid consumer and confirm a prohibited call fails specifically due to the state.

Run the affected project's checks where available. Report the decision, changed behavior, commands and results, and any untested paths. For review-only requests, leave files untouched.
