use std::borrow::Cow;

pub fn normalize(raw: &str) -> Cow<'_, str> {
    Cow::Owned(raw.trim().replace('_', "-"))
}
