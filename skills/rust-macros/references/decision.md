# Deriving an implementation for a generic type

## Worked decision

Split the input generics into impl parameters, type arguments and a where clause with the project's syntax library. Add bounds only for field types the generated method actually uses. Avoid requiring a skipped marker parameter to implement the derived trait.

## Failure test

Derive on a type containing a lifetime, a const generic, a where clause and a skipped PhantomData field. Compile with a non-implementing marker. Include one unsupported attribute and assert the diagnostic points to that attribute.

## Further reading

[Technical reference](https://doc.rust-lang.org/reference/procedural-macros.html). Use documentation matching the target project's versions.
