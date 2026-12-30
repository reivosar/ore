#[allow(dead_code)]
struct Order {
    name: String,
    price: i64,
}

impl Order {
    fn taxed(&self) -> i64 {
        self.price * 110 / 100
    }

    fn discount(&self, percent: i64) -> i64 {
        self.price * (100 - percent) / 100
    }
}

fn main() {
    let apple = Order { name: "apple".to_string(), price: 1200 };
    println!("{}", apple.taxed());
    println!("{}", apple.discount(10));
    println!("{}", apple.price);
}
