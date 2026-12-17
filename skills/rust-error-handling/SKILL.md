---
name: rust-error-handling
description: "Design Rust Result types, error provenance, propagation and recovery boundaries. Skip HTTP routing or log configuration alone."
---

# Error Handling in Rust

## Scope

Design Rust Result types, error provenance, propagation and recovery boundaries. For HTTP routing or log configuration alone, skip this workflow. Follow project instructions and the selected crate's edition, minimum Rust version, feature set and target. Match dependencies to the lockfile where available.

## Procedure

1. Trace a failure from its source to every caller. Identify which failures are expected, retryable, user-visible or internal invariants.
2. Use typed variants when callers branch on recovery. Preserve Error::source and add operation context at meaningful boundaries. Use existing thiserror derives or handwritten implementations as appropriate.
3. For application-level reporting consider the existing anyhow style. Map internal errors to stable public codes at the edge, keeping sensitive context out of responses. Log once at the responsible layer.

## Guardrails

Do not discard errors with .ok(), use unwrap on untrusted data or classify failures by matching display text. Explain any invariant that justifies expect.

When one error variant would hide distinct recovery actions, read [the decision example and failure test](references/decision.md) before choosing an approach.

## Verification

Assert variants and source chains on failure and exercise recovery. Check that user-facing messages contain no internal paths, queries or secrets.

Run the affected project's checks where available. Report the decision, changed behavior, commands and results, and any untested paths. For review-only requests, leave files untouched.
