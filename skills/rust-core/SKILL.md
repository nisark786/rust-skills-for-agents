---
name: rust-core
description: "Implement local Rust logic with enums, Option, pattern matching and conversions. Skip workspace configuration or a specific borrow error."
---

# Core in Rust

## Scope

Implement local Rust logic with enums, Option, pattern matching and conversions. For workspace configuration or a specific borrow error, skip this workflow. Follow project instructions and the selected crate's edition, minimum Rust version, feature set and target. Match dependencies to the lockfile where available.

## Procedure

1. Read one caller and its tests. Record units, valid ranges, absence semantics and observable ordering.
2. Model mutually exclusive states as variants. Use an exhaustive match for a closed domain and handle future variants at non-exhaustive boundaries.
3. Use infallible From only for lossless, obvious conversions. For user-controlled narrowing use TryFrom and map errors at the boundary. Choose checked, saturating or wrapping arithmetic from the contract.

## Guardrails

Do not turn malformed data into defaults, silently truncate integers with as or depend on debug-only overflow panics. Keep local helpers private unless callers need them.

When missing and invalid inputs have different meanings, read [the decision example and failure test](references/decision.md) before choosing an approach.

## Verification

Test a normal value, both boundaries, malformed input and missing input. For arithmetic-sensitive code compare debug and release behavior.

Run the affected project's checks where available. Report the decision, changed behavior, commands and results, and any untested paths. For review-only requests, leave files untouched.
