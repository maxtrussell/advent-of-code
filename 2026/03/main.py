import lib.aoc as aoc
from lib.grid import Grid

from itertools import combinations

def count_squares(trees, aligned=True):
    num_squares = 0
    for a, b in combinations(trees, 2):
        if b.x <= a.x or (aligned and a.y != b.y): continue
        offset = (b - a).rotate()
        if '#' == grid.get(a + offset) == grid.get(b + offset):
            num_squares += 1
    return num_squares


grid = Grid(aoc.input_lines())
trees = [p for p in grid if grid[p] == '#']

aoc.output(count_squares(trees))
aoc.output(count_squares(trees, False))
