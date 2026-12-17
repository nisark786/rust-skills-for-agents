use candidate::{port, InvalidPort};

#[test]
fn port_contract() {
    assert_eq!(port(None), Ok(443));
    assert_eq!(port(Some("0")), Ok(0));
    assert_eq!(port(Some("65535")), Ok(65535));
    for value in ["", "65536", "-1", "443x"] {
        assert_eq!(port(Some(value)), Err(InvalidPort));
    }
}
