"""The hand's count on a run done n times is the sum, over the n twists, of the count on the run done once."""
from fractions import Fraction as F
def sg(x):                      # sign of sin(2 pi x), exact
    x %= 1
    return 0 if x in (0, F(1, 2)) else (1 if x < F(1, 2) else -1)
def S(t, b): return sg(t + b) + sg(t - b)          # B2053's cusp sum
N = 720
ok = all(sum(S(F(k, N) + F(j, n), b) for j in range(n)) == S(n * F(k, N), n * b)
         for n in (3, 5, 7, 9) for b in (F(0), F(1, 8), F(1, 6), F(1, 4), F(1, 3), F(1, 2)) for k in range(N))
print("count on the n-fold run = sum over the n twists, n = 3, 5, 7, 9:", ok)
# one generation: pieces by 6Y and by number of doublets (B2056 as quoted in B2057: V = exp(2 pi i phi 6Y))
P = {"Q": 1, "u": -4, "d": 2, "e": 6, "L": -3}
def content(phi, twist=F(0)): return {p: S(y * phi + twist, F(0)) // 2 for p, y in P.items()}
def rel(c): return {p: c[p] for p in P}
phi = F(1, 5)
print("once   ", rel(content(phi)))
print("thrice ", rel(content(3 * phi)))
for j in range(3): print("  its part with deck charge", j, rel(content(phi, F(j, 3))))
# the ring of three on the space of three ticks, against the same matter on the space of one tick
b1 = F(1, 6)                    # the tick turns the cube by a third: |tr U| = 1, and 3 b1 = 1/2
def tick(p):                    # one copy on three ticks, pushed down: the three cube roots of its phase
    t3 = P[p] * phi + F(1, 2)   # the lift: U^3 = -1
    return sum(S((t3 + j) / 3, b1) for j in range(3)) // 2
down = {p: tick(p) for p in P}
up = {p: S(P[p] * phi + F(1, 2), 3 * b1) // 2 for p in P}
print("one copy on three ticks            ", up)
print("the whole ring on three ticks      ", {p: 3 * v for p, v in up.items()})
print("the same ring on the space of one tick", down)
