# A race test is flaky

## Worked decision

Replace sleep-based scheduling with a channel or barrier at the critical boundary. A test-only hook can pause just after a read, let a competing update finish and then resume the first task. Use a timeout as a failure bound.

## Failure test

Repeat with both orderings, in parallel and isolated. A broken implementation should fail on the controlled schedule. For paused Tokio time verify that the project's test-util features support advancing the clock.

## Further reading

[Technical reference](https://doc.rust-lang.org/book/ch11-03-test-organization.html). Use documentation matching the target project's versions.
