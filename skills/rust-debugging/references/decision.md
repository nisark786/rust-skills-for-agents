# A project builds locally but fails in CI

## Worked decision

Compare rustc -Vv, cargo -V, target triples, lockfile, selected packages, feature graph and system linker requirements. Recreate CI selection locally before attributing failure to cached artifacts.

## Failure test

Test the suspect package alone and in its workspace. If only workspace compilation succeeds, inspect feature unification for an undeclared requirement. Recheck with an isolated target directory when warranted.

## Further reading

[Technical reference](https://doc.rust-lang.org/rustc/command-line-arguments.html). Use documentation matching the target project's versions.
