# A foreign API allows null for an empty byte buffer

## Worked decision

Branch on zero length before constructing a slice and return an empty slice for the allowed case. For positive lengths reject null and excessive sizes. A non-null check cannot prove a single live allocation, valid access or the required borrowing lifetime.

## Failure test

From a C fixture test the documented empty representation and a valid allocated buffer. Test rejected inputs only where the wrapper promises safe rejection. Instrument the matching deallocator to count releases and avoid intentionally invoking undefined behavior.

## Further reading

[Technical reference](https://doc.rust-lang.org/nomicon/ffi.html). Use documentation matching the target project's versions.
