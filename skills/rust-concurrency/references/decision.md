# Two transfers acquire the same locks in opposite order

## Worked decision

Assign stable unique IDs, handle self-transfer before locking and acquire distinct accounts in ID order regardless of direction. Validate both balances and checked arithmetic before mutating either. For a small ledger a single lock can be easier to justify.

## Failure test

Synchronize opposing transfers with a start barrier. Require both threads to join within a test harness deadline and check conservation and nonnegative balances. Include insufficient funds and a same-ID transfer.

## Further reading

[Technical reference](https://doc.rust-lang.org/std/sync/index.html). Use documentation matching the target project's versions.
