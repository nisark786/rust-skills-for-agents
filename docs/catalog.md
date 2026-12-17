# Skill catalog

Install a single folder by its exact name or use a profile from the [installation guide](../README.md). Each folder is independent.

## Language and memory

- [rust-core](../skills/rust-core/SKILL.md) — Implement local Rust logic with enums, Option, pattern matching and conversions.
- [rust-ownership](../skills/rust-ownership/SKILL.md) — Resolve Rust borrow conflicts, lifetimes, E0382, E0499, E0502 and unnecessary clones.
- [rust-type-system](../skills/rust-type-system/SKILL.md) — Design Rust trait bounds, associated types, generics, dyn dispatch and object-safe interfaces.
- [rust-error-handling](../skills/rust-error-handling/SKILL.md) — Design Rust Result types, error provenance, propagation and recovery boundaries.
- [rust-collections](../skills/rust-collections/SKILL.md) — Choose Rust collections, iterators, allocation strategies and ordering for data processing.
- [rust-macros](../skills/rust-macros/SKILL.md) — Author Rust macro_rules, derives and procedural macros with reliable diagnostics.
- [rust-unsafe](../skills/rust-unsafe/SKILL.md) — Review or minimize Rust unsafe blocks, pointer invariants and unsafe Send or Sync implementations.

## Design and packaging

- [rust-architecture](../skills/rust-architecture/SKILL.md) — Plan Rust crate boundaries, dependency direction and modular service decomposition.
- [rust-api-design](../skills/rust-api-design/SKILL.md) — Design or evolve a Rust library public API, downstream compatibility and SemVer.
- [rust-cargo](../skills/rust-cargo/SKILL.md) — Manage Rust Cargo workspaces, dependencies, features, lockfiles, MSRV and edition migrations.
- [rust-patterns](../skills/rust-patterns/SKILL.md) — Model Rust state transitions, newtypes, builders and typestate invariants.
- [rust-refactoring](../skills/rust-refactoring/SKILL.md) — Restructure existing Rust code while preserving observable behavior and contracts.
- [rust-documentation](../skills/rust-documentation/SKILL.md) — Write Rustdoc, crate guides, public examples and executable documentation tests.

## Async and concurrency

- [rust-async](../skills/rust-async/SKILL.md) — Reason about Rust futures, pinning, wakers, cancellation and executor-independent async design.
- [rust-tokio](../skills/rust-tokio/SKILL.md) — Manage Tokio tasks, select loops, bounded channels, blocking work and graceful shutdown in Rust.
- [rust-concurrency](../skills/rust-concurrency/SKILL.md) — Coordinate Rust threads, channels, shared state, atomic ordering and lock lifetimes.
- [rust-parallelism](../skills/rust-parallelism/SKILL.md) — Parallelize Rust CPU workloads with Rayon, chunking and deterministic reductions.

## Services and storage

- [rust-backend](../skills/rust-backend/SKILL.md) — Design Rust HTTP service contracts, resilience, request budgets and idempotent mutations.
- [rust-axum](../skills/rust-axum/SKILL.md) — Implement Rust Axum handlers, extractors, Router state, Tower layers and rejections.
- [rust-actix](../skills/rust-actix/SKILL.md) — Build Rust Actix Web routes, web::Data state, extractors, middleware and ResponseError mappings.
- [rust-database](../skills/rust-database/SKILL.md) — Implement Rust database transactions with PostgreSQL, SQLite, SQLx or Diesel, query correctness, migrations and pool limits.
- [rust-redis](../skills/rust-redis/SKILL.md) — Design Rust Redis cache keys, expiration, invalidation, contention handling and leases.
- [rust-auth](../skills/rust-auth/SKILL.md) — Implement defensive Rust identity, session validation, JWT verification and resource authorization.
- [rust-grpc](../skills/rust-grpc/SKILL.md) — Build Rust tonic and prost gRPC services, compatible protobuf schemas and bounded streams.
- [rust-messaging](../skills/rust-messaging/SKILL.md) — Design Rust broker consumers, publisher confirms, idempotency, outbox delivery and retry policies.

## Quality and operations

- [rust-testing](../skills/rust-testing/SKILL.md) — Design Rust unit, integration, property, regression and deterministic async tests.
- [rust-security](../skills/rust-security/SKILL.md) — Review defensive Rust input validation, dependency advisories, secrets and resource boundaries.
- [rust-performance](../skills/rust-performance/SKILL.md) — Profile Rust CPU, latency, throughput, memory or allocation regressions and evaluate optimizations.
- [rust-observability](../skills/rust-observability/SKILL.md) — Instrument Rust services with tracing spans, structured logs, metrics and request correlation.
- [rust-debugging](../skills/rust-debugging/SKILL.md) — Diagnose unexplained Rust compiler failures, panics, hangs and environment-dependent regressions.
- [rust-devops](../skills/rust-devops/SKILL.md) — Build Rust CI pipelines, container images, cross-target artifacts and release checks.
- [rust-code-review](../skills/rust-code-review/SKILL.md) — Review Rust diffs for evidence-backed regressions, correctness, soundness and verification gaps.

## Targets and interfaces

- [rust-cli](../skills/rust-cli/SKILL.md) — Build Rust command-line interfaces, argument parsing, standard streams and exit codes.
- [rust-wasm](../skills/rust-wasm/SKILL.md) — Target Rust WebAssembly for browsers, JavaScript bindings or WASI hosts.
- [rust-embedded](../skills/rust-embedded/SKILL.md) — Develop Rust no_std firmware, HAL drivers, interrupts and resource-constrained targets.
- [rust-ffi](../skills/rust-ffi/SKILL.md) — Design Rust C ABI boundaries, pointer ownership, callbacks and foreign resource teardown.
- [rust-networking](../skills/rust-networking/SKILL.md) — Implement Rust TCP or UDP clients, socket framing, partial I/O and transport deadlines.
- [rust-desktop](../skills/rust-desktop/SKILL.md) — Build Rust desktop apps with Tauri or native UI event loops, IPC and window lifecycles.
