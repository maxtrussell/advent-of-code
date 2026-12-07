import lib.aoc as aoc
from lib.grid import Point

from collections import defaultdict

eqs = []
for line in aoc.input_lines():
    if 'is at' in line:
        name, pos = line.split(' is at ')
        p = Point(*[int(x) for x in pos.split(',')])
        eqs.append(('exact', name, p))
    elif 'is between' in line:
        parts = line.split()
        eqs.append(('between', parts[0], parts[3], parts[5]))
    else:  # offset case
        parts = line.split()
        name, offset, src = parts[0], parts[2], parts[4]
        offset = Point(*[int(x) for x in offset.split(',')])
        eqs.append(('offset', name, src, offset))

def nodes_of(eq):
    if eq[0] == 'exact':
        return (eq[1],)
    elif eq[0] == 'offset':
        return eq[1], eq[2]
    else:  # between
        return eq[1], eq[2], eq[3]

def solve(target):
    # Prune irrelevant equations, meaning equations that reference a variable that we do not need
    # and aren't referenced elsewhere.
    active = set(range(len(eqs)))
    changed = True
    while changed:
        changed = False
        adj = defaultdict(list)
        # Create map of references
        for i in active:
            for n in nodes_of(eqs[i]):
                adj[n].append(i)
        # Prune irrelevant equations.
        for n, refs in adj.items():
            if n != target and len(refs) == 1:
                active.discard(refs[0])
                changed = True

    used = set()
    def dfs(node):
        avail = [i for i in adj[node] if i not in used]
        if not avail:
            return Point(0, 0) # free variable, exact position doesn't matter

        i = avail[0]
        used.add(i)
        eq = eqs[i]
        if eq[0] == 'exact':
            return eq[2]
        elif eq[0] == 'offset':
            _, a, b, offset = eq
            return dfs(b) + offset if node == a else dfs(a) - offset
        else:  # between
            _, p, a, b = eq
            if node == p:
                return (dfs(a) + dfs(b)).div(2)
            elif node == a:
                return dfs(p).mul(2) - dfs(b)
            else:
                return dfs(p).mul(2) - dfs(a)

    return dfs(target)

aoc.output(solve('SHOVEL'))
# I think I got lucky that pruning and ignoring free variables worked here...
aoc.output(solve('X'))
