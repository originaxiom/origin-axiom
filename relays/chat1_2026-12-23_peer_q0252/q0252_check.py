#!/usr/bin/env python3
"""The web seat's peer check of queue card Q0252 (fam3-v1-high-02; refiles Q0216): invariant symmetric forms on Q0008's two
120-dimensional registers over SL(2, F_25), and the shortest element of the figure-eight's group that tells P_2 + P_10 from
2 P_6. This seat's own code; nothing of the producer's, its referee's or the banking seats' was read or run. Data-free.

    python3 relays/chat1_2026-12-23_peer_q0252/q0252_check.py              # the check; prints the verdict, exits 0
    python3 relays/chat1_2026-12-23_peer_q0252/q0252_check.py --control    # each plant in turn; exits 1 if all are caught

METHOD (not the card's). The Weil module is built as 25 x 25 matrices on functions on F_25, from three generators, carried to all
15,600 elements by a breadth-first search and proved a representation by M(g) M(s) = M(g s) for every g and generator s. The
numbers of invariant forms come from (1/|G|) sum (chi(g)^2 + chi(g^2))/2 on the whole registers, with no decomposition used.

THE CONDITION, written before the first run. The card holds where this seat checks it iff:
  R1. The matrices are a representation to 1e-9, and their traces equal the card's closed form for chi on all 15,600 elements.
  R2. chi of the exterior square of W_13 equals chi(P_2) + chi(P_6) + chi(P_10) at every element, each P_k a sum over fixed lines; the
      three are irreducible, pairwise different, each of indicator +1.
  R3. The invariant real symmetric forms number 15 on the geometric register and 7 on the joined one (the group there being
      SL(2, F_25) x D_5); the commutants have dimensions 21 and 7.
  R4. Over Z[omega], a w = w b, lambda commutes with a, lambda reduces to -U(3 d); a and b generate all 15,600 elements; every P_k is
      26 at the identity and 1 at each other U(x).
  R5. chi_2 + chi_10 - 2 chi_6 takes the values -6, 0, 6 on 1300, 13000, 1300 elements and is 0 on every +-U(x).
  R6. Among the elements t of Z[omega] that can be the trace of a loxodromic element with |t|^2 + |t^2 - 4| < 7 + sqrt 21, none
      reduces to a trace where that difference is not 0; tr(a b) = 2 + omega gives +6 and equality. (The bound: |t^2 - 4| >= |t|^2 - 4,
      so N(t) <= 7. The difference depends on the trace alone, since it is 0 at +-1 and +-U.)
  R7. The covers cut out by the line characters have degrees 312, 104, 312 and 24, 8, 24 cusps, as orbits of <a, lambda>.
By hand, not run: Tr over a half-spin module of so(16) of T_a T_b is 32 delta (128/4, the traces of distinct products of gammas
vanish below 16 gammas).
"""
import itertools
import sys

import numpy as np

A0 = lambda x: x % 5
A1 = lambda x: x // 5
E = np.arange(25)
ADD = np.array([[(A0(x) + A0(y)) % 5 + 5 * ((A1(x) + A1(y)) % 5) for y in E] for x in E])
MUL = np.array([[(A0(x) * A0(y) + 2 * A1(x) * A1(y)) % 5 + 5 * ((A0(x) * A1(y) + A1(x) * A0(y)) % 5) for y in E] for x in E])
NEG = np.array([(-A0(x)) % 5 + 5 * ((-A1(x)) % 5) for x in E])
INV = np.array([0] + [int(np.where(MUL[x] == 1)[0][0]) for x in range(1, 25)])
D = 5                                                                        # the element d, d^2 = 2


def primitive():
    for g in range(2, 25):
        x, n = g, 1
        while x != 1:
            x, n = MUL[x, g], n + 1
        if n == 24:
            return g


XI = primitive()
LOG = np.full(25, -1)
_x = 1
for _n in range(24):
    LOG[_x] = _n
    _x = MUL[_x, XI]
ETA = np.array([0] + [1 if LOG[x] % 2 == 0 else -1 for x in range(1, 25)])
PSI = np.exp(2j * np.pi * (2 * A0(E)) / 5)                                   # the trace to F_5 is 2 a_0


def mm(g, h):
    a, b, c, d = g
    p, q, r, s = h
    return (int(ADD[MUL[a, p], MUL[b, r]]), int(ADD[MUL[a, q], MUL[b, s]]), int(ADD[MUL[c, p], MUL[d, r]]), int(ADD[MUL[c, q], MUL[d, s]]))


def closure(gens):
    I = (1, 0, 0, 1)
    seen, order, parent = {I: 0}, [I], [None]
    for g in order:
        for k, s in enumerate(gens):
            h = mm(g, s)
            if h not in seen:
                seen[h] = len(order)
                order.append(h)
                parent.append((seen[g], k))
    return order, seen, parent


def weil(sign=-1):
    U = lambda b: np.diag(PSI[MUL[b, MUL[E, E]]])
    S = sign / 5 * PSI[MUL[2, MUL]]                                          # f -> -(1/5) sum psi(2 x y) f(y)
    gens = [(1, 1, 0, 1), (1, D, 0, 1), (0, 1, int(NEG[1]), 0)]
    return gens, [U(1), U(D), S]


def chars(sign=-1):
    gens, M = weil(sign)
    order, ix, par = closure(gens)
    n = len(order)
    rho = np.empty((n, 25, 25), complex)
    rho[0] = np.eye(25)
    for k in range(1, n):
        p, s = par[k]
        rho[k] = rho[p] @ M[s]
    err = max(np.abs(rho @ M[s] - rho[[ix[mm(g, gens[s])] for g in order]]).max() for s in range(3))
    refl = np.zeros((25, 25))
    refl[E, NEG] = 1
    chi = np.einsum("kii->k", rho)
    even = (chi + np.einsum("kij,ji->k", rho, refl)) / 2
    return order, ix, err, chi, even


def closed(order):
    G = lambda t: 25 if t == 0 else -5 * ETA[t]
    out = []
    for a, b, c, d in order:
        if c == 0:
            out.append(25 if (a == 1 and b == 0) else -5 * ETA[MUL[2, b]] if a == 1 else ETA[a])
        else:
            tr = ADD[ADD[a, d], NEG[2]]
            out.append(-(ETA[c] / 5) * G(MUL[MUL[2, tr], INV[c]]))
    return np.array(out)


def series(order, ks):
    """P_k(g): the sum over the lines g fixes of psi_k(eigenvalue)"""
    lines = [(1, m) for m in range(25)] + [(0, 1)]
    z = {k: np.zeros(len(order), complex) for k in ks}
    for n, (a, b, c, d) in enumerate(order):
        for x, y in lines:
            u, v = ADD[MUL[a, x], MUL[b, y]], ADD[MUL[c, x], MUL[d, y]]
            lam = u if x else v
            if MUL[lam, y] == v and MUL[lam, x] == u:
                for k in ks:
                    z[k][n] += np.exp(2j * np.pi * k * LOG[lam] / 24)
    return z


class W:
    """Z[omega], omega^2 = omega - 1"""

    def __init__(s, x, y=0):
        s.x, s.y = x, y
    __add__ = lambda s, o: W(s.x + o.x, s.y + o.y)
    __neg__ = lambda s: W(-s.x, -s.y)
    __mul__ = lambda s, o: W(s.x * o.x - s.y * o.y, s.x * o.y + s.y * o.x + s.y * o.y)
    __eq__ = lambda s, o: (s.x, s.y) == (o.x, o.y)
    norm = lambda s: s.x ** 2 + s.x * s.y + s.y ** 2

    def red(s):                                                              # omega -> 3 + 3 d
        return (s.x + 3 * s.y) % 5 + 5 * ((3 * s.y) % 5)


def wm(*Ms):
    out = Ms[0]
    for M in Ms[1:]:
        out = [[out[i][0] * M[0][j] + out[i][1] * M[1][j] for j in (0, 1)] for i in (0, 1)]
    return out


winv = lambda M: [[M[1][1], -M[0][1]], [-M[1][0], M[0][0]]]


def orbits(k, P):
    """vectors of F_25^2 less 0, modulo the scalars that psi_k sends to 1; orbits under the matrices P"""
    ker = [x for x in range(1, 25) if (k * LOG[x]) % 24 == 0]
    cls = {}
    for v in itertools.product(range(25), repeat=2):
        if v != (0, 0) and v not in cls:
            for x in ker:
                cls[(int(MUL[x, v[0]]), int(MUL[x, v[1]]))] = v
    reps = sorted(set(cls.values()))
    todo, n = set(reps), 0
    while todo:
        n += 1
        stack = [todo.pop()]
        while stack:
            x, y = stack.pop()
            for a, b, c, d in P:
                h = cls[(int(ADD[MUL[a, x], MUL[b, y]]), int(ADD[MUL[c, x], MUL[d, y]]))]
                if h in todo:
                    todo.remove(h)
                    stack.append(h)
    return len(reps), n


def run(plant=None):
    r = {}
    order, ix, err, chi, w = chars(+1 if plant == "sign" else -1)
    n = len(order)
    r["R1"] = bool(n == 15600 and err < 1e-9 and np.abs(chi - closed(order)).max() < 1e-7)
    if plant == "sign":
        return r
    sq = np.array([ix[mm(g, g)] for g in order])
    P = series(order, (2, 4, 6, 10))
    ks = (2, 4, 10) if plant == "series" else (2, 6, 10)
    L2 = (w ** 2 - w[sq]) / 2
    ip = np.array([[np.vdot(P[j], P[k]) / n for k in ks] for j in ks])
    fs = [np.sum(P[k][sq]) / n for k in ks]
    r["R2"] = bool(np.abs(L2 - sum(P[k] for k in ks)).max() < 1e-7 and np.abs(ip - np.eye(3)).max() < 1e-9 and np.abs(np.array(fs) - 1).max() < 1e-9)
    # the registers: so(16) = the exterior square of W_13 + R^3
    h3 = [(1 + 2 * np.cos(2 * np.pi * j / 5), 2 * j % 5, True) for j in range(5)] + [(-1.0, 0, False)] * 5   # sgn + V_2 on D_5
    c3 = lambda j: 1 + 2 * np.cos(2 * np.pi * j / 5)
    geo = L2 + 3 * w + 3
    form = lambda c, c2: np.sum(c ** 2 + c2).real / 2
    g_forms, g_com = form(geo, geo[sq]) / n, np.sum(np.abs(geo) ** 2) / n
    f = c = 0.0
    for t, j2, rot in h3:
        t2 = c3(j2)                                                          # the character of h^2 (a reflection squares to 1)
        V = L2 + w * t + (t * t - t2) / 2
        t4 = c3(2 * j2)
        V2 = L2[sq] + w[sq] * t2 + (t2 * t2 - t4) / 2
        f, c = f + form(V, V2), c + np.sum(np.abs(V) ** 2)
    want = (16, 7) if plant == "forms" else (15, 7)
    r["R3"] = bool(max(abs(g_forms - want[0]), abs(g_com - 21), abs(f / n / 10 - want[1]), abs(c / n / 10 - 7)) < 1e-7)
    o, one, zero = W(0, 1), W(1), W(0)
    a, b = [[one, one], [zero, one]], [[one, zero], [o, one]]
    wd = wm(b, winv(a), winv(b), a)
    lam = wm(wd, a, winv(b), winv(a), b)
    red = lambda M: (M[0][0].red(), M[0][1].red(), M[1][0].red(), M[1][1].red())
    m1, d3 = int(NEG[1]), 15
    U = [ix[(1, x, 0, 1)] for x in range(25)]
    r["R4"] = bool(wm(a, wd) == wm(wd, b) and wm(a, lam) == wm(lam, a) and red(lam) == (m1, int(NEG[d3]), 0, m1)
                   and len(closure([red(a), red(b)])[0]) == 15600
                   and all(np.abs(P[k][U] - np.array([26] + [1] * 24)).max() < 1e-9 for k in (2, 6, 10)))
    diff = (P[2] + P[10] - 2 * P[6]).real
    cnt = {v: int((np.abs(diff - v) < 1e-7).sum()) for v in (-6, 0, 6)}
    mU = [ix[(m1, int(NEG[x]), 0, m1)] for x in range(25)]
    r["R5"] = cnt == {-6: 1300, 0: 13000, 6: 1300} and bool(np.abs(diff[U + mU]).max() < 1e-9)
    trace = np.array([ADD[g[0], g[3]] for g in order])
    by = {t: sorted(set(np.round(diff[trace == t]).astype(int))) for t in range(25)}
    alone = all(len(v) == 1 for v in by.values())
    bound, bad = 7 + 21 ** 0.5, []
    for x, y in itertools.product(range(-9, 10), repeat=2):
        t = W(x, y)
        m = (t * t + W(-4)).norm()
        size = t.norm() + m ** 0.5
        if size < bound - 1e-9 and not (y == 0 and abs(x) <= 2) and by[t.red()] != [0]:
            bad.append((x, y))
    ab = wm(a, b)
    t = ab[0][0] + ab[1][1]
    if plant == "witness":
        t = t + one
    r["R6"] = bool(alone and not bad and t == W(2, 1) and t.norm() == 7 and (t * t + W(-4)).norm() == 21 and by[t.red()] == [6])
    r["R7"] = [orbits(k, [red(a), red(lam)]) for k in (2, 6, 10)] == [(312, 24), (104, 8), (312, 24)]
    if plant is None:
        print("  report: representation error %.1e; the traces where the difference is not 0 (a_0 + 5 a_1): %s" % (
            err, {t: v[0] for t, v in by.items() if v != [0]}))
    return r


def main():
    if "--control" in sys.argv:
        got = {p: not run(p)[k] for p, k in (("sign", "R1"), ("series", "R2"), ("forms", "R3"), ("witness", "R6"))}
        print("CONTROL: each planted fault fails its line:", all(got.values()), got)
        return 1 if all(got.values()) else 0
    r = run()
    for k, v in r.items():
        print("DECISIVE: %s holds: %s" % (k, v))
    print("DECISIVE: VERDICT: the card holds where this seat checks it (R1 to R7): %s" % all(r.values()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
