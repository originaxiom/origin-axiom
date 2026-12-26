#!/usr/bin/env python3
"""A173, a thought: the angle at which two closed histories cross, from the words alone. Each is done twice, A and B, so that both have
determinant one; cos = (2 tr AB - tr A tr B) / sqrt((tr A^2 - 4)(tr B^2 - 4)); below one in size: they cross. Whole numbers and one root."""
from fractions import Fraction as Fr
mul = lambda A, B: tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
tr = lambda A: A[0][0] + A[1][1]
G = {"F": ((1, 1), (1, 0)), "L": ((1, 1), (0, 1))}
def word(s):
    M = ((1, 0), (0, 1))
    for c in s: M = mul(M, G[c])
    return M
A = mul(word("F"), word("F"))
for s in ("F", "LF", "LLF", "FFF", "LLLF"):
    H = mul(word(s), word(s)); got = set()
    for p in ("", "L", "F", "LL", "LF", "FL", "LLL"):
        g = word(p); d = g[0][0] * g[1][1] - g[0][1] * g[1][0]; gi = ((g[1][1] * d, -g[0][1] * d), (-g[1][0] * d, g[0][0] * d))
        B = mul(mul(g, H), gi); num = 2 * tr(mul(A, B)) - tr(A) * tr(B); den = (tr(A) ** 2 - 4) * (tr(B) ** 2 - 4)
        if num * num < den: got.add(Fr(num * num, den))
    print("the tick with", s, "(started here or a few letters on): squares of the cosines", sorted(map(str, got)))
