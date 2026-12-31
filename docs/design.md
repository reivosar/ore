# How ore is made

For people who want to change ore itself. The rules of the language are in [spec.md](spec.md).

## ore is written in ore

There is no other language in it. The file `bin/ore` made itself from two folders:

| Folder | What it is | Lines |
|---|---|---|
| `src/` | ore's own objects, the reader, the checks, and the part that makes machine code | about 7,500 |
| `rt/` | the runtime: memory, numbers, taking turns, cores, patterns, files, the network, the database | about 3,700 |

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
- **Remembering who answers.** A message is looked up by name the first time. After that the place it was sent from remembers the type and the code, so the next one of the same type goes there directly.
- **Numbers.** A small whole number is kept in the value itself. Sums of small whole numbers and of near numbers are done in place, without asking anyone.
- **Many cores.** Each core has a thread of the operating system with a heap and a stack of its own (`rt/many.ore`). They read what the first thread made, which stands still while they work, and their answers are copied to it at the end. What only the first thread may do is everything that is not in the list `quiet` in `native.ore`. A worker that meets such a thing drops its piece of work, and the first thread does it.
- **Patterns.** A pattern becomes a table of states, which is made while it is used (`rt/search.ore`). Every byte is looked at once.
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
- A new instruction or a new `core` word cannot be used in the same step that brings it, because the old `bin/ore` does not know it. Add it, run `./make.sh`, and use it after that.
- Memory that is taken is not empty. Set every word of it that will be looked at.
- A piece of runtime code that asks for memory may move everything. Read values from the stack again after that.
