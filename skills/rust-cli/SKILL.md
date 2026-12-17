---
name: rust-cli
description: "Build Rust command-line interfaces, argument parsing, standard streams and exit codes. Skip GUI behavior or HTTP routing."
---

# Cli in Rust

## Scope

Build Rust command-line interfaces, argument parsing, standard streams and exit codes. For GUI behavior or HTTP routing, skip this workflow. Follow project instructions and the selected crate's edition, minimum Rust version, feature set and target. Match dependencies to the lockfile where available.

## Procedure

1. Identify existing subcommands, shell consumers, exit semantics, configuration precedence and non-interactive requirements. Check whether paths can contain non-UTF-8 bytes.
2. Separate parsing from the testable command. Preserve PathBuf or OsString for OS inputs. Reuse the project's parser and validate conflicting options before side effects.
3. Keep machine output on stdout and diagnostics on stderr. Respect explicit formatting flags, terminal detection and broken-pipe policy. Return an exit status after cleanup.

## Guardrails

Avoid prompting in unattended mode, forcing color into structured output or panicking on write failures. Do not exit deep inside library logic.

When a command gains a JSON output mode, read [the decision example and failure test](references/decision.md) before choosing an approach.

## Verification

Run the built binary with valid and invalid flags, redirected input and output, paths with spaces and a closed pipe. Assert stdout, stderr and exit code independently.

Run the affected project's checks where available. Report the decision, changed behavior, commands and results, and any untested paths. For review-only requests, leave files untouched.
