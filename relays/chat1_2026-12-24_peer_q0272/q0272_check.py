#!/usr/bin/env python3
"""The web seat's peer check of queue card Q0272 (fam3-v1-high-01; refiles two of the four parts of Q0104): the subgroup classes of G_3 and
G_4 and the categories of W_6 on their coset spaces, and the cusp cones' abelian quotients at six levels. This seat's own code (python-flint,
numpy, sympy); its own functions for Q0104 are reused where named; nothing of the producer's is read or run, nor any code of B2013 to B2017.

    python3 relays/chat1_2026-12-24_peer_q0272/q0272_check.py              # the check; prints the verdict, exits 0
    python3 relays/chat1_2026-12-24_peer_q0272/q0272_check.py --control    # each plant in turn; exits 1 if all are caught

DEFINITIONS, the card's: L(x, y, z) = (x, z, x z - y), R = (z, y, y z - x), C = R^-1 o L, sigma : (x, y, z) -> (y, x, x y - z); W_6 = sum_j C^j (L
+ R) C^-j; H_0, H_1, H_2 the sectors of C; h(x) = 2^-d_0 p_neu(2x); (a): h = x (x^2 - 9) S; (a'): d_1 > 0 and h = S; strict (b): d_1 > 0, S
divides h, neither; (c) the rest. Left cosets with the left action (as for Q0104, where the referee found the same categories on the right).
BY HAND, before the run. If H <= ker rho, M_rho f(gH) = rho(g) f(gH) is well defined and maps H_0 onto a charged sector. On H_0 the sums over
j of C^j L C^-j and of C^j R C^-j agree, because L = R C, and rho(L), rho(R) are the two primitive sixth roots of unity, whose inverses add up
to 1. So W_6 M_rho = (1/2) M_rho W_6 there, hence d_0 = d_1 and h = S: (a') follows from H <= ker rho for every finite quotient.

THE CONDITION, written before the first run. The card holds where this seat checks it iff:
  P1. For k = 3 and k = 4: |G_k| = 216 and 1944; C and sigma lie in G_k; rho(C) = omega, rho(sigma) = -1 is well defined; the subgroups fall
      into 45 and 100 classes, 4 + 10 + 0 + 31 and 8 + 28 + 0 + 64 in the categories (a), (a'), (b), (c).
  P2. Class by class: H <= ker rho iff (a'); [<C>, M_6] iff (a), M_6 the one class of index 6 over <C>; and among the classes over <C>, the
      index is a multiple of 6 iff (a).
      Categories are decided modulo the prime 2^61 - 1, which certifies every "not equal" and "does not divide"; (a') is proved above; every
      (a) is confirmed over Z.
  P3. M_ab = ord(L^2 on C_N / <<[L^2, R^2]>>) / 2 = 3, 9, 9, 5, 25, 7 at N = 27, 81, 243, 125, 625, 343 with the card's seeds, all on F = 0 mod N
      and over (0, 0, 0) mod p.
  P4. C_{625, ab} has 600 points, is bipartite in halves of 300, and the minimal polynomial of 20 + 16 cos(pi/25), of degree 10, divides det(u -
      W_6^2) on it in Z[u]; since the quotient's functions pull back to C_625, it divides there too. The series 6 - 2 sqrt(5 + 4 cos(pi/M)) =
      (2/3) pi^2 M^-2 - (1/54) pi^4 M^-4 + O(M^-6).
Known before: P1 and P2 for G_3 and P3, P4 at 125, 625, 343 (PEER_Q0104). New here: G_4, and the levels 27, 81, 243.
PLANTS: rho(sigma) = +1 (P2, on G_3); the commutator [L^3, R^2] (P3); 20 + 16 cos(pi/24) (P4).
"""
import itertools
import sys
from collections import Counter

import flint
import numpy as np
import sympy as sp

P61 = 2305843009213693951


def maps(N, plant=None):
    return {"L": lambda u: (u[0], u[2], (u[0] * u[2] + u[1]) % N if plant == "U2-not-used" else (u[0] * u[2] - u[1]) % N),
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


def classes_of(k, plant=None):
    pts = orbit_of((3, 3, 3), 3 ** k)
    P = perms_on(pts, 3 ** k, ("L", "R", "C", "s"))
    n = len(pts)
    gens = {q: np.array(P[q], dtype=np.int32) for q in P}
    ident = np.arange(n, dtype=np.int32)
    elems, where, todo = [ident], {ident.tobytes(): 0}, [0]
    while todo:
        i = todo.pop()
        for q in ("L", "R"):
            h = gens[q][elems[i]]
            b = h.tobytes()
            if b not in where:
                where[b] = len(elems)
                elems.append(h)
                todo.append(where[b])
    G = np.array(elems)
    E = len(G)
    inside = all(gens[q].tobytes() in where for q in ("C", "s"))
    ix = {q: where[gens[q].tobytes()] for q in gens}
    # the multiplication table from a few points that tell the elements apart
    probe, keys = [], None
    for x in range(n):
        probe.append(x)
        keys = {tuple(r) for r in G[:, probe].tolist()}
        if len(keys) == E:
            break
    look = {tuple(r): i for i, r in enumerate(G[:, probe].tolist())}
    mult = np.empty((E, E), dtype=np.int16)
    for a in range(E):
        im = G[a][G[:, probe]]                                               # (a b)(x) = a(b(x)) for all b
        mult[a] = [look[tuple(r)] for r in im.tolist()]
    inv = np.empty(E, dtype=np.int16)
    a, b = np.nonzero(mult == 0)
    inv[a] = b
    conj = np.empty((E, E), dtype=np.int16)                                  # conj[g, h] = g h g^-1
    for g in range(E):
        conj[g] = mult[mult[g], inv[g]]
    # rho by breadth-first search over C and sigma
    rs = 0 if plant == "rho" else 3
    rho, todo, well = {0: 0}, [0], True
    while todo:
        g = todo.pop()
        for q, e in ((ix["C"], 2), (ix["s"], rs)):
            h, v = int(mult[g, q]), (rho[g] + e) % 6
            if h in rho:
                well = well and rho[h] == v
            else:
                rho[h] = v
                todo.append(h)
    ker = np.zeros(E, dtype=bool)
    ker[[g for g in rho if rho[g] == 0]] = True
    # subgroup classes: every H other than 1 is <M, g> with M maximal in H and g of prime power order; go up from 1, one M per class
    order = np.ones(E, dtype=int)
    cur = np.arange(E)
    left = cur != 0
    while left.any():
        order[left] += 1
        cur = np.where(left, mult[cur, np.arange(E)], cur)
        left = cur != 0
    pp = [g for g in range(1, E) if len(sp.primefactors(int(order[g]))) == 1]

    def generate(gs):
        mem = np.zeros(E, dtype=bool)
        mem[0] = True
        new = np.array([0])
        while len(new):
            y = np.unique(np.concatenate([mult[new, g] for g in gs]))
            new = y[~mem[y]]
            mem[new] = True
        return mem
    pack = lambda m: np.packbits(m).tobytes()
    seen, reps, todo = {}, [], []

    def add(mem, gs):
        b = pack(mem)
        if b in seen:
            return
        H = np.flatnonzero(mem)
        for g in range(E):
            m = np.zeros(E, dtype=bool)
            m[conj[g, H]] = True
            seen[pack(m)] = len(reps)
        reps.append((mem, gs))
        todo.append(len(reps) - 1)
    one = np.zeros(E, dtype=bool)
    one[0] = True
    add(one, [])
    while todo:
        i = todo.pop(0)
        mem, gs = reps[i]
        for g in pp:
            if not mem[g]:
                add(generate(gs + [g]), gs + [g])
    over = [i for i, (m, _) in enumerate(reps) if m[conj[:, ix["C"]]].any()]
    m6 = [i for i in over if E == 6 * int(reps[i][0].sum())]
    M6 = [np.frombuffer(b, dtype=np.uint8) for b, i in seen.items() if i in m6]
    cats, ok, rows = Counter(), True, []
    for i, (mem, _) in enumerate(reps):
        H = np.flatnonzero(mem)
        coset, reps_, m = np.full(E, -1), [], 0
        for g in range(E):
            if coset[g] < 0:
                coset[mult[g, H]] = m
                reps_.append(g)
                m += 1
        Pc = {q: tuple(int(x) for x in coset[mult[ix[q], reps_]]) for q in ("L", "R", "C")}
        cat, d0, d1 = category_mod(m, w6_terms(Pc), Pc["C"])
        if cat == "a":
            cat = category_exact(m, w6_terms(Pc), Pc["C"])[0]
        cats[cat] += 1
        inker = not (mem & ~ker).any()
        # H lies between a conjugate of <C> and M_6: some conjugate of H holds C, and H lies in a conjugate of M_6
        bits = np.packbits(mem)
        br = i in over and any(((bits & ~M) == 0).all() for M in M6)
        ok &= (inker == (cat == "a'")) and (br == (cat == "a")) and (i not in over or (m % 6 == 0) == (cat == "a"))
        rows.append((m, cat, inker, br))
    return dict(order=E, inside=inside, well=well, classes=len(reps), subgroups=len(seen), m6=len(m6), cats={q: cats[q] for q in ("a", "a'", "b", "c")},
                over=len(over), ok=bool(ok), indices_a=sorted(r[0] for r in rows if r[1] == "a"))


SEEDS = ((27, (3, 3, 3), 3), (81, (3, 3, 3), 9), (243, (3, 3, 3), 9), (125, (0, 5, 10), 5), (625, (0, 5, 35), 25), (343, (7, 14, 21), 7))


def cones(plant=None, only=None):
    out, ok, q625 = {}, True, None
    for N, seed, want in SEEDS:
        if only and N not in only:
            continue
        p = next(q for q in (3, 5, 7) if N % q == 0)
        pts = orbit_of(seed, N)
        flat = all((x * x + y * y + z * z - x * y * z) % N == 0 and x % p == y % p == z % p == 0 for x, y, z in pts)
        m, Pq, blk = quotient(pts, N, "U3" if plant == "commutator" else None)
        o2 = perm_order(compose(Pq["L"], Pq["L"]))
        out[N] = (len(pts), m, o2)
        ok = ok and flat and o2 == 2 * want
        if N == 625:
            q625 = (m, Pq)
    return ok, out, q625


def divide(q625, plant=None):
    m, Pq = q625
    P2 = {"L": Pq["L"], "R": Pq["R"], "C": compose(inverse(Pq["R"]), Pq["L"])}
    T = w6_terms(P2)
    side, todo, bip = {0: 0}, [0], True
    while todo:
        i = todo.pop()
        for t in T:
            j = t[i]
            if j in side:
                bip = bip and side[j] != side[i]
            else:
                side[j] = 1 - side[i]
                todo.append(j)
    A = [i for i in range(m) if side[i] == 0]
    B = [i for i in range(m) if side[i] == 1]
    ia, ib = {x: k for k, x in enumerate(A)}, {x: k for k, x in enumerate(B)}
    BA, AB = [[0] * len(A) for _ in B], [[0] * len(B) for _ in A]
    for t in T:
        for i in A:
            BA[ib[t[i]]][ia[i]] += 1
        for i in B:
            AB[ia[t[i]]][ib[i]] += 1
    S = flint.fmpz_mat(AB) * flint.fmpz_mat(BA)                              # det(u - W^2) = det(u - AB BA) det(u - BA AB), the two equal here
    cp = S.charpoly()
    u = sp.symbols("u")
    mp_ = sp.Poly(sp.minimal_polynomial(20 + 16 * sp.cos(sp.pi / (24 if plant == "cos" else 25)), u), u)
    mpf = flint.fmpz_poly([int(c) for c in reversed(mp_.all_coeffs())])
    quo, rem = divmod(cp, mpf)
    return (m, len(A), len(B), bip, mpf.degree()) == (600, 300, 300, True, mpf.degree()) and rem == 0 and (plant or mpf.degree() == 10), \
        (m, len(A), len(B), bip, mpf.degree(), bool(rem == 0))


def series():
    t = sp.symbols("t", positive=True)
    ser = sp.series(6 - 2 * sp.sqrt(5 + 4 * sp.cos(sp.pi * t)), t, 0, 6).removeO()
    return sp.simplify(ser - (sp.Rational(2, 3) * sp.pi ** 2 * t ** 2 - sp.Rational(1, 54) * sp.pi ** 4 * t ** 4)) == 0


def main():
    if "--control" in sys.argv:
        got = {"rho(sigma) = +1": not classes_of(3, "rho")["ok"], "[L^3, R^2]": not cones("commutator", (27, 81, 125))[0],
               "cos(pi/24)": not divide(cones(only=(625,))[2], "cos")[0]}
        print("CONTROL: each planted fault fails its line:", all(got.values()), got)
        return 1 if all(got.values()) else 0
    a, b = classes_of(3), classes_of(4)
    for k, d in ((3, a), (4, b)):
        print("  report: G_%d: %s" % (k, d))
    p1 = all(d["inside"] and d["well"] and d["m6"] == 1 for d in (a, b)) and (a["order"], a["classes"], b["order"], b["classes"]) == (216, 45, 1944, 100) and \
        a["cats"] == {"a": 4, "a'": 10, "b": 0, "c": 31} and b["cats"] == {"a": 8, "a'": 28, "b": 0, "c": 64}
    p2 = a["ok"] and b["ok"]
    p3, out, q = cones()
    print("  report: N: (|C_N|, |C_N,ab|, ord L^2):", out)
    p4, rep = divide(q)
    print("  report: C_625,ab: points, halves, bipartite, degree, divides:", rep)
    p4 = p4 and series()
    r = {"P1": p1, "P2": p2, "P3": p3, "P4": bool(p4)}
    for k, v in r.items():
        print("DECISIVE: %s holds: %s" % (k, v))
    print("DECISIVE: VERDICT: the card holds where this seat checks it (P1 to P4): %s" % all(r.values()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
