#!/usr/bin/env python3
"""By hand: M is at least 4 (2 n + t t - 2 t), n letters, t the number of runs of l in the closed ring. Tried on all words. python3 bound.py"""
from itertools import product; from check import go, back
low = 0
for n in range(1, 13):
    worst = eq = tot = 0
    for u in product("lr", repeat=n):
        u = "".join(u); c = u + u.translate(str.maketrans("lr", "rl"))
        if any(c[i:] + c[:i] < c for i in range(2 * n)) or any((2 * n) % d == 0 and c == c[:d] * (2 * n // d) for d in range(1, 2 * n)): continue
        t = sum(c[i] == "l" and c[i - 1] == "r" for i in range(2 * n)); g, b = go(c, c), go(c, back(c)); h = 2 * n + t * t - 2 * t; low += (g < h) + (b < h); tot += 1; eq += g + b == 2 * h
    print("n = %2d: %3d histories, the bound is met with equality by %d" % (n, tot, eq))
print("broken:", low, "times")
