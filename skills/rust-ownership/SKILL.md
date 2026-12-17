---
name: rust-ownership
description: "Resolve Rust borrow conflicts, lifetimes, E0382, E0499, E0502 and unnecessary clones. Skip trait object dispatch or throughput measurement alone."
---

# Ownership in Rust

## Scope

Resolve Rust borrow conflicts, lifetimes, E0382, E0499, E0502 and unnecessary clones. For trait object dispatch or throughput measurement alone, skip this workflow. Follow project instructions and the selected crate's edition, minimum Rust version, feature set and target. Match dependencies to the lockfile where available.

## Procedure

1. Trace the owner, last use and drop point for each affected value. Mark which accesses need exclusivity and which data must escape the scope.
2. Move a consumed value. For temporary reads prefer &str or &[T], and for in-place edits use a narrow &mut borrow. Compute indices or owned summaries before mutating a collection.
3. If data must outlive the source, consider returning owned data. Choose Rc for shared local ownership or Arc across threads when the contents permit it. Clone only when independent ownership is required or the handle is intentionally shared.

## Guardrails

Lifetime annotations express relationships and cannot extend storage. Never leak memory, invent a 'static bound, use raw pointers or wrap everything in Arc<Mutex<_>> to silence a borrow error.

When a result sometimes borrows and sometimes allocates, read [the decision example and failure test](references/decision.md) before choosing an approach.

## Verification

Recompile the failing caller and test reuse of the original owner, mutation and drop order where observable. Identify any new allocation.

Run the affected project's checks where available. Report the decision, changed behavior, commands and results, and any untested paths. For review-only requests, leave files untouched.
