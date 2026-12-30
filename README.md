# ore

**The ease of a shell, the safety of Rust, and everything an app needs, in one language.**

## What it can and cannot do

**Today it can do nothing.** ore is a design. There is no implementation, and no line on this page has ever run. The lists below are what it is designed for.

| It is made to | How |
|---|---|
| Work with files and data at a prompt | type a line, see the answer |
| Open an API | `api open shop` |
| Read and write a database | `db orders where price > 1000`, or a `.sql` file |
| Run a job every day | `@every(1 day)` |
| Send mail, know who is logged in, show pages | built in |
| Test without touching the real thing | a stand-in marked `test` |
| Wait for several things at once | nothing to write |
| Ask an AI, and be used by one | an AI is an object like any other |

| It will not | Because |
|---|---|
| Run `ls`, `git`, or bash scripts | it is a new shell, not a new bash |
| Keep a changing number in memory | only the database and files change |
| Suit games, video, heavy calculation, or drivers | it gives up speed so that nobody has to think about memory |
| Offer inheritance or `null` | interfaces and failures do that work |
| Create or change tables by itself | that could lose data |
| Run in a browser, on the JVM, or on Node.js | the first version runs only on its own |

| Not decided yet |
|---|
| How to write pages, login, and tests |
| How to get parts made by others, and how to fix their versions |
| Whether libraries from other languages can be used |
| How long to wait before giving up |

## Why ore

The shell is the simplest way to tell a computer what to do. Type a line, and the answer comes back. Nothing to set up, nothing to declare.

But a shell line does not grow. Its answers are text that has to be cut apart, its mistakes are easy to miss, and it has nothing to build an app with. So when a line turns out to be useful, it is thrown away and written again in another language, with a server, a framework, and settings around it. Listing the large files in a folder takes 4 lines of Python. Opening that same list as an API takes [17](comparison/languages/README.md). The work did not change. Only what surrounds it did.

The ideas for building safely are already there, but each asks a lot before it gives anything back. Rust catches mistakes before a program runs, and first asks you to learn ownership. Erlang keeps one failure from bringing down the rest, and is hard to write for most newcomers.

ore began with one question:

> Can a language stay simple enough to write on the first day, and still do more and more?

Its answer is to start from the shell and take the hard parts away, instead of explaining them:

| What is hard elsewhere | What ore does |
|---|---|
| Rewriting a script as an app | the same line becomes an API, a batch, or a test |
| Ownership and locks | values never change, so there is nothing to guard |
| Handling every failure | a failure goes to the sender by itself |
| Frameworks and settings | what an app needs is built in, and names do the work of settings |
| Keeping a growing app in order | a folder is closed, and opens only through an interface |

A beginner should not have to know that any of this is there. It should be there when they need it.

- [Every rule, in words](docs/spec.md)
- [The same tasks in Python, Go, Rust, Elixir, and Java](comparison/languages/README.md)

## Start with one line

```
files where size > 1 MB
```

This lists the files over 1 MB. It reads from left to right: `files` is an object, and `where size > 1 MB` is a message sent to it.

Put a name in front, and the line can be used again:

```
big: files where size > 1 MB
api open big
```

Now a browser or another program can ask for `/big`, and it gets the same list as JSON.

ore answers these requests itself. You do not write a server, install one, or start one. `api open big` is all there is.

```mermaid
flowchart LR
  A["files where size > 1 MB"] -->|"give it a name"| B["big: files where size > 1 MB"]
  B -->|"api open big"| C["an API"]
  B -->|"@every(1 day) big delete"| D["a nightly batch"]
  B -->|"keep the answer"| E["a test"]
```

## Everything is a message

There is only one thing to learn: send a message to an object, and get an answer. The answer is an object too, so it can take the next message after `|`.

```
db orders where price > 1000 | sort price
```

| Part | What it is |
|---|---|
| `db` | the database |
| `orders` | the table `orders` in it |
| `where price > 1000` | only the orders over 1000 |
| `\| sort price` | sort that answer by price |

Choosing and repeating are messages as well:

```
vip then { 100 } else { 10 }
[1, 2, 3] each(n) { n * 2 }
```

## Make your own type

```
Order {
  name String
  price Number

  taxed: price * 1.1
  discount(rate Number): price * (1 - rate)
}

apple: Order(name: "apple", price: 1200)
```

A line without `:` is something the order has. A line with `:` is something it can do.

| Line | Answer |
|---|---|
| `apple price` | 1200 |
| `apple taxed` | 1320 |
| `apple discount 10%` | 1080 |

A capital letter means a type, and a small letter means a thing.

## Names do the work of settings

Once there is a type `Order`, these need no further explanation to ore:

| Name | Meaning |
|---|---|
| `order` | one `Order` |
| `orders` | a list of `Order` |
| `db orders` | the table that holds them |
| `shop/index.ore` | what the folder `shop` shows to the outside |
| `/shop/place` | where `place` of `shop` is, after `api open shop` |
| `shop/index.test.ore` | the tests of `shop/index.ore` |

A type is written only when the name does not say it, such as `price Number`. What could lose data or open a door is never decided by a name.

## Only the database and files change

A name is given once and never changes. So nobody can change a value behind your back, and values can be shared freely.

```
order: db orders find id
paid: db orders update id {status: "paid"}
```

After these two lines, the order in the database is paid. `paid` is the new order. `order` is still what it was when it was read.

## When something goes wrong

A failure is an answer like any other. Handle it with `else` where you know what to do:

```
db orders find id | else(e) { "not found" }
```

Leave `else` out, and the failure goes to whoever sent the message. It is never lost, and there is no `null`.

```mermaid
flowchart LR
  Q["db orders find id"] -->|"found"| V["the order"]
  Q -->|"failed"| H{"is there an else?"}
  H -->|"yes"| E["the answer of else"]
  H -->|"no"| S["goes to the sender"]
  S --> P["shown at the prompt"]
  S --> A["returned by the API: 404"]
```

What one operation changes in the database happens as a whole, or not at all. If adding the order fails, the stock is put back, and no mail goes out.

## Build an app from parts

`shop` needs to send mail. It says so with `@use`, and whatever is marked `@share` with the same name is handed to it:

```
Mail {
  send(text String) String
}

@share(mail)
smtpmail {
  send(text String): ...
}

shop {
  @use(mail)
  place(item String): mail send item
}
```

`Mail` has no bodies, only what can be asked. That makes it an interface.

In a test, a stand-in takes the place of the real one, and `shop` does not change:

```
@share(mail, test)
fakemail {
  send(text String): "sent " + text
}
```

## A folder is a wall, an interface is the door

Put the files in folders, and each folder is closed. What it shows to the outside is written in its `index.ore`. Everything else stays inside.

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

To see what a folder offers, read one file. To run the app, name its folder: `ore myapp` starts from `myapp/index.ore`.

```mermaid
flowchart LR
  subgraph F1["shop/"]
    C["shop"]
    X["order.ore, sales.sql<br/>not seen from outside"]
  end
  I{{"Mail<br/>send(text String) String"}}
  subgraph F2["mail/"]
    S["smtpmail"]
    Z["everything else<br/>not seen from outside"]
  end
  C -->|"@use(mail)"| I
  S -->|"@share(mail)"| I
```

So the inside of a folder can be rewritten freely. As long as the interface stays the same, nothing outside breaks. Tables belong to a folder too, and no other folder can change them.

## Waiting takes care of itself

```
user User: "https://example.com/user" fetch
orders [Order]: "https://example.com/orders" fetch
page show [user, orders]
```

The first two lines only read, so they run at the same time. The third needs both answers, so it waits. There is no `await`. Lines that change something always run in the order they are written.

## SQL, when a line is not enough

Write it in a file such as `sales.sql`. The logic goes in comments, and it is ordinary ore:

```sql
select name, sum(price) as total
from orders
where created >= /* start */
  and shop in /* shops */
  /* area given then { */ and area = /* area */ /* } */
group by name
```

```
db sales {start: 2026-12-01, shops: ["tokyo", "osaka"]} | sort total
```

`area` was not given, so its condition is left out. Values are sent apart from the SQL, so input can never become SQL.

## The five marks

`@` is an instruction to ore. Everything without it is a message.

| Mark | Meaning |
|---|---|
| `@share(mail)` | others can use this as `mail` |
| `@use(mail)` | use what is shared as `mail` |
| `@log` | write down each message, its answer, and how long it took |
| `@async` | do not wait for this |
| `@every(1 day)` | run this every day |

## What comes with it

APIs, pages, a database, input checking, batches, login, mail, settings and secrets, logs, and tests. ore is one executable file, and nothing else has to be installed.

## Where the ideas come from

| From | Idea |
|---|---|
| Shell | type a line, get an answer. This is the root |
| Smalltalk | everything is a message |
| Erlang | failure is expected, and stays where it happened |
| Rust | mistakes are caught before running |
| Haskell | a name stands for an expression |
