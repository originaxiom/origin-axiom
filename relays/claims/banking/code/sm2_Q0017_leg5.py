#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0017, its four modules recomputed from the card's definitions. Standard library,
python-flint, sympy and mpmath.

    python3 relays/claims/banking/code/sm2_Q0017_leg5.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0017_leg5.py --control  # Leg(5) without its Legendre signs: the halving pattern moves, exit 1

B1: the diagonal bundles B x Leg(5), with g = (C_tr, negC_0), W_6 = W_+ + W_-, H_q = ker(g - omega^q).
  * H_q's bases are the g-orbit sums sum_j omega^(-qj) g^j e. W_6 on H_0 is an integer matrix, and on H_1 a matrix over
    Z[omega].
  * P_neu = charpoly(W_6|H_0) and P_{2,chg}(y) = 2^(d_1) charpoly(W_6|H_1)(y/2).
  * The unpaired parts: the neutral surplus is the factors of P_neu beyond P_{2,chg}; the charged surplus is the reverse.
  * k = 3 is exact (flint), for O_27 with (3,3,3), (3,3,12), (3,3,15), for Q_6, and for P^1(F_2) x O_27 at Level 30.
    charpoly(W_6|H_1) is taken from the integer realification, whose charpoly is P_1 conj(P_1). That every factor occurs
    to even multiplicity, and that P_1 mod p agrees under both roots of omega, shows P_1 is rational.
  * k = 4 (O_81, and P^1(F_2) x O_81): the identity P_neu * (charged surplus) = P_{2,chg} * (neutral surplus), with the
    k = 3 surpluses (golden for (3,3,3), none for (3,3,15) and Level 30), mod several primes p = 1 mod 3 (nmod charpolys). This is an identity check at those primes, not a
    proof.
  * Q_6: the 6-block systems of O_27^(3,3,3), found by minimal-block closure, and the one with |Fix(C_tr)| = 3.
  * |G_3|, |G_4| by closure. Delta_2, Delta_4, Delta_6 from the power sums of the surpluses.
B2: W_L, W_R on Leg(5), exactly with sympy:
  * [W_L, W_R] = 0;
  * E_{phi^2} with the card's basis (e_+, e_-), and i(W_L - W_R) on it against sqrt(3) phi^2 sigma_y.
B3: the Siegel and Weierstrass Leg(5) maps as the card defines them, at 45 digits:
  * equivariance under S and T (weights 0 and 2);
  * the three reflections (|tau| = 1, Re tau = 1/2, |tau - 1| = 1) as C_3-conjugates of tau_mir (exact, in PGL(2, Z)),
    and the real Siegel map's lock Phi(r tau) = rho(r) Phi(tau) on each, with rho(r) Phi = Phi on the line;
  * y* for I4_Siegel on Re tau = 1/2 and I6_Siegel on Re tau = 0 (roots of d/dy), and the signs of I_xx at x = 0 and 1/2.
B4: psi_5 of y^2 = 4x^3 - 1 by the division-polynomial recursion (sympy), against the card's polynomial:
  * Phi^wp at omega_+: I_4, I_6, and the norm split over W_{6,om}'s eigenspaces (-2 sqrt 5, 2 sqrt 5, phi^2, phi^-2);
  * V_wp(omega_+) against (27/8) 5^(1/3) |g_3(omega_+)|^(2/3), with g_3 = (8 pi^6 / 27) E_6;
  * Phi^wp at tau = i: I_4 and I_6.
Not computed:
  * "All k >= 3": I check k = 3 exactly and k = 4 mod p. The card's step from G_3 and G_4 to every k is not written on
    the card.
  * The mirror lock's "global maximum I_6 = 11/90 ... vanishing at omega_+". The Siegel map's I_6 on Re tau = 1/2 runs
    from 0.086 at y = 0.9 down to 0.03, and is not 11/90 anywhere I evaluated. Neither the maximum of I_6 on the
    mirror's fixed space (1) nor I_6 of the +-2 sqrt 5 eigenvectors (17/180) is 11/90. At omega_+ the Siegel map's
    E_{phi^(+-2)} components vanish, which is printed.
"""
import sys, time
from itertools import product
import flint
import sympy as sp
import mpmath as mp

CONTROL = "--control" in sys.argv
ok = {}
# ---------------------------------------------------------------- actions
LINES5 = [(1, 0), (0, 1), (1, 1), (1, 2), (1, 3), (1, 4)]
LINES2 = [(1, 0), (0, 1), (1, 1)]
def norm(v, p):
    a, b = v[0] % p, v[1] % p
    if a: return (1, b * pow(a, -1, p) % p), a
    return (0, 1), b
def leg(s): return 1 if (CONTROL or s % 5 in (1, 4)) else -1
def line_act(M, lines, p, signed):
    out = []
    for l in lines:
        nl, s = norm((M[0][0] * l[0] + M[0][1] * l[1], M[1][0] * l[0] + M[1][1] * l[1]), p)
        out.append((lines.index(nl), leg(s) if signed else 1))
    return out
Lm = ((1, 1), (0, 1)); Rm = ((1, 0), (1, 1)); Sm = ((0, -1), (1, 0)); Tm = Lm
nC0 = ((-1, -1), (1, 0)); Com = ((0, 1), (-1, 1)); C3m = ((0, -1), (1, -1)); TAU = ((0, 1), (1, 0))
def Ltr(v, N): x, y, z = v; return (x, z, (x * z - y) % N)
def Rtr(v, N): x, y, z = v; return (z, y, (y * z - x) % N)
def Ctr(v, N): x, y, z = v; return (y, z, x)
def orbit(s, N):
    O = {s}; st = [s]
    while st:
        v = st.pop()
        for u in (Ltr(v, N), Rtr(v, N)):
            if u not in O: O.add(u); st.append(u)
    return sorted(O)
def base_orbit(s, N):
    O = orbit(s, N); ix = {v: i for i, v in enumerate(O)}
    return (len(O), [(ix[Ltr(v, N)], 1) for v in O], [(ix[Rtr(v, N)], 1) for v in O], [(ix[Ctr(v, N)], 1) for v in O]), O, ix
def tensor(*facs):
    dims = [f[0] for f in facs]; tot = 1
    for d in dims: tot *= d
    def comb(k):
        res = []
        for idx in product(*[range(d) for d in dims]):
            j, s = 0, 1
            for f, i in zip(facs, idx):
                t, sg = f[k][i]; j = j * f[0] + t; s *= sg
            res.append((j, s))
        return res
    return tot, comb(1), comb(2), comb(3)
def compose(a, b): return [(a[j][0], s * a[j][1]) for (j, s) in b]
def inverse(a):
    r = [None] * len(a)
    for i, (j, s) in enumerate(a): r[j] = (i, s)
    return r
def W6_columns(n, mL, mR, g):
    gi = inverse(g); g2 = compose(g, g); g2i = inverse(g2)
    cols = [dict() for _ in range(n)]
    for X in (mL, mR):
        for A, Ai in ((None, None), (g, gi), (g2, g2i)):
            T_ = X if A is None else compose(A, compose(X, Ai))
            for i, (j, s) in enumerate(T_): cols[i][j] = cols[i].get(j, 0) + s
    return cols
def sectors(n, cols, g):
    where = [None] * n; reps = []
    for e in range(n):
        if where[e] is not None: continue
        reps.append(e); where[e] = (e, 0, 1); cur = (e, 1)
        for m in (1, 2):
            j, s = g[cur[0]][0], cur[1] * g[cur[0]][1]
            if where[j] is None: where[j] = (e, m, s)
            cur = (j, s)
        cur = (g[cur[0]][0], cur[1] * g[cur[0]][1])
        assert cur == (e, 1)
    fixed = {r for r in reps if g[r] == (r, 1)}
    ri = {r: i for i, r in enumerate(reps)}; rep1 = [r for r in reps if r not in fixed]; r1 = {r: i for i, r in enumerate(rep1)}
    WW = [(1, 0), (0, 1), (-1, -1)]
    A0 = [[0] * len(reps) for _ in reps]; A1a = [[0] * len(rep1) for _ in rep1]; A1b = [[0] * len(rep1) for _ in rep1]
    for e in reps:
        for f, c in cols[e].items():
            r, m, s = where[f]
            A0[ri[r]][ri[e]] += c * s
            if e in r1 and r in r1:
                w = WW[m % 3]; A1a[r1[r]][r1[e]] += c * s * w[0]; A1b[r1[r]][r1[e]] += c * s * w[1]
    return A0, A1a, A1b
def realify(A1a, A1b):
    n = len(A1a); big = [[0] * (2 * n) for _ in range(2 * n)]
    for i in range(n):
        for j in range(n):
            a, b = A1a[i][j], A1b[i][j]
            big[2 * i][2 * j] += a; big[2 * i][2 * j + 1] -= b; big[2 * i + 1][2 * j] += b; big[2 * i + 1][2 * j + 1] += a - b
    return big
def scale2(P):
    d = P.degree(); cs = [int(c) for c in P.coeffs()]
    return flint.fmpz_poly([c * 2 ** (d - i) for i, c in enumerate(cs)])
def facdict(P): return {str(f): (f, m) for f, m in P.factor()[1]}
PRIMES = [1000003, 1000033, 1000039, 1000081]          # all = 1 mod 3
def omega_root(p): return next(r for r in range(2, p) if (r * r + r + 1) % p == 0)
def H1_modp(A1a, A1b, p, r):
    n = len(A1a)
    return flint.nmod_mat(n, n, [(A1a[i][j] + A1b[i][j] * r) % p for i in range(n) for j in range(n)], p).charpoly()
def exact_bundle(facs):
    tot, mL, mR, g = tensor(*facs)
    A0, A1a, A1b = sectors(tot, W6_columns(tot, mL, mR, g), g)
    P0 = flint.fmpz_mat(A0).charpoly(); P12 = flint.fmpz_mat(realify(A1a, A1b)).charpoly()
    fs = P12.factor()[1]; even = all(m % 2 == 0 for _, m in fs)
    P1 = flint.fmpz_poly([1])
    for f, m in fs: P1 *= f ** (m // 2)
    p = PRIMES[0]; r = omega_root(p)
    real = (H1_modp(A1a, A1b, p, r) == H1_modp(A1a, A1b, p, (p - 1 - r) % p)
            and H1_modp(A1a, A1b, p, r) == flint.nmod_poly([int(c) % p for c in P1.coeffs()], p))
    P2 = scale2(P1); d0, d2 = facdict(P0), facdict(P2)
    neu = {k: d0[k][1] - d2.get(k, (0, 0))[1] for k in d0 if d0[k][1] > d2.get(k, (0, 0))[1]}
    chg = {k: d2[k][1] - d0.get(k, (0, 0))[1] for k in d2 if d2[k][1] > d0.get(k, (0, 0))[1]}
    return dict(dim=tot, h0=len(A0), h1=len(A1a), even=even, real=real, neu=neu, chg=chg, P0=P0, P2=P2,
                fneu={k: d0[k][0] for k in neu}, fchg={k: d2[k][0] for k in chg})
def modp_bundle(facs, Dneu, Dchg, primes):
    tot, mL, mR, g = tensor(*facs)
    A0, A1a, A1b = sectors(tot, W6_columns(tot, mL, mR, g), g)
    res = []
    for p in primes:
        r = omega_root(p)
        P0 = flint.nmod_mat(len(A0), len(A0), [x % p for row in A0 for x in row], p).charpoly()
        P1 = H1_modp(A1a, A1b, p, r); d = P1.degree()
        P2 = flint.nmod_poly([int(c) * pow(2, d - i, p) % p for i, c in enumerate(P1.coeffs())], p)
        conj_same = (P1 == H1_modp(A1a, A1b, p, (p - 1 - r) % p)) if len(A0) <= 1500 else True
        lhs = P0 * flint.nmod_poly([int(c) % p for c in Dchg.coeffs()], p)
        rhs = P2 * flint.nmod_poly([int(c) % p for c in Dneu.coeffs()], p)
        res.append(lhs == rhs and conj_same)
    return dict(dim=tot, h0=len(A0), h1=len(A1a), ok=res)
leg5 = (6, line_act(Lm, LINES5, 5, True), line_act(Rm, LINES5, 5, True), line_act(nC0, LINES5, 5, True))
p12 = (3, line_act(Lm, LINES2, 2, False), line_act(Rm, LINES2, 2, False), line_act(nC0, LINES2, 2, False))
GOLD = {"x^2 + (-6)*x + 4": 2, "x^2 + 6*x + 4": 2}; NEUT = {"x^2 + (-20)": 2, "x^2 + (-8)": 2}
t0 = time.time()
B1 = {}
O27 = {}
for s in ((3, 3, 3), (3, 3, 12), (3, 3, 15)):
    base, O, ix = base_orbit(s, 27); O27[s] = (base, O, ix)
    B1[("O_27", s)] = exact_bundle([base, leg5])
B1[("Level30 O_27", (3, 3, 3))] = exact_bundle([p12, O27[(3, 3, 3)][0], leg5])
# Q_6: block systems of O_27^(3,3,3)
base, O, ix = O27[(3, 3, 3)]; n27 = base[0]
gens = [[j for j, _ in base[1]], [j for j, _ in base[2]]]
def min_block(a, b):
    par = list(range(n27))
    def find(x):
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    def union(x, y):
        x, y = find(x), find(y)
        if x == y: return False
        par[x] = y; return True
    union(a, b); changed = True
    while changed:
        changed = False
        for gmap in gens:
            for x in range(n27):
                if union(gmap[x], gmap[find(x)]): changed = True
    cl = {}
    for x in range(n27): cl.setdefault(find(x), []).append(x)
    return sorted(tuple(sorted(c)) for c in cl.values())
systems = {}
for b in range(1, n27):
    bs = min_block(0, b)
    if len(bs) == 6: systems[tuple(bs)] = bs
cmap = [j for j, _ in base[3]]
q6 = []
for bs in systems.values():
    bi = {x: k for k, blk in enumerate(bs) for x in blk}
    acts = [[bi[gm[blk[0]]] for blk in bs] for gm in gens + [cmap]]
    if all(len({bi[gm[x]] for x in blk}) == 1 for gm in gens + [cmap] for blk in bs):
        q6.append((bs, acts, sum(1 for k in range(6) if acts[2][k] == k)))
q6_fix3 = [q for q in q6 if q[2] == 3]
ok["Q_6 unique"] = len(q6_fix3) == 1
if q6_fix3:
    acts = q6_fix3[0][1]
    Q6 = (6, [(j, 1) for j in acts[0]], [(j, 1) for j in acts[1]], [(j, 1) for j in acts[2]])
    B1[("Q_6", None)] = exact_bundle([Q6, leg5])
def gorder(maps):
    n = len(maps[0]); e = tuple(range(n)); G = {e}; fr = [e]
    while fr:
        nx = []
        for x in fr:
            for m in maps:
                y = tuple(m[i] for i in x)
                if y not in G: G.add(y); nx.append(y)
        fr = nx
    return len(G)
b81, O81, ix81 = base_orbit((3, 3, 3), 81)
G3 = gorder(gens); G4 = gorder([[j for j, _ in b81[1]], [j for j, _ in b81[2]]])
gp = flint.fmpz_poly([1]); npoly = flint.fmpz_poly([1])
ref = B1[("O_27", (3, 3, 3))]
for k, f in ref["fchg"].items(): gp *= f ** ref["chg"][k]
for k, f in ref["fneu"].items(): npoly *= f ** ref["neu"][k]
B1k4 = {"O_81": modp_bundle([b81, leg5], npoly, gp, PRIMES),
        "O_81 sister": modp_bundle([base_orbit((3, 3, 15), 81)[0], leg5], flint.fmpz_poly([1]), flint.fmpz_poly([1]), PRIMES[:2]),
        "Level30 O_81": modp_bundle([p12, b81, leg5], flint.fmpz_poly([1]), flint.fmpz_poly([1]), PRIMES[:2])}
def powersums(P, mmax):
    # Newton's identities on the monic integer polynomial
    c = [int(x) for x in reversed(P.coeffs())]; d = len(c) - 1; e = [(-1) ** i * c[i] for i in range(d + 1)]
    pw = [d]
    for k in range(1, 2 * mmax + 1):
        s = (-1) ** (k - 1) * k * e[k] if k <= d else 0
        for i in range(1, k):
            if i <= d: s += (-1) ** (i - 1) * e[i] * pw[k - i]
        pw.append(s)
    return pw
def delta(res, mmax=3):
    pn = powersums(res["P0"], mmax); pc = powersums(res["P2"], mmax)
    return [pn[2 * m] - pc[2 * m] for m in range(1, mmax + 1)]
for key, res in B1.items():
    print("B1 %s %s: dim %d, H_0 %d, H_1 %d; H_1 rational %s; neutral surplus %s, charged surplus %s; Delta_2,4,6 %s"
          % (key[0], key[1] or "", res["dim"], res["h0"], res["h1"], res["even"] and res["real"], res["neu"], res["chg"], delta(res)))
for key, res in B1k4.items():
    print("B1 k = 4 %s: dim %d, H_0 %d, H_1 %d; P_neu * charged = P_{2,chg} * neutral (the k = 3 surpluses: golden for O_81, none for the sister and Level 30) mod %d primes: %s"
          % (key, res["dim"], res["h0"], res["h1"], len(res["ok"]), res["ok"]))
print("B1 |G_3| %d, |G_4| %d; 6-block systems of O_27^(3,3,3): %d, with |Fix(C_tr)| = 3: %d  (%.0fs)" % (G3, G4, len(q6), len(q6_fix3), time.time() - t0))
golden = lambda r: r["chg"] == GOLD and r["neu"] == NEUT
zero = lambda r: r["chg"] == {} and r["neu"] == {}
ok["B1"] = (all(r["even"] and r["real"] for r in B1.values()) and golden(B1[("O_27", (3, 3, 3))]) and golden(B1[("O_27", (3, 3, 12))])
            and zero(B1[("O_27", (3, 3, 15))]) and zero(B1[("Level30 O_27", (3, 3, 3))]) and ok["Q_6 unique"] and golden(B1[("Q_6", None)])
            and all(all(r["ok"]) for r in B1k4.values()) and G3 == 216 and G4 == 1944)
# ---------------------------------------------------------------- B2
def legm(M):
    A = sp.zeros(6, 6)
    for i, (j, s) in enumerate(line_act(M, LINES5, 5, True)): A[j, i] = s
    return A
Cm = legm(Com)
WL = sum((Cm ** j * legm(Lm) * Cm ** (-j) for j in range(3)), sp.zeros(6, 6)); WR = sum((Cm ** j * legm(Rm) * Cm ** (-j) for j in range(3)), sp.zeros(6, 6))
Wom = WL + WR; phi = (1 + sp.sqrt(5)) / 2
E = (Wom - phi ** 2 * sp.eye(6)).nullspace()
Tm_ = legm(TAU)
def orth_in(space, sign):
    M = sp.Matrix.hstack(*space)
    ns = (M.T * (Tm_ - sign * sp.eye(6)) * M).nullspace() if space else []
    return [sp.simplify(M * v) for v in ns]
ok["B2"] = False
if len(E) == 2:
    ep = orth_in(E, 1); em = orth_in(E, -1)
    if len(ep) == 1 and len(em) == 1:
        ep = ep[0] / sp.sqrt(sp.simplify((ep[0].T * ep[0])[0])); em = em[0] / sp.sqrt(sp.simplify((em[0].T * em[0])[0]))
        if sp.simplify(ep[5]) < 0: ep = -ep
        if sp.simplify(em[3]) < 0: em = -em
        Bs = sp.Matrix.hstack(ep, em)
        Mx = sp.simplify(Bs.T * (sp.I * (WL - WR)) * Bs)
        sy = sp.Matrix([[0, -sp.I], [sp.I, 0]])
        ok["B2"] = ((WL * WR - WR * WL) == sp.zeros(6, 6) and all(sp.minimal_polynomial(sp.expand(e_), sp.Symbol("z")) == sp.Symbol("z")
                                                            for e_ in (Mx - sp.sqrt(3) * phi ** 2 * sy) if e_ != 0)
                    and sp.simplify(em[3] - em[4]) == 0)
        print("B2 [W_L, W_R] = 0: %s; W_{6,om} eigenvalues %s; i(W_L - W_R) on (e_+, e_-) = %s"
              % ((WL * WR - WR * WL) == sp.zeros(6, 6), sorted(Wom.eigenvals().items(), key=lambda t: float(t[0])), Mx.tolist()))
# ---------------------------------------------------------------- B3, B4
mp.mp.dps = 45; I = mp.mpc(0, 1)
def legmp(M):
    A = mp.zeros(6, 6)
    for i, (j, s) in enumerate(line_act(M, LINES5, 5, True)): A[j, i] = s
    return A
def lng(a, b, t):
    q = mp.exp(2 * I * mp.pi * t); qz = mp.exp(2 * I * mp.pi * (a * t + b)); u = a % 1
    s = -mp.pi * mp.im(t) * (u * u - u + mp.mpf(1) / 6) + mp.log(abs(1 - qz)); n = 1
    while True:
        s += mp.log(abs(1 - q ** n * qz)) + mp.log(abs(1 - q ** n / qz)); n += 1
        if abs(q) ** n < mp.mpf(10) ** -60: return s
def Fs(a, b, t): return -lng(a, b, t)
def E2(t):
    q = mp.exp(2 * I * mp.pi * t); return 1 - 24 * mp.nsum(lambda n: n * q ** n / (1 - q ** n), [1, mp.inf])
def E6(t):
    q = mp.exp(2 * I * mp.pi * t); return 1 - 504 * mp.nsum(lambda n: n ** 5 * q ** n / (1 - q ** n), [1, mp.inf])
def wp(a, b, t):
    q = mp.exp(2 * I * mp.pi * t); w = mp.exp(2 * I * mp.pi * (a * t + b)); s = w / (1 - w) ** 2; n = 1
    while True:
        s += q ** n * w / (1 - q ** n * w) ** 2 + q ** n / w / (1 - q ** n / w) ** 2; n += 1
        if abs(q) ** n < mp.mpf(10) ** -60: return -(mp.pi ** 2 / 3) * E2(t) - 4 * mp.pi ** 2 * s
RS = legmp(Sm)
def Phi(F, t):
    return RS * mp.matrix([(F(mp.mpf(l[0]) / 5, mp.mpf(l[1]) / 5, t) - F(mp.mpf(2 * l[0]) / 5, mp.mpf(2 * l[1]) / 5, t)) / mp.sqrt(2) for l in LINES5])
def mob(M, t): return (M[0][0] * t + M[0][1]) / (M[1][0] * t + M[1][1])
def I46(v):
    n = sum(abs(x) ** 2 for x in v); p = [abs(x) ** 2 / n for x in v]
    return sum(x ** 2 for x in p), sum(x ** 3 for x in p)
tq = mp.mpc(mp.mpf(13) / 100, mp.mpf(13) / 10)
eq = 0
for F, wt in ((Fs, 0), (wp, 2)):
    for M in (Sm, Tm):
        eq = max(eq, max(abs(x) for x in (Phi(F, mob(M, tq)) - (M[1][0] * tq + M[1][1]) ** wt * legmp(M) * Phi(F, tq))))
def pgl_eq(A, B): return any(all(A[i][j] == s * B[i][j] for i in range(2) for j in range(2)) for s in (1, -1))
def mm(A, B): return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
C3i = ((-1, 1), (-1, 0))
refl = {"|tau| = 1": ((0, 1), (1, 0)), "Re tau = 1/2": ((-1, 1), (0, 1)), "|tau - 1| = 1": ((1, 0), (1, -1))}
conjs = [TAU, mm(mm(C3m, TAU), C3i), mm(mm(C3i, TAU), C3m)]
refl_ok = all(any(pgl_eq(r, c) for c in conjs) for r in refl.values()) and len({tuple(map(tuple, c)) for c in conjs}) == 3
lock = 0; fixres = 0
pts = {"|tau| = 1": mp.exp(I * mp.mpf('1.3')), "Re tau = 1/2": mp.mpc(0.5, mp.mpf('1.7')), "|tau - 1| = 1": 1 + mp.exp(I * mp.mpf('1.9'))}
for nm, r in refl.items():
    rt = (r[0][0] * mp.conj(tq) + r[0][1]) / (r[1][0] * mp.conj(tq) + r[1][1])
    lock = max(lock, max(abs(x) for x in (Phi(Fs, rt) - legmp(r) * Phi(Fs, tq))))
    v = Phi(Fs, pts[nm]); fixres = max(fixres, max(abs(x) for x in (legmp(r) * v - v)))
print("B3 equivariance under S, T (Siegel weight 0, wp weight 2): worst %s; the three reflections are the C_3-conjugates of tau_mir: %s;"
      " Phi(r tau) = rho(r) Phi(tau): %s; on each line rho(r) Phi = Phi: %s" % (mp.nstr(eq, 5), refl_ok, mp.nstr(lock, 5), mp.nstr(fixres, 5)))
mp.mp.dps = 30
def I4f(x, y): return I46(Phi(Fs, mp.mpc(x, y)))[0]
def I6f(x, y): return I46(Phi(Fs, mp.mpc(x, y)))[1]
ys4 = mp.findroot(lambda y: mp.diff(lambda yy: I4f(mp.mpf(1) / 2, yy), y), mp.mpf('2.27'))
ys6 = mp.findroot(lambda y: mp.diff(lambda yy: I6f(0, yy), y), mp.mpf('2.30'))
h = [mp.diff(lambda xx: I4f(xx, ys4), mp.mpf(1) / 2, 2), mp.diff(lambda xx: I4f(xx, ys4), 0, 2),
     mp.diff(lambda xx: I6f(xx, ys6), 0, 2), mp.diff(lambda xx: I6f(xx, ys6), mp.mpf(1) / 2, 2)]
print("B3 y* of I4 on Re tau = 1/2: %s; of I6 on Re tau = 0: %s; I4_xx(1/2), I4_xx(0), I6_xx(0), I6_xx(1/2) at y*: %s"
      % (mp.nstr(ys4, 12), mp.nstr(ys6, 12), [mp.nstr(x, 6) for x in h]))
ok["B3"] = (eq < mp.mpf(10) ** -35 and refl_ok and lock < mp.mpf(10) ** -25 and fixres < mp.mpf(10) ** -25
            and abs(ys4 - mp.mpf('2.2726755929')) < mp.mpf(10) ** -9 and abs(ys6 - mp.mpf('2.3052230811')) < mp.mpf(10) ** -9
            and h[0] > 0 and h[1] < 0 and h[2] > 0 and h[3] < 0)
# B4
x_, y_ = sp.symbols("x y")
A_, B_ = 0, sp.Rational(-1, 4)        # (y/2)^2 = x^3 - 1/4
psi = {0: sp.Integer(0), 1: sp.Integer(1), 2: 2 * y_, 3: 3 * x_ ** 4 + 6 * A_ * x_ ** 2 + 12 * B_ * x_ - A_ ** 2,
       4: 4 * y_ * (x_ ** 6 + 5 * A_ * x_ ** 4 + 20 * B_ * x_ ** 3 - 5 * A_ ** 2 * x_ ** 2 - 4 * A_ * B_ * x_ - 8 * B_ ** 2 - A_ ** 3)}
psi[5] = psi[4] * psi[2] ** 3 - psi[1] * psi[3] ** 3
p5 = sp.Poly(sp.expand(sp.expand(psi[5]).subs(y_, sp.sqrt(x_ ** 3 + A_ * x_ + B_))), x_)
card_p5 = sp.Poly(5 * x_ ** 12 - 95 * x_ ** 9 - 15 * x_ ** 6 + 25 * x_ ** 3 - 1, x_)
p5_ok = sp.simplify(p5.as_expr() * card_p5.LC() / p5.LC() - card_p5.as_expr()) == 0
mp.mp.dps = 45
wplus = mp.exp(I * mp.pi / 3)
vw = Phi(wp, wplus); i4, i6 = I46(vw)
evs = [-2 * sp.sqrt(5), 2 * sp.sqrt(5), phi ** 2, phi ** -2]
def proj(e):
    ns = (Wom - e * sp.eye(6)).nullspace()
    if not ns: return mp.zeros(6, 6)                  # an empty eigenspace (as under the control)
    Bm = sp.Matrix.hstack(*ns); Pm = Bm * (Bm.T * Bm).inv() * Bm.T
    return mp.matrix([[mp.mpf(sp.N(Pm[i, j], 60)) for j in range(6)] for i in range(6)])
Ps = [proj(e) for e in evs]
nv = sum(abs(x) ** 2 for x in vw); split = [sum(abs(x) ** 2 for x in (P * vw)) / nv for P in Ps]
g3 = (8 * mp.pi ** 6 / 27) * E6(wplus)
Vwp = mp.im(wplus) ** 2 * nv; Vcard = mp.mpf(27) / 8 * mp.cbrt(5) * abs(g3) ** (mp.mpf(2) / 3)
# the 5-division values: wp at (a tau + b) for 5-torsion of the omega_+ lattice, rescaled to g_2 = 0, g_3 = 1, are roots of psi_5
lam = g3 ** (mp.mpf(1) / 6)
roots = [wp(mp.mpf(l[0]) / 5, mp.mpf(l[1]) / 5, wplus) / lam ** 2 for l in LINES5] + [wp(mp.mpf(2 * l[0]) / 5, mp.mpf(2 * l[1]) / 5, wplus) / lam ** 2 for l in LINES5]
P5n = lambda z: 5 * z ** 12 - 95 * z ** 9 - 15 * z ** 6 + 25 * z ** 3 - 1
rootres = max(abs(P5n(z)) / (1 + abs(z) ** 12) for z in roots)
vi = Phi(wp, I); j4, j6 = I46(vi)
sv = Phi(Fs, wplus); ns_ = sum(abs(x) ** 2 for x in sv); sgold = [sum(abs(x) ** 2 for x in (P * sv)) / ns_ for P in Ps[2:]]
print("B4 psi_5 (division-polynomial recursion) = the card's, up to its leading coefficient: %s; wp(5-torsion)/g_3^(1/3) are its roots: residual %s"
      % (p5_ok, mp.nstr(rootres, 5)))
print("B4 Phi^wp(omega_+): I_4 %s, I_6 %s; norm split over (-2 sqrt 5, 2 sqrt 5, phi^2, phi^-2): %s; V_wp %s against (27/8) 5^(1/3) |g_3|^(2/3) %s;"
      " Phi^wp(i): I_4 %s, I_6 %s; the Siegel map at omega_+ on E_{phi^(+-2)}: %s"
      % (mp.nstr(i4, 30), mp.nstr(i6, 30), [mp.nstr(x, 12) for x in split], mp.nstr(Vwp, 20), mp.nstr(Vcard, 20), mp.nstr(j4, 30), mp.nstr(j6, 30),
         [mp.nstr(x, 5) for x in sgold]))
tol = mp.mpf(10) ** -35
ok["B4"] = (p5_ok and rootres < mp.mpf(10) ** -30 and abs(i4 - mp.mpf(1) / 5) < tol and abs(i6 - mp.mpf(2) / 45) < tol
            and abs(split[0]) < tol and abs(split[1]) < tol and abs(split[2] - mp.mpf(4) / 5) < tol and abs(split[3] - mp.mpf(1) / 5) < tol
            and abs(Vwp - Vcard) < tol * Vcard and abs(j4 - mp.mpf(2) / 9) < tol and abs(j6 - mp.mpf(17) / 288) < tol)
print("DECISIVE: B1, at k = 3 exactly: the unpaired defect of O_27^(3,3,3) x Leg(5) and of Q_6 x Leg(5) is (y^2 - 6y + 4)^2 (y^2 + 6y + 4)^2 charged"
      " with (y^2 - 20)^2 (y^2 - 8)^2 neutral, the sister (3,3,15) and Level 30 halve exactly, |G_3| = 216, |G_4| = 1944, Q_6 unique; at k = 4 the"
      " same identities hold mod four (Level 30, sister: two) primes: %s" % ok["B1"])
print("DECISIVE: B2, [W_L, W_R] = 0 and i(W_L - W_R) on E_{phi^2} in the card's basis is sqrt(3) phi^2 sigma_y: %s" % ok["B2"])
print("DECISIVE: B3, Siegel and wp equivariance below 1e-35, the three mirror lines as C_3-conjugates of tau_mir with the Siegel lock,"
      " y* = 2.2726755929 and 2.3052230811 with I4_xx(1/2) > 0 > I4_xx(0) and I6_xx(0) > 0 > I6_xx(1/2): %s" % ok["B3"])
print("DECISIVE: B4, psi_5 of y^2 = 4x^3 - 1, Phi^wp(omega_+) at I_4 = 1/5, I_6 = 2/45 with the 0:0:4/5:1/5 split, V_wp(omega_+), and"
      " Phi^wp(i) at I_4 = 2/9, I_6 = 17/288: %s" % ok["B4"])
print("NOT COMPUTED: all k >= 5 (the card's step from G_3 and G_4 is not written out); the mirror lock's 'global maximum I_6 = 11/90'"
      " (no reading found: the Siegel map's I_6 on Re tau = 1/2 is not 11/90)")
good = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("RETURN: every computed claim reproduces; the all-k statement and the I_6 = 11/90 lock are not pinned by the card" if good
                      else "the checks do not reproduce: %s" % [k for k, v in ok.items() if not v]))
sys.exit(0 if good else 1)
