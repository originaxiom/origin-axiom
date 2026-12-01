"""Peer check of Q0156 (card at 787d3f298), by fam1-v1-unset-03, the web seat: the coupled group G_E8, the F_25 Markoff
variety and its cusp leaf, the Q_3 / 2T / BD_5 Hom table, and B704's two polynomials. Q0156 refiles Q0142 (and, by its
own words, Q0048); this seat's files show no contact with either.

DEFINITIONS, the card's (lines 33 to 37, unmasked). F_25 = F_5[d]/(d^2 - 2), Fr(a + b d) = a - b d; kappa(x, y, z) =
x^2 + y^2 + z^2 - x y z - 2; L(x, y, z) = (x, z, x z - y), R(x, y, z) = (z, y, y z - x), P(x, y, z) = (y, x, z);
BD_5 = <r, j | r^5 = 1, j^2 = -1, j r j^-1 = r^-1>, here in the normal form r^k j^e (k mod 5, e mod 4, j^2 the
central involution); G_E8 = (SL(2, F_25) x BD_5)/<(-I, j^2)>; Q_3 = S_3 x Z_3; 2T = SL(2, F_3); m004's Riley matrices
A_0 = [[1, 1], [0, 1]], B_0 = [[1, 0], [w, 1]], w^2 - w + 1 = 0, u = A_0 B_0^-1, v = B_0^-1 A_0.
READINGS (this seat's; the card's visible text does not fix them): an orbit is an orbit of the group <L, R>; "swap-P
orbit invariance" is read as P mapping every orbit onto itself; an orbit's "generated subgroup" is the group generated
by a pair (A, B) in SL(2, F_25) with (tr A, tr B, tr AB) the orbit's point (the Nielsen moves L: (A, B) -> (A, AB) and
R: (A, B) -> (BA, B) keep it); "2I.2" is read as order 240 with a perfect derived subgroup of order 120 (SL(2, F_5) is
the only perfect group of that order, a classical fact not checked here); "Kronecker multiplicativity" is read as
(-3/p)(5/p)(-7/p) = (105/p) by Euler's criterion, with a stronger test beside it (V5's last clause).

CONDITION (written before any run; each V holds or the verdict is False):
V0 x^2 - 2 has no root in F_5; every nonzero element of F_25 has an inverse; Fr is additive and multiplicative, of
   order 2, equal to x -> x^5, and fixes exactly the 5 elements of F_5; w^2 - w + 1 has two roots in F_25, none in F_5.
V1 the det-1 matrices over F_25 number 15,600 and E12(1), E12(d), E21(1), E21(d) generate all of them; the derived
   subgroup (normal closure of the generators' commutators) is all 15,600 (perfect); -I = [a, b] for some a, b that
   generate a nonabelian group of order 8 whose only involution is -I (Q_8). BD_5 is associative, of order 20, with
   derived subgroup of order 5 and abelianization of order 4 in which j has order 4 (Z/4). G_E8 has order 156,000,
   center of order 2, derived subgroup of order 78,000 (so |G_E8^ab| = 2), and (I, j^2) lies in the derived subgroup.
V2 kappa(L p) = kappa(R p) = kappa(P p) = kappa(p) at all 15,625 points; L, R, P are bijections; kappa takes all 25
   values; exactly 2 points are fixed by both L and R; P maps every <L, R>-orbit, on every leaf, onto itself.
V3 the leaf kappa = -2 has 701 points and orbit sizes [600, 60, 40, 1]; the lifts of each orbit's first and last
   points (B found by search over SL(2, F_25), A = [[0, -1], [1, x]]) generate groups of orders 15,600, 240, 120, 8,
   the same at both points; the 240 one has a derived subgroup of order 120 that is perfect; the 120 one is perfect;
   the 8 one is nonabelian; Fr and P map each orbit onto itself; (size, |Fix Fr|, |Fix P o Fr|) = (600, 0, 12),
   (60, 0, 2), (40, 40, 4), (1, 1, 1); for both roots w, (tr u, tr v, tr uv) lies in the orbit of size 600 and
   <u, v> has order 15,600.
V4 for G, H in {Q_3, 2T, BD_5}, |Hom(G, H)| and |Surj(G, H)| are counted (each choice of generator images tested on
   G's Cayley graph); every hom from Q_3 to BD_5 and from BD_5 to Q_3 has image of size 1 or 2, and each direction has
   one of size 2; |Hom(2T, BD_5)| = 1; injective homs BD_5 -> SL(2, F_5) and 2T -> SL(2, F_5) exist (SL(2, F_5) as
   the 120 F_5-points of SL(2, F_25)); v_3(156000) = 1 and v_3(18) = 2.
V5 the product of x - (s1 sqrt(-3) + s2 sqrt(5) + s3 sqrt(-7)) over the eight signs, at 60 digits, has every
   coefficient within 1e-40 of an integer and equals x^8 + 20 x^6 + 382 x^4 - 3900 x^2 + 19881; the same for
   s1 sqrt(-3) + s2 sqrt(5) and x^4 - 4 x^2 + 64; both irreducible over Q (python-flint's factorisation); none of
   -15, 21, -35, 105 is a rational square; for the 22 odd primes 7 <= p <= 97, (-3/p)(5/p)(-7/p) = (105/p); and for
   each of them at which the octic is squarefree mod p, its factors mod p all have degree 1 when (-3/p) = (5/p) =
   (-7/p) = 1 and all degree 2 otherwise.
Reported, not judged: the 25 leaf sizes and the number of orbits; the two L-and-R fixed points; the Hom and Surj tables
and the injective counts; the primes at which the octic is not squarefree.

PLANTS (one wrong input per condition; --plant V# runs that V alone with it and exits 1 if caught; --control runs all
six and exits 1 if every plant is caught): V0 d^2 = 4 in place of 2. V1 G_E8's identified element (-I, 1) in place of
(-I, j^2). V2 L's third entry x z + y. V3 Fr the identity. V4 2T replaced by the cyclic group of order 24. V5 sqrt(-7)
replaced by sqrt(-15).

NOT CHECKED HERE: the card's own Hom/Surj numbers (in its decisive lines, not opened; the table is reported); B1983,
B704's banked text, P-374, P-876, P-882; 'already on main'; the card's script, its hash normalisation, float count,
controls and seal chain; the faithful embeddings as the card writes them (existence only).

PRIOR, before the run: exact F_25, BD_5 and SL(2, F_3) arithmetic in this seat's PEER_Q0019, PEER_Q0137, PEER_Q0139,
PEER_Q0146 and PEER_Q0157 (2T, 2I counts; B704 named in Q0157's not-checked list and in this seat's notes of
2026-10-14); |SL(2, q)| = q(q^2 - 1), the Markoff count q^2 + 3q + 1 = 701 for q = 25 (q = 1 mod 4) and the Fricke
identity are classical; V1's group numbers follow from the definitions by hand; 15625, 600/60/40 and the fixed-point
counts unknown here before the run except as the card states them. WHAT THIS SEAT KNEW BEFORE: those notes; the card
via the mask. Not blind to the mass ratios (W-L1); nothing here uses them.

Decisive lines print booleans, counts and exact values only. Standard library, mpmath and python-flint.
"""
import itertools
import math
import sys

import flint
import mpmath as mp

PLANTS = ("V0", "V1", "V2", "V3", "V4", "V5")
ARGS = sys.argv[1:]
PLANT = ARGS[1] if len(ARGS) == 2 and ARGS[0] == "--plant" and ARGS[1] in PLANTS else None
CONTROL = ARGS == ["--control"]
if ARGS and not PLANT and not CONTROL:
    sys.exit("usage: q0156_check.py [--plant V#] [--control]")

PAIRS = [(n % 5, n // 5) for n in range(25)]          # n = a + 5 b stands for a + b d


def field(c):
    """F_5[d]/(d^2 - c): add, mul, neg tables and Fr on the 25 indices"""
    add = [[(a1 + a2) % 5 + 5 * ((b1 + b2) % 5) for (a2, b2) in PAIRS] for (a1, b1) in PAIRS]
    mul = [[(a1 * a2 + c * b1 * b2) % 5 + 5 * ((a1 * b2 + a2 * b1) % 5) for (a2, b2) in PAIRS] for (a1, b1) in PAIRS]
    neg = [(-a) % 5 + 5 * ((-b) % 5) for (a, b) in PAIRS]
    fr = [a + 5 * ((-b) % 5) for (a, b) in PAIRS]
    return add, mul, neg, fr


AD, MU, NG, FR = field(2)
D = 5                                                   # the index of d
I2 = (1, 0, 0, 1)
MI = (NG[1], 0, 0, NG[1])


def mm(X, Y):
    return (AD[MU[X[0]][Y[0]]][MU[X[1]][Y[2]]], AD[MU[X[0]][Y[1]]][MU[X[1]][Y[3]]],
            AD[MU[X[2]][Y[0]]][MU[X[3]][Y[2]]], AD[MU[X[2]][Y[1]]][MU[X[3]][Y[3]]])


def det(X):
    return AD[MU[X[0]][X[3]]][NG[MU[X[1]][X[2]]]]


def tr(X):
    return AD[X[0]][X[3]]


def minv(X):                                            # for det 1
    return (X[3], NG[X[1]], NG[X[2]], X[0])


def mneg(X):
    return tuple(NG[x] for x in X)


def closure(gens, mul, e):
    seen = {e}
    todo = [e]
    while todo:
        x = todo.pop()
        for g in gens:
            y = mul(x, g)
            if y not in seen:
                seen.add(y)
                todo.append(y)
    return seen


def derived(gens, mul, inv, e):
    """the normal closure of the generators' commutators, which is the derived subgroup"""
    hg = []
    for a in gens:
        for b in gens:
            c = mul(mul(a, b), mul(inv(a), inv(b)))
            if c not in hg:
                hg.append(c)
    while True:
        H = closure(hg, mul, e)
        new = []
        for g in gens:
            for h in hg:
                c = mul(mul(g, h), inv(g))
                if c not in H and c not in new:
                    new.append(c)
        if not new:
            return H
        hg += new


CACHE = {}


def sl_list():
    if "SL" not in CACHE:
        CACHE["SL"] = [X for X in itertools.product(range(25), repeat=4) if det(X) == 1]
    return CACHE["SL"]


def BMUL(x, y):                                         # r^a j^b r^c j^e = r^(a + (-1)^b c) j^(b + e)
    return ((x[0] + (y[0] if x[1] % 2 == 0 else -y[0])) % 5, (x[1] + y[1]) % 4)


BD_ELS = [(k, e) for k in range(5) for e in range(4)]


def bd_inv(x):
    return next(y for y in BD_ELS if BMUL(x, y) == (0, 0))


def v0(plant=None):
    c = 4 if plant == "V0" else 2
    add, mul, neg, fr = field(c)
    no_root = all((t * t - c) % 5 for t in range(5))
    units = all(any(mul[x][y] == 1 for y in range(25)) for x in range(1, 25))

    def pw(x, n):
        r = 1
        for _ in range(n):
            r = mul[r][x]
        return r
    fr_ok = all(fr[add[x][y]] == add[fr[x]][fr[y]] and fr[mul[x][y]] == mul[fr[x]][fr[y]] for x in range(25)
                for y in range(25))
    fr_ok = fr_ok and all(fr[fr[x]] == x and fr[x] == pw(x, 5) for x in range(25)) and \
        sorted(x for x in range(25) if fr[x] == x) == [0, 1, 2, 3, 4]
    ws = [x for x in range(25) if add[add[mul[x][x]][neg[x]]][1] == 0]
    ok = no_root and units and fr_ok and len(ws) == 2 and all(w >= 5 for w in ws)
    return ok, dict(ws=ws, no_root=no_root, units=units, fr_ok=fr_ok)


def v1(plant=None):
    SL = sl_list()
    gens = [(1, 1, 0, 1), (1, D, 0, 1), (1, 0, 1, 1), (1, 0, D, 1)]
    full = closure(gens, mm, I2)
    perf = len(derived(gens, mm, minv, I2)) == 15600
    a = (0, 1, NG[1], 0)
    q8 = None
    for b in SL:
        if tr(b) == 0 and mm(mm(a, b), mm(minv(a), minv(b))) == MI:
            Q = closure([a, b], mm, I2)
            if len(Q) == 8 and mm(a, b) != mm(b, a) and [x for x in Q if x != I2 and mm(x, x) == I2] == [MI]:
                q8 = (a, b)
                break
    assoc = all(BMUL(BMUL(x, y), z) == BMUL(x, BMUL(y, z)) for x in BD_ELS for y in BD_ELS for z in BD_ELS)
    bd = closure([(1, 0), (0, 1)], BMUL, (0, 0))
    bdd = derived([(1, 0), (0, 1)], BMUL, bd_inv, (0, 0))
    x, j_ord = (0, 1), 1                                # the order of j modulo the derived subgroup
    while x not in bdd:
        x = BMUL(x, (0, 1))
        j_ord += 1

    if plant == "V1":
        def canon(M, b):
            return (min(M, mneg(M)), b)
    else:
        def canon(M, b):
            return (mneg(M), (b[0], b[1] - 2)) if b[1] >= 2 else (M, b)

    def gmul(x, y):
        return canon(mm(x[0], y[0]), BMUL(x[1], y[1]))

    def ginv(x):
        return canon(minv(x[0]), bd_inv(x[1]))
    e = canon(I2, (0, 0))
    ggens = [canon(g, (0, 0)) for g in gens] + [canon(I2, (1, 0)), canon(I2, (0, 1))]
    G = closure(ggens, gmul, e)
    Z = [z for z in G if all(gmul(z, g) == gmul(g, z) for g in ggens)]
    Gd = derived(ggens, gmul, ginv, e)
    ij2 = canon(I2, (0, 2)) in Gd
    ok = len(SL) == 15600 and full == set(SL) and perf and q8 is not None and assoc and len(bd) == 20 and \
        len(bdd) == 5 and j_ord == 4 and len(G) == 156000 and len(Z) == 2 and len(Gd) == 78000 and ij2
    return ok, dict(sl=len(SL), gen=full == set(SL), perf=perf, q8=q8, bd=len(bd), bdd=len(bdd), jord=j_ord,
                    G=len(G), Z=len(Z), Gd=len(Gd), ab=len(G) // len(Gd), ij2=ij2)


def kappa(p):
    x, y, z = p
    s = AD[AD[MU[x][x]][MU[y][y]]][MU[z][z]]
    return AD[AD[s][NG[MU[MU[x][y]][z]]]][NG[2]]


def Lm(p, plant=None):
    x, y, z = p
    return (x, z, AD[MU[x][z]][y if plant == "V2" else NG[y]])


def Rm(p):
    x, y, z = p
    return (z, y, AD[MU[y][z]][NG[x]])


def Pm(p):
    return (p[1], p[0], p[2])


POINTS = list(itertools.product(range(25), repeat=3))


def orbits(plant=None):
    key = ("orb", plant)
    if key not in CACHE:
        parent = {p: p for p in POINTS}

        def find(p):
            while parent[p] != p:
                parent[p] = parent[parent[p]]
                p = parent[p]
            return p
        for p in POINTS:
            for q in (Lm(p, plant), Rm(p)):
                a, b = find(p), find(q)
                if a != b:
                    parent[a] = b
        groups = {}
        for p in POINTS:
            groups.setdefault(find(p), set()).add(p)
        CACHE[key] = list(groups.values())
    return CACHE[key]


def v2(plant=None):
    cons = all(kappa(Lm(p, plant)) == kappa(p) and kappa(Rm(p)) == kappa(p) and kappa(Pm(p)) == kappa(p)
               for p in POINTS)
    bij = all(len({f(p) for p in POINTS}) == 15625 for f in (lambda p: Lm(p, plant), Rm, Pm))
    leaves = {}
    for p in POINTS:
        leaves[kappa(p)] = leaves.get(kappa(p), 0) + 1
    fixed = [p for p in POINTS if Lm(p, plant) == p and Rm(p) == p]
    orb = orbits(plant)
    pinv = all({Pm(p) for p in o} == o for o in orb)
    one_leaf = all(len({kappa(p) for p in o}) == 1 for o in orb)
    ok = cons and bij and len(leaves) == 25 and len(fixed) == 2 and pinv
    return ok, dict(cons=cons, bij=bij, leaves=sorted(leaves.values()), fixed=fixed, norb=len(orb), pinv=pinv,
                    one_leaf=one_leaf)


def lift_order(p):
    x, y, z = p
    A = (0, NG[1], 1, x)
    B = next((B for B in sl_list() if tr(B) == y and tr(mm(A, B)) == z), None)
    if B is None:
        return None, None
    return closure([A, B], mm, I2), (A, B)


def all_comm_closure(G):
    els = list(G)
    cs = {mm(mm(a, b), mm(minv(a), minv(b))) for a in els for b in els}
    return closure(list(cs), mm, I2)


def v3(plant=None):
    fr = (lambda p: p) if plant == "V3" else (lambda p: (FR[p[0]], FR[p[1]], FR[p[2]]))
    cusp = NG[2]
    leaf = [p for p in POINTS if kappa(p) == cusp]
    orb = sorted((o for o in orbits() if kappa(next(iter(o))) == cusp), key=len, reverse=True)
    sizes = [len(o) for o in orb]
    rows, kinds, same = [], [], True
    for o in orb:
        pts = sorted(o)
        G1, _ = lift_order(pts[0])
        G2, _ = lift_order(pts[-1])
        n1 = len(G1) if G1 is not None else None
        same = same and G2 is not None and n1 == len(G2)
        kind = None
        if n1 == 240:
            Dg = all_comm_closure(G1)
            kind = len(Dg) == 120 and all_comm_closure(Dg) == Dg
        elif n1 == 120:
            kind = all_comm_closure(G1) == G1
        elif n1 == 8:
            kind = any(mm(a, b) != mm(b, a) for a in G1 for b in G1)
        elif n1 == 15600:
            kind = True
        kinds.append((n1, kind))
        stab = {fr(p) for p in o} == o and {Pm(p) for p in o} == o
        rows.append((len(o), sum(fr(p) == p for p in o), sum(Pm(fr(p)) == p for p in o), stab))
    ws = [x for x in range(25) if AD[AD[MU[x][x]][NG[x]]][1] == 0]
    riley = []
    big = orb[0] if orb else set()
    for w in ws:
        A0, B0i = (1, 1, 0, 1), (1, 0, NG[w], 1)
        u, v = mm(A0, B0i), mm(B0i, A0)
        t = (tr(u), tr(v), tr(mm(u, v)))
        riley.append((t, t in big, len(closure([u, v], mm, I2))))
    ok = len(leaf) == 701 and sizes == [600, 60, 40, 1] and same and \
        [k[0] for k in kinds] == [15600, 240, 120, 8] and all(k[1] for k in kinds) and \
        [r[:3] for r in rows] == [(600, 0, 12), (60, 0, 2), (40, 40, 4), (1, 1, 1)] and all(r[3] for r in rows) and \
        len(riley) == 2 and all(r[1] and r[2] == 15600 for r in riley)
    return ok, dict(leaf=len(leaf), sizes=sizes, kinds=kinds, same=same, rows=rows, riley=riley)


def homs(G, H):
    """image sizes of every hom G -> H; G, H = (elements, mul, e, gens); G's gens must generate it"""
    els, mul, e, gens = G
    order, idx, edges = [e], {e: 0}, []
    i = 0
    while i < len(order):
        row = []
        for g in gens:
            y = mul(order[i], g)
            if y not in idx:
                idx[y] = len(order)
                order.append(y)
            row.append(idx[y])
        edges.append(row)
        i += 1
    if len(order) != len(els):
        return None
    hel, hmul, he, _ = H
    out = []
    for imgs in itertools.product(hel, repeat=len(gens)):
        phi = [None] * len(order)
        phi[0] = he
        good = True
        for i in range(len(order)):
            for s, j in enumerate(edges[i]):
                val = hmul(phi[i], imgs[s])
                if phi[j] is None:
                    phi[j] = val
                elif phi[j] != val:
                    good = False
                    break
            if not good:
                break
        if good:
            out.append(len(set(phi)))
    return out


def groups(plant=None):
    perms = list(itertools.permutations(range(3)))
    q3 = ([(s, k) for s in perms for k in range(3)],
          lambda a, b: (tuple(a[0][b[0][i]] for i in range(3)), (a[1] + b[1]) % 3), ((0, 1, 2), 0),
          [((1, 2, 0), 1), ((1, 0, 2), 0)])

    def m3(X, Y):
        return ((X[0] * Y[0] + X[1] * Y[2]) % 3, (X[0] * Y[1] + X[1] * Y[3]) % 3,
                (X[2] * Y[0] + X[3] * Y[2]) % 3, (X[2] * Y[1] + X[3] * Y[3]) % 3)
    if plant == "V4":
        t2 = (list(range(24)), lambda a, b: (a + b) % 24, 0, [1, 5])
    else:
        t2 = ([X for X in itertools.product(range(3), repeat=4) if (X[0] * X[3] - X[1] * X[2]) % 3 == 1], m3,
              (1, 0, 0, 1), [(1, 1, 0, 1), (1, 0, 1, 1)])
    bd = (BD_ELS, BMUL, (0, 0), [(1, 0), (0, 1)])
    s5 = ([X for X in sl_list() if max(X) < 5], mm, I2, [(1, 1, 0, 1), (1, 0, 1, 1)])
    return {"Q_3": q3, "2T": t2, "BD_5": bd}, s5


def v4(plant=None):
    gs, s5 = groups(plant)
    names = ("Q_3", "2T", "BD_5")
    tab = {}
    for a in names:
        for b in names:
            im = homs(gs[a], gs[b])
            tab[(a, b)] = None if im is None else (len(im), sum(n == len(gs[b][0]) for n in im), sorted(set(im)))
    inj = {a: (lambda im: None if im is None else sum(n == len(gs[a][0]) for n in im))(homs(gs[a], s5))
           for a in ("BD_5", "2T")}

    def v3_(n):
        k = 0
        while n % 3 == 0:
            n //= 3
            k += 1
        return k
    qb, bq = tab[("Q_3", "BD_5")], tab[("BD_5", "Q_3")]
    ok = all(t is not None for t in tab.values()) and qb[2] == [1, 2] and bq[2] == [1, 2] and \
        tab[("2T", "BD_5")][0] == 1 and (inj["BD_5"] or 0) > 0 and (inj["2T"] or 0) > 0 and \
        v3_(156000) == 1 and v3_(18) == 2 and len(s5[0]) == 120
    return ok, dict(tab=tab, inj=inj, s5=len(s5[0]))


def octic_from(rads):
    with mp.workdps(60):
        roots = [sum(s * mp.sqrt(mp.mpc(r)) for s, r in zip(signs, rads))
                 for signs in itertools.product((1, -1), repeat=len(rads))]
        c = [mp.mpc(1)]
        for t in roots:
            c = [(c[k - 1] if k > 0 else 0) - (t * c[k] if k < len(c) else 0) for k in range(len(c) + 1)]
        ints = [int(mp.nint(z.real)) for z in c]
        close = all(abs(z.imag) < mp.mpf("1e-40") and abs(z.real - n) < mp.mpf("1e-40") for z, n in zip(c, ints))
    return ints, close


def leg(a, p):
    a %= p
    return 0 if a == 0 else (1 if pow(a, (p - 1) // 2, p) == 1 else -1)


def v5(plant=None):
    rads = (-3, 5, -15) if plant == "V5" else (-3, 5, -7)
    oct_, c8 = octic_from(rads)
    qua, c4 = octic_from(rads[:2])
    card8 = [19881, 0, -3900, 0, 382, 0, 20, 0, 1]
    card4 = [64, 0, -4, 0, 1]

    def irreducible(cf):
        _, fs = flint.fmpz_poly(cf).factor()
        return len(fs) == 1 and fs[0][1] == 1 and fs[0][0].degree() == len(cf) - 1
    irr = irreducible(oct_) and irreducible(qua)
    nonsq = all(n < 0 or math.isqrt(n) ** 2 != n for n in (-15, 21, -35, 105))
    primes = [p for p in range(7, 98) if all(p % q for q in range(2, p))]
    mult = all(leg(-3, p) * leg(5, p) * leg(-7, p) == leg(105, p) for p in primes)
    skipped, frob = [], True
    for p in primes:
        _, fs = flint.nmod_poly([c % p for c in oct_], p).factor()
        if any(e > 1 for _, e in fs):
            skipped.append(p)
            continue
        want = 1 if leg(-3, p) == leg(5, p) == leg(-7, p) == 1 else 2
        frob = frob and {f.degree() for f, _ in fs} == {want}
    ok = c8 and c4 and oct_ == card8 and qua == card4 and irr and nonsq and len(primes) == 22 and mult and frob
    return ok, dict(oct=oct_, qua=qua, close=(c8, c4), irr=irr, nonsq=nonsq, np=len(primes), mult=mult,
                    skipped=skipped, frob=frob)


CHECKS = {"V0": v0, "V1": v1, "V2": v2, "V3": v3, "V4": v4, "V5": v5}


def main():
    if PLANT:
        held = CHECKS[PLANT](PLANT)[0]
        print("DECISIVE: plant %s alone, its check holds: %s" % (PLANT, held))
        sys.exit(1 if not held else 0)
    if CONTROL:
        caught = {k: not CHECKS[k](k)[0] for k in PLANTS}
        print("CONTROL: plants %s; each planted check fails: %s (%s)" % (list(PLANTS), all(caught.values()), caught))
        sys.exit(1 if all(caught.values()) else 0)
    res = {k: CHECKS[k]() for k in PLANTS}
    v = {k: r[0] for k, r in res.items()}
    r0, r1, r2, r3, r4, r5 = (res[k][1] for k in PLANTS)
    print("DECISIVE: V0 d^2 = 2 a field, Fr = x^5 fixing F_5, roots of w^2 - w + 1 %s (none in F_5): %s"
          % (r0["ws"], v["V0"]))
    print("DECISIVE: V1 |SL(2, F_25)| %d, generated %s, perfect %s, Q_8 commutator %s; |BD_5| %d, |BD_5'| %d, j of "
          "order %d mod it; |G_E8| %d, |Z| %d, |G_E8'| %d, |G_E8^ab| %d, (I, j^2) in G_E8' %s: %s"
          % (r1["sl"], r1["gen"], r1["perf"], r1["q8"] is not None, r1["bd"], r1["bdd"], r1["jord"], r1["G"],
             r1["Z"], r1["Gd"], r1["ab"], r1["ij2"], v["V1"]))
    print("DECISIVE: V2 kappa kept by L, R, P %s; bijections %s; leaves %d; L-and-R fixed points %s; P keeps every "
          "orbit %s: %s" % (r2["cons"], r2["bij"], len(r2["leaves"]), r2["fixed"], r2["pinv"], v["V2"]))
    print("DECISIVE: V3 cusp leaf %d points, orbit sizes %s; lifted group orders and kinds %s, same at both ends %s; "
          "(size, Fix Fr, Fix P o Fr, stable) %s; Riley (traces, in the 600-orbit, |<u, v>|) %s: %s"
          % (r3["leaf"], r3["sizes"], r3["kinds"], r3["same"], r3["rows"], r3["riley"], v["V3"]))
    t = r4["tab"]
    print("DECISIVE: V4 (|Hom|, |Surj|, image sizes) Q_3->BD_5 %s, BD_5->Q_3 %s, 2T->BD_5 %s; injective into "
          "SL(2, F_5) (|%d|) %s; v_3(156000) = 1, v_3(18) = 2: %s"
          % (t[("Q_3", "BD_5")], t[("BD_5", "Q_3")], t[("2T", "BD_5")], r4["s5"], r4["inj"], v["V4"]))
    print("DECISIVE: V5 octic %s, quartic %s, integral %s, irreducible %s; non-squares %s; Euler products at %d primes "
          "%s; Frobenius degrees %s (octic not squarefree mod %s): %s"
          % (r5["oct"], r5["qua"], r5["close"], r5["irr"], r5["nonsq"], r5["np"], r5["mult"], r5["frob"],
             r5["skipped"], v["V5"]))
    print("  leaf sizes %s; orbits on the whole variety %d; each orbit on one leaf %s"
          % (r2["leaves"], r2["norb"], r2["one_leaf"]))
    print("  Hom table (|Hom|, |Surj|, image sizes):")
    for (a, b), x in sorted(t.items()):
        print("    %s -> %s: %s" % (a, b, x))
    print("  Q_8 pair (a, b) as index tuples: %s" % (r1["q8"],))
    print("VERDICT: V0 to V5 hold: %s" % all(v.values()))


if __name__ == "__main__":
    main()
