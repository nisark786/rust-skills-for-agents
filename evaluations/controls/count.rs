pub fn count_unique(items: &[&str]) -> Vec<(String, usize)> {
    let mut positions = std::collections::HashMap::new();
    let mut result: Vec<(String, usize)> = Vec::new();
    for &item in items {
        let index = *positions.entry(item).or_insert_with(|| {
            result.push((item.to_owned(), 0));
            result.len() - 1
        });
        result[index].1 += 1;
    }
    result
}
