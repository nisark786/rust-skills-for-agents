# Drafts can be published only after validation

## Worked decision

A consuming validate method can return a ValidatedDraft with a private field. Only that type exposes publish. For records loaded from a database, decode into a runtime enum and validate transitions in the same transaction as the update.

## Failure test

Try an empty draft, reload an old record with an unknown status, and attempt two publishes. Check that validation failure preserves editable content if promised and a stale transition cannot overwrite a newer state.

## Further reading

[Technical reference](https://doc.rust-lang.org/book/ch18-03-oo-design-patterns.html). Use documentation matching the target project's versions.
