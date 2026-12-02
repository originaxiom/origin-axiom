"""card Q0139: full-2D parabolic SL(2, F_25) representations of the three-generator presentations (sm3)"""
import numpy as np
import sl25 as S
import fricke as F

NONF5 = [t for t in range(25) if t not in F.F5]
ALLF25 = list(range(25))


def sgn(s):
    return S.ONE if s == 1 else int(S.NEG[S.ONE])


def periph(sm, sl, tau):
    a, b = sgn(sm), sgn(sl)
    return (a, a, S.ZERO, a), (b, int(S.MUL[b, tau]), S.ZERO, b)


def candidates(name, C, sm, sl, tau):
    E, n = C.E, C.n
    M, L = periph(sm, sl, tau)
    a = E
    if name == "s573":                      # m = ba, l = bcAA
        b = S.mm(S.const(M, n), S.minv(a))
        c = S.mm(S.mm(S.minv(b), S.const(L, n)), S.mm(a, a))
        return a, b, c
    if name == "s754":                      # m = Caabb, l = BBAAAAA: b^2 = a^-5 L^-1, c = a^2 b^2 M^-1
        sq = C.pos[S.enc(S.mm(E, E))]
        order = np.argsort(sq, kind="stable")
        starts = np.searchsorted(sq[order], np.arange(n))
        ends = np.searchsorted(sq[order], np.arange(n), side="right")
        a5 = S.mm(S.mm(S.mm(a, a), S.mm(a, a)), a)
        Y = C.pos[S.enc(S.mm(S.minv(a5), S.const(S.minv(L), n)))]
        ia, ib = [], []
        for i in range(n):
            r = order[starts[Y[i]]:ends[Y[i]]]
            ia.extend([i] * len(r))
            ib.extend(r.tolist())
        ia, ib = np.array(ia, dtype=np.int64), np.array(ib, dtype=np.int64)
        a, b = S.take(E, ia), S.take(E, ib)
        c = S.mm(S.mm(S.mm(a, a), S.mm(b, b)), S.const(S.minv(M), len(ia)))
        return a, b, c
    if name == "s890":                      # m = B, l = AbCAcB: b = M^-1, c X c^-1 = a^-1 with X = M a L M^-1
        X = C.pos[S.enc(S.mm(S.mm(S.const(M, n), a), S.const(S.mm(L, S.minv(M)), n)))]
        Z = C.pos[S.enc(S.minv(a))]
        ia, ic = [], []
        kE = C.k
        for i in range(n):
            if C.rep[X[i]] != C.rep[Z[i]]:
                continue
            cent = C.cent[C.rep[X[i]]]
            kz, kx = S.take(E, kE[Z[i]]), S.take(E, kE[X[i]])
            m = len(cent)
            cc = S.mm(S.mm(S.const(S.minv(kz), m), S.take(E, cent)), S.const(kx, m))
            ia.extend([i] * m)
            ic.extend(C.pos[S.enc(cc)].tolist())
        ia, ic = np.array(ia, dtype=np.int64), np.array(ic, dtype=np.int64)
        a, c = S.take(E, ia), S.take(E, ic)
        b = S.const(S.minv(M), len(ia))
        return a, b, c
    raise KeyError(name)


def ukey(a, b, c):
    best = None
    for v in range(25):
        u, ui = (S.ONE, v, S.ZERO, S.ONE), (S.ONE, int(S.NEG[v]), S.ZERO, S.ONE)
        k = tuple(int(S.enc(tuple(int(x) for x in S.mm(S.mm(u, g), ui)))) for g in (a, b, c))
        best = k if best is None or k < best else best
    return best


def hits(m, C, beta, taus=None):
    out = {}
    stats = {"candidates": 0, "relators": 0}
    for sm in (1, -1):
        for sl in (1, -1):
            for tau in (taus or NONF5):
                a, b, c = candidates(m["name"], C, sm, sl, tau)
                M, L = periph(sm, sl, tau)
                gens = [a, b, c]
                ok = np.ones(len(a[0]), dtype=bool)
                for rel in m["relators"]:
                    ok &= S.is_id(S.word(rel, m["generators"], gens))
                mw = S.word(m["meridian"], m["generators"], gens)
                lw = S.word(m["longitude"], m["generators"], gens)
                ok &= (S.enc(mw) == S.enc(M)) & (S.enc(lw) == S.enc(L))
                stats["candidates"] += len(a[0])
                stats["relators"] += int(ok.sum())
                for i in np.where(ok)[0]:
                    g = [tuple(int(x[i]) for x in G) for G in gens]
                    if not S.closure_above(g):
                        continue
                    out[ukey(*g)] = (sm, sl, tau)
    return out, stats
