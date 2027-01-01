# Tests and the debugger

A test is a line and the answer it should give, in a file such as `index.test.ore`:

```
shop place "apple"
"sent apple"

shop place ""
fail "nothing to send"
```

- `ore test` runs all of them, and `ore test myapp` those of another folder. `keep` at the prompt writes the last line and its answer to `index.test.ore`.
- Lines written together are one test. The last one is the right answer, as the screen shows it, or `fail` and its message. A line that stands alone only has to work.
- Every test starts with an empty database. The order does not matter.
- A test never reaches the outside. `@share(mail, test)` puts a stand-in in the place of `mail`. One for `network` answers `answer(request Dict)`, with the `method`, the `address`, the `headers`, and the `content`.

## How much they reach

`ore test --coverage` shows it:

```
7 passed, 0 failed

file             lines  branches  not run
index.ore        76%    50%       7 when, 12 else, 22-24, 27 if
shop/order.ore   100%   100%
all              81%    60%
```

- `22-24` are lines that have not run. `27 if` has run, but never with what its `if` holds. `12 else` counts also when it was left out. The answer to `7 when` was never needed.
- Notes, types, interfaces, policies, and `.sql` files are not counted, nor are the lines of `index.ore` outside of an object.
- 100% means that everything has run. Nothing is rounded up.
- `--coverage=80` fails when lines or branches of the whole app are less than 80%. `--lcov=FILE` writes it in the form lcov.

## Stopping at a line

Nothing is written in the code for it.

**In VS Code**, with the [extension](../editors/vscode/README.md), click to the left of a line and press F5. The app waits there, with every name, its value, and who asked.

**In a terminal**, put `ore debug` in front of what would be typed anyway: `ore debug myapp`, `ore debug myapp shop cost 3 500`, or `ore debug test`.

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
```

| What is typed | What happens |
|---|---|
| `break 3`, `break shop/order.ore:12` | stops at that line |
| `break 3, count > 100` | stops there only when this is true |
| `break` | shows all of them |
| `clear 3`, `clear` | takes one away, or all |
| `next` | goes to the next line |
| `step` | the same, but also inside what this line asks |
| `return` | goes on until this operation has answered |
| `continue` | goes on, up to the next place to stop |
| `quit` | ends the app |
| only Enter | does the last of `next`, `step`, `return`, and `continue` again |
| `print n`, or anything else | is worked out with the names that are there. `print` is needed for a name like `n` |

- The first letter of a word is enough. The line is shown before it runs.
- When something fails and nobody takes it, the app stops where it began. An API stops for what it would answer with 500.
- Values cannot be changed there, but what is asked can change the database.
- While one request waits, an API answers the others. Inside `db transaction { }`, others wait before they can change the database.
- Ctrl-D goes on to the end. When an editor is closed, the app ends.
- A `Secret` is shown as `***`. In an editor, `screen ask` takes what is typed in the console, and `screen read` is empty.
- Without `ore debug`, an app loses no time.

Other editors that know the Debug Adapter Protocol start `ore debug --dap` and launch `{"program": "myapp"}`. `args` is a list with one message. `test`, `stopOnEntry`, and `noDebug` are true or false.
