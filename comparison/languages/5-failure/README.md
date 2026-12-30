# 5. Something is not there

Look up a price and add tax. `apple` has a price and `melon` does not. For `melon`, say "not found".

[All tasks](../README.md)

| | ore | Python | Go | Rust | Elixir | Java |
|---|---|---|---|---|---|---|
| Lines | 6 | 8 | 31 | 14 | 14 | 13 |
| Words and symbols | 50 | 61 | 176 | 140 | 113 | 144 |

## ore (draft, never run)

```
prices: {apple: 1200, pear: 300}

shop {
  taxed(item String): (prices find item) * 1.1
}

shop taxed "apple"
shop taxed "melon" | else(e) { "not found" }
```

- `taxed` says nothing about failure. If `find` fails, the failure goes to the sender by itself.
- Only the place that knows what to do writes `else`.

## To be fair

- Rust is close: `?` does the same work with one symbol, and the type shows that it can fail.
- Python is short as well, but nothing in `taxed` or its caller tells that it can fail. If `except` is forgotten, the program stops while running.
- Go writes the check at every step. It is long, and it is also the easiest to follow by eye.

## Python

```python
prices = {"apple": 1200, "pear": 300}


def taxed(item):
    return prices[item] * 110 // 100


print(taxed("apple"))
try:
    print(taxed("melon"))
except KeyError:
    print("not found")
```

## Go

```go
package main

import (
	"errors"
	"fmt"
)

var prices = map[string]int{"apple": 1200, "pear": 300}

var errNotFound = errors.New("not found")

func find(item string) (int, error) {
	price, ok := prices[item]
	if !ok {
		return 0, errNotFound
	}
	return price, nil
}

func taxed(item string) (int, error) {
	price, err := find(item)
	if err != nil {
		return 0, err
	}
	return price * 110 / 100, nil
}

func main() {
	for _, item := range []string{"apple", "melon"} {
		price, err := taxed(item)
		if err != nil {
			fmt.Println(err)
			continue
		}
		fmt.Println(price)
	}
}
```

## Rust

```rust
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
```

## Elixir

```elixir
defmodule Shop do
  @prices %{"apple" => 1200, "pear" => 300}

  def taxed(item) do
    with {:ok, price} <- Map.fetch(@prices, item) do
      {:ok, div(price * 110, 100)}
    end
  end
end

for item <- ["apple", "melon"] do
  case Shop.taxed(item) do
    {:ok, price} -> IO.puts(price)
    :error -> IO.puts("not found")
  end
end
```

## Java

```java
import java.util.Map;
import java.util.Optional;

public class Failure {
    static final Map<String, Integer> PRICES = Map.of("apple", 1200, "pear", 300);

    static Optional<Integer> taxed(String item) {
        return Optional.ofNullable(PRICES.get(item)).map(price -> price * 110 / 100);
    }

    public static void main(String[] args) {
        for (var item : new String[] {"apple", "melon"}) {
            System.out.println(taxed(item).map(String::valueOf).orElse("not found"));
        }
    }
}
```

Before: [A type with operations](../4-type/README.md) | Next: [Replace mail in a test](../6-swap/README.md)
