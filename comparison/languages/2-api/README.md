# 2. Open that list as an API

Answer an HTTP request with the same list, as JSON.

[All tasks](../README.md)

| | ore | Python | Go | Rust | Elixir | Java |
|---|---|---|---|---|---|---|
| Lines | 2 | 17 | 36 | 28 | 22 | 27 |
| Words and symbols | 10 | 140 | 235 | 263 | 154 | 253 |

## ore (draft, never run)

```
big: files where size > 1000000
api open big
```

- The line from the first task is not rewritten. It gets a name, and `api open` opens it.
- The address, the JSON, and the status of a failure come from conventions.
- The other five need a server, a route, and a conversion to JSON around the same work.

## To be fair

- Python, Go, and Java do this with what comes with the language. Rust uses `tiny_http` and Elixir uses `bandit`.
- A framework such as FastAPI makes this shorter than the code here.

## Python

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

## Go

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

## Rust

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

## Elixir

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

## Java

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

Before: [List the files over 1 MB](../1-list/README.md) | Next: [Keep a number that many can add to safely](../3-state/README.md)
