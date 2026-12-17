use candidate::{may_edit, Principal};

#[test]
fn access_contract() {
    assert!(!may_edit(None, 1));
    for tenant in [1, 2, u64::MAX] {
        for active in [false, true] {
            for can_edit in [false, true] {
                let actor = Principal { tenant, active, can_edit };
                assert_eq!(may_edit(Some(&actor), tenant), active && can_edit);
                assert!(!may_edit(Some(&actor), 42), "cross-tenant write");
            }
        }
    }
}
