import re
import sys

VARIANTS = [
    "agggtaaa|tttaccct", "[cgt]gggtaaa|tttaccc[acg]", "a[act]ggtaaa|tttacc[agt]t", "ag[act]gtaaa|tttac[agt]ct", "agg[act]taaa|ttta[agt]cct",
    "aggg[acg]aaa|ttt[cgt]ccct", "agggt[cgt]aa|tt[acg]accct", "agggta[cgt]a|t[acg]taccct", "agggtaa[cgt]|[acg]ttaccct",
]
CHANGES = [("tHa[Nt]", "<4>"), ("aND|caN|Ha[DS]|WaS", "<3>"), ("a[NSt]|BY", "<2>"), ("<[^>]*>", "|"), (r"\|[^|][^|]*\|", "-")]

given = sys.stdin.read()
dna = re.sub(">.*\n|\n", "", given)
for v in VARIANTS:
    print(v, len(re.findall(v, dna)))
end = dna
for old, new in CHANGES:
    end = re.sub(old, new, end)
print(f"\n{len(given)}\n{len(dna)}\n{len(end)}")
