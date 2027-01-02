#!/usr/bin/env python3
"""Can the three pair lists be had from one list of arrangements with each comparison just once? One needs a way x -> y of the group of the place for which y and x y both run through all. python3 whole.py"""
from itertools import permutations, product
two = ([0,1], lambda a, b: a ^ b); four = (list(range(4)), lambda a, b: a ^ b)
S3 = list(permutations(range(3))); six = (S3, lambda a, b: tuple(a[b[i]] for i in range(3)))
for name, (G, m) in (("a mirror, two", two), ("two mirrors square to each other, four", four), ("three mirrors, six", six)):
    n = sum(len({m(x, y) for x, y in zip(G, p)}) == len(G) for p in permutations(G)); print(f"{name}: {n} ways")
