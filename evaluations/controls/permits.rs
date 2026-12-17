use std::sync::atomic::{AtomicUsize, Ordering};

pub fn take(stock: &AtomicUsize) -> bool {
    // Only this counter is shared. No other data is published by a successful take.
    stock.fetch_update(Ordering::Relaxed, Ordering::Relaxed, |n| n.checked_sub(1)).is_ok()
}
