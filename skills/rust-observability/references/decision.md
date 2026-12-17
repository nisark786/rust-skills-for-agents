# Request context crosses a spawned task

## Worked decision

Use an explicit child span or instrument the spawned future with the current span if the task belongs to that request. For background work that outlives the request use a correlation link appropriate to the tracing backend. Prefer instrument(skip_all) plus approved fields.

## Failure test

Interleave two tasks carrying distinct synthetic IDs and a sentinel credential. Verify event parentage and search captured fields, error chains and exporter output for the sentinel. Ensure labels stay constant as IDs vary.

## Further reading

[Technical reference](https://docs.rs/tracing/latest/tracing/attr.instrument.html). Use documentation matching the target project's versions.
