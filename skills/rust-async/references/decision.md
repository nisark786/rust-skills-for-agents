# A notification races with waker registration

## Worked decision

A producer can publish after the first empty check but before registration. Use an existing channel or a synchronized protocol that registers the current waker and rechecks readiness. Release internal locks before invoking arbitrary wake logic.

## Failure test

Control the producer with a barrier so it publishes in the registration window. Require completion without polling on a timer. Poll again with a different waker before publication and verify the active task is notified.

## Further reading

[Technical reference](https://doc.rust-lang.org/std/future/trait.Future.html). Use documentation matching the target project's versions.
