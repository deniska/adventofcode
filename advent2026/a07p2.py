import re
import sys
from sympy import Symbol, symbols, solve

eqs = []

with open(sys.argv[1]) as f:
    for line in f:
        if m := re.match(r'(\w+) is at (\d+),(\d+)', line):
            eqs.append(Symbol(f'{m[1]}_x') - int(m[2]))
            eqs.append(Symbol(f'{m[1]}_y') - int(m[3]))
        elif m := re.match(r'(\w+) is ([-+]\d+),([-+]\d+) from (\w+)', line):
            eqs.append(Symbol(f'{m[1]}_x') - int(m[2]) - Symbol(f'{m[4]}_x'))
            eqs.append(Symbol(f'{m[1]}_y') - int(m[3]) - Symbol(f'{m[4]}_y'))
        elif m := re.match(r'(\w+) is between (\w+) and (\w+)', line):
            eqs.append(
                Symbol(f'{m[1]}_x') - (Symbol(f'{m[2]}_x') + Symbol(f'{m[3]}_x'))/2
            )
            eqs.append(
                Symbol(f'{m[1]}_y') - (Symbol(f'{m[2]}_y') + Symbol(f'{m[3]}_y'))/2
            )

s = solve(eqs, dict=True)[0]
SHOVEL_x, SHOVEL_y, X_x, X_y = symbols('SHOVEL_x SHOVEL_y X_x X_y')
print(f'{s[SHOVEL_x]},{s[SHOVEL_y]}')
print(f'{s[X_x]},{s[X_y]}')
