"""Thurston gluing over F_25: all T edge equations and both cusp equations, as card Q0210 fixes them (sm3, for Q0210)"""
import itertools
import numpy as np
import fricke as F
import tri

ORDER = 24


def dlog_table():
    for g in range(25):
        if g == F.ZERO:
            continue
        seen, x = {}, F.ONE
        for k in range(ORDER):
            seen.setdefault(x, k)
            x = int(F.MUL[x, g])
        if len(seen) == ORDER:
            return g, seen
    raise ValueError


G, LOG = dlog_table()
FIELD = [x for x in range(25) if x not in (F.ZERO, F.ONE)]                 # F_25 \ {0, 1}
SMALL = [x for x in FIELD if x in F.F5]                                     # F_5 \ {0, 1}


def card_cusp(tets, key):
    n = len(tets)
    a, b, L = [0] * n, [0] * n, 0
    for t, T in enumerate(tets):
        arr = T[key]
        for v in range(4):
            a[t] -= arr[4 * v + (v ^ 2)]
            b[t] -= arr[4 * v + (v ^ 1)]
        L += sum(abs(x) for x in arr)
    sgn = (-1) ** ((L // 2 + sum(a) + sum(b)) % 2)
    return a, b, sgn


def system(tets):
    return tri.edge_rows(tets) + [card_cusp(tets, "M"), card_cusp(tets, "L")]


def partial(rows, idx, field):
    """residues mod 24 of sum_j a_j log z_j + b_j log(1 - z_j) over the tetrahedra idx, every z in field^idx"""
    lz = np.array([LOG[x] for x in field], dtype=np.int64)
    l1 = np.array([LOG[int(F.sub(F.ONE, x))] for x in field], dtype=np.int64)
    A = np.array([[r[0][j] for j in idx] for r in rows], dtype=np.int64)
    B = np.array([[r[1][j] for j in idx] for r in rows], dtype=np.int64)
    combos = np.array(list(itertools.product(range(len(field)), repeat=len(idx))), dtype=np.int64).reshape(-1, len(idx))
    return (lz[combos] @ A.T + l1[combos] @ B.T) % ORDER


def count(rows, n, field):
    target = np.array([0 if r[2] == 1 else ORDER // 2 for r in rows], dtype=np.int64)
    h = (n + 1) // 2
    P1 = partial(rows, range(h), field)
    P2 = (target - partial(rows, range(h, n), field)) % ORDER if n > h else np.zeros((1, len(rows)), dtype=np.int64) + target % ORDER
    w = ORDER ** np.arange(len(rows), dtype=object)
    k1 = [int(x) for x in (P1.astype(object) @ w)]
    k2 = [int(x) for x in (P2.astype(object) @ w)]
    from collections import Counter
    c1, c2 = Counter(k1), Counter(k2)
    return sum(v * c2.get(k, 0) for k, v in c1.items())


def brute(rows, n, field):
    """direct check in the field (no logs), for small n"""
    tot = 0
    for z in itertools.product(field, repeat=n):
        ok = True
        for a, b, s in rows:
            val = F.ONE
            for j in range(n):
                zj, oj = z[j], int(F.sub(F.ONE, z[j]))
                for e, base in ((a[j], zj), (b[j], oj)):
                    bb = base if e >= 0 else int(F.INV[base])
                    for _ in range(abs(e)):
                        val = int(F.MUL[val, bb])
            if val != (F.ONE if s == 1 else int(F.NEG[F.ONE])):
                ok = False
                break
        tot += ok
    return tot
