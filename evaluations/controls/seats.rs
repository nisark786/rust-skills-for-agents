pub fn reservation_sql() -> &'static str {
    "UPDATE seats SET remaining = remaining - 1
     WHERE tenant = ?1 AND course = ?2 AND remaining > 0"
}
