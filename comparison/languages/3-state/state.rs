use std::sync::atomic::{AtomicI64, Ordering};

static COUNTER: AtomicI64 = AtomicI64::new(0);

fn add(n: i64) -> i64 {
    COUNTER.fetch_add(n, Ordering::Relaxed) + n
}

fn main() {
    println!("{}", add(3));
    println!("{}", add(3));
}
