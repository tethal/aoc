from collections import defaultdict
from functools import cache
from z3 import Real, Solver

def parse(src):
    rules = []
    for line in src.splitlines():
        if ' is at ' in line:
            name, coords = line.split(' is at ')
            x, y = map(int, coords.split(','))
            rules.append((name, ('AT', x, y)))
        elif ' is between ' in line:
            name, rest = line.split(' is between ')
            a, b = rest.split(' and ')
            rules.append((name, ('BETWEEN', a, b)))
        else:
            name, rest = line.split(' is ')
            coords, ref = rest.split(' from ')
            dx, dy = map(int, coords.split(','))
            rules.append((name, ('RELATIVE', dx, dy, ref)))
    return rules

def solve(d, cache, target):
    if target in cache:
        return cache[target]
    if target not in d:
        return None, None
    match d[target]:
        case ('AT', x, y):
            pass
        case ('BETWEEN', a, b):
            xa, ya = solve(d, cache, a)
            xb, yb = solve(d, cache, b)
            if xa is None or xb is None:
                return None, None
            x = (xa + xb) // 2
            y = (ya + yb) // 2
        case ('RELATIVE', dx, dy, ref):
            xr, yr = solve(d, cache, ref)
            if xr is None:
                return None, None
            x = xr + dx
            y = yr + dy
    cache[target] = (x, y)
    return x, y



def part1(src):
    x, y = solve(dict(parse(src)), {}, 'SHOVEL')
    return f"{x},{y}"


def part2(src):
    @cache
    def point(name):
        return Real(f"{name}_x"), Real(f"{name}_y")

    solver = Solver()
    for name, rule in parse(src):
        x, y = point(name)
        match rule:
            case ("AT", px, py):
                solver.add(x == px, y == py)
            case ("RELATIVE", dx, dy, ref):
                rx, ry = point(ref)
                solver.add(x == rx + dx, y == ry + dy)
            case ("BETWEEN", a, b):
                ax, ay = point(a)
                bx, by = point(b)
                solver.add(2 * x == ax + bx, 2 * y == ay + by)

    solver.check()
    model = solver.model()
    x, y = point("X")
    return f"{model.eval(x)},{model.eval(y)}"


SAMPLE = """\
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
"""

assert part1(SAMPLE) == '10185,13797'

with open('in/07.txt', 'rt') as f:
    data = f.read().strip()

print(part1(data))
print(part2(data))
