# An old job finishes after a new window request

## Worked decision

Assign each request a generation and associate it with a live window instance. Cancel superseded work where possible. When the event arrives, verify the instance and generation before updating UI state and release obsolete resources.

## Failure test

Force job B to finish before job A and verify B remains displayed. Close and recreate a window with the same label before A returns. Confirm the new window receives no stale result or unintended permissions.

## Further reading

[Technical reference](https://v2.tauri.app/security/capabilities/). Use documentation matching the target project's versions.
