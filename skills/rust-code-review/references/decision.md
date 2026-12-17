# A harmless-looking edit changes drop timing

## Worked decision

A newly introduced guard binding can keep a mutex held until the end of a scope. Trace the guard through callbacks and awaits, then check whether a reachable path reacquires the same lock. Suggest a smaller lexical block only if the sequence warrants it.

## Failure test

Locate a caller that invokes the callback while the guard is live and show where it re-enters. If re-entry is structurally impossible, drop the finding. Describe a bounded regression test without editing the patch.

## Further reading

[Technical reference](https://doc.rust-lang.org/reference/destructors.html). Use documentation matching the target project's versions.
