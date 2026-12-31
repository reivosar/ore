import sys

PAIRS = str.maketrans("ACGTUMRWSYKVHDBNacgtumrwsykvhdbn", "TGCAAKYWSRMBDHVNTGCAAKYWSRMBDHVN")

for part in sys.stdin.read().split(">")[1:]:
    name, letters = part.split("\n", 1)
    letters = letters.replace("\n", "").translate(PAIRS)[::-1]
    print(">" + name)
    for i in range(0, len(letters), 60):
        print(letters[i:i + 60])
