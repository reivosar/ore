use std::collections::HashMap;

fn taxed(prices: &HashMap<&str, i64>, item: &str) -> Option<i64> {
    let price = prices.get(item)?;
    Some(price * 110 / 100)
}

fn main() {
    let prices = HashMap::from([("apple", 1200), ("pear", 300)]);
    for item in ["apple", "melon"] {
        match taxed(&prices, item) {
            Some(price) => println!("{price}"),
            None => println!("not found"),
        }
    }
}
