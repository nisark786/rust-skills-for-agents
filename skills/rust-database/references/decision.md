# Two transactions pass the same availability check

## Worked decision

For a final seat use a guarded UPDATE with remaining > 0 and tenant plus resource predicates, checking RETURNING or the row count. Insert the reservation in the same transaction. On PostgreSQL 40001 retry the complete decision transaction with a bounded budget.

## Failure test

Start two connections against one remaining seat. Exactly one reservation succeeds. Inject failure after decrement and verify the seat returns. Repeat with a different tenant and identical local ID.

## Further reading

[Technical reference](https://www.postgresql.org/docs/current/mvcc-serialization-failure-handling.html). Use documentation matching the target project's versions.
