#!/usr/bin/env python3


from aocd import get_puzzle

puzzle = get_puzzle(day=3, year=2026)

data = puzzle.input_data

MAP = data.split()
Y_MAX = len(MAP)
X_MAX = len(MAP[0])
res = 0

SEEN = []


class OutOfBoundsException(Exception):
    pass


def p(s):
    y, x = s
    if 0 <= y < Y_MAX and 0 <= x < X_MAX:
        return MAP[y][x]
    raise OutOfBoundsException


def check(ty, tx) -> int:
    for y in range(Y_MAX):
        for x in range(X_MAX):
            a = (ty, tx)
            b = (y, x)
            if a == b or p(b) != "#":
                continue
            c = (ty - (x - tx), tx + (y - ty))
            d = (y - (x - tx), x + (y - ty))
            try:
                if p(c) == "#" and p(d) == "#":
                    points = {a, b, c, d}
                    if points not in SEEN:
                        SEEN.append(points)
            except OutOfBoundsException:
                continue


for ty, line in enumerate(data.split()):
    for tx, s in enumerate(line):
        if s == "#":
            check(ty, tx)

print(len(SEEN))
