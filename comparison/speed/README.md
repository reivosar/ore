# Ten standard programs, and how long they take

These are the ten tasks of [The Computer Language Benchmarks Game](https://benchmarksgame-team.pages.debian.net/benchmarksgame/). The rules, the input, and the right answers are theirs. The ore programs in this folder were written for this page.

**ore is faster than Python in all ten.** It is well behind Rust and Go. `python/` holds the same ten tasks in short, plain Python, to compare how much there is to write.

| Program | What it does | Size | ore | Python | Python / ore |
|---|---|---|---|---|---|
| [nbody](nbody.ore) | planets pulling at each other | 50,000,000 | 63.5 s | 100.8 s | 1.6 |
| [fannkuchredux](fannkuchredux.ore) | turning over the front of a list, for every order of 12 things | 12 | 36.9 s | 44.1 s | 1.2 |
| [spectralnorm](spectralnorm.ore) | a very large table times a list, again and again | 5,500 | 2.35 s | 24.4 s | 10.4 |
| [mandelbrot](mandelbrot.ore) | a picture of 16,000 by 16,000 points | 16,000 | 9.84 s | 27.4 s | 2.8 |
| [pidigits](pidigits.ore) | digits of pi, with very long whole numbers | 10,000 | 0.86 s | 2.54 s | 2.9 |
| [regexredux](regexredux.ore) | finding and replacing with patterns | 5,000,000 | 0.89 s | 2.00 s | 2.3 |
| [fasta](fasta.ore) | writing long made-up DNA | 25,000,000 | 5.94 s | 10.2 s | 1.7 |
| [knucleotide](knucleotide.ore) | counting pieces of text | 25,000,000 | 1.52 s | 7.49 s | 4.9 |
| [revcomp](revcomp.ore) | turning long texts around | 25,000,000 | 0.20 s | 0.27 s | 1.3 |
| [binarytrees](binarytrees.ore) | making and dropping many small objects | 21 | 4.63 s | 6.02 s | 1.3 |

Lower is better. Every answer was compared with the one from Python, and they are the same, byte for byte.

## How much there is to write

The Python programs above are written to be fast, and most of them are long because of that. So each one is counted here next to a short Python program that does the same in the plainest way.

| Program | Lines: ore | Short Python | Fast Python | Words and symbols: ore | Short Python | Fast Python |
|---|---|---|---|---|---|---|
| nbody | 46 | 55 | 89 | 693 | 724 | 907 |
| fannkuchredux | 16 | 21 | 85 | 237 | 190 | 710 |
| spectralnorm | 18 | 18 | 42 | 220 | 227 | 282 |
| mandelbrot | 8 | 15 | 59 | 207 | 183 | 426 |
| pidigits | 14 | 19 | 43 | 173 | 141 | 235 |
| regexredux | 14 | 15 | 37 | 327 | 321 | 385 |
| fasta | 27 | 39 | 162 | 388 | 407 | 1288 |
| knucleotide | 13 | 13 | 156 | 160 | 190 | 1502 |
| revcomp | 11 | 8 | 88 | 107 | 112 | 522 |
| binarytrees | 15 | 13 | 34 | 209 | 201 | 304 |
| all ten | 182 | 216 | 795 | 2721 | 2696 | 6561 |

- ore needs fewer lines than short Python, 182 against 216, and about as many words and symbols, 1 percent more. Line by line, ore is fuller.
- ore takes fewer words where the work is a chain of steps, as in `knucleotide` and `fasta`. Python takes fewer where one number is changed again and again, as in `pidigits` and `fannkuchredux`. ore has no loop that writes over a value, so an operation hands the new one on.
- The fast Python programs have four times as many lines as the ones in ore, and more than twice as many words and symbols.
- For everyday work the difference is larger. In [seven small tasks](../languages/README.md), such as listing files, opening an API, or a batch, ore takes 47 lines and 239 words and symbols. Python takes 74 and 605.
- Empty lines and notes are not counted. A word, a number, or a single symbol counts as one.

This is how long ore and the short Python programs take. The sizes are smaller, because short Python takes long:

| Program | Size | ore | Short Python |
|---|---|---|---|
| nbody | 500,000 | 0.65 s | 1.49 s |
| fannkuchredux | 9 | 0.03 s | 0.34 s |
| spectralnorm | 500 | 0.05 s | 0.62 s |
| mandelbrot | 1,000 | 0.04 s | 1.05 s |
| pidigits | 5,000 | 0.22 s | 0.57 s |
| regexredux | 5,000,000 | 0.89 s | 4.86 s |
| fasta | 2,500,000 | 0.61 s | 3.03 s |
| knucleotide | 250,000 | 0.04 s | 0.47 s |
| revcomp | 25,000,000 | 0.21 s | 0.99 s |
| binarytrees | 16 | 0.11 s | 0.62 s |

## Next to other languages

Five of the tasks were also measured in other languages. All numbers are seconds.

| Program | ore | Python | Erlang | Java | Go | Rust |
|---|---|---|---|---|---|---|
| fannkuchredux | 36.9 | 44.1 | 9.27 | 2.04 | 3.32 | 1.64 |
| fasta | 5.94 | 10.2 | 5.78 | 0.73 | 0.68 | 0.69 |
| knucleotide | 1.52 | 7.49 | more than 300 | 1.67 | 1.26 | 0.58 |
| revcomp | 0.20 | 0.27 | 41.1 | 0.24 | 0.09 | 0.08 |
| binarytrees | 4.63 | 6.02 | 0.97 | 0.78 | 2.13 | 0.24 |

## Memory

ore keeps a value until it is worth cleaning up, so it takes more memory than Python in nine of the ten. Where Python runs as several processes, the number is the largest one of them, not all together.

| Program | ore | Python |
|---|---|---|
| nbody | 34 MB | 17 MB |
| fannkuchredux | 73 MB | 23 MB |
| spectralnorm | 74 MB | 24 MB |
| mandelbrot | 347 MB | 23 MB |
| pidigits | 36 MB | 19 MB |
| regexredux | 656 MB | 550 MB |
| fasta | 229 MB | 1.2 GB |
| knucleotide | 941 MB | 277 MB |
| revcomp | 2.3 GB | 393 MB |
| binarytrees | 4.4 GB | 292 MB |

## How it was measured

- One Mac with an Apple M6 processor, 12 cores, on 2026-12-31. The programs ran one after another. Each one ran three times or more, except `nbody` in ore, which ran twice in its last version. The fastest run counts.
- The time is from starting the program to its end. For ore that includes turning the program into machine code, which happens every time.
- Python 3.15.2, Erlang 27, Java 21.0.6, Go 1.22.4, and Rust 1.75.0, with programs from the Benchmarks Game. There may be faster ones. The Python programs are among those that need nothing besides Python, which leaves out the ones with `numpy` and `gmpy2`. The Rust programs use libraries from outside. Python 3.15 starts new processes in another way than these programs were written for, so they were run with the old way, `fork`.
- ore uses all cores where the program says `each`. Most of the Python programs use several processes for the same reason. In `nbody`, `pidigits`, and `fasta`, ore uses one core.
- This is one computer and ten small programs. It says nothing about a whole app, where most of the time goes to waiting for a database or a network.

## Try it

```
bin/ore comparison/speed/nbody.ore planets run 1000
bin/ore comparison/speed/fannkuchredux.ore pancakes run 7
bin/ore comparison/speed/spectralnorm.ore matrix run 100
bin/ore comparison/speed/mandelbrot.ore picture run 200 > picture.pbm
bin/ore comparison/speed/pidigits.ore digits_of_pi run 30
bin/ore comparison/speed/binarytrees.ore trees run 10
bin/ore comparison/speed/fasta.ore dna run 1000 > dna.txt
bin/ore comparison/speed/knucleotide.ore counted begin < dna.txt
bin/ore comparison/speed/revcomp.ore strands begin < dna.txt
bin/ore comparison/speed/regexredux.ore genes begin < dna.txt
```
