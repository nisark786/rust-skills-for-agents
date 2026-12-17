# A loop becomes an iterator pipeline

## Worked decision

Replacing an eager loop with a lazy map defers effects until consumption. Replacing it with collect over Result stops at the first error. Preserve whether later records were processed and when resources were released.

## Failure test

Use a spy sink for valid, malformed and valid records in that order. Compare delivered records, reported errors and call order with the original implementation, including an empty input.

## Further reading

[Technical reference](https://doc.rust-lang.org/std/iter/index.html). Use documentation matching the target project's versions.
