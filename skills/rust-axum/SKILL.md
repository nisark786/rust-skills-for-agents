---
name: rust-axum
description: "Implement Rust Axum handlers, extractors, Router state, Tower layers and rejections. Skip Actix Web handlers or general HTTP contract planning."
---

# Axum in Rust

## Scope

Implement Rust Axum handlers, extractors, Router state, Tower layers and rejections. For Actix Web handlers or general HTTP contract planning, skip this workflow. Follow project instructions and the selected crate's edition, minimum Rust version, feature set and target. Match dependencies to the lockfile where available.

## Procedure

1. Read locked axum, tower and HTTP versions. Locate the router composition point, required state, extractor order and layer placement.
2. Use State for shared dependencies and request extensions for authenticated request data. Extract parts first and place the single body consumer last. Check the resulting handler future is Send.
3. Wire state at the correct router boundary. Map rejections and service errors to the project's response contract. Trace actual inbound and outbound middleware order, including fallback routes.

## Guardrails

Do not trust a header as an authenticated extension, buffer unlimited bodies or assume handler error mapping also covers extractor failures. Distinguish Router::layer from ServiceBuilder ordering.

When a valid handler fails the Handler trait bound, read [the decision example and failure test](references/decision.md) before choosing an approach.

## Verification

Test the assembled router with oneshot or the existing harness. Assert status, headers, response body and whether the handler ran on missing auth, wrong media type, malformed JSON and excessive size.

Run the affected project's checks where available. Report the decision, changed behavior, commands and results, and any untested paths. For review-only requests, leave files untouched.
