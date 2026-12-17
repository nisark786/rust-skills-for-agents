# A binary builds but fails in a minimal container

## Worked decision

Inspect architecture, dynamic loader and linked libraries, then runtime certificate roots, timezone data and writable paths. A missing loader can look like a missing executable. Match builder and runtime ABI deliberately.

## Failure test

Start the final image as its intended UID with the real entrypoint and disposable configuration. Exercise a local readiness check, a certificate-validated test dependency if relevant and graceful termination.

## Further reading

[Technical reference](https://doc.rust-lang.org/cargo/commands/cargo-build.html). Use documentation matching the target project's versions.
