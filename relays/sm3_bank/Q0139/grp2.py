"""card Q0138: D_5, BD_5 and 2T surjections, H_per, beta_j (sm3); uses bpg.Group"""
import itertools
import numpy as np
import bpg


def dihedral_like(order_j):
    """r^k j^e with r^5 = 1, j r j^-1 = r^-1, j of order order_j (2: D_5, 4: BD_5 with j^2 = -1 central)"""
    els = [(k, e) for k in range(5) for e in range(order_j)]
    ix = {x: i for i, x in enumerate(els)}
    mul = lambda x, y: ((x[0] + (-1) ** x[1] * y[0]) % 5, (x[1] + y[1]) % order_j)
    T = np.array([[ix[mul(x, y)] for y in els] for x in els], dtype=np.int64)
    e = ix[(0, 0)]
    inv = np.array([int(np.where(T[i] == e)[0][0]) for i in range(len(els))])
    return bpg.Group(T, inv, e), els


def surj_list(g, gens, rels):
    """the surjective tuples with the first generator over Aut-orbit representatives"""
    k = len(gens)
    gi = {x: i for i, x in enumerate(gens)}
    out = []
    for r, size in g.orbits():
        rest = np.array(list(itertools.product(range(g.n), repeat=k - 1)), dtype=np.int64).reshape(-1, k - 1)
        X = np.concatenate([np.full((len(rest), 1), r, dtype=np.int64), rest], axis=1)
        ok = np.ones(len(X), dtype=bool)
        for rel in rels:
            y = np.full(len(X), g.e, dtype=np.int64)
            for ch in rel:
                x = X[:, gi[ch.lower()]]
                if ch.isupper():
                    x = g.inv[x]
                y = g.T[y, x]
            ok &= y == g.e
        X = X[ok]
        surj = np.ones(len(X), dtype=bool)
        for M in g.subs:
            surj &= ~np.all(M[X], axis=1)
        out += [tuple(int(t) for t in row) for row in X[surj]]
    return out


def evalw(g, word, gens, tup):
    y = g.e
    gi = {x: i for i, x in enumerate(gens)}
    for ch in word:
        x = tup[gi[ch.lower()]]
        if ch.isupper():
            x = int(g.inv[x])
        y = int(g.T[y, x])
    return y
