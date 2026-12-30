# 7. Do two slow things at once

Count two things that take 0.2 seconds each, and add the counts. It should take about 0.2 seconds, not 0.4.

[All tasks](../README.md)

| | ore | Python | Go | Rust | Elixir | Java |
|---|---|---|---|---|---|---|
| Lines | 10 | 8 | 16 | 11 | 9 | 14 |
| Words and symbols | 38 | 63 | 100 | 114 | 74 | 119 |

## ore (draft, never run)

```
stock {
  @use(clock)
  count(item String): {
    clock wait 200 ms
    3
  }
}

apples: stock count "apple"
pears: stock count "pear"
apples + pears
```

- Nothing says "at the same time". Two named lines that only read run together, and `+` waits for both.
- There is no `async`, `await`, channel, or thread to write.

## To be fair

- ore takes more lines here than Python and Elixir. An operation has to belong to an object, so the slow part needs one around it.
- Because nothing is written, a reader has to know the rule. In the other five it can be seen in the code.
- In ore a line that changes something keeps its place in the order. The other five leave that to the writer.

## Python

```python
import asyncio


async def count(item):
    await asyncio.sleep(0.2)
    return 3


async def main():
    apples, pears = await asyncio.gather(count("apple"), count("pear"))
    print(apples + pears)


asyncio.run(main())
```

## Go

```go
package main

import (
	"fmt"
	"time"
)

func count(item string) int {
	time.Sleep(200 * time.Millisecond)
	return 3
}

func main() {
	apples := make(chan int)
	pears := make(chan int)
	go func() { apples <- count("apple") }()
	go func() { pears <- count("pear") }()
	fmt.Println(<-apples + <-pears)
}
```

## Rust

```rust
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
```

## Elixir

```elixir
defmodule Stock do
  def count(_item) do
    Process.sleep(200)
    3
  end
end

apples = Task.async(fn -> Stock.count("apple") end)
pears = Task.async(fn -> Stock.count("pear") end)
IO.puts(Task.await(apples) + Task.await(pears))
```

## Java

```java
import java.util.concurrent.Executors;

public class Together {
    static int count(String item) throws InterruptedException {
        Thread.sleep(200);
        return 3;
    }

    public static void main(String[] args) throws Exception {
        try (var threads = Executors.newVirtualThreadPerTaskExecutor()) {
            var apples = threads.submit(() -> count("apple"));
            var pears = threads.submit(() -> count("pear"));
            System.out.println(apples.get() + pears.get());
        }
    }
}
```

Before: [Replace mail in a test](../6-swap/README.md) | Next: [Delete old files every day](../8-batch/README.md)
