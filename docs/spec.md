# The rules of ore

Every rule, in words. For the pictures, see the [README](../README.md).

> Status: ore runs, on a Mac with Apple silicon. What is written here and does not run yet is listed at the end, under [What does not run yet](#what-does-not-run-yet).

## ore is a shell

This is the root. Everything below exists to serve it.

- You work at a prompt. Send a message, see the answer. There is no setup and no ceremony.
- What people do in a shell, they do in ore: work with files, run things, look around, and join small steps into bigger ones.
- A pipe sends the next message to the answer. Objects flow through it, not text to be cut apart.
- A line that works can be kept, given a name, and opened as a page or an API, without being rewritten.
- It is a new shell, not a new bash. Native commands and their options stay out of sight, and old scripts do not run in it.
- Anything that makes the prompt slower or heavier does not get in.

## What it looks like

List the files over 1 MB:

```
files | filter size > 1000000
```

Give the line a name, and open it as an API:

```
big: files | filter size > 1000000
api open big
```

Ask the database the same way:

```
db orders | filter price > 1000
```

[The first two in Python, Go, Rust, Elixir, and Java](../comparison/languages/README.md)

## A beginner can write it, and it can still do more

This is the test for every feature.

- A beginner can write something useful right away.
- Doing more means sending more messages, not learning more syntax.
- What is learned on the first day stays true. Nothing has to be unlearned later.
- An idea appears only when it is needed. Isolation and failure handling work without being mentioned.
- A feature that makes the first step harder is left out, however powerful it is.
- Simple means little to remember, not few characters to type.
- One way to read each line: the writer, the reader, and the machine take the same meaning.
- Syntax that needs a lecture does not get in.

## Easy to test

If something is hard to test, the language is wrong, not the person.

- A test is a line and the answer it should give. Trying something at the prompt and testing it are the same act.
- A line that gave the right answer can be kept as a test, as it is: `keep` at the prompt writes the last line and its answer to `index.test.ore`.
- Tests come with the language. There is no framework to choose and nothing to set up.
- Anything can be replaced by a stand-in that answers the same messages. No mocking tools are needed.
- The clock, chance, files, and the network are objects too, so a test can stand in for them.
- Tests never touch the real outside world unless told to.
- Every test starts fresh, with an empty database made from the types and `tables.sql`. The order they run in does not matter.
- When something changes, the tests it affects run at once.
- A failure in real use is written down with its message, so it can be sent again and kept as a test.

A test is written in a file such as `index.test.ore`, and `ore test` runs all of them:

```
shop place "apple"
"sent apple"

shop place ""
fail "nothing to send"
```

- Lines written together are one test. An empty line begins the next one.
- The last line is the answer that is right for the line before it, written as the screen shows it, or `fail` and its message. The lines above prepare for it.
- A line that stands alone only has to work.
- An answer in the middle of a test is reported, because nothing would look at it.
- A test that reaches for the outside is stopped. `@share(network, test)` puts a stand-in there. It answers `answer(request Dict)`, with the `method`, the `address`, the `headers`, and the `content`.

### How much the tests reach

`ore test --coverage` also shows how much of the app has run:

```
7 passed, 0 failed

file             lines  branches  not run
index.ore        76%    50%       7 when, 12 else, 22-24, 27 if
shop/order.ore   100%   100%
all              81%    60%
```

- **lines** are the lines where something runs. Notes, types, and interfaces are not among them.
- **branches** are what follows `if`, `else`, and a question in `when { }`. An `else` that was left out counts as well, because a test should also see that nothing happens.
- **not run** says where to look. `22-24` are lines. `27 if` is a line that has run, but never with what its `if` holds. `7 when` is a question in `when { }` whose answer was never needed.
- The lines of `index.ore` that stand outside of an object do not run in a test, so they are not counted. A name that is given there is. `.sql` files and policies are not counted.
- Nothing is rounded up: 100% means that everything has run.

| What is typed | What happens |
|---|---|
| `ore test --coverage` | shows it. Whether the tests pass does not depend on it |
| `ore test --coverage=80` | fails when the lines or the branches of the whole app are less than 80% |
| `ore test --lcov=FILE` | shows it, and writes it to a file in the form lcov, which editors and services read |

- All of these take the folder of an app as well: `ore test myapp --coverage`. They can be written together.
- Without them, an app is not prepared for it, and loses no time.

In VS Code, the [extension](../editors/vscode/README.md) shows each test beside its lines, runs and debugs the tests, and colours the lines they have reached.

## Everything is a message

- Everything is an object: a number, a piece of text, a record, a file, a page, an API.
- There is one thing to do: send a message to an object and get an answer.
- `3 + 4` sends `+ 4` to `3`. Arithmetic is not a special case.
- Only choosing and doing something for each one have words of their own: `if`, `when`, and `for`. Making a new list is a message: `[1, 2, 3] | map(n -> n * 2)`.
- The receiver decides how to answer. The sender never reaches inside it.
- An answer is an object, so it can take the next message.
- A message the receiver does not understand is never ignored. It stops, and says what the receiver does understand.
- There is no inheritance. Objects that answer the same message can be used the same way, without a common parent.

### How a line is read

- A word that takes a value takes the calculation to its right, and stops before a comparison, `&&`, and `||`: `title has "a" && price > 3` asks two things.
- A word that takes a condition, such as `filter`, `any`, or `all`, takes everything up to `|` or a closing bracket: `filter price > 1000` asks for `price > 1000`.
- A word that takes no value takes nothing: in `order price * 2`, `order price` comes first.
- With two or more values, the values go in parentheses right after the word: `sums between(1, 5)`.
- A word takes the same number of values everywhere in an app. If two objects disagree, it is reported before running.
- What stands between `if` and its `{ }` is one question: `if stock > 0 { ... }` asks `stock > 0`. `amount + 1 when { }` compares `amount + 1`.
- `{ }` is a `Dict` when its last line is `name: value`, or when it is empty. Otherwise it holds steps to run, and the last one is the answer.
- In `filter price > 1000`, `price` is the attribute of each item. If the items have none, it is the name from outside.
- A line goes on when the next one begins with `|`, `else`, or a sign and a space.
- What follows `#` is a note for people.
- Names that begin with `_` belong to ore.

### An operation of your own

An operation is a name, the values it takes in `( )`, a `:`, and what it does:

```
double(n Number): n * 2

double(3)
add(a Number, b Number) Number: a + b
add(double(1), 4)
```

- It needs no `{ }` around it. It can be used in every file of its folder, before and after the line it is written on.
- With one value, `double 3` is the same as `double(3)`. Without any, it is written `hello(): "hello"`, and asked with `hello()`.
- What it does can be several lines in `{ }`. The last one is the answer.
- It sees what the lines around it see, such as `db` and `files`, without `@use`.
- `@log` and `@policy` can stand above it.
- From the terminal it is asked by its name: `ore myapp double 3`.
- An operation that belongs to a thing is written in the `{ }` of its [type](#types-of-your-own) or object, and is asked with the thing in front: `order cost`. There, an operation of the object comes before one from outside with the same name.
- Another folder does not see it. What others may ask goes in an object with `@share`.

### Choosing

`if` asks one question:

```
if stock > 0 { "in stock" } else { "sold out" }
```

- What to do always stands in `{ }`, one value or many steps.
- The whole is a value, so it can have a name or be handed on: `price: if vip { 80 } else { 100 }`.
- A `|` after the last `}` belongs to the whole: `if big { a } else { b } | size` is the size of the one that was chosen.
- Without `else`, and when the question is not true, the answer is `done`.
- Two questions or more are written with `when`.

`when` asks several questions, one on each line:

```
when {
  sold -> "gone"
  price = 0 -> "free"
  price < 100 && stock > 10 -> "on sale"
  else -> "$price yen"
}
```

With one thing before it, `when` compares that thing with several values, or with limits:

```
amount when { >= 1000 -> "gold", >= 300 -> "silver", else -> "bronze" }
```

```
status when {
  "paid" -> "on its way"
  "new", "open" -> "waiting for the money"
  "returned" -> {
    db orders update id {status: "closed"}
    "sent back"
  }
  else -> "ask the shop"
}
```

- The first line that fits is the answer. The others are not asked and do not run.
- A value alone means equal. `>` `>=` `<` `<=` `!=` go before the value.
- Several values for one answer are separated by commas, as in `< 0, > 100 -> "out of range"`. More than one step goes in `{ }`.
- What stands before `when` is asked once.
- `else ->` comes last. Without it, and when nothing fits, the answer is `done`, as with `if`.
- A value that is written twice is reported before running.
- Limits are tried from the top, so the narrower one comes first: `>= 1000` before `>= 300`.

### For each one

`for` does something for each one, in order:

```
for order in orders { mail send (order name) }
```

Where a list should become something else, it is handed on with `|`:

```
orders | filter(o -> o price > 100) | map(o -> o name)
[1, 2, 3] | sum
[2, 3, 4] | reduce(1, (all, n) -> all * n)
```

| Word | Does | Example | Answer |
|---|---|---|---|
| `filter` | keeps the ones that fit | `[1, 2, 3] \| filter(n -> n > 1)` | `[2, 3]` |
| `map` | changes each one | `[1, 2, 3] \| map(n -> n * 2)` | `[2, 4, 6]` |
| `sum` | adds them up | `[1, 2, 3] \| sum` | `6` |
| `reduce` | makes one out of all | `[2, 3, 4] \| reduce(1, (all, n) -> all * n)` | `24` |

- In `n -> n * 2`, the name on the left stands for each one in turn, and on the right is what to do with it. Two names stand in `( )`. Several steps stand in `{ }`.
- `reduce` takes what to begin with, here `1`. `all` is what there is so far.
- When each one only has to be asked one thing, the name can be left out: `orders | filter price > 100 | map name | join ", "`, or `orders | sum price`.
- `any`, `all`, `sort`, `largest`, `smallest`, and `group` are told in the same way what to look at: `orders | sort(o -> o price)`, or `orders | sort price`.
- A `Dict` gives the name and the value: `prices | map((name, price) -> "$name: $price")`.
- `n -> n * 2` stands in the `( )` of a message. An operation with a name of its own is written `double(n Number): n * 2`.

- `for` answers nothing, so nothing has to be thrown away.
- A name keeps its value, also inside `{ }`. `for n in numbers { sum: sum + n }` is reported before running. Write `numbers | sum`, or `numbers | reduce(0, (all, n) -> all + n)`.
- There is no `while`. An operation may ask itself again instead.

## Types

A built-in type exists only if it has operations of its own. If all it does is check a format, it is not a type.

| Type | Holds | Operations of its own |
|---|---|---|
| `String` | text | join, split, search, replace, find by a pattern |
| `Number` | any number, whole or not, of any length | calculate, round |
| `Bool` | true or false | `&&`, `\|\|`, `not` |
| `Date` | a date and time | move forward or back, find the weekday |
| `Duration` | a length of time | add to a `Date`, convert to hours or days |
| `Period` | a start and an end | tell whether it includes a date or overlaps another |
| `List` | things in order | filter, sort, group, sum |
| `Dict` | names and their values | look up, merge |
| `ID` | a UUIDv7 | make a new one, sort by creation, tell when it was made |
| `URL` | a web address | fetch, post, take apart, add headers. See [Asking another service](#asking-another-service) |
| `Money` | an amount and its currency | add within one currency, split without losing a cent |
| `Secret` | a password or a key | compare without showing it |

- A file is not a value. It lives somewhere and changes, so it is an object: read it, write it, move it, delete it.
- A format is a rule on a `String`, not a type. It is written in a policy: `mail_to: email`. See [Policies](#policies).
- A unit is a way to write a `Number`, not a type: `1 MB` is `1000000`, and `10%` is `0.1`.
- A capital letter means a type: `String`, `Money`. A small letter means a thing: `price`, `mail`, `order`.
- A type is written after the name: `price Number: 1200`. It can be left out when the value makes it clear.
- A value that does not fit its type is stopped before running. A value from outside is stopped at the door.
- `0.1 + 0.2` is exactly `0.3`. A number is kept as an exact fraction. One that never ends, such as `1 / 3`, is shown cut after ten digits.
- A whole number can be as long as it has to be: `2 ** 200` is exact to the last digit.
- See [Numbers](#numbers) for the few that cannot be exact.
- Types that exist for the machine are gone: no `char`, `byte`, `short`, `int`, `long`, `float`, or `double`.
- No arrays, sets, or tuples to choose between. No `null`, no `void`.

### One meaning each

Each sign, word, and mark is told in one phrase. What needs more than that does not get in.

| Sign | Means |
|---|---|
| a space | asks the thing on the left |
| `:` | gives a name |
| `\|` | hands the answer on |
| `->` | from the left, the right |
| `=` | is it the same |
| `( )` | a value that is settled first |
| `[ ]` | what is inside |
| `{ }` | one whole |
| `" "` | a text |
| `$` | a value inside a text |
| `@` | an instruction to ore |
| `#` | a note for people |

| Word | Means |
|---|---|
| `if` | do it when it fits |
| `else` | when it did not work out |
| `when` | choose the one that fits |
| `for` | do it for each one |
| `filter` | keep the ones that fit |
| `map` | change each one |
| `sum` | add them up |
| `reduce` | make one out of all |
| `fail` | refuse |

| Mark | Means |
|---|---|
| `@share` | lend |
| `@use` | borrow |
| `@policy` | check first |
| `@log` | write it down |
| `@every` | do it again and again |
| `@async` | do not wait |

`->` stands in `when { }` and `fail when { }`, and in the `( )` of a message, as in `map(n -> n * 2)`. `<` and `>` only compare. Signs and words of other languages, such as `==`, `//`, `while`, and `where`, are answered with what ore writes in their place.

### What a type holds

What is inside a type always stands in `[ ]` after its name. A `[ ]` with no name before it is always a value.

| Type | Holds | A value |
|---|---|---|
| `List[Number]` | numbers | `[1, 2]` |
| `Dict[String, Number]` | a number for each name | `{apple: 120, pear: 80}` |
| `Optional[Number]` | a number, or nothing | `1` |
| `List[List[Number]]` | lists of numbers | `[[1, 2], [3]]` |
| `Dict[String, List[Number]]` | many numbers for each name | `{ann: [1, 2]}` |
| `List[Optional[Number]]` | numbers, some of them missing | `[1, done, 3]` |

- On the left in `Dict[String, Number]` is the type of the keys, and on the right the type of the values. A key is always a `String`, as in JSON.
- `List` and `Dict` alone hold anything.
- A value of another type is stopped: before running when it can be seen, and otherwise when it arrives, with its place, as in `prices.pear`.
- Where a name holds many, `add_to` puts one more under it: `{ann: [1, 2]} add_to("ann", 3)` is `{ann: [1, 2, 3]}`. A name that is not there yet begins with that one. Other languages have a type of its own for this, such as `Multimap` in Google's Guava.
- In the database, a list of records has a table of its own. A `Dict` and a list of lists are one column, written as JSON.
- In a web address, a `Dict` and a list of lists are written as JSON.
- Only `List`, `Dict`, and `Optional` hold other types. A type of your own cannot.

### What may be left out

| Written | How many there are |
|---|---|
| `String` | exactly one |
| `Optional[String]` | one or none |
| `List[String]` | any number, or none: `[]` |

```
Order {
  item String
  memo Optional[String]

  shown: memo | else "no memo"
}

Order(item: "apple") shown
```

- A type by itself has to be there. If it is missing, or `null` in JSON, it is stopped at the door, so nothing inside has to look for that.
- `Optional[ ]` can be written on an attribute, on a value of an operation, and on an answer.
- What is `Optional` can be left out: `Order(item: "apple")`. In an operation, the last values can be: `find(text String, limit Optional[Number])` takes one or two.
- It cannot be used as it is. `memo | else "no memo"` says what to use when it is not there. A place that forgets this is reported before running.
- `memo empty`, `memo = "x"`, and `memo != "x"` can be asked without `else`.
- A list can be empty already, so `Optional[List[String]]` is reported. So is one `Optional` in another.
- In the database it is an empty column. In JSON it is left out.

### Numbers

- `+ - * /` and `**`, which is "to the power of". `-2 ** 2` is `-4`, and `2 ** 3 ** 2` is `2 ** 9`.
- `7 quotient 2` is `3`, and `7 remainder 2` is `1`. Both round down, so `-7 remainder 3` is `2`.
- Some answers have no exact form, such as `2 root`. They are near numbers: right to about 16 digits, and fast.
- `0.1 near` makes one on purpose. Whatever is worked out with a near number is near.
- An exact fraction whose two parts outgrow 18 digits or so becomes near by itself.
- `4 root` is exactly `2`, because it comes out even. `round` makes a near number exact again.
- `math pi` and `math e` are near numbers too.
- There is no "not a number" and no infinity. `1 / 0` and `-1 root` fail.
- `price decimals 2` is a text with that many places: `"2.50"`.
- `1 to 3` is `[1, 2, 3]`. It never goes past its end: `1 to 2.5` is `[1, 2]`.
- A place and a count are whole numbers. `"ab" repeat 1.5` and `[1, 2] at 1.5` fail.

### Text

- A value goes into a text after `$`: `"Hello $name, $(price * 2) please"`. A name follows it directly, and anything else goes in `( )`. `\$` is a plain dollar.
- Places are counted from 1, in characters, not in bytes: `"hello" cut(2, 4)` is `"ell"`.
- A pattern is a text followed by `pattern`: `"[0-9]+" pattern`. `has`, `split`, `replace`, `count_of`, and `place_of` take a pattern where they take a text.
- `matches` answers with every find, and `captures` with the parts in `( )` of each one. A part that was not needed is `""`.
- `replace` can work out what to put there: `note replace("[0-9]+" pattern, (n) { n number * 2 })`.
- Patterns are written as in Python and most other languages. `(?i)` at the start ignores case, `(?m)` lets `^` and `$` stand for each line, and `(?s)` lets `.` take the end of a line.
- `\w`, `\d`, `\s`, and `\b` know only the letters and digits of ASCII. `$` means the very end.
- A pattern never takes much longer because of how it is written. In exchange, it cannot look back (`\1`) or ahead (`(?=`).

### What the built-in types can be asked

| | |
|---|---|
| `Number` | `round` `floor` `ceiling` `absolute` `quotient` `remainder` `root` `near` `decimals` `to` `sine` `cosine` `tangent` `arctangent` `exponential` `logarithm` `character` `text` `to_json` |
| `String` | `size` `empty` `first` `last` `skip` `cut` `characters` `words` `lines` `pieces` `slices` `split` `has` `starts` `ends` `place_of` `count_of` `matches` `captures` `replace` `swap` `trim` `upper` `lower` `reverse` `repeat` `pad_left` `pad_right` `number` `code` `bytes` `date` `json` `csv` `to_json` `base64` `from_base64` `sha256` `pattern` |
| `List` | `size` `empty` `at` `first` `last` `skip` `cut` `add` `+` `put` `pieces` `slices` `map` `filter` `any` `all` `reduce` `sort` `reverse` `unique` `group` `flat` `numbered` `pair_with` `has` `find` `place_of` `count_of` `counts` `sum` `average` `largest` `smallest` `join` `bytes` `to_json` `to_csv` |
| `Dict` | `size` `empty` `keys` `values` `pairs` `has` `find` `put` `add_to` `with` `without` `map` `filter` `to_json` |

- `pieces 3` cuts into threes, one after the other. `slices 3` takes three from every place.
- Every one of these looks at what it is given before it does anything: `"ab" replace(1, "x")` fails with "a String is needed here, not a Number".
- A date is between 0001-01-01 and 9999-12-31. Going past either end fails.
- `counts` tells how often each one is there: `text words | counts`.
- `numbered` gives each one its `place`: `lines numbered | map(l -> "$(l place): $(l item)")`.
- `swap("abc", "xyz")` changes each `a` to `x`, each `b` to `y`, and each `c` to `z`.
- `screen` shows a line with `show`, adds to the same line with `add`, asks a person with `ask`, and takes what comes in with `read` and `lines`. Inside an object it has to be asked for with `@use(screen)`.

### Types of your own

A type has attributes and operations:

```
Order {
  name String
  price Number
  items

  taxed: price * 1.1
  discount(rate Number): price * (1 - rate)
}

apple: Order(name: "apple", price: 1200, items: [])
apple taxed
apple discount 10%
```

- A line without `:` is an attribute. A line with `:` is an operation, written the same way as in any object.
- `Order { }` makes the type. `Order( )` makes one of them.
- Attributes do not change. An operation that needs a different value answers with a new one.
- `items` needs no type, because the name says it: a list of `Item`. See [Conventions instead of settings](#conventions-instead-of-settings).

### Policies

The type says what a value is. A policy says which values are allowed. Policies are written once, in `policies { }`, and `policies.ore` is the file for them:

```
policies {
  name: not empty, max 50
  short: not empty, max 10
  amount: 1 to 100
}
```

| Rule | Allows | Can be asked of |
|---|---|---|
| `not empty` | anything but nothing. Only spaces count as nothing | `String`, a list |
| `min 1`, `max 50` | no less, no more | `Number`, `Date`, `Duration`, `Money`, and the size of a `String` or a list |
| `1 to 100` | both ends and what is between them | the same |
| `like "[A-Z]+"` | a text that fits the pattern from start to end | `String` |
| `email` | a mail address | `String` |
| `short` | what the policy of that name allows | whatever its rules can be asked of |

Nothing has to be written to follow a policy. The name decides:

```
Order {
  name String
  amount Number
  shop_name String
}
```

1. A value follows the policy of its own name: `name` follows `name`.
2. Without one, the end of the name decides, from each `_` on: `shop_name` follows `name`. If there is a policy `shop_name`, that one comes first.
3. What is written in `@policy` comes before both, and is the only thing that holds for that value.
4. A policy reaches its own folder and every folder in it. When two folders have a policy of the same name, the nearer one holds.

This goes for the attributes of a type, the values of an operation, and the names in `settings { }`.

`@policy { }` above a type or an operation chooses another policy for one value, or gives it rules of its own:

```
@policy {
  name: short
  amount: min 1, max 5
}
Order {
  name String
  amount Number
}

shop {
  @policy { name: not empty, max 20 }
  find_by(name String): db orders | filter(o -> o name = name)
}
```

- The rules of a type are asked whenever one is made: by `Order( )`, by `with`, from the outside, and by `db orders add` and `update`. What is already in the database is not asked again when it is read.
- The rules of an operation are asked before it starts. When a value is a type of your own, as in `place(order)`, the rules of `Order` are asked.
- What is `Optional` and not there breaks no rule.
- A rule that does not suit the type is reported before running, with the name of the policy it comes from. A `Bool`, an `ID`, or a type of your own follows no policy by its name, because no rule can be asked of it.
- One policy can speak of another, as in `short: name, max 10`. One that speaks of itself is reported. Inside a policy named `email`, the word `email` is the rule of ore.
- `@policy` can stand together with other marks, such as `@log`, in any order.

What depends on several values goes in `fail when { }`, inside `@policy`, with what to say:

```
@policy {
  people: 1 to 10
  fail when {
    end <= start -> "the end must be after $start"
    pay = "card" && card empty -> "a card number is needed"
    people -> "from 1 to 10 people, not $people"
  }
}
Booking {
  start Date
  end Date
  people Number
  pay String
  card Optional[String]
}
```

- Every case that is true is a mistake. A name alone, such as `people`, changes what is said when a rule of that name is broken.
- A case is tried only when the values it speaks of are fine by themselves.
- `@policy` looks only at the values. What needs the database is asked in the operation: `if db members any(m) { m name = name } { fail "that name is taken" }`.

When several types need the same, it becomes a policy with `{ }`. It is chosen by its name, in `( )`:

```
policies {
  period: {
    start: min 2026-01-01
    fail when {
      finish <= start -> "the end must be after the start"
    }
  }
}

@policy(period)
Booking {
  start Date
  finish Date
}
```

- Such a policy is never followed by name alone. It is always chosen.
- Several can be chosen: `@policy(period, payment)`. `@policy { }` can stand beside it, and what is written there for a value comes first.
- A type without one of the names that the policy looks at is reported before running.
- What only one place needs to decide, such as whether a member may still cancel, is an ordinary operation and not a policy.

All mistakes are told together. An API answers with 400, and says which value each one is about:

```
{"error": "item must not be empty, amount must be from 1 to 100",
 "errors": [
   {"fields": ["order.item"], "message": "item must not be empty"},
   {"fields": ["order.amount"], "message": "amount must be from 1 to 100"}]}
```

What ore says is written in one place, `src/messages.ore`. An app says it in its own way with `messages { }`, in its own folder:

```
messages {
  empty: "please write $name"
  between: "$name: $min to $max"
}
```

- Only what is written there changes. The rest stays as it is.
- The messages are `missing`, `type`, `unknown`, `empty`, `min`, `max`, `between`, `min_size`, `max_size`, `between_size`, `like`, and `email`.
- They can use `$name`, `$min`, `$max`, `$value`, `$type`, and `$unit`, which is `characters` or `items`.

### Interfaces

A type whose operations have no body is an interface. There is no word for it, and none for fitting it:

```
Payment {
  pay(amount Number) Bool
}

card {
  pay(amount Number): ...
}

shop {
  place(order, method Payment): method pay (order price)
}
```

- `card` answers `pay`, so it can be given wherever a `Payment` is asked for.
- The type after the parentheses is the type of the answer.
- An operation that takes no value keeps its parentheses here, so that it is not read as an attribute: `size() Number`.
- An operation that is missing, or whose types differ, is reported before running.

## Folders are the boundary

Where a file is decides what it belongs to. There is no `package` line and no `import`.

```
myapp/
  index.ore      api open shop
  shop/
    index.ore    the interface Shop, and shop
    order.ore
    sales.sql
  mail/
    index.ore    the interface Mail, and smtpmail
```

Inside a folder, everything can be used by name. From outside, nothing in it can be seen, except through an interface.

### index.ore is the entrance

What a folder shows to the outside is written in its `index.ore`. This is `shop/index.ore`:

```
Shop {
  place(order) String
}

@share
shop {
  @use(mail)
  place(order): mail send (order name)
}
```

- `@share` and the interfaces go in `index.ore`. Anywhere else, `@share` is reported before running.
- The other files hold what stays inside, each named after what is in it, such as `order.ore`. Lines that run are written only in the `index.ore` of the app.
- `ore myapp` runs `myapp/index.ore`, and keeps running while an API or a batch is open. `ore list.ore` runs one file, and `ore` alone opens the prompt.
- The answer of a line without a name is shown.
- `ore myapp sales close 2026-12-31` sends one message from the terminal: `close` to `sales`, with that value. See [Values from the terminal](#values-from-the-terminal).
- An app of one file is a folder with only an `index.ore`.

### What can be seen

- `@share(mail)` needs the interface `Mail`. Without it, nothing starts.
- Outside, only what `Mail` lists can be used. Whatever else `smtpmail` can do stays hidden.
- `api open` follows the same rule: `api open shop` needs `Shop`, and opens only what it lists. A single named line has nothing to hide, so it needs none.
- A type that appears in an interface shows its attributes outside, and nothing more. The type itself can stay in its own file.
- A table belongs to the folder that holds its type. No other folder can ever change it.
- `@share(orders)` on the type `Order`, written in `index.ore`, lets other folders read the table `orders` in their SQL. The attributes of `Order` are its interface.
- If two folders share the same name, it is reported before running. `@use(backup mail)` takes the one in the folder `backup`.
- ore can write the first draft of an interface from an object that already works.
- A folder made by someone else can be copied in. It is then yours, under the same rules. ore never fetches one.
- An app in one folder needs an interface only to open an object with `api open`, or to use `@share`.

## Every object lives alone

- Objects share nothing. The only way to affect another object is to send it a message.
- An object holds nothing that changes, so it can answer many messages at once.
- Many objects work at once. One that is slow does not hold up the others.
- A message is sent the same way whether the receiver is in the same program or on another machine.

## Asynchronous by default

Named answers that only read are worked out at the same time. ore waits only where an answer is used:

```
user User: "https://example.com/user" fetch
orders List[Order]: "https://example.com/orders" fetch
page show [user, orders]
```

`@async` sends a message and moves on without waiting for the answer:

```
@async mail send "Thank you"
```

- What comes from outside has its type written, and is checked on arrival.
- There is no `await`, and no split between functions that wait and functions that do not.
- Lines without a name run from top to bottom, each one finished before the next.
- A line that changes something runs in the order it is written, even with a name, and the lines after it wait. ore knows which lines those are, so there is nothing to mark.
- Waiting never blocks other objects.
- `map` uses every core of the processor when the work is long enough to be worth it: `pages | map(p -> p count_of "ore")`. The answers keep their order. `sum`, `largest`, `smallest`, and `sort` with a block do the same.
- There is nothing to mark for that. When a block shows a line, writes, asks the network, or fails, ore goes back to one after the other from there, so what others can see happens in the order it is written.
- An object is not an OS process or an OS thread. ore runs many of them on a few threads, as Go does with goroutines and Java with virtual threads.
- A failure in a named line that only reads shows up where its answer is used. A failure in a line that changes something shows up right there.
- A failure behind `@async` is never lost. It is reported and written down.

## Dependencies are given, not fetched

Dependency injection is how the language works, not a library on top of it.

`@share` puts an object into the container, under the name in the parentheses. The interface says what it can be asked:

```
Mail {
  send(text String) String
}

@share(mail)
smtpmail {
  send(text String): ...
}
```

`@use` takes that name out of the container:

```
shop {
  @use(mail)
  place(item String): mail send item
}
```

A stand-in marked `test` takes the same name during tests. `shop` does not change:

```
@share(mail, test)
fakemail {
  send(text String): "sent " + text
}
```

- `@` marks an instruction to ore. Everything without it is a message.
- An object says by name what it needs from outside its folder, and also `db`, `files`, and the network. It never creates them or goes looking for them.
- There is one container, and only what is marked `@share` is in it. Nothing is found by guessing.
- Without a name in the parentheses, the object goes in under its own name.
- ore does the handing over. There are no configuration files and no wiring code.
- The container can be asked what is in it, and which file each thing came from.
- What an object can touch is visible in one place, before reading the rest of it.
- Swapping one for another takes one line: a real mailer in use, a stand-in in a test.
- Whatever answers what the interface lists fits. It does not have to say so.
- ore brings the interfaces of its own objects, such as `log` and `db`.
- `db` is in the container from the start, and `@use(db)` takes it out. In a test the same name gives an empty database, made anew for each test.
- If a name is not in the container, if two objects claim the same name, or if two wait for each other, it is reported before running.
- A line typed at the prompt needs none of this. It appears when an object is made.

## Wrong programs do not start

- Mistakes that can be found before running are found before running, all of them at once.
- There is no null. "Nothing there" is a failure like any other.
- A failure that can be expected is part of the answer. A failure nobody expected stops the object.
- Only the database and files can change. Everything else stays as it was made.
- Safe is the default. Anything unsafe has to be written out, where a reader can see it.

## Failures are answers

Whatever can fail answers with either a value or a failure. This is Either, built in, without having to write or know the word.

`else` handles a failure:

```
db orders find id | else(e) { "not found" }
```

`fail` makes one:

```
if stock > 0 { db orders add order } else { fail "sold out" }
```

- When it goes well, the value is used as it is. There is nothing to unwrap.
- Without `else`, the failure goes to the sender by itself. No symbol marks it.
- Inside `db transaction { }`, a failure puts back what was changed in the database. See [All or nothing](#all-or-nothing).
- It never disappears. A failure that nobody handles is shown at the prompt, or returned by the API.
- ore knows before running which operations can fail, and can be asked.

### Where it failed

A failure that nobody handles is shown with the line where it began, and then with the line that asked for that, up to the first one:

```
"5oo" is not a number
  index.ore line 3: price(written String): written number
  index.ore line 4: cost(count Number, written String): count * price(written)
  index.ore line 7: shop cost(3, "5oo")
```

- It is the same in the terminal, at the prompt, in `ore test`, and for `@async` and `@every`. A `.sql` file is shown with its line too.
- An API never tells its caller. For a failure that nobody expected, the one answered with 500, the lines are written to the log.
- A failure that `else` handles shows nothing.
- Keeping track of this costs no time while nothing fails.
- An operation that asks itself as the last thing it does is shown once, however often it went round. The same is true of operations that ask each other in a circle.

### Stopping at a line

A breakpoint is set from outside. Nothing is written in the code for it.

**In an editor**, click to the left of a line and start the app. In VS Code this needs the extension in [editors/vscode](../editors/vscode/README.md), and F5 starts:

- the app that the open file belongs to, or the file alone when it belongs to none
- the tests, when a `.test.ore` file is open

The editor shows every name with its value, and who asked. The values of the ones who asked can be seen as well. Its buttons go to the next line, into what a line asks, out of it, and on. A breakpoint can have a condition, such as `count > 100`. What is typed in its console is worked out on the spot.

It also stops by itself when something fails and nobody takes the failure, at the line where it began, with the values that were there. An API stops for what it would answer with 500, and not for a 404. In the list of breakpoints this can be turned off, and it can be turned on for the failures that an `else` takes.

Other editors that know the Debug Adapter Protocol start `ore debug --dap` in the folder of the project, and ask it to launch `{"program": "myapp"}`. `args` is a list with one message, as in `["shop", "cost", "3", "500"]`. `test`, `stopOnEntry`, and `noDebug` are true or false.

**In a terminal**, `ore debug` goes in front of what would be typed anyway:

```
ore debug myapp
ore debug myapp shop cost 3 500
ore debug test
```

Before anything runs, it asks where to stop:

```
> break 3
stops at index.ore line 3: sum: price * count
> continue

index.ore line 3: sum: price * count
  count: 3
  price: 500
  asked by
    index.ore line 9: shop cost(3, 500)
> price * count
1500
> step

index.ore line 4: sum - discount(sum)
  count: 3
  price: 500
  sum: 1500
  asked by
    index.ore line 9: shop cost(3, 500)
> continue
1350
```

It shows the line before it runs. The words are the ones of other debuggers, and the first letter is enough:

| What is typed | What happens |
|---|---|
| `break 3` | stops at line 3 of `index.ore`, or of the one file that runs |
| `break shop/order.ore:12` | stops at a line of another file |
| `break 3, count > 100` | stops there only when this is true |
| `break` | shows all of them |
| `clear 3` | takes it away. `clear` takes all of them away |
| `next` | goes to the next line. At the beginning, to the first one |
| `step` | the same, but also inside an operation or a block that this line asks |
| `return` | goes on until this operation has answered |
| `continue` | goes on, up to the next place to stop |
| `quit` | ends the app |
| only Enter | does the last of `next`, `step`, `return`, and `continue` again |
| `print n`, or anything else | is worked out with the names that are there, and shown. `print` is needed for a name like `n`, which means `next` here |

Both ways:

- Places can be added and taken away at any time in an editor, and whenever it has stopped in a terminal.
- A line where nothing runs, such as a note, stands for the next one where something does.
- When something fails and nobody takes the failure, the app stops at the line where it began. Nothing can go on from there, so what is typed next ends what was asked, and the failure is told as always.
- A line that asks the same block many times is stopped at once. `step` goes through the block.
- Without `ore debug`, an app is not prepared for stopping, and loses no time.
- When the editor is closed, the app ends. Ctrl-D in a terminal goes on to the end, without stopping any more.
- Values cannot be changed there, because values never change. What is asked can still change the database.
- While one request waits, an API goes on answering the others. Inside `db transaction { }`, others wait before they can change the database.
- A `Secret` is shown as `***`, and a long value only with its beginning.
- In an editor, `screen ask` takes what is typed in the console, and `screen read` is empty.

## The hard parts of Rust, made easy

ore aims for the safety of Rust and takes the work out of it.

- Values never change. Changing something makes a new value, and the old one stays as it was.
- So ownership of values is not a question. Anyone can hold a value, because no one can alter it.
- What has to change lives in the database or a file, and changes only by a message sent there.
- Borrowing and lifetimes are never written. There is nothing to protect.
- Sharing needs no locks. A value cannot change, so any number of objects can read it.
- Waiting needs no special marks. Code that waits reads the same as code that does not.
- Passing a failure on to the sender takes nothing at all. It happens unless the failure is handled.
- The price is speed. In ten standard programs ore is faster than Python, and well behind Rust. See [the measurements](../comparison/speed/README.md).

## Let it fail

- When something goes wrong, the object stops instead of carrying on.
- A failure stays inside the object that failed. The rest keeps running.
- Another object watches it, and starts it again. Nothing is lost, because what matters is in the database or a file.
- Code describes what should happen. It is not buried under defensive checks.
- A failure is always reported. Restarting is not hiding.

## The outside world sends messages too

- A line typed in the terminal, a button pressed on a page, an HTTP request, and a call from an AI are the same message, arriving through different doors.
- An API is an object that is open to the outside. It is not a separate layer to write.

## What an app needs is already there

| Need | In ore |
|---|---|
| API | open an object to the outside |
| Pages | show an object on a screen |
| Storage | send a message to `db` |
| Input checking | types and policies, checked at the door |
| Batches | run a line at set times |
| Login | know who sent a message |
| Mail | send one, or put a stand-in in its place |
| Settings and secrets | given from outside, never written in the code. See [Settings](#settings) |
| CSV | read what a spreadsheet saved, and write what it can open. See [CSV](#csv) |
| Logs | mark what to watch with `@log` |

A batch is an ordinary line with a time in front of it:

```
old: files | filter age > 30 days
@every(1 day) old delete
```

- The line can be tried by hand first. Nothing changes when it becomes a batch.
- A batch does not start again while the last run is still going.
- A batch that fails is reported, and it knows which items were already done.
- These parts follow the same rules as everything else: they are objects, they take messages, and a test can replace them.
- What only some apps need stays out, is written in ore, and is added with `@share`.

### Values from the terminal

There is no `main`, and no list of arguments to take apart. What follows the folder is a message:

```
sales {
  @use(db)
  close(day Date): db orders | filter(o -> o day = day) | sum amount
}
```

```
ore myapp sales close 2026-12-31
```

- Each value is turned into the type the operation asks for, and its rules are asked. One that does not fit, one too many, or one too few is told, and nothing runs.
- The values are separated by spaces. One with a space in it goes in quotes, and a list is written `1,2,3`.
- A length of time, a `Dict`, and a type of your own are written as they are in ore, in quotes: `"30 days"`, `'{name: "apple", price: 120}'`. JSON can be read too.
- Only values can be written there. Nothing in them is run.
- The lines of `index.ore` do not run, so a batch does not open an API on its way.
- Any object in the folder of the app can be asked. One in another folder can be asked if it is shared, and only for what its interface lists.
- The answer is shown. A failure is written to the error output and ends with 1, so `cron` and the shell can tell.

`@every(1 day)` counts from when the app was started. For a set time of day, let `cron` send the message. This one runs at 2:00 every night:

```
0 2 * * * cd /path/to/myapp && /path/to/ore . cleaner clean "30 days"
```

- `cron` starts in your home folder, and `files` means the folder you are in. So `cd` comes first.
- `cron` does not wait for the last run to end, as `@every` does.

### Settings

What differs from one machine to the next is named in `settings { }`, with its type:

```
@policy {
  port: 1 to 65535
}
settings {
  api_key Secret
  port Number: 8000
  mail_from Optional[String]
}
```

```
settings port
settings mail_from | else "nobody"
```

The values come from the environment, or from a file named `.env` in the folder of the app. Outside, the names are written in capital letters:

```
# .env
API_KEY=abc123
PORT=9000
```

- What follows `:` is used when nothing is given. A name without it has to be given, unless it is `Optional`.
- Each value is turned into its type and held against its policy when the app starts. Everything that is missing or wrong is told at once, and nothing runs.
- The environment comes before `.env`. A value with nothing in it counts as not given.
- A list is written `a,b,c`, and a length of time as in ore: `30 seconds`.
- In `.env`, `#` begins a note, and a value with a `#` or with spaces around it goes in quotes. `\n`, `\t`, `\"`, `\\`, and `\$` are known inside `" "`, and nothing is inside `' '`. A line that cannot be read is told with its number, and never with what is in it.
- `settings { }` belongs to its folder. Each folder names what it needs itself.
- `ore test` reads `.env.test` in the place of `.env`, so the keys in `.env` stay out of the tests. The environment still comes first. What is missing there stops only the test that asks for it.
- Keep `.env` out of git. What is only for tests can go in.
- Without `settings { }`, `settings find "HOME"` answers with one text, and `settings secret "API_KEY"` with a `Secret`. Inside an object, both have to be asked for with `@use(settings)`.

### Asking another service

A web address is asked with `fetch`, and something is sent to it with `post`. What the service wants to know besides, such as a key, goes into `with { }`:

```
"https://example.com/user" fetch
"https://example.com/orders" post {name: "apple"}

"https://example.com/user" with {x_api_key: settings api_key} | fetch
```

An address can keep its headers and be used many times:

```
orders: "https://example.com/orders" with {authorization: ["Bearer", settings api_key]}
orders fetch
orders post {name: "apple"}
```

- The names are those of the service, with `_` for `-`: `x_api_key` is sent as `x-api-key`.
- A value is a text, a number, `true` or `false`, a `Secret`, or a list of them. The parts of a list are sent with a space between them. A header with nothing in it is not sent.
- A `Secret` is sent as it is, and shown nowhere. Inside a text it is only `***`, so ore stops a header such as `"Bearer $key"` and says to write a list.
- What is sent goes as JSON. With another `content_type`, a text goes as it is.
- When the service sends the request on to another place, the headers stay behind, except `accept` and `content_type`. A key reaches only the place it was written for.
- An answer in JSON comes back as values, and any other as a text. An answer that is not a success is a failure.

### CSV

A text in CSV becomes rows with `csv`. The first line holds the names:

```
Sale {
  name String
  unit_price Number
  sold_on Optional[Date]
}

sales List[Sale]: files find "sales.csv" | read | csv
sales | sum unit_price
```

`to_csv` writes a list, or a table of the database:

```
files write("orders.csv", db orders to_csv)
```

- Every cell is a text. Where a type is written, it becomes that type, and its policies are asked. Without a type it stays a text.
- What is wrong is told with its line in the file: `line 3: unit_price should be a Number, not "z"`.
- Names are written as ore writes them: `Unit Price` and `unitPrice` are both `unit_price`. A name that is not in ASCII stays as it is, and is asked for with `find`.
- A column that the type does not know is left out. A column that is missing is told, unless it is `Optional`.
- An empty cell is a text with nothing in it for a `String`, and not there for everything else.
- Cells may hold commas, quotes, and line ends, as spreadsheets write them. Every row has as many cells as the first line. An empty line is passed over.
- The file has to be in UTF-8. Any other is stopped, so that it does not come out as nonsense.
- A list or a Dict inside a cell is written as JSON.

### Nothing else is needed

An app is ore and its own files. This is a rule, not a convenience: whoever runs an app should be able to know, and control, everything in it.

- Nothing is downloaded to build an app or to run it. There is no package manager.
- Libraries from other languages cannot be used.
- ore itself uses two parts it did not write: SQLite for the database, and curl for asking other servers. Both come with macOS, so a hole in them is closed by updating macOS. Everything else is written in ore.
- A new part goes into ore only when most apps need it.

## Logs with one mark

`@log` writes down every message that arrives:

```
shop {
  @use(mail)

  @log
  place(item String): mail send item
}
```

`shop place "apple"` leaves this line:

```
2026-12-31 10:15:02  shop place "apple": "sent apple"  12ms
```

- It records the time, the message, the answer, and how long it took. Nobody has to write the text.
- On one operation, it covers that operation. Above an object, it covers all of them.
- A failure is always written down, with or without `@log`. `@log(item)` limits what is written there too.
- There are no levels such as INFO or DEBUG. Mark what you want to see.
- `@log(item)` writes only `item`, for messages that carry something private. A `Secret` is always shown as `***`.
- `log note "text"` writes a line of your own.
- Logs go to the screen. An object marked `@share(log)` can send them to a file or a service instead. It answers `note(line String)`.

## SQL when it is needed

`db` is the database, and `db orders` is the table `orders` in it. It is asked the same way as files. ore turns the line into SQL, and the database does the work:

```
db orders | filter price > 1000 | sort price
db orders add order
db orders update id {status: "paid"}
```

What comes back is a value, so it does not change. An update answers with the new record, and the one already in hand stays as it was.

Inside an object, `db` has to be asked for with `@use(db)`.

### Tables

A table is made from its type, so what is kept is written only once. `db tables` makes the tables of the whole app:

```
Order {
  name String
  price Number
  memo Optional[String]
  member
  items
}

db tables
db orders add order
```

- A type gets a table when the app asks for it, as in `db orders` or in a `.sql` file, or when a record in such a table holds it. A type that is never kept gets none.
- Each attribute is a column. Whatever is not `Optional` cannot be empty in the database either.
- `id`, `created`, and `updated` are always there, and ore fills them in. With `id Number` in the type, the records are counted: 1, 2, 3.
- `member` is the column `member_id`. `items` have a table of their own, with the column `order_id`.
- A new attribute becomes a new column, and one that turns `Optional` may be empty from then on. Nothing that is kept is lost. An older macOS, whose SQLite cannot loosen a column, reports the second one instead.
- A new attribute that is not `Optional` is reported before running when there are records already, because they have nothing for it.
- ore never drops a column or changes what it keeps. When the type and the column do not fit, it is reported before running, and `db run` changes it by hand.
- Rules stay in the policies and are asked before anything is saved. The database does not know them.
- Two types that would be kept in the same table are reported before running.

What a type cannot say, such as an index, goes in `tables.sql`, and `db tables` runs it after the rest:

```sql
create index if not exists orders_by_price on orders (price);
```

A table that is written there with `create table` is made by that line alone. ore adds nothing to it.

### All or nothing

Changes that belong together go inside `db transaction { }`. They are kept as a whole, or not at all:

```
shop {
  @use(db)
  place(id Number): db transaction {
    stock: db stocks find id
    db stocks update id {count: stock count - 1}
    db orders add {name: stock name}
    if stock count > 0 { "sold" } else { fail "sold out" }
  }
}
```

- When the last line is reached, everything is kept. When something fails on the way, everything inside is put back, and the failure goes on. There is no commit and no rollback to write.
- The last line is the answer, so `order: db transaction { ... }` works too.
- What the objects it calls change belongs to it. A `db transaction { }` inside another one is a part of the outer one.
- One change alone needs nothing around it. It is kept at once, and stays when a later line fails.
- An operation or a line that changes the database more than once with nothing around it is reported before running. Changes in different branches of `if` or `when` count as one, and a change inside `for` or `map` counts as many.

A failure that is caught puts back only what was changed on its way:

```
place(name String): db transaction {
  db orders add {name: name}
  parts take 1 | else(e) { "no part" }
}
```

If `parts take 1` fails, what it changed is put back, and the order stays. Without `else`, both are put back.

- Transactions wait for each other, so the last item in stock is sold once. What a change depends on is read inside the same `{ }`.
- Something slow, such as `fetch`, is better written before `db transaction`, because other changes wait until it ends.
- What cannot be undone, such as mail, goes out after the end. When everything is put back, it does not go out.
- So its answer cannot be used inside. Trying to use it that way is reported before running.
- Only the database is put back. A file that was written inside stays as it was written.
- When the disk is full, SQLite puts back the whole transaction by itself. Catching that failure with `else` does not go on with the rest: all of it fails.

### Reading while others change

Reading waits for nobody. Until a transaction ends, everyone else sees the database as it was before.

An operation that only reads sees one moment, from its first look at the database until its end. Reading the same thing twice gives the same answer, whatever others change in between. After `clock wait`, it looks anew, so an operation can wait for something to change.

### Writing SQL

For anything harder, write SQL in a `.sql` file. Saved as `sales.sql`, it becomes a message to the database:

```sql
select name, sum(price) as total
from orders
where created >= /* start */
  and shop in /* shops */
  /* if area given { */ and area = /* area */ /* } */
group by name
```

```
db sales {start: 2026-12-01, shops: ["tokyo", "osaka"]} | sort total
```

What the caller can do, the caller does. Sorting, shaping values, and filtering the answer stay outside. Only three things go in the SQL:

1. **A value.** `/* start */` is replaced by what the caller gives. A `List` works with `in /* shops */`.
2. **A condition that may be left out.** The SQL between `{` and `}` is used only when the test in the comment is true.
3. **Conditions joined by `and` or `or`.** The caller can choose which:

```sql
select name, price
from orders
where ( /* words | map(w -> { */ name like /* w */ /* }) | join match */ )
```

```
db search {words: ["%red%", "%apple%"], match: "or"}
```

- Everything ore adds is in `/* */`, and what is inside is ordinary ore. Notes for people go after `--`, as SQL has it.
- A sample may follow a value: `/* start */ '2026-01-01'`. ore ignores it. With samples written in, a database tool can run the file as it is (2-way SQL). Without them, only ore can.
- A sample is one value as SQL writes it: a text, a number such as `-1.5` or `1e3`, `null`, `true`, `false`, or `current_date`. After `in` it is a list: `in /* shops */ ('tokyo', 'osaka')`.
- What is in a comment can be worked out first: `name like /* "%$word%" */ '%tea%'`.
- `area given` asks whether there is a value. What is `Optional` can be handed on as it is, and counts as not given when it is not there: `db sales {start: day, area: area}`. In an `insert` or an `update` it becomes an empty column.
- `map(w -> {` is closed with `})`, and `if area given {` with `}`. They can stand inside each other. There is no `else` in SQL: write a second condition with `if not area given {`.
- A file holds one statement. A second one, and the marks `?` and `:name` of other tools, are reported before running.
- `match` can only be `"and"` or `"or"`. Values are always sent apart from the SQL text, so input can never become SQL.
- An empty list stops with a message, instead of leaving broken SQL.
- Conditions can be left out only in `select`, so a forgotten value can never widen an `update` or a `delete`.
- Names of tables and columns are checked against the database before running. A table that is not there yet, but that `db tables` will make, is left for it.
- The SQL behind any line can be shown before it is sent.
- A table and a `.sql` file with the same name are reported before running.
- Numbers stay exact in the database too. ore stores and totals them itself, because SQLite alone does not. A whole number of more than about 18 digits cannot be kept there, and is told.
- The database is SQLite. It is the file `data.db` in the folder of the app. While the app runs, `data.db-wal` and `data.db-shm` stand beside it. An app that is stopped from outside, as with Ctrl-C, leaves them there, and the next run goes on with them.
- `db run "..."` runs SQL as it is written. Several statements with `;` between them are kept as a whole. `begin`, `commit`, and `rollback` are not taken: `db transaction { }` does that.
- `db tables` makes the tables. See [Tables](#tables).

## Conventions instead of settings

A name decides what would otherwise be written down. If there is a type `Order`, then `order` is one of them and `orders` is a list of them.

| What is written | What it means |
|---|---|
| `db orders` | the table `orders`, holding `Order` |
| `db orders find id` | one `Order` |
| `db orders \| filter price > 1000` | a list of `Order` |
| `items` as an attribute | a list of `Item` |
| `date`, `number`, `text`, `url` | a `Date`, a `Number`, a `String`, a `URL`: the same rule for the types of ore |
| `numbers`, `dates` | a list of `Number`, a list of `Date` |
| `name`, and `shop_name` | follow the policy `name`. See [Policies](#policies) |
| `place(order)` | takes one `Order` |
| `sales.sql` | answers with a list of `Sale`, if there is such a type |
| `member` as an attribute of `Order` | the column `member_id`, joined to the table `members` |
| columns `id`, `created`, `updated` | filled in by ore |
| `api open shop` | `place` is at `/shop/place`: `GET` if it only reads, `POST` if it changes something |
| `index.test.ore`, `order.test.ore` | the tests of `index.ore` and `order.ore`, found and run by themselves |

An API answers a failure with the matching status:

| Failure | Status |
|---|---|
| input that does not fit, a name given twice in the address, a request that is not clear, text that is not UTF-8 | 400 |
| not found | 404 |
| `fail` | 422 |
| not expected | 500 |
| a request without the size of its content | 411 |
| content over 10 MB | 413 |
| a head over 64 KB | 431 |

- A type is written only when the name does not say it, as in `price Number`, or says something else, as in `buyer Member` and `winners List[Member]`. `List[Member]` is a list of `Member`.
- A name that decides nothing and has no type is reported before running.
- Common irregular plurals such as `people` are known. For others, write the type.
- An attribute with no matching column gets one from `db tables`, or is reported before running. A column with no matching attribute is ignored.
- A name given to an answer is free. In `big: db orders | filter price > 1000`, the type comes from `db orders`, not from `big`.
- Moving or renaming a folder changes its URL.
- An API listens on port 8000 of this machine only. `PORT` and `HOST`, given from outside or named in `settings { }`, change that.
- What is not expected is answered with "something went wrong", and the reason goes only to the log.
- Anything can be asked what it is tied to: its table, its URL, and its tests.
- What could lose data or open a door is never a convention. `db tables` has to be written, and only adds. Only `api open` opens an object, and `@share` and `@use` are always written.

### How ore is written

There is one way to lay out a file and one way to write names. Both belong to ore, and nothing about them can be set, so every app looks the same and nobody has to talk about it.

`ore tidy` lays out every file of an app, or one file:

```
ore tidy
ore tidy shop/index.ore
```

- Two spaces for each line that is still open, one space around signs and after commas, two before a note.
- A `{ }` that takes several lines has its `{` at the end of a line and its `}` at the beginning of one.
- A line longer than 100 characters is cut: before `|`, inside `{ }`, before `||` and `&&`, or after commas. A long text stays in one piece.
- Never two empty lines in a row, and one around whatever takes several lines at the top of a file.
- Above one thing, `@share` comes first, then `@log`, then `@policy`.
- What a file means never changes. ore reads the new text before it writes it, and leaves the file as it is when the two do not say the same.
- When one file cannot be read, the mistake is told and no file is changed.

What a layout cannot put right is told as a note when the app starts:

```
note: index.ore line 3: write my_value, not myValue
```

- Names are written in small letters with `_`, as in `my_value`. Types begin with a capital letter and have no `_`, as in `MyType`.
- `if` and `else` ask one question. Where another one follows `else`, `when { }` is written, with one question on each line.
- An operation has up to 30 lines. A longer one is parted by giving a part of it a name.
- The app runs all the same. `ore test` does not pass until the notes are gone.
- What is typed at the prompt gets no notes.

## AI is one of the objects

- An AI is an object. Asking it something is sending a message, like any other.
- The sender states the shape of the answer it wants. An answer that does not fit is refused, not passed along.
- Every object can say which messages it understands. An AI can use any ore program without extra glue.
- An AI can write ore. The whole language fits on one page, there is one way to say each thing, and every error says how to fix it.

## Nothing is allowed by default

- An object can only send messages inside its folder, to what it asked for with `@use`, and to what it was handed.
- A message can be rehearsed first, to see what it would change.
- This holds for people, programs, and AI alike.
- A message that cannot be undone can be made to wait for a person's approval.

## The platform can be changed

ore is one executable file. It needs no JVM, no Node.js, and nothing else installed. It is written in ore, and turns itself and every program into machine code.

Running on other platforms is for later. For now it runs on a Mac with Apple silicon.

- ore is defined by how it behaves, not by what it runs on.
- The same program can run on another platform, such as Go, without being changed.
- A platform has to supply only a few things: lightweight threads, time, files, and the network.
- Nothing from the platform shows through in the language.
- One set of tests decides whether a platform runs ore correctly.

## Names

- A name is a label for an expression, not a box to put things in.
- A name is given once. Giving it again in the same place is a mistake, found before running.
- A name made inside `{ }` can be used only there.
- A name inside an operation that is never used is reported before running.

## What does not run yet

These are written above as ore should be. Today they are missing:

- Pages, login, mail that is really sent, and the AI object. Mail can be given as an object of your own. How a page is meant to be is in [a sample of a screen](screens/README.md).
- Asking ore questions: what a thing is tied to, what is in the container, which operations can fail, and which parts ore is made of.
- Rehearsing a message, and waiting for a person's approval.
- Running tests by itself when something changes, and keeping a real failure as a test.
- Writing the first draft of an interface.
- An object that watches another and starts it again. A failure stays inside its request or batch, and is written down.
- A batch that knows which items were already done.
- Sending messages to another machine, other than over HTTP.
- Another database in the place of SQLite, or an object of your own shared as `db`.
- Any system other than macOS on Apple silicon.

## Where it comes from

- The shell: the root. Type a line, get an answer, join it to the next.
- Smalltalk: everything is a message.
- Erlang: objects live alone, and failure is expected.
- Rust: mistakes are caught before running, and values do not change. ore wants this to be easy to write.
- Haskell: a name stands for an expression.
