import sys

def stays(c):
    z = 0
    for _ in range(50):
        z = z * z + c
        if abs(z) > 2:
            return False
    return True

n = int(sys.argv[1])
out = sys.stdout.buffer
out.write(f"P4\n{n} {n}\n".encode())
for y in range(n):
    row = [stays(complex(2 * x / n - 1.5, 2 * y / n - 1)) for x in range(n)]
    row += [False] * (-n % 8)
    out.write(bytes(sum(bit << (7 - i) for i, bit in enumerate(row[x:x + 8])) for x in range(0, len(row), 8)))
