from itertools import product
from functools import reduce
import sys
from collections import defaultdict

def parse(src):
    edges = defaultdict(set)
    for line in src.splitlines():
        left, right = line.split('-')
        vs = right.split(',')
        for v in vs:
            edges[left].add(v)
            edges[v].add(left)

    return edges


def build_grid(src):
    edges = parse(src)
    vertices = defaultdict(set)         # group vertices by their order
    for v, adj in edges.items():
        vertices[len(adj)].add(v)

    assert len(vertices[2]) == 4        # assume four corners
    w = len(vertices[3])
    assert len(vertices[3]) % 4 == 0    # assume edge vertices are divisible by 4
    w //= 4
    assert len(vertices[4]) == w * w    # assume inner vertices form a w x w grid
    assert(len(vertices)) == 3          # only corners, edges, and inner vertices exist
    assert w % 2 == 1                   # assume a single central vertex exists (w is odd)


    # Solve first row

    corner = vertices[2].pop()          # arbitrarily pick one of the corners
    grid = { 
        (0,0): corner,                  # and place it as the top-left corner of the grid
        (1,0): edges[corner].pop()      # arbitrarily pick one of the neighbors to the right of the corner
    }
    edges[grid[1,0]].remove(corner)     # remove the corner from the neighbor's adjacency list

    for x in range(1, w + 1):

        # a--v--d
        # |  |  |
        # b--c--?
        # |  |  
        # ?


        v = grid[x, 0]
        assert len(edges[v]) == 2       # one should go to the right and the other below
        a = grid[x-1, 0]                # the vertex to the left of the current one
        assert len(edges[a]) == 1       # the vertex to the left should have only one neighbor (the one below it, b)
        b, = edges[a]                   # the neighbor below the left vertex is b
        m, n = edges[v]                 # the neighbors of the current vertex (one to the right and one below)
        if m in edges[b]:               
            c, d = m, n                 # c is below v and right of b, d is to the right of v
        else:
            c, d = n, m                 # c is below v and right of b, d is to the right of v
        edges[v].remove(d)              # place d, v has now only one neighbor (c)
        edges[d].remove(v)
        grid[x+1, 0] = d
    
    # we now have the first row of the grid filled in, all vertices in the first row have exactly one neighbor left (the one below them)
    for y in range(1, w + 2):
        for x in range(w + 2):
            v = grid[x, y-1]
            c, = edges[v]                   # the neighbor below the current vertex
            edges[v].remove(c)
            edges[c].remove(v)
            grid[x, y] = c
            if x:
                edges[c].remove(grid[x-1, y])
                edges[grid[x-1, y]].remove(c)
    
    return grid, w

def part1(src):
    grid, w = build_grid(src)
    return grid[w//2+1, w//2+1]


def find_vertex(grid, name):
    return next(coord for coord, v in grid.items() if v == name)

def part2(src, target_v1, target_v2, target_v3, goal):
    grid, w = build_grid(src)

    # grid-coordinates for specific lights
    v1 = find_vertex(grid, '1')
    v2 = find_vertex(grid, '2')
    v3 = find_vertex(grid, '3')
    v_goal = find_vertex(grid, goal)

    # v2-v1 and v3-v1 form the reference vectors for the affine transformation
    # express v_goal as a linear combination of the reference vectors v2-v1 and v3-v1
    #       v_goal - v1 = a*(v2 - v1) + b*(v3 - v1)
    # solve for a and b using the coordinates of v_goal relative to v1, v2, and v3:

    ux, uy = v2[0] - v1[0], v2[1] - v1[1]
    vx, vy = v3[0] - v1[0], v3[1] - v1[1]
    dx, dy = v_goal[0] - v1[0], v_goal[1] - v1[1]

    det = ux * vy - uy * vx
    assert det != 0, "Reference points are collinear"

    a = (dx * vy - dy * vx) / det
    b = (ux * dy - uy * dx) / det

    # then express the target coordinates for v_goal using the same coefficients a and b
    # and the base vectors target_v2 - target_v1 and target_v3 - target_v1:    

    target_v_goal = tuple(
        target_v1[i]
        + a * (target_v2[i] - target_v1[i])
        + b * (target_v3[i] - target_v1[i])
        for i in range(2)
    )

    return ",".join(map(str, map(int, target_v_goal)))


SAMPLE = """\
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
"""

assert part1(SAMPLE) == '6'
assert part2(SAMPLE, (11, 20), (10, 22), (12, 20), '7') == "12,22"

with open('in/06.txt', 'rt') as f:
    data = f.read().strip()


print(part1(data))
print(part2(data, (47, 30), (29, 59), (56, 35), '2026'))
