# A stream feeds a slow consumer

## Worked decision

Use a bounded channel to relay producer output. Stop on receiver closure and cancel upstream work on deadline. Before a downstream tonic call, compute remaining time and use the supported request timeout API. Reject an exhausted budget locally.

## Failure test

Read one item then hold the receiver. Verify producer progress is bounded by the buffer and in-flight work. Drop the receiver and assert termination under a deadline. Check no additional upstream calls start.

## Further reading

[Technical reference](https://grpc.io/docs/guides/deadlines/). Use documentation matching the target project's versions.
