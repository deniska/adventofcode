import re
import sys
import itertools

s = {'bksp': 'n//10', 'oct': "int(f'{{n:o}}')", '*': 'n*{}', '/': 'n//{}',
     '->': 'int(str(n).replace("{}", "{}"))', '': 'n*10+{0} if n else {0}'}

with open(sys.argv[1]) as f:
    d = f.read().split()

ops = [lambda n:n] + [
    eval(('lambda n:' + s[re.sub(r'\d+', '', o.strip(']['))]).format(*re.findall(r'\d+', o))
    for o in d.split()
]

nums = set()
for q in itertools.product(ops, repeat=3):
    n = 0
    for p in q:
        n = p(n)
    nums.add(n)
print(sum(nums))

nums = {0}
nums_to_try = {0}
del ops[0]
while nums_to_try:
    next_nums = set()
    for num in nums_to_try:
        for op in ops:
            n = op(num)
            if n > 9999 or n in nums:
                continue
            next_nums.add(n)
    nums_to_try = next_nums
    nums |= next_nums
print(sum(nums))
