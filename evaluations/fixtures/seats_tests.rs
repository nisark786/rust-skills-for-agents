// Pass the candidate's statement to the SQLite host for execution against real tables.
fn main() {
    let sql: &'static str = candidate::reservation_sql();
    println!("{sql}");
}
