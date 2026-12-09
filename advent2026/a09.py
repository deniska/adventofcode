import sys

board = {}

with open(sys.argv[1]) as f:
    for y, line in enumerate(f):
        for x, c in enumerate(line.strip()):
            board[x, y] = c

width = x + 1
height = y + 1

matches = {
    # right up left down
    (True, False, True, False): '-',
    (False, True, False, True): '|',
    (True, False, False, True): 'F',
    (False, False, True, True): '7',
    (True, True, False, False): 'L',
    (False, True, True, False): 'J',
}

while True:
    changed = False
    for (x, y), c in board.items():
        if c != '.':
            continue
        for q in ('', '.'):
            can_go_right = board.get((x + 1, y), '#') in '-7J' + q
            can_go_up = board.get((x, y - 1), '#') in '|F7' + q
            can_go_left = board.get((x - 1, y), '#') in '-FL' + q
            can_go_down = board.get((x, y + 1), '#') in '|JL' + q
            new = matches.get((can_go_right, can_go_up, can_go_left, can_go_down))
            if new:
                board[x, y] = new
                changed = True
    if not changed:
        break

def print_board():
    for y in range(height):
        for x in range(width):
            print(board[x, y], end='')
        print()
#print_board()

print_times = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}

p1 = 0
for (x, y), c in board.items():
    if c not in print_times:
        continue
    p1 += print_times[c] * (1 + y + x * 1000)
print(p1)
