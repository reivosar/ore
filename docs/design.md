# How ore is made

For people who want to change ore itself. The rules of the language are in [spec.md](spec.md).

## ore is written in ore

There is no other language in it. The file `bin/ore` made itself from two folders:

| Folder | What it is | Lines |
|---|---|---|
| `src/` | ore's own objects, the reader, the checks, and the part that makes machine code | about 4,500 |
| `rt/` | the runtime: memory, numbers, taking turns, files, the network, the database | about 2,200 |

A first version in Go read `src/` and ran it. ore made itself once with that version, and then again without it. The two results were the same, byte for byte, so the Go version was taken out.

## From a line to machine code

1. `lex.ore` cuts the text into words, and `parse.ore` puts them together.
2. `project.ore` reads a whole folder, and `lower.ore` checks it and says each operation in a small middle form. All mistakes are told here, before anything runs.
3. `native.ore` turns the middle form into the instructions in `arm.ore`.
4. `image.ore` puts the code in its place: into memory for a program that is about to run, or into a file that macOS can start.

There is one way to make code. A line at the prompt, an app, and ore itself all go through it.

## The runtime

`rt/` is written with ore's own syntax, but every value in it is a plain number of 64 bits, and `core load(p, 8)` reads memory. Nobody who uses ore sees this.

- **Memory.** Everything is put in one place, one after the other. When it is full, what is still used is copied to a new place. Values never change, so nothing else is needed.
- **Failures.** An answer of 0 means that it failed. Every call looks at it, and that is how a failure travels by itself.
- **Taking turns.** Each piece of work has its own stacks. A hundred times a second someone else gets a turn, and waiting for the network gives the turn away.
- **What macOS brings.** SQLite, curl, and the system itself. Nothing else is linked.

## Changing it

```
./make.sh
```

ore makes a new ore, the new one makes itself twice, and the last two have to be the same. Then every case in `tests/` has to pass. Only then does the new file take the place of `bin/ore`.

- Python is used in one place, to run the tests.
- `bin/ore` has to stay in the repository. Without it there is nothing to make the next one with.
- A piece of runtime code that asks for memory may move everything. Read values from the stack again after that.
