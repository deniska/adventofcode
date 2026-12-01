import sys
import collections

c = collections.Counter()

with open(sys.argv[1]) as f:
    for line in f:
        c[int(line.strip())] += 1

d = [k for (k, v) in c.most_common()]

p1 = d[0] * d[1] * d[2]
print(p1)

p2 = d[-1] * d[-2] * d[-3]
print(p2)
