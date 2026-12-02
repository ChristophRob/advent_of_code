#!/usr/bin/env python3

from itertools import cycle

from aocd import get_puzzle

puzzle = get_puzzle(day=2, year=2026)


# example = puzzle.examples[0]
# print(example.answer_a, "expected.")
# data = example.input_data

waypoints = cycle("oygbvr")

data = puzzle.input_data

res = 0
for p in data:
    while True:
        res += 1
        if p == next(waypoints):
            break

print(res)
