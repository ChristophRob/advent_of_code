#!/usr/bin/env python3

from collections import Counter
from math import prod

from aocd import get_puzzle

puzzle = get_puzzle(day=1, year=2026)

# example = puzzle.examples[0]
# print(example.answer_b, "expected.")
# data = example.input_data

data = puzzle.input_data

N = data.split()

res = prod([int(i[0]) for i in Counter(N).most_common()[-3:]])

print(res)
