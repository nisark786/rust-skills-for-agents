---
name: rust-api-design
description: "Design or evolve a Rust library public API, downstream compatibility and SemVer. Skip REST endpoint schemas or private refactoring."
---

# Api Design in Rust

## Scope

Design or evolve a Rust library public API, downstream compatibility and SemVer. For REST endpoint schemas or private refactoring, skip this workflow. Follow project instructions and the selected crate's edition, minimum Rust version, feature set and target. Match dependencies to the lockfile where available.

## Procedure

1. Inventory exported signatures, re-exports, public fields, trait implementations, auto traits, feature flags and documented guarantees. Identify downstream usage.
2. Prefer small constructors and borrowed inputs when ownership is unnecessary. For new extensible types consider private fields and non_exhaustive before publication. Document fallibility and panics.
3. Compare old and new downstream code. Treat new trait requirements, lost auto traits, tighter bounds and exhaustive enum additions as compatibility risks. Offer an additive transition or state the version impact.

## Guardrails

Do not assume a passing workspace proves downstream compatibility. Adding non_exhaustive to an existing exhaustive type can itself break clients.

When an existing public enum needs another case, read [the decision example and failure test](references/decision.md) before choosing an approach.

## Verification

Compile a consumer against the supported feature sets. Run doctests and the project's SemVer checker if present. Report source and behavior changes separately.

Run the affected project's checks where available. Report the decision, changed behavior, commands and results, and any untested paths. For review-only requests, leave files untouched.
