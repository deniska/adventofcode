import sys

code = []

with open(sys.argv[1]) as f:
    for line in f:
        line = line.strip()
        if 'if' in line:
            line += ' else acc'
        code.append(line)

g = {'acc': 2026}
exec('\n'.join(code), globals=g)
print(g['acc'])
