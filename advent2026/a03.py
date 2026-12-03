import sys

trees = set()

with open(sys.argv[1]) as f:
    for y, line in enumerate(f):
        line = line.strip()
        for x, c in enumerate(line):
            if c == '#':
                trees.add((x, y))

max_x = x
max_y = y

p1 = 0
for x, y in trees:
    for s in range(1, min(max_x - x, max_y - y) + 1):
        if (x + s, y) in trees and (x, y + s) in trees and (x + s, y + s) in trees:
            p1 += 1
print(p1)

squares = set()
for x1, y1 in trees:
    for x2, y2 in trees:
        if (x1, y1) == (x2, y2):
            continue
        dx = x2 - x1
        dy = y2 - y1
        if (x1 - dy, y1 + dx) in trees and (x2 - dy, y2 + dx) in trees:
            squares.add(tuple(sorted([(x1, y1), (x2, y2), (x1 - dy, y1 + dx), (x2 - dy, y2 + dx)])))
print(len(squares))
