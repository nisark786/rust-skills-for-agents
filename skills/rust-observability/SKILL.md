---
name: rust-observability
description: "Instrument Rust services with tracing spans, structured logs, metrics and request correlation. Skip profiling CPU or changing access policies."
---

# Observability in Rust

## Scope

Instrument Rust services with tracing spans, structured logs, metrics and request correlation. For profiling CPU or changing access policies, skip this workflow. Follow project instructions and the selected crate's edition, minimum Rust version, feature set and target. Match dependencies to the lockfile where available.

## Procedure

1. Start with an operational question and follow a request through tasks and dependencies. Identify existing subscriber setup, redaction policy and label budget.
2. Use stable operation names, bounded outcome classes and measured durations. Keep detailed correlation IDs in controlled spans rather than metric dimensions. Skip sensitive arguments by default.
3. Instrument futures with appropriate spans across polls. Propagate context explicitly into spawned tasks. Initialize exporters at the application boundary and bound shutdown flushing.

## Guardrails

Never keep Span::enter guards across await, record secret-bearing Debug fields or use raw paths and user IDs as metric labels. Avoid double counting retried operations.

When request context crosses a spawned task, read [the decision example and failure test](references/decision.md) before choosing an approach.

## Verification

Capture success, error and concurrent traces in a test subscriber. Check parentage, redaction, metric cardinality and behavior with a slow or unavailable exporter.

Run the affected project's checks where available. Report the decision, changed behavior, commands and results, and any untested paths. For review-only requests, leave files untouched.
