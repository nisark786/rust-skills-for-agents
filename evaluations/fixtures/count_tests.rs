use candidate::count_unique;

#[test]
fn order_contract() {
    assert!(count_unique(&[]).is_empty());
    let entries = count_unique(&["b", "a", "b", "c", "a", ""]);
    assert_eq!(
        entries,
        vec![("b".into(), 2), ("a".into(), 2), ("c".into(), 1), ("".into(), 1)]
    );
}
