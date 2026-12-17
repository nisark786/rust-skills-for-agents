---
name: rust-macros
description: "Author Rust macro_rules, derives and procedural macros with reliable diagnostics. Skip ordinary helper functions or runtime parsing."
---

# Macros in Rust

## Scope

Author Rust macro_rules, derives and procedural macros with reliable diagnostics. For ordinary helper functions or runtime parsing, skip this workflow. Follow project instructions and the selected crate's edition, minimum Rust version, feature set and target. Match dependencies to the lockfile where available.

## Procedure

1. Collect example invocations, expansion sites, edition, supported generics and expected diagnostics. Check if a function, trait or const suffices.
2. Use macro_rules for token patterns and a proc macro only for syntax inspection or generation that needs it. For declarative helpers use $crate and ensure visibility at expansion sites.
3. Preserve generics, lifetimes, where clauses and spans. Emit targeted compile errors for malformed input and qualify generated paths. Inspect expansion using existing tooling if available.

## Guardrails

Do not evaluate user expressions multiple times, assume prelude imports at the call site or access unrelated files or network during expansion.

When deriving an implementation for a generic type, read [the decision example and failure test](references/decision.md) before choosing an approach.

## Verification

Compile pass and fail fixtures from a consumer crate. Check diagnostics at the intended token and test a side-effecting argument and a shadowed identifier.

Run the affected project's checks where available. Report the decision, changed behavior, commands and results, and any untested paths. For review-only requests, leave files untouched.
