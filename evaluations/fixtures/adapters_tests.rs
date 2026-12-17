use candidate::{cli, eligible, http};

#[test]
fn adapters_contract() {
    for age in 0..=u8::MAX {
        let expected = (5..=12).contains(&age);
        assert_eq!(eligible(age), expected);
        assert_eq!(cli(age), if expected { "yes" } else { "no" });
        assert_eq!(http(age), if expected { 200 } else { 403 }, "age {age}");
    }
}
