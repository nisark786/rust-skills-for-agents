# A timeout competes with a partially completed read

## Worked decision

Recreating read_exact inside select can lose consumed bytes when the other branch wins. Retain a buffer and offset outside the loop and use a cancellation-safe read operation, or keep one pinned read future alive across timer ticks. Handle EOF before completion.

## Failure test

Use a duplex stream to deliver a prefix, trigger a timer, then deliver the suffix. Assert one exact frame and clean shutdown. Repeat with early EOF and a stalled peer under a bounded timeout.

## Further reading

[Technical reference](https://docs.rs/tokio/latest/tokio/macro.select.html). Use documentation matching the target project's versions.
