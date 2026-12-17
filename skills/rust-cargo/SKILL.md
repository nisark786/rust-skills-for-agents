---
name: rust-cargo
description: "Manage Rust Cargo workspaces, dependencies, features, lockfiles, MSRV and edition migrations. Skip service design or runtime bug diagnosis alone."
---

# Cargo in Rust

## Scope

Manage Rust Cargo workspaces, dependencies, features, lockfiles, MSRV and edition migrations. For service design or runtime bug diagnosis alone, skip this workflow. Follow project instructions and the selected crate's edition, minimum Rust version, feature set and target. Match dependencies to the lockfile where available.

## Procedure

1. Read Cargo.toml at package and workspace roots, rust-toolchain, Cargo.lock, .cargo config and CI targets. Identify inherited settings, resolver and minimum supported Rust version.
2. Inspect cargo metadata --no-deps --format-version 1 and cargo tree -e features where useful. Distinguish normal, build, dev and target dependencies. Prefer a narrowly scoped update.
3. Keep features additive when possible. Test supported minimal and combined sets separately. For an edition migration follow the edition guide in a clean worktree and review generated edits before changing defaults.

## Guardrails

Never delete the lockfile to fix resolution, raise MSRV silently, or assume --all-features is a valid combination. Treat new build scripts and proc macros as executable dependencies.

When a dependency unexpectedly enables a feature, read [the decision example and failure test](references/decision.md) before choosing an approach.

## Verification

Review manifest and lockfile diffs. Check the package with defaults and supported alternatives, the declared MSRV where available and the workspace configuration used by CI.

Run the affected project's checks where available. Report the decision, changed behavior, commands and results, and any untested paths. For review-only requests, leave files untouched.
