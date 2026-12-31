import re,sys
def n(s):
    t=re.findall(r"\w+|[^\w\s]",s); return sum(1 for l in s.splitlines() if l.strip()),len(t)
label=sys.argv[1]; s="\n".join(open(f).read() for f in sys.argv[2:])
strip=lambda s:"\n".join(l for l in s.splitlines() if not re.match(r"\s*(#|//) (BEGIN|END) finish",l))
crud=re.sub(r"[ \t]*(#|//) BEGIN finish.*?(#|//) END finish[^\n]*\n?","",s,flags=re.S)
a,b=n(crud),n(strip(s)); print(f"COUNT {label:12} crud: {a[0]} lines {a[1]} tokens | with finish: {b[0]} lines {b[1]} tokens (+{b[1]-a[1]})")
