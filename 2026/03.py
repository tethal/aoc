from itertools import combinations


def part1(src):
    grid = [line for line in src.strip().splitlines()]
    w = len(grid[0])
    h = len(grid)
    squares = 0
    for y, line in enumerate(grid):
        for x, char in enumerate(line):
            if char == '#':
                for i in range(1, min(w - x, h - y)):
                    if grid[y][x + i] == '#' and grid[y + i][x] == '#' and grid[y + i][x + i] == '#':
                        squares += 1
    return squares

def part2(src):
    grid = {(x, y) for y, line in enumerate(src.strip().splitlines()) for x, char in enumerate(line) if char == '#'}
    squares = set()
    for (x1, y1), (x2, y2) in combinations(grid, 2):
        dx = x2 - x1
        dy = y2 - y1
        if (x1 + dy, y1 - dx) in grid and (x2 + dy, y2 - dx) in grid:
            squares.add(frozenset([(x1, y1), (x2, y2), (x1 + dy, y1 - dx), (x2 + dy, y2 - dx)]))
    return len(squares)


assert 2 == part1("""
#...#..
.......
..#...#
.......
#...#..
.......
..#...#
""")

assert 30 == part1("""
#####
#####
#####
#####
#####
""")

assert 1 == part2("""
#...#
.....
.....
.....
#...#
""")

assert 1 == part2("""
.#...
....#
.....
#....
...#.
""")

assert 1 == part2("""
....#..
.......
#......
.......
......#
.......
..#....
""")

assert 196 == part2("""
#######
#######
#######
#######
#######
#######
#######
""")

with open('in/03.txt', 'rt') as f:
    data = f.read().strip()

print(part1(data))
print(part2(data))
