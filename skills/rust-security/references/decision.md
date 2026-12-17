# A transitive advisory appears in the lockfile

## Worked decision

Use cargo tree -i with the exact package version and target features. Identify whether the dependency runs during build, tests or production. Compare a targeted compatible update with an upstream upgrade and review lockfile churn.

## Failure test

Check the resolved version in each relevant target, rerun the project's advisory scan and exercise the path relying on the dependency. Record the advisory ID and any remaining exposure if the database or tool is unavailable.

## Further reading

[Technical reference](https://rustsec.org/). Use documentation matching the target project's versions.
