# An interrupt produces data faster than the main loop consumes it

## Worked decision

Compute worst-case backlog from peak rate and maximum time between drains. Choose a bounded single-producer queue only if the ownership model matches. Define whether overflow drops newest, drops oldest or signals a fault.

## Failure test

Simulate empty, wraparound, full and repeated overload conditions. Check ordering and loss accounting. On an authorized board measure interrupt latency and worst-case drain duration under realistic load.

## Further reading

[Technical reference](https://docs.rust-embedded.org/book/concurrency/). Use documentation matching the target project's versions.
