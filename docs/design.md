# How ore is made

For those who want to change ore itself.

## The parts

ore is written in ore, and `bin/ore` made itself from two folders:

| Folder | What it is |
|---|---|
| `src/` | ore's own objects, the reader, the checks, and the part that makes machine code |
| `rt/` | the runtime: memory, numbers, taking turns, cores, patterns, files, the network, the database |

1. `lex.ore` cuts the text into words, and `parse.ore` puts them together.
2. `project.ore` reads a folder, and `lower.ore` checks it and says each operation in a small middle form. All mistakes are told here.
3. `native.ore` turns that into the instructions in `arm.ore`.
4. `image.ore` puts the code into memory, or into a file that macOS can start.

The first version was in Go. It was taken out when ore had made itself without it, byte for byte the same.

## The runtime

`rt/` has ore's syntax, but every value in it is a plain number of 64 bits, and `core load(p, 8)` reads memory. Nothing stops a wrong address there: see [what is not guaranteed](memory.md#what-is-not-guaranteed).

- **Memory.** Everything is put one after the other. When it is full, what is still used is copied to a new place. When there is much of it, it moves together where it is instead, which takes no second place (`squeeze.ore`). A text of a million bytes or more has a place of its own, and never moves (`apart.ore`).
- **Messages.** The place a message was sent from remembers the type and the code that answered.
- **Numbers.** A small whole number is kept in the value itself.
- **Cores.** Each has a heap and a stack of its own (`many.ore`). What is not in the list `quiet` of `native.ore` only the first thread may do. A worker that meets it drops its work, and the first thread does it.
- **Patterns.** One becomes a table of states, made while it is used (`search.ore`). Every byte is looked at once.
- **Failures.** An answer of 0 means that it failed. Where it began is worked out only then, from the stack.
- **Turns.** Each piece of work has its own stacks. A hundred times a second another one gets its turn.
- **`ore debug` and `ore test --coverage`.** Only then, the code of the app asks before every line whether to wait, or sets a mark there.

## Changing it

`./make.sh` lets ore make a new ore, which makes itself twice. The last two have to be the same. Every case in `tests/` has to pass, also with hardly any memory. Only then `bin/ore` is replaced. This takes less than a minute.

What takes long is done by GitHub after every push ([check.yml](../.github/workflows/check.yml)), and not on your computer. It makes ore once more and runs the cases, and then breaks every place in ore on purpose, one after another. What was noticed is remembered, so the next push tries only what has changed and what nobody noticed. A break that no case notices fails the run, and the log tells the line.

| What is typed in the folder of ore | What happens |
|---|---|
| `bin/ore --make src rt FILE` | makes an ore |
| `bin/ore --check FILE` | runs every case against that ore. Words after it choose the cases |
| `bin/ore --narrow FILE` | the same with hardly any memory, so that it is cleaned all the time |
| `bin/ore --cover`, `--cover json.ore` | shows how much of ore the cases reach, and which lines of a file they do not. `--lcov=FILE` writes it down |
| `bin/ore --break` | breaks 60 places in what is new since the last `./make.sh`, and fails when no case notices |
| `bin/ore --break rest 300` | breaks every place that was not tried yet, for 300 minutes. This is what GitHub does |
| `bin/ore --break left`, `--break list` | how many of them are left, and all there are |
| `bin/ore --break cases` | looks only for new cases that could never fail |
| `bin/ore --break 100`, `--break 100 json.ore` | breaks 100 places anywhere, or in one file. What nobody notices is added to `tests/missed.txt` |
| `bin/ore --break missed` | tries those again |

How a case is written is told at the top of `src/itself.ore`.

- The old ore looks at the new one. So a new instruction, a new `core` word, or a new kind of line in a case can be used only after the `./make.sh` that brings it.
- Memory that is taken is not empty. Set every word of it that will be looked at.
- Runtime code that asks for memory may move everything. Read values from the stack again after that.
- `bin/ore` has to stay in the repository. Without it there is nothing to make the next one with.
- The extension for VS Code is in JavaScript, because VS Code runs nothing else.

## Tests that find mistakes

A case that was written by copying an answer shows nothing. So `./make.sh` takes a new case only when the ore of before fails it, when it notices something from `tests/missed.txt`, or when it is an `--- always`: a line that has to be true for 60 sets of values that ore makes up, such as `(l List[Number]) -> l reverse reverse = l`.

- A break changes one place, such as `<` to `<=` or 1 to 2. GitHub tries every place there is, in the tools for the tests too. `bin/ore --break` tries 60 of them, chosen by chance.
- One ore in each run is not broken. When the cases fail for that one too, the run stops.
- Where a break changes only the time or the memory it takes, the line ends with `# no test:` and the reason.
- A broken ore may write only in its own folder, and may stop only what it started. `sandbox-exec` sees to that.
- After a fresh clone there is no `bin/before/` to compare with, so the first `./make.sh` cannot look at new cases, and says so.
- `tests/wrong/` holds cases that are wrong. Tools that were broken on purpose have to find each of them.
