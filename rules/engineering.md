# Optional project instructions for Rust

Adapt these lines to the repository's actual CI and tooling.

- Read the nearest project instructions, manifest, toolchain, target and supported features first. Inspect callers and existing tests. Respect the requested scope and preserve unrelated changes.
- Pick the narrowest relevant skill. For a known borrow error start with rust-ownership. For an unknown failure start with rust-debugging. Bring in another skill only when the task crosses that boundary.
- Before running Cargo on unfamiliar code, inspect build scripts, proc macros and project tooling. Use a suitable isolated environment and keep credentials out of logs.
- Prefer safe, idiomatic Rust and the project's existing dependencies. State the compatibility and maintenance cost of a new dependency, public API change, unsafe block or minimum compiler increase.
- Reproduce defects when practical and cover the failure with a test. Check formatting with `cargo fmt --all -- --check` in a compatible workspace. Adapt `cargo check -p PACKAGE`, `cargo clippy -p PACKAGE --all-targets` and `cargo test -p PACKAGE` to CI. Check relevant doctests, feature combinations and targets separately. Use the repo's lint policy.
- Distinguish compilation, test execution and runtime evidence. Report failures and skipped checks with reasons. Keep reviews read-only unless fixes were requested.
