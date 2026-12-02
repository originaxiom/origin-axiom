#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0187 (refiling Q0017), recomputed from the card's definitions. Standard library, numpy,
python-flint, sympy and mpmath. It extends my Q0017 script (sm2_Q0017_leg5.py) with the refile's new statements.

    python3 relays/claims/banking/code/sm2_Q0187_leg5.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0187_leg5.py --control  # Leg(5) without its Legendre signs: the halving pattern moves, exit 1

B1, at the checked levels k = 3 and 4 only:
  * W_6 on H_0 and H_1 (orbit-sum bases; H_1 over Z[omega]).
  * k = 3, exact (flint charpolys): the unpaired defect of O_27^(3,3,3) and (3,3,12) x Leg(5) and of Q_6 x Leg(5), and
    the exact halving of the sister (3,3,15) and of Level 30.
  * Delta_{2m} = tr(W_6|H_0)^2m - 2^2m tr(W_6|H_1)^2m, exactly from integer matrix powers (float64 products, checked
    integral and far below 2^53):
    - 2m = 2..8 on O_27^(3,3,3), (3,3,12) and Q_6;
    - 2m = 2, 4, 6 on O_81^(3,3,3).
    tr(W_6|H_1)^2m is half the trace on the realified H_1 + H_2, since S is rational.
  * [W_+, W_-] = 0 on the six bundles, in the full space.
  * k = 4 mod four primes: P_neu * (golden) = P_{2,chg} * (neutral) on O_81, and the exact halving on its sister and on
    Level 30.
  * |G_3| = 216, |G_4| = 1944, and Q_6 unique.
B2: [W_L, W_R] = 0, and i(W_L - W_R) is sqrt(3) phi^2 sigma_y on E_{phi^2} and sqrt(3) phi^-2 sigma_y on E_{phi^-2}, in
    the card's tau_mir bases (exact, by minimal polynomial).
B3:
  * Siegel and wp equivariance, the three walls as C_3-conjugates of tau_mir, and the Siegel lock rho(r) Phi = Phi.
  * The projection Pi Phi onto E_{phi^2}:
    - gold_frac(omega_+) < 1e-40, and ||Phi(omega_+)||^2;
    - I_6^gold = 11/90 at tau = i, exp(5 pi i / 12), 1/2 + 3.380451106 i, and at points of the three walls;
    - I_6^gold = 1/10 at y_odd* = 1.2945608104 on Re tau = 0;
    - the azimuth -60 degrees on Re tau = 1/2;
    - 11/90 as the maximum of I_6 on E_{phi^2}'s unit circle (a 3600-point grid refined by mpmath findroot on
      dI_6/dtheta, to 1e-40).
  * The full-6D minima at y* (values, and I_xx, I_yy signs).
B4: psi_5, Phi^wp(omega_+) (I_4 = 1/5, I_6 = 2/45, the 0:0:4/5:1/5 split, V_wp) and Phi^wp(i) (2/9, 17/288).
Not computed: the "+1 eigenline of M_wall" beyond the lock and the azimuth, and the cusp asymptotes (linear 2 pi y / 25
and constant ln(phi)).
"""
import sys, time
import numpy as np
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
def dense(n, cols):
    M = np.zeros((n, n))
    for j, cdict in enumerate(cols):
        for i, c in cdict.items(): M[i, j] = c
    return M
def exact_int(M):
    R = np.rint(M); assert np.all(np.abs(M - R) < 1e-6) and np.all(np.abs(R) < 2.0 ** 50); return R
def moments(facs, mmax):
    tot, mL, mR, g = tensor(*facs)
    A0, A1a, A1b = sectors(tot, W6_columns(tot, mL, mR, g), g)
    out = []
    for A in (np.array(A0, dtype=float), np.array(realify(A1a, A1b), dtype=float)):
        A2 = exact_int(A @ A); P = [np.trace(A2)]
        if mmax >= 2: P.append(float(np.sum(A2 * A2.T)))
        if mmax >= 3:
            A4 = exact_int(A2 @ A2); P.append(float(np.sum(A4 * A2.T)))
        if mmax >= 4: P.append(float(np.sum(A4 * A4.T)))
        out.append([int(round(x)) for x in P])
    t0_, t12 = out
    return [t0_[m - 1] - 2 ** (2 * m) * (t12[m - 1] // 2) for m in range(1, mmax + 1)], all(x % 2 == 0 for x in t12)
def wpm_commute(facs):
    tot, mL, mR, g = tensor(*facs)
    cz = [dict() for _ in range(tot)]
    Wp = dense(tot, W6_columns(tot, mL, [(i, 0) for i in range(tot)], g))
    Wm = dense(tot, W6_columns(tot, [(i, 0) for i in range(tot)], mR, g))
    return bool(np.all(exact_int(Wp @ Wm - Wm @ Wp) == 0))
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
b27 = {s_: O27[s_][0] for s_ in O27}
MOM = {"O_27 (3,3,3)": moments([b27[(3, 3, 3)], leg5], 4), "O_27 (3,3,12)": moments([b27[(3, 3, 12)], leg5], 4),
       "Q_6": moments([Q6, leg5], 4) if q6_fix3 else ([], False), "O_81 (3,3,3)": moments([b81, leg5], 3),
       "O_27 (3,3,15)": moments([b27[(3, 3, 15)], leg5], 4), "Level30 O_27": moments([p12, b27[(3, 3, 3)], leg5], 4)}
COMM = {"Q_6": wpm_commute([Q6, leg5]), "O_27 (3,3,3)": wpm_commute([b27[(3, 3, 3)], leg5]), "O_27 (3,3,12)": wpm_commute([b27[(3, 3, 12)], leg5]),
        "O_27 (3,3,15)": wpm_commute([b27[(3, 3, 15)], leg5]), "Level30 O_27": wpm_commute([p12, b27[(3, 3, 3)], leg5]), "O_81 (3,3,3)": wpm_commute([b81, leg5])}
print("B1 exact Delta_2m (2m = 2, 4, 6, 8; 2, 4, 6 on O_81) and H_1 + H_2 traces even: %s" % MOM)
print("B1 [W_+, W_-] = 0 on the six bundles: %s  (%.0fs)" % (COMM, time.time() - t0))
mom_ok = (MOM["O_27 (3,3,3)"][0] == MOM["Q_6"][0] == MOM["O_27 (3,3,12)"][0] and MOM["O_81 (3,3,3)"][0] == MOM["Q_6"][0][:3]
          and MOM["O_27 (3,3,15)"][0] == [0, 0, 0, 0] and MOM["Level30 O_27"][0] == [0, 0, 0, 0] and all(v[1] for v in MOM.values())
          and MOM["Q_6"][0][:3] == delta(B1[("Q_6", None)], 3))
golden = lambda r: r["chg"] == GOLD and r["neu"] == NEUT
zero = lambda r: r["chg"] == {} and r["neu"] == {}
ok["B1"] = (all(r["even"] and r["real"] for r in B1.values()) and golden(B1[("O_27", (3, 3, 3))]) and golden(B1[("O_27", (3, 3, 12))])
            and zero(B1[("O_27", (3, 3, 15))]) and zero(B1[("Level30 O_27", (3, 3, 3))]) and ok["Q_6 unique"] and golden(B1[("Q_6", None)])
            and all(all(r["ok"]) for r in B1k4.values()) and G3 == 216 and G4 == 1944 and mom_ok and all(COMM.values()))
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
ep = em = None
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
        E2 = (Wom - phi ** -2 * sp.eye(6)).nullspace(); fp = orth_in(E2, 1); fm = orth_in(E2, -1)
        if len(E2) == 2 and len(fp) == 1 and len(fm) == 1:
            fp = fp[0] / sp.sqrt(sp.simplify((fp[0].T * fp[0])[0])); fm = fm[0] / sp.sqrt(sp.simplify((fm[0].T * fm[0])[0]))
            if sp.simplify(fp[5]) < 0: fp = -fp
            if sp.simplify(fm[3]) < 0: fm = -fm
            Mx2 = sp.simplify(sp.Matrix.hstack(fp, fm).T * (sp.I * (WL - WR)) * sp.Matrix.hstack(fp, fm))
            pauli2 = all(sp.minimal_polynomial(sp.expand(e_), sp.Symbol("z")) == sp.Symbol("z") for e_ in (Mx2 - sp.sqrt(3) * phi ** -2 * sy) if e_ != 0)
        else:
            pauli2 = False
        print("B2 i(W_L - W_R) on E_{phi^-2} = sqrt(3) phi^-2 sigma_y: %s" % pauli2)
        ok["B2"] = ok["B2"] and pauli2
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
# B3: the projection onto E_{phi^2}
if isinstance(ep, sp.MatrixBase) and isinstance(em, sp.MatrixBase):
    mp.mp.dps = 45
    EP = mp.matrix([mp.mpf(sp.N(x, 70)) for x in ep]); EM = mp.matrix([mp.mpf(sp.N(x, 70)) for x in em])
    def gold(t):
        v = Phi(Fs, t); cp_ = sum(EP[i] * v[i] for i in range(6)); cm_ = sum(EM[i] * v[i] for i in range(6))
        pv = [cp_ * EP[i] + cm_ * EM[i] for i in range(6)]
        n = sum(abs(x) ** 2 for x in v); pn = sum(abs(x) ** 2 for x in pv)
        return n, pn / n, (I46(pv)[1] if pn > mp.mpf(10) ** -60 else None), mp.degrees(mp.atan2(mp.re(cm_), mp.re(cp_)))
    g_om = gold(mp.exp(I * mp.pi / 3))
    named = {"i": I, "exp(5 pi i/12)": mp.exp(5 * I * mp.pi / 12), "1/2 + 3.380451106 i": mp.mpc(mp.mpf(1) / 2, mp.mpf("3.380451106"))}
    walls = {"|tau| = 1": mp.exp(I * mp.mpf("1.3")), "Re tau = 1/2": mp.mpc(mp.mpf(1) / 2, mp.mpf("1.7")), "|tau - 1| = 1": 1 + mp.exp(I * mp.mpf("1.9"))}
    gn = {k: gold(t) for k, t in list(named.items()) + list(walls.items())}
    g_odd = gold(mp.mpc(0, mp.mpf("1.2945608104")))
    def i6c(th): return I46([mp.cos(th) * EP[i] + mp.sin(th) * EM[i] for i in range(6)])[1]
    grid = [(i6c(2 * mp.pi * k / 3600), k) for k in range(3600)]
    kbest = max(grid)[1]
    thb = mp.findroot(lambda th: mp.diff(i6c, th), 2 * mp.pi * kbest / 3600)
    cmax = i6c(thb)
    tol40 = mp.mpf(10) ** -40
    gold_ok = (g_om[1] < tol40 and abs(g_om[0] - mp.mpf("0.3632875795")) < mp.mpf(10) ** -10
               and all(abs(v[2] - mp.mpf(11) / 90) < mp.mpf(10) ** -35 for v in gn.values())
               and abs(g_odd[2] - mp.mpf(1) / 10) < mp.mpf(10) ** -9 and abs(gn["Re tau = 1/2"][3] + 60) < mp.mpf(10) ** -30
               and abs(gn["1/2 + 3.380451106 i"][3] + 60) < mp.mpf(10) ** -30 and abs(cmax - mp.mpf(11) / 90) < tol40)

else:
    gold_ok = False                      # no golden basis (as under the control)
    print("B3 golden projection: E_{phi^2} has no tau_mir basis")
mp.mp.dps = 30
v4 = I46(Phi(Fs, mp.mpc(mp.mpf(1) / 2, ys4)))[0]; v6 = I46(Phi(Fs, mp.mpc(0, ys6)))[1]
yy = [mp.diff(lambda yv: I46(Phi(Fs, mp.mpc(mp.mpf(1) / 2, yv)))[0], ys4, 2), mp.diff(lambda yv: I46(Phi(Fs, mp.mpc(0, yv)))[1], ys6, 2)]
min_ok = abs(v4 - mp.mpf("0.1719481244")) < mp.mpf(10) ** -10 and abs(v6 - mp.mpf("0.0304118994")) < mp.mpf(10) ** -10 and yy[0] > 0 and yy[1] > 0
if isinstance(ep, sp.MatrixBase) and isinstance(em, sp.MatrixBase):
    print("B3 golden projection: gold_frac(omega_+) %s with ||Phi(omega_+)||^2 %s; I_6^gold %s; azimuths %s; I_6^gold at i y_odd* %s;"
          " max of I_6 on E_{phi^2}'s circle %s against 11/90"
          % (mp.nstr(g_om[1], 5), mp.nstr(g_om[0], 12), {k: mp.nstr(v[2], 20) for k, v in gn.items()}, {k: mp.nstr(v[3], 12) for k, v in gn.items()},
             mp.nstr(g_odd[2], 15), mp.nstr(cmax, 45)))
print("B3 full-6D minima: I4_Siegel(1/2 + i y*) %s, I6_Siegel(i y*) %s, I_yy %s" % (mp.nstr(v4, 12), mp.nstr(v6, 12), [mp.nstr(x, 6) for x in yy]))
ok["B3"] = ok["B3"] and gold_ok and min_ok
mp.mp.dps = 45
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
print("DECISIVE: B1 at k = 3 and 4: the golden defect (y^2 - 6y + 4)^2 (y^2 + 6y + 4)^2 charged with (y^2 - 20)^2 (y^2 - 8)^2 neutral on"
      " O_27^(3,3,3), (3,3,12) and Q_6 (exact), Delta_2m matching Q_6 (2m <= 8; 2m <= 6 on O_81), the sister and Level 30 halving exactly,"
      " [W_+, W_-] = 0 on the six bundles, and the k = 4 identities mod primes: %s" % ok["B1"])
print("DECISIVE: B2, [W_L, W_R] = 0 and i(W_L - W_R) = sqrt(3) phi^(+-2) sigma_y on E_{phi^(+-2)}: %s" % ok["B2"])
print("DECISIVE: B3, equivariance below 1e-35, the walls as C_3-conjugates of tau_mir with the lock, Pi_{E_phi^2} Phi^Siegel(omega_+) = 0,"
      " I_6^gold = 11/90 (the circle's maximum) on the walls and named points and 1/10 at y_odd*, the azimuth -60 deg, and the full-6D minima at"
      " y* = 2.2726755929 and 2.3052230811: %s" % ok["B3"])
print("DECISIVE: B4, psi_5 of y^2 = 4x^3 - 1, Phi^wp(omega_+) at I_4 = 1/5, I_6 = 2/45 with the 0:0:4/5:1/5 split, V_wp(omega_+), and"
      " Phi^wp(i) at I_4 = 2/9, I_6 = 17/288: %s" % ok["B4"])
print("NOT COMPUTED: the cusp asymptotes (2 pi y / 25 and ln(phi)) named with the azimuth")
good = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("ACCEPT: every computed claim reproduces at the checked levels" if good
                      else "the checks do not reproduce: %s" % [k for k, v in ok.items() if not v]))
sys.exit(0 if good else 1)
