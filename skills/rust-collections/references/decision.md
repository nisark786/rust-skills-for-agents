# Deduplication must preserve input order

## Worked decision

Keep a HashSet of seen keys while retaining the original Vec entries in traversal order. For owned records choose a small stable key to store in the set. If the last record wins, decide whether to retain the first position or reorder by last occurrence.

## Failure test

Use [B1, A1, B2] with identity by letter. First wins yields [B1, A1]. Last wins at the original position yields [B2, A1]. Run with multiple map seeds to catch dependence on iteration order.

## Further reading

[Technical reference](https://doc.rust-lang.org/std/collections/index.html). Use documentation matching the target project's versions.
