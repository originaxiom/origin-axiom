"""card Q0126's groups as permutation groups (sm3): Markoff moves mod N, 2O, 2T, and the covers"""
from sympy.combinatorics import Permutation, PermutationGroup
import itertools


def markoff(N):
    C = lambda v: (v[1], v[2], v[0])
    S = lambda v: (v[1], v[0], (v[0] * v[1] - v[2]) % N)
    pts, front = {(3, 3, 3), (3, 3, 6)}, [(3, 3, 3), (3, 3, 6)]
    while front:
        new = []
        for v in front:
            for f in (C, S):
                w = f(v)
                if w not in pts:
                    pts.add(w)
                    new.append(w)
        front = new
    pts = sorted(pts)
    ix = {v: i for i, v in enumerate(pts)}
    return pts, [ix[S(v)] for v in pts], [ix[C(v)] for v in pts]


def qmul(p, q):
    a1, b1, c1, d1 = p
    a2, b2, c2, d2 = q
    return (a1 * a2 - b1 * b2 - c1 * c2 - d1 * d2, a1 * b2 + b1 * a2 + c1 * d2 - d1 * c2,
            a1 * c2 - b1 * d2 + c1 * a2 + d1 * b2, a1 * d2 + b1 * c2 - c1 * b2 + d1 * a2)


def regular(gens, mul, one, key):
    els, front = {key(one): one}, [one]
    while front:
        new = []
        for x in front:
            for g in gens:
                y = mul(g, x)
                if key(y) not in els:
                    els[key(y)] = y
                    new.append(y)
        front = new
    keys = list(els)
    ix = {k: i for i, k in enumerate(keys)}
    perms = [[ix[key(mul(g, els[k]))] for k in keys] for g in gens]
    return len(keys), perms, ix, els


def two_O():
    import math
    r = 1 / math.sqrt(2)
    QS, QC = (0, r, r, 0), (0.5, 0.5, 0.5, 0.5)
    key = lambda q: tuple(round(x * 1e9) for x in q)
    return regular([QS, QC], qmul, (1, 0, 0, 0), key)


def two_T():
    mul = lambda A, B: tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2)) % 3 for j in range(2)) for i in range(2))
    TS, TC = ((0, 2), (1, 0)), ((0, 2), (1, 1))
    return regular([TS, TC], mul, ((1, 0), (0, 1)), lambda A: A)


def joint(parts):
    """the image of SL(2, Z) in a product, as one permutation group on the disjoint union; parts = [(S_perm, C_perm)]"""
    S, C, off = [], [], 0
    for s, c in parts:
        S += [off + x for x in s]
        C += [off + x for x in c]
        off += len(s)
    return PermutationGroup([Permutation(S), Permutation(C)]), Permutation(S), Permutation(C)


def word(w, S, C):
    """the image of a word in S, C, s, c (s, c the inverses), read as a product, composed as functions: sympy's p * q
    applies p first, so the image of w1 w2 is img(w2) * img(w1)"""
    g = {"S": S, "C": C, "s": S ** -1, "c": C ** -1}
    out = S ** 0
    for ch in w:
        out = g[ch] * out
    return out
