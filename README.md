# ore

A shell, extended until you can build apps in it.

> Status: design only. There is no implementation, and nothing below runs yet.

Every rule in words: [docs/spec.md](docs/spec.md)

## One line grows into an app

```mermaid
flowchart LR
  A["files where size > 1 MB"] -->|"give it a name"| B["big: files where size > 1 MB"]
  B -->|"open it"| C["api open big"]
  B -->|"run it every day"| D["@every(1 day) big delete"]
  B -->|"keep the answer"| E["a test"]
```

The line is never rewritten. [The same thing in Python, Go, Rust, Elixir, and Java](comparison/languages/README.md)

## Everything is a message

```mermaid
flowchart LR
  P["a line at the prompt"] --> M(["checkout place order"])
  B["a button on a page"] --> M
  H["an HTTP request"] --> M
  I["an AI"] --> M
  M --> O["checkout"]
  O --> R["an answer"]
```

## An answer takes the next message

```
db orders where price > 1000 | sort price
```

```mermaid
flowchart LR
  D[("db")] -->|"orders"| T["all orders"]
  T -->|"where price > 1000"| W["some orders"]
  W -->|"sort price"| S["the same orders, sorted"]
```

## Only the database and files change

```
order: db orders find id
paid: db orders update id {status: "paid"}
```

```mermaid
flowchart LR
  subgraph DB["db: changes"]
    direction LR
    N["status: new"] ==>|"update"| Y["status: paid"]
  end
  N -->|"find"| O["order<br/>status: new, for good"]
  Y -->|"answer"| Q["paid<br/>status: paid, for good"]
```

## A name decides the rest

```
Order {
  name String
  price Number
  member

  taxed: price * 1.1
}
```

```mermaid
flowchart LR
  T["type Order"] --> A["order<br/>one of them"]
  T --> B["orders<br/>a list of them"]
  T --> C[("table orders")]
  C -->|"member, by member_id"| D[("table members")]
```

```mermaid
flowchart LR
  F["shop/checkout.ore"] --> U["/shop/checkout/place"]
  F --> T["shop/checkout.test.ore"]
```

## A folder is a wall, an interface is the door

```mermaid
flowchart LR
  subgraph shop["shop/"]
    C["checkout"]
    X["everything else<br/>not seen from outside"]
  end
  I{{"Mail<br/>send(text String) String"}}
  subgraph notice["notice/"]
    S["smtpmail"]
    Z["everything else<br/>not seen from outside"]
  end
  C -->|"@use(mail)"| I
  S -->|"@share(mail)"| I
```

In a test, only the other side of the door changes:

```mermaid
flowchart LR
  C["checkout"] -->|"@use(mail)"| I{{"Mail"}}
  S["smtpmail"] -->|"@share(mail)"| I
  F["fakemail"] -.->|"@share(mail, test)"| I
```

## Lines that only read run together

```
user User: "https://example.com/user" fetch
orders [Order]: "https://example.com/orders" fetch
page show [user, orders]
```

```mermaid
flowchart LR
  S(["start"]) --> A["user fetch"]
  S --> B["orders fetch"]
  A --> P["page show"]
  B --> P
```

A line that changes something runs in the order it is written.

## A failure is an answer

```
db orders find id | else(e) { "not found" }
```

```mermaid
flowchart LR
  Q["db orders find id"] -->|"found"| V["the order"]
  Q -->|"failed"| H{"is there an else?"}
  H -->|"yes"| E["the answer of else"]
  H -->|"no"| S["goes to the sender"]
  S --> P["shown at the prompt"]
  S --> A["returned by the API: 404"]
```

## All or nothing

```mermaid
flowchart LR
  A["take one from stock"] --> B["add the order"]
  B --> C{"did it all go well?"}
  C -->|"yes"| D["changes are settled"]
  D --> M["mail goes out"]
  C -->|"no"| U["changes are undone<br/>no mail"]
```

## SQL with the logic in comments

```sql
select name, sum(price) as total
from orders
where created >= /* start */
  and shop in /* shops */
  /* area given then { */ and area = /* area */ /* } */
group by name
```

```mermaid
flowchart LR
  C["db sales<br/>start, shops"] --> O["ore"]
  F["sales.sql"] --> O
  O -->|"SQL, and the values apart from it"| D[("db")]
  D --> S["a list of Sale"]
```

## Five marks

```mermaid
flowchart LR
  M["@<br/>an instruction to ore"] --> S["@share(mail)<br/>others can use it as mail"]
  M --> U["@use(mail)<br/>use what is shared as mail"]
  M --> L["@log<br/>write it down"]
  M --> A["@async<br/>do not wait for it"]
  M --> E["@every(1 day)<br/>run it every day"]
```

Everything without `@` is a message.

## Already there

```mermaid
flowchart LR
  O(["ore<br/>one executable file"]) --> W["to the outside"]
  O --> K["to keep things"]
  O --> R["to run it"]
  W --> W1["API, pages, mail, login"]
  K --> K1["database, files, settings, secrets"]
  R --> R1["tests, batches, logs, input checking"]
```

## Where it comes from

```mermaid
flowchart LR
  S["Shell<br/>type a line, get an answer"] ==> O(["ore"])
  T["Smalltalk<br/>everything is a message"] --> O
  E["Erlang<br/>failure is expected"] --> O
  R["Rust<br/>mistakes are caught before running"] --> O
  H["Haskell<br/>a name stands for an expression"] --> O
```
