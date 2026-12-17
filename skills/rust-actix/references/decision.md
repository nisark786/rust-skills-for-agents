# State appears to reset across requests

## Worked decision

Compare Data::new inside and outside HttpServer::new. A counter created in each factory instance is independent. For process-wide state clone the same Data handle. For cross-process coherence choose a durable shared authority.

## Failure test

Open separate connections and exercise more than one worker, instrumenting worker identity in the test harness. Verify shared increments and check that a nested scope has not registered a shadow value of the same type.

## Further reading

[Technical reference](https://actix.rs/docs/application/). Use documentation matching the target project's versions.
