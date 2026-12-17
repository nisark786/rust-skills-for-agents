# An existing public enum needs another case

## Worked decision

A client matching both variants without a wildcard will fail when a third variant appears. For a compatible release consider a separate detailed result API alongside the old projection, provided it can represent the old semantics faithfully. Otherwise plan a breaking release.

## Failure test

Build a tiny downstream crate with an exhaustive match and another using a re-export. Compare both against the old and proposed APIs. Check that a compatibility wrapper does not silently discard an actionable error.

## Further reading

[Technical reference](https://doc.rust-lang.org/cargo/reference/semver.html). Use documentation matching the target project's versions.
