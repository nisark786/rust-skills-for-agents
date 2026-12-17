#[derive(Debug, PartialEq)]
pub struct InvalidPort;

pub fn port(raw: Option<&str>) -> Result<u16, InvalidPort> {
    raw.map(str::parse::<u16>).transpose()
        .map(|v| v.unwrap_or(443)).map_err(|_| InvalidPort)
}
