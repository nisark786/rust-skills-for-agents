---
name: rust-type-system
description: "Design Rust trait bounds, associated types, generics, dyn dispatch and object-safe interfaces. Skip borrow-only fixes or runtime plugin packaging."
---

# Type System in Rust

## Scope

Design Rust trait bounds, associated types, generics, dyn dispatch and object-safe interfaces. For borrow-only fixes or runtime plugin packaging, skip this workflow. Follow project instructions and the selected crate's edition, minimum Rust version, feature set and target. Match dependencies to the lockfile where available.

## Procedure

1. List implementors, call sites, required auto traits and whether implementations must coexist in one collection. Check coherence and downstream extension needs.
2. Use a generic for caller-selected concrete types, an associated type for one output per implementation and a closed enum for a finite set. Use dyn only when runtime erasure is useful.
3. Check dyn compatibility, receiver, lifetimes and Send/Sync requirements. Isolate methods requiring Self: Sized when they need no dynamic dispatch. Inspect async return bounds before promising spawnability.

## Guardrails

Avoid blanket impls that preclude intended downstream impls. Do not require Clone, Default, Send or 'static on the entire type for one method's convenience.

When a generic method blocks dynamic dispatch, read [the decision example and failure test](references/decision.md) before choosing an approach.

## Verification

Compile representative concrete and erased callers where supported. Test an external implementor and confirm undesired calls fail for the expected reason.

Run the affected project's checks where available. Report the decision, changed behavior, commands and results, and any untested paths. For review-only requests, leave files untouched.
