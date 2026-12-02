import sys
import collections

dists = {c: i for (i, c) in enumerate('roygbv')}

fname = sys.argv[1]
if set(fname) <= set(dists.keys()):
    prog = fname
else:
    with open(sys.argv[1]) as f:
        prog = f.read().strip()

def dist(cur, c):
    d = (dists[c] - cur) % len(dists)
    if d == 0:
        d += len(dists)
    return d

p1 = 0
for c in prog:
    p1 += dist(p1, c)
print(p1)

p2 = 0
counts = collections.Counter(prog)
while sum(counts.values()) > 0:
    d, c = max((dist(p2, c), c) for c in [c for (c, v) in counts.items() if v > 0])
    counts[c] -= 1
    p2 += d
print(p2)
