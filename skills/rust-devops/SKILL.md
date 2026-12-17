---
name: rust-devops
description: "Build Rust CI pipelines, container images, cross-target artifacts and release checks. Skip editing runtime service logic or publishing without authorization."
---

# Devops in Rust

## Scope

Build Rust CI pipelines, container images, cross-target artifacts and release checks. For editing runtime service logic or publishing without authorization, skip this workflow. Follow project instructions and the selected crate's edition, minimum Rust version, feature set and target. Match dependencies to the lockfile where available.

## Procedure

1. Read repo automation, target triples, MSRV, linker, runtime libraries, lockfile policy and deployment constraints. Identify trust levels and separate build from release.
2. Run formatting, package-specific linting, tests and explicit docs or target checks as appropriate. Use --locked for reproducible builds with a committed lockfile. Cache by toolchain, target, configuration and dependency inputs.
3. Use a minimal non-root runtime with required libraries, certificates and data. Verify artifact provenance and platform compatibility. Restrict workflow permissions and isolate secrets from untrusted contributions.

## Guardrails

Do not print build secrets, interpolate untrusted event data into shell source or treat a successful cross-check as a runtime smoke test. Keep publication and deployment separately authorized.

When a binary builds but fails in a minimal container, read [the decision example and failure test](references/decision.md) before choosing an approach.

## Verification

Validate workflow syntax, build a clean artifact and smoke-test startup, configuration failure and shutdown in the intended runtime where possible. List unavailable platforms.

Run the affected project's checks where available. Report the decision, changed behavior, commands and results, and any untested paths. For review-only requests, leave files untouched.
