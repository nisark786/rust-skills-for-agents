---
name: rust-actix
description: "Build Rust Actix Web routes, web::Data state, extractors, middleware and ResponseError mappings. Skip Axum or standalone actor systems."
---

# Actix in Rust

## Scope

Build Rust Actix Web routes, web::Data state, extractors, middleware and ResponseError mappings. For Axum or standalone actor systems, skip this workflow. Follow project instructions and the selected crate's edition, minimum Rust version, feature set and target. Match dependencies to the lockfile where available.

## Procedure

1. Inspect the HttpServer factory, app and scope data registrations, worker count and extractor configuration. Identify which state is per-worker.
2. Construct shared web::Data outside the server factory and clone the handle inside when workers must share it. Keep intentional worker-local resources inside. Match the exact registered type.
3. Set payload limits and extraction error handlers. Map domain failures through ResponseError with sanitized bodies. Verify middleware ordering and scope overrides.

## Guardrails

Do not create a new global counter or connection pool per worker unintentionally. Avoid blocking a worker or keeping a synchronous guard across await.

When state appears to reset across requests, read [the decision example and failure test](references/decision.md) before choosing an approach.

## Verification

Use actix_web::test to check the assembled app, rejection bodies and scope state. For cross-worker claims test a real multi-worker server with independent connections.

Run the affected project's checks where available. Report the decision, changed behavior, commands and results, and any untested paths. For review-only requests, leave files untouched.
