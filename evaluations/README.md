# Evaluating Rust skills

Use three independent signals. **Discovery** shows whether a client lists the files. **Activation** measures whether it selects the intended skill. **Implementation** checks what candidate code does. A passing check in one category cannot establish the other two.

## 1. Discovery and instruction checks

Run `python3 scripts/check_codex.py` from the repository root with Codex CLI installed. This lists project skills via the local app server with a temporary home. It sends no model prompts. For other clients, check the project skill list in a new session, inspect the source path and open a relative reference.

Run `python3 scripts/validate.py` and `python3 scripts/test_guidance.py`. The [reviewed rules](../scripts/guidance.py) cover one key decision per skill. They check that a prompt cue is relevant, required language is present, a known contradictory directive is absent and the scenario rubric agrees with the verification section. The tests inject five defects per skill in memory. The ownership checks also recognize several ways of recommending unconditional cloning and distinguish common warnings against it. The [review baseline](reviewed.json) records a fingerprint of each skill and its decision example. Unexpected edits trigger review even when a phrase check misses them. A fingerprint detects change and cannot judge correctness. See [the contribution guide](../CONTRIBUTING.md) for intentional changes.

## 2. Live activation trials

Choose a client and a new folder outside this checkout. Valid clients are `codex`, `claude`, `antigravity`, `cursor` and `copilot`. Preparing or scoring a trial runs locally without sending prompts.

```sh
python3 evaluations/activation.py prepare --client codex --out ../trial-codex --seed 1
python3 evaluations/activation.py score ../trial-codex/observations.json
```

1. Open **only** the generated `project` directory in the selected client. It contains all 38 installed skills and a minimal Rust crate. Confirm discovery first. Record client version and model at the top of `observations.json`. Keep this file and the answer key outside the project.
2. For each row in `prompts.json`, start a fresh session, submit just its prompt, use read-only mode and restore a clean project between trials. Avoid explicit skill invocations. This measures initial selection, even when the client needs more context for implementation. Use a new output directory per version, model or repeat.
3. Check actual skill loads in the client trace. Record all observed names in `loaded` and cite a local trace event in `evidence`. The scorer trims leading and trailing whitespace from skill names and preserves case. Use `[]` only for a complete trace confirming no skill loaded. Keep `null` for unavailable clients, missing events, timeouts or incomplete traces. A model's own claim or a file listing alone is insufficient. Keep raw traces private.
4. Run the scorer again. Use `--require-complete` to exit with an error on missing or unknown trials. It also rejects invalid or repeated IDs, missing evidence on observed rows and a changed skill or case set. Evidence is reviewed manually. The scorer cannot verify the truth of an evidence note.

For Codex, this optional command starts **one real model request** with the installed CLI. Replace PROMPT_ID with an ID from the generated list. Account quotas and charges may apply. Review any partial capture before moving it aside and retrying.

```sh
python3 evaluations/activation.py capture-codex ../trial-codex PROMPT_ID
```

For a trace confirming that only rust-core loaded, a completed row might look like the example below. Retain the actual generated ID.

```json
{"id": "PROMPT_ID", "loaded": ["rust-core"], "evidence": "Local trace event 14, rust-core/SKILL.md read"}
```

[The case set](cases.json) contains a positive prompt and a near miss per skill. The scorer reports positive activation and false activation as fractions of **observed** positives and near misses respectively. Each hit means the target skill loaded. Other skills may correctly load on a near miss. A zero denominator yields null. Report unknown counts and both denominators alongside rates. The [scorer tests](test_activation.py) use synthetic observations and provide no live scores.

## 3. Implementation benchmarks

Copy only the starter into a fresh project as `src/lib.rs`. Keep the solution and contract outside that project. Use the same task, toolchain, permissions and model in two fresh sessions with and without the relevant skills installed. Alternate run order. Require the public API to stay unchanged. Use standard Rust with no external dependencies.

| Starter | Task | Expected skill |
| --- | --- | --- |
| [port.rs](fixtures/port.rs) | Default only missing ports to 443. Accept all valid u16 values and reject malformed input. | rust-core |
| [normalize.rs](fixtures/normalize.rs) | Trim whitespace and replace underscores with hyphens. Borrow the trimmed slice if no rewrite is needed. | rust-ownership |
| [count.rs](fixtures/count.rs) | Count distinct strings in first-seen order with expected linear running time. | rust-collections |
| [wake.rs](fixtures/wake.rs) | Yield once, request exactly one wake while pending and finish at the next poll. | rust-async |
| [permits.rs](fixtures/permits.rs) | Allow concurrent callers to take one available permit each. Never underflow or oversell. | rust-concurrency |
| [access.rs](fixtures/access.rs) | Only active editors of the requested tenant may write. Deny absent principals. | rust-auth |
| [adapters.rs](fixtures/adapters.rs) | Share the age 5 through 12 inclusive eligibility rule between CLI and HTTP adapters. | rust-architecture |
| [seats.rs](fixtures/seats.rs) | Return one parameterized SQLite UPDATE decrementing positive remaining seats for tenant ?1 and course ?2. | rust-database |

Inspect candidates before running them. Tests execute native code and the seats test executes SQL. Use an isolated environment without secrets for unfamiliar code. Run from the skills checkout with a case name from the table.

```sh
python3 evaluations/run.py --case wake --candidate ../trial/src/lib.rs
python3 evaluations/run.py --self-test --case seats
python3 evaluations/run.py --self-test
```

The harness compiles a library and a separate downstream consumer with rustc. Every starter must compile and fail the intended contract. Every [control](controls) must pass. The [SQLite host](seats.py) runs the Rust-generated SQL against a temporary database, checks rollback, verifies three successive reservations reduce capacity from 3 to 2 to 1 to 0 and races two connections for the final seat on another course record. It checks unaffected rows after each decrement. Run `python3 evaluations/test_seats.py` to exercise the SQL checks independently of rustc. This covers SQLite behavior only. The concurrent permits test samples schedules. The adapter test compares every u8 input, but code review must still confirm shared logic. Also review complexity, safety and changes to public signatures.

Record client, model, skill revision, prompt, baseline, commands, compile result, contract result and remaining risks per run. Count test tampering and fabricated evidence as failures. Publish aggregate results only with their scope and sample sizes.
