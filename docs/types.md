# Types

| Type | Holds |
|---|---|
| `String` | text |
| `Number` | any number, whole or not, of any length |
| `Bool` | true or false, with `&&`, `\|\|`, and `not` |
| `Date` | a date and time, from 0001-01-01 to 9999-12-31 |
| `Duration` | a length of time, such as `30 days` |
| `Period` | a start and an end |
| `List` | things in order |
| `Dict` | names and their values |
| `ID` | a UUIDv7, which tells when it was made |
| `URL` | a web address. See [Asking another service](web.md#asking-another-service) |
| `Money` | an amount and its currency, split without losing a cent |
| `Secret` | a password or a key. It is never shown |

- A capital letter means a type, a small letter a thing.
- A type is written after the name: `price Number: 1200`. It can be left out when the value or the [name](#names-that-say-the-type) makes it clear.
- A value that does not fit is stopped before running, and one from outside at the door.
- A format, such as a mail address, is not a type but a [policy](policies.md). A unit is a way to write a number: `1 MB` is `1000000`, and `10%` is `0.1`.
- A file is not a value, because it changes. It is an object.

## What a type holds

| Type | A value |
|---|---|
| `List[Number]` | `[1, 2]` |
| `Dict[String, Number]` | `{apple: 120, pear: 80}` |
| `Optional[Number]` | `1`, or nothing |
| `List[List[Number]]` | `[[1, 2], [3]]` |
| `MultiDict[String, Number]` | `{ann: [1, 2]}`: any number of values under each name |
| `List[Optional[Number]]` | `[1, done, 3]` |

- The key of a `Dict` and of a `MultiDict` is always a `String`. `List` and `Dict` alone hold anything.
- `add_to` puts one more under a name: `{ann: [1, 2]} add_to("ann", 3)` is `{ann: [1, 2, 3]}`. A name that is not there yet begins with that one.
- A `MultiDict[String, Number]` is a `Dict[String, List[Number]]`, and each can be given where the other is asked for. Only `find` is different: for a name that is not there a `MultiDict` answers `[]`, and a `Dict` fails.
- In the database a list of records has a table of its own. A `Dict`, a `MultiDict`, and a list of lists are one column, written as JSON, and so they are in a web address.
- Only `List`, `Dict`, `MultiDict`, and `Optional` hold other types.

## What may be left out

```
Order {
  item String
  memo Optional[String]

  shown: memo | else "no memo"
}
```

- A type by itself has to be there. If it is missing, or `null` in JSON, it is stopped at the door.
- `Optional[ ]` goes on an attribute, a value of an operation, or an answer. The last values of an operation can be left out: `find(text String, limit Optional[Number])`.
- It cannot be used as it is: `memo | else "no memo"` says what to use. Forgetting that is reported before running. Only `memo empty`, `memo = "x"`, and `memo != "x"` can be asked without.
- A list can be empty already, so `Optional[List[String]]` is reported. So is one `Optional` in another.

## Numbers

- `0.1 + 0.2` is exactly `0.3`, and `2 ** 200` is exact to the last digit. `1 / 3` is kept exactly, and shown cut after ten digits.
- `-2 ** 2` is `-4`, and `2 ** 3 ** 2` is `2 ** 9`. `quotient` and `remainder` round down: `-7 remainder 3` is `2`.
- Answers without an exact form, such as `2 root` and `math pi`, are near numbers: right to about 16 digits, and fast. `0.1 near` makes one, and `round` makes it exact again. What is worked out with one is near. An exact fraction that outgrows about 18 digits becomes near by itself.
- There is no "not a number" and no infinity: `1 / 0` fails. So does what would take hours or all of the memory.
- `1 to 3` is `[1, 2, 3]`. `price decimals 2` is a text such as `"2.50"`.
- A place and a count are whole numbers: `[1, 2] at 1.5` fails.

## Text

- `"Hello $name, $(price * 2) please"` puts values into a text. `\$` is a plain dollar.
- Places are counted from 1, in characters: `"hello" cut(2, 4)` is `"ell"`.
- `"[0-9]+" pattern` is a pattern. `has`, `split`, `replace`, `count_of`, and `place_of` take one in the place of a text.
- `matches` answers with every find, `captures` with the parts in `( )` of each. A part that was not needed is `""`.
- `replace` can work out what to put there: `note replace("[0-9]+" pattern, n -> n number * 2)`.
- Patterns are written as in Python, with `(?i)`, `(?m)`, and `(?s)` at the start. `\w`, `\d`, `\s`, and `\b` know only ASCII. `$` is the very end. They never take long because of how they are written, so they cannot look back (`\1`) or ahead (`(?=`).

## What they can be asked

| | |
|---|---|
| `Number` | `round` `floor` `ceiling` `absolute` `quotient` `remainder` `root` `near` `decimals` `to` `sine` `cosine` `tangent` `arctangent` `exponential` `logarithm` `character` `text` `to_json` |
| `String` | `size` `empty` `first` `last` `skip` `cut` `characters` `words` `lines` `pieces` `slices` `split` `has` `starts` `ends` `place_of` `count_of` `matches` `captures` `replace` `swap` `trim` `upper` `lower` `reverse` `repeat` `pad_left` `pad_right` `number` `code` `bytes` `date` `json` `csv` `to_json` `base64` `from_base64` `sha256` `pattern` |
| `List` | `size` `empty` `at` `first` `last` `skip` `cut` `add` `+` `put` `pieces` `slices` `map` `filter` `any` `all` `reduce` `sort` `reverse` `unique` `group` `flat` `numbered` `pair_with` `has` `find` `place_of` `count_of` `counts` `sum` `average` `largest` `smallest` `join` `bytes` `to_json` `to_csv` |
| `Dict`, `MultiDict` | `size` `empty` `keys` `values` `pairs` `has` `find` `put` `add_to` `with` `without` `map` `filter` `to_json` |

- `pieces 3` cuts into threes. `slices 3` takes three from every place.
- `counts` tells how often each one is there. `numbered` gives each one its `place` and `item`.
- `swap("abc", "xyz")` changes each `a` to `x`, each `b` to `y`, and each `c` to `z`.
- `screen` has `show`, `add` (the same line goes on), `ask`, `read`, and `lines`. Inside an object it needs `@use(screen)`.

## Types of your own

```
Order {
  name String
  price Number
  items

  taxed: price * 1.1
  discount(rate Number): price * (1 - rate)
}

apple: Order(name: "apple", price: 1200, items: [])
apple discount 10%
```

- A line without `:` is an attribute, a line with `:` an operation.
- Attributes do not change. `apple with {price: 900}` is a new one.

## Names that say the type

If there is a type `Order`, `order` is one of them and `orders` is a list of them. No type has to be written then.

- The same goes for the types of ore: `date`, `number`, `text`, `url`, and `dates`, `numbers`.
- A type is written when the name says nothing, as in `price Number`, or something else, as in `buyer Member`. A name that decides nothing and has no type is reported before running.
- Common irregular plurals such as `people` are known. For others, write the type.
- A name given to an answer is free: in `big: db orders`, the type comes from `db orders`.
