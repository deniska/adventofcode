import sys
import itertools


def main():
    with open(sys.argv[1]) as f:
        d = f.read().split()
    d = [o.strip('][') for o in d]
    ops = [Nop()]
    for s in d:
        if s == 'bksp':
            ops.append(Bksp())
        elif s == 'oct':
            ops.append(Oct())
        elif s[0] == '*':
            ops.append(Mul(int(s[1:])))
        elif s[0] == '/':
            ops.append(Div(int(s[1:])))
        elif '->' in s:
            a, b = s.split('->')
            ops.append(Replace(int(a), int(b)))
        else:
            ops.append(Append(int(s)))
    nums = set()
    for q in itertools.product(ops, repeat=3):
        n = 0
        for p in q:
            n = p.do(n)
        nums.add(n)
    print(sum(nums))

    nums = {0}
    nums_to_try = {0}
    del ops[0]
    while nums_to_try:
        next_nums = set()
        for num in nums_to_try:
            for op in ops:
                n = op.do(num)
                if n > 9999 or n in nums:
                    continue
                next_nums.add(op.do(num))
        nums_to_try = next_nums
        nums |= next_nums
    print(sum(nums))


class Nop:
    def do(self, n):
        return n

class Replace:
    def __init__(self, f, t):
        self.f = str(f)
        self.t = str(t)

    def do(self, n):
        return int(str(n).replace(self.f, self.t))

class Append:
    def __init__(self, a):
        self.a = a

    def do(self, n):
        if n == 0:
            return self.a
        return n*10 + self.a

class Div:
    def __init__(self, a):
        self.a = a

    def do(self, n):
        return n // self.a

class Mul:
    def __init__(self, a):
        self.a = a

    def do(self, n):
        return n * self.a

class Bksp:
    def do(self, n):
        if n < 10:
            return 0
        return n // 10

class Oct:
    def do(self, n):
        return int(f'{n:o}')


if __name__ == '__main__':
    main()
