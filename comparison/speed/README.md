# ore and Python: ten standard programs

**ore takes less time and less memory than Python in all ten.** It is well behind Rust and Go.

| Program | What it does | Time: ore | Python | Memory: ore | Python |
|---|---|---|---|---|---|
| [nbody](nbody.ore) | planets pulling at each other | 69.8 s | 97.3 s | 14 MB | 18 MB |
| [fannkuchredux](fannkuchredux.ore) | every order of 12 things, turned over from the front | 26.4 s | 41.8 s | 18 MB | 131 MB |
| [spectralnorm](spectralnorm.ore) | a very large table times a list, again and again | 2.42 s | 25.8 s | 18 MB | 69 MB |
| [mandelbrot](mandelbrot.ore) | a picture of 16,000 by 16,000 points | 9.55 s | 27.3 s | 37 MB | 135 MB |
| [pidigits](pidigits.ore) | 10,000 digits of pi | 0.91 s | 2.35 s | 15 MB | 19 MB |
| [regexredux](regexredux.ore) | finding and replacing with patterns | 0.85 s | 1.90 s | 424 MB | 1,115 MB |
| [fasta](fasta.ore) | writing long made-up DNA | 5.88 s | 10.1 s | 133 MB | 1,419 MB |
| [knucleotide](knucleotide.ore) | counting pieces of text | 1.47 s | 6.75 s | 557 MB | 1,289 MB |
| [revcomp](revcomp.ore) | turning long texts around | 0.22 s | 0.26 s | 521 MB | 735 MB |
| [binarytrees](binarytrees.ore) | making and dropping many small objects | 3.38 s | 5.56 s | 1,156 MB | 1,186 MB |

- The tasks are those of [The Computer Language Benchmarks Game](https://benchmarksgame-team.pages.debian.net/benchmarksgame/). The Python programs are fast ones from there. Every answer is the same as Python's, byte for byte.
- Memory is the most that was in use at one moment. ore is one process that uses all cores. Most of the Python programs start several processes, and those are added up. What they share is counted in each of them.
- The largest single process of Python takes less than all of ore in 4 of the ten: `mandelbrot`, `knucleotide`, `revcomp`, `binarytrees`.

## How much there is to write

Lines, without empty ones and notes. The [short Python programs](python) do the same in the plainest way. The fast ones above have 795 lines in all.

| Program | ore | Short Python |
|---|---|---|
| nbody | 45 | 55 |
| fannkuchredux | 16 | 21 |
| spectralnorm | 17 | 13 |
| mandelbrot | 11 | 15 |
| pidigits | 18 | 19 |
| regexredux | 14 | 15 |
| fasta | 27 | 33 |
| knucleotide | 13 | 13 |
| revcomp | 11 | 8 |
| binarytrees | 15 | 13 |
| all ten | 187 | 205 |

## Next to other languages

Seconds, for five of the tasks.

| Program | ore | Python | Erlang | Java | Go | Rust |
|---|---|---|---|---|---|---|
| fannkuchredux | 26.4 | 41.8 | 9.27 | 2.04 | 3.32 | 1.64 |
| fasta | 5.88 | 10.1 | 5.78 | 0.73 | 0.68 | 0.69 |
| knucleotide | 1.47 | 6.75 | more than 300 | 1.67 | 1.26 | 0.58 |
| revcomp | 0.22 | 0.26 | 41.1 | 0.24 | 0.09 | 0.08 |
| binarytrees | 3.38 | 5.56 | 0.97 | 0.78 | 2.13 | 0.24 |

## How it was measured

- One Mac with an Apple M6 processor and 12 cores. ore and Python on 2027-01-02, the others on 2026-12-31.
- The programs ran one after another. The fastest run counts, and the run that took the most memory. Short programs ran three times or more. In ore, `fannkuchredux` and `nbody` ran twice. In Python, these two, `spectralnorm`, and `mandelbrot` ran once.
- Other programs were open and took part of the processor, for ore and for Python.
- The time includes starting the program. For ore that includes turning it into machine code.
- Python 3.15.2, Erlang 27, Java 21.0.6, Go 1.22.4, and Rust 1.75.0. The Python programs need nothing besides Python, which leaves out those with `numpy` and `gmpy2`. Python starts its processes with `fork`, as these programs expect.
- These are ten small programs on one computer. They say nothing about a whole app, which mostly waits for a database or a network.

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
