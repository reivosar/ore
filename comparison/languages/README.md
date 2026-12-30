# The same thing in six languages

**The ore code is a draft. There is no implementation, so it has never been run.** The other five were run and gave the same answers.

## Lines

| | ore | Python | Go | Rust | Elixir | Java |
|---|---|---|---|---|---|---|
| 1. List the files over 1 MB | 1 | 4 | 21 | 16 | 7 | 13 |
| 2. Open that list as an API | 2 | 17 | 36 | 28 | 22 | 27 |
| 3. Keep a number that many can add to safely | - | 12 | 10 | 9 | 6 | 8 |

## Words and symbols

| | ore | Python | Go | Rust | Elixir | Java |
|---|---|---|---|---|---|---|
| 1. List the files over 1 MB | 5 | 44 | 110 | 131 | 60 | 123 |
| 2. Open that list as an API | 10 | 140 | 235 | 263 | 154 | 253 |
| 3. Keep a number that many can add to safely | - | 71 | 46 | 88 | 65 | 64 |

From the first task to the second, ore keeps the same line, gives it a name, and opens it. The others need a server around it.
ore has no answer to the third task. In ore only the database and files can change, so there is no number kept in memory.

## 1. List the files over 1 MB

### ore (draft)

```
files where size > 1000000
```

### Python

```python
from pathlib import Path

for file in sorted(Path(".").iterdir()):
    if file.is_file() and file.stat().st_size > 1_000_000:
        print(file.name)
```

### Go

```go
package main

import (
	"fmt"
	"log"
	"os"
)

func main() {
	entries, err := os.ReadDir(".")
	if err != nil {
		log.Fatal(err)
	}
	for _, entry := range entries {
		info, err := entry.Info()
		if err != nil {
			log.Fatal(err)
		}
		if info.Mode().IsRegular() && info.Size() > 1_000_000 {
			fmt.Println(info.Name())
		}
	}
}
```

### Rust

```rust
use std::{fs, io};

fn main() -> io::Result<()> {
    let mut names = Vec::new();
    for entry in fs::read_dir(".")? {
        let entry = entry?;
        let info = entry.metadata()?;
        if info.is_file() && info.len() > 1_000_000 {
            names.push(entry.file_name().to_string_lossy().into_owned());
        }
    }
    names.sort();
    for name in names {
        println!("{name}");
    }
    Ok(())
}
```

### Elixir

```elixir
File.ls!()
|> Enum.filter(fn name ->
  info = File.stat!(name)
  info.type == :regular and info.size > 1_000_000
end)
|> Enum.sort()
|> Enum.each(&IO.puts/1)
```

### Java

```java
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;

public class List {
    public static void main(String[] args) throws IOException {
        try (var files = Files.list(Path.of("."))) {
            files.filter(file -> Files.isRegularFile(file) && file.toFile().length() > 1_000_000)
                .map(file -> file.getFileName().toString())
                .sorted()
                .forEach(System.out::println);
        }
    }
}
```

## 2. Open that list as an API

### ore (draft)

```
big: files where size > 1000000
api open big
```

### Python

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

### Go

```go
package main

import (
	"fmt"
	"log"
	"net/http"
	"os"
	"strings"
)

func big() ([]string, error) {
	entries, err := os.ReadDir(".")
	if err != nil {
		return nil, err
	}
	var names []string
	for _, entry := range entries {
		info, err := entry.Info()
		if err != nil {
			return nil, err
		}
		if info.Mode().IsRegular() && info.Size() > 1_000_000 {
			names = append(names, info.Name())
		}
	}
	return names, nil
}

func main() {
	http.HandleFunc("/big", func(w http.ResponseWriter, r *http.Request) {
		names, err := big()
		if err != nil {
			http.Error(w, "server error", http.StatusInternalServerError)
			return
		}
		fmt.Fprint(w, strings.Join(names, "\n"))
	})
	log.Fatal(http.ListenAndServe("127.0.0.1:8102", nil))
}
```

### Rust

```rust
use std::{fs, io};
use tiny_http::{Response, Server};

fn big() -> io::Result<Vec<String>> {
    let mut names = Vec::new();
    for entry in fs::read_dir(".")? {
        let entry = entry?;
        let info = entry.metadata()?;
        if info.is_file() && info.len() > 1_000_000 {
            names.push(entry.file_name().to_string_lossy().into_owned());
        }
    }
    names.sort();
    Ok(names)
}

fn main() {
    let server = Server::http("127.0.0.1:8103").unwrap();
    for request in server.incoming_requests() {
        let response = if request.url() != "/big" {
            Response::from_string("not found").with_status_code(404)
        } else {
            match big() {
                Ok(names) => Response::from_string(names.join("\n")),
                Err(_) => Response::from_string("server error").with_status_code(500),
            }
        };
        let _ = request.respond(response);
    }
}
```

### Elixir

```elixir
Mix.install([:bandit])

defmodule Api do
  use Plug.Router

  plug :match
  plug :dispatch

  get "/big" do
    send_resp(conn, 200, Enum.join(big(), "\n"))
  end

  match _ do
    send_resp(conn, 404, "not found")
  end

  defp big do
    File.ls!()
    |> Enum.filter(fn name ->
      info = File.stat!(name)
      info.type == :regular and info.size > 1_000_000
    end)
    |> Enum.sort()
  end
end

{:ok, _} = Bandit.start_link(plug: Api, ip: {127, 0, 0, 1}, port: 8104)
Process.sleep(:infinity)
```

### Java

```java
import com.sun.net.httpserver.HttpServer;
import java.io.IOException;
import java.net.InetSocketAddress;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.stream.Collectors;

public class Api {
    static String big() throws IOException {
        try (var files = Files.list(Path.of("."))) {
            return files.filter(file -> Files.isRegularFile(file) && file.toFile().length() > 1_000_000)
                .map(file -> file.getFileName().toString())
                .sorted()
                .collect(Collectors.joining("\n"));
        }
    }

    public static void main(String[] args) throws IOException {
        var server = HttpServer.create(new InetSocketAddress("127.0.0.1", 8105), 0);
        server.createContext("/big", exchange -> {
            var body = big().getBytes();
            exchange.sendResponseHeaders(200, body.length);
            try (var out = exchange.getResponseBody()) {
                out.write(body);
            }
        });
        server.start();
    }
}
```

## 3. Keep a number that many can add to safely

### ore (draft)

Not possible, on purpose. What changes is kept in the database or a file.

### Python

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

### Go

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

### Rust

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

### Elixir

```elixir
{:ok, counter} = Agent.start_link(fn -> 0 end)

add = fn n ->
  Agent.get_and_update(counter, fn total -> {total + n, total + n} end)
end

IO.puts(add.(3))
IO.puts(add.(3))
```

### Java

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

## Notes

- Python, Go, and Java use only what comes with the language. Rust uses `tiny_http` and Elixir uses `bandit` for the second task.
- One author wrote every version. An expert could make some of them shorter.
- Measured on 2026-12-31 with Python 3.15.2, Go 1.26.9, Rust 1.75.0, Elixir 1.18.3, and Java 21.0.6.
- The Go server built with Go 1.22.4 did not start on the macOS used here. With 1.26.9 the same code ran.
