---
name: rust-architecture
description: "Plan Rust crate boundaries, dependency direction and modular service decomposition. Skip local algorithm changes or editing dependency versions."
---

# Architecture in Rust

## Scope

Plan Rust crate boundaries, dependency direction and modular service decomposition. For local algorithm changes or editing dependency versions, skip this workflow. Follow project instructions and the selected crate's edition, minimum Rust version, feature set and target. Match dependencies to the lockfile where available.

## Procedure

1. Map workspace members, public entry points, owners of state, failure boundaries and one end-to-end use case. Identify the change pressure.
2. Start with modules and restricted visibility. Split crates when independent reuse, platform constraints or build isolation justify the public boundary. Keep transport and storage choices outside pure decisions.
3. Compare a minimal change with a larger boundary change using coupling, operational cost and reversibility. State which dependency edges become allowed and which remain forbidden.

## Guardrails

Avoid a trait per struct or a network service per module. Do not hide cyclic ownership in a global registry. Keep the migration buildable at every step.

When a domain rule is duplicated across transports, read [the decision example and failure test](references/decision.md) before choosing an approach.

## Verification

Inspect cargo tree or metadata for changed edges and cycles. Exercise one real caller through the boundary and check that pure logic remains testable without infrastructure.

Run the affected project's checks where available. Report the decision, changed behavior, commands and results, and any untested paths. For review-only requests, leave files untouched.
