# One error variant would hide distinct recovery actions

## Worked decision

A missing settings file might permit defaults. Permission denied and bad syntax must still surface. Match `ErrorKind::NotFound` at the load boundary and preserve other I/O errors as sources. Keep the path in private diagnostic context when disclosure is inappropriate.

## Failure test

Inject NotFound and PermissionDenied via a fake reader so the test works even as an administrator. Feed malformed content through a successful read and check that it reaches the parse branch.

## Further reading

[Technical reference](https://doc.rust-lang.org/std/error/trait.Error.html). Use documentation matching the target project's versions.
