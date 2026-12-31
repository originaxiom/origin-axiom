"""Main's own small count for the SM seat's hexagon (row 2738): the three mirrors of the triangle that keeps each sign, and what they do to the four cube roots (up to the sign).  Exact, no data."""
import itertools
M = {'0-oo': ((1, 0), (0, -1)), '1-oo': ((-1, 2), (0, 1)), '0-1': ((1, 0), (2, -1))}
assert all(a * d - b * c == -1 and (a - 1) % 2 == b % 2 == c % 2 == (d - 1) % 2 == 0 for (a, b), (c, d) in M.values())       # each turns over, and keeps each sign
roots = sorted({min(v, tuple(-x % 3 for x in v)) for v in itertools.product(range(3), repeat=2) if any(v)})
act = lambda A, v: (lambda w: min(w, tuple(-x % 3 for x in w)))(tuple((v[0] * A[0][j] + v[1] * A[1][j]) % 3 for j in (0, 1)))
roads = [(n, v, act(A, v)) for n, A in M.items() for v in roots if v < act(A, v)]; keeps = [(n, v) for n, A in M.items() for v in roots if act(A, v) == v]
mid = [v for v in roots if sum(v in r[1:] for r in roads) == 3]
print("cube roots:", roots, "| roads between them:", roads); print("one stands in the middle:", len(mid) == 1, "| roads, one fewer than roots, so no way round:", len(roads) == len(roots) - 1)
print("free edges, a mirror each:", len(keeps), "| size: four triangles of pi, a hexagon with all corners at infinity has (6 - 2) pi:", len(roots) == 6 - 2)
