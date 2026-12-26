#!/usr/bin/env python3
"""Of all closed histories of n letters (L the add, F the tick), odd in the exchange: which share has room for a sign (even trace)? Whole numbers, words and rings. python3 share.py"""
from itertools import product
L, F = ((1, 1), (0, 1)), ((1, 1), (1, 0)); mul = lambda a, b: tuple(tuple(sum(a[i][k] * b[k][j] for k in range(2)) for j in range(2)) for i in range(2))
for n in range(1, 17):
    odd = even = ro = re = 0; seen = set()
    for w in product("LF", repeat=n):
        if w.count("F") % 2 == 0: continue
        m = ((1, 0), (0, 1))
        for c in w: m = mul(m, L if c == "L" else F)
        e = (m[0][0] + m[1][1]) % 2 == 0; odd += 1; even += e
        if w == min(w[i:] + w[:i] for i in range(n)): ro += 1; re += e
    print("n = %2d: odd words %6d, with room %6d, share %.4f | rings %5d, %5d, %.4f" % (n, odd, even, even / odd, ro, re, re / ro))
