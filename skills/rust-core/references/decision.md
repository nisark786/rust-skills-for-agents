# Missing and invalid inputs have different meanings

## Worked decision

For an optional port, parse a supplied string with `raw.map(str::parse::<u16>).transpose()`. This yields `Result<Option<u16>, _>`. Apply the default only after successful parsing. If zero has a separate meaning, encode that rule explicitly.

## Failure test

With a default of 443, no value selects 443, "0" follows the zero rule, "65535" parses, and "65536" and "" return errors. Replacing a parse failure with absence should break the test.

## Further reading

[Technical reference](https://doc.rust-lang.org/std/option/enum.Option.html). Use documentation matching the target project's versions.
