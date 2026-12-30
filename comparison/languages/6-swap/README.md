# 6. Replace mail in a test

`checkout` sends mail. In use it gets the real one, and in a test it gets a stand-in. `checkout` itself does not change.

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

checkout {
  @use(mail)
  place(item String): mail send item
}

checkout place "apple"
```

- `@share(mail)` and `@use(mail)` are the only connection. Nobody writes the line that puts them together.
- `@share(mail, test)` is chosen by itself while tests run.
- The other five build `checkout` twice by hand, once with each mail. Real apps often add a library for that, such as Spring in Java.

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


class Checkout:
    def __init__(self, mail: Mail):
        self.mail = mail

    def place(self, item: str) -> str:
        return self.mail.send(item)


print(Checkout(RealMail()).place("apple"))
print(Checkout(FakeMail()).place("apple"))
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

type Checkout struct {
	mail Mail
}

func (c Checkout) Place(item string) string { return c.mail.Send(item) }

func main() {
	fmt.Println(Checkout{mail: RealMail{}}.Place("apple"))
	fmt.Println(Checkout{mail: FakeMail{}}.Place("apple"))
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

struct Checkout<M: Mail> {
    mail: M,
}

impl<M: Mail> Checkout<M> {
    fn place(&self, item: &str) -> String {
        self.mail.send(item)
    }
}

fn main() {
    println!("{}", Checkout { mail: RealMail }.place("apple"));
    println!("{}", Checkout { mail: FakeMail }.place("apple"));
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

defmodule Checkout do
  def place(item, mail), do: mail.send(item)
end

IO.puts(Checkout.place("apple", RealMail))
IO.puts(Checkout.place("apple", FakeMail))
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

    record Checkout(Mail mail) {
        String place(String item) {
            return mail.send(item);
        }
    }

    public static void main(String[] args) {
        System.out.println(new Checkout(new RealMail()).place("apple"));
        System.out.println(new Checkout(new FakeMail()).place("apple"));
    }
}
```

Before: [Something is not there](../5-failure/README.md) | Next: [Do two slow things at once](../7-together/README.md)
