import sys

ALU = (
    "GGCCGGGCGCGGTGGCTCACGCCTGTAATCCCAGCACTTTGG" "GAGGCCGAGGCGGGCGGATCACCTGAGGTCAGGAGTTCGAGA"
    "CCAGCCTGGCCAACATGGTGAAACCCCGTCTCTACTAAAAAT" "ACAAAAATTAGCCGGGCGTGGTGGCGCGCGCCTGTAATCCCA"
    "GCTACTCGGGAGGCTGAGGCAGGAGAATCGCTTGAACCCGGG" "AGGCGGAGGTTGCAGTGAGCCGAGATCGCGCCACTGCACTCC"
    "AGCCTGGGCGACAGAGCGAGACTCCGTCTCAAAAA"
)
IUB = {"a": 0.27, "c": 0.12, "g": 0.12, "t": 0.27, "B": 0.02, "D": 0.02, "H": 0.02, "K": 0.02, "M": 0.02, "N": 0.02, "R": 0.02, "S": 0.02, "V": 0.02, "W": 0.02, "Y": 0.02}
HUMAN = {"a": 0.3029549426680, "c": 0.1979883004921, "g": 0.1975473066391, "t": 0.3015094502008}

seed = 42

def repeated(n):
    twice = ALU + ALU
    at = 0
    while n > 0:
        size = min(n, 60)
        print(twice[at:at + size])
        at = (at + size) % len(ALU)
        n -= size

def chosen(chances, n):
    global seed
    upto = []
    total = 0
    for letter, p in chances.items():
        total += p * 139968
        upto.append((letter, total))
    while n > 0:
        line = ""
        for _ in range(min(n, 60)):
            seed = (seed * 3877 + 29573) % 139968
            line += next(letter for letter, most in upto if seed < most)
        print(line)
        n -= 60

n = int(sys.argv[1])
print(">ONE Homo sapiens alu")
repeated(n * 2)
print(">TWO IUB ambiguity codes")
chosen(IUB, n * 3)
print(">THREE Homo sapiens frequency")
chosen(HUMAN, n * 5)
