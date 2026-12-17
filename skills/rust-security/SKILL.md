---
name: rust-security
description: "Review defensive Rust input validation, dependency advisories, secrets and resource boundaries. Skip dedicated identity policy or raw pointer soundness reviews."
---

# Security in Rust

## Scope

Review defensive Rust input validation, dependency advisories, secrets and resource boundaries. For dedicated identity policy or raw pointer soundness reviews, skip this workflow. Follow project instructions and the selected crate's edition, minimum Rust version, feature set and target. Match dependencies to the lockfile where available.

## Procedure

1. Trace untrusted inputs to parsers, storage, logs and external dependencies. Identify trust boundaries, data classification and maximum acceptable work.
2. Apply byte and semantic limits before allocation or expensive work, including decompressed sizes and nesting. Use typed parsing, parameter binding and least-privilege capabilities.
3. For dependency changes inspect Cargo.lock, actual features, sources, build scripts and proc macros. Use project-approved RustSec tooling when available. Assess affected versions, reachable usage, mitigation and upgrade trade-offs.

## Guardrails

Do not execute unfamiliar build hooks without inspecting them, expose secrets in diagnostics or dismiss an advisory solely because the crate is transitive. Use isolated synthetic tests.

When a transitive advisory appears in the lockfile, read [the decision example and failure test](references/decision.md) before choosing an approach.

## Verification

Test malformed and oversized input, failure cleanup and redaction. Report advisory database freshness, target coverage and unresolved risks separately.

Run the affected project's checks where available. Report the decision, changed behavior, commands and results, and any untested paths. For review-only requests, leave files untouched.
