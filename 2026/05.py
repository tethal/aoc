from itertools import product
from functools import reduce
import sys

def parse(line):

    def parse_button(button):
        if button == '[oct]':
            return lambda x: oct(int(x))[2:]
        if button == '[bksp]':
            return lambda x: x[:-1] if len(x) > 1 else '0'
        if '->' in button:
            return lambda x: x.replace(*button[1:-1].split('->'))
        if button[1] == '*':
            return lambda x: str(int(x) * int(button[2:-1]))
        if button[1] == '/':
            return lambda x: str(int(x) // int(button[2:-1]))
        else:
            return lambda x: button[1:-1] if x == '0' else x + button[1:-1]

    return list(map(parse_button, line.split()))


def part1(src):
    return sum(set(int(reduce(lambda v, b: b(v), s, '0')) for s in product(parse(src), repeat=3)))

def part2(src):
    seen = set()
    buttons = parse(src)

    def solve(value):
        if value in seen or len(value) > 4:
            return
        seen.add(value)
        for button in buttons:
            solve(button(value))
    
    solve('0')
    return sum(int(value) for value in seen)


SAMPLE = """[9] [*9] [/2] [1->9] [oct] [bksp]"""


sys.setrecursionlimit(10000)

assert part1(SAMPLE) == 4268
assert part2(SAMPLE) == 35332647

with open('in/05.txt', 'rt') as f:
    data = f.read().strip()

print(part1(data))
print(part2(data))
