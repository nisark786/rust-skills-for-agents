# Partially initialized storage becomes visible

## Worked decision

Prefer Vec::push with reserved capacity. If audited initialization requires spare_capacity_mut, initialize each slot before exposing it as T. Track the initialized prefix, ensure cleanup on unwind and never set length to capacity speculatively.

## Failure test

Use a drop counter and a producer that fails after k elements. Assert each initialized value drops once and no uninitialized slot is read. Cover k equal to zero and the final length, including zero-sized elements where relevant.

## Further reading

[Technical reference](https://doc.rust-lang.org/reference/behavior-considered-undefined.html). Use documentation matching the target project's versions.
