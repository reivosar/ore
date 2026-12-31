import sys
from math import sqrt

def at_place(i, j):
    return 1 / ((i + j) * (i + j + 1) / 2 + i + 1)

def times(u):
    return [sum(at_place(i, j) * x for j, x in enumerate(u)) for i in range(len(u))]

def turned(u):
    return [sum(at_place(j, i) * x for j, x in enumerate(u)) for i in range(len(u))]

def both(u):
    return turned(times(u))

def dot(a, b):
    return sum(x * y for x, y in zip(a, b))

u = [1] * int(sys.argv[1])
for _ in range(9):
    u = both(both(u))
v = both(u)
w = both(v)
print(f"{sqrt(dot(w, v) / dot(v, v)):.9f}")
