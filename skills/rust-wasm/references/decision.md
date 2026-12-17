# A JavaScript consumer retains a byte view

## Worked decision

For data that must survive later Rust calls prefer a copied Uint8Array or a documented handle with explicit disposal. A view into linear memory must be recreated after memory growth and cannot outlive the allocation.

## Failure test

Read bytes through the binding, trigger further allocations and read the original result again. Verify the promised lifetime, reject invalid input as a host-visible error and repeat after cleanup in the actual target host.

## Further reading

[Technical reference](https://rustwasm.github.io/docs/wasm-bindgen/wasm-bindgen-test/browsers.html). Use documentation matching the target project's versions.
