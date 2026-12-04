import sys

with open(sys.argv[1]) as f:
    codes = f.read().split()

def period_length(code):
    for plen in range(1, len(code) + 1):
        syms = {i: set() for i in range(plen)}
        for i, c in enumerate(code):
            if c != '?':
                syms[i % plen].add(c)
        if all(len(s) <= 1 for s in syms.values()):
            return plen

p1 = sum(period_length(code) for code in codes)
print(p1)

p2 = period_length(''.join(codes))
print(p2)
