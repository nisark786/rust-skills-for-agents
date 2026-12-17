use candidate::take;
use std::sync::atomic::{AtomicUsize, Ordering};
use std::sync::Barrier;
use std::thread;

#[test]
fn permits_contract() {
    for available in [0, 1, 4, 8, 12] {
        let stock = AtomicUsize::new(available);
        let barrier = Barrier::new(8);
        let wins = thread::scope(|scope| {
            let handles: Vec<_> = (0..8).map(|_| scope.spawn(|| {
                barrier.wait();
                take(&stock)
            })).collect();
            handles.into_iter().map(|h| h.join().unwrap()).filter(|b| *b).count()
        });
        assert_eq!(wins, available.min(8), "incorrect winner count");
        assert_eq!(stock.load(Ordering::Relaxed), available.saturating_sub(8));
    }
}
