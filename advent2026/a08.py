import sys

with open(sys.argv[1]) as f:
    d = f.read().split()

seed = d[1]
pw_start = int(d[4])
pw_len = int(d[7])

pw = bytearray(seed.encode('ascii'))
s = 0
while len(pw) < pw_start + pw_len:
    pw += pw[s:s+s+1][::-1]
    s += 1

print(pw[pw_start-1:pw_start+pw_len-1].decode('ascii'))
