import lib.aoc as aoc
from lib.grid import Point

from collections import defaultdict

def place_light(grid, placed, light, x, y):
    placed.add(light)
    grid[y][x] = light

def fill_row(lights, grid, placed, y):
    for i in range(0, len(grid)):
        light = next(c for c in lights[grid[y-1][i]] if c not in placed)
        place_light(grid, placed, light, i, y)

def find_light(grid, light):
    return next(Point(x, y) for x in range(len(grid))
                            for y in range(len(grid)) if grid[y][x] == light)

def check_cords(grid):
    native_cords = [find_light(grid, '1'), find_light(grid, '2'), find_light(grid, '3')]
    cords = [Point(47,30), Point(29,59), Point(56,35)]
    offset = cords[0] - native_cords[0]
    if all(n+offset == t for n,t in zip(native_cords, cords)):
        return find_light(grid, '2026') + offset
    return None

def orient(grid):
    for _ in range(4):  # all four rotations
        for _ in range(2):  # both directions
            if ans := check_cords(grid):
                return ans
            grid = [r[::-1] for r in grid]  # reverse the grid
        grid = [list(r) for r in zip(*grid[::-1])]  # rotate the grid

# Parse the lights
lights = defaultdict(set)
for line in aoc.input_lines():
    parent = line.split('-')[0]
    for child in line.split('-')[1].split(','):
        lights[parent].add(child)
        lights[child].add(parent)

side = int(len(lights) ** 0.5)
grid = [[None for _ in range(side)] for _ in range(side)]
corner = next(l for l,c in lights.items() if len(c) == 2)
placed = set()

# Fill the top row first
light = corner
for i in range(0, len(grid)):
    place_light(grid, placed, light, i, 0)
    light = next(c for c in lights[light] if len(lights[c]) <= 3 and c not in placed)

# Fill the rest of the grid
for y in range(1, len(grid)):
    fill_row(lights, grid, placed, y)


aoc.output(grid[side//2][side//2])
aoc.output(orient(grid))
