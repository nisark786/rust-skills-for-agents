use std::sync::atomic::{AtomicUsize, Ordering};

pub fn take(stock: &AtomicUsize) -> bool {
    stock.fetch_sub(1, Ordering::Relaxed) > 0
}
