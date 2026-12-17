# A valid handler fails the Handler trait bound

## Worked decision

First isolate the handler signature. Move Json after State and parts extractors, check the state type and return type, then look for a non-Send guard surviving an await. Use debug_handler only if the matching macros feature is available.

## Failure test

Construct a request with authentication and valid JSON, then one with a malformed body. Verify the latter never mutates state. Check an unauthenticated request with invalid JSON to pin down middleware precedence.

## Further reading

[Technical reference](https://docs.rs/axum/latest/axum/extract/index.html). Use documentation matching the target project's versions.
