# Contributing

1. Define a concrete Rust task and a close alternative where the skill should stay inactive. Check [the catalog](docs/catalog.md) for overlap first.
2. Edit the canonical folder in `skills/`. Keep the name identical to the directory and use a double-quoted, single-line description with a clear activation and exclusion. This repository uses two metadata fields for portability.
3. Include scope, a decision procedure, guardrails and observable verification steps. Put a worked decision, failure test and primary source in `references/decision.md`. Keep every installed skill self-contained.
4. Update the catalog, [evaluation cases](evaluations/cases.json), counts and any relevant installer profiles. Preserve standalone installation. Check current official docs and record assumptions that depend on a version or target.
5. Maintain the reviewed cue, required advice and contradictory example in [guidance.py](scripts/guidance.py). Keep the cue specific to the positive prompt. If a check fails, inspect the decision before updating the rule. Avoid weakening guidance to satisfy a test. For a new executable task include a failing starter, a passing control and an independent downstream test.
6. Run the checks in the [README](README.md). For routing changes, record client version, task, observed selection and evidence. Keep credentials, proprietary code and unrelated logs out of examples.
