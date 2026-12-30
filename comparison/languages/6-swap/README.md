# 6. Replace mail in a test

`shop` sends mail. In use it gets the real one, and in a test it gets a stand-in. `shop` itself does not change.

[All tasks](../README.md)

| | ore | Python | Go | Rust | Elixir | Java |
|---|---|---|---|---|---|---|
| Lines | 16 | 16 | 17 | 27 | 18 | 24 |
| Words and symbols | 71 | 142 | 138 | 190 | 122 | 144 |

## ore (draft, never run)

```
Mail {
  send(text String) String
}

@share(mail)
realmail {
  send(text String): "mailed " + text
}

@share(mail, test)
fakemail {
  send(text String): "sent " + text
}

shop {
  @use(mail)
  place(item String): mail send item
}

shop place "apple"
```

- `@share(mail)` and `@use(mail)` are the only connection. Nobody writes the line that puts them together.
- `@share(mail, test)` is chosen by itself while tests run.
- The other five build `shop` twice by hand, once with each mail. Real apps often add a library for that, such as Spring in Java.

## To be fair

- The real mail here only answers `mailed apple`. No version sends anything.
- ore is not much shorter in this task. What it saves is the wiring, which grows with the app.
- In Go, as in ore, an object fits an interface without saying so.

## Python

```python
from typing import Protocol


class Mail(Protocol):
    def send(self, text: str) -> str: ...


class RealMail:
    def send(self, text: str) -> str:
        return "mailed " + text


class FakeMail:
    def send(self, text: str) -> str:
        return "sent " + text


class Shop:
    def __init__(self, mail: Mail):
        self.mail = mail

    def place(self, item: str) -> str:
        return self.mail.send(item)


print(Shop(RealMail()).place("apple"))
print(Shop(FakeMail()).place("apple"))
```

## Go

```go
package main

import "fmt"

type Mail interface {
	Send(text string) string
}

type RealMail struct{}

func (RealMail) Send(text string) string { return "mailed " + text }

type FakeMail struct{}

func (FakeMail) Send(text string) string { return "sent " + text }

type Shop struct {
	mail Mail
}

func (c Shop) Place(item string) string { return c.mail.Send(item) }

func main() {
	fmt.Println(Shop{mail: RealMail{}}.Place("apple"))
	fmt.Println(Shop{mail: FakeMail{}}.Place("apple"))
}
```

## Rust

```rust
trait Mail {
    fn send(&self, text: &str) -> String;
}

struct RealMail;

impl Mail for RealMail {
    fn send(&self, text: &str) -> String {
        format!("mailed {text}")
    }
}

struct FakeMail;

impl Mail for FakeMail {
    fn send(&self, text: &str) -> String {
        format!("sent {text}")
    }
}

struct Shop<M: Mail> {
    mail: M,
}

impl<M: Mail> Shop<M> {
    fn place(&self, item: &str) -> String {
        self.mail.send(item)
    }
}

fn main() {
    println!("{}", Shop { mail: RealMail }.place("apple"));
    println!("{}", Shop { mail: FakeMail }.place("apple"));
}
```

## Elixir

```elixir
defmodule Mail do
  @callback send(text :: String.t()) :: String.t()
end

defmodule RealMail do
  @behaviour Mail
  @impl true
  def send(text), do: "mailed " <> text
end

defmodule FakeMail do
  @behaviour Mail
  @impl true
  def send(text), do: "sent " <> text
end

defmodule Shop do
  def place(item, mail), do: mail.send(item)
end

IO.puts(Shop.place("apple", RealMail))
IO.puts(Shop.place("apple", FakeMail))
```

## Java

```java
public class Swap {
    interface Mail {
        String send(String text);
    }

    static class RealMail implements Mail {
        public String send(String text) {
            return "mailed " + text;
        }
    }

    static class FakeMail implements Mail {
        public String send(String text) {
            return "sent " + text;
        }
    }

    record Shop(Mail mail) {
        String place(String item) {
            return mail.send(item);
        }
    }

    public static void main(String[] args) {
        System.out.println(new Shop(new RealMail()).place("apple"));
        System.out.println(new Shop(new FakeMail()).place("apple"));
    }
}
```

Before: [Something is not there](../5-failure/README.md) | Next: [Do two slow things at once](../7-together/README.md)
