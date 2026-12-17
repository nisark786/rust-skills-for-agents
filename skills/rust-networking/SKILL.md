---
name: rust-networking
description: "Implement Rust TCP or UDP clients, socket framing, partial I/O and transport deadlines. Skip gRPC schemas or HTTP handler logic."
---

# Networking in Rust

## Scope

Implement Rust TCP or UDP clients, socket framing, partial I/O and transport deadlines. For gRPC schemas or HTTP handler logic, skip this workflow. Follow project instructions and the selected crate's edition, minimum Rust version, feature set and target. Match dependencies to the lockfile where available.

## Procedure

1. Identify stream versus datagram semantics, byte order, frame format, maximum sizes, connection ownership, TLS policy and timeout budget.
2. For streams keep decoder state across reads and preserve surplus bytes. Validate lengths and checked offsets before allocation. Handle short writes and distinguish clean EOF from truncated frames.
3. Bound buffered bytes and active peers. Propagate cancellation and deadlines through connect, handshake and transfer. For datagrams specify truncation, loss, duplication and ordering behavior.

## Guardrails

Never assume one read equals one frame, retry a partially written message without accounting for progress or disable certificate checks as a workaround.

When a length-prefixed protocol crosses read boundaries, read [the decision example and failure test](references/decision.md) before choosing an approach.

## Verification

Use loopback or in-memory peers. Test fragmentation, coalescing, oversized lengths, premature EOF, slow peers, cancellation and partial writes. Bound every stalled scenario.

Run the affected project's checks where available. Report the decision, changed behavior, commands and results, and any untested paths. For review-only requests, leave files untouched.
