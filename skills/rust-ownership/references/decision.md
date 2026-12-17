# A result sometimes borrows and sometimes allocates

## Worked decision

A normalizer can return `Cow<'_, str>`. Borrow the trimmed slice when no rewriting is needed, and allocate only to replace escapes. If every caller immediately stores an owned String, an owned return may be simpler. For two mutable slice elements, validate distinct indices and use split_at_mut at the larger index.

## Failure test

Run borrowed and rewritten inputs through the same caller. For a split slice, test both index orders, equal indices and out-of-bounds indices. Ensure equal indices are rejected before splitting.

## Further reading

[Technical reference](https://doc.rust-lang.org/std/borrow/enum.Cow.html). Use documentation matching the target project's versions.
