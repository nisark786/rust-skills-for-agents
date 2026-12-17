---
name: rust-grpc
description: "Build Rust tonic and prost gRPC services, compatible protobuf schemas and bounded streams. Skip REST handlers or broker consumers."
---

# Grpc in Rust

## Scope

Build Rust tonic and prost gRPC services, compatible protobuf schemas and bounded streams. For REST handlers or broker consumers, skip this workflow. Follow project instructions and the selected crate's edition, minimum Rust version, feature set and target. Match dependencies to the lockfile where available.

## Procedure

1. Read proto sources, generated code pipeline, pinned protoc and crate versions. Identify clients, status contract, stream direction and deadline budget.
2. Preserve field numbers and wire meaning. Reserve removed names and numbers. Use explicit presence where absence differs from a default. Regenerate through the existing build path.
3. Set and propagate remaining deadlines, map sanitized Status codes and tie stream producers to receiver cancellation. Bound message sizes, per-stream queues and concurrent work.

## Guardrails

Never edit generated files as the source of truth, reuse a removed tag or retry an ambiguous mutation solely because the status is transient.

When a stream feeds a slow consumer, read [the decision example and failure test](references/decision.md) before choosing an approach.

## Verification

Test old and new clients, missing optional values, unsupported variants, deadline expiry, slow readers and stream cancellation. Confirm producer tasks terminate.

Run the affected project's checks where available. Report the decision, changed behavior, commands and results, and any untested paths. For review-only requests, leave files untouched.
