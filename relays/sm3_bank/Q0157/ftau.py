"""card Q0140: the taus of the full-2D parabolic Fricke hits over F_25 (as my Q0138 bank, keeping tau) (sm3)"""
import numpy as np
import fricke as F


def table():
    T = F.triples()
    P = [F.pair(*t) for t in T]
    A = tuple(np.array([p[0][k] for p in P], dtype=np.int64) for k in range(4))
    B = tuple(np.array([p[1][k] for p in P], dtype=np.int64) for k in range(4))
    return T, A, B


def taus(m, T, A, B):
    n = len(T)
    R = F.word(m["relators"][0], m["generators"], [A, B], n)
    idx = np.where((R[0] == F.ONE) & (R[1] == F.ZERO) & (R[2] == F.ZERO) & (R[3] == F.ONE))[0]
    out = []
    if not len(idx):
        return out
    sub = lambda X: tuple(x[idx] for x in X)
    M = F.word(m["meridian"], m["generators"], [sub(A), sub(B)], len(idx))
    L = F.word(m["longitude"], m["generators"], [sub(A), sub(B)], len(idx))
    sg = lambda t: 1 if t == F.TWO else (-1 if t == F.NEG[F.TWO] else 0)
    for q, i in enumerate(idx):
        Mq, Lq = tuple(int(x[q]) for x in M), tuple(int(x[q]) for x in L)
        sm, sl = sg(int(F.ADD[Mq[0], Mq[3]])), sg(int(F.ADD[Lq[0], Lq[3]]))
        if not sm or not sl:
            continue
        Is = lambda s: F.ONE if s == 1 else int(F.NEG[F.ONE])
        Mc = (F.sub(Mq[0], Is(sm)), Mq[1], Mq[2], F.sub(Mq[3], Is(sm)))
        Lc = (F.sub(Lq[0], Is(sl)), Lq[1], Lq[2], F.sub(Lq[3], Is(sl)))
        if all(x == F.ZERO for x in Mc) or all(x == F.ZERO for x in Lc):
            continue
        k = next(j for j in range(4) if Mc[j] != F.ZERO)
        tau = int(F.MUL[Lc[k], F.INV[Mc[k]]])
        if any(int(F.MUL[tau, Mc[j]]) != Lc[j] for j in range(4)) or tau in F.F5:
            continue
        if not F.group_size_above(tuple(int(x[i]) for x in A), tuple(int(x[i]) for x in B)):
            continue
        out.append((sm, sl, F.EL[tau]))
    return out


def reflect(t):
    """tau -> -Frob(tau): a + b d -> -a + b d"""
    return ((-t[0]) % 5, t[1])
