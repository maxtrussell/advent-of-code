import lib.aoc as aoc

waypoints = list('roygbv')

def calc_distance(path):
    curr, distance = 0, 0
    for target in (waypoints.index(x) for x in path):
        distance += (target - curr) % len(waypoints) if target != curr else len(waypoints)
        curr = target
    return distance

aoc.output(calc_distance(aoc.input_lines()[0]))
aoc.output(calc_distance(sorted(aoc.input_lines()[0], key=lambda x: 'rvbgyo'.index(x))))
