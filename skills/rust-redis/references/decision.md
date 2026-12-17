# A reader can repopulate stale data after invalidation

## Worked decision

A reader loads version 7, a writer commits version 8 and deletes the key, then the reader writes version 7. For strict freshness use an authoritative version in the lookup path or bypass the cache. For bounded staleness record and test the accepted window.

## Failure test

Pause a reader after the origin read and resume it after the writer invalidates. Verify a subsequent read meets the stated contract. Force a cache outage and count origin calls under a burst.

## Further reading

[Technical reference](https://redis.io/docs/latest/commands/set/). Use documentation matching the target project's versions.
