# An allocation fix appears faster on a microbenchmark

## Worked decision

Include input construction only if it is part of the operation under study. Consume outputs to prevent dead-code elimination. Compare allocation counts as well as wall time and measure end-to-end memory retention for reused buffers.

## Failure test

Alternate baseline and candidate trials with identical fixtures including an unusually large item followed by small items. Check peak retained capacity and tail latency after the large item.

## Further reading

[Technical reference](https://nnethercote.github.io/perf-book/profiling.html). Use documentation matching the target project's versions.
