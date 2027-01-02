# ore

**The ease of a shell, the safety of Rust, and everything an app needs, in one language.**

What is easy to start, like a shell, does not grow. What grows is not easy to start, and brings packages that nobody reads. ore tries to be both easy and enough by itself.

Type a line, and see the answer:

```
files | filter size > 1 MB
```

Give it a name, and open it as an API, as a page, or as a nightly batch:

```
big: files | filter size > 1 MB
api open big
page open big
@every(1 day) big delete
```

- **Everything is a message.** An object gets one and answers with an object, so the next message can follow.
- **Values never change.** Only the database and files do. What only reads runs at the same time by itself.
- **Memory is safe.** An app has no way to touch a wrong place in it, and nothing has to be marked for that. [How, and what is not guaranteed](docs/memory.md).
- **Failures travel by themselves.** `else` takes one where something can be done about it. There is no `null`.
- **Everything is there.** Database, API, pages, input checks, batches, logs, tests, and a debugger. An app is ore and its own files.
- **A folder is closed.** Only its `index.ore` is seen from outside.

## Try it

ore is one file, `bin/ore`. There is nothing to install.

```
bin/ore                         open the prompt
bin/ore examples/hello.ore      run one file
bin/ore examples/hana_kitchen   run an app, here one with a page
bin/ore test                    run the tests of the app in this folder
bin/ore debug examples/stop.ore stop at a line and look at the values
bin/ore tidy                    lay out the files of the app in this folder
```

## Where it stands

ore is young. It runs on a Mac with Apple silicon only, and nobody but its makers has used it so far. It is written in ore and makes itself. It is faster than Python in [ten standard programs](comparison/speed/README.md), and well behind Rust. Login and mail are among [what is missing](docs/ideas.md#what-does-not-run-yet).

## Index

| To learn | |
|---|---|
| [Examples](examples/README.md) | from the first line to small apps. Begin here |
| [The language](docs/language.md) | messages, operations, `if`, `when`, `for`, signs and marks |
| [Types](docs/types.md) | numbers, text, lists, what may be left out, types of your own |
| [Policies](docs/policies.md) | which values are allowed |
| [Failures](docs/failures.md) | `fail`, `else`, where it failed, and what runs at the same time |
| [Folders](docs/folders.md) | `index.ore`, interfaces, `@share` and `@use` |
| [Memory](docs/memory.md) | what cannot go wrong, and what is not guaranteed |

| To make an app | |
|---|---|
| [Database](docs/database.md) | tables, `db transaction`, SQL |
| [API and pages](docs/web.md) | `api open`, `page open`, a frame of your own, asking another service |
| [Running an app](docs/apps.md) | the terminal, settings, batches, logs, CSV, `ore tidy` |
| [Tests and the debugger](docs/testing.md) | `ore test`, coverage, `ore debug` |
| [VS Code](editors/vscode/README.md) | the extension |

| About ore | |
|---|---|
| [Ideas](docs/ideas.md) | what ore wants, what that costs, and what is missing |
| [How ore is made](docs/design.md) | for those who want to change ore itself |
| [Next to other languages](comparison/languages/README.md) | eight small tasks in ore, Python, Go, Rust, Elixir, and Java |
