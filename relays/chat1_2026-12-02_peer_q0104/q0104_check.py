#!/usr/bin/env python3
"""The web seat's peer check of queue card Q0104 (fam3-v1-high-01; refiles Q0027: the mod-81 census of halving orbits,
the G_3 and G_4 subgroup-class theorems, the mod-243 new-fibre minimal polynomial, and the cusp-cone law M_ab), in
part. A second computation in this seat's own code (python-flint, sympy). Nothing of the producer's is read or run;
no code of main's arcs B2013 to B2017 is read. Nothing is compared with any measured value.

    python3 relays/chat1_2026-12-02_peer_q0104/q0104_check.py              # the check; prints the verdict, exits 0
    python3 relays/chat1_2026-12-02_peer_q0104/q0104_check.py --control    # each plant alone in turn; exits 1 if all
                                                                           # are caught
    python3 relays/chat1_2026-12-02_peer_q0104/q0104_check.py --plant U3   # one plant alone; exits 1 if caught

THE CARD, through the mask. L(x, y, z) = (x, z, xz - y), R(x, y, z) = (z, y, yz - x) mod N; C : (x, y, z) -> (y, z, x)
and sigma : (x, y, z) -> (y, x, xy - z) (their words in L, R are masked; the maps are not); W_6 = sum_{j=0}^{2} C^j (L +
R) C^-j (the 6 and the range masked, read so); H_0 the C-neutral and H_1, H_2 the C-charged sectors; p_neu = det(x - W_6
| H_0), S = det(x - W_6 | H_1) in Z[x], h(x) = 2^-d_0 p_neu(2x) (the 2s masked, read so: halving). Category (a): h =
x(x^2 - 9) S; (a'): d_1 > 0 and h = S; strict (b): d_1 > 0, S | h, neither; (c) otherwise. G_k = Im(PSL(2, Z) ->
Sym(O_{3^k})), O_{3^k} the orbit of (3, 3, 3); rho(C) = omega, rho(sigma) = -1; M_6 the unique index-6 <C>-overgroup
class; [<C>, M_6] means <C> <= g H g^-1 <= M_6 for some g. Claims checked: across all 45 subgroup classes of G_3, H <=
ker rho iff (a'), [<C>, M_6] iff (a), and no strict (b); O_27 is (a); the census of <L, R>-orbits on (Z/81)^3 has 489
orbits and 18 halving ones, 15 of them off the cusp leaf k = 0 (k = F = x^2 + y^2 + z^2 - xyz mod 81) on k in {9, 27,
36, 54, 63}, 6 of them (a); for the cusp cones C_N with the card's seeds (0, 5, 10) mod 125, (0, 5, 35) mod 625, (7, 14,
21) mod 343, M_ab = ord(L^2 on C_N / <<[L^2, R^2]>>) / 2 = 5, 25, 7; C_{625,ab} has 600 points, and minpoly(20 + 16
cos(pi/25)) divides det(u - (W_6 | C_625)^2) through it; 6 - 2 sqrt(5 + 4 cos(pi/M)) = (2/3) pi^2 M^-2 - (1/54) pi^4
M^-4 + O(M^-6).

READINGS. "Halving" is Category (a) or (a'). Coset spaces are left cosets with the left action (the right-coset space of
the card gives the same categories: its W_6 is this one's transpose, and S is the same on H_1 and H_2). S is computed
through H_1 + H_2 as a rational space, whose characteristic polynomial is S^2 when S is real (the card says S is in
Z[x]); so h = S is tested as h^2 = S^2, h = x(x^2 - 9) S as h^2 = x^2 (x^2 - 9)^2 S^2, and S | h as S^2 | h^2. For the
coset spaces and O_27, exactly over Q; for the mod-81 census, modulo the prime 2^61 - 1, for every orbit with d_1 <=
1500; if any orbit is larger, the census's halving claims are reported, not judged. The quotient C_N / <<c>>, c = [L^2,
R^2], is the finest <L, R>-invariant partition with y ~ c(y), by union-find.

WHAT THIS SEAT KNEW BEFORE: the Markoff tower, G_3 of order 216, O_27 and O_81, the halving defects (PEER_Q0051,
Q0092, Q0154, Q0155, Q0017 of today); the honeycomb law at mod 81 (PEER_Q0064, Q0081, Q0175). It has not peered Q0027.
No prior on the subgroup classes, the census counts or M_ab. Not blind to the mass ratios (W-L1); nothing here uses
them.

THE CONDITION, written before this script's first run. The card holds where this seat checks it iff U1 to U3 hold:
  U1. G_3 = <L, R> on O_27 has order 216 and contains C and sigma; rho is a well-defined homomorphism; its subgroups
      fall into 45 conjugacy classes; exactly one class of index-6 subgroups contains a conjugate of <C> (M_6); for
      every class, H <= ker rho iff (a'), [<C>, M_6] iff (a), and none is strict (b).
  U2. O_27 is (a); (Z/81)^3 has 489 <L, R>-orbits; if every orbit has d_1 <= 1500: 18 are halving, 15 of them with k !=
      0, all those 15 with k in {9, 27, 36, 54, 63}, and 6 are (a).
  U3. M_ab = 5, 25, 7 at N = 125, 625, 343; C_{625,ab} has 600 points; the minimal polynomial of 20 + 16 cos(pi/25)
      divides det(u - W_6^2) on C_{625,ab}; and the series identity (sympy).
  A failure is a fault in the card as this seat reads it, or in this seat's reading or code; the note says which.
Reported, not judged: the class counts per category; the census's category counts and orbit sizes; |C_N| and F(seed).

PLANTS (--plant U# runs that part alone, exits 1 if caught; --control runs each alone in turn): U1 rho(sigma) = +1; U2
L's third entry xz + y in the census; U3 the commutator [L^3, R^2].

NOT CHECKED HERE: G_4's 100 classes; B2017's 41 orbits at mod 27 and 49 as such; the mod-243 new fibre, its degree-36
minimal polynomial (its coefficients are masked here) and Delta_64 < 35^32; the cusp cones at 27, 81, 243 (their seeds
are masked); the card's control and countercheck.
"""
import sys
from collections import Counter

import flint
import sympy as sp

PARTS = ["U1", "U2", "U3"]
PLANT = sys.argv[sys.argv.index("--plant") + 1] if "--plant" in sys.argv else None
CONTROL = "--control" in sys.argv
P61 = 2305843009213693951


def say(text):
    print("DECISIVE: " + text, flush=True)


def maps(N, plant=None):
    return {"L": lambda u: (u[0], u[2], (u[0] * u[2] + u[1]) % N if plant == "U2" else (u[0] * u[2] - u[1]) % N),
            "R": lambda u: (u[2], u[1], (u[1] * u[2] - u[0]) % N),
            "C": lambda u: (u[1], u[2], u[0]),
            "s": lambda u: (u[1], u[0], (u[0] * u[1] - u[2]) % N)}


def orbit_of(start, N, plant=None):
    mv = maps(N, plant)
    seen, todo = {start}, [start]
    while todo:
        u = todo.pop()
        for k in ("L", "R"):
            v = mv[k](u)
            if v not in seen:
                seen.add(v)
                todo.append(v)
    return sorted(seen)


def perms_on(pts, N, keys=("L", "R", "C")):
    mv = maps(N)
    idx = {u: i for i, u in enumerate(pts)}
    return {k: tuple(idx[mv[k](u)] for u in pts) for k in keys}


def compose(p, q):
    """p after q"""
    return tuple(p[i] for i in q)


def inverse(p):
    out = [0] * len(p)
    for i, j in enumerate(p):
        out[j] = i
    return tuple(out)


# ---------------------------------------------------------------- sectors and categories
def w6_terms(P):
    C = P["C"]
    Ci = inverse(C)
    C2, Ci2 = compose(C, C), compose(Ci, Ci)
    out = []
    for X in (P["L"], P["R"]):
        out += [X, compose(C, compose(X, Ci)), compose(C2, compose(X, Ci2))]
    return out


def sectors(n, terms, C):
    reps, orb, done = [], {}, set()
    for x in range(n):
        if x in done:
            continue
        o, y = [x], C[x]
        while y != x:
            o.append(y)
            y = C[y]
        done.update(o)
        reps.append(x)
        orb[x] = o
    full = [x for x in reps if len(orb[x]) == 3]
    r0 = {x: k for k, x in enumerate(reps)}
    r1 = {x: k for k, x in enumerate(full)}
    w = {0: (1, 0), 1: (0, 1), 2: (-1, -1)}
    M0 = [[0] * len(reps) for _ in reps]
    M1 = [[(0, 0)] * len(full) for _ in full]
    for x in reps:
        for q, Mq, ridx in ((0, M0, r0), (1, M1, r1)):
            if x not in ridx:
                continue
            vec = {}
            for j, y in enumerate(orb[x]):
                coef = w[(-q * j) % 3]
                for T in terms:
                    t = T[y]
                    c = vec.get(t, (0, 0))
                    vec[t] = (c[0] + coef[0], c[1] + coef[1])
            for z, k in ridx.items():
                if z in vec:
                    if q == 0:
                        Mq[k][ridx[x]] += vec[z][0]
                    else:
                        Mq[k][ridx[x]] = vec[z]
    return M0, M1, len(reps) - len(full)


def block(M1):
    d = len(M1)
    B = [[0] * (2 * d) for _ in range(2 * d)]
    for r in range(d):
        for c in range(d):
            a, b = M1[r][c]
            B[2 * r][2 * c], B[2 * r][2 * c + 1] = a, -b
            B[2 * r + 1][2 * c], B[2 * r + 1][2 * c + 1] = b, a - b
    return B


def category_exact(n, terms, C):
    M0, M1, nfix = sectors(n, terms, C)
    d0, d1 = len(M0), len(M1)
    pn = flint.fmpz_mat(M0).charpoly()
    h = flint.fmpq_poly([flint.fmpq(int(c)) * flint.fmpq(2) ** k / flint.fmpq(2) ** d0
                         for k, c in enumerate(pn.coeffs())])
    if d1 == 0:
        return "c", d0, d1, nfix
    S2 = flint.fmpq_poly(flint.fmpz_mat(block(M1)).charpoly())
    xq = flint.fmpq_poly([0, 1])
    if h * h == xq ** 2 * (xq ** 2 - 9) ** 2 * S2:
        return "a", d0, d1, nfix
    if h * h == S2:
        return "a'", d0, d1, nfix
    if (h * h) % S2 == 0:
        return "b", d0, d1, nfix
    return "c", d0, d1, nfix


def category_mod(n, terms, C, p=P61):
    M0, M1, nfix = sectors(n, terms, C)
    d0, d1 = len(M0), len(M1)
    if d1 == 0:
        return "c", d0, d1
    pn = flint.nmod_mat([[v % p for v in row] for row in M0], p).charpoly()
    inv2 = pow(2, -1, p)
    h = flint.nmod_poly([(int(c) * pow(2, k, p) * pow(inv2, d0, p)) % p for k, c in enumerate(pn.coeffs())], p)
    S2 = flint.nmod_mat([[v % p for v in row] for row in block(M1)], p).charpoly()
    x = flint.nmod_poly([0, 1], p)
    if h * h == x ** 2 * (x ** 2 - 9) ** 2 * S2:
        return "a", d0, d1
    if h * h == S2:
        return "a'", d0, d1
    if (h * h) % S2 == flint.nmod_poly([], p):
        return "b", d0, d1
    return "c", d0, d1


# ---------------------------------------------------------------- U1: the subgroup classes of G_3
def closure(gens, n):
    ident = tuple(range(n))
    grp, todo = {ident}, [ident]
    while todo:
        a = todo.pop()
        for g in gens:
            b = compose(g, a)
            if b not in grp:
                grp.add(b)
                todo.append(b)
    return frozenset(grp)


def u1(plant=None):
    pts = orbit_of((3, 3, 3), 27)
    n = len(pts)
    P = perms_on(pts, 27, ("L", "R", "C", "s"))
    G = closure([P["L"], P["R"]], n)
    elems = sorted(G)
    ix = {g: k for k, g in enumerate(elems)}
    contains = P["C"] in G and P["s"] in G
    E = len(elems)
    mult = [[ix[compose(a, b)] for b in elems] for a in elems]
    inv = [ix[inverse(a)] for a in elems]
    e = ix[tuple(range(n))]
    iC, iS, iL, iR = ix[P["C"]], ix[P["s"]], ix[P["L"]], ix[P["R"]]
    # rho by breadth-first search over C and sigma, exponents of exp(2 pi i / 6)
    rs = 0 if plant == "U1" else 3
    rho, todo, well = {e: 0}, [e], True
    while todo:
        g = todo.pop()
        for gen, k in ((iC, 2), (iS, rs)):
            h = mult[g][gen]
            v = (rho[g] + k) % 6
            if h in rho:
                well = well and rho[h] == v
            else:
                rho[h] = v
                todo.append(h)
    kerr = frozenset(g for g in range(E) if rho[g] == 0)

    def gen_closure(gens):
        grp, todo_ = {e}, [e]
        while todo_:
            a = todo_.pop()
            for g in gens:
                b = mult[g][a]
                if b not in grp:
                    grp.add(b)
                    todo_.append(b)
        return frozenset(grp)
    cyc = {}
    for g in range(E):
        cyc.setdefault(gen_closure([g]), g)
    subs = {frozenset([e]): []}
    for Z, g in cyc.items():
        subs.setdefault(Z, [g])
    frontier = list(cyc.items())
    frontier = [(Z, [g]) for Z, g in frontier]
    while frontier:
        nxt = []
        for A, gA in frontier:
            for Z, g in cyc.items():
                if Z <= A:
                    continue
                B = gen_closure(gA + [g])
                if B not in subs:
                    subs[B] = gA + [g]
                    nxt.append((B, gA + [g]))
        frontier = nxt

    def conj(g, A):
        return frozenset(mult[mult[g][a]][inv[g]] for a in A)

    def key(A):
        return min(tuple(sorted(conj(g, A))) for g in range(E))
    keys = {A: key(A) for A in subs}
    classes = {}
    for A, k in keys.items():
        classes.setdefault(k, A)
    reps = list(classes.values())
    m6_keys = {keys[A] for A in subs if len(A) == 36 and any(iC in conj(g, A) for g in range(E))}
    m6_all = [A for A in subs if keys[A] in m6_keys]
    cats, ok_equiv, nb = Counter(), True, 0
    for H in reps:
        cosets, where = [], {}
        for g in range(E):
            if g in where:
                continue
            cs = [mult[g][h] for h in H]
            for x in cs:
                where[x] = len(cosets)
            cosets.append(cs[0])
        m = len(cosets)
        Pc = {k: tuple(where[mult[gi][cosets[i]]] for i in range(m)) for k, gi in (("L", iL), ("R", iR), ("C", iC))}
        cat = category_exact(m, w6_terms(Pc), Pc["C"])[0]
        cats[cat] += 1
        nb += cat == "b"
        in_ker = H <= kerr
        bracket = any(iC in conj(g, H) and any(conj(g, H) <= M for M in m6_all) for g in range(E))
        ok_equiv = ok_equiv and (in_ker == (cat == "a'")) and (bracket == (cat == "a"))
    ok = E == 216 and contains and well and len(reps) == 45 and len(m6_keys) == 1 and ok_equiv and nb == 0
    say("U1 |G_3| = %d, C and sigma in it %s, rho well defined %s, |ker rho| = %d; %d subgroups in %d classes; index-6 "
        "classes over <C>: %d; categories %s; H <= ker rho iff (a') and [<C>, M_6] iff (a), class by class: %s; strict "
        "(b): %d: %s" % (E, contains, well, len(kerr), len(subs), len(reps), len(m6_keys), dict(cats), ok_equiv,
                         nb, ok))
    return ok


# ---------------------------------------------------------------- U2: O_27 and the mod-81 census
def u2(plant=None):
    pts = orbit_of((3, 3, 3), 27)
    P = perms_on(pts, 27)
    cat27 = category_exact(len(pts), w6_terms(P), P["C"])
    N = 81
    mv = maps(N, plant)
    seen, orbits = set(), []
    for x in range(N):
        for y in range(N):
            for z in range(N):
                u = (x, y, z)
                if u in seen:
                    continue
                orb, todo = {u}, [u]
                while todo:
                    a = todo.pop()
                    for k in ("L", "R"):
                        b = mv[k](a)
                        if b not in orb:
                            orb.add(b)
                            todo.append(b)
                seen |= orb
                orbits.append(sorted(orb))
    count_ok = len(orbits) == 489
    out = {"O_27": cat27[0], "orbits": len(orbits)}
    ok = cat27[0] == "a" and count_ok
    if not ok:
        say("U2 O_27 is %s; %d orbits mod 81: False" % (cat27[0], len(orbits)))
        return False
    sizes = sorted(len(o) for o in orbits)
    cats, halving, big = Counter(), [], 0
    for o in orbits:
        Po = perms_on(o, N)
        fix = sum(1 for i in range(len(o)) if Po["C"][i] == i)
        d1 = (len(o) - fix) // 3
        if d1 > 1500:
            big += 1
            cats["not computed"] += 1
            continue
        cat = category_mod(len(o), w6_terms(Po), Po["C"])[0]
        cats[cat] += 1
        if cat in ("a", "a'"):
            u = o[0]
            k = (u[0] ** 2 + u[1] ** 2 + u[2] ** 2 - u[0] * u[1] * u[2]) % N
            halving.append((k, cat, len(o)))
    out.update({"largest orbit": sizes[-1], "orbits with d_1 > 1500": big, "categories": dict(cats)})
    if big:
        out["halving judged"] = False
    else:
        off = [k for k, _, _ in halving if k != 0]
        nA = sum(1 for _, c, _ in halving if c == "a")
        hv = len(halving) == 18 and len(off) == 15 and set(off) <= {9, 27, 36, 54, 63} and nA == 6
        out.update({"halving": len(halving), "off the cusp leaf": len(off), "their k": sorted(Counter(off).items()),
                    "(a)": nA})
        ok = ok and hv
    say("U2 %s: %s" % (out, ok))
    return ok


# ---------------------------------------------------------------- U3: the cusp cones
def quotient(pts, N, plant=None):
    P = perms_on(pts, N, ("L", "R"))
    n = len(pts)
    Li, Ri = inverse(P["L"]), inverse(P["R"])
    L2, R2 = compose(P["L"], P["L"]), compose(P["R"], P["R"])
    Lk = compose(P["L"], L2) if plant == "U3" else L2
    c = compose(Lk, compose(R2, compose(inverse(Lk), inverse(R2))))
    parent = list(range(n))

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a
    pairs = [(y, c[y]) for y in range(n)]
    gens = [P["L"], P["R"], Li, Ri]
    while pairs:
        nxt = []
        for a, b in pairs:
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[ra] = rb
                for g in gens:
                    nxt.append((g[a], g[b]))
        pairs = nxt
    roots = sorted({find(a) for a in range(n)})
    bidx = {r: i for i, r in enumerate(roots)}
    blk = [bidx[find(a)] for a in range(n)]
    rep = {}
    for a in range(n):
        rep.setdefault(blk[a], a)
    m = len(roots)
    Pq = {k: tuple(blk[P[k][rep[i]]] for i in range(m)) for k in ("L", "R")}
    return m, Pq, blk


def perm_order(p):
    seen, out = [False] * len(p), 1
    from math import gcd
    for i in range(len(p)):
        if not seen[i]:
            ln, j = 0, i
            while not seen[j]:
                seen[j] = True
                j = p[j]
                ln += 1
            out = out * ln // gcd(out, ln)
    return out


def u3(plant=None):
    out, ok = {}, True
    for N, seed, want in ((125, (0, 5, 10), 5), (625, (0, 5, 35), 25), (343, (7, 14, 21), 7)):
        pts = orbit_of(seed, N)
        F = (seed[0] ** 2 + seed[1] ** 2 + seed[2] ** 2 - seed[0] * seed[1] * seed[2]) % N
        m, Pq, blk = quotient(pts, N, plant)
        L2 = compose(Pq["L"], Pq["L"])
        mab = perm_order(L2) / 2
        out[N] = {"|C_N|": len(pts), "F(seed)": F, "quotient": m, "M_ab": mab}
        ok = ok and mab == want
        if N == 625:
            ok = ok and m == 600
            # W_6 on the quotient, C = R^-1 L as a block map
            Ci = compose(inverse(Pq["R"]), Pq["L"])
            Pq2 = {"L": Pq["L"], "R": Pq["R"], "C": Ci}
            Wm = [[0] * m for _ in range(m)]
            for T in w6_terms(Pq2):
                for i in range(m):
                    Wm[T[i]][i] += 1
            W = flint.fmpz_mat(Wm)
            cp = (W * W).charpoly()
            u = sp.symbols("u")
            mp_ = sp.Poly(sp.minimal_polynomial(20 + 16 * sp.cos(sp.pi / 25), u), u)
            mpf = flint.fmpz_poly([int(c) for c in reversed(mp_.all_coeffs())])
            div = flint.fmpq_poly(cp) % flint.fmpq_poly(mpf) == 0
            out[N]["minpoly divides"] = div
            out[N]["minpoly degree"] = mpf.degree()
            ok = ok and div
    M = sp.symbols("M", positive=True)
    t = sp.symbols("t", positive=True)
    gap = 6 - 2 * sp.sqrt(5 + 4 * sp.cos(sp.pi * t))
    ser = sp.series(gap, t, 0, 6).removeO()
    want_ser = sp.Rational(2, 3) * sp.pi ** 2 * t ** 2 - sp.Rational(1, 54) * sp.pi ** 4 * t ** 4
    series_ok = sp.simplify(ser - want_ser) == 0
    out["series"] = series_ok
    _ = M
    ok = ok and series_ok
    say("U3 %s: %s" % (out, ok))
    return ok


def run(only, plant=None):
    fn = {"U1": u1, "U2": u2, "U3": u3}
    return {p: fn[p](plant) for p in only}


def main():
    if PLANT:
        held = run([PLANT], PLANT)[PLANT]
        print("plant %s alone, its check holds: %s" % (PLANT, held))
        sys.exit(1 if not held else 0)
    if CONTROL:
        caught = {p: not run([p], p)[p] for p in PARTS}
        print("CONTROL: each planted check fails: %s (%s)" % (all(caught.values()), caught))
        sys.exit(1 if all(caught.values()) else 0)
    res = run(PARTS)
    say("VERDICT: the card holds where this seat checks it (U1-U3): %s; %s" % (all(res.values()), res))


if __name__ == "__main__":
    main()
