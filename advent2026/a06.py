import sys
import math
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

def coords(start, flip):
    a, b = conns[start]
    if flip:
        a, b = b, a
    ret = {
        (0, 0): start,
        (0, 1): a,
        (1, 0): b,
    }
    # too lazy to think
    to_check = set()
    size = int(math.sqrt(len(conns)))
    for y in range(size):
        for x in range(size):
            to_check.add((x, y))
    to_check -= ret.keys()
    while to_check:
        new = set()
        for x, y in to_check:
            sets = []
            for dx, dy in [(-1, 0), (0, -1)]:
                if known := ret.get((x+dx, y+dy)):
                    sets.append(conns[known])
            if len(sets) > 0:
                s = set.intersection(*sets)
                s -= set(ret.values())
                if len(s) == 1:
                    new.add((x, y))
                    ret[x, y] = next(iter(s))
        to_check -= new
    return {v: k for k, v in ret.items()}

known = {1: (47,30), 2: (29,59), 3: (56,35)}
check = 2026

if len(conns) == 9:
    known = {1: (11,20), 2: (10,22), 3: (12,20)}
    check = 7

for corner in corners:
    for flip in (False, True):
        c = coords(corner, flip)
        ox = c[1][0] - known[1][0]
        oy = c[1][1] - known[1][1]
        if (c[2][0] - ox, c[2][1] - oy) == known[2] and (c[3][0] - ox, c[3][1] - oy) == known[3]:
            print(','.join([str(c[check][0] - ox), str(c[check][1] - oy)]))
