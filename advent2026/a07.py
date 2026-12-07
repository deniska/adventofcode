import re
import sys

prog = []

backprop = {}

with open(sys.argv[1]) as f:
    for line in f:
        if m := re.match(r'(\w+) is at (\d+),(\d+)', line):
            prog.append(f'def {m[1]}(): return ({m[2]}, {m[3]})')
        elif m := re.match(r'(\w+) is ([-+]\d+),([-+]\d+) from (\w+)', line):
            prog.append(f'def {m[1]}():\n a = {m[4]}()\n return (a[0]{m[2]}, a[1]{m[3]})')
        elif m := re.match(r'(\w+) is between (\w+) and (\w+)', line):
            prog.append(f'def {m[1]}():\n a = {m[2]}()\n b = {m[3]}()\n return (a[0]+b[0])//2, (a[1]+b[1])//2')

d = {}
exec('\n'.join(prog), globals=d)
shovel = d['SHOVEL']()
print(f'{shovel[0]},{shovel[1]}')
