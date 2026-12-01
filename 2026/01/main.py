import lib.aoc as aoc

from collections import Counter
from math import prod

counts = Counter(aoc.input_lines())
aoc.output(prod(int(x) for x, _ in counts.most_common(3)))
aoc.output(prod(int(x) for x, _ in counts.most_common()[::-1][:3]))
