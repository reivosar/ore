# ore

**The ease of a shell, the safety of Rust, and everything an app needs, in one language.**

## Why ore exists

The shell is the simplest way to tell a computer what to do. You type a line, and the answer comes back. There is nothing to set up and nothing to declare. Anyone can do something useful with it on the first day.

But a shell line does not grow. Say you wrote one that lists the large files in a folder, and a colleague wants to see that list in a browser. The line is no help any more. You open another language, choose a framework, write a server, and write the same work again inside it. In Python, listing the files takes 4 lines, and opening that list as an API takes [17](comparison/languages/README.md). The work did not change. Only what surrounds it did.

You could start in a stronger language instead. Then the weight comes first. Rust catches mistakes before a program runs, but asks you to learn ownership before you have made anything. Erlang keeps one failure from bringing down the rest, but few people find it easy to write. Java can hold a large app together, but even a small one starts with a lot of words.

So there is a gap. What is easy to start does not grow, and what grows is not easy to start.

There is a second problem, and it is harder to see. Look at what that framework brought with it. Installing Express, a small web framework for JavaScript, brings 67 other packages. Almost nobody reads them. They were written by people you do not know, any one of them can have a hole, and when a hole is found, you wait for someone else to close it. You are responsible for the app, but most of the code in it is not under your control.

We came to think that this has to be turned around. Whoever runs an app should be able to control all of it. For that, there has to be a language that needs nothing but itself.

So ore began with two questions:

> Can a language stay simple enough to write on the first day, and still do more and more?
>
> And can it do that without depending on anything else?

ore tries to answer yes to both, by taking the hard parts away instead of explaining them, and by bringing what is needed instead of fetching it. Taking something away always costs something. The rest of this page goes through five ideas, one at a time: what we thought, what ore has because of it, and what it cannot do because of it.

One thing first. **ore is young. It runs today on a Mac with Apple silicon, and what is still missing is listed [near the end](#where-it-stands).**

## 1. Start from the shell

If the shell is the easiest place to start, a new language should start there too, and the first line you write should never have to be thrown away.

```
files | filter size > 1 MB
```

This lists the files over 1 MB. `files` is an object, and `filter size > 1 MB` is a message. The `|` between them hands the object on to the message. That is the whole grammar: send a message to an object, get an answer. The answer is an object as well, so it can take the next message.

```
files | filter size > 1 MB | sort size
```

When the size should be another one each time, give the line a name, and say what it takes:

```
larger(limit Number): files | filter size > limit
larger(5 MB)
```

Now back to the colleague with the browser. Give the first line a name, and open it:

```
big: files | filter size > 1 MB
api open big
```

Anyone who asks for `/big` gets the list as JSON. ore answers the request itself, so there is no server to write, install, or start. The first line is still there, exactly as it was typed. The same line can also run every night, or be kept as a test.

```mermaid
flowchart LR
  A["files | filter size > 1 MB"] -->|"give it a name"| B["big: files | filter size > 1 MB"]
  B -->|"api open big"| C["an API"]
  B -->|"@every(1 day) big delete"| D["a nightly batch"]
  B -->|"keep the answer"| E["a test"]
```

It also does not matter who sends the message. A person at the prompt, a button on a page, a request over HTTP, and an AI all send the same one. An object can say what it understands, so an AI can use an ore program without anything extra being written for it.

**What this costs.** For a line to grow like this, its answers have to be objects, not text. The commands you know answer in text, so ore leaves them out. `ls` and `git` do not run in it, and neither do bash scripts. ore is a new shell, not a better bash.

## 2. Let nothing change

Much of what makes programming hard comes from values that change. Someone else changed it. Two threads changed it at once. Rust answers with ownership, and other languages answer with locks. Both work, and both have to be learned.

We thought there was a shorter way. If a value can never change, there is nothing to guard. So in ore a name is given once, and it stays that way. Only the database and files change, because changing is what they are for.

```
order: db orders find id
paid: db orders update id {status: "paid"}
```

After these two lines, the order in the database is paid, and `paid` is that new order. `order` is still what it was when it was read. Nobody can change it behind your back.

Something else comes for free. Lines that only read cannot get in each other's way, so ore runs them at the same time:

```
user User: "https://example.com/user" fetch
orders List[Order]: "https://example.com/orders" fetch
page show [user, orders]
```

The first two run together, and the third waits for both. There is no `await` to write. Lines that change something keep the order they are written in.

The same is true inside one line. When there is a lot to work out, `map` spreads it over all the cores of the processor, and there is nothing to write for that either:

```
pages | map(p -> p count_of "ore")
```

**What this costs.** You cannot keep a counter in memory and add to it. A number that changes has to live in the database. Making new values instead of changing old ones also takes time. ore is faster than Python in [ten standard programs](comparison/speed/README.md), and well behind Rust. For games, video, or heavy calculation it is still the wrong choice.

## 3. Let failure travel by itself

Every program has to deal with things going wrong, and there are two usual ways. Either you check after every step, and the work disappears among the checks. Or you check nothing, and find out when it breaks.

But most code cannot do anything about a failure. Only one place knows what to do, and only that place should have to say it:

```
db orders find id | else(e) { "not found" }
```

Everywhere else, nothing is written, and the failure goes to whoever sent the message. If nobody handles it, it is shown at the prompt, or the API answers 404. It is never lost. "Nothing there" is a failure like any other, so ore has no `null`.

It also says where it began and who asked, one line for each step:

```
"5oo" is not a number
  index.ore line 3: price(written String): written number
  index.ore line 4: cost(count Number, written String): count * price(written)
  index.ore line 7: shop cost(3, "5oo")
```

When the answer is only wrong, and nothing failed, stop the app and look. In VS Code, click to the left of a line and press F5. The app waits at that line, with every name and its value beside it, and who asked. Nothing has to be written in the code. When something fails and nobody handles it, the app stops there by itself. The [extension](editors/vscode/README.md) for this is small, because ore itself speaks the language that editors use for it.

Where there is no editor, `ore debug myapp` does the same in a terminal, with the words that debuggers have everywhere:

```
> break 4
stops at index.ore line 4: sum: price * count
> continue

index.ore line 4: sum: price * count
  count: 3
  price: 500
> price * count
1500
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

A failure halfway through must not leave a mess either. Changes that belong together are written together:

```
db transaction {
  db stocks update id {count: stock count - 1}
  db orders add {name: stock name}
}
```

They happen as a whole, or not at all. If the order cannot be saved, the stock is put back. There is no commit and no rollback to write, and if you forget the `{ }`, ore says so before the program runs.

**What this costs.** You cannot tell from the code alone which lines can fail. Go and Rust show it on the page. And what has left for the outside world cannot be taken back. That is why mail goes out last, after everything else has gone well.

## 4. Bring what every app needs, and need nothing else

Most apps need the same things: a database, an API, input checking, a nightly job, logs, tests. In most languages you choose a library for each one, and each of those brings its own. Then you write settings to join them together, and keep watching all of them for holes. None of that is the app you wanted to make.

An app in ore is ore and your own files. There is nothing to download, no package manager, and no list of versions to keep up with.

For that to work, ore has to bring everything itself. And to keep settings from coming back in another form, it lets names do that work. Write a type:

```
Order {
  name String
  price Number

  taxed: price * 1.1
}
```

A line without `:` is something an order has. A line with `:` is something it can do. From the name `Order` alone, ore knows that `order` is one of them, that `orders` is a list of them, and that `db orders` is the table that holds them:

```
db orders | filter price > 1000 | sort price
```

The table is made from the type as well. `db tables` makes it, and adds a column when the type gets a new attribute, so nothing about it is written twice.

A type by itself means that something has to be there, and `Optional[String]` that it may be left out. Which values are allowed is a policy. It is written once, in `policies.ore`:

```
policies {
  name: not empty, max 50
  price: min 1
  short: not empty, max 10
}
```

Whatever is called `name` follows the policy `name`, in every type and every operation, and so does `shop_name`. Where another one fits better, it is chosen with `@policy`:

```
@policy { name: short }
Order {
  name String
  price Number
  memo Optional[String]
}
```

An order that breaks a rule is never made, wherever it comes from. The same mark above an operation chooses for the values it is given. The API answers 400 with all the mistakes at once, so the code inside has nothing left to check.

When one line is not enough, write SQL in a file such as `sales.sql`. Whatever depends on the caller goes in comments, and what is in the comments is ordinary ore:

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

`area` was not given here, so its condition is left out.

What differs from one machine to the next, such as a key or a port, is named with its type too, in `settings { }`. The values come from the environment or from a file named `.env`, and an app that is missing one does not start.

A key goes along with a request, and is never shown:

```
"https://example.com/user" with {x_api_key: settings api_key} | fetch
```

What a spreadsheet saved comes in the same way, with its type written:

```
sales List[Sale]: files find "sales.csv" | read | csv
```

What is not the work itself, but an instruction about how to treat it, is written with `@`. `@policy` is one of these. `@log` writes down each message and its answer. `@every(1 day)` runs a line every day. `@async` does not wait for it. There are only two more, and they belong to the next idea.

How the code looks is a convention too. `ore tidy` lays out every file in the same way, and there is nothing to set.

**What this costs.** A convention is not written in the code, so you have to know it. It also stops where a wrong guess would hurt: `db tables` only adds to a table, and never drops or changes what is there, and ore never opens anything to the outside unless you write `api open`.

Needing nothing else costs more. Libraries from other languages cannot be used, however good they are. What ore does not bring, you write yourself. ore is not made of nothing, either. It uses two parts it did not write, SQLite for the database and curl for asking other servers, and both are the ones that come with macOS. A hole in those two is closed by Apple, not by ore. A hole anywhere else is ore's to close. There is nobody else to wait for, and nobody else to blame.

## 5. Keep it from falling apart

Easy languages tend to fail late. The first hundred lines are pleasant, and then everything touches everything, and nobody dares to change it. A language that promises to grow has to have an answer to that.

In ore the answer is the folder. A folder is closed. Nothing in it can be seen from outside, except what its `index.ore` shows.

```
myapp/
  index.ore      api open shop
  shop/
    index.ore    what shop shows to the outside
    order.ore
    sales.sql
  mail/
    index.ore    what mail shows to the outside
```

What it shows is an interface: a list of what can be asked, with nothing about how it is done. This is `mail/index.ore`:

```
Mail {
  send(text String) String
}

@share(mail)
smtpmail {
  send(text String): ...
}
```

`@share` hands `smtpmail` to the others under the name `mail`. The shop asks for that name with `@use`, and never learns what is behind it:

```
shop {
  @use(mail)
  place(order): mail send (order name)
}
```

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

So the inside of `mail/` can be rewritten from top to bottom, and the shop will not notice. Testing becomes easy for the same reason. Put a stand-in behind the same name, and no mail is sent:

```
@share(mail, test)
fakemail {
  send(text String): "sent " + text
}
```

To see what the tests have missed, ask for it with `ore test --coverage`:

```
7 passed, 0 failed

file             lines  branches  not run
index.ore        76%    50%       7 when, 12 else, 22-24, 27 if
shop/order.ore   100%   100%
all              81%    60%
```

Lines 22 to 24 have not run at all, and line 12 has never come to its `else`. In VS Code the same lines are red. `--coverage=80` makes the tests fail when they reach less than 80%.

When it is time to run the whole thing, name the folder: `ore myapp`.

**What this costs.** An interface is something more to write, even when there is only one thing behind it. That is why an app in a single folder needs one only when it opens an object as an API, or shares it. There is also no inheritance. Things that can be asked the same way can be used the same way, and that has to be enough.

## Where it stands

ore is one executable file of about 3 MB, with nothing else to install. It is written in ore. It reads its own source, turns it into machine code, and the result makes itself again without a single byte of difference. It also runs its own tests, so changing ore takes nothing but ore.

```
bin/ore                                   open the prompt
bin/ore examples/rank.ore                 run one file
bin/ore examples/rank.ore ranks of 1200   send one message, with a value from the terminal
bin/ore examples/todo                     run a folder, here a small API
bin/ore test                              run the tests, from inside the folder of an app
bin/ore test --coverage                   the same, and show which lines and branches they have not reached
bin/ore test --coverage=80                fail when they reach less than 80%
bin/ore debug examples/stop.ore           stop at a line, and look at the values there, without an editor
bin/ore tidy                              lay out every file of an app in the one way there is
./make.sh                                 let ore make itself, and check it
bin/ore --cover                           show how much of ore itself its own tests reach
bin/ore --break 100                       break ore in 100 places, and show what its own tests do not notice
```

Some things on this page and in the rules do not run yet:

- pages, login, mail that is really sent, and an AI object. There is [a sample of a screen](docs/screens/README.md) as it is meant to be
- asking ore what a thing is tied to, or which operations can fail
- anything other than a Mac with Apple silicon

How long to wait for an answer before giving up is still an open question. Nobody but its makers has used ore so far, so expect mistakes in it. The [rules](docs/spec.md#what-does-not-run-yet) keep the full list of what is missing.

None of the ideas here are new. The line at a prompt comes from the shell, and messages come from Smalltalk. Expecting failure comes from Erlang, catching mistakes before running from Rust, and names that stand for expressions from Haskell. What ore wants to find out is whether they can all be there in one place, with nothing else to install, and without a beginner having to notice.

## Read more

- [Nineteen examples, from the first line to small apps](examples/README.md)
- [Every rule, in words](docs/spec.md)
- [Ten standard programs, and how long they take in ore and Python](comparison/speed/README.md)
- [Eight small tasks in ore, Python, Go, Rust, Elixir, and Java](comparison/languages/README.md), including where the others are better
