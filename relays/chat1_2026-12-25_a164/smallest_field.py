#!/usr/bin/env python3
"""A156's Q1 and Q3, and P-906 as it now stands. Expectations, written before this script was run (the argument was made by hand):
 E1 On a space of three dimensions that has lengths but no sense, take fields whose numbers turn linearly under all turns and
    mirrors (O(3), no lifts), with a first-order law. Among those that hold a plain function, the smallest whose law fails in no
    direction has 8 numbers and is one only: a function, a direction-form, an area-form, a volume-form, all the forms. (0.95)
 E2 Its two halves are told apart by the point mirror x -> -x: even degree +, odd degree -. (certain by hand)
 E3 On the plane of shapes, with two components of weights a, b (steps of one) the first-order laws that all linear changes
    keep need |a - b| = 1; a swap that acts linearly keeps the pair only for a = -1/2; a swap that acts with complex
    conjugation keeps it for every a. (0.95)
Pieces: (l, p) = the harmonic polynomials of degree l with sign p under x -> -x; here l = 0, 1, 2. A first-order law sends
(l, p) to (l', -p), l' = l - 1, l, l + 1, not 0 to 0; each such map is unique up to a number. Exact modulo a prime."""
import random
from itertools import combinations_with_replacement as cwr
P = 1000003; random.seed(5)
# pieces as symmetric trace-free tensors of rank l; maps written on Cartesian components
def basis(l):
    if l == 0: return [((), 1)]
    if l == 1: return [((i,), 1) for i in range(3)]
E2 = [[[0, 1, 0], [1, 0, 0], [0, 0, 0]], [[0, 0, 1], [0, 0, 0], [1, 0, 0]], [[0, 0, 0], [0, 0, 1], [0, 1, 0]],
      [[1, 0, 0], [0, -1, 0], [0, 0, 0]], [[0, 0, 0], [0, 1, 0], [0, 0, -1]]]
dim = {0: 1, 1: 3, 2: 5}
def coords2(S): return [S[0][1], S[0][2], S[1][2], S[0][0], S[0][0] + S[1][1]]          # in the basis E2: S = sum c_k E2[k]
def cross(u, v): return [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]]
inv3, half = pow(3, -1, P), pow(2, -1, P)
def step(l, m, xi):
    """matrix of the one map (l) -> (m) that is linear in xi"""
    cols = []
    for k in range(dim[l]):
        v = [1] if l == 0 else ([int(i == k) for i in range(3)] if l == 1 else E2[k])
        if (l, m) == (0, 1): w = [v[0] * x for x in xi]
        elif (l, m) == (1, 0): w = [sum(a * b for a, b in zip(v, xi))]
        elif (l, m) == (1, 1): w = cross(xi, v)
        elif (l, m) == (1, 2):
            t = sum(a * b for a, b in zip(v, xi)) * 2 * inv3
            w = coords2([[v[i] * xi[j] + v[j] * xi[i] - (t if i == j else 0) for j in range(3)] for i in range(3)])
        elif (l, m) == (2, 1): w = [sum(v[i][j] * xi[j] for j in range(3)) for i in range(3)]
        elif (l, m) == (2, 2):
            C = [cross(xi, [v[j][i] for j in range(3)]) for i in range(3)]                # C[i][j] = eps_jab xi_a v_bi
            w = coords2([[C[i][j] + C[j][i] for j in range(3)] for i in range(3)])
        else: return None
        cols.append([x % P for x in w])
    return [list(r) for r in zip(*cols)]
def rank(M):
    M = [r[:] for r in M]; r = 0
    for c in range(len(M[0]) if M else 0):
        p = next((i for i in range(r, len(M)) if M[i][c] % P), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]; d = pow(M[r][c], -1, P); M[r] = [x * d % P for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c]: f = M[i][c]; M[i] = [(x - f * y) % P for x, y in zip(M[i], M[r])]
        r += 1
    return r
def best(V, W, xi):
    """largest rank of a law from the pieces V to the pieces W, with free (random) numbers in front of every map"""
    rows = []
    for (m, q) in W:
        block = [[] for _ in range(dim[m])]
        for (l, p) in V:
            s = step(l, m, xi) if q == -p and abs(l - m) <= 1 and (l, m) != (0, 0) else None
            c = random.randrange(1, P)
            for i in range(dim[m]): block[i] += [c * x % P for x in s[i]] if s else [0] * dim[l]
        rows += block
    return rank(rows)
pieces = [(0, 1), (0, -1), (1, 1), (1, -1), (2, 1), (2, -1)]
def fields(n):
    return [V for k in range(1, n + 1) for V in cwr(pieces, k) if sum(dim[l] for l, _ in V) == n]
xi = [random.randrange(1, P) for _ in range(3)]; name = {(0, 1): "function", (1, -1): "direction-form", (1, 1): "area-form", (0, -1): "volume-form",
    (2, 1): "2+", (2, -1): "2-"}
print("numbers in each half; laws that fail in no direction, with a plain function in the first half:")
for n in range(1, 8):
    hit = [(V, W) for V in fields(n) if (0, 1) in V for W in fields(n) if max(best(V, W, xi) for _ in range(2)) == n]
    print(f"  {n} + {n}: {len(hit)}", "; ".join(" + ".join(name[x] for x in V) + "  <->  " + " + ".join(name[x] for x in W) for V, W in hit[:4]))
    if n == 4: first = hit
print("without asking for a function, the smallest:", next((n, [(V, W) for V in fields(n) for W in fields(n) if best(V, W, xi) == n][:3]) for n in range(1, 6)
      if any(best(V, W, xi) == n for V in fields(n) for W in fields(n))))
print("E1:", len(first) == 1 and set(first[0][0]) == {(0, 1), (1, 1)} and set(first[0][1]) == {(1, -1), (0, -1)})
from fractions import Fraction as F
keep = [F(a, 12) for a in range(-60, 61) if {F(a, 12), F(a, 12) + 1} == {-F(a, 12), -F(a, 12) - 1}]
print("E3: the pair {a, a + 1} is its own mirror for a in", [str(a) for a in keep], "| with complex conjugation the mirror of weight a is a again")
