# 8. Delete old files every day

Delete the files in this folder that are older than 30 days, and do it again every day.

[All tasks](../README.md)

| | ore | Python | Go | Rust | Elixir | Java |
|---|---|---|---|---|---|---|
| Lines | 2 | 8 | 33 | 22 | 12 | 16 |
| Words and symbols | 17 | 66 | 168 | 175 | 101 | 122 |

## ore

```
old: files | filter age > 30 days
@every(1 day) old delete
```

- The first line can be tried by hand, to see what would be deleted. Then the second line is added.
- ore does not start a run while the last one is still going, and it reports a run that failed.

## To be fair

- The other five were run in a temporary folder. The first run deleted only the 40-day-old file. Nobody waited for the second day.
- ore waits one day before the first run, so it was tried with `@every(1 second)` instead. It also deleted only the old file.
- In practice these are often started by `cron` instead of a loop. Then the loop goes away, and a setting outside the program appears.
- The Python version stops at the first error. The Java version does not notice a file it could not delete.

## Python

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

## Go

```go
package main

import (
	"log"
	"os"
	"time"
)

const day = 24 * time.Hour

func deleteOld() error {
	entries, err := os.ReadDir(".")
	if err != nil {
		return err
	}
	for _, entry := range entries {
		info, err := entry.Info()
		if err != nil {
			return err
		}
		if info.Mode().IsRegular() && time.Since(info.ModTime()) > 30*day {
			if err := os.Remove(entry.Name()); err != nil {
				return err
			}
		}
	}
	return nil
}

func main() {
	for {
		if err := deleteOld(); err != nil {
			log.Print(err)
		}
		time.Sleep(day)
	}
}
```

## Rust

```rust
use std::time::Duration;
use std::{fs, io, thread};

const DAY: Duration = Duration::from_secs(24 * 60 * 60);

fn delete_old() -> io::Result<()> {
    for entry in fs::read_dir(".")? {
        let entry = entry?;
        let info = entry.metadata()?;
        let age = info.modified()?.elapsed().unwrap_or_default();
        if info.is_file() && age > DAY * 30 {
            fs::remove_file(entry.path())?;
        }
    }
    Ok(())
}

fn main() {
    loop {
        if let Err(error) = delete_old() {
            eprintln!("{error}");
        }
        thread::sleep(DAY);
    }
}
```

## Elixir

```elixir
defmodule Batch do
  @day 24 * 60 * 60

  def run do
    for file <- File.ls!(), old?(File.stat!(file, time: :posix)), do: File.rm!(file)
    Process.sleep(@day * 1000)
    run()
  end

  defp old?(info) do
    info.type == :regular and System.os_time(:second) - info.mtime > 30 * @day
  end
end

Batch.run()
```

## Java

```java
import java.io.File;
import java.time.Duration;

public class Batch {
    static final Duration DAY = Duration.ofDays(1);

    public static void main(String[] args) throws InterruptedException {
        while (true) {
            for (var file : new File(".").listFiles()) {
                var age = System.currentTimeMillis() - file.lastModified();
                if (file.isFile() && age > DAY.multipliedBy(30).toMillis()) {
                    file.delete();
                }
            }
            Thread.sleep(DAY);
        }
    }
}
```

Before: [Do two slow things at once](../7-together/README.md)
