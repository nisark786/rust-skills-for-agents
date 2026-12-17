---
name: rust-messaging
description: "Design Rust broker consumers, publisher confirms, idempotency, outbox delivery and retry policies. Skip local thread channels or gRPC streams."
---

# Messaging in Rust

## Scope

Design Rust broker consumers, publisher confirms, idempotency, outbox delivery and retry policies. For local thread channels or gRPC streams, skip this workflow. Follow project instructions and the selected crate's edition, minimum Rust version, feature set and target. Match dependencies to the lockfile where available.

## Procedure

1. Identify broker delivery semantics, partition or ordering key, acknowledgement mode, retry policy and the durable side effect. Enumerate crash windows.
2. Validate envelope and schema. Couple a unique event receipt and business mutation in one transaction when possible. Acknowledge consumption after durable success. For external effects propagate an idempotency key.
3. For reliable publication record an outbox row with the originating mutation. Bound worker leases and retries, use broker-specific confirmation and routing checks, and quarantine permanent failures with safe diagnostics.

## Guardrails

Do not equate a publisher confirm with consumer processing or claim exactly-once effects without a proven end-to-end protocol. Avoid poison-message retry loops.

When a publisher crashes after broker acceptance, read [the decision example and failure test](references/decision.md) before choosing an approach.

## Verification

Simulate duplicate delivery, crash after commit before ack, publish timeout, out-of-order events and poison messages. Count effects and verify eventual recovery.

Run the affected project's checks where available. Report the decision, changed behavior, commands and results, and any untested paths. For review-only requests, leave files untouched.
