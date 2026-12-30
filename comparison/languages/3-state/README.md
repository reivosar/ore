# 3. Keep a number that many can add to safely

Hold a total in memory, and let many add to it at the same time without losing any.

[All tasks](../README.md)

| | ore | Python | Go | Rust | Elixir | Java |
|---|---|---|---|---|---|---|
| Lines | - | 12 | 10 | 9 | 6 | 8 |
| Words and symbols | - | 71 | 46 | 88 | 65 | 64 |

## ore (draft, never run)

Not possible, on purpose. What changes is kept in the database or a file.

- ore cannot do this, on purpose. Names never change, and what changes is kept in the database or a file.
- The other five each have a safe way: a lock, an atomic number, or a process that owns the number.

## To be fair

- If a program needs a fast counter in memory, one of the other five is the right choice.

## Python

```python
from threading import Lock


class Counter:
    def __init__(self):
        self.total = 0
        self.lock = Lock()

    def add(self, n):
        with self.lock:
            self.total += n
            return self.total


counter = Counter()
print(counter.add(3))
print(counter.add(3))
```

## Go

```go
package main

import (
	"fmt"
	"sync/atomic"
)

func main() {
	var counter atomic.Int64
	fmt.Println(counter.Add(3))
	fmt.Println(counter.Add(3))
}
```

## Rust

```rust
use std::sync::atomic::{AtomicI64, Ordering};

static COUNTER: AtomicI64 = AtomicI64::new(0);

fn add(n: i64) -> i64 {
    COUNTER.fetch_add(n, Ordering::Relaxed) + n
}

fn main() {
    println!("{}", add(3));
    println!("{}", add(3));
}
```

## Elixir

```elixir
{:ok, counter} = Agent.start_link(fn -> 0 end)

add = fn n ->
  Agent.get_and_update(counter, fn total -> {total + n, total + n} end)
end

IO.puts(add.(3))
IO.puts(add.(3))
```

## Java

```java
import java.util.concurrent.atomic.AtomicLong;

public class State {
    public static void main(String[] args) {
        var counter = new AtomicLong();
        System.out.println(counter.addAndGet(3));
        System.out.println(counter.addAndGet(3));
    }
}
```

Before: [Open that list as an API](../2-api/README.md) | Next: [A type with operations](../4-type/README.md)
