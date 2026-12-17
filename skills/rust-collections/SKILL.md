---
name: rust-collections
description: "Choose Rust collections, iterators, allocation strategies and ordering for data processing. Skip parallel scheduling or database indexes."
---

# Collections in Rust

## Scope

Choose Rust collections, iterators, allocation strategies and ordering for data processing. For parallel scheduling or database indexes, skip this workflow. Follow project instructions and the selected crate's edition, minimum Rust version, feature set and target. Match dependencies to the lockfile where available.

## Procedure

1. Record read/write mix, cardinality, order, duplicate semantics, expected input size and whether values can be borrowed.
2. Choose Vec for contiguous access, VecDeque for both ends, HashMap for key lookup and BTreeMap for sorted traversal. Use entry for conditional insertion and borrowed lookups where possible.
3. Stream when callers can consume incrementally. Use collect::<Result<Vec<_>, _>>() for fail-fast fallible transforms, or account for every rejected record if partial results are intended.

## Guardrails

Avoid relying on hash iteration order, reserving unbounded capacity from external lengths, or silently dropping errors through flatten or filter_map. Preserve Unicode boundaries.

When deduplication must preserve input order, read [the decision example and failure test](references/decision.md) before choosing an approach.

## Verification

Test empty data, repeated keys, invalid elements and ordering. Measure representative allocation or timing if claiming improvement.

Run the affected project's checks where available. Report the decision, changed behavior, commands and results, and any untested paths. For review-only requests, leave files untouched.
