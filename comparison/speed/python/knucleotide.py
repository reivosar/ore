import sys
from collections import Counter

dna = "".join(sys.stdin.read().split(">THREE")[-1].splitlines()[1:]).upper()

def counts(k):
    return Counter(dna[i:i + k] for i in range(len(dna) - k + 1))

for k in 1, 2:
    all = counts(k)
    for name, n in sorted(all.items(), key=lambda x: (-x[1], x[0])):
        print(f"{name} {n * 100 / all.total():.3f}")
    print()
for k in 3, 4, 6, 12, 18:
    word = "GGTATTTTAATTTATAGT"[:k]
    print(f"{counts(k)[word]}\t{word}")
