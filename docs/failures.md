# Failures

Whatever can fail answers with a value or a failure. `else` handles one, and `fail` makes one:

```
db orders find id | else(e) { "not found" }
if stock > 0 { db orders add order } else { fail "sold out" }
```

- Without `else`, a failure goes to the sender by itself. Nothing marks it.
- It never disappears. One that nobody handles is shown at the prompt, or answered by the API.
- "Nothing there" is a failure like any other. There is no `null`.
- A failure stays in its request or batch. The rest keeps running.
- Inside [`db transaction { }`](database.md#all-or-nothing), it puts back what was changed.

## Where it failed

A failure that nobody handles is shown with the line where it began, and then with each line that asked for it:

```
"5oo" is not a number
  index.ore line 3: price(written String): written number
  index.ore line 4: cost(count Number, written String): count * price(written)
  index.ore line 7: shop cost(3, "5oo")
```

- It is the same in the terminal, in `ore test`, for `@async` and `@every`, and for `.sql` files.
- An API does not tell its caller. For a failure that nobody expected (500), the lines go to the log.
- An operation that asks itself as the last thing it does is shown once.
- To look at the values of that moment, use the [debugger](testing.md#stopping-at-a-line).

## Mistakes before running

What can be found before running is found then, all at once: types that do not fit, names that are not known, an `Optional` used as it is, two changes of the database with nothing around them, and more.

## At the same time

Named lines that only read are worked out at the same time. ore waits where an answer is used:

```
user User: "https://example.com/user" fetch
orders List[Order]: "https://example.com/orders" fetch
screen show [user, orders]
```

- There is no `await`, and nothing to mark.
- Lines without a name, and lines that change something, run in the order they are written.
- `map`, and `sum`, `largest`, `smallest`, and `sort` with a block, use every core when the work is worth it. The answers keep their order. When a block shows, writes, asks the network, or fails, ore goes on one after the other.
- A failure in a named line that only reads shows up where its answer is used.
- `@async mail send "Thank you"` does not wait for the answer. Its failure is still written down.
- Values never change, so nothing has to be locked. See [Memory](memory.md).
