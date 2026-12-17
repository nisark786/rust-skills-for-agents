# A negative example could fail for an unrelated reason

## Worked decision

Pair a compile_fail block with a compiling example sharing imports and setup. Keep the prohibited line isolated. For precise diagnostics, add a compiler fixture that checks the reason separately.

## Failure test

Introduce a misspelled import in a scratch copy. Confirm the positive control fails and fix it. Ensure the negative example compiles when the prohibited operation is replaced by a valid one.

## Further reading

[Technical reference](https://doc.rust-lang.org/rustdoc/write-documentation/documentation-tests.html). Use documentation matching the target project's versions.
