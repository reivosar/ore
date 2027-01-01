# Policies

The type says what a value is. A policy says which values are allowed. Policies are written once, in `policies.ore`:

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
| `min 1`, `max 50`, `1 to 100` | both ends and what is between | `Number`, `Date`, `Duration`, `Money`, and the size of a `String` or a list |
| `like "[A-Z]+"` | a text that fits the pattern from start to end | `String` |
| `email` | a mail address | `String` |
| `short` | what the policy of that name allows | the same as its rules |

## Which one holds

The name decides, for the attributes of a type, the values of an operation, and the names in `settings { }`:

1. What is written in `@policy` comes first, and is then the only thing that holds for that value.
2. Otherwise a value follows the policy of its own name: `name` follows `name`.
3. Without one, the end of the name decides, from each `_` on: `shop_name` follows `name`.
4. A policy reaches its own folder and every folder in it. The nearer one holds.

```
@policy {
  name: short
  amount: min 1, max 5
}
Order {
  name String
  amount Number
}
```

- The rules of a type are asked whenever one is made: by `Order( )`, by `with`, from outside, and by `db orders add` and `update`. What is read from the database is not asked again.
- The rules of an operation are asked before it starts.
- What is `Optional` and not there breaks no rule.
- A rule that does not suit the type is reported before running. So is a policy that speaks of itself.
- A `Bool`, an `ID`, and a type of your own follow no policy by name.

## Several values

What depends on more than one value goes in `fail when { }`, with what to say:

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

- Every case that is true is a mistake. A name alone, such as `people`, changes what is said when its rule is broken.
- A case is tried only when the values it speaks of are fine by themselves.
- What needs the database is asked in the operation, not here.

When several types need the same, give it a name, and choose it in `( )`:

```
policies {
  period: {
    fail when { finish <= start -> "the end must be after the start" }
  }
}

@policy(period)
Booking {
  start Date
  finish Date
}
```

- Such a policy is always chosen, never followed by name. Several can be: `@policy(period, payment)`. What `@policy { }` beside it says for a value comes first.
- A type without one of the names it looks at is reported before running.

## What is told

All mistakes are told together. An API answers with 400:

```
{"error": "item must not be empty, amount must be from 1 to 100",
 "errors": [
   {"fields": ["order.item"], "message": "item must not be empty"},
   {"fields": ["order.amount"], "message": "amount must be from 1 to 100"}]}
```

`messages { }` says it in another way, for its own folder:

```
messages {
  empty: "please write $name"
  between: "$name: $min to $max"
}
```

- The messages are `missing`, `type`, `unknown`, `empty`, `min`, `max`, `between`, `min_size`, `max_size`, `between_size`, `like`, and `email`. Those that are not written stay as they are.
- They can use `$name`, `$min`, `$max`, `$value`, `$type`, and `$unit`, which is `characters` or `items`.
