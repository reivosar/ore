# Examples

Each one is small, runs as it is, and says in its first lines how to run it. Every one of them is run by the tests, so none of them is out of date.

Run them from the folder of ore. If you are new here, take them from the top.

## The first steps

| | What it shows |
|---|---|
| [hello.ore](hello.ore) | values, names, a value inside a text, an operation of your own, and handing an answer on with `\|` |
| [choose.ore](choose.ore) | `if`, `else`, and `when` |
| [rank.ore](rank.ore) | an object of your own, asked from the file or from the terminal |
| [lists.ore](lists.ore) | choosing, sorting, grouping, and adding up a list, many values under one name, and `for` |
| [words.ore](words.ore) | counting words, and finding and replacing by a pattern |
| [types.ore](types.ore) | a type of your own, what may be left out, and values that never change |
| [failures.ore](failures.ore) | making a failure, handling it, and letting it pass |
| [stop.ore](stop.ore) | stopping at a line, in an editor or with `ore debug`, and looking at the values there |

## Small apps

| | What it shows |
|---|---|
| [discount.ore](discount.ore) | the smallest API |
| [todo/](todo/index.ore) | an API with a table |
| [booking/](booking/index.ore) | checking what comes in, with messages of your own, and `@log` |
| [policies/](policies/index.ore) | every way to follow a policy: by its name, chosen with `@policy`, for several values, and nearer in a folder |
| [shop/](shop/index.ore) | changing two tables together with `db transaction { }` |
| [bank/](bank/index.ore) | every way to use `db transaction { }`: across objects, one in another, with `else`, with `fail`, and its tests. `ore test --coverage` shows what they leave out |
| [search/](search/index.ore) | SQL in [a file of its own](search/find_books.sql), with conditions that may be left out |
| [sales/](sales/index.ore) | a batch that reads a CSV file and writes one, with values from the terminal |
| [cleaner/](cleaner/index.ore) | a batch that runs again and again, or from `cron` |
| [rates/](rates/index.ore) | asking another service with a key, two answers at the same time, and a stand-in for the network |
| [mail/](mail/index.ore) | folders, interfaces, `@share` and `@use`, and tests with a stand-in |

## Screens

| | What it shows |
|---|---|
| [hana_kitchen/](hana_kitchen/index.ore) | a page to book a table, made from a type and its policies. [This is how it looks](../docs/screens/README.md) |
