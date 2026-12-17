# A create request may be retried after a timeout

## Worked decision

In one transaction reserve a unique key for tenant, principal and operation, persist the new object and record a replayable result. On conflict verify the fingerprint and current permission before returning prior data. Define a retention window and behavior for in-flight requests.

## Failure test

Issue simultaneous identical creates and drop one response after commit. Expect one durable object. Change the payload under the same key and require a conflict. Repeat under another tenant and check isolation.

## Further reading

[Technical reference](https://www.rfc-editor.org/rfc/rfc9110.html). Use documentation matching the target project's versions.
