# An administrator acts within only one tenant

## Worked decision

Resolve membership from a trusted subject. Scope resource lookup and update to that membership and the requested ID. Treat an ID in the path as a selector. For batch requests define atomic rejection or explicitly authorized partial results.

## Failure test

Create local fixtures with two tenants sharing a display ID. Change only the target tenant under the same authenticated session. Check read, update, list and export behavior and verify no foreign record or count leaks.

## Further reading

[Technical reference](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html). Use documentation matching the target project's versions.
