---
name: rust-desktop
description: "Build Rust desktop apps with Tauri or native UI event loops, IPC and window lifecycles. Skip browser-only UI styling or command-line parsing."
---

# Desktop in Rust

## Scope

Build Rust desktop apps with Tauri or native UI event loops, IPC and window lifecycles. For browser-only UI styling or command-line parsing, skip this workflow. Follow project instructions and the selected crate's edition, minimum Rust version, feature set and target. Match dependencies to the lockfile where available.

## Procedure

1. Identify framework version, UI thread requirements, window ownership, IPC entry points, capabilities, storage paths and shutdown semantics.
2. Keep expensive I/O and computation off the UI thread. Deliver results through the framework's event mechanism. Track job identity and cancellation when windows close or inputs change.
3. Validate IPC payloads and authorize commands in Rust. Limit capabilities to intended windows and origins, checking overlapping grants. Use scoped filesystem access and handle platform-specific paths.

## Guardrails

Do not expose generic shell execution, trust frontend validation for native actions or block the event loop waiting for a worker that needs it.

When an old job finishes after a new window request, read [the decision example and failure test](references/decision.md) before choosing an approach.

## Verification

Test invalid IPC, denied windows, rapid repeated actions, close during work and restart. Build and smoke-test intended platforms where available and report any missing GUI coverage.

Run the affected project's checks where available. Report the decision, changed behavior, commands and results, and any untested paths. For review-only requests, leave files untouched.
