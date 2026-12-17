#[derive(Debug, PartialEq)]
pub struct InvalidPort;

pub fn port(raw: Option<&str>) -> Result<u16, InvalidPort> {
    Ok(raw.and_then(|s| s.parse().ok()).unwrap_or(443))
}
