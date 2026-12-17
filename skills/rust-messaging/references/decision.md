# A publisher crashes after broker acceptance

## Worked decision

The outbox row can remain pending even after delivery. Retry with the original event ID. A consumer should use a unique key over consumer identity and event ID so duplicate delivery cannot reapply the mutation. Retain receipts for the replay horizon.

## Failure test

Inject the crash just before marking the row sent, then restart the worker after lease expiry. Deliver both copies concurrently and assert one business change and no stuck row. Roll back a failed consumer transaction and ensure a retry can succeed.

## Further reading

[Technical reference](https://www.rabbitmq.com/docs/confirms). Use documentation matching the target project's versions.
