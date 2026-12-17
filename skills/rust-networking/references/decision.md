# A length-prefixed protocol crosses read boundaries

## Worked decision

Track a header state and body state. Decode the declared length only after a full header arrives. Reject oversize frames immediately. Emit complete frames while retaining any prefix of the next frame. Define zero-length behavior.

## Failure test

Encode two short frames. Split their combined bytes at every possible boundary, including one complete write. Compare decoded frames. Close after each prefix and distinguish valid frame boundaries from truncation.

## Further reading

[Technical reference](https://doc.rust-lang.org/std/io/trait.Read.html). Use documentation matching the target project's versions.
