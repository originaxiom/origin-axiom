#!/usr/bin/env python3
"""The web seat's peer check of queue card Q0267 (fam3-v1-high-01): the 216-point quotient of O_243, nine blocks of dimension 72, the
active block's traces, and the modulo-729 split of the 81 bundles. This seat's own code (numpy); nothing of the producer's is read or run,
nor any code of main's arcs B2013 to B2017. Exact integers and Z[omega] throughout. Nothing is compared with any measured value.

    python3 relays/chat1_2026-12-24_peer_q0267/q0267_check.py              # the check; prints the verdict, exits 0
    python3 relays/chat1_2026-12-24_peer_q0267/q0267_check.py --control    # each plant in turn; exits 1 if all are caught

METHOD. tower.py (beside this file) builds the orbits as permutations and finds kernels by sifting through the layers modulo 3^j, closed
under cubes, commutators and conjugation, so that every group order is exact. The maps and definitions are the card's.

THE CONDITION, written before the first run. The card holds where this seat checks it iff:
  M1. |O_9|, |O_27|, |O_243| = 8, 72, 5832; |G_3| = 216, |G_5| = 52488; K_p = K_cusp^-3 o (L^4 R^-4)^9 fixes (3, 3, 3) and sends (3, 3, 6)
      to (165, 84, 6); C and K_p commute, have order 3 and generate a group of order 9, which is |G_5| / |O_243|, the stabiliser's order.
  M2. A_243 = ker(G_5 -> G_3) has order 243 and is abelian; K_27 = [C, A_243] has order 27, is normal, contains the cubes of A_243 and
      moves every point; its orbits number 216; A_243 / K_27 has order 9 and K_p, L^12 generate it; modulo K_27: K_cusp^3 = (L R)^3 = K_p^-1,
      R^12 = (L^4 R^-4)^3 = L^-12, L^12 is central, L and R invert K_p.
  M3. The nine blocks: for each (m, c) the monomial matrices of the card on 72 points respect all relations tested (images of products on
      200 random words), their traces and sector dimensions do not change under a random transversal, and C's sectors are [26, 23, 23] at (0, 0),
      (1, 2), (2, 1) and [24, 24, 24] at the other six.
  M4. On (1, 2): tr H_1 and tr H_2 by sector = [165, 138, 129]; tr K_skew^2 = [0, 55404, 43740]; tr K_skew^3 = [0, -839808, 308367], in all
      -3^12; +3^12 on (2, 1); 0 in all on every other block.
  M5. Modulo 729: |O| = 52488, |G_6| = 114791256, |H_6| = 2187, |[H_6, H_6]| = 27, H_6 abelianised is [3, 3, 9]; with A = ker(G_6 -> G_3), of order
      3^12: [A, A] <= [C, Z(A)]; A / <[A, A], [C, A]> is [3, 3, 9], and maps 3 to 1 onto the 27 restrictions; each restriction has
      243 extensions to linear characters of A; so every one of the 81 bundles splits as 34992 + 17280 + 216.
  M6. The 216-dimensional core: 27 of the 81 characters have order at most 3, with C-sectors [23, 23, 26], [24, 24, 24], [24, 24, 24] up to
      order in its three 72-dimensional summands; the other 54 have three summands of type [23, 24, 25]; for the trivial one the sum is
      [74, 71, 71]. And C's trace on the whole bundle, from its fixed points on O_729, equals its trace on the core (this seat's cross-check of
      "C-free" for the other two parts).
PLANTS: K_cusp^3 in place of L^12 (M2), the block (0, 0) called active (M4), the block (1, 0) called active (M4), [A, A] left out of the
divisor in M5.
"""
import itertools
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tower import Filtered, Tower, kernel  # noqa: E402

RNG = np.random.default_rng(267)


def uniq(gs):
    seen, out = set(), []
    for g in gs:
        b = g.tobytes()
        if b not in seen:
            seen.add(b)
            out.append(g)
    return out


class Z:
    """matrices over Z[omega], omega^2 = -1 - omega"""

    def __init__(s, a, b):
        s.a, s.b = a, b

    def __add__(s, t):
        return Z(s.a + t.a, s.b + t.b)

    def __sub__(s, t):
        return Z(s.a - t.a, s.b - t.b)

    def __matmul__(s, t):
        bd = s.b @ t.b
        return Z(s.a @ t.a - bd, s.a @ t.b + s.b @ t.a - bd)

    def dag(s):
        return Z((s.a - s.b).T, -s.b.T)

    def times(s, u, v):
        return Z(u * s.a - v * s.b, u * s.b + v * s.a - v * s.b)

    def tr(s):
        return int(np.trace(s.a)), int(np.trace(s.b))

    def eq(s, t):
        return (s.a == t.a).all() and (s.b == t.b).all()


W = [(1, 0), (0, 1), (-1, -1)]


def tr3(C, M):
    """the traces of M on the three sectors of C (M commutes with C): (1/3) sum_r omega^(-q r) tr(C^r M)"""
    t = [M.tr(), (C @ M).tr(), (C @ C @ M).tr()]
    out = []
    for q in range(3):
        a = b = 0
        for r in range(3):
            u, v = W[(-q * r) % 3]
            x, y = t[r]
            a, b = a + u * x - v * y, b + u * y + v * x - v * y
        assert a % 3 == 0 and b == 0, (a, b)
        out.append(a // 3)
    return out


def part_a(plant=None):
    r = {}
    T, T3 = Tower(5), Tower(3)
    L, R, C, o, inv, pw = T.L, T.R, T.C, T.o, T.inv, T.pw
    Kc = o(inv(R), inv(L), R, L)
    base = o(pw(L, 4), pw(R, -4))
    Kp = o(pw(Kc, -3), pw(base, 9))
    n3, g3 = kernel(T, 3)
    A = Filtered(T, uniq(g3), 3, (L, R))
    p0 = T.index((3, 3, 3))
    r["M1"] = (Tower(2).size, T3.size, T.size) == (8, 72, 5832) and n3 == 216 and n3 * A.order == 52488 and Kp[p0] == p0 and \
        C[p0] == p0 and tuple(T.pts[Kp[T.index((3, 3, 6))]]) == (165, 84, 6) and (o(C, Kp) == o(Kp, C)).all() and \
        (pw(Kp, 3) == T.id).all() and (Kp != T.id).any() and not any((Kp == pw(C, j)).all() for j in range(3)) and 52488 // 5832 == 9
    EA = A.elements()
    abel = all((o(a[1], b[1]) == o(b[1], a[1])).all() for a in A.basis for b in A.basis)
    K = Filtered(T, [T.com(C, a[1]) for a in A.basis], 3)                    # A abelian: a -> [C, a] is a homomorphism on it
    EK = K.elements()
    setK = {k.tobytes() for k in EK}
    eq = lambda g, h: o(g, inv(h)).tobytes() in setK
    normal = all(o(g, k[1], inv(g)).tobytes() in setK for g in (L, R) for k in K.basis)
    free = all((EK[i] != T.id).all() for i in range(27) if (EK[i] != T.id).any())
    orb = EK.min(axis=0)
    L12 = pw(L, 12)
    second = pw(Kc, 3) if plant == "collinear" else L12
    span = {o(pw(Kp, a), pw(second, b), k).tobytes() for a in range(3) for b in range(3) for k in EK}
    allA = {a.tobytes() for a in EA}
    r["M2"] = A.order == 243 and abel and K.order == 27 and normal and all(pw(a[1], 3).tobytes() in setK for a in A.basis) and free and \
        len(set(orb.tolist())) == 216 and span == allA and eq(pw(Kc, 3), inv(Kp)) and eq(pw(o(L, R), 3), inv(Kp)) and eq(pw(R, 12), inv(L12)) and \
        eq(pw(base, 3), inv(L12)) and all(eq(o(g, L12, inv(g)), L12) for g in (L, R)) and all(eq(o(g, Kp, inv(g)), inv(Kp)) for g in (L, R))
    if plant == "collinear":
        return r
    # the class of an element of A_243 modulo K_27, as exponents (b, d) of K_p and L^12, read from its images of a few points
    probe = [0, 1, 700, 1501, 2222, 3333, 4444, 5800]
    table = {}
    for b in range(3):
        for d in range(3):
            for k in EK:
                table[tuple(o(k, pw(Kp, b), pw(L12, d))[probe].tolist())] = (b, d)
    assert len(table) == 243
    red = T3.perm(T.pts % 27)
    u0 = T3.index((3, 3, 3))

    def transversal(rand):
        t, todo = {u0: T.id}, [u0]
        while todo:
            u = todo.pop(0)
            gens = [L, R] if not rand else [(L, R)[i] for i in RNG.permutation(2)]
            for g in gens:
                v = int(red[g[t[u][p0]]])
                if v not in t:
                    h = o(g, t[u])
                    if rand:                                                 # another choice: t_u times a random element of A x <C>
                        h = o(h, EA[RNG.integers(243)], pw(C, int(RNG.integers(3))))
                    t[v] = h
                    todo.append(v)
        return t
    X = o(C, L, inv(C))
    gens = {"L": L, "R": R, "Li": inv(L), "Ri": inv(R), "X": X, "Xi": inv(X), "C": C, "K": Kc, "Ki": inv(Kc)}
    Cp = [pw(C, j) for j in range(3)]
    at = np.array(probe)

    def exponents(g, t):
        out = {}
        for u, tu in t.items():
            v = int(red[g[tu[p0]]])
            ti = inv(t[v])
            im = ti[g[tu]]                                                    # in A x <C>
            low = red[im]
            a = next(j for j in range(3) if (low == red[Cp[j]]).all())
            ka = tuple(o(im, Cp[(3 - a) % 3])[at].tolist())
            out[u] = (v,) + table[ka] + (a,)
        return out

    def matrix(ex, m, c):
        A0, B0 = np.zeros((72, 72), dtype=np.int64), np.zeros((72, 72), dtype=np.int64)
        for u, (v, b, d, _) in ex.items():
            A0[v, u], B0[v, u] = W[(m * b + c * d) % 3]
        return Z(A0, B0)
    t1, t2 = transversal(False), transversal(True)
    E1, E2 = {g: exponents(p, t1) for g, p in gens.items()}, {g: exponents(p, t2) for g, p in gens.items()}
    words = [[list(gens)[i] for i in RNG.integers(0, 9, RNG.integers(2, 7))] for _ in range(200)]
    prods = []
    for w in words:
        g = T.id
        for q in w:
            g = o(g, gens[q])
        prods.append((w, exponents(g, t1)))
    dims, good, tr = {}, True, {}
    for m, c in itertools.product(range(3), repeat=2):
        res = []
        for E in (E1, E2):
            M = {g: matrix(E[g], m, c) for g in gens}
            one = Z(np.eye(72, dtype=np.int64), np.zeros((72, 72), dtype=np.int64))
            if E is E1:
                good &= all((M[g] @ M[g].dag()).eq(one) for g in M) and (M["L"] @ M["Li"]).eq(one) and (M["R"] @ M["C"]).eq(M["L"])
                for w, ex in prods:
                    P = one
                    for q in w:
                        P = P @ M[q]
                    good &= P.eq(matrix(ex, m, c))
            Cm = M["C"]
            C2 = Cm @ Cm
            sym = lambda Q: Q + Cm @ Q @ C2 + C2 @ Q @ Cm
            Ks = sym(M["K"])
            Y1, Y2 = sym(M["L"] + M["X"] + M["Ri"]) + Ks, sym(M["R"] + M["Li"] + M["Xi"]) + Ks
            H1, H2 = Y1 @ Y1.dag(), Y2 @ Y2.dag()
            S = (H1 @ H2 - H2 @ H1).times(1, 2)
            res.append((tr3(Cm, one), tr3(Cm, H1), tr3(Cm, H2), tr3(Cm, S @ S), tr3(Cm, S @ S @ S)))
        good &= res[0] == res[1]
        dims[(m, c)], tr[(m, c)] = res[0][0], res[0]
    act = {"flat": (0, 0), "inactive": (1, 0)}.get(plant, (1, 2))
    r["M3"] = bool(good and all(dims[q] == ([26, 23, 23] if q in ((0, 0), (1, 2), (2, 1)) else [24, 24, 24]) for q in dims))
    x = tr[act]
    r["M4"] = x[1] == x[2] == [165, 138, 129] and x[3] == [0, 55404, 43740] and x[4] == [0, -839808, 308367] and sum(x[4]) == -3 ** 12 and \
        sum(tr[(2, 1)][4]) == 3 ** 12 and all(sum(tr[q][4]) == 0 for q in tr if q not in ((1, 2), (2, 1)))
    r["report"] = {q: tr[q] for q in tr}
    return r


class Sub:
    """a subgroup of the filtered group F given by generators, by sifting inside F's filtration (cubes and commutators closed)"""

    def __init__(s, T, gens):
        s.f = Filtered(T, uniq(gens), 0)
        s.order, s.basis = s.f.order, [b[1] for b in s.f.basis]
        s.has = s.f.has


def invariants(T, G, D):
    """the abelian group G / D: its order and the counts of elements killed by 3 and by 9, as the list of invariant factors"""
    p3 = Sub(T, [T.pw(b, 3) for b in G.basis] + D.basis)                     # (G/D)^3 for abelian G/D
    p9 = Sub(T, [T.pw(b, 9) for b in G.basis] + D.basis)
    n0, n1, n2 = (len(q.basis) for q in (G, p3, p9))
    n3 = len(D.basis)
    a, b, c = n0 - n1, n1 - n2, n2 - n3                                       # ranks of G/3G, 3G/9G, 9G/27G...
    return [3] * (a - b) + [9] * (b - c) + [27] * c


def part_b(plant=None):
    r = {}
    T, T3 = Tower(6), Tower(3)
    L, R, C, o, inv, pw = T.L, T.R, T.C, T.o, T.inv, T.pw
    n3, g3 = kernel(T, 3)
    A = Filtered(T, uniq(g3), 3, (L, R))
    p0 = T.index((3, 3, 3))
    # the stabiliser of p0 in A: orbit and Schreier generators
    t, todo, sg = {p0: T.id}, [p0], []
    while todo:
        x = todo.pop()
        for b in A.basis:
            y = int(b[1][x])
            g = o(b[1], t[x])
            if y not in t:
                t[y] = g
                todo.append(y)
            else:
                sg.append((y, g))
    st = [o(inv(t[y]), g) for y, g in sg[::7]]                              # a sample first; closed up below until the order is right
    HA = Sub(T, st)
    if HA.order * len(t) != A.order:
        HA = Sub(T, [o(inv(t[y]), g) for y, g in sg])
    H = Sub(T, HA.basis)                                                     # H_6 = HA extended by C, handled by hand below
    hord = 3 * HA.order
    assert all(HA.has(o(C, b, inv(C))) for b in HA.basis) and all((b[p0] == p0) for b in HA.basis)
    # [H, H] is generated, as a normal subgroup, by the commutators of generators
    cg = [T.com(a, b) for a in HA.basis for b in HA.basis] + [T.com(C, a) for a in HA.basis]
    DH = Sub(T, cg)
    while True:
        more = [o(g, d, inv(g)) for g in HA.basis + [C] for d in DH.basis]
        if all(DH.has(q) for q in more):
            break
        DH = Sub(T, DH.basis + more)
    inH = invariants(T, HA, DH)                                              # H^ab = <C> x HA/DH, if C^3 = 1 (it is)
    r_h = (hord, DH.order, sorted([3] + inH))
    basis = [b[1] for b in A.basis]
    DA = Sub(T, [T.com(a, b) for a in basis for b in basis])
    dn = all(DA.has(o(g, d, inv(g))) for g in basis for d in DA.basis)
    CA = [T.com(C, a) for a in basis]
    # the centre of A: elements commuting with the basis. A / Z(A) embeds by commutators; found by solving over the layers' exponents
    E = central(T, A)
    ZA = Sub(T, E)
    CZ = Sub(T, [T.com(C, z) for z in ZA.basis])
    inside = all(CZ.has(d) for d in DA.basis)
    Q = Sub(T, (DA.basis if plant != "noDA" else []) + CA)
    while True:                                                               # <[A, A], [C, A]> is normal in A
        more = [o(g, d, inv(g)) for g in basis for d in Q.basis]
        if all(Q.has(q) for q in more):
            break
        Q = Sub(T, Q.basis + more)
    AA = Sub(T, basis)
    core_inv = invariants(T, AA, Q)
    HD = Sub(T, HA.basis + DA.basis)
    lin = A.order // HD.order                                                 # characters of A that extend a given one of HA
    HQ = Sub(T, HA.basis + Q.basis)
    fixed = A.order // HQ.order                                               # those fixed by C
    # a character of H restricted to HA must be trivial on HA n [A, A] for this; and the 27 restrictions are those trivial on [H, H]
    meet = HA.order * DA.order // HD.order
    meetQ = HA.order * Q.order // HQ.order
    r["M5"] = T.size == 52488 and n3 * A.order == 114791256 and A.order == 3 ** 12 and r_h == (2187, 27, [3, 3, 9]) and dn and inside and \
        core_inv == [3, 3, 9] and lin == 243 and fixed == 3 and HA.order // DH.order == 27 and meetQ == DH.order and meet <= DH.order and \
        all(DH.has(d) for d in intersection(T, HA, DA)) and (52488 - 72 * lin, 72 * (lin - fixed), 72 * fixed) == (34992, 17280, 216)
    r["report"] = dict(H=r_h, Z=ZA.order, DA=DA.order, CZ=CZ.order, Q=Q.order, core=core_inv, lin=lin, fixed=fixed, meet=meet, meetQ=meetQ)
    if plant == "noDA":
        return r
    # M6: the 81 characters of A / Q, each with three choices on C: 72-dimensional summands; the C-trace from the C-fixed points of O_27
    red = T3.perm(T.pts % 27)
    u0, fix = T3.index((3, 3, 3)), [i for i in range(72) if T3.C[i] == i]
    tt, todo = {u0: T.id}, [u0]
    while todo:
        u = todo.pop(0)
        for g in (L, R):
            v = int(red[g[tt[u][p0]]])
            if v not in tt:
                tt[v] = o(g, tt[u])
                todo.append(v)
    twist = [o(inv(tt[u]), C, tt[u], inv(C)) for u in fix]                   # in A: t_u^-1 C t_u = a_u C
    coords = Cyclic(T, AA, Q)
    au = [coords.of(a) for a in twist]
    hb = [coords.of(b) for b in HA.basis]
    # C-trace on the summand for eta: sum over the fixed points of eta(a_u) (times the value on C); eta in ninths
    fam = {}
    for eta in itertools.product(*[range(q) for q in coords.inv]):
        val = lambda v: sum(e * x * (9 // q) for e, x, q in zip(eta, v, coords.inv)) % 9
        res = tuple(val(h) for h in hb)
        fam.setdefault(res, []).append([val(a) for a in au])
    ok6, le3, nine, triv = len(fam) == 27, 0, 0, None
    cnt = Tally()
    f6 = [i for i in np.flatnonzero(T.C == T.id)]
    for res, trs in fam.items():
        order3 = all(x % 3 == 0 for x in res)
        types = []
        for tr_ in trs:
            d = sector(tr_)
            types.append(d)
        flat = sorted(sorted(d) for d in types)
        if order3:
            le3 += 3
            ok6 &= flat == [[23, 23, 26], [24, 24, 24], [24, 24, 24]]
        else:
            nine += 3
            ok6 &= flat == [[23, 24, 25]] * 3
        if not any(res):
            triv = [sum(d[q] for d in types) for q in range(3)]
        cnt.add(tuple(map(tuple, flat)))
    # the whole bundle's C-trace, from C's fixed points on O_729: h_x = t_x^-1 C t_x in H_6, its class under each character of H
    pts_ok, whole = True, {}
    trans = {}
    for x in f6:
        u = int(red[x])
        y = int(inv(tt[u])[x])                                               # in the fibre over (3, 3, 3)
        trans[x] = o(tt[u], t[y])
        assert trans[x][p0] == x
        h = o(inv(trans[x]), C, trans[x], inv(C))
        pts_ok &= bool(h[p0] == p0) and HA.has(h)
        whole[x] = coords.of(h)                                              # HA -> A / Q; the restriction of eta is what matters
    agree = True
    for eta in itertools.product(*[range(q) for q in coords.inv]):
        val = lambda v: sum(e * x * (9 // q) for e, x, q in zip(eta, v, coords.inv)) % 9
        res = tuple(val(h) for h in hb)
        a = np.zeros(9, dtype=int)
        for x in f6:
            a[val(whole[x])] += 1
        b = np.zeros(9, dtype=int)
        for tr_ in fam[res]:
            for e in tr_:
                b[e] += 1
        agree &= same(a, b)
    r["M6"] = bool(ok6 and le3 == 27 and nine == 54 and sorted(triv, reverse=True) == [74, 71, 71] and triv[0] == 74 and pts_ok and agree)
    r["report6"] = dict(trivial=triv, fixed_points=(len(fix), len(f6)), le3=le3, nine=nine, types=cnt.d, agree=bool(agree))
    return r


class Tally:
    def __init__(s):
        s.d = {}

    def add(s, k):
        s.d[k] = s.d.get(k, 0) + 1


def same(a, b):
    """two sums of ninth roots of unity are equal: a - b is constant on cosets of the cube roots"""
    d = a - b
    return all(d[i] == d[i + 3] == d[i + 6] for i in range(3))


def sector(vals):
    """the dimensions of C's sectors on 72 dimensions from its trace, a sum of three ninth roots; C^2's trace is the conjugate"""
    import cmath
    z = sum(cmath.exp(2j * cmath.pi * v / 9) for v in vals)
    out = []
    for q in range(3):
        w = cmath.exp(-2j * cmath.pi * q / 3)
        x = (72 + 2 * (w * z).real) / 3
        assert abs(x - round(x)) < 1e-9, x
        out.append(round(x))
    return out


def central(T, A):
    """generators of the centre of A, by linear algebra on exponents: A / [A, A] ... done directly: intersect the kernels of a -> [a, b]"""
    cur = [b[1] for b in A.basis]
    for b in [q[1] for q in A.basis]:
        # the centraliser of b in the group generated by cur: orbit of b under conjugation, Schreier generators
        t, todo, gens = {b.tobytes(): T.id}, [(b, T.id)], []
        while todo:
            x, g = todo.pop()
            for c in cur:
                y = T.o(c, x, T.inv(c))
                h = T.o(c, g)
                q = y.tobytes()
                if q not in t:
                    t[q] = h
                    todo.append((y, h))
                else:
                    gens.append(T.o(T.inv(t[q]), h))
        cur = Sub(T, gens).basis
    return cur


def intersection(T, U, V):
    """generators of U n V for a normal V: U acts on the cosets of V; elements of U in V, by Schreier generators"""
    reps, gens = [T.id], []
    todo = [T.id]
    while todo:
        g = todo.pop()
        for u in U.basis:
            h = T.o(u, g)
            q = next((x for x in reps if V.has(T.o(T.inv(x), h))), None)
            if q is None:
                reps.append(h)
                todo.append(h)
            else:
                gens.append(T.o(T.inv(q), h))
    return Sub(T, gens).basis


class Cyclic:
    """coordinates on the abelian group A / Q = [3, 3, 9]"""

    def __init__(s, T, A, Q):
        s.T, s.Q = T, Q
        nine = next(b for b in A.basis if not Q.has(T.pw(b, 3)))
        s.g, s.inv = [nine], [9]
        cur = Sub(T, Q.basis + [nine])
        for b in A.basis:
            if not cur.has(b):
                k = next(k for k in range(3) if Q.has(T.o(T.pw(b, 3), T.pw(nine, 3 * k))))
                g = T.o(b, T.pw(nine, k))
                assert Q.has(T.pw(g, 3))
                s.g.append(g)
                s.inv.append(3)
                cur = Sub(T, cur.basis + [g])
        assert s.inv == [9, 3, 3] and cur.order == A.order

    def of(s, a):
        for v in itertools.product(range(9), range(3), range(3)):
            x = s.T.id
            for g, e in zip(s.g, v):
                x = s.T.o(x, s.T.pw(g, e))
            if s.Q.has(s.T.o(s.T.inv(x), a)):
                return v
        raise ValueError


def main():
    if "--control" in sys.argv:
        got = {"K_cusp^3 for L^12": not part_a("collinear")["M2"], "block (0, 0) active": not part_a("flat")["M4"],
               "block (1, 0) active": not part_a("inactive")["M4"], "[A, A] left out": not part_b("noDA")["M5"]}
        print("CONTROL: each planted fault fails its line:", all(got.values()), got)
        return 1 if all(got.values()) else 0
    a, b = part_a(), part_b()
    for q, v in a["report"].items():
        print("  report: block %s: sectors %s, tr H_1 %s, tr H_2 %s, tr K_skew^2 %s, tr K_skew^3 %s" % ((q,) + v))
    print("  report: modulo 729:", b["report"])
    print("  report: the core:", b["report6"])
    r = {k: v for d in (a, b) for k, v in d.items() if k.startswith("M")}
    for k, v in r.items():
        print("DECISIVE: %s holds: %s" % (k, bool(v)))
    print("DECISIVE: VERDICT: the card holds where this seat checks it (M1 to M6): %s" % all(r.values()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
