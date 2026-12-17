use candidate::normalize;
use std::borrow::Cow;

#[test]
fn ownership_contract() {
    for input in ["", "  green  ", " café ", "🌱"] {
        match normalize(input) {
            Cow::Borrowed(slice) => {
                assert_eq!(slice, input.trim());
                assert_eq!(slice.as_ptr(), input.trim().as_ptr());
            }
            Cow::Owned(_) => panic!("unchanged input must borrow"),
        }
    }
    assert_eq!(normalize(" x_y_z "), "x-y-z");
}
