"""On B2066: the energy of a sign on the fibre as three numbers, one for each direction."""
from itertools import product
from math import pi, gamma, sqrt
# the five as (n0, nx, ny, nz) of the four signs; determinant one: nx, ny, nz all even or all odd
F = [(5 - x - y - z, x, y, z) for x, y, z in product(range(6), repeat=3) if x + y + z <= 5 and x % 2 == y % 2 == z % 2]
def tr(n):                                              # trace of the five on the half-turns about x, y, z
    o, x, y, z = n
    return o + x - y - z, o - x + y - z, o - x - y + z
print("fields:", len(F), "| all traces odd:", all(t % 2 for n in F for t in tr(n)))
E = lambda k, n: -sum(a * (t * t - 1) for a, t in zip(k, tr(n)))     # bosons: |trace|^2 - 1
def low(k):
    m = min(E(k, n) for n in F); return [n for n in F if abs(E(k, n) - m) < 1e-9 * (1 + abs(m))]
import random
random.seed(3)
for s in product((1, -1), repeat=3):
    seen = set()
    for _ in range(3000): seen.add(tuple(low([a * 10 ** random.uniform(-3, 3) for a in s])))
    print("signs of the three numbers", s, "-> lowest:", sorted(seen)[:3], "and more" if len(seen) > 3 else "")
# the closed paths of the flat space of three ticks (Pbca), averaged over the cell; e further dimensions
def paths(L, e, K=16):
    p = e + 3; X, Y, Z = L
    H = [2 * pi / (p - 2) / (L[(i+1) % 3] * L[(i+2) % 3]) * sum(2 * ((n + .5) * L[i]) ** -(p - 2) for n in range(400)) for i in range(3)]
    c = sqrt(pi) * gamma((p - 1) / 2) / gamma(p / 2)
    g = lambda u, v: sum(((m + .5) ** 2 * u * u + l * l * v * v) ** (-(p - 1) / 2) for m in range(-K, K) for l in range(-K, K + 1))
    return H, [c / X * g(Y, Z), c / Y * g(Z, X), c / Z * g(X, Y)]
def k(L, e, N=0):                                       # bosons: e - 3 on a half-turn, e - 1 on a mirror; N odd spinless sets: 1, -1
    H, M = paths(L, e); return [(e - 3 + N) * h + (e - 1 - N) * m for h, m in zip(H, M)]
H, M = paths((1, 1, 1), 4)
print("equal lengths, e = 4: H, M =", round(H[0], 3), round(M[0], 3), "-> odd sets needed: more than", round((H[0] + 3 * M[0]) / (M[0] - H[0]), 3))
for e in (1, 2, 3, 4):
    sig = {}
    for a, b in product([2 ** (j / 2) for j in range(-6, 7)], repeat=2):
        q = k((1, a, b), e); s = tuple(1 if x > 0 else -1 for x in q)
        sig.setdefault(s, []).append((round(a, 2), round(b, 2)))
    print("e =", e, {s: len(v) for s, v in sig.items()}, "e.g.", {s: v[len(v)//2] for s, v in sig.items() if sum(s) == -1})
for N in (4, 6, 8, 9, 10):
    c = 0
    for a, b in product([2 ** (j / 2) for j in range(-6, 7)], repeat=2):
        c += sum(1 if x > 0 else -1 for x in k((1, a, b), 4, N)) == -1
    print("e = 4 with", N, "odd spinless sets: 3 + 2 lowest at", c, "of 169 shapes")
