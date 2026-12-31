# Ten standard programs, and how long they take

These are the ten tasks of [The Computer Language Benchmarks Game](https://benchmarksgame-team.pages.debian.net/benchmarksgame/). The rules, the input, and the right answers are theirs. The ore programs in this folder were written for this page.

**ore is faster than Python in nine of the ten, and a little slower in one.** It is well behind Rust, Go, and Java in most of them.

| Program | What it does | Size | ore | Python | Python / ore |
|---|---|---|---|---|---|
| [nbody](nbody.ore) | planets pulling at each other | 50,000,000 | 70.9 s | 100.8 s | 1.4 |
| [fannkuchredux](fannkuchredux.ore) | turning over the front of a list, for every order of 12 things | 12 | 38.7 s | 44.1 s | 1.1 |
| [spectralnorm](spectralnorm.ore) | a very large table times a list, again and again | 5,500 | 1.81 s | 24.4 s | 13.4 |
| [mandelbrot](mandelbrot.ore) | a picture of 16,000 by 16,000 points | 16,000 | 7.30 s | 27.4 s | 3.8 |
| [pidigits](pidigits.ore) | digits of pi, with very long whole numbers | 10,000 | 0.72 s | 2.54 s | 3.5 |
| [regexredux](regexredux.ore) | finding and replacing with patterns | 5,000,000 | 0.87 s | 2.00 s | 2.3 |
| [fasta](fasta.ore) | writing long made-up DNA | 25,000,000 | 5.93 s | 10.2 s | 1.7 |
| [knucleotide](knucleotide.ore) | counting pieces of text | 25,000,000 | 1.61 s | 7.49 s | 4.7 |
| [revcomp](revcomp.ore) | turning long texts around | 25,000,000 | 0.28 s | 0.27 s | 1.0 |
| [binarytrees](binarytrees.ore) | making and dropping many small objects | 21 | 3.16 s | 6.02 s | 1.9 |

Lower is better. Every answer was compared with the one from Python, and they are the same, byte for byte.

## Next to other languages

Five of the tasks were also measured in other languages. All numbers are seconds.

| Program | ore | Python | Erlang | Java | Go | Rust |
|---|---|---|---|---|---|---|
| fannkuchredux | 38.7 | 44.1 | 9.27 | 2.04 | 3.32 | 1.64 |
| fasta | 5.93 | 10.2 | 5.78 | 0.73 | 0.68 | 0.69 |
| knucleotide | 1.61 | 7.49 | more than 300 | 1.67 | 1.26 | 0.58 |
| revcomp | 0.28 | 0.27 | 41.1 | 0.24 | 0.09 | 0.08 |
| binarytrees | 3.16 | 6.02 | 0.97 | 0.78 | 2.13 | 0.24 |

## Memory

ore keeps a value until it is worth cleaning up, so it takes more memory than Python in nine of the ten. Where Python runs as several processes, the number is the largest one of them, not all together.

| Program | ore | Python |
|---|---|---|
| nbody | 35 MB | 17 MB |
| fannkuchredux | 73 MB | 23 MB |
| spectralnorm | 74 MB | 24 MB |
| mandelbrot | 319 MB | 23 MB |
| pidigits | 37 MB | 19 MB |
| regexredux | 657 MB | 550 MB |
| fasta | 35 MB | 1.2 GB |
| knucleotide | 942 MB | 277 MB |
| revcomp | 2.2 GB | 393 MB |
| binarytrees | 3.8 GB | 292 MB |

## How it was measured

- One Mac with an Apple M6 processor, 12 cores, on 2026-12-31. The programs ran one after another. Each one ran at least three times, and the fastest run counts.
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
