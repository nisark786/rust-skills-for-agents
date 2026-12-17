# A histogram is slower after parallelization

## Worked decision

A global mutex per item serializes updates. Fold into private fixed-size bins, then reduce by elementwise addition using a zero array. Check accumulator width and memory per partial result before choosing bin count.

## Failure test

Compare skewed and uniform inputs with chunk sizes that leave a remainder. Verify every bin and the total against a sequential count. Measure setup separately and retain the serial path for small workloads if faster.

## Further reading

[Technical reference](https://docs.rs/rayon/latest/rayon/iter/trait.ParallelIterator.html). Use documentation matching the target project's versions.
