#!/usr/bin/env python3

from aocd import get_puzzle

puzzle = get_puzzle(day=2, year=2026)

# example = puzzle.examples[0]
# print(example.answer_b, "expected.")
# data = example.input_data

data = puzzle.input_data

sub = 5
for c in "oygbvr":
    if c in data:
        break
    sub -= 1

res = len(data) * 6 - sub
print(res)
