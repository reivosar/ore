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

1. **A value:** `/* start */`. A list works with `in /* shops */`. It can be worked out first: `/* "%$word%" */`.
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

- The database is SQLite, in the file `data.db` in the folder of the app. While the app runs, `data.db-wal` and `data.db-shm` stand beside it. After Ctrl-C they stay, and the next run goes on with them.
- Numbers stay exact. A whole number of more than about 18 digits cannot be kept, and is told.
