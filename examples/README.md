# Examples

Each one is small, runs as it is, and says in its first lines how to run it. Every one of them is run by the tests, so none of them is out of date.

Run them from the folder of ore. If you are new here, take them from the top.

## The first steps

| | What it shows |
|---|---|
| [hello.ore](hello.ore) | values, names, a value inside a text, and handing an answer on with `\|` |
| [choose.ore](choose.ore) | `then`, `else`, and `when` |
| [rank.ore](rank.ore) | an object of your own, asked from the file or from the terminal |
| [lists.ore](lists.ore) | choosing, sorting, grouping, and adding up a list |
| [words.ore](words.ore) | counting words, and finding and replacing by a pattern |
| [types.ore](types.ore) | a type of your own, what may be left out, and values that never change |
| [failures.ore](failures.ore) | making a failure, handling it, and letting it pass |

## Small apps

| | What it shows |
|---|---|
| [discount.ore](discount.ore) | the smallest API |
| [todo/](todo/index.ore) | an API with a table |
| [booking/](booking/index.ore) | checking what comes in, with messages of your own, and `@log` |
| [shop/](shop/index.ore) | changing two tables together with `db transaction { }` |
| [search/](search/index.ore) | SQL in [a file of its own](search/find_books.sql), with conditions that may be left out |
| [sales/](sales/index.ore) | a batch that reads a CSV file and writes one, with values from the terminal |
| [cleaner/](cleaner/index.ore) | a batch that runs again and again, or from `cron` |
| [rates/](rates/index.ore) | asking another service with a key, two answers at the same time, and a stand-in for the network |
| [mail/](mail/index.ore) | folders, interfaces, `@share` and `@use`, and tests with a stand-in |
