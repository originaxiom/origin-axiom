#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0195 (refiles Q0187): an own recomputation (this seat's Q0187 code, extended for the refile's P^1(F_2) ground) from the claim card's definitions, sharing nothing
with the producer's code.
  B1 Leg(5) and the diagonal bundles B x Leg(5) (Q_6, O_27, O_81, O_27^(3,3,12), O_27^(3,3,15), P^1(F_2) x O_27): W_6 on
     H_0 and H_1, P_neu and P_{2,chg} exactly (H_1 by GF(p) charpolys, p == 1 mod 3, joined by CRT), their unpaired parts;
  B2 [W_L, W_R], E_{phi^2}, the tau_mir basis and i(W_L - W_R) on it (sympy, exact);
  B3 the Siegel and Weierstrass maps at 45 digits: equivariance, the stationary points and Hessian signs, the E_{phi^2}
     component on Re tau = 1/2;
  B4 psi_5 (sympy division polynomials), I_4 and I_6 of Phi^wp at omega_+ and i, its norm split, V_wp(omega_+).
    python3 relays/claims/banking/q0195_own.py             the decisive run
    python3 relays/claims/banking/q0195_own.py --control   the failing control: the Legendre signs dropped from Leg(5)
Exit 0 when the run computed (its findings are in the decisive lines); with --control, 1 when the card's outcome is lost."""
import sys
ARGS = sys.argv[1:]
if ARGS not in ([], ["--control"]):
    print("usage: no argument, or --control"); sys.exit(2)
CONTROL = ARGS == ["--control"]
ok = True


def show(label, got, good):
    global ok
    print("DECISIVE: %s %s" % (label, got), flush=True)
    if not good:
        ok = False


import sys, time
import scipy.sparse as sps
from collections import deque
import numpy as np
from flint import fmpz_mat, fmpz_poly, nmod_mat, fmpz
# ---- Leg(5) ----
LINES = [(1, 0), (0, 1), (1, 1), (1, 2), (1, 3), (1, 4)]
def line_of(v):
    a, b = v[0] % 5, v[1] % 5
    for j, (x, y) in enumerate(LINES):
        for s in range(1, 5):
            if (s * x - a) % 5 == 0 and (s * y - b) % 5 == 0:
                return j, s
    raise ValueError
LEGS = {1: 1, 4: 1, 2: -1, 3: -1}
def leg(M):
    out = np.zeros((6, 6), dtype=np.int64)
    for i, l in enumerate(LINES):
        v = (M[0][0] * l[0] + M[0][1] * l[1], M[1][0] * l[0] + M[1][1] * l[1])
        j, s = line_of(v)
        out[j, i] = 1 if CONTROL else LEGS[s]
    return out
LINES2 = [(1, 0), (0, 1), (1, 1)]
def p1f2(M):
    perm = []
    for l in LINES2:
        v = ((M[0][0] * l[0] + M[0][1] * l[1]) % 2, (M[1][0] * l[0] + M[1][1] * l[1]) % 2)
        perm.append(LINES2.index(v))
    return perm
def mm(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
Lm = [[1, 1], [0, 1]]; Rm = [[1, 0], [1, 1]]
C0 = mm([[1, 0], [-1, 1]], Lm)                                    # R^-1 L
negC0 = [[-C0[i][j] for j in range(2)] for i in range(2)]
# ---- the orbit spaces ----
def orbit(n, start):
    L = lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % n); R = lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % n)
    Li = lambda v: (v[0], (v[0] * v[1] - v[2]) % n, v[1]); Ri = lambda v: ((v[0] * v[1] - v[2]) % n, v[1], v[0])
    C = lambda v: (v[1], v[2], v[0]); sg = lambda v: (v[1], v[0], (v[0] * v[1] - v[2]) % n)
    seen = {start}; dq = deque([start])
    while dq:
        v = dq.popleft()
        for f in (L, R, Li, Ri):
            u = f(v)
            if u not in seen:
                seen.add(u); dq.append(u)
    pts = sorted(seen); ix = {v: i for i, v in enumerate(pts)}
    P = {nm: [ix[f(v)] for v in pts] for nm, f in (("L", L), ("R", R), ("C", C), ("s", sg))}
    return pts, P
def blocks_q6(pts, P):
    n = len(pts); om = pts.index((3, 3, 3)); systems = set()
    for b in range(n):
        if b == om:
            continue
        par = list(range(n))
        def find(x):
            while par[x] != x:
                par[x] = par[par[x]]; x = par[x]
            return x
        q = deque([(om, b)])
        while q:
            x, y = q.popleft()
            rx, ry = find(x), find(y)
            if rx == ry:
                continue
            par[rx] = ry
            for g in ("L", "R", "C", "s"):
                q.append((P[g][x], P[g][y]))
        roots = [find(x) for x in range(n)]
        if len(set(roots)) == 6:
            lab = {r: k for k, r in enumerate(sorted(set(roots), key=lambda r: min(i for i in range(n) if roots[i] == r)))}
            systems.add(tuple(lab[r] for r in roots))
    out = []
    for cl in systems:
        QP = {g: [cl[P[g][min(i for i in range(n) if cl[i] == c)]] for c in range(6)] for g in P}
        if sum(1 for c in range(6) if QP["C"][c] == c) == 3:
            out.append((QP, cl))
    return out
# ---- bundles: a signed monomial action; g = (C_tr, negC0) ----
def bundle_ops(Pspace, extra2=False):
    n = len(Pspace["L"])
    def op(perm, M):
        Lg = leg(M); rows, cols, vals = [], [], []
        q2 = p1f2(M) if extra2 else [0]
        m2 = 3 if extra2 else 1
        for u in range(n):
            for a in range(m2):
                for i in range(6):
                    j = int(np.nonzero(Lg[:, i])[0][0])
                    rows.append((perm[u] * m2 + q2[a]) * 6 + j); cols.append((u * m2 + a) * 6 + i); vals.append(int(Lg[j, i]))
        N = n * m2 * 6
        return sps.csr_matrix((vals, (rows, cols)), shape=(N, N), dtype=np.int64)
    g = op(Pspace["C"], negC0); gi = g.T.tocsr()
    Lo, Ro = op(Pspace["L"], Lm), op(Pspace["R"], Rm)
    Wp = Lo + g @ Lo @ gi + g @ g @ Lo @ gi @ gi
    Wm = Ro + g @ Ro @ gi + g @ g @ Ro @ gi @ gi
    BUNDLE_COMM.append(int(abs(Wp @ Wm - Wm @ Wp).max()) if (Wp @ Wm - Wm @ Wp).nnz else 0)
    return g.tocsc(), (Wp + Wm).tocsc()
BUNDLE_COMM = []
PRIMES = []
def prime(i):
    p = PRIMES[-1] if PRIMES else (1 << 62)
    while len(PRIMES) <= i:
        p -= 1
        while not (p % 3 == 1 and fmpz(p).is_prime()):
            p -= 1
        PRIMES.append(p)
    return PRIMES[i]
def cube_root(p):
    a = 2
    while True:
        w = pow(a, (p - 1) // 3, p)
        if w != 1:
            return w
        a += 1
def sectors(g, W):
    N = g.shape[0]
    gc = g.tocsc(); img = gc.indices[gc.indptr[:-1]]; sgn = gc.data[gc.indptr[:-1]]
    seen = np.zeros(N, dtype=bool); orbs = []
    for x in range(N):
        if not seen[x]:
            o = [(x, 1)]; seen[x] = True; y, s = img[x], sgn[x]
            while y != x:
                o.append((int(y), int(s))); seen[y] = True; s = s * sgn[y]; y = img[y]
            assert s == 1                                         # g^3 = 1 around each orbit
            orbs.append(o)
    d0 = len(orbs); three = [o for o in orbs if len(o) == 3]; d1 = len(three)
    pos = {}
    for k, o in enumerate(orbs):
        for t, (x, s) in enumerate(o):
            pos[x] = (k, t, s)
    # neutral: v_o = sum_t g^t e_x (signs s); coefficient of v_o' read at its base point
    Wn = np.zeros((d0, d0), dtype=np.int64)
    for k, o in enumerate(orbs):
        wv = np.zeros(N, dtype=np.int64)
        for x, s in o:
            col = W[:, x]
            wv[col.indices] += s * col.data
        for k2, o2 in enumerate(orbs):
            Wn[k2, k] = wv[o2[0][0]]
    pn = fmpz_mat(Wn.tolist()).charpoly()
    S = fmpz_poly([1])
    if d1:
        pos3 = {}
        for k, o in enumerate(three):
            for t, (x, s) in enumerate(o):
                pos3[x] = (k, t, s)
        bound = fmpz(2) * fmpz(7) ** d1; mods = fmpz(1); res = None; i = 0
        nz = [(W.indices[W.indptr[x]:W.indptr[x + 1]], W.data[W.indptr[x]:W.indptr[x + 1]]) for x in range(N)]
        while mods <= bound:
            p = prime(i); i += 1; wq = cube_root(p)
            A = [[0] * d1 for _ in range(d1)]
            for k, o in enumerate(three):                         # v_o = sum_t w^-t g^t e_x
                vec = {}
                for t, (x, s) in enumerate(o):
                    cf = (pow(wq, (-t) % 3, p) * (s % p)) % p
                    for u, wv_ in zip(*nz[x]):
                        vec[int(u)] = (vec.get(int(u), 0) + cf * int(wv_)) % p
                for k2, o2 in enumerate(three):
                    A[k2][k] = vec.get(o2[0][0], 0)
            cp = [int(t) for t in nmod_mat(A, p).charpoly().coeffs()]
            if res is None:
                res = [fmpz(t) for t in cp]
            else:
                inv = pow(int(mods % p), -1, p)
                res = [r + mods * (((fmpz(t) - r) * inv) % p) for r, t in zip(res, cp)]
            mods *= p
        S = fmpz_poly([int(r) if 2 * r < mods else int(r - mods) for r in res])
    P2 = fmpz_poly([int(c) * 2 ** k_ for k_, c in enumerate(S.coeffs())]) if d1 else fmpz_poly([1])
    # P2(y) = 2^d1 S(y / 2): coefficient of y^k is S_k 2^(d1 - k)
    if d1:
        cs = S.coeffs()
        P2 = fmpz_poly([int(c) * 2 ** (d1 - k_) for k_, c in enumerate(cs)])
    gg = pn.gcd(P2)
    return dict(d0=d0, d1=d1, pn=pn, P2=P2, charged=P2 // gg, neutral=pn // gg)
def fmt(f):
    return str(f.factor())

import sympy as sp, mpmath as mp
# ---------------- B1 ----------------
CH = ((sp.Symbol("y") ** 2 - 6 * sp.Symbol("y") + 4) ** 2 * (sp.Symbol("y") ** 2 + 6 * sp.Symbol("y") + 4) ** 2)
want_ch = fmpz_poly([16, 0, -64, 0, 36, 0, -64 + 0, 0, 1]) if False else None
def as_fp(expr):
    yv = sp.Symbol("y")
    return fmpz_poly([int(c) for c in reversed(sp.Poly(sp.expand(expr), yv).all_coeffs())])
yv = sp.Symbol("y")
CHG = as_fp((yv ** 2 - 6 * yv + 4) ** 2 * (yv ** 2 + 6 * yv + 4) ** 2)
NEU = as_fp((yv ** 2 - 20) ** 2 * (yv ** 2 - 8) ** 2)
ONE = fmpz_poly([1])
pts27, P27 = orbit(27, (3, 3, 3))
q6 = blocks_q6(pts27, P27)
spaces = [("Q_6", q6[0][0] if q6 else None, False), ("O_27", P27, False), ("O_81", orbit(81, (3, 3, 3))[1], False),
          ("O_27(3,3,12)", orbit(27, (3, 3, 12))[1], False), ("O_27(3,3,15)", orbit(27, (3, 3, 15))[1], False),
          ("P1(F_2) x O_27", P27, True)]
out1 = {}; PS = {}
for name, P, ex in spaces:
    try:
        g, W = bundle_ops(P, ex); r = sectors(g, W)
        out1[name] = (r["charged"], r["neutral"]); PS[name] = (r["pn"], r["P2"])
    except Exception as e:
        out1[name] = (None, None); PS[name] = None
        BUNDLE_COMM.append(None)
def lab(f):
    return "None" if f is None else ("1" if f == ONE else ("golden" if f == CHG else ("leftover" if f == NEU else str(f))))
show("B1: Q_6 systems; per bundle (charged unpaired, neutral leftover), 'golden' = (y^2 - 6y + 4)^2 (y^2 + 6y + 4)^2, "
     "'leftover' = (y^2 - 20)^2 (y^2 - 8)^2", (len(q6), {k: (lab(a), lab(b)) for k, (a, b) in out1.items()}),
     len(q6) == 1 and all(out1[k] == (CHG, NEU) for k in ("Q_6", "O_27", "O_81", "O_27(3,3,12)"))
     and all(out1[k] == (ONE, ONE) for k in ("O_27(3,3,15)", "P1(F_2) x O_27")))
# trace-moment defects Delta_{2m} = p_{2m}(P_neu) - p_{2m}(P_{2,chg}) (Newton sums of the exact sector polynomials)
def psums(f, K):
    c = [int(t) for t in reversed(f.coeffs())]                    # monic: c[0] = 1
    assert c[0] == 1
    p = [0] * (K + 1)
    for k in range(1, K + 1):
        ck = c[k] if k < len(c) else 0
        p[k] = -(k * ck + sum((c[i] if i < len(c) else 0) * p[k - i] for i in range(1, k)))
    return p
def deltas(name, K):
    if PS.get(name) is None:
        return None
    a, b = psums(PS[name][0], K), psums(PS[name][1], K)
    return [a[k] - b[k] for k in range(2, K + 1, 2)]
dq6 = deltas("Q_6", 8)
dl = {nm: deltas(nm, K) for nm, K in (("O_27", 8), ("O_27(3,3,12)", 8), ("O_81", 6))}
dl_ok = dq6 is not None and dl["O_27"] == dq6 and dl["O_27(3,3,12)"] == dq6 and dl["O_81"] == dq6[:3]
show("B1: Delta_{2m} on Q_6 x Leg(5) (2m = 2..8), and whether O_27, O_27(3,3,12) (2m = 2..8) and O_81 (2m = 2..6) match it; "
     "max |[W_+, W_-]| entry on the six bundles", (dq6, {k: (v == (dq6 if k != "O_81" else dq6[:3])) for k, v in dl.items()},
     BUNDLE_COMM), dl_ok and BUNDLE_COMM == [0] * 6)
# the character defect and the card's fixed-point equality, over G_k = <C_tr, sigma_tr>
def group_chars(n, P, clmap):
    C, sg = tuple(P["C"]), tuple(P["s"]); idp = tuple(range(n))
    seen = {idp: 0}; dq = deque([idp]); bad = 0
    while dq:
        g = dq.popleft()
        for h, e in ((C, 2), (sg, 3)):
            u = tuple(h[g[i]] for i in range(n)); r = (seen[g] + e) % 6
            if u in seen:
                bad += seen[u] != r
            else:
                seen[u] = r; dq.append(u)
    rows = []
    for g, r in seen.items():
        fo = sum(1 for i in range(n) if g[i] == i)
        img = {}
        for i in range(n):
            img.setdefault(clmap[i], set()).add(clmap[g[i]])
        assert all(len(v) == 1 for v in img.values())
        fq = sum(1 for c, v in img.items() if v == {c})
        rows.append((r, fo, fq))
    return len(seen), bad, rows
cl27 = q6[0][1] if q6 else None
ix27 = {v: i for i, v in enumerate(pts27)}
pts81, P81 = orbit(81, (3, 3, 3))
cd = {}
for k_, (pts, P) in ((3, (pts27, P27)), (4, (pts81, P81))):
    clmap = [cl27[ix27[tuple(t % 27 for t in v)]] for v in pts]
    order, bad, rows = group_chars(len(pts), P, clmap)
    defect = sum(1 for r, fo, fq in rows if r != 0 and fo != fq)
    eq = sum(1 for r, fo, fq in rows if fo == fq)
    cd[k_] = (order, bad, defect, eq)
show("B1: per level k = 3, 4: |G_k|, rho inconsistencies, elements with chi_Vnew(g) (1 - rho(g)) != 0 (chi = |Fix_O| - |Fix_Q6|), "
     "elements with |Fix_O(g)| = |Fix_Q6(g)| (the card's ground for P^1(F_2) x O_81, stated over all of G_4)", cd,
     cd[3][:3] == (216, 0, 0) and cd[4][:3] == (1944, 0, 0) and cd[4][3] == 1944)
# the refile's ground: G_4 on O_81 x P^1(F_2), C_tr paired with negC_0 mod 2, sigma_tr with each candidate S in GL(2, F_2)
GL2 = [[[a_, b_], [c_, d_]] for a_ in (0, 1) for b_ in (0, 1) for c_ in (0, 1) for d_ in (0, 1) if (a_ * d_ - b_ * c_) % 2]
clmap81 = [cl27[ix27[tuple(t % 27 for t in v)]] for v in pts81]
def product_check(Sm):
    n = len(pts81); Cp, sp_ = tuple(P81["C"]), tuple(P81["s"])
    Cq, Sq = tuple(p1f2(negC0)), tuple(p1f2(Sm))
    start = (tuple(range(n)), (0, 1, 2)); seen = {start: 0}; dq = deque([start])
    while dq:
        go, gq = dq.popleft()
        for (ho, hq), e in (((Cp, Cq), 2), ((sp_, Sq), 3)):
            u = (tuple(ho[go[i]] for i in range(n)), tuple(hq[gq[i]] for i in range(3)))
            if u not in seen:
                seen[u] = (seen[(go, gq)] + e) % 6; dq.append(u)
    if len(seen) != 1944:
        return (len(seen), None, None)
    bad_q6 = bad_o = 0
    for (go, gq), r in seen.items():
        fp = sum(1 for i in range(3) if gq[i] == i)
        img = {}
        for i in range(n):
            img.setdefault(clmap81[i], set()).add(clmap81[go[i]])
        fq = sum(1 for c, v in img.items() if v == {c})
        fo = sum(1 for i in range(n) if go[i] == i)
        if r != 0 and fp * fq != 0:
            bad_q6 += 1
        if r != 0 and fp * fo != 0:
            bad_o += 1
    return (len(seen), bad_q6, bad_o)
pc = {str(Sm): product_check(Sm) for Sm in GL2}
acts = {k: v for k, v in pc.items() if v[0] == 1944}
show("B1 (refile): for each S in GL(2, F_2) paired with sigma_tr (C_tr with negC_0 mod 2): the order of the group on "
     "O_81 x P^1(F_2) (1944 when it is an action of G_4), and the elements with rho(g) != 1 where chi_{P^1(F_2) x Q_6}(g) != 0 "
     "and where |Fix_{P^1(F_2) x O_81}(g)| != 0", pc,
     len(acts) > 0 and all(v[1] == 0 and v[2] == 0 for v in acts.values()))
# ---------------- B2 ----------------
b2 = (False,) * 6; BASIS = {}
try:
    Com = mm(Lm, [[1, 0], [-1, 1]])
    legS = lambda M: sp.Matrix(leg(M).tolist())
    Cl, Ll, Rl = legS(Com), legS(Lm), legS(Rm)
    WLs = sum((Cl ** j * Ll * Cl.inv() ** j for j in range(3)), sp.zeros(6, 6))
    WRs = sum((Cl ** j * Rl * Cl.inv() ** j for j in range(3)), sp.zeros(6, 6))
    phi = (1 + sp.sqrt(5)) / 2
    TM = legS([[0, 1], [1, 0]])
    def plane(lam):
        E = (WLs + WRs - lam * sp.eye(6)).nullspace()
        Emat = sp.Matrix.hstack(*E)
        TE = Emat.pinv() * TM * Emat
        basis = {}
        for val, mult, vecs in TE.eigenvects():
            v = Emat * vecs[0]; v = v / sp.sqrt(sp.simplify((v.T * v)[0])); basis[int(sp.simplify(val))] = sp.simplify(v)
        ep, em_ = basis[1], basis[-1]
        if sp.simplify(ep[5]) < 0: ep = -ep
        if sp.simplify(em_[3]) < 0: em_ = -em_
        Bm = sp.Matrix.hstack(ep, em_)
        K = sp.simplify(Bm.T * (sp.I * (WLs - WRs)) * Bm)
        return len(E), sp.simplify(em_[3] - em_[4]) == 0, K, Bm
    nE, e45, K, Bg = plane(phi ** 2)
    nE2, e45b, K2, Bs = plane(phi ** -2)
    sy = sp.Matrix([[0, -sp.I], [sp.I, 0]])
    k2 = "+" if sp.simplify(K2 - sp.sqrt(3) * phi ** -2 * sy).is_zero_matrix else (
         "-" if sp.simplify(K2 + sp.sqrt(3) * phi ** -2 * sy).is_zero_matrix else "neither")
    BASIS = {"gold": Bg, "small": Bs}
    b2 = ((WLs * WRs - WRs * WLs).is_zero_matrix, nE == 2, e45,
          sp.simplify(K - sp.sqrt(3) * phi ** 2 * sy).is_zero_matrix, (nE2, e45b), k2)
except Exception as ex:
    print("B2 failed:", ex)
show("B2: [W_L, W_R] = 0; dim E_{phi^2} = 2; e_{-,4} = e_{-,5}; i(W_L - W_R) on (e_+, e_-) = sqrt3 phi^2 sigma_y; "
     "E_{phi^-2} (dim, e_{-,4} = e_{-,5}); i(W_L - W_R) on E_{phi^-2}'s basis = (+ or -) sqrt3 phi^-2 sigma_y", b2,
     all(b2[:4]) and b2[4] == (2, True) and b2[5] == "+")

mp.mp.dps = 45
NT = 60
def B2(u):
    return u * u - u + mp.mpf(1) / 6
def lng(a, b, tau):
    y = mp.im(tau); q = mp.exp(2j * mp.pi * tau); qz = mp.exp(2j * mp.pi * (a * tau + b))
    s = -mp.pi * y * B2(a - mp.floor(a)) + mp.log(abs(1 - qz))
    for n in range(1, NT):
        s += mp.log(abs(1 - q ** n * qz)) + mp.log(abs(1 - q ** n / qz))
    return s
def Fsieg(a, b, tau):
    return -lng(a, b, tau)
def E2(tau):
    q = mp.exp(2j * mp.pi * tau)
    return 1 - 24 * sum(mp.mpf(sum(d for d in range(1, n + 1) if n % d == 0)) * q ** n for n in range(1, NT))
def Fwp(a, b, tau):
    q = mp.exp(2j * mp.pi * tau); w = mp.exp(2j * mp.pi * (a * tau + b))
    s = w / (1 - w) ** 2
    for n in range(1, NT):
        s += q ** n * w / (1 - q ** n * w) ** 2 + q ** n / w / (1 - q ** n / w) ** 2
    return -(mp.pi ** 2 / 3) * E2(tau) - 4 * mp.pi ** 2 * s
def vec(F, tau):
    out = []
    for l in LINES:
        a1, b1 = mp.mpf(l[0]) / 5, mp.mpf(l[1]) / 5
        out.append((F(a1, b1, tau) - F(2 * a1, 2 * b1, tau)) / mp.sqrt(2))
    return out
LS = leg([[0, -1], [1, 0]])
def Phi(F, tau):
    v = vec(F, tau)
    return [sum(int(LS[i, j]) * v[j] for j in range(6)) for i in range(6)]
def I46(P):
    w = [abs(z) ** 2 for z in P]; S = sum(w)
    if S == 0:                                                    # a zero vector has no shape (the control can make one)
        return mp.nan, mp.nan, []
    p = [t / S for t in w]
    return sum(t ** 2 for t in p), sum(t ** 3 for t in p), sorted(p)

tau0 = mp.mpc("0.31", "1.27")
def eqv(F, wt):
    out = []
    for M in ([[0, -1], [1, 0]], [[1, 1], [0, 1]]):
        g_ = (M[0][0] * tau0 + M[0][1]) / (M[1][0] * tau0 + M[1][1])
        lhs = Phi(F, g_); R_ = leg(M); rhs0 = Phi(F, tau0)
        fac = (M[1][0] * tau0 + M[1][1]) ** wt
        rhs = [fac * sum(int(R_[i, j]) * rhs0[j] for j in range(6)) for i in range(6)]
        out.append(max(abs(a - b) for a, b in zip(lhs, rhs)))
    return max(out)
eq_s, eq_w = eqv(Fsieg, 0), eqv(Fwp, 2)
NT = 25
def Ival(k, xx, yy):
    a4, a6, _ = I46(Phi(Fsieg, mp.mpc(xx, yy)))
    return a4 if k == 4 else a6
h = mp.mpf(10) ** -12
dy = lambda k, xx, yy: (Ival(k, xx, yy + h) - Ival(k, xx, yy - h)) / (2 * h)
def dxx(k, xx, yy):
    hh = mp.mpf(10) ** -8
    return (Ival(k, xx + hh, yy) - 2 * Ival(k, xx, yy) + Ival(k, xx - hh, yy)) / hh ** 2
try:
    y4 = mp.findroot(lambda t: dy(4, mp.mpf(1) / 2, t), mp.mpf("2.27"))
    y6 = mp.findroot(lambda t: dy(6, mp.mpf(0), t), mp.mpf("2.30"))
    sg = (dxx(4, mp.mpf(1) / 2, y4) > 0, dxx(4, 0, y4) < 0, dxx(6, 0, y6) > 0, dxx(6, mp.mpf(1) / 2, y6) < 0)
except Exception:
    y4 = y6 = mp.mpf(0); sg = (False,) * 4
yyd = lambda k, xx, yy: (Ival(k, xx, yy + mp.mpf(10) ** -8) - 2 * Ival(k, xx, yy) + Ival(k, xx, yy - mp.mpf(10) ** -8)) / mp.mpf(10) ** -16
try:
    sg2 = (yyd(4, mp.mpf(1) / 2, y4) > 0, yyd(6, 0, y6) > 0)
    v4, v6 = Ival(4, mp.mpf(1) / 2, y4), Ival(6, 0, y6)
except Exception:
    sg2 = (False, False); v4 = v6 = mp.mpf(0)
show("B3: equivariance errors below 1e-35 (Siegel, weight 0; Weierstrass, weight 2); I4 on Re = 1/2 stationary at y*, "
     "I6 on Re = 0 at y* (12 places); Hessian signs I4_xx(1/2) > 0, I4_xx(0) < 0, I6_xx(0) > 0, I6_xx(1/2) < 0; I4_yy(1/2) > 0, "
     "I6_yy(0) > 0 (strict 2D minima); I4_Siegel(1/2 + i y*) and I6_Siegel(i y*) (12 places)",
     (eq_s < mp.mpf(10) ** -35, eq_w < mp.mpf(10) ** -35, mp.nstr(y4, 13), mp.nstr(y6, 13), sg, sg2, mp.nstr(v4, 12), mp.nstr(v6, 12)),
     eq_s < mp.mpf(10) ** -35 and eq_w < mp.mpf(10) ** -35 and mp.nstr(y4, 11) == "2.2726755929"
     and mp.nstr(y6, 11) == "2.3052230811" and all(sg) and all(sg2) and mp.nstr(v4, 10) == "0.1719481244"
     and mp.nstr(v6, 9) == "0.0304118994")
# ---- the mirror lock on the E_{phi^2} projection ----
NT = 60
def inv2(M):
    d = M[0][0] * M[1][1] - M[0][1] * M[1][0]
    return [[M[1][1] * d, -M[0][1] * d], [-M[1][0] * d, M[0][0] * d]]
C3 = [[0, -1], [1, -1]]; TAU = [[0, 1], [1, 0]]
conj = [TAU, mm(mm(C3, TAU), inv2(C3)), mm(mm(mm(C3, C3), TAU), inv2(mm(C3, C3)))]
WALLS = {"|tau| = 1": [[0, 1], [1, 0]], "Re tau = 1/2": [[-1, 1], [0, 1]], "|tau - 1| = 1": [[1, 0], [1, -1]]}
def same(A, B):
    return A == B or A == [[-t for t in r] for r in B]
cls = {k: [j for j in range(3) if same(M, conj[j])] for k, M in WALLS.items()}
try:
    W6s = WLs + WRs
    comm = {k: (W6s * legS(M) - legS(M) * W6s).is_zero_matrix for k, M in WALLS.items()}
except Exception:
    comm = {k: False for k in WALLS}
show("B3: each wall reflection's matrix as a member of {tau_mir, C_3 tau_mir C_3^-1, C_3^2 tau_mir C_3^-2} (up to sign), "
     "and whether its Leg(5) matrix commutes with W_{6,om} (exact)", (cls, comm),
     sorted(sum(cls.values(), [])) == [0, 1, 2] and all(len(v) == 1 for v in cls.values()) and all(comm.values()))
mp.mp.dps = 60
try:
    Bgm = mp.matrix([[sp.N(BASIS["gold"][i, j], 70) for j in range(2)] for i in range(6)])
except Exception:
    Bgm = mp.zeros(6, 2)
def gold(tau):
    P = Phi(Fsieg, tau)
    c = [sum(Bgm[i, j] * P[i] for i in range(6)) for j in range(2)]
    pr = [sum(Bgm[i, j] * c[j] for j in range(2)) for i in range(6)]
    return P, c, pr
om = mp.exp(1j * mp.pi / 3)
P, c, pr = gold(om)
nrm2 = sum(abs(z) ** 2 for z in P)
gfrac = sum(abs(z) ** 2 for z in pr) / nrm2
mp.mp.dps = 45
pts = {"i": mp.mpc(0, 1), "exp(5 pi i/12)": mp.exp(5j * mp.pi / 12), "1/2 + 3.380451106 i": mp.mpc("0.5", "3.380451106")}
i6g = {}
for k, t in pts.items():
    _, _, pr_ = gold(t); i6g[k] = abs(I46(pr_)[1] - mp.mpf(11) / 90) < mp.mpf(10) ** -35
lockpts = {"|tau| = 1": [mp.exp(1j * mp.pi * a) for a in ("0.36", "0.45")],
           "Re tau = 1/2": [mp.mpc("0.5", y) for y in ("0.9", "1.5", "3.380451106")],
           "|tau - 1| = 1": [1 + mp.exp(1j * mp.pi * a) for a in ("0.62", "0.7")]}
lk, az = {}, []
for k, ts in lockpts.items():
    Lw = leg(WALLS[k]); res = []
    for t in ts:
        _, c_, pr_ = gold(t)
        img = [sum(int(Lw[i, j]) * pr_[j] for j in range(6)) for i in range(6)]
        res.append(max(abs(a - b) for a, b in zip(img, pr_)) < mp.mpf(10) ** -35 * max(1, max(abs(z) for z in pr_)))
        if k == "Re tau = 1/2":
            az.append(mp.nstr(mp.degrees(mp.atan2(mp.re(c_[1]), mp.re(c_[0]))), 8))
    lk[k] = res
yodd = None
try:
    yodd = mp.findroot(lambda y: I46(gold(mp.mpc(0, y))[2])[1] - mp.mpf(1) / 10, mp.mpf("1.2945608104"))
except Exception:
    pass
at_card = I46(gold(mp.mpc(0, mp.mpf("1.2945608104")))[2])[1]
full6 = [mp.nstr(I46(Phi(Fsieg, mp.mpc("0.5", y)))[1], 6) for y in ("0.9", "1.5", "2.5", "3.380451106")]
show("B3: at omega_+ gold_frac (60 digits) below 1e-40, ||Phi^Siegel(omega_+)||^2 (10 places); I_6^gold = 11/90 to 1e-35 at "
     "i, exp(5 pi i/12), 1/2 + 3.380451106 i; M_wall Pi Phi = Pi Phi to 1e-35 at points on each wall; azimuth on Re tau = 1/2 "
     "(degrees); I_6^gold = 1/10 on Re tau = 0 at y_odd* (12 places) and I_6^gold - 1/10 at the card's 1.2945608104; "
     "the full 6D I6_Siegel on Re tau = 1/2",
     (gfrac < mp.mpf(10) ** -40, mp.nstr(nrm2, 10), i6g, lk, az, None if yodd is None else mp.nstr(yodd, 13),
      mp.nstr(at_card - mp.mpf(1) / 10, 3), full6),
     gfrac < mp.mpf(10) ** -40 and mp.nstr(nrm2, 10) == "0.3632875795" and all(i6g.values())
     and all(all(v) for v in lk.values()) and all(a in ("-60.0", "120.0") for a in az)
     and yodd is not None and mp.nstr(yodd, 11) == "1.2945608104" and all(mp.mpf(v) < 0.1 for v in full6))
# ---------------- B4 ----------------
x_, Y_ = sp.symbols("x Y")
A_, B_ = 0, sp.Rational(-1, 4)
ps = {1: 1, 2: 2 * Y_, 3: 3 * x_ ** 4 + 12 * B_ * x_, 4: 4 * Y_ * (x_ ** 6 + 20 * B_ * x_ ** 3 - 8 * B_ ** 2)}
p5 = sp.expand(ps[4] * ps[2] ** 3 - ps[1] * ps[3] ** 3)
p5 = sp.expand(p5.subs(Y_ ** 4, (x_ ** 3 + B_) ** 2).subs(Y_ ** 2, x_ ** 3 + B_))
psi_ok = sp.simplify(p5 - (5 * x_ ** 12 - 95 * x_ ** 9 - 15 * x_ ** 6 + 25 * x_ ** 3 - 1)) == 0
Cn, Ln, Rn = leg(mm(Lm, [[1, 0], [-1, 1]])).astype(float), leg(Lm).astype(float), leg(Rm).astype(float)
Cin = np.linalg.inv(Cn)
W6n = sum(np.linalg.matrix_power(Cn, j) @ (Ln + Rn) @ np.linalg.matrix_power(Cin, j) for j in range(3))
wv, Vv = np.linalg.eigh((W6n + W6n.T) / 2)
phi2 = (3 + 5 ** .5) / 2
a4o, a6o, _ = I46(Phi(Fwp, om)); a4i, a6i, _ = I46(Phi(Fwp, mp.mpc(0, 1)))
tol = mp.mpf(10) ** -35
rat_ok = (abs(a4o - mp.mpf(1) / 5) < tol, abs(a6o - mp.mpf(2) / 45) < tol, abs(a4i - mp.mpf(2) / 9) < tol, abs(a6i - mp.mpf(17) / 288) < tol)
Pv = np.array([complex(z) for z in Phi(Fwp, om)]); tot = np.vdot(Pv, Pv).real
split = []
for lam in (-2 * 5 ** .5, 2 * 5 ** .5, phi2, 1 / phi2):
    Bq = Vv[:, np.abs(wv - lam) < 1e-7]
    split.append(round(float(np.linalg.norm(Bq.T @ Pv) ** 2 / tot), 9))
Vw = mp.im(om) ** 2 * sum(abs(z) ** 2 for z in Phi(Fwp, om))
qq = mp.exp(2j * mp.pi * om)
E6 = 1 - 504 * sum(sum(mp.mpf(d) ** 5 for d in range(1, n + 1) if n % d == 0) * qq ** n for n in range(1, NT))
g3 = 8 * mp.pi ** 6 / 27 * E6
v_ok = abs(Vw - mp.mpf(27) / 8 * mp.cbrt(5) * abs(g3) ** (mp.mpf(2) / 3)) < mp.mpf(10) ** -30
show("B4: psi_5 of y^2 = 4x^3 - 1 equals the card's polynomial; Phi^wp at omega_+ and i: I4 = 1/5, I6 = 2/45, I4 = 2/9, I6 = 17/288 "
     "(to 1e-35); norm split over W_6's eigenspaces (-2 sqrt5, 2 sqrt5, phi^2, phi^-2); V_wp(omega_+) = (27/8) 5^(1/3) |g_3|^(2/3)",
     (psi_ok, rat_ok, split, v_ok), psi_ok and all(rat_ok) and split == [0.0, 0.0, 0.8, 0.2] and v_ok)
sys.exit((1 if not ok else 0) if CONTROL else 0)
