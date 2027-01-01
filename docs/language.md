# The language

Everything is an object. There is one thing to do: send a message to an object and get an answer, which is an object too.

- `3 + 4` sends `+ 4` to `3`. Only `if`, `when`, and `for` are not messages.
- An object that does not understand a message says what it does understand.
- There is no inheritance. Objects that answer the same message can be used the same way.

## Names

```
price: 1200
taxed: price * 1.1
```

- A name is a label for an expression. It is given once, and keeps its value.
- A name made inside `{ }` can be used only there. One inside an operation that is never used is reported before running.
- Names are written `my_value`, and types `MyType`. Names that begin with `_` belong to ore.

## How a line is read

- A word that takes a value takes the calculation to its right, and stops before a comparison, `&&`, and `||`: `title has "a" && price > 3` asks two things.
- A word that takes a condition, such as `filter`, `any`, or `all`, takes everything up to `|` or a closing bracket.
- A word that takes no value takes nothing: in `order price * 2`, `order price` comes first.
- Two or more values go in parentheses right after the word: `sums between(1, 5)`. How many a word takes is said by the one who is asked.
- An object is known by its name, so `shop price "tea"` and `desk price` can stand side by side. What type a value has shows only later. So where two types differ, what the word takes stands in parentheses: `order price(2)`. Forgetting that is reported before running.
- What stands between `if` and its `{ }` is one question. `amount + 1 when { }` compares `amount + 1`.
- `{ }` is a `Dict` when its last line is `name: value`, or when it is empty. Otherwise it holds steps, and the last one is the answer.
- In `filter price > 1000`, `price` is the attribute of each item. If the items have none, it is the name from outside.
- A line goes on when the next one begins with `|`, `else`, or a sign and a space.

## Operations

A name, the values it takes, a `:`, and what it does:

```
double(n Number): n * 2
add(a Number, b Number) Number: a + b

double 3
add(double(1), 4)
```

- Several steps go in `{ }`. Without a value it is written `hello(): "hello"` and asked with `hello()`.
- It can be used in every file of its folder, before and after its line, and sees `db` and `files` without `@use`.
- One that belongs to a thing stands in the `{ }` of its [type](types.md#types-of-your-own) or object: `order cost`. There it comes before one from outside with the same name.

## Choosing

`if` asks one question:

```
if stock > 0 { "in stock" } else { "sold out" }
```

`when` asks several, one on each line:

```
when {
  sold -> "gone"
  price < 100 && stock > 10 -> "on sale"
  else -> "$price yen"
}
```

With one thing before it, it compares that thing:

```
amount when { >= 1000 -> "gold", >= 300 -> "silver", else -> "bronze" }
status when {
  "paid" -> "on its way"
  "new", "open" -> "waiting for the money"
  else -> "ask the shop"
}
```

- Both are values: `price: if vip { 80 } else { 100 }`. A `|` after the last `}` belongs to the whole.
- The first line that fits is the answer, and the others do not run. A value alone means equal. `>` `>=` `<` `<=` `!=` go before the value.
- When nothing fits and there is no `else`, the answer is `done`.
- A value that is written twice is reported before running. Limits are tried from the top, so the narrower one comes first.

## For each one

```
for order in orders { mail send (order name) }

orders | filter(o -> o price > 100) | map(o -> o name)
orders | filter price > 100 | map name | join ", "
[2, 3, 4] | reduce(1, (all, n) -> all * n)
```

- `for` does something for each one in order, and answers nothing. To make something new, hand the list on with `|`.
- In `n -> n * 2`, the left is the name for each one, and the right is what to do with it. Two names stand in `( )`, several steps in `{ }`.
- When each one is only asked one thing, the name can be left out: `orders | sum price`.
- `reduce` takes what to begin with. A `Dict` gives the name and the value: `map((name, price) -> ...)`.
- There is no `while`. An operation may ask itself again instead.

## Signs, words, and marks

Each one is told in one phrase. What needs more than that does not get in.

| Sign | Means | Word | Means | Mark | Means |
|---|---|---|---|---|---|
| a space | asks the thing on the left | `if` | do it when it fits | `@share` | lend |
| `:` | gives a name | `else` | when it did not work out | `@use` | borrow |
| `\|` | hands the answer on | `when` | choose the one that fits | `@policy` | check first |
| `->` | from the left, the right | `for` | do it for each one | `@log` | write it down |
| `=` | is it the same | `filter` | keep the ones that fit | `@every` | do it again and again |
| `( )` | a value that is settled first | `map` | change each one | `@async` | do not wait |
| `[ ]` | what is inside | `sum` | add them up | | |
| `{ }` | one whole | `reduce` | make one out of all | | |
| `" "` | a text | `fail` | refuse | | |
| `$` | a value inside a text | | | | |
| `@` | an instruction to ore | | | | |
| `#` | a note for people | | | | |

`<` and `>` only compare. Signs and words of other languages, such as `==`, `//`, `while`, and `where`, are answered with what ore writes in their place.
