# How ore is made

For people who want to change ore itself. The rules of the language are in [spec.md](spec.md).

## ore is written in ore

There is no other language in it, and none is needed to build or to test it. The file `bin/ore` made itself from two folders:

| Folder | What it is | Lines |
|---|---|---|
| `src/` | ore's own objects, the reader, the checks, and the part that makes machine code | about 10,700 |
| `rt/` | the runtime: memory, numbers, taking turns, cores, patterns, files, the network, the database | about 4,300 |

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
- **Failures.** An answer of 0 means that it failed. Every call looks at it, and that is how a failure travels by itself. Where it began is worked out only then: every operation in progress has its place on the stack, and the code of an app knows which line each of its parts came from. So it costs nothing while all goes well.
- **`ore debug`.** Only then, the code of the app asks before every line whether to wait there. What is typed is turned into machine code with the names of that place, and run. When something fails, the values of that moment are kept, because it turns out only later whether anybody takes the failure. An editor starts `ore debug --dap` and talks with it over the Debug Adapter Protocol, which VS Code and others share, so there is one debugger for all of them, and it is a part of ore.
- **`ore test --coverage`.** Only then, a mark goes in front of every line and every branch of the app. It sets one byte, and the bytes are counted after the tests. `ore test --lcov=FILE` writes the same down for editors, and VS Code takes its colours from there.
- **Taking turns.** Each piece of work has its own stacks. A hundred times a second someone else gets a turn, and waiting for the network gives the turn away.
- **What macOS brings.** SQLite, curl, and the system itself. Nothing else is linked.

## Changing it

```
./make.sh
```

ore makes a new ore, the new one makes itself twice, and the last two have to be the same. Then every case in `tests/` has to pass. Then what is new is broken on purpose, and the cases have to notice it. Only then does the new file take the place of `bin/ore`.

| What is typed | What happens |
|---|---|
| `bin/ore --make src rt FILE` | makes an ore from the two folders |
| `bin/ore --check FILE` | runs every case against that ore. Words after it choose the cases: `bin/ore --check bin/ore debug` |
| `bin/ore --cover` | shows how many lines and branches of `src/` and `rt/` are reached by making an ore and running every case |
| `bin/ore --cover json.ore` | also shows the lines of that file that have not run |
| `bin/ore --cover --lcov=FILE` | also writes it down in the form lcov |

| `bin/ore --break` | breaks what is new since the last `./make.sh`, one place at a time, and fails when no case notices |
| `bin/ore --break 100` | breaks 100 places anywhere. What no case notices is added to `tests/missed.txt` |
| `bin/ore --break missed` | tries only what is in `tests/missed.txt` again. What is noticed now leaves it |

All of them are typed in the folder of ore, and are in `src/itself.ore`. How a case is written is told there too.

### Tests that find mistakes

A case that was written by running ore and copying the answer shows nothing. Two things stand against that.

- **`--- always`** has no answer to copy. Each line says what is true for all values, and ore makes up 60 sets of them, with 0, very large numbers, and strange letters among them: `(l List[Number]) -> l reverse reverse = l`. It is in `src/claims.ore`.
- **`--break`** changes one place of ore, such as `<` to `<=` or 1 to 2, makes that ore, and runs the cases. When all of them pass, nobody would have noticed that mistake, and `./make.sh` stops. It is in `src/breaks.ore`.

`./make.sh` also stops at a new case that has never failed. A case is accepted when the ore of before fails it, when it is an `--- always`, or when it notices something from `tests/missed.txt`.

- At most 60 places are broken in one run, chosen by chance. A larger change is not tried completely.
- One ore in each run is not broken. When the cases fail for that one too, the run says so and stops, because its answers would mean nothing.
- Where a break changes only the time it takes, the line ends with `# no test:` and the reason. Nothing on that line is broken then.
- What the next run is compared with is kept in `bin/before/`, which is not in the repository. After a fresh clone there is none, so the first `./make.sh` breaks nothing, and says so.
- A broken ore may write only in a folder made for it. `sandbox-exec` of macOS sees to that.
- `tests/missed.txt` is a list of work to do. Some of its lines cannot be noticed, because they change nothing that can be seen.

- The ore that looks at the new one is the old one, which is known to work. A new one with a mistake in it could say that all is well.
- The cases run ore as a program of its own, and compare what it says. Starting other programs is a part of the runtime (`rt/others.ore`) that an app cannot reach.
- For `--cover`, an ore is made with marks in itself, in the way of `ore test --coverage`. They are written to a file that all the processes share.
- The extension for VS Code is in JavaScript, because VS Code runs nothing else. It only asks ore, and is not needed to build or test it.
- `bin/ore` has to stay in the repository. Without it there is nothing to make the next one with.
- A new instruction or a new `core` word cannot be used in the same step that brings it, because the old `bin/ore` does not know it. Add it, run `./make.sh`, and use it after that.
- A new kind of line in a case cannot be used in the same step that brings it either, because the old ore runs the cases.
- Memory that is taken is not empty. Set every word of it that will be looked at.
- A piece of runtime code that asks for memory may move everything. Read values from the stack again after that.
