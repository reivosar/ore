import sys

n = int(sys.argv[1])
i = k = total = 0
top = under = 1
while i < n:
    k += 1
    odd = k * 2 + 1
    total = (total + top * 2) * odd
    under *= odd
    top *= k
    if top > total:
        continue
    d = (top * 3 + total) // under
    if d != (top * 4 + total) // under:
        continue
    i += 1
    print(d, end=f"\t:{i}\n" if i % 10 == 0 else "")
    total = (total - under * d) * 10
    top *= 10
