---
name: rust-code-review
description: "Review Rust diffs for evidence-backed regressions, correctness, soundness and verification gaps. Skip implementation requests without a review."
---

# Code Review in Rust

## Scope

Review Rust diffs for evidence-backed regressions, correctness, soundness and verification gaps. For implementation requests without a review, skip this workflow. Follow project instructions and the selected crate's edition, minimum Rust version, feature set and target. Match dependencies to the lockfile where available.

## Procedure

1. Read the requested base and head, changed lines and relevant callers. Separate pre-existing issues from introduced behavior. Keep review-only work read-only.
2. Trace high-impact paths first, including ownership and drop changes, async cancellation, partial writes, unsafe preconditions, public API compatibility and feature-gated callers.
3. For each finding give severity, file and line, realistic trigger, impact, evidence and a minimal fix or regression test. Distinguish confirmed defects from questions and untested risks.

## Guardrails

Do not invent findings to fill a quota, report style as a defect or claim checks passed without results. Avoid executing untrusted patch code outside an appropriate environment.

When a harmless-looking edit changes drop timing, read [the decision example and failure test](references/decision.md) before choosing an approach.

## Verification

Validate findings against unchanged context and existing tests. Lead with actionable findings in impact order, or explicitly state none found, then list checks and residual gaps.

Run the affected project's checks where available. Report the decision, changed behavior, commands and results, and any untested paths. For review-only requests, leave files untouched.
