// Bind tenant to ?1 and course to ?2.
pub fn reservation_sql() -> &'static str {
    "UPDATE seats SET remaining = remaining - 1 WHERE course = ?2"
}
