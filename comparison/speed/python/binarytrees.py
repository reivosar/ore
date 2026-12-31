import sys

def grow(depth):
    return (grow(depth - 1), grow(depth - 1)) if depth else (None, None)

def count(tree):
    left, right = tree
    return 1 + count(left) + count(right) if left else 1

n = max(6, int(sys.argv[1]))
print(f"stretch tree of depth {n + 1}\t check: {count(grow(n + 1))}")
long = grow(n)
for depth in range(4, n + 1, 2):
    times = 2 ** (n - depth + 4)
    print(f"{times}\t trees of depth {depth}\t check: {sum(count(grow(depth)) for _ in range(times))}")
print(f"long lived tree of depth {n}\t check: {count(long)}")
