pub fn count_unique(items: &[&str]) -> Vec<(String, usize)> {
    let mut counts = std::collections::BTreeMap::new();
    for item in items {
        *counts.entry((*item).to_owned()).or_insert(0) += 1;
    }
    counts.into_iter().collect()
}
