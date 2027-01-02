# Database

`db orders` is the table `orders`. ore turns the line into SQL, and the database does the work:

```
db orders | filter price > 1000 | sort price
db orders find id
db orders add order
db orders update id {status: "paid"}
```

What comes back is a value, so it does not change. An update answers with the new record. Inside an object, `db` needs `@use(db)`.

## Tables

`db tables` makes the tables of the whole app from its types:

```
Order {
  name String
  price Number
  memo Optional[String]
  member
  items
}

db tables
```

- A type gets a table when the app asks for it, or when a record in such a table holds it.
- Each attribute is a column. What is not `Optional` cannot be empty.
- `id`, `created`, and `updated` are always there, and ore fills them in. With `id Number` in the type, the records are counted: 1, 2, 3.
- `member` is the column `member_id`. `items` have a table of their own, with the column `order_id`.
- A new attribute becomes a new column. When there are records already, it has to be `Optional`.
- ore never drops a column or changes what is kept. When type and column do not fit, it is reported before running, and `db run` changes it by hand.
- An older macOS, whose SQLite cannot loosen a column, reports an attribute that turns `Optional`.
- A column without an attribute is ignored. Two types for one table are reported. So are a table and a `.sql` file of the same name.

What a type cannot say, such as an index, goes in `tables.sql`, which `db tables` runs after the rest. A table that is made there with `create table` is left as it is written.

## All or nothing

Changes that belong together go inside `db transaction { }`:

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

- At the last line everything is kept, and that line is the answer. When something fails, everything is put back, and the failure goes on.
- It covers what the objects it calls change. One inside another is a part of the outer one.
- A failure that `else` takes puts back only what was changed on its way.
- One change alone needs nothing around it. Two with nothing around them are reported before running. Branches of `if` and `when` count as one, and `for` and `map` as many.
- Transactions wait for each other. Read what a change depends on inside the same `{ }`, and write something slow, such as `fetch`, before it.
- Mail goes out after the end, and not at all when everything is put back. So its answer cannot be used inside.
- A file that was written inside stays written.
- When the disk is full, all of it fails, also behind an `else`.

Reading waits for nobody. An operation that only reads sees one moment, from its first look to its end. After `clock wait` it looks anew.

## SQL

For anything harder, write a `.sql` file. Saved as `sales.sql`, it is a message to the database:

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

What ore adds is in `/* */`, and is ordinary ore. Three things go there:

1. **A value:** `/* start */`. It can be worked out first: `/* "%$word%" */`. A list works with `in /* shops */`, or condition by condition as in 3. Where a column keeps a list, write `/* shops to_json */`.
2. **A condition that may be left out:** `/* if area given { */ ... /* } */`. There is no `else`. Write a second one with `if not area given {`.
3. **Conditions that are joined:**

```sql
where ( /* words | map(w -> { */ name like /* w */ /* }) | join match */ )
```

`db search {words: ["%red%", "%apple%"], match: "or"}` chooses `or`. Only `"and"` and `"or"` are taken.

- Values are always sent apart from the SQL, so input can never become SQL.
- Conditions can be left out only in `select`, so a forgotten value never widens an `update` or a `delete`. An empty list stops with a message.
- What is `Optional` can be handed on as it is. When it is not there, it counts as not given, and in an `insert` or an `update` it is an empty column.
- A sample may follow a value, so that a database tool can run the file (2-way SQL): `/* start */ '2026-01-01'`, or `in /* shops */ ('tokyo', 'osaka')`. ore ignores it.
- A file holds one statement. Notes go after `--`. The marks `?` and `:name` are reported.
- Names of tables and columns are checked before running.
- If there is a type `Sale`, `sales.sql` answers with a list of it.

`db run "..."` runs SQL as it is written. Several statements with `;` are kept as a whole. `begin`, `commit`, and `rollback` are not taken.

## Where it is kept

`DB_TYPE` in the settings says which database it is. Without it, it is SQLite.

```
DB_TYPE=postgres
DB_HOST=db.example.com
DB_PORT=5432
DB_NAME=shop
DB_USER=app
DB_PASSWORD=abc123
```

| `DB_TYPE` | |
|---|---|
| `sqlite` | one file. Nothing else is needed |
| `postgres` | PostgreSQL |
| `mysql`, `mariadb` | MySQL and MariaDB |

- The app stays the same, except for SQL that only one of them knows.
- Without `DB_HOST` it is this computer, and without `DB_PORT` the usual port.
- The connection to another computer is always encrypted, and its certificate has to be right. `DB_CA=ca.pem` names the file of whoever signed it, when macOS does not know them. `DB_TLS=off` turns this off, and then others on the way can read everything.
- Transactions wait for each other, also when several computers run the app.
- Without `sort`, a server answers in the order of `id`.
- A date is kept as a moment in UTC, where its year has to be from 1 to 9999. Otherwise it is told. A column of the type `date` keeps only the day.
- MariaDB does not say which column a value in a `.sql` file goes to. For a column of the type `date`, give it the day as a text: `db on {d: day text}`.
- A number that its column would round is told, and not kept. Only a near number may lose its last digits. In a `.sql` file it is up to the database.
- A `Period` cannot be kept. Its start and its end can. PostgreSQL takes no text with the character 0 in it. Both are told.
- MySQL cannot put back a change of a table. So `db tables` and `create table` cannot be used inside `db transaction { }` there.
- `ore test` uses SQLite, unless `.env.test` names a server. There, each file of tests gets an empty database of its own, which is dropped at the end. The user of MySQL has to be allowed to create databases for that.
- A server with OpenSSL 4 that asks for a certificate, as MySQL does, is reached with TLS 1.2, because macOS cannot read how it asks in TLS 1.3.
- SQLite keeps everything in the file `data.db` in the folder of the app. While the app runs, `data.db-wal` and `data.db-shm` stand beside it. After Ctrl-C they stay, and the next run goes on with them.
- Numbers stay exact. A whole number of more than about 18 digits cannot be kept, and is told.
