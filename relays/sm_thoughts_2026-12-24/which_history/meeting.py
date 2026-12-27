"""If two closed histories touch they can be done one after the other.  Which weights on histories does that leave alone?   phi(x) phi(y) = the mean over all g of phi(x g y 1/g).
Records counted modulo N; the group that the moves L and F make of them, every element, no theorem used: the weights are found as the common eigen-directions of the classes' own multiplication.   python3 meeting.py [N ...]"""
import sys, itertools
import numpy as np
def study(N):
    mul = lambda A, B: tuple((A[2 * i] * B[j] + A[2 * i + 1] * B[2 + j]) % N for i in (0, 1) for j in (0, 1)); one = (1 % N, 0, 0, 1 % N); L, F = (1, 1 % N, 0, 1), (1 % N, 1 % N, 1 % N, 0)
    G = {one: 0}; todo = [one]
    while todo:
        x = todo.pop()
        for m in (L, F):
            y = mul(x, m)
            if y not in G: G[y] = len(G); todo.append(y)
    E = list(G); n = len(E); inv = {}
    for x in E:
        d = (x[0] * x[3] - x[1] * x[2]) % N; e = 1 if d == 1 % N else -1; inv[x] = ((e * x[3]) % N, (-e * x[1]) % N, (-e * x[2]) % N, (e * x[0]) % N); assert mul(x, inv[x]) == one
    cl, name = [], {}
    for x in E:
        if x not in name:
            c = {mul(mul(g, x), inv[g]) for g in E}
            for y in c: name[y] = len(cl)
            cl.append(sorted(c))
    k = len(cl); M = np.zeros((k, k, k))                                                       # M[a][b][c]: the share of class c in what comes of one of a and one of b, over all ways to touch
    for a in range(k):
        for b in range(k):
            for y in cl[b]: M[a, b, name[mul(cl[a][0], y)]] += 1 / len(cl[b])
    # phi(a) phi(b) = sum_c M[a][b][c] phi(c): phi is an eigenvector of every M[a], with eigenvalue phi(a)
    rng = np.random.default_rng(3); w, v = np.linalg.eig(sum(rng.normal() * M[a] for a in range(k))); v = v / v[name[one]]; off = max(np.abs(np.outer(v[:, i], v[:, i]) - np.einsum("abc,c->ab", M, v[:, i])).max() for i in range(k))
    never = [i for i in range(k) if (v[:, i].real > -1e-9).all() and np.abs(v[:, i].imag).max() < 1e-9]; size = np.array([len(c) for c in cl]); ones = [i for i in range(k) if np.allclose(np.abs(v[:, i]), 1)]
    signs = np.mean([sum((c[0] * x[0] + c[1] * x[2]) % 2 == c[0] and (c[0] * x[1] + c[1] * x[3]) % 2 == c[1] for c in ((0, 1), (1, 0), (1, 1))) for x in E]) if N % 2 == 0 else None; odd = [x for x in E if (x[0] * x[3] - x[1] * x[2]) % N == N - 1]
    print("N = %d: %d states of the turn in %d classes | weights that meeting leaves alone: %d, each to %.0e | never below nothing: %d, and it is the same for every history: %s | plain numbers with every history (size 1): %d%s" % (N, n, k, k, off, len(never), np.allclose(v[:, never[0]], 1), len(ones), "" if signs is None else " | signs that a history keeps, in the mean: %.4f" % signs), flush=True)
    # one history and no other: put "nothing done" for the second
    assert abs(v[name[one]] - 1).max() < 1e-12
for N in [int(a) for a in sys.argv[1:]] or [2, 3, 4, 5, 6]: study(N)
