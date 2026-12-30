use std::thread;
use std::time::Duration;

fn count(_item: &str) -> i64 {
    thread::sleep(Duration::from_millis(200));
    3
}

fn main() {
    let apples = thread::spawn(|| count("apple"));
    let pears = thread::spawn(|| count("pear"));
    println!("{}", apples.join().unwrap() + pears.join().unwrap());
}
