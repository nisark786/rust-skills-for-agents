# A dependency unexpectedly enables a feature

## Worked decision

Use `cargo tree -e features -i dep_name` with a version qualifier if ambiguous. Disabling defaults on one edge cannot cancel a feature enabled by another unified edge. Trace all incoming edges before changing the manifest.

## Failure test

Check the package alone with --no-default-features, then as part of the workspace and on the relevant target. Include a minimal consumer using default-features = false. Record which edge reintroduced the feature.

## Further reading

[Technical reference](https://doc.rust-lang.org/cargo/reference/features.html). Use documentation matching the target project's versions.
