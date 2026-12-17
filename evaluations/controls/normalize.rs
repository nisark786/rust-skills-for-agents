use std::borrow::Cow;

pub fn normalize(raw: &str) -> Cow<'_, str> {
    let value = raw.trim();
    if value.contains('_') {
        Cow::Owned(value.replace('_', "-"))
    } else {
        Cow::Borrowed(value)
    }
}
