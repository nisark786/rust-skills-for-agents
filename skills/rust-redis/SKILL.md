---
name: rust-redis
description: "Design Rust Redis cache keys, expiration, invalidation, contention handling and leases. Skip durable relational invariants or in-process HashMap selection."
---

# Redis in Rust

## Scope

Design Rust Redis cache keys, expiration, invalidation, contention handling and leases. For durable relational invariants or in-process HashMap selection, skip this workflow. Follow project instructions and the selected crate's edition, minimum Rust version, feature set and target. Match dependencies to the lockfile where available.

## Procedure

1. Classify data as derived cache, coordination state, rate limit or durable authority. Define stale tolerance, outage behavior, tenant isolation and operation budget.
2. Version and namespace keys with all visibility dimensions. Bound values and lifetimes. Use atomic set-with-expiry where needed, jitter expirations and coalesce concurrent fills per key.
3. Plan invalidation after commit and account for late fills. For leases use unique ownership tokens and atomic compare-and-delete release. Require fencing at the protected resource if stale writers could cause harm.

## Guardrails

Do not treat cache availability as authorization, use a bare DEL to release a lease or depend on a TTL alone for exclusion. Bound fallback load on the origin.

When a reader can repopulate stale data after invalidation, read [the decision example and failure test](references/decision.md) before choosing an approach.

## Verification

Test hit, miss, expiry, Redis outage, concurrent fills, stale invalidation and tenant separation. For leases test an old holder resuming after expiry.

Run the affected project's checks where available. Report the decision, changed behavior, commands and results, and any untested paths. For review-only requests, leave files untouched.
