#!/usr/bin/env python3


from aocd import get_puzzle

puzzle = get_puzzle(day=3, year=2026)

data = puzzle.input_data

MAP = data.split()
Y_MAX = len(MAP)
X_MAX = len(MAP[0])
res = 0


def check(ty, tx) -> int:
    squares = 0
    for y in range(ty + 1, Y_MAX):
        # Take only trees below this tree
        if MAP[y][tx] == "#":
            # Get corresponding square value for x
            x = tx + (y - ty)
            if x >= X_MAX:
                continue
            # Check the last two points of the square
            if MAP[y][x] == "#" and MAP[ty][x] == "#":
                squares += 1
    return squares


for y, line in enumerate(data.split()):
    for x, p in enumerate(line):
        if p == "#":
            res += check(y, x)

print(res)
