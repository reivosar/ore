# Ideas

ore asks two questions. Can a language stay simple enough to write on the first day, and still do more and more? And can it do that without depending on anything else?

| Idea | What it costs |
|---|---|
| **Start from the shell.** A line that works is never thrown away. It gets a name, and is opened as an API, a page, or a batch | Answers are objects, not text. `ls`, `git`, and bash scripts do not run in it |
| **Let nothing change.** What cannot change needs no guard: no locks, no ownership to learn. [Memory](memory.md) | There is no counter in memory. ore is faster than Python, and well behind Rust |
| **Let failure travel by itself.** Only the place that can do something says so | The code does not show which lines can fail |
| **Need nothing else.** Whoever runs an app can know and control all of it | No libraries from other languages. What ore does not bring, you write |
| **Let names do the work of settings.** `Order` gives `order`, `orders`, and a table | A convention is not written in the code. You have to know it |
| **Close the folder.** Its inside can be rewritten, and nobody notices | What is used further away needs an interface |

## What decides what gets in

- A beginner can write something useful right away, and nothing has to be unlearned later.
- Doing more means more messages, not more syntax. What cannot be told in one phrase stays out.
- What could lose data or open a door is never a convention. It has to be written.
- A new part goes into ore only when most apps need it.

## What ore did not write

SQLite for the database, and curl for asking other servers. Both come with macOS, so Apple closes the holes in them. Everything else is written in ore.

## What does not run yet

- Login, mail that is really sent, and an AI as an object that can be asked. Mail can be given as an object of your own.
- On a page: words in another language than the names in the code, and a button on each row of a table.
- Asking ore what a thing is tied to, what is shared, which operations can fail, and which SQL a line becomes.
- Rehearsing a message, and waiting for a person's approval.
- Running tests when something changes, and keeping a real failure as a test.
- Writing the first draft of an interface.
- An object that watches another and starts it again.
- A batch that knows which items were already done.
- Sending messages to another machine, other than over HTTP.
- Another database, or an object of your own shared as `db`.
- Any system other than macOS on Apple silicon.
- Checking every read and write of the runtime while the tests run. Until then, [tests alone](memory.md#what-is-not-guaranteed) guard it.

How long to wait for an answer before giving up is an open question.

## Where they come from

The line at a prompt comes from the shell, and messages from Smalltalk. Expecting failure comes from Erlang, safe memory and catching mistakes before running from Rust, and names that stand for expressions from Haskell.
