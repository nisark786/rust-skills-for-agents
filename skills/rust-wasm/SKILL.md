---
name: rust-wasm
description: "Target Rust WebAssembly for browsers, JavaScript bindings or WASI hosts. Skip native desktop IPC or embedded firmware."
---

# Wasm in Rust

## Scope

Target Rust WebAssembly for browsers, JavaScript bindings or WASI hosts. For native desktop IPC or embedded firmware, skip this workflow. Follow project instructions and the selected crate's edition, minimum Rust version, feature set and target. Match dependencies to the lockfile where available.

## Procedure

1. Identify the host, target triple, supported APIs, bindgen and bundler versions, loading mechanism and memory budget. Separate portable logic from host calls.
2. Use browser bindings only for JavaScript hosts. Match WASI interfaces to the specific runtime and granted capabilities. Gate platform-specific dependencies and unsupported blocking operations.
3. Specify serialization, error mapping, buffer ownership and callback lifetime across the boundary. Avoid retaining raw linear-memory views across allocations that can grow memory.

## Guardrails

Do not assume native filesystem, threads, sockets or entropy are available in every host. Avoid leaking closures just to keep callbacks alive.

When a JavaScript consumer retains a byte view, read [the decision example and failure test](references/decision.md) before choosing an approach.

## Verification

Build the declared target and execute a host-level test using the project's browser or WASI runner. Test errors and resource cleanup. Label compile-only coverage explicitly.

Run the affected project's checks where available. Report the decision, changed behavior, commands and results, and any untested paths. For review-only requests, leave files untouched.
