"""card Q0138: the Fricke SL(2, F_25) parabolic search (sm3); F_25 = F_5[d]/(d^2 - 2), elements as a + 5 b"""
import itertools
import numpy as np

EL = [(a, b) for b in range(5) for a in range(5)]
IX = {x: i for i, x in enumerate(EL)}
ADD = np.array([[IX[((x[0] + y[0]) % 5, (x[1] + y[1]) % 5)] for y in EL] for x in EL], dtype=np.int64)
MUL = np.array([[IX[((x[0] * y[0] + 2 * x[1] * y[1]) % 5, (x[0] * y[1] + x[1] * y[0]) % 5)] for y in EL] for x in EL], dtype=np.int64)
NEG = np.array([IX[((-x[0]) % 5, (-x[1]) % 5)] for x in EL], dtype=np.int64)
ZERO, ONE = IX[(0, 0)], IX[(1, 0)]
TWO, FOUR = IX[(2, 0)], IX[(4, 0)]
INV = np.array([next((j for j in range(25) if MUL[i, j] == ONE), -1) for i in range(25)], dtype=np.int64)
F5 = {IX[(a, 0)] for a in range(5)}


def sub(x, y):
    return ADD[x, NEG[y]]


def triples():
    out = []
    for x, y, z in itertools.product(range(25), repeat=3):
        k = sub(ADD[ADD[MUL[x, x], MUL[y, y]], MUL[z, z]], MUL[MUL[x, y], z])
        if k != FOUR:
            out.append((x, y, z))
    return out


def pair(x, y, z):
    """A = [[x, 1], [-1, 0]], B = [[a, b], [c, y - a]] with det 1 and tr(AB) = z: AB = [[x a - c ... ]]; search a, b"""
    A = (x, ONE, NEG[ONE], ZERO)
    for a in range(25):
        d = sub(y, a)
        for b in range(25):
            # tr(AB) = x a + c - b... with A = [[x, 1], [-1, 0]]: AB = [[x a + c, x b + d], [-a, -b]], tr = x a + c - b
            c = sub(ADD[z, b], MUL[x, a])
            if sub(MUL[a, d], MUL[b, c]) == ONE:
                return A, (a, b, c, d)
    return None


def mm(P, Q):
    return (ADD[MUL[P[0], Q[0]], MUL[P[1], Q[2]]], ADD[MUL[P[0], Q[1]], MUL[P[1], Q[3]]],
            ADD[MUL[P[2], Q[0]], MUL[P[3], Q[2]]], ADD[MUL[P[2], Q[1]], MUL[P[3], Q[3]]])


def minv(P):
    return (P[3], NEG[P[1]], NEG[P[2]], P[0])


def word(w, gens, mats, n):
    gi = {g: i for i, g in enumerate(gens)}
    out = (np.full(n, ONE), np.full(n, ZERO), np.full(n, ZERO), np.full(n, ONE))
    for ch in w:
        M = mats[gi[ch.lower()]]
        if ch.isupper():
            M = minv(M)
        out = mm(out, M)
    return out


def group_size_above(A, B, bound=240):
    seen, front = {(ONE, ZERO, ZERO, ONE)}, [(ONE, ZERO, ZERO, ONE)]
    gens = [A, B, minv(A), minv(B)]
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
