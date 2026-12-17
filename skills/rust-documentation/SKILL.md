---
name: rust-documentation
description: "Write Rustdoc, crate guides, public examples and executable documentation tests. Skip runtime implementation or general prose editing."
---

# Documentation in Rust

## Scope

Write Rustdoc, crate guides, public examples and executable documentation tests. For runtime implementation or general prose editing, skip this workflow. Follow project instructions and the selected crate's edition, minimum Rust version, feature set and target. Match dependencies to the lockfile where available.

## Procedure

1. Read the public import path, enabled features, ownership contract and existing crate docs. Identify the smallest useful end-to-end example.
2. Describe effects and constraints. Include Errors, Panics and Safety sections where applicable. Prefer resolvable intra-doc links and examples a downstream caller can run.
3. Use hidden setup sparingly. Choose no_run for compile-only examples with external effects, compile_fail for an intended compiler rejection and ignore only with a concrete reason.

## Guardrails

Do not expose private paths or secrets, or suggest a successful doc build executes examples. Keep feature-specific examples under matching conditions.

When a negative example could fail for an unrelated reason, read [the decision example and failure test](references/decision.md) before choosing an approach.

## Verification

Run cargo test --doc for the affected library and cargo doc --no-deps with the relevant features. Inspect warnings and check the rendered example through a public import.

Run the affected project's checks where available. Report the decision, changed behavior, commands and results, and any untested paths. For review-only requests, leave files untouched.
