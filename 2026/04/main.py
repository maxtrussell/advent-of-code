import lib.aoc as aoc


def validate_instructions(barcode, n):
    instructions = ['?'] * n
    for i, c in enumerate(barcode):
        if c == '?': continue
        if instructions[i % n] == '?': instructions[i % n] = c
        elif c != instructions[i % n]: return None
    return instructions
            
def barcode_instructions(barcode):
    for i in range(1, len(barcode)+1):
        if ans := validate_instructions(barcode, i):
            return ans
    raise Exception('unreachable')

aoc.output(sum(len(barcode_instructions(x)) for x in aoc.input_lines()))
aoc.output(len(barcode_instructions(''.join(aoc.input_lines()))))
