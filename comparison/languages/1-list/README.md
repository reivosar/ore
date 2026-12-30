# 1. List the files over 1 MB

Print the names of the files in this folder that are larger than 1,000,000 bytes.

[All tasks](../README.md)

| | ore | Python | Go | Rust | Elixir | Java |
|---|---|---|---|---|---|---|
| Lines | 1 | 4 | 21 | 16 | 7 | 13 |
| Words and symbols | 5 | 44 | 110 | 131 | 60 | 123 |

## ore (draft, never run)

```
files where size > 1000000
```

- `files` is already there, so there is nothing to import and no folder to open.
- The answer is shown because it was asked for. There is no print.
- The other five walk through the folder, look at each file, and print it.

## To be fair

- Python and Elixir are short here too. For a script that runs once, the difference is small.
- Go and Rust make the writer say what happens when a file cannot be read. In ore that failure goes to the sender by itself.

## Python

```python
from pathlib import Path

for file in sorted(Path(".").iterdir()):
    if file.is_file() and file.stat().st_size > 1_000_000:
        print(file.name)
```

## Go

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

## Rust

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

## Elixir

```elixir
File.ls!()
|> Enum.filter(fn name ->
  info = File.stat!(name)
  info.type == :regular and info.size > 1_000_000
end)
|> Enum.sort()
|> Enum.each(&IO.puts/1)
```

## Java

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

Next: [Open that list as an API](../2-api/README.md)
