"""card Q0139: SL(2, F_25) as index arrays (sm3); matrices as 4-tuples of F_25 indices (fricke.py's tables)"""
import itertools
import numpy as np
import fricke as F

ADD, MUL, NEG, INV = F.ADD, F.MUL, F.NEG, F.INV
ONE, ZERO = F.ONE, F.ZERO


def enc(P):
    return P[0] + 25 * P[1] + 625 * P[2] + 15625 * P[3]


def dec(k):
    return (k % 25, (k // 25) % 25, (k // 625) % 25, k // 15625)


def mm(P, Q):
    return (ADD[MUL[P[0], Q[0]], MUL[P[1], Q[2]]], ADD[MUL[P[0], Q[1]], MUL[P[1], Q[3]]],
            ADD[MUL[P[2], Q[0]], MUL[P[3], Q[2]]], ADD[MUL[P[2], Q[1]], MUL[P[3], Q[3]]])


def minv(P):
    return (P[3], NEG[P[1]], NEG[P[2]], P[0])


def elements():
    q = np.array(list(itertools.product(range(25), repeat=4)), dtype=np.int64).T
    det = ADD[MUL[q[0], q[3]], NEG[MUL[q[1], q[2]]]]
    q = q[:, det == ONE]
    return tuple(q[k] for k in range(4))


def const(P, n):
    return tuple(np.full(n, int(x), dtype=np.int64) for x in P)


def take(P, i):
    return tuple(x[i] for x in P)


def word(w, gens, mats):
    gi = {g: i for i, g in enumerate(gens)}
    n = len(mats[0][0])
    out = const((ONE, ZERO, ZERO, ONE), n)
    for ch in w:
        M = mats[gi[ch.lower()]]
        out = mm(out, minv(M) if ch.isupper() else M)
    return out


def is_id(P):
    return (P[0] == ONE) & (P[1] == ZERO) & (P[2] == ZERO) & (P[3] == ONE)


def closure_above(gens, bound=240):
    gens = [tuple(int(x) for x in g) for g in gens]
    gens += [tuple(int(x) for x in minv(g)) for g in gens]
    e = (ONE, ZERO, ZERO, ONE)
    seen, front = {e}, [e]
    while front:
        new = []
        for X in front:
            for G in gens:
                Y = tuple(int(t) for t in mm(X, G))
                if Y not in seen:
                    seen.add(Y)
                    new.append(Y)
                    if len(seen) > bound:
                        return True
        front = new
    return False


class Conj:
    """for every element g: a conjugator k_g with k_g g k_g^-1 = rep(g), and the centraliser of each rep"""

    def __init__(self):
        E = elements()
        self.E = E
        n = len(E[0])
        key = enc(E)
        self.pos = -np.ones(25 ** 4, dtype=np.int64)
        self.pos[key] = np.arange(n)
        self.rep = -np.ones(n, dtype=np.int64)
        self.k = -np.ones(n, dtype=np.int64)
        self.cent = {}
        Ei = minv(E)
        for i in range(n):
            if self.rep[i] >= 0:
                continue
            g = take(E, i)
            # k g k^-1 = g'  for all k: then k^-1 g' k = g, so the conjugator taking g' to g is k^-1
            conj = mm(mm(E, const(g, n)), Ei)
            ci = self.pos[enc(conj)]
            fresh = self.rep[ci] < 0
            # for element ci = k g k^-1, the conjugator to rep g is k^-1 (index of Ei)
            idx = np.where(fresh)[0]
            u, first = np.unique(ci[idx], return_index=True)
            self.rep[u] = i
            self.k[u] = self.pos[enc(take(Ei, idx[first]))]
            self.cent[i] = np.where(ci == i)[0]
        self.n = n
