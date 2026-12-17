# A generic method blocks dynamic dispatch

## Worked decision

A sink trait with `fn send<T>(&self, item: T)` cannot dispatch that method through dyn. If all sinks consume bytes, take `&[u8]` in the dispatchable method and move serialization to a generic helper. If the set is closed, compare an enum match before introducing allocation.

## Failure test

Compile a Vec of two different boxed sinks, send the same payload through each and verify the results. If using a Sized helper, ensure the erased call uses only the byte method.

## Further reading

[Technical reference](https://doc.rust-lang.org/reference/items/traits.html). Use documentation matching the target project's versions.
