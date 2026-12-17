---
name: rust-database
description: "Implement Rust database transactions with PostgreSQL, SQLite, SQLx or Diesel, query correctness, migrations and pool limits. Skip Redis cache policy or non-database data structures."
---

# Database in Rust

## Scope

Implement Rust database transactions with PostgreSQL, SQLite, SQLx or Diesel, query correctness, migrations and pool limits. For Redis cache policy or non-database data structures, skip this workflow. Follow project instructions and the selected crate's edition, minimum Rust version, feature set and target. Match dependencies to the lockfile where available.

## Procedure

1. Read schema, migration history, backend and driver versions, sync versus async API, isolation level, pool size and tenant keys. Identify the invariant under concurrent writers.
2. Bind values and allowlist dynamic identifiers. Enforce invariants with appropriate database constraints and tenant-scoped predicates. Execute related writes on the same transaction connection and check affected rows.
3. Commit explicitly, handle rollback failures and distinguish serialization failures from ambiguous commit outcomes. Keep external I/O outside retryable transactions. Use staged compatible migrations for rolling deployments.

## Guardrails

Never mutate applied migration history or run destructive checks on live data. Do not wrap synchronous Diesel calls directly in async handlers. Bound blocking work and pool acquisition. For SQLite, use separate connections to the same temporary file for contention tests. Recheck behavior on the deployment engine before claiming coverage of PostgreSQL isolation or retries.

When two transactions pass the same availability check, read [the decision example and failure test](references/decision.md) before choosing an approach.

## Verification

Use an isolated matching database. Test migration from a previous schema, rollback, concurrent writers, cross-tenant reads and writes, and pool exhaustion. Check SQLx offline metadata when applicable.

Run the affected project's checks where available. Report the decision, changed behavior, commands and results, and any untested paths. For review-only requests, leave files untouched.
