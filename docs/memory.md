# Memory

An app has no way to read or write a wrong place in memory. The language leaves it out, so there is nothing to learn and nothing to mark. Rust reaches this with ownership, ore with values that never change.

| What goes wrong in C | In ore |
|---|---|
| Reading behind the end of a list | It fails, and the line is told |
| Using something after it was given back | Nothing is given back by hand. What is in use stays |
| Giving something back twice | The same |
| Reading what is not there | There is no `null`. An `Optional` used as it is, is told before running |
| Two cores writing to one place | Nothing that two can see is ever changed |
| Calling without an end | It fails, and the line is told |
| Going to an address | There are no addresses, and no `unsafe` to get at them |

```
l: [1, 2, 3]
l at 4                 # there is no place 4 in a list of 3
l at 4 | else 0        # 0
more: l add 4          # l is still [1, 2, 3]
```

What this costs: ore has to look for what is no longer used, which takes time and room. Rust does not.

## What is not guaranteed

All of this holds as long as ore itself has no mistake. Nothing proves that.

- `rt/`, the runtime, reads and writes memory directly, in about 1,100 places. In Rust, all of it would be `unsafe`. A mistake there can stop an app that is right.
- It is checked by tests. Every case also runs with hardly any memory, so that everything moves all the time. That finds many mistakes, but only on the ways the cases take.
- SQLite and curl are written in C.

Still missing are an ore for the tests that looks at every read and write in `rt/` and tells the line of a wrong one, and types in `rt/` that keep an address, a value, and a number apart.
