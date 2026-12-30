# 4. A type with operations

Make an `Order` with a price. Ask for the price with 10% tax, the price with 10% off, and the price itself, which has not changed.

[All tasks](../README.md)

| | ore | Python | Go | Rust | Elixir | Java |
|---|---|---|---|---|---|---|
| Lines | 10 | 13 | 18 | 19 | 14 | 16 |
| Words and symbols | 49 | 89 | 109 | 137 | 115 | 113 |

## ore (draft, never run)

```
Order {
  name String
  price Number

  taxed: price * 1.1
  discount(rate Number): price * (1 - rate)
}

apple: Order(name: "apple", price: 1200)
apple taxed
apple discount 10%
apple price
```

- A line without `:` is an attribute, and a line with `:` is an operation.
- Inside the type, `price` is just `price`. There is no `self`, `this`, or `o`.
- Numbers are exact, so `price * 1.1` is safe to write. The other five use whole numbers here, because `1200 * 1.1` in ordinary floating point is not exact.

## To be fair

- Python needs `frozen=True` to stop changes. In Java a `record` does not change. In Rust and Elixir nothing changes unless asked.
- In Go the fields of a struct can be changed. The code here simply does not do it.

## Python

```python
from dataclasses import dataclass


@dataclass(frozen=True)
class Order:
    name: str
    price: int

    def taxed(self):
        return self.price * 110 // 100

    def discount(self, percent):
        return self.price * (100 - percent) // 100


apple = Order("apple", 1200)
print(apple.taxed())
print(apple.discount(10))
print(apple.price)
```

## Go

```go
package main

import "fmt"

type Order struct {
	Name  string
	Price int
}

func (o Order) Taxed() int {
	return o.Price * 110 / 100
}

func (o Order) Discount(percent int) int {
	return o.Price * (100 - percent) / 100
}

func main() {
	apple := Order{Name: "apple", Price: 1200}
	fmt.Println(apple.Taxed())
	fmt.Println(apple.Discount(10))
	fmt.Println(apple.Price)
}
```

## Rust

```rust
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
```

## Elixir

```elixir
defmodule Order do
  defstruct [:name, :price]

  def taxed(order), do: div(order.price * 110, 100)
  def discount(order, percent), do: div(order.price * (100 - percent), 100)
end

defmodule Main do
  def run do
    apple = struct(Order, name: "apple", price: 1200)
    IO.puts(Order.taxed(apple))
    IO.puts(Order.discount(apple, 10))
    IO.puts(apple.price)
  end
end

Main.run()
```

## Java

```java
public class Type {
    record Order(String name, int price) {
        int taxed() {
            return price * 110 / 100;
        }

        int discount(int percent) {
            return price * (100 - percent) / 100;
        }
    }

    public static void main(String[] args) {
        var apple = new Order("apple", 1200);
        System.out.println(apple.taxed());
        System.out.println(apple.discount(10));
        System.out.println(apple.price());
    }
}
```

Before: [Keep a number that many can add to safely](../3-state/README.md) | Next: [Something is not there](../5-failure/README.md)
