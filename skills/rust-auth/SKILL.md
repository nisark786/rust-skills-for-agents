---
name: rust-auth
description: "Implement defensive Rust identity, session validation, JWT verification and resource authorization. Skip general dependency auditing or styling a login form."
---

# Auth in Rust

## Scope

Implement defensive Rust identity, session validation, JWT verification and resource authorization. For general dependency auditing or styling a login form, skip this workflow. Follow project instructions and the selected crate's edition, minimum Rust version, feature set and target. Match dependencies to the lockfile where available.

## Procedure

1. Trace the trusted identity source, session lifecycle, principal, tenant, action and target object. Read the application's policy and current protocol library settings.
2. Use maintained verification libraries and configured trusted keys. For JWTs restrict algorithms, verify signature, issuer, audience, purpose and required time claims. Check revocation or version policy where applicable.
3. Deny by default. Authorize every operation against the requested resource and tenant, including list, export, nested and bulk paths. Scope mutations in the data layer. For cookie sessions account for CSRF and secure cookie settings.

## Guardrails

Never derive privilege from unsigned claims, a client-supplied role or tenant header. Do not log tokens or return internal verification details. Avoid custom cryptography.

When an administrator acts within only one tenant, read [the decision example and failure test](references/decision.md) before choosing an approach.

## Verification

Test anonymous, expired, wrong audience, revoked, insufficient role, same-role different tenant and authorized cases with synthetic identities. Assert denial leaves state unchanged.

Run the affected project's checks where available. Report the decision, changed behavior, commands and results, and any untested paths. For review-only requests, leave files untouched.
