# A command gains a JSON output mode

## Worked decision

Define whether output is a document or a stream of records. Serialize via a library to a writer and handle flush errors. Keep progress on stderr or suppress it. Decide how partial failure appears to a script.

## Failure test

Pipe stdout to a JSON parser with progress enabled. Include a record with quotes and a newline. Simulate a writer failing partway through and ensure the exit behavior matches the documented contract.

## Further reading

[Technical reference](https://rust-cli.github.io/book/tutorial/output.html). Use documentation matching the target project's versions.
