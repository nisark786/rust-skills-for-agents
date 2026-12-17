# Rust skills for coding agents

38 independent skills for working on Rust projects in Claude Code, Codex, Antigravity, Cursor and GitHub Copilot. Each skill explains when to use it, how to choose an implementation and what evidence to collect before finishing. Worked decisions and failure tests load separately.

[Browse the 38 skills](docs/catalog.md) · [Review the research](docs/sources.md) · [Evaluate an agent](evaluations/README.md)

## Install in an existing project

Run from the directory containing your Rust project. Replace `my-rust-project` with its path. The installer uses Python 3.9+ and the standard library. On Windows, use `py -3` in place of `python3`.

```sh
git clone https://github.com/nisark786/rust-skills-for-agents.git
cd rust-skills-for-agents
python3 scripts/install.py --project ../my-rust-project --agent codex --profile core --dry-run
python3 scripts/install.py --project ../my-rust-project --agent codex --profile core
```

| Tool | Flag | Project location |
| --- | --- | --- |
| Codex | `--agent codex` | `.agents/skills/` |
| Antigravity | `--agent antigravity` | `.agents/skills/` |
| Claude Code | `--agent claude` | `.claude/skills/` |
| Cursor | `--agent cursor` | `.agents/skills/` |
| GitHub Copilot | `--agent copilot` | `.agents/skills/` |

Open the target project in a fresh session. Check the skill list or ask the agent to identify the applicable skill and its source path. Remote agents need access to the project files in their own workspace. Commit the installed directories if your team wants to share them.

### Pick a profile

| Profile | Coverage |
| --- | --- |
| `core` | 9 skills for everyday Rust, testing, debugging and review |
| `backend` | Core plus architecture, futures, Tokio, HTTP design, database, auth, security and tracing |
| `systems` | Core plus unsafe Rust, FFI, concurrency, parallelism, performance and networking |
| `all` | All 38, including specialized targets and frameworks |

Start small to keep the agent's skill list focused. Add project-specific skills by exact name. For example, install for both Claude Code and Antigravity in an Axum project.

```sh
python3 scripts/install.py --project ../my-rust-project --agent claude --agent antigravity --profile backend --skill rust-axum --skill rust-redis
```

For one skill, omit the profile.

```sh
python3 scripts/install.py --project ../my-rust-project --agent codex --skill rust-ownership
```

The installer copies entire folders, deduplicates shared destinations and skips identical copies. Markdown files differing only in LF or CRLF line endings are left untouched. It stops on detected conflicts before copying. If your agent scans multiple paths, use one supported path per skill to avoid duplicate entries. To install manually, copy a complete folder such as [rust-ownership](skills/rust-ownership) into a supported location.

**Updates and removal.** Review the diff against the newer checkout. Move any outdated skill folders to a backup outside discovery paths, then rerun the installer and reconcile local edits. To remove skills, move just the folders you installed out of the agent's skills directory. The installer leaves existing project instructions alone.

## Try it

- **Codex** — `$rust-ownership Fix E0502 in the parser. Preserve the public API and explain any new allocation.`
- **Claude Code** — `/rust-code-review Review this diff for regressions. Give file and line evidence and leave the tree unchanged.`
- **Automatic selection** — “Our Tokio worker shuts down while jobs are queued. Make shutdown bounded and test what happens to each accepted job.”

For persistent project conventions, adapt the optional [engineering rules](rules/engineering.md) into your existing instructions. Each skill works independently of that file. The installer installs no hooks and changes no global settings.

## Verify this checkout

```sh
python3 scripts/validate.py
python3 scripts/test_install.py
python3 scripts/test_guidance.py
python3 evaluations/test_activation.py
python3 evaluations/test_seats.py
python3 evaluations/run.py --self-test
```

Use Python 3.9+ with SQLite support and Git. The final command uses a modern stable Rust compiler and no external crates. It runs eight broken starters and eight controls, including a two-writer SQLite test. The guidance checks cover selected decisions and known contradictions across all 38 skills. A separate [review baseline](evaluations/reviewed.json) flags edits to instructions and examples, including unfamiliar wording. Live activation rates require actual client traces. The optional [Codex discovery check](scripts/check_codex.py) needs a Codex CLI with the app-server skills/list method. Discovery checks and Rust fixture checks measure different things. Use the [evaluation guide](evaluations/README.md) to measure agent behavior.

See [CONTRIBUTING.md](CONTRIBUTING.md) for changes to the catalog.
