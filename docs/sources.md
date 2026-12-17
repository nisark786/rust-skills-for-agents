# Research and design notes

Each skill links to a technical source in its decision example. These notes record cross-cutting choices and additional references. Resolve version-sensitive APIs against the target manifest, lockfile and toolchain. A link to latest documentation does not pin a project version.

## Discovery and portability

| Documentation | Design choice |
| --- | --- |
| [Agent Skills specification](https://agentskills.io/specification) | Keep names aligned with folder names and use a compact SKILL.md with direct relative links. |
| [Codex skills](https://developers.openai.com/codex/skills/) | Use explicit task-oriented names and selective profiles because discovery context is limited and description visibility varies by version. |
| [Claude Code skills](https://code.claude.com/docs/en/skills) | Install under .claude/skills. Keep the common format free of tool-specific invocation settings. |
| [Antigravity skills](https://antigravity.google/docs/skills/) and [discovery](https://antigravity.google/docs/customization-discovery/) | Use the plural .agents folder for workspace installs. Local and remote visibility differ. |
| [Cursor skills](https://cursor.com/docs/skills) and [Copilot skills](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills) | Use the shared .agents project path to avoid separate copies per compatible client. |

## Rust decisions

- [Borrowing](https://doc.rust-lang.org/book/ch04-02-references-and-borrowing.html), [Cow](https://doc.rust-lang.org/std/borrow/enum.Cow.html) and [destructors](https://doc.rust-lang.org/reference/destructors.html) inform the ownership workflow. Locate last use and drop scope before changing representation.
- [Rust API guidelines](https://rust-lang.github.io/api-guidelines/checklist.html), [Cargo compatibility](https://doc.rust-lang.org/cargo/reference/semver.html) and [rust-analyzer architecture](https://rust-analyzer.github.io/book/contributing/architecture.html) motivate testing downstream callers separately from internal modules.
- [Cargo features](https://doc.rust-lang.org/cargo/reference/features.html), [rust-version](https://doc.rust-lang.org/cargo/reference/rust-version.html) and [test selection](https://doc.rust-lang.org/cargo/commands/cargo-test.html) explain why a workspace build alone cannot establish every supported feature combination.
- [Unsafe operations](https://doc.rust-lang.org/edition-guide/rust-2024/unsafe-op-in-unsafe-fn.html), [raw slice construction](https://doc.rust-lang.org/std/slice/fn.from_raw_parts.html) and [Miri](https://github.com/rust-lang/miri) inform the requirement for local safety arguments and explicit limitations of dynamic checks.
- [Tokio shutdown](https://tokio.rs/tokio/topics/shutdown), [blocking work](https://docs.rs/tokio/latest/tokio/task/fn.spawn_blocking.html), [task handles](https://docs.rs/tokio/latest/tokio/task/struct.JoinHandle.html) and [select cancellation](https://docs.rs/tokio/latest/tokio/macro.select.html) drive distinct checks for admission, cancellation, partial progress and joining.
- [Axum middleware](https://docs.rs/axum/latest/axum/middleware/index.html) and [Actix state](https://actix.rs/docs/application/) call for framework-specific tests of rejection ordering and worker-local state.
- [SQLx transactions](https://docs.rs/sqlx/latest/sqlx/struct.Transaction.html), [PostgreSQL retries](https://www.postgresql.org/docs/current/mvcc-serialization-failure-handling.html) and [broker acknowledgements](https://www.rabbitmq.com/docs/confirms) inform the separate failure tests for rollback, unknown outcomes and redelivery.
- [JWT best practices](https://www.rfc-editor.org/rfc/rfc8725), [OWASP authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html), [RustSec](https://rustsec.org/) and [tracing fields](https://docs.rs/tracing/latest/tracing/attr.instrument.html) cover separate checks for identity, object permissions, advisories and sensitive data.
- [Protobuf evolution](https://protobuf.dev/programming-guides/proto3/), [tonic timeouts](https://docs.rs/tonic/latest/tonic/struct.Request.html) and [gRPC deadlines](https://grpc.io/docs/guides/deadlines/) inform client compatibility and bounded streaming tests.
