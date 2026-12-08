import sys
import math

with open(sys.argv[1]) as f:
    d = f.read().split()

seed = d[1]
pw_start = int(d[4])
pw_len = int(d[7])

def getc(pos):
    assert pos >= 0
    if pos < len(seed):
        return seed[pos]
    # pos = (1 + n) * n / 2
    # pos*2 = n + n**2
    # n**2 + n - 2*pos = 0
    # n = (sqrt(1 + 8*pos) - 1) / 2
    n = int(((math.sqrt(1 + 8*(pos-len(seed))) - 1) / 2))
    sp = (1 + n) * n // 2 + len(seed)
    return getc(n+n-pos+sp)

print(''.join(getc(i) for i in range(pw_start - 1, pw_start - 1 + pw_len)))
pw_start += 100000000000000
print(''.join(getc(i) for i in range(pw_start - 1, pw_start - 1 + pw_len)))
