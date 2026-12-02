#!/usr/bin/env python3
"""The web seat's peer check of queue card Q0017 (fam3-v1-high-03; new: the tower x Leg(5) halving and its frozen
golden defect, the Leg(5) chiral walks' Pauli identity, the Siegel I4 / I6 stabilisation, and the 5-division chiral
pole), in part. A second computation in this seat's own code (python-flint, sympy, mpmath). Nothing of the producer's
is read or run; nothing is compared with any measured value.

    python3 relays/chat1_2026-12-02_peer_q0017/q0017_check.py              # the check; prints the verdict, exits 0
    python3 relays/chat1_2026-12-02_peer_q0017/q0017_check.py --control    # each plant alone in turn; exits 1 if all
                                                                           # are caught
    python3 relays/chat1_2026-12-02_peer_q0017/q0017_check.py --plant T2   # one plant alone; exits 1 if caught

THE CARD (unmasked but for its referee line). L = [[1, 1], [0, 1]], R = [[1, 0], [1, 1]], S = [[0, -1], [1, 0]], C_om =
L R^-1, C_0 = R^-1 L, negC_0 = -C_0, tau_mir = [[0, 1], [1, 0]]; L_tr(x, y, z) = (x, z, xz - y), R_tr(x, y, z) = (z, y,
yz - x), C_tr(x, y, z) = (y, z, x), sigma_tr(x, y, z) = (y, x, xy - z) mod 3^k; O^(a,b,c) the <L_tr, R_tr>-orbit; Q_6
the unique 6-point block quotient of O_27^(3,3,3) with |Fix(C_tr)| = 3; Leg(5) on l_1..l_6 = (1,0), (0,1), (1,1),
(1,2), (1,3), (1,4): M e_i = (s/5) e_j when M l_i = s l_j mod 5; P^1(F_2) on (1,0), (0,1), (1,1). On a diagonal bundle
B x Leg(5) (or B x P^1(F_2) x Leg(5)): g = (C_tr, negC_0), W_+ = sum_j g^j (L_tr, L) g^-j, W_- = sum_j g^j (R_tr, R)
g^-j (j = 0, 1, 2), W_6 = W_+ + W_-, H_q = ker(g - omega^q), P_neu(y) = det(y - W_6|H_0), P_2chg(y) = 2^(d_1) det(y/2 -
W_6|H_1). Claims checked: the defect of O_{3^k}^(3,3,3) x Leg(5) frozen onto Q_6 x Leg(5) as (y^2 - 6y + 4)^2 (y^2 + 6y
+ 4)^2 with leftover neutral (y^2 - 20)^2 (y^2 - 8)^2 for all k >= 3; exact halving on O_27^(3,3,15) x Leg(5) and on
P^1(F_2) x O_{3^k} x Leg(5); [W_L, W_R] = 0 on Leg(5) and i(W_L - W_R)|E_{phi^2} = sqrt(3) phi^2 sigma_y in the card's
tau_mir basis; I4_Siegel stationary on Re tau = 1/2 at y* = 2.2726755929 with I4_xx(1/2) > 0, I4_xx(0) < 0 there, and
I6_Siegel stationary on Re tau = 0 at y* = 2.3052230811 with I6_xx(0) > 0, I6_xx(1/2) < 0 there; the 5-division
polynomial of y^2 = 4x^3 - 1 is 5x^12 - 95x^9 - 15x^6 + 25x^3 - 1; Phi^wp at omega_+ has I_4 = 1/5, I_6 = 2/45, and at
i, I_4 = 2/9, I_6 = 17/288.

READINGS. "Frozen ... with leftover neutral" is read as P_neu(y) D(y) = P_2chg(y) N(y), D = (y^2 - 6y + 4)^2 (y^2 + 6y +
4)^2, N = (y^2 - 20)^2 (y^2 - 8)^2, and exact halving as P_neu = P_2chg. P_2chg is taken through H_1 + H_2 as a rational
space: P_12(y) = det(y - W_6) there = P_1(y) conj(P_1)(y); so the identity checked is P_neu^2 D^2 = 2^(2 d_1) P_12(y/2)
N^2, which is the card's when P_1 is real (reported: whether P_12 is a square). The bundles: Q_6 x Leg(5), O_27 x
Leg(5) and O_27^(3,3,15) x Leg(5) exactly; O_81 x Leg(5) and P^1(F_2) x O_27 x Leg(5) modulo three 61-bit primes. Q_6:
the block systems of G_3 = <L_tr, R_tr> on O_27 with six blocks are found from the subgroups of order 36 that contain a
point stabiliser. omega_+ = (1 + i sqrt 3)/2 (I_4, I_6 are SL(2, Z)-invariant, so (-1 + i sqrt 3)/2 gives the same). The
5-division polynomial is computed by the standard recursion on Y^2 = x^3 - 1/4 (y = 2Y, x unchanged) and compared up to
a constant. A stationary point is a zero of the y-derivative (mpmath diff) within 1e-9 of y*; second x-derivatives by
mpmath diff. Precision 45 digits.

WHAT THIS SEAT KNEW BEFORE: the Markoff tower and O_27, O_81 (PEER_Q0051, Q0092, Q0154, Q0155, Q0173); Leg(5)-type
signed-line representations (PEER_Q0025's scope); the card via the mask. No prior on the defect polynomials, the Pauli
identity, y*, or the 5-division values. Not blind to the mass ratios (W-L1); nothing here uses them.

THE CONDITION, written before this script's first run. The card holds where this seat checks it iff T1 to T4 hold:
  T1. Exactly one six-block system of G_3 on O_27 has C_tr fixing 3 blocks (Q_6); P_neu^2 D^2 = 2^(2 d_1) P_12(y/2)
      N^2 on Q_6 x Leg(5), O_27 x Leg(5) (exactly) and O_81 x Leg(5) (mod three primes); P_neu^2 = 2^(2 d_1) P_12(y/2)
      on O_27^(3,3,15) x Leg(5) (exactly) and on P^1(F_2) x O_27 x Leg(5) (mod three primes).
  T2. On Leg(5), [W_L, W_R] = 0; E_{phi^2} has dimension 2 and is tau_mir-invariant; in the card's basis (e_+, e_-),
      i(W_L - W_R) restricted to E_{phi^2} is sqrt(3) phi^2 sigma_y exactly (sympy).
  T3. I4_Siegel and I6_Siegel are invariant under tau -> tau + 1 and tau -> -1/tau at 0.31 + 1.7i to 1e-35; d/dy
      I4(1/2 + iy) has a zero within 1e-9 of 2.2726755929, where I4_xx(1/2 + iy*) > 0 and I4_xx(iy*) < 0; d/dy I6(iy)
      has a zero within 1e-9 of 2.3052230811, where I6_xx(iy*) > 0 and I6_xx(1/2 + iy*) < 0.
  T4. The card's psi_5 is a constant times the recursion's psi_5; I_4, I_6 of Phi^wp are 1/5, 2/45 at omega_+ and 2/9,
      17/288 at i, to 1e-30.
  A failure is a fault in the card as this seat reads it, or in this seat's reading or code; the note says which.
Reported, not judged: whether P_12 is a square on Q_6 x Leg(5) and O_27 x Leg(5), and there the gcd-unpaired parts of
P_neu and P_2chg; V_wp(omega_+) / ((27/8) 5^(1/3) |g_3(omega_+)|^(2/3)) with g_3 = (8/27) pi^6 E_6; the sorted p_i at
omega_+.

PLANTS (--plant T# runs that part alone, exits 1 if caught; --control runs each alone in turn): T1 the Leg(5) factor of
(L_tr, L) taken as R; T2 W_R built with L in place of R (run 3; run 2's C_om^2 was inert); T3 B_2(u) = u^2 + 1/6 (the -u
dropped); T4 the card's x^3 coefficient 24.

RUN 2 (2026-12-02). Run 1 printed T2's Pauli identity False: the off-diagonal entries came out as sqrt(21/2 + 9
sqrt(5)/2), which is sqrt(3) phi^2, and sympy's simplify did not denest the difference to 0 (a code fault, shown by the
post hoc q0017_posthoc_t2.py). Run 2 compares each entry by its square and its sign (t > 0, so o^2 = t^2 and o > 0
give o = t exactly). Nothing else changed; the condition is as written.

RUN 3 (2026-12-02). Run 2's control missed T2's plant: conjugating by C_om^2 gives the same three conjugates as C_om,
since C_om^3 = -I acts trivially on Leg(5). The plant is now W_R built with L in place of R. And T3's root search, which
under its plant could leave the upper half plane and not return, is now a sign test of d/dy on [y* - 1e-9, y* + 1e-9]
(the condition's "within 1e-9"), refined by a bracketing solver, with tau checked to lie in H. The condition is as
written.

NOT CHECKED HERE: the character-defect vanishing on G_3, G_4 and V_new ~ rho (x) V_new; k >= 5; Level-30 bundles with
other W; the mirror-lock theorem and I_6 = 11/90; the norm split 0:0:4/5:1/5 (its four parts are not defined in the
visible text); the 2D Hessians beyond the two second x-derivatives; the card's control and seals.
"""
import itertools
import sys

import flint
import mpmath as mp
import sympy as sp

PARTS = ["T1", "T2", "T3", "T4"]
PLANT = sys.argv[sys.argv.index("--plant") + 1] if "--plant" in sys.argv else None
CONTROL = "--control" in sys.argv
PRIMES = [2305843009213693951, 2305843009213693921, 2305843009213693907]


def say(text):
    print("DECISIVE: " + text, flush=True)


def mat(a, b, c, d):
    return (a, b, c, d)


def mmul(A, B):
    return (A[0] * B[0] + A[1] * B[2], A[0] * B[1] + A[1] * B[3], A[2] * B[0] + A[3] * B[2], A[2] * B[1] + A[3] * B[3])


Lm, Rm, Sm = mat(1, 1, 0, 1), mat(1, 0, 1, 1), mat(0, -1, 1, 0)
Rinv = mat(1, 0, -1, 1)
C_om = mmul(Lm, Rinv)
C_0 = mmul(Rinv, Lm)
negC_0 = tuple(-x for x in C_0)
TAU = mat(0, 1, 1, 0)
LINES5 = [(1, 0), (0, 1), (1, 1), (1, 2), (1, 3), (1, 4)]
LINES2 = [(1, 0), (0, 1), (1, 1)]


def leg5(s):
    return 1 if s % 5 in (1, 4) else -1


def act_line(M, l, p):
    u = (M[0] * l[0] + M[1] * l[1]) % p
    v = (M[2] * l[0] + M[3] * l[1]) % p
    if u:
        return u, (1, (v * pow(u, -1, p)) % p)
    return v, (0, 1)


def rho5(M):
    """Leg(5) as a signed permutation: list of (j, sign) for i = 0..5"""
    out = []
    for l in LINES5:
        s, m = act_line(M, l, 5)
        out.append((LINES5.index(m), leg5(s)))
    return out


def rho2(M):
    out = []
    for l in LINES2:
        s, m = act_line(M, l, 2)
        out.append((LINES2.index(m), 1))
    return out


# ---------------------------------------------------------------- triples
def tr_maps(q):
    return {"L": lambda u: (u[0], u[2], (u[0] * u[2] - u[1]) % q),
            "R": lambda u: (u[2], u[1], (u[1] * u[2] - u[0]) % q),
            "C": lambda u: (u[1], u[2], u[0]),
            "s": lambda u: (u[1], u[0], (u[0] * u[1] - u[2]) % q)}


def orbit(start, q):
    mv = tr_maps(q)
    seen, todo = {start}, [start]
    while todo:
        u = todo.pop()
        for k in ("L", "R"):
            v = mv[k](u)
            if v not in seen:
                seen.add(v)
                todo.append(v)
    pts = sorted(seen)
    idx = {u: i for i, u in enumerate(pts)}
    perms = {k: [idx[mv[k](u)] for u in pts] for k in ("L", "R", "C")}
    return pts, perms


def compose(p, q):
    """p after q"""
    return tuple(p[i] for i in q)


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
    return grp


def q6():
    pts, P = orbit((3, 3, 3), 27)
    n = len(pts)
    G = closure([tuple(P["L"]), tuple(P["R"])], n)
    p0 = 0
    stab = {g for g in G if g[p0] == p0}
    subs, frontier = set(), {frozenset(stab)}
    seen = set(frontier)
    while frontier:
        nxt = set()
        for K in frontier:
            for g in G:
                if g in K:
                    continue
                H = closure(list(K) + [g], n)
                if len(H) > 36 or 36 % len(H):
                    continue
                fH = frozenset(H)
                if fH in seen:
                    continue
                seen.add(fH)
                if len(H) == 36:
                    subs.add(fH)
                else:
                    nxt.add(fH)
        frontier = nxt
    systems = set()
    for H in subs:
        block = frozenset(h[p0] for h in H)
        blocks = frozenset(frozenset(g[i] for i in block) for g in G)
        if sum(len(b) for b in blocks) == n and len(blocks) == 6:
            systems.add(blocks)
    good = []
    for sysb in systems:
        bl = sorted(sorted(b) for b in sysb)
        where = {i: k for k, b in enumerate(bl) for i in b}
        cmap = [where[P["C"][b[0]]] for b in bl]
        if sum(1 for k in range(6) if cmap[k] == k) == 3:
            good.append((bl, where))
    return len(systems), good, pts, P


# ---------------------------------------------------------------- bundles
def bundle(kind, plant=None):
    """returns (dim, list of the six W_6 terms and g, each as (target index list, sign list))"""
    gl = negC_0
    if kind == "Q6":
        _, good, pts, P = q6()
        bl, where = good[0]
        base = {k: [where[P[k][b[0]]] for b in bl] for k in ("L", "R", "C")}
        nb = 6
    else:
        start, q = {"O27": ((3, 3, 3), 27), "O81": ((3, 3, 3), 81), "O27s": ((3, 3, 15), 27),
                    "L30": ((3, 3, 3), 27)}[kind]
        pts, base = orbit(start, q)
        nb = len(pts)
    two = kind == "L30"

    def op(bperm, M):
        r5 = rho5(M)
        r2 = rho2(M) if two else [(0, 1)]
        m2 = 3 if two else 1
        tgt, sgn = [], []
        for b in range(nb):
            for a in range(m2):
                for i in range(6):
                    j, s = r5[i]
                    a2 = r2[a][0] if two else 0
                    tgt.append((bperm[b] * m2 + a2) * 6 + j)
                    sgn.append(s)
        return tgt, sgn
    g = op(base["C"], gl)
    XL = op(base["L"], Rm if plant == "T1" else Lm)
    XR = op(base["R"], Rm)
    dim = len(g[0])

    def cmp(A, B):                     # A after B
        return [A[0][B[0][i]] for i in range(dim)], [A[1][B[0][i]] * B[1][i] for i in range(dim)]

    def inv(A):
        t, s = [0] * dim, [0] * dim
        for i in range(dim):
            t[A[0][i]] = i
            s[A[0][i]] = A[1][i]
        return t, s
    g2 = cmp(g, g)
    gi = inv(g)
    gi2 = cmp(gi, gi)
    terms = []
    for X in (XL, XR):
        terms.append(X)
        terms.append(cmp(g, cmp(X, gi)))
        terms.append(cmp(g2, cmp(X, gi2)))
    return dim, terms, g


def sectors(dim, terms, g):
    """W_6 on H_0 (integer matrix) and on H_1 (Z[omega] entries as pairs), via g-orbit representatives"""
    reps, orb = [], {}
    done = set()
    for x in range(dim):
        if x in done:
            continue
        o = [(x, 1)]
        y, s = g[0][x], g[1][x]
        while y != x:
            o.append((y, s))
            y, s = g[0][y], s * g[1][y]
        assert s == 1
        for z, _ in o:
            done.add(z)
        reps.append(x)
        orb[x] = o
    full = [x for x in reps if len(orb[x]) == 3]
    ridx0 = {x: k for k, x in enumerate(reps)}
    ridx1 = {x: k for k, x in enumerate(full)}
    w = {0: (1, 0), 1: (0, 1), 2: (-1, -1)}           # omega^k as a + b omega

    def zmul(a, b):
        return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0] - a[1] * b[1])
    M0 = [[0] * len(reps) for _ in reps]
    M1 = [[(0, 0)] * len(full) for _ in full]
    for x in reps:
        for (q, Mq, ridx, keep) in ((0, M0, ridx0, reps), (1, M1, ridx1, full)):
            if x not in ridx:
                continue
            vec = {}
            for j, (y, s) in enumerate(orb[x]):
                coef = w[(-q * j) % 3]
                coef = (coef[0] * s, coef[1] * s)
                for T in terms:
                    t, ts = T[0][y], T[1][y]
                    c = vec.get(t, (0, 0))
                    vec[t] = (c[0] + coef[0] * ts, c[1] + coef[1] * ts)
            for z in keep:
                if z in vec:
                    if q == 0:
                        Mq[ridx[z]][ridx[x]] += vec[z][0]
                        assert vec[z][1] == 0
                    else:
                        Mq[ridx[z]][ridx[x]] = vec[z]
    return M0, M1


def block(M1):
    d = len(M1)
    B = [[0] * (2 * d) for _ in range(2 * d)]
    for r in range(d):
        for c in range(d):
            a, b = M1[r][c]
            B[2 * r][2 * c], B[2 * r][2 * c + 1] = a, -b
            B[2 * r + 1][2 * c], B[2 * r + 1][2 * c + 1] = b, a - b
    return B


def polys_exact(M0, M1):
    d0, d1 = len(M0), len(M1)
    Pn = flint.fmpz_mat(M0).charpoly() if d0 else flint.fmpz_poly([1])
    P12 = flint.fmpz_mat(block(M1)).charpoly() if d1 else flint.fmpz_poly([1])
    co = P12.coeffs()
    Q = flint.fmpz_poly([c * 2 ** (2 * d1 - k) for k, c in enumerate(co)])
    return Pn, P12, Q, d1


Y = flint.fmpz_poly([0, 1])
D = (Y ** 2 - 6 * Y + 4) ** 2 * (Y ** 2 + 6 * Y + 4) ** 2
N = (Y ** 2 - 20) ** 2 * (Y ** 2 - 8) ** 2


def polys_mod(M0, M1, p):
    d1 = len(M1)
    Pn = flint.nmod_mat([[x % p for x in row] for row in M0], p).charpoly()
    B = block(M1)
    P12 = flint.nmod_mat([[x % p for x in row] for row in B], p).charpoly()
    co = [int(c) for c in P12.coeffs()]
    Q = flint.nmod_poly([(c * pow(2, 2 * d1 - k, p)) % p for k, c in enumerate(co)], p)
    Dp = flint.nmod_poly([int(c) % p for c in D.coeffs()], p)
    Np = flint.nmod_poly([int(c) % p for c in N.coeffs()], p)
    return Pn, Q, Dp, Np


def t1(plant=None):
    nsys, good, _, _ = q6()
    out, ok = {}, nsys >= 1 and len(good) == 1
    rep = {}
    for kind, defect in (("Q6", True), ("O27", True), ("O27s", False)):
        dim, terms, g = bundle(kind, plant)
        M0, M1 = sectors(dim, terms, g)
        Pn, P12, Q, d1 = polys_exact(M0, M1)
        held = (Pn ** 2 * D ** 2 == Q * N ** 2) if defect else (Pn ** 2 == Q)
        out[kind] = (dim, len(M0), d1, held)
        ok = ok and held
        if kind in ("Q6", "O27"):
            fac = P12.factor()
            square = all(e % 2 == 0 for _, e in fac[1])
            info = {"P_12 a square": square}
            if square:
                P1 = flint.fmpz_poly([1])
                for f, e in fac[1]:
                    P1 *= f ** (e // 2)
                P2 = flint.fmpz_poly([c * 2 ** (d1 - k) for k, c in enumerate(P1.coeffs())])
                gg = Pn.gcd(P2)
                info["neutral unpaired = N"] = (Pn // gg) == N
                info["charged unpaired = D"] = (P2 // gg) == D
            rep[kind] = info
    for kind, defect in (("O81", True), ("L30", False)):
        dim, terms, g = bundle(kind, plant)
        M0, M1 = sectors(dim, terms, g)
        held = True
        for p in PRIMES:
            Pn, Q, Dp, Np = polys_mod(M0, M1, p)
            held = held and ((Pn ** 2 * Dp ** 2 == Q * Np ** 2) if defect else (Pn ** 2 == Q))
        out[kind] = (dim, len(M0), len(M1), held)
        ok = ok and held
    say("T1 six-block systems of G_3 %d, with |Fix(C_tr)| = 3: %d; (dim, d_0, d_1, identity) %s; reported %s: %s"
        % (nsys, len(good), out, rep, ok))
    return ok


# ---------------------------------------------------------------- T2: the Leg(5) Pauli identity
def smat5(M):
    A = sp.zeros(6, 6)
    for i, (j, s) in enumerate(rho5(M)):
        A[j, i] = s
    return A


def mpow(A, k):
    out = (1, 0, 0, 1)
    for _ in range(k):
        out = mmul(out, A)
    return out


def minv(A):
    return (A[3], -A[1], -A[2], A[0])


def t2(plant=None):
    Ci = minv(C_om)
    WL = sum((smat5(mmul(mpow(C_om, j), mmul(Lm, mpow(Ci, j)))) for j in range(3)), sp.zeros(6, 6))
    gen = Lm if plant == "T2" else Rm
    WR = sum((smat5(mmul(mpow(C_om, j), mmul(gen, mpow(Ci, j)))) for j in range(3)), sp.zeros(6, 6))
    comm = (WL * WR - WR * WL) == sp.zeros(6, 6)
    phi = (1 + sp.sqrt(5)) / 2
    W6 = WL + WR
    E = (W6 - sp.expand(phi ** 2) * sp.eye(6)).nullspace(simplify=True)
    T = smat5(TAU)
    dimE = len(E)
    out = {"[W_L, W_R] = 0": comm, "dim E": dimE}
    ok = comm and dimE == 2
    if dimE == 2:
        Em = sp.Matrix.hstack(*E)
        # tau-eigenvectors inside E
        coeffs = {}
        for sgn in (1, -1):
            c = sp.symbols("c0 c1")
            v = Em * sp.Matrix(c)
            sol = sp.solve(list(sp.simplify(T * v - sgn * v)), c, dict=True)
            vecs = []
            for s_ in sol:
                vv = sp.simplify(v.subs(s_))
                free = [x for x in c if vv.has(x)]
                if free:
                    vv = sp.simplify(vv.subs({free[0]: 1, **{x: 0 for x in free[1:]}}))
                if vv != sp.zeros(6, 1):
                    vecs.append(vv)
            coeffs[sgn] = vecs
        inv_ok = len(coeffs[1]) == 1 and len(coeffs[-1]) == 1
        if inv_ok:
            ep = coeffs[1][0] / sp.sqrt(sp.simplify((coeffs[1][0].T * coeffs[1][0])[0]))
            em = coeffs[-1][0] / sp.sqrt(sp.simplify((coeffs[-1][0].T * coeffs[-1][0])[0]))
            if sp.simplify(ep[5]) < 0:
                ep = -ep
            if sp.simplify(em[3]) < 0:
                em = -em
            gauge = sp.simplify(em[3] - em[4]) == 0
            K = sp.I * (WL - WR)
            basis = [ep, em]
            A = sp.Matrix(2, 2, lambda a, b: sp.simplify((basis[a].T * K * basis[b])[0]))
            t = sp.sqrt(3) * sp.expand(phi ** 2)                     # sqrt(3) phi^2 sigma_y = [[0, -i t], [i t, 0]]
            offs = [sp.simplify(A[1, 0] / sp.I), sp.simplify(A[0, 1] / (-sp.I))]
            pauli = sp.simplify(A[0, 0]) == 0 and sp.simplify(A[1, 1]) == 0 and \
                all(sp.simplify(sp.expand(o ** 2 - t ** 2)) == 0 and sp.N(o, 50) > 0 for o in offs)
            out.update({"tau-invariant": inv_ok, "e_-4 = e_-5": gauge, "Pauli": pauli})
            ok = ok and gauge and pauli
        else:
            out["tau-invariant"] = False
            ok = False
    say("T2 %s: %s" % (out, ok))
    return ok


# ---------------------------------------------------------------- T3: the Siegel maps
def B2(u, plant=None):
    return u * u + mp.mpf(1) / 6 if plant == "T3" else u * u - u + mp.mpf(1) / 6


def ln_g(a, b, t, plant=None):
    y = mp.im(t)
    if y <= 0:
        raise ValueError("tau off the upper half plane")
    q = mp.exp(2j * mp.pi * t)
    qz = mp.exp(2j * mp.pi * (a * t + b))
    s = -mp.pi * y * B2(a % 1, plant) + mp.log(abs(1 - qz))
    n = 1
    while True:
        qn = q ** n
        term = mp.log(abs(1 - qn * qz)) + mp.log(abs(1 - qn / qz))
        s += term
        if abs(qn) < mp.mpf(10) ** (-mp.mp.dps - 5):
            break
        n += 1
    return s


def rho5_mp(M):
    A = mp.zeros(6, 6)
    for i, (j, s) in enumerate(rho5(M)):
        A[j, i] = s
    return A


def phi_siegel(t, plant=None):
    v = mp.matrix(6, 1)
    for i, l in enumerate(LINES5):
        f1 = -ln_g(mp.mpf(l[0]) / 5, mp.mpf(l[1]) / 5, t, plant)
        f2 = -ln_g(mp.mpf(2 * l[0]) / 5, mp.mpf(2 * l[1]) / 5, t, plant)
        v[i] = (f1 - f2) / mp.sqrt(2)
    return rho5_mp(Sm) * v


def I46(vec):
    p = [abs(vec[i]) ** 2 for i in range(6)]
    s = sum(p)
    p = [x / s for x in p]
    return sum(x ** 2 for x in p), sum(x ** 3 for x in p), p


def t3(plant=None):
    mp.mp.dps = 45
    t0 = mp.mpc("0.31", "1.7")
    base = I46(phi_siegel(t0, plant))
    inv = max(abs(I46(phi_siegel(t0 + 1, plant))[k] - base[k]) for k in (0, 1))
    inv = max(inv, max(abs(I46(phi_siegel(-1 / t0, plant))[k] - base[k]) for k in (0, 1)))

    def F(k, x, y):
        return I46(phi_siegel(mp.mpc(x, y), plant))[k]
    out, ok = {"invariance": mp.nstr(inv, 2)}, inv < mp.mpf(10) ** -35
    for k, xline, xother, ystar, sgn_line in ((0, mp.mpf(1) / 2, mp.mpf(0), mp.mpf("2.2726755929"), 1),
                                              (1, mp.mpf(0), mp.mpf(1) / 2, mp.mpf("2.3052230811"), 1)):
        mp.mp.dps = 30
        dy = lambda y: mp.diff(lambda yy: F(k, xline, yy), y)  # noqa: E731
        lo, hi = ystar - mp.mpf(10) ** -9, ystar + mp.mpf(10) ** -9
        near = dy(lo) * dy(hi) < 0                   # a sign change: a zero within 1e-9 of y*
        root = mp.findroot(dy, (lo, hi), solver="anderson") if near else None
        yy = root if near else ystar
        xx_line = mp.diff(lambda x: F(k, x, yy), xline, 2)
        xx_other = mp.diff(lambda x: F(k, x, yy), xother, 2)
        signs = xx_line > 0 and xx_other < 0
        name = "I4" if k == 0 else "I6"
        out[name] = {"y*": mp.nstr(root, 12) if root is not None else None, "within 1e-9": near,
                     "xx on its line > 0": xx_line > 0, "xx on the other < 0": xx_other < 0}
        ok = ok and near and signs
    mp.mp.dps = 45
    say("T3 %s: %s" % (out, ok))
    return ok


# ---------------------------------------------------------------- T4: the 5-division pole
def wp(a, b, t):
    q = mp.exp(2j * mp.pi * t)
    w = mp.exp(2j * mp.pi * (a * t + b))
    E2 = 1 - 24 * mp.nsum(lambda n: n * q ** n / (1 - q ** n), [1, mp.inf])
    s = w / (1 - w) ** 2
    n = 1
    while True:
        qn = q ** n
        term = qn * w / (1 - qn * w) ** 2 + qn / w / (1 - qn / w) ** 2
        s += term
        if abs(qn) < mp.mpf(10) ** (-mp.mp.dps - 5):
            break
        n += 1
    return -(mp.pi ** 2 / 3) * E2 - 4 * mp.pi ** 2 * s


def phi_wp(t):
    v = mp.matrix(6, 1)
    for i, l in enumerate(LINES5):
        f1 = wp(mp.mpf(l[0]) / 5, mp.mpf(l[1]) / 5, t)
        f2 = wp(mp.mpf(2 * l[0]) / 5, mp.mpf(2 * l[1]) / 5, t)
        v[i] = (f1 - f2) / mp.sqrt(2)
    return rho5_mp(Sm) * v


def t4(plant=None):
    x, yv = sp.symbols("x y")
    a, b = 0, sp.Rational(-1, 4)
    psi = {0: sp.Integer(0), 1: sp.Integer(1), 2: 2 * yv, 3: 3 * x ** 4 + 6 * a * x ** 2 + 12 * b * x - a ** 2,
           4: 4 * yv * (x ** 6 + 5 * a * x ** 4 + 20 * b * x ** 3 - 5 * a ** 2 * x ** 2 - 4 * a * b * x - 8 * b ** 2 -
                        a ** 3)}
    p5 = sp.expand(psi[4] * psi[2] ** 3 - psi[1] * psi[3] ** 3)
    p5 = sp.expand(p5.subs(yv ** 4, (x ** 3 + a * x + b) ** 2))
    c3 = 24 if plant == "T4" else 25
    card = 5 * x ** 12 - 95 * x ** 9 - 15 * x ** 6 + c3 * x ** 3 - 1
    ratio = sp.simplify(p5 / card)
    prop = ratio.free_symbols == set()
    mp.mp.dps = 45
    vals, ok = {}, prop
    for name, t, want in (("omega_+", mp.mpc(mp.mpf(1) / 2, mp.sqrt(3) / 2), (mp.mpf(1) / 5, mp.mpf(2) / 45)),
                          ("i", mp.mpc(0, 1), (mp.mpf(2) / 9, mp.mpf(17) / 288))):
        I4, I6, p = I46(phi_wp(t))
        err = max(abs(I4 - want[0]), abs(I6 - want[1]))
        vals[name] = mp.nstr(err, 2)
        ok = ok and err < mp.mpf(10) ** -30
        if name == "omega_+":
            ps = sorted(p)
            q = mp.exp(2j * mp.pi * t)
            E6 = 1 - 504 * mp.nsum(lambda n: n ** 5 * q ** n / (1 - q ** n), [1, mp.inf])
            g3 = 8 * mp.pi ** 6 / 27 * E6
            nrm = sum(abs(z) ** 2 for z in phi_wp(t))
            V = mp.im(t) ** 2 * nrm
            vals["sorted p at omega_+"] = [mp.nstr(z, 8) for z in ps]
            vals["V_wp ratio"] = mp.nstr(V / (mp.mpf(27) / 8 * mp.cbrt(5) * abs(g3) ** (mp.mpf(2) / 3)), 12)
    say("T4 the card's psi_5 a constant times the recursion's %s (ratio %s); |I - card| %s: %s"
        % (prop, ratio, vals, ok))
    return ok


def run(only, plant=None):
    fn = {"T1": t1, "T2": t2, "T3": t3, "T4": t4}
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
    say("VERDICT: the card holds where this seat checks it (T1-T4): %s; %s" % (all(res.values()), res))


if __name__ == "__main__":
    main()
