# Running an app

An app is a folder with an `index.ore`. `ore myapp` runs it, and keeps running while an API, a page, or a batch is open. `ore list.ore` runs one file, and `ore` alone opens the prompt. The answer of a line without a name is shown.

## From the terminal

What follows the folder is a message. There is no `main`:

```
ore myapp sales close 2026-12-31
```

- It sends `close` to `sales`. An operation outside of an object is asked by its name: `ore myapp double 3`.
- Each value is turned into its type and held against its policies. One too many or too few is told, and nothing runs.
- A value with a space goes in quotes, and a list is `1,2,3`. A length of time, a `Dict`, and a type of your own are written as in ore: `"30 days"`, `'{name: "apple", price: 120}'`. JSON can be read too.
- The lines of `index.ore` do not run then.
- An object in another folder can be asked if it is shared, and only for what its interface lists.
- A failure goes to the error output and ends with 1.

## Batches

```
old: files | filter age > 30 days
@every(1 day) old delete
```

- It does not start again while the last run is still going. A failure is written down.
- The time counts from the start of the app. For a set time of day, let `cron` send a message:

```
0 2 * * * cd /path/to/myapp && /path/to/ore . cleaner clean "30 days"
```

`cron` starts in your home folder, so `cd` comes first. It does not wait for the last run to end.

## Settings

What differs from one machine to the next is named with its type:

```
@policy { port: 1 to 65535 }
settings {
  api_key Secret
  port Number: 8000
  mail_from Optional[String]
}
```

`settings port` is the value. It comes from the environment, or from a file named `.env` in the folder of the app, in capital letters:

```
API_KEY=abc123
PORT=9000
```

- What follows `:` is used when nothing is given. Everything that is missing or wrong is told at the start, and nothing runs.
- The environment comes before `.env`. A value with nothing in it counts as not given.
- A list is `a,b,c`, a length of time `30 seconds`. In `.env`, `#` begins a note, and a value with a `#` or with spaces around it goes in quotes. `\n`, `\t`, `\"`, `\\`, and `\$` are known inside `" "`, and nothing is inside `' '`.
- Each folder names what it needs itself.
- `ore test` reads `.env.test` in the place of `.env`. Keep `.env` out of git.
- Without `settings { }`, `settings find "HOME"` answers with a text, and `settings secret "API_KEY"` with a `Secret`.

## Logs

`@log` above an operation, or above an object for all of them, writes down every message:

```
2026-12-31 10:15:02  shop place "apple": "sent apple"  12ms
```

- A failure is always written down. There are no levels.
- `@log(item)` writes only `item`, also when it fails. A `Secret` is shown as `***`.
- `log note "text"` writes a line of your own.
- Logs go to the screen. An object marked `@share(log)`, which answers `note(line String)`, can send them elsewhere.

## CSV

```
sales List[Sale]: files find "sales.csv" | read | csv
files write("orders.csv", db orders to_csv)
```

- The first line holds the names, written as ore writes them: `Unit Price` and `unitPrice` are `unit_price`. One that is not in ASCII stays as it is, and is asked for with `find`.
- Every cell is a text. Where a type is written, it becomes that type, and its policies are asked. A mistake is told with its line: `line 3: unit_price should be a Number, not "z"`.
- A column that the type does not know is left out. One that is missing is told, unless it is `Optional`.
- An empty cell is an empty text for a `String`, and not there for everything else.
- Every row has as many cells as the first line. Empty lines are passed over. The file has to be in UTF-8.
- A list or a `Dict` inside a cell is written as JSON.

## ore tidy

There is one way to lay out a file, and nothing to set. `ore tidy` does it for an app, and `ore tidy shop/index.ore` for one file.

- Two spaces for each line that is still open. A line over 100 characters is cut, and a long text stays in one piece.
- Above one thing, `@share` comes first, then `@log`, then `@policy`.
- What a file means never changes. When one file cannot be read, none is changed.

What it cannot put right is told as a note when the app starts:

```
note: index.ore line 3: write my_value, not myValue
```

- There are notes for names, for an `if` that follows an `else`, and for operations of more than 30 lines.
- The app runs all the same, but `ore test` does not pass until they are gone.
