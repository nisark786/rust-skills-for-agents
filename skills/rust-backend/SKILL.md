---
name: rust-backend
description: "Design Rust HTTP service contracts, resilience, request budgets and idempotent mutations. Skip framework wiring or a database query alone."
---

# Backend in Rust

## Scope

Design Rust HTTP service contracts, resilience, request budgets and idempotent mutations. For framework wiring or a database query alone, skip this workflow. Follow project instructions and the selected crate's edition, minimum Rust version, feature set and target. Match dependencies to the lockfile where available.

## Procedure

1. Trace a request across authentication, authorization, input validation, domain logic, persistence and outgoing calls. Identify deadlines and the durable commit point.
2. Specify status codes, stable error bodies, pagination order and size limits. Bound concurrency and split a single time budget across queueing, work and downstream calls.
3. For retried mutations scope idempotency keys to caller and operation, fingerprint validated inputs and store the outcome consistently with the mutation. Classify unknown outcomes separately from safe retries.

## Guardrails

Do not retry non-idempotent work blindly, expose backend diagnostics or equate client disconnect with rollback. Bound retries with backoff, jitter and a deadline.

When a create request may be retried after a timeout, read [the decision example and failure test](references/decision.md) before choosing an approach.

## Verification

Exercise success, validation, denied access, saturation, duplicate requests and a lost response after commit. Assert both response contract and durable effects.

Run the affected project's checks where available. Report the decision, changed behavior, commands and results, and any untested paths. For review-only requests, leave files untouched.
