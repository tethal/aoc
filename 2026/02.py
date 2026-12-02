from collections import Counter
from itertools import pairwise

M = dict((k, v) for v, k in enumerate("roygbv"))

def part1(src):
    return sum((M[b] - M[a] - 1) % 6 + 1 for a, b in pairwise("r" + src))

def part2(src):
    c = Counter(src)
    return part1("".join(ch * c[ch] for ch in "rvbgyo"))


assert part1("obbvb") == 16
assert part1("roygbv") == 11
assert part1("vbgyor") == 30
assert part1("vvvvvv") == 35
assert part2("rybryb") == 32
assert part2("vrvbvg") == 33
assert part2("groovyyoyo") == 55
assert part2("roygbvroygbvroygbv") == 103


with open('in/02.txt', 'rt') as f:
    data = f.read().strip()

print(part1(data))
print(part2(data))
