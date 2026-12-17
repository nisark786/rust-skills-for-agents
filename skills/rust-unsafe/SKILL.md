---
name: rust-unsafe
description: "Review or minimize Rust unsafe blocks, pointer invariants and unsafe Send or Sync implementations. Skip ordinary safe borrowing or foreign build setup."
---

# Unsafe in Rust

## Scope

Review or minimize Rust unsafe blocks, pointer invariants and unsafe Send or Sync implementations. For ordinary safe borrowing or foreign build setup, skip this workflow. Follow project instructions and the selected crate's edition, minimum Rust version, feature set and target. Match dependencies to the lockfile where available.

## Procedure

1. Inventory each unsafe operation and who proves its preconditions. Read the exact API safety contract. Seek a safe standard library alternative first.
2. For each operation establish provenance, allocation bounds, alignment, initialization, validity, aliasing, lifetime and concurrent access as applicable. Account for panic and early return paths.
3. Keep unsafe blocks small with local SAFETY justifications. Document caller obligations under a Safety heading on public unsafe functions. Verify safe methods cannot violate the invariant.

## Guardrails

Never manufacture references to invalid values, assume layout without a guarantee or add unsafe impl Send/Sync to bypass a compiler error. If proof is missing, retain a safe path and state the gap.

When partially initialized storage becomes visible, read [the decision example and failure test](references/decision.md) before choosing an approach.

## Verification

Exercise boundary and panic paths in safe tests. Where supported run cargo +nightly miri test on the affected package. Record unsupported paths and residual proof obligations even after a pass.

Run the affected project's checks where available. Report the decision, changed behavior, commands and results, and any untested paths. For review-only requests, leave files untouched.
