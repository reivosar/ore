# Folders

A folder is closed. Inside it, everything can be used by name. From outside, only what its `index.ore` holds can be seen.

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

| Written in | Can be used in |
|---|---|
| `index.ore` of the app | every folder |
| `shop/index.ore` | `shop`, and one folder up |
| any other file, such as `shop/order.ore` | `shop` |

- To hand something on further up, name it again: `price: stock_price` in `shop/index.ore`.
- The names of the folder itself come first. When two other folders show it the same name, using that name is reported before running.
- Lines that run are written only in the `index.ore` of the app.
- There is no `package` and no `import`.
- A folder made by someone else can be copied in. ore never fetches one.

## Interfaces

A type whose operations have no body is an interface. Whatever answers what it lists fits, without saying so:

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

- The type after the parentheses is the type of the answer. An operation that takes nothing keeps its `( )` here: `size() Number`.
- An operation that is missing, or whose types differ, is reported before running.

## @share and @use

What has to be used further away than one folder is lent with `@share` and borrowed with `@use`. This is `mail/index.ore`:

```
Mail {
  send(text String) String
}

@share(mail)
smtpmail {
  send(text String): ...
}
```

And this is any other folder:

```
shop {
  @use(mail)
  place(order): mail send (order name)
}
```

- `@share` stands only in `index.ore`. `@share(mail)` needs the interface `Mail`, and only what `Mail` lists can be used.
- Without a name in the parentheses, the object is shared under its own name.
- An object asks with `@use` for `db`, `files`, `settings`, `screen`, and the network too. So what it can touch is seen at the top of it.
- Several objects can be shared under one name. Then the settings choose, as told below.
- `@share(mail, test)` is a stand-in that takes the same name during [tests](testing.md).
- If a name is not shared, if two share the same one, or if two wait for each other, it is reported before running. `@use(backup mail)` takes the one in the folder `backup`.
- A type that appears in an interface shows its attributes in every folder, and nothing more.
- A table belongs to the folder of its type, and no other folder can change it. `@share(orders)` on the type `Order`, in `index.ore`, lets others read it in their SQL.

## Several that fit

When several objects answer the same interface, each is shared under the same name:

```
Payment {
  pay(amount Number) String
}

@share(payment)
card {
  pay(amount Number): ...
}

@share(payment)
cash {
  pay(amount Number): ...
}
```

The settings say which one it is, in the environment or in `.env`:

```
PAYMENT_TYPE=cash
```

- Whoever writes `@use(payment)` gets that one, and does not know which it is.
- The name of the setting is the shared name in capital letters, with `_TYPE` behind it. What is written there is the name of the object.
- When it is missing, or is none of them, nothing runs, and the message lists what can be chosen.
- Each of them is held against the interface before running, not only the chosen one.
- [Tests](testing.md) read `.env.test`. A stand-in needs no setting.
