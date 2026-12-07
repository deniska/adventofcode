import sys
import collections

conns = collections.defaultdict(set)

with open(sys.argv[1]) as f:
    for line in f:
        a, b = line.strip().split('-')
        a = int(a)
        c = [int(q) for q in b.split(',')]
        for d in c:
            conns[a].add(d)
            conns[d].add(a)

def dists(start):
    ret = {}
    d = 0
    checked = set()
    to_check = {start}
    while to_check:
        next_check = set()
        for p in to_check:
            ret[p] = d
            for c in conns[p]:
                if c not in checked:
                    next_check.add(c)
        checked |= to_check
        to_check = next_check
        d += 1
    return ret

corners = [c for c in conns if len(conns[c]) == 2]
corner_dists = [dists(c) for c in corners]
middle_dist = max(corner_dists[0].values()) // 2

candidates = [{k for (k, v) in c.items() if v == middle_dist} for c in corner_dists]
middle = next(iter(set.intersection(*candidates)))
print(middle)
