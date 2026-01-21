import sys

dat = {
    'children': 3,
    'cats': 7,
    'samoyeds': 2,
    'pomeranians': 3,
    'akitas': 0,
    'vizslas': 0,
    'goldfish': 5,
    'trees': 3,
    'cars': 2,
    'perfumes': 1,
}

sues = []

with open(sys.argv[1]) as f:
    for line in f:
        line = line.strip()
        _, _, lst = line.partition(': ')
        lst = lst.split(', ')
        sue = {}
        for el in lst:
            name, _, cnt = el.partition(': ')
            cnt = int(cnt)
            sue[name] = cnt
        sues.append(sue)

for p1, sue in enumerate(sues, start=1):
    for name, cnt in sue.items():
        if dat[name] != cnt:
            break
    else:
        break
else:
    exit('part 1 fail')

print(p1)

greater = {'cats', 'trees'}
less = {'pomeranians', 'goldfish'}
not_equal = greater | less

for p2, sue in enumerate(sues, start=1):
    for name, cnt in sue.items():
        if name in greater and dat[name] >= cnt:
            break
        if name in less and dat[name] <= cnt:
            break
        if name not in not_equal and dat[name] != cnt:
            break
    else:
        break
else:
    exit('part 2 fail')

print(p2)
