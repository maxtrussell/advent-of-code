import lib.aoc as aoc

import re
import sys

def make_button(m):
    if m == 'bksp':
        return lambda d: d // 10
    elif m == 'oct':
        return lambda d: int(oct(d)[2:])
    elif m.startswith('*'):
        return lambda d: d * int(m[1:])
    elif m.startswith('/'):
        return lambda d: d // int(m[1:])
    elif '->' in m:
        return lambda d: int(str(d).replace(*m.split('->')))
    else:
        return lambda d: int(str(d) + m)

def solve(buttons, p1):
    seen = set()

    def dfs(display, depth=0):
        if (p1 and depth > 3) or (not p1 and display >= 10_000) or ((display, depth) in seen):
            return
        seen.add((display, depth))
        for button in buttons:
            dfs(button(display), depth+p1)

    dfs(0)
    return {x for x, _ in seen}

# Up to 10_000 numbers are allowed for part 2.
sys.setrecursionlimit(10000)

buttons = [make_button(m) for m in re.findall(r"\[(.+?)\]", aoc.input_lines()[0])]
aoc.output(sum(solve(buttons, p1=True)))
aoc.output(sum(solve(buttons, p1=False)))
