import sys
from math import sqrt

def at_place(i, j):
    return 1 / ((i + j) * (i + j + 1) / 2 + i + 1)

def times(u):
    return [sum(at_place(i, j) * x for j, x in enumerate(u)) for i in range(len(u))]

def turned(u):
    return [sum(at_place(j, i) * x for j, x in enumerate(u)) for i in range(len(u))]

v = [1] * int(sys.argv[1])
for _ in range(19):
    v = turned(times(v))
w = turned(times(v))
print(f"{sqrt(sum(x * y for x, y in zip(w, v)) / sum(y * y for y in v)):.9f}")
