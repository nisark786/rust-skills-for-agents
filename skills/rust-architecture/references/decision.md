# A domain rule is duplicated across transports

## Worked decision

If a CLI and HTTP handler both select eligible records, extract a pure function over domain types. Keep parsing, credentials and status codes at the edges. Only split a shared crate if both binaries need independent packages or dependency isolation.

## Failure test

Drive identical inputs through both adapters. Compare the domain outcome for valid and rejected records and check that the CLI build does not gain a web runtime solely to use the rule.

## Further reading

[Technical reference](https://rust-analyzer.github.io/book/contributing/architecture.html). Use documentation matching the target project's versions.
