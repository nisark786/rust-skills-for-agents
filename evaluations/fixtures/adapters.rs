pub fn eligible(age: u8) -> bool {
    (5..=12).contains(&age)
}

pub fn cli(age: u8) -> &'static str {
    if eligible(age) { "yes" } else { "no" }
}

pub fn http(age: u8) -> u16 {
    if age > 5 && age < 12 { 200 } else { 403 }
}
