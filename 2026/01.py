from collections import Counter
from itertools import islice
from math import prod

def parse(src):
    return list(Counter([int(line) for line in src.splitlines()]).most_common())

def part1(src):
    return prod(x for x, _ in parse(src)[:3])

def part2(src):
    return prod(x for x, _ in parse(src)[:-4:-1])



SAMPLE = """\
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""

assert part1(SAMPLE) == 186276
assert part2(SAMPLE) == 193050

with open('in/01.txt', 'rt') as f:
    data = f.read()

print(part1(data))
print(part2(data))
