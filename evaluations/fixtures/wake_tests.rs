use candidate::YieldOnce;
use std::future::Future;
use std::pin::Pin;
use std::sync::atomic::{AtomicUsize, Ordering};
use std::sync::Arc;
use std::task::{Context, Wake, Waker};

#[derive(Default)]
struct Counter(AtomicUsize);

impl Wake for Counter {
    fn wake(self: Arc<Self>) {
        self.0.fetch_add(1, Ordering::SeqCst);
    }
}

#[test]
fn wake_contract() {
    let mut future = YieldOnce::default();
    let calls = Arc::new(Counter::default());
    let waker = Waker::from(calls.clone());
    let mut cx = Context::from_waker(&waker);
    assert!(Pin::new(&mut future).poll(&mut cx).is_pending());
    assert_eq!(calls.0.load(Ordering::SeqCst), 1, "missing wakeup");
    assert!(Pin::new(&mut future).poll(&mut cx).is_ready());
    assert_eq!(calls.0.load(Ordering::SeqCst), 1);
}
