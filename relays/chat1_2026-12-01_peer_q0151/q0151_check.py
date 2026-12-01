"""Peer check of Q0151 (stated commit 7a0ed8ebf; the record's commit is in the note), by fam1-v1-unset-03, the web seat:
Q_6 = O_27 / N_3, the permutation-character cancellation, the Goursat products and the 2x halving defects. Q0151
refiles Statement 3 of Q0051, which this seat peered (PEER_Q0051, 2026-11-29: its K2, K3 and K4 checked |O_45| =
8 |O_5|, |O_63| = 8 |O_7|, the two abelianizations, O_63's and O_189's pairing, |N_3| = 12, Q_6, and the unpaired 10
and 8). The orbit, sector and pairing functions below are copied from that check, as this seat's own code.

DEFINITIONS, the card's where visible (lines 21 to 31; lines 21 to 24 masked in part), read as PEER_Q0051 read them.
Unscaled O_M: the orbit of (3, 3, 3) mod M under L(x, y, z) = (x, z, xz - y), R(x, y, z) = (z, y, yz - x); C(x, y, z)
= (y, z, x); sigma (the card's; here tau) (x, y, z) = (y, x, z) as PEER_Q0051 used it for the real form (the card's
sigma(x, y, z) = (y, x, xy - z) is tau followed by a move; the sectors' spectra do not depend on which, as both
conjugate C to C^-1 and commute with W_tot: checked for tau). W_tot = sum_{j=0..2} C^j (L + L^-1) C^-j. p_0, p_1 the
characteristic polynomials of W_tot on ker(C - 1) and on ker(1 + C + C^2) cap ker(tau - 1); paired = deg
gcd(p_0(2x), p_1(x)), unpaired = deg p_1 - paired. Scaled O_{3^k}: the orbit of (1, 1, 1) mod 3^(k - 1) under
L_s, R_s (a_i = x_i / 3); G_k = <L_s, R_s>; K_3 = ker(G_3 -> G_2); V_4 the sign changes; N_3 = (V_4 K_3) cap
[G_3, G_3]; Q_6 = O_27 / N_3; pi_4 : G_4 -> G_3 by reducing points mod 9.

CONDITION (written before any run; each J holds or the verdict is False):
J0 |O_{9p}| = 8 |O_p| and |G_p / [G_p, G_p]| = 2 for p = 5, 7; for k = 3, 4 and p = 5, 7, |O_{3^k p}| = |O_{3^k}|
   |O_p| and reduction mod 3^k and mod p maps O_{3^k p} onto O_{3^k} x O_p one to one.
J1 on the scaled O_27 (72 points, |G_3| = 216): |[G_3, G_3]| = 36; |N_3| = 12 and N_3 is normal in G_3; Q_6 has 6
   points and 3 of them are fixed by C.
J2 for every g in G_3 outside N_3 (204 elements), |Fix_{O_27}(g)| = |Fix_{Q_6}(g)|, with 156 of them 0 and 48 of them
   3; if C lies in G_3, the 48 are exactly the G_3-conjugates of C and C^-1 (if it does not, that clause is reported,
   not judged). For every g in G_4 outside pi_4^-1(N_3) (1836 elements), |Fix_{O_81}(g)| = |Fix_{Q_6}(pi_4 g)|.
J3 tau keeps O_45, O_63, O_189, commutes with W_tot and conjugates C to C^-1; paired degrees 4 on O_45, 8 on O_63 with
   gcd (x^2 - 1)^2 (x^2 - 2x - 1)(x^2 + 2x - 1), and 663 of 671 on O_189 (2016 points).
J4 on Q_6 x O_p (the moves on both factors) the unpaired degree is 10 at p = 5 and 8 at p = 7, and the unpaired factor
   at p = 7 equals O_189's.
Reported, not judged: whether C lies in G_3; the unpaired factors at p = 5 and 7 (the card: 2 quadratics and 2 cubics;
4 quadratics); |V_4 K_3|.

PLANTS (one wrong input per condition; --plant J# runs that one alone and exits 1 if caught; --control runs all and
exits 1 if every plant is caught): J0 (run 2; run 1's, R's third entry yz + x, never finished: without the Markoff
invariant the orbit mod 405 fills much of the cube) the reduction mod p read as v + 1 mod p. J1 one sign change of V_4
replaced by a single sign
(PEER_Q0051's plant). J2 the elements of N_3 kept in the comparison. J3 L in place of L^-1 in W_tot (PEER_Q0051's
plant). J4 the moves on Q_6 x O_p acting on the Q_6 factor alone.

NOT CHECKED HERE: the all-k stabilization as an argument (the Hensel step on line 27-29 and the twist by eta); the
Q[S_3 x Z_3]-module structure 1 + sgn + (E_2 x A_2); k >= 5 directly; the card's countercheck, script, controls,
seals; B2002 to B2011, P-630, P-882; 'already on main'.

PRIOR, before the run: PEER_Q0051 and its referee (J0's 9p sizes and abelianizations, J3's O_63 and O_189, J1's 12
and 6 and 3, J4's 10 and 8 and the equal factor: all printed there); new here: [G_3, G_3] = 36, the 156/48 split,
the G_4 cancellation, O_45's 4, the k = 3, 4 products. This seat's PEER_Q0154 (today) built the unscaled towers.
Not blind to the mass ratios (W-L1); nothing here uses them.

RUNS. Run 1 (run1/): J0 to J4 held; its plants stopped in the J0 plant, which did not finish, and the run was
killed. Run 2 changes only that plant. The condition is as written.

Decisive lines print booleans and integers only. Standard library, sympy and python-flint.
"""
import sys
from math import gcd

import flint
import sympy as sp
from sympy.combinatorics import Permutation, PermutationGroup

PLANTS = ("J0", "J1", "J2", "J3", "J4")
ARGS = sys.argv[1:]
PLANT = ARGS[1] if len(ARGS) == 2 and ARGS[0] == "--plant" and ARGS[1] in PLANTS else None
CONTROL = ARGS == ["--control"]
if ARGS and not PLANT and not CONTROL:
    sys.exit("usage: q0151_check.py [--plant J#] [--control]")


def Lm(v, M):
    return (v[0], v[2], (v[0] * v[2] - v[1]) % M)


def Rm(v, M):
    return (v[2], v[1], (v[1] * v[2] - v[0]) % M)


def Linv(v, M):
    return (v[0], (v[0] * v[1] - v[2]) % M, v[1])


def Cm(v, M):
    return (v[1], v[2], v[0])


def Cinv(v, M):
    return (v[2], v[0], v[1])


def Tm(v, M):
    return (v[1], v[0], v[2])


def orbit(start, moves, M):
    S, fr = {start}, [start]
    while fr:
        new = []
        for v in fr:
            for f in moves:
                w = f(v, M)
                if w not in S:
                    S.add(w)
                    new.append(w)
        fr = new
    return sorted(S)


def perm_of(f, pts, M):
    idx = {v: i for i, v in enumerate(pts)}
    return [idx[f(v, M)] for v in pts]


def walk_perms(pts, moves_of_point):
    """the six permutations C^j L C^-j and C^j L^-1 C^-j, from point maps"""
    return [perm for perm in moves_of_point]


def w_matrix_rows(n, perms):
    """W as a list of rows of (index, count): (W f)(v) = sum over the six maps g of f(g v)"""
    rows = []
    for v in range(n):
        d = {}
        for pm in perms:
            d[pm[v]] = d.get(pm[v], 0) + 1
        rows.append(d)
    return rows


def six_maps(M):
    def conj(f, j):
        def g(v, M):
            for _ in range(j):
                v = Cinv(v, M)
            v = f(v, M)
            for _ in range(j):
                v = Cm(v, M)
            return v
        return g
    inv = Lm if CUR_PLANT == "J3" else Linv       # the J3 plant: L in place of L^-1
    return [conj(Lm, j) for j in range(3)] + [conj(inv, j) for j in range(3)]


def sectors(pts, maps, Cf, Tf, M):
    """integer matrices of W on ker(C - 1) (orbit indicators) and on ker(1 + C + C^2) cap ker(tau - 1)"""
    n = len(pts)
    idx = {v: i for i, v in enumerate(pts)}
    perms = [[idx[f(v, M)] for v in pts] for f in maps]
    Cp = [idx[Cf(v, M)] for v in pts]
    Tp = [idx[Tf(v, M)] for v in pts]
    W = w_matrix_rows(n, perms)
    # tau checks
    tau_ok = all(perms_commute(Tp, W, n)) and all(Tp[Cp[Tp[v]]] == inv_perm(Cp)[v] for v in range(n))
    # ker(C - 1): C-orbit indicators
    seen, corb = set(), []
    for v in range(n):
        if v in seen:
            continue
        o = [v, Cp[v], Cp[Cp[v]]]
        o = sorted(set(o))
        seen |= set(o)
        corb.append(o)
    pos = {}
    for i, o in enumerate(corb):
        for v in o:
            pos[v] = i
    m0 = len(corb)
    A0 = [[0] * m0 for _ in range(m0)]
    for i, o in enumerate(corb):
        f = {v: 1 for v in o}
        Wf = apply(W, f)
        for j, o2 in enumerate(corb):
            A0[j][i] = Wf.get(o2[0], 0)
    # the real omega-sector: <C, tau>-orbits, integer bases by orbit, coordinates by a fixed left inverse
    seen, basis, coords = set(), [], []
    for v in range(n):
        if v in seen:
            continue
        orb = {v}
        fr = [v]
        while fr:
            u = fr.pop()
            for w in (Cp[u], Tp[u]):
                if w not in orb:
                    orb.add(w)
                    fr.append(w)
        orb = sorted(orb)
        seen |= set(orb)
        k = len(orb)
        loc = {u: i for i, u in enumerate(orb)}
        cons = []
        for u in orb:
            row = [0] * k                                 # (f + f.C + f.C^2)(u) = 0
            for w in (u, Cp[u], Cp[Cp[u]]):
                row[loc[w]] += 1
            cons.append(row)
            row = [0] * k                                 # f(tau u) - f(u) = 0
            row[loc[Tp[u]]] += 1
            row[loc[u]] -= 1
            cons.append(row)
        ns = sp.Matrix(cons).nullspace()
        for vec in ns:
            vec = vec * sp.ilcm(*[sp.fraction(c)[1] for c in vec])
            basis.append({orb[i]: int(vec[i]) for i in range(k) if vec[i] != 0})
        coords.append((orb, ns))
    m1 = len(basis)
    # coordinates: solve per orbit with the orbit's basis vectors
    bpos, start = [], 0
    blocks = []
    for orb, ns in coords:
        d = len(ns)
        if d:
            B = sp.Matrix.hstack(*[sp.Matrix([basis[start + t].get(u, 0) for u in orb]) for t in range(d)])
            left = (B.T * B).inv() * B.T
            blocks.append((orb, start, d, left))
        start += d
    A1 = [[sp.Rational(0)] * m1 for _ in range(m1)]
    owner = {}
    for orb, st, d, left in blocks:
        for u in orb:
            owner[u] = (orb, st, d, left)
    for i, b in enumerate(basis):
        Wb = apply(W, b)
        touched = {}
        for u, val in Wb.items():
            if u in owner:
                touched.setdefault(id(owner[u][3]), owner[u])
        for key, (orb, st, d, left) in touched.items():
            vec = sp.Matrix([Wb.get(u, 0) for u in orb])
            c = left * vec
            for t in range(d):
                A1[st + t][i] = c[t]
    return A0, A1, tau_ok, m1


def inv_perm(p):
    q = [0] * len(p)
    for i, j in enumerate(p):
        q[j] = i
    return q


def perms_commute(Tp, W, n):
    for v in range(n):
        a = {Tp[u]: c for u, c in W[v].items()}
        b = W[Tp[v]]
        yield a == b


def apply(W, f):
    out = {}
    for v, row in enumerate(W):
        s = 0
        for u, c in row.items():
            if u in f:
                s += c * f[u]
        if s:
            out[v] = s
    return out


def charpoly_q(A):
    den = sp.ilcm(*([1] + [sp.fraction(x)[1] for r in A for x in r]))
    if den == 1:
        return flint.fmpz_mat([[int(x) for x in r] for r in A]).charpoly() if A else flint.fmpz_poly([1])
    M = flint.fmpq_mat([[flint.fmpq(int(sp.fraction(x)[0]), int(sp.fraction(x)[1])) for x in r] for r in A])
    return M.charpoly()


def as_zpoly(P):
    if isinstance(P, flint.fmpz_poly):
        return P
    cs = P.coeffs()
    den = 1
    for c in cs:
        q = int(c.q)
        den = den * q // gcd(den, q)
    return flint.fmpz_poly([int(c.p) * (den // int(c.q)) for c in cs])


def paired(A0, A1):
    p0 = as_zpoly(charpoly_q(A0))
    p1 = as_zpoly(charpoly_q(A1))
    p0_2x = flint.fmpz_poly([int(c) * 2 ** k for k, c in enumerate(p0.coeffs())])
    g = p0_2x.gcd(p1)
    return p1.degree(), g.degree(), g, p1




def Ls(v, M):
    return (v[0], v[2], (3 * v[0] * v[2] - v[1]) % M)


def Rs(v, M):
    return (v[2], v[1], (3 * v[1] * v[2] - v[0]) % M)


def tower_group(k):
    M = 3 ** (k - 1)
    pts = orbit((1 % M, 1 % M, 1 % M), [Ls, Rs], M)
    G = PermutationGroup([Permutation(perm_of(Ls, pts, M)), Permutation(perm_of(Rs, pts, M))])
    return pts, G, M



CUR_PLANT = None
CACHE = {}
S0 = (3, 3, 3)


def Rplant(v, M):
    return (v[2], v[1], (v[1] * v[2] + v[0]) % M)


def group_on(pts, fs, M):
    return PermutationGroup([Permutation(perm_of(f, pts, M)) for f in fs])


def j0(plant=None):
    R = Rm
    sh = 1 if plant == "J0" else 0                         # run 2's plant
    sz = {M: len(orbit(S0, [Lm, R], M)) for M in (5, 7, 45, 63)}
    ab = {}
    for p in (5, 7):
        pts = orbit(S0, [Lm, R], p)
        G = group_on(pts, [Lm, R], p)
        ab[p] = G.order() // G.derived_subgroup().order()
    prod = {}
    for k in (3, 4):
        for p in (5, 7):
            q = 3 ** k
            big = orbit(S0, [Lm, R], q * p)
            A, B = set(orbit(S0, [Lm, R], q)), set(orbit(S0, [Lm, R], p))
            img = {(tuple(x % q for x in v), tuple((x + sh) % p for x in v)) for v in big}
            prod[(k, p)] = (len(big), len(img) == len(big) and img == {(a, b) for a in A for b in B})
    ok = sz[45] == 8 * sz[5] and sz[63] == 8 * sz[7] and ab == {5: 2, 7: 2} and all(v[1] for v in prod.values())
    return ok, dict(sz=sz, ab=ab, prod=prod)


def q6_data(plant=None):
    key = ("q6", plant)
    if key in CACHE:
        return CACHE[key]
    pts, G3, M = tower_group(3)
    idx = {v: i for i, v in enumerate(pts)}
    n = len(pts)
    els = list(G3.generate())
    red = [(v[0] % 3, v[1] % 3, v[2] % 3) for v in pts]
    K3 = [g for g in els if all(red[g.array_form[i]] == red[i] for i in range(n))]
    signs = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]
    if plant == "J1":
        signs = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (1, 1, -1)]
    V4 = []
    for sg in signs:
        img = [tuple((sg[t] * v[t]) % M for t in range(3)) for v in pts]
        if all(w in idx for w in img):
            V4.append(Permutation([idx[w] for w in img]))
    Dg = G3.derived_subgroup()
    D = set(tuple(g.array_form) for g in Dg.generate())
    VK = set(tuple((a * b).array_form) for a in V4 for b in K3)
    N3 = VK & D
    seen, q6 = set(), []
    for i in range(n):
        if i in seen:
            continue
        o = {t[i] for t in N3}
        seen |= o
        q6.append(sorted(o))
    cls = {i: c for c, o in enumerate(q6) for i in o}
    out = dict(pts=pts, G3=G3, M=M, idx=idx, els=els, N3=N3, D=D, VK=VK, q6=q6, cls=cls, n=n)
    CACHE[key] = out
    return out


def fixq(perm, q6, cls):
    """classes mapped to themselves by a permutation of the points (None if it does not permute the classes)"""
    c = 0
    for k, o in enumerate(q6):
        ims = {cls[perm[i]] for i in o}
        if len(ims) != 1:
            return None
        c += ims.pop() == k
    return c


def j1(plant=None):
    d = q6_data(plant)
    G3, N3, q6, cls, pts, M = d["G3"], d["N3"], d["q6"], d["cls"], d["pts"], d["M"]
    gens = [tuple(g.array_form) for g in G3.generators]
    inv = lambda t: tuple(sorted(range(len(t)), key=lambda i: t[i]))
    comp = lambda a, b: tuple(a[b[i]] for i in range(len(b)))
    normal = all(comp(comp(g, x), inv(g)) in N3 for g in gens for x in N3)
    Cp = perm_of(Cm, pts, M)
    fc = fixq(Cp, q6, cls)
    ok = G3.order() == 216 and len(pts) == 72 and len(d["D"]) == 36 and len(N3) == 12 and normal and len(q6) == 6 and \
        fc == 3
    return ok, dict(G3=G3.order(), D=len(d["D"]), N3=len(N3), normal=normal, q6=len(q6), fixC=fc, VK=len(d["VK"]))


def j2(plant=None):
    d = q6_data()
    G3, N3, q6, cls, pts, M, els = d["G3"], d["N3"], d["q6"], d["cls"], d["pts"], d["M"], d["els"]
    rest = els if plant == "J2" else [g for g in els if tuple(g.array_form) not in N3]
    eq, zero, three, fix3 = True, 0, 0, []
    for g in rest:
        a = g.array_form
        fo = sum(1 for i in range(len(a)) if a[i] == i)
        fq = fixq(a, q6, cls)
        eq = eq and fo == fq
        zero += fo == 0
        three += fo == 3
        if fo == 3:
            fix3.append(tuple(a))
    Cperm = Permutation(perm_of(Cm, pts, M))
    c_in = G3.contains(Cperm)
    conj_ok = None
    if c_in:
        cc = {tuple((h * Cperm * ~h).array_form) for h in els} | {tuple((h * ~Cperm * ~h).array_form) for h in els}
        conj_ok = set(fix3) == cc
    pts4, G4, M4 = tower_group(4)
    idx3 = d["idx"]
    pre = {}
    for v in pts4:
        pre.setdefault(tuple(x % M for x in v), v)
    idx4 = {v: i for i, v in enumerate(pts4)}
    eq4, n4 = True, 0
    for g in G4.generate():
        a = g.array_form
        pi = [idx3[tuple(x % M for x in pts4[a[idx4[pre[u]]]])] for u in pts]
        if tuple(pi) in N3:
            continue
        n4 += 1
        fo = sum(1 for i in range(len(a)) if a[i] == i)
        eq4 = eq4 and fo == fixq(pi, q6, cls)
    ok = len(rest) == 204 and eq and zero == 156 and three == 48 and (conj_ok is None or conj_ok) and n4 == 1836 and eq4
    return ok, dict(n=len(rest), eq=eq, zero=zero, three=three, c_in=c_in, conj=conj_ok, n4=n4, eq4=eq4)


def sector_run(M):
    pts = orbit(S0, [Lm, Rm], M)
    S = set(pts)
    closed = all(Cm(v, M) in S and Tm(v, M) in S for v in pts)
    A0, A1, tau_ok, m1 = sectors(pts, six_maps(M), Cm, Tm, M)
    d1, pd, g, p1 = paired(A0, A1)
    return len(pts), closed and tau_ok, d1, pd, g, p1


def unpaired189():
    if "u189" not in CACHE:
        r = sector_run(189)
        CACHE["u189"] = (r, r[5] // r[4])
    return CACHE["u189"]


def j3(plant=None):
    global CUR_PLANT
    CUR_PLANT = plant
    try:
        out = {M: sector_run(M) for M in (45, 63)}
    finally:
        CUR_PLANT = None
    out[189] = unpaired189()[0]                       # computed without a plant (the J3 plant is caught on 45, 63)
    x = flint.fmpz_poly([0, 1])
    want63 = (x * x - 1) ** 2 * (x * x - 2 * x - 1) * (x * x + 2 * x - 1)
    g63 = out[63][4]
    g63 = g63 if g63.coeffs()[-1] > 0 else -g63
    ok = all(out[M][1] for M in out) and out[45][3] == 4 and out[63][3] == 8 and g63 == want63 and \
        out[189][0] == 2016 and out[189][2] == 671 and out[189][3] == 663
    return ok, dict(rows={M: (out[M][0], out[M][1], out[M][2], out[M][3]) for M in out}, g63=g63 == want63)


def j4(plant=None):
    d = q6_data()
    q6, cls, pts, M, idx = d["q6"], d["cls"], d["pts"], d["M"], d["idx"]

    def on_q6(f):
        img = {}
        for c, o in enumerate(q6):
            ims = {cls[idx[f(pts[i], M)]] for i in o}
            if len(ims) != 1:
                return None
            img[c] = ims.pop()
        return img
    q6maps = {nm: on_q6(f) for nm, f in (("L", Ls), ("Linv", lambda v, M: (v[0], (3 * v[0] * v[1] - v[2]) % M, v[1])),
                                         ("C", Cm), ("Cinv", Cinv), ("T", Tm))}
    well = all(v is not None for v in q6maps.values())
    unp, facs, ufac = {}, {}, {}
    if well:
        for p in (5, 7):
            ptsp = orbit((3 % p, 3 % p, 3 % p), [Lm, Rm], p)
            prod = [(a, b) for a in range(len(q6)) for b in ptsp]

            def mk(nm, fp):
                def g(v, MM):
                    return (q6maps[nm][v[0]], v[1] if plant == "J4" else fp(v[1], p))
                return g
            Lq, Liq, Cq, Ciq, Tq = mk("L", Lm), mk("Linv", Linv), mk("C", Cm), mk("Cinv", Cinv), mk("T", Tm)

            def conj(f, j):
                def g(v, MM):
                    for _ in range(j):
                        v = Ciq(v, MM)
                    v = f(v, MM)
                    for _ in range(j):
                        v = Cq(v, MM)
                    return v
                return g
            maps = [conj(Lq, j) for j in range(3)] + [conj(Liq, j) for j in range(3)]
            A0, A1, tau_ok, m1 = sectors(prod, maps, Cq, Tq, p)
            d1, pd, g, p1 = paired(A0, A1)
            u = p1 // g
            ufac[p] = u
            unp[p] = (d1 - pd, tau_ok)
            facs[p] = sorted(f.degree() for f, e in u.factor()[1] for _ in range(e))
    u189 = unpaired189()[1]
    same = 7 in ufac and (ufac[7] == u189 or ufac[7] == -u189)
    ok = well and unp.get(5, (None,))[0] == 10 and unp.get(7, (None,))[0] == 8 and unp[5][1] and unp[7][1] and same
    return ok, dict(unp=unp, facs=facs, same=same, well=well)


CHECKS = {"J0": j0, "J1": j1, "J2": j2, "J3": j3, "J4": j4}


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
    r = {k: res[k][1] for k in PLANTS}
    print("DECISIVE: J0 sizes %s; abelianizations %s; O_{3^k p} = O_{3^k} x O_p, (k, p): (size, product) %s: %s"
          % (r["J0"]["sz"], r["J0"]["ab"], r["J0"]["prod"], v["J0"]))
    print("DECISIVE: J1 |G_3| %d, |[G_3, G_3]| %d, |N_3| %d, normal %s, |Q_6| %d, Fix_{Q_6}(C) %s: %s"
          % (r["J1"]["G3"], r["J1"]["D"], r["J1"]["N3"], r["J1"]["normal"], r["J1"]["q6"], r["J1"]["fixC"], v["J1"]))
    q = r["J2"]
    print("DECISIVE: J2 on G_3 outside N_3: %d elements, fixed points equal %s, %d with 0, %d with 3, C in G_3 %s, "
          "the 48 C's and C^-1's conjugates %s; on G_4 outside pi_4^-1(N_3): %d elements, equal %s: %s"
          % (q["n"], q["eq"], q["zero"], q["three"], q["c_in"], q["conj"], q["n4"], q["eq4"], v["J2"]))
    print("DECISIVE: J3 (points, tau acts, deg p_1, paired) %s; O_63's gcd as the card's %s: %s"
          % (r["J3"]["rows"], r["J3"]["g63"], v["J3"]))
    print("DECISIVE: J4 unpaired on Q_6 x O_p (degree, tau acts) %s; p = 7's factor equal to O_189's %s: %s"
          % (r["J4"]["unp"], r["J4"]["same"], v["J4"]))
    print("  unpaired factor degrees on Q_6 x O_5, Q_6 x O_7: %s" % r["J4"]["facs"])
    print("  |V_4 K_3| = %d" % r["J1"]["VK"])
    print("VERDICT: J0 to J4 hold: %s" % all(v.values()))


if __name__ == "__main__":
    main()
