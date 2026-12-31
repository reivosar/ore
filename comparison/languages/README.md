# The same thing in six languages

Eight small tasks, each written in ore, Python, Go, Rust, Elixir, and Java. Each task has its own page with all the code.

All six were run. In the first two tasks ore also shows the size and the date of each file. Everything else gave the same answers.

## Lines

| Task | ore | Python | Go | Rust | Elixir | Java |
|---|---|---|---|---|---|---|
| [1. List the files over 1 MB](1-list/README.md) | 1 | 4 | 21 | 16 | 7 | 13 |
| [2. Open that list as an API](2-api/README.md) | 2 | 17 | 36 | 28 | 22 | 27 |
| [3. Keep a number that many can add to safely](3-state/README.md) | - | 12 | 10 | 9 | 6 | 8 |
| [4. A type with operations](4-type/README.md) | 10 | 13 | 18 | 19 | 14 | 16 |
| [5. Something is not there](5-failure/README.md) | 6 | 8 | 31 | 14 | 14 | 13 |
| [6. Replace mail in a test](6-swap/README.md) | 16 | 16 | 17 | 27 | 18 | 24 |
| [7. Do two slow things at once](7-together/README.md) | 10 | 8 | 16 | 11 | 9 | 14 |
| [8. Delete old files every day](8-batch/README.md) | 2 | 8 | 33 | 22 | 12 | 16 |

## Words and symbols

| Task | ore | Python | Go | Rust | Elixir | Java |
|---|---|---|---|---|---|---|
| [1. List the files over 1 MB](1-list/README.md) | 5 | 44 | 110 | 131 | 60 | 123 |
| [2. Open that list as an API](2-api/README.md) | 10 | 140 | 235 | 263 | 154 | 253 |
| [3. Keep a number that many can add to safely](3-state/README.md) | - | 71 | 46 | 88 | 65 | 64 |
| [4. A type with operations](4-type/README.md) | 49 | 89 | 109 | 137 | 115 | 113 |
| [5. Something is not there](5-failure/README.md) | 50 | 61 | 176 | 140 | 113 | 144 |
| [6. Replace mail in a test](6-swap/README.md) | 71 | 142 | 138 | 190 | 122 | 144 |
| [7. Do two slow things at once](7-together/README.md) | 38 | 63 | 100 | 114 | 74 | 119 |
| [8. Delete old files every day](8-batch/README.md) | 16 | 66 | 168 | 175 | 101 | 122 |

Empty lines are not counted. A word, a number, or a single symbol counts as one.

## What has to be written

| To do this | ore | Python | Go | Rust | Elixir | Java |
|---|---|---|---|---|---|---|
| Pass a failure on | nothing | nothing, and nothing shows it | `if err != nil` | `?` | `with` | `Optional`, or an exception |
| Do two things at once | nothing | `async`, `await`, `gather` | `go` and a channel | `thread::spawn` and `join` | `Task.async` and `Task.await` | an executor and `get` |
| Say what a stand-in must do | an interface | nothing, or a `Protocol` | an `interface` | a `trait` and `impl` | a `@callback` and `@behaviour` | an `interface` and `implements` |
| Put the parts together | nothing | by hand | by hand | by hand | by hand | by hand, or a library |
| Stop a value from changing | nothing | `frozen=True` | not possible for fields | nothing | nothing | `record`, `final` |
| Open it as an API | `api open` | a server and a route | a server and a route | a library and a route | a library and a route | a server and a route |

## ore and Python, side by side

### Open that list as an API

ore:

```
big: files where size > 1000000
api open big
```

Python:

```python
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


def big():
    return [
        file.name
        for file in sorted(Path(".").iterdir())
        if file.is_file() and file.stat().st_size > 1_000_000
    ]


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != "/big":
            self.send_error(404)
            return
        self.send_response(200)
        self.end_headers()
        self.wfile.write("\n".join(big()).encode())


ThreadingHTTPServer(("127.0.0.1", 8101), Handler).serve_forever()
```

[The other languages](2-api/README.md)

### Something is not there

ore:

```
prices: {apple: 1200, pear: 300}

shop {
  taxed(item String): (prices find item) * 1.1
}

shop taxed "apple"
shop taxed "melon" | else(e) { "not found" }
```

Python:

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

[The other languages](5-failure/README.md)

### Do two slow things at once

ore:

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

Python:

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

[The other languages](7-together/README.md)

### Delete old files every day

ore:

```
old: files where age > 30 days
@every(1 day) old delete
```

Python:

```python
import time
from pathlib import Path

DAY = 24 * 60 * 60

while True:
    for file in Path(".").iterdir():
        if file.is_file() and time.time() - file.stat().st_mtime > 30 * DAY:
            file.unlink()
    time.sleep(DAY)
```

[The other languages](8-batch/README.md)

## Where the others are better

- They have been used by many people for years. ore is new, and runs only on a Mac with Apple silicon.
- Python and Elixir need fewer lines than ore in the seventh task, and Python needs as many in the sixth.
- Go, Rust, and Java are faster. ore is faster than Python in nine of [ten standard programs](../speed/README.md), but not faster than these three.
- A number that changes in memory is easy in all five. ore has no way to write it.
- What ore does by convention is not written anywhere in the code. A reader has to know the rule. The other five show it.
- They have libraries, tools, and years of answers to look up.

## Notes

- Python, Go, and Java use only what comes with the language. In the second task, Rust uses `tiny_http` and Elixir uses `bandit`.
- One author wrote every version. An expert could make some of them shorter.
- A database is not compared, because most of the five need an extra library to reach one.
- Measured on 2026-12-31 with Python 3.15.2, Go 1.26.9, Rust 1.75.0, Elixir 1.18.3, and Java 21.0.6.
- The Go server built with Go 1.22.4 did not start on the macOS used here. With 1.26.9 the same code ran.
