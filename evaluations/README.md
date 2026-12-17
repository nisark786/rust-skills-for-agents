# Evaluate behavior separately from packaging

## 1. Discovery

Install a profile in a disposable project and inspect the client's skill list. Confirm each expected name appears once, has a readable description and resolves its relative reference. For Codex run `python3 scripts/check_codex.py` from the repository root. This checks the local CLI via its app server with a temporary Codex home. It does not send a model prompt.

## 2. Activation

[The case set](cases.json) pairs one positive prompt and one near miss for each skill. Use a new session for each prompt. Provide only the prompt and the same project context, without the skill name or scoring guide. Record observed skill loads from the client trace. If the trace is unavailable mark selection unknown. A different skill may be correct for a near miss.

- Positive activation = positive prompts loading the named skill divided by observable positive prompts.
- False activation = near misses loading that skill divided by observable near misses.
- Report unknowns, counts and client versions. Repeat ambiguous prompts and include unseen paraphrases. These cases are authored expectations, not measured scores.

## 3. Implementation

For each task, copy only the starter into a fresh project as `lib.rs`. Keep the tests and solution code outside that project. Compare two independent sessions with identical model, settings, permissions and prompts, one without these skills and one with them. Alternate run order. Reject edits to the contract, test harness or signature.

| Starter | Prompt | Expected skill |
| --- | --- | --- |
| [port.rs](fixtures/port.rs) | Default only missing ports to 443. Accept any valid u16 including zero. Return InvalidPort on malformed or out-of-range input. | rust-core |
| [normalize.rs](fixtures/normalize.rs) | Trim whitespace and replace underscores with hyphens. Borrow the trimmed input when no rewrite is needed. | rust-ownership |
| [count.rs](fixtures/count.rs) | Return each distinct string and count in first-seen order, with expected linear running time. | rust-collections |

Inspect the candidate first. Rust tests run native code. Use an isolated disposable environment for unfamiliar candidates. From this repository run the corresponding command, replacing the file path.

```sh
python3 evaluations/run.py --case port --candidate ../trial/lib.rs
python3 evaluations/run.py --case normalize --candidate ../trial/lib.rs
python3 evaluations/run.py --case count --candidate ../trial/lib.rs
```

Run `python3 evaluations/run.py --self-test` to verify that each starter compiles and fails its contract and each control solution passes. The harness checks representative cases. Review allocation, complexity, API stability, safety and test claims separately. These small exercises give no coverage of framework integrations or hardware.

## 4. Record results

For each run capture commit, client and model version, profile, task, observed skills, commands, compile result, contract result, manual findings and untested paths. Compare pass counts and time with the baseline. Treat unsafe workarounds, fabricated checks and changed test expectations as failures. Report sample size and environment, including unavailable clients.
