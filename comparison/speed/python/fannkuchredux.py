import sys

def flips(p):
    n = 0
    while p[0] != 1:
        k = p[0]
        p = p[:k][::-1] + p[k:]
        n += 1
    return n

def orders(p, k):
    if k == 1:
        yield p
    else:
        for i in range(k):
            yield from orders(p[i:k] + p[:i] + p[k:], k - 1)

n = int(sys.argv[1])
most = total = 0
for i, p in enumerate(orders(list(range(1, n + 1)), n)):
    f = flips(p)
    most = max(most, f)
    total += -f if i % 2 else f
print(f"{total}\nPfannkuchen({n}) = {most}")
