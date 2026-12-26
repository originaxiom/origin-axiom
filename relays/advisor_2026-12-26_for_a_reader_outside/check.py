"""Checks every number of FIVE_AND_FOUR.md in exact arithmetic, by adding over the states one by one, without the formula. A few seconds."""
from fractions import Fraction as F
from itertools import combinations
from math import comb, factorial
import random
random.seed(7)
def charges(x): return [sum(c) for r in range(0, len(x) + 1, 2) for c in combinations(x, r)]
def tuples(N, k=4):
    for _ in range(k):
        x = [random.randint(-9, 9) for _ in range(N - 1)]; yield x + [-sum(x)]
def free(N, D):                 # every power sum of degree D/2 + 1, D/2 - 1, ... down to 0 or 1 vanishes
    return all(sum(q ** m for q in charges(x)) == 0 for x in tuples(N) for m in range(D // 2 + 1, -1, -2))
for N in range(3, 11):
    found = [D for D in range(2, 23, 2) if free(N, D)]
    want = [D for D in range(4, 23, 4) if N % 2 == 0 or D <= 2 * N - 6]
    print("N = %2d: free in D = %s (looked up to 22)" % (N, found or "none")); assert found == want
def series(f, x, top):          # the product over the letters of a power series in x/2, up to degree top
    p = [F(1)] + [F(0)] * top
    for a in x:
        s = [F(a, 2) ** m / factorial(m) if m % 2 == f else F(0) for m in range(top + 1)]; p = [sum(p[i] * s[m - i] for i in range(m + 1)) for m in range(top + 1)]
    return p
for N in range(3, 9):
    for x in tuples(N, 2):
        c, s = series(0, x, 10), series(1, x, 10)
        for m in range(11): assert F(sum(q ** m for q in charges(x)), factorial(m)) == 2 ** (N - 1) * (c[m] + (-1) ** N * s[m])
print("the formula for the sum: right for N = 3 to 8, in every degree up to 10")
Y = [1] * 6 + [-4] * 3 + [2] * 3 + [-3] * 2 + [6, 0]; assert len(Y) == 16 and sorted(Y) == sorted(charges([-2, -2, -2, 3, 3]))
print("hypercharge: sum %d, cubes %d, fifth powers %d" % tuple(sum(y ** m for y in Y) for m in (1, 3, 5)))
assert [sum(y ** m for y in Y) for m in (1, 3, 5)] == [0, 0, 4320] and [6, 3 * -1024, 3 * 32, 2 * -243, 7776] == [6, -3072, 96, -486, 7776]
# D = 2, 6, 10 also fail in degree 2; the first odd part is -1/2 of the product; on C^5 it gives 4320
for N in range(3, 9):
    for x in tuples(N):
        q = charges(x); prod = 1
        for a in x: prod *= a
        assert F(sum(c ** 2 for c in q), 2) == F(2 ** (N - 1) * sum(a * a for a in x), 8)
        if N % 2: assert F(sum(c ** N for c in q), factorial(N)) == F(-prod, 2) and all(sum(c ** m for c in q) == 0 for m in range(1, N, 2))
print("degree 2 is 2^(N-1) sum x^2 / 8; for odd N the first odd part is -1/2 of the product, in degree N; 5! * 36 =", factorial(5) * 36)
