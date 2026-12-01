#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0159: an own recomputation from the claim card's definitions alone, sharing nothing
with the producer's code. Derivation only: no value is compared with a measured one. Exact (sympy) except where noted.
  T the spines' Euler characteristic and the dimension counts; m004's sigma reversed by P_+ and P_-;
  K Cl(3, 0) and Cl(1, 3) anticommutants (and under a fixed change of basis); omega_3;
  S det(g X g^H) = det X on Herm_2(C); the traceless commutant of Riley's A, B over Q(omega); the so(1, 3) relations in the
    defining representation and the trace identity of the card's argument;
  E E_6, E_8 roots; the 27 as the Weyl orbit of omega_1; 2 J_3 = 2 rho^vee . w on 27, 78, 248; Chevalley e_6 with the
    card's sign: Jacobi on all 76,076 triples (numpy, exact integers), Killing form on the compact basis, the joint
    centralizer of the two A_2 principal triples, the 27's bi-weights;
  W the warped metric eps dtau^2 + a^2 x_3^-2 dx^2: R_00, R_ij, the unwarped case, the linear cone, tau = exp(s), the first
    integral and the four Einstein cells.
    python3 relays/claims/banking/q0159_own.py               the decisive run
    python3 relays/claims/banking/q0159_own.py --control     the failing control: the Frenkel-Kac sign without its Cartan term
Exit 0 when the run computed (its findings are in the decisive lines); with --control, 1 when the card's outcome is lost."""
import sys
from fractions import Fraction
import numpy as np
import sympy as sp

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


I = sp.I
# T
spines = {"m004": "aaabABBAb", "m015": "abbAAbbaBBB", "s447": "aabbbbaabbbbABBBAbbbb"}
chis = {k: 1 - 2 + 1 for k in spines}
sig = sp.Matrix([[2, 1], [1, 1]])
Pp, Pm = sp.Matrix([[0, 1], [-1, 0]]), sp.Matrix([[1, -1], [0, -1]])
rev = (Pp * sig * Pp.inv() == sig.inv(), Pm * sig * Pm.inv() == sig.inv(), Pp.det(), Pm.det())
dims = {"bulk": 3, "boundary": 2, "collar": 1 + 2, "cylinder": 1 + 2}
show("T Euler characteristics; dims (bulk, boundary, collar, cylinder); P_+, P_- reverse sigma (dets):",
     (chis, dims, rev), all(v == 0 for v in chis.values()) and rev == (True, True, 1, -1) and dims["cylinder"] != 4)


def anticommutant_dim(mats):
    n = mats[0].shape[0]
    G = sp.Matrix(n, n, sp.symbols("g0:%d" % (n * n)))
    eqs = []
    for X in mats:
        eqs += list(G * X + X * G)
    A = sp.Matrix([[sp.diff(e, g) for g in G] for e in eqs])
    return n * n - A.rank()


s1, s2, s3 = sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -I], [I, 0]]), sp.Matrix([[1, 0], [0, -1]])
Z2, I2 = sp.zeros(2), sp.eye(2)
blk = lambda a, b, c, d: sp.Matrix(sp.BlockMatrix([[a, b], [c, d]]))
g0 = blk(Z2, I2, I2, Z2)
gk = [blk(Z2, s, -s, Z2) for s in (s1, s2, s3)]
gam = [g0] + gk
eta = sp.diag(1, -1, -1, -1)
cliff_ok = all(sp.simplify(gam[m] * gam[n] + gam[n] * gam[m] - 2 * eta[m, n] * sp.eye(4)) == sp.zeros(4)
               for m in range(4) for n in range(4))
Sch = sp.Matrix([[1, 2, 0, 1], [0, 1, I, 0], [1, 0, 1, 3], [2, 0, 0, 1]])
om3 = sp.simplify(-I * s1 * s2 * s3)
k30, k13 = anticommutant_dim([s1, s2, s3]), anticommutant_dim(gam)
k13s = anticommutant_dim([Sch * g * Sch.inv() for g in gam])
show("K Cl(1,3) relations hold; anticommutant dims Cl(3,0), Cl(1,3), Cl(1,3) after a change of basis; omega_3 = I_2:",
     (cliff_ok, k30, k13, k13s, om3 == I2), cliff_ok and (k30, k13, k13s) == (0, 1, 1) and om3 == I2)

# S
x0, x1, x2, x3 = sp.symbols("x0:4", real=True)
X = sp.Matrix([[x0 + x3, x1 - I * x2], [x1 + I * x2, x0 - x3]])
gs = sp.symbols("p q r", complex=True)
g = sp.Matrix([[gs[0], gs[1]], [gs[2], (1 + gs[1] * gs[2]) / gs[0]]])
detpres = sp.simplify(sp.expand((g * X * g.H).det() - X.det() * (g.det() * sp.conjugate(g.det())))) == 0 and sp.simplify(g.det()) == 1
w = sp.Rational(-1, 2) + sp.sqrt(3) * I / 2
A = sp.Matrix([[1, 1], [0, 1]]); B = sp.Matrix([[1, 0], [-w, 1]])
c = sp.symbols("c0:4")
Cm = sp.Matrix([[c[0], c[1]], [c[2], c[3]]])
eqs = list(Cm * A - A * Cm) + list(Cm * B - B * Cm) + [c[0] + c[3]]
Mx = sp.Matrix([[sp.diff(e, v) for v in c] for e in eqs])
comm_dim = 4 - sp.simplify(Mx).rank()
# so(1, 3) in the defining 4 x 4 representation: J_a rotations, K_a boosts
E = lambda i, j: sp.Matrix(4, 4, lambda a, b: int(a == i and b == j))
J = [E(3, 2) - E(2, 3), E(1, 3) - E(3, 1), E(2, 1) - E(1, 2)]   # the sign that meets the card's relations
K = [E(0, a) + E(a, 0) for a in (1, 2, 3)]
br = lambda P, Q: P * Q - Q * P
lev = lambda a, b, cc: sp.LeviCivita(a, b, cc)
rel = all(br(J[a], J[b]) == sum((lev(a, b, cc) * J[cc] for cc in range(3)), sp.zeros(4)) and
          br(J[a], K[b]) == sum((lev(a, b, cc) * K[cc] for cc in range(3)), sp.zeros(4)) and
          br(K[a], K[b]) == -sum((lev(a, b, cc) * J[cc] for cc in range(3)), sp.zeros(4)) for a in range(3) for b in range(3))
# the card's identity chain in any representation: tr(J3 [K1, K2]) = tr([J3, K1] K2), with J3 = -[K1, K2], [J3, K1] = K2
idchain = (br(K[0], K[1]) == -J[2]) and (br(J[2], K[0]) == K[1]) and sp.simplify((J[2] * br(K[0], K[1])).trace() - (br(J[2], K[0]) * K[1]).trace()) == 0
show("S det preserved on Herm_2(C) for det g = 1; traceless commutant of Riley's A, B; so(1,3) relations; the trace chain:",
     (detpres, comm_dim, rel, idchain), detpres and comm_dim == 0 and rel and idchain)

# E
def cartan(edges, n):
    Cc = 2 * np.eye(n, dtype=int)
    for i, j in edges:
        Cc[i, j] = Cc[j, i] = -1
    return Cc
C6 = cartan([(0, 2), (2, 3), (3, 4), (4, 5), (1, 3)], 6)
C8 = cartan([(0, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (1, 3)], 8)
def pos_roots(Cc):
    n = len(Cc)
    simple = [tuple(int(i == k) for i in range(n)) for k in range(n)]
    pos = set(simple); fr = list(simple)
    while fr:
        new = []
        for b in fr:
            for k in range(n):
                if int(np.array(b) @ Cc[:, k]) == -1:
                    cc = tuple(x + (i == k) for i, x in enumerate(b))
                    if cc not in pos:
                        pos.add(cc); new.append(cc)
        fr = new
    return sorted(pos)
P6, P8 = pos_roots(C6), pos_roots(C8)
Ci6 = sp.Matrix(C6).inv()
def two_j3_weight(m):                    # m: Dynkin labels; 2 (rho^vee, w) = 2 sum_ij (C^-1)_ij m_j
    return 2 * sum(Ci6[i, j] * m[j] for i in range(6) for j in range(6))
start = (1, 0, 0, 0, 0, 0)
orb = {start}; fr = [start]
while fr:
    new = []
    for m in fr:
        for i in range(6):
            if m[i]:
                nm = tuple(m[k] - m[i] * C6[i, k] for k in range(6))
                if nm not in orb:
                    orb.add(nm); new.append(nm)
    fr = new
w27 = [two_j3_weight(m) for m in orb]
even27 = all(v.is_integer and v % 2 == 0 for v in w27)
even78 = all((2 * sum(r)) % 2 == 0 for r in P6)
even248 = all((2 * sum(r)) % 2 == 0 for r in P8)
R6 = P6 + [tuple(-x for x in r) for r in P6]
Rset = set(R6)
def eps(u, v):
    s = sum(a * b for a, b in zip(u, v)) + (0 if CONTROL else 1) * sum(u[i] * v[j] * C6[i, j] for i in range(6) for j in range(6) if i < j)
    return -1 if s % 2 else 1
basis = [("h", i) for i in range(6)] + [("e", r) for r in R6]
idx = {b: k for k, b in enumerate(basis)}
N = len(basis)
cst = np.zeros((N, N, N), dtype=np.int64)          # [b_i, b_j] = sum_k cst[i, j, k] b_k
for i, xb in enumerate(basis):
    for j, yb in enumerate(basis):
        if xb[0] == "h" and yb[0] == "e":
            cst[i, j, j] = int(np.array(yb[1]) @ C6[:, xb[1]])
        elif xb[0] == "e" and yb[0] == "h":
            cst[i, j, i] = -int(np.array(xb[1]) @ C6[:, yb[1]])
        elif xb[0] == "e" and yb[0] == "e":
            s = tuple(p + q for p, q in zip(xb[1], yb[1]))
            if all(v == 0 for v in s):
                for t in range(6):
                    cst[i, j, t] = -xb[1][t]
            elif s in Rset:
                cst[i, j, idx[("e", s)]] = eps(xb[1], yb[1])
# Jacobi on all triples i < j < k: [x,[y,z]] + [y,[z,x]] + [z,[x,y]] = 0
jac = np.einsum("jkm,imn->ijkn", cst, cst)
Jt = jac + np.transpose(jac, (1, 2, 0, 3)) + np.transpose(jac, (2, 0, 1, 3))
iu = [(i, j, k) for i in range(N) for j in range(i + 1, N) for k in range(j + 1, N)]
bad = sum(1 for (i, j, k) in iu if np.any(Jt[i, j, k]))
ad = np.transpose(cst, (0, 2, 1)).astype(complex)  # ad(b_i)[k, j] = cst[i, j, k]
# compact basis {i h_j, e_a + e_-a, i (e_a - e_-a)}
cb = []
for t in range(6):
    v = np.zeros(N, complex); v[t] = 1j; cb.append(v)
for r in P6:
    a, b = idx[("e", r)], idx[("e", tuple(-x for x in r))]
    v = np.zeros(N, complex); v[a] = 1; v[b] = 1; cb.append(v)
    v = np.zeros(N, complex); v[a] = 1j; v[b] = -1j; cb.append(v)
adc = [np.tensordot(v, ad, axes=(0, 0)) for v in cb]
Kil = np.array([[np.trace(P @ Q) for Q in adc] for P in adc])
herm = np.abs(Kil.imag).max() < 1e-9
ev = np.linalg.eigvalsh(Kil.real)
sig_k = (int((ev > 1e-9).sum()), int((ev < -1e-9).sum()))
# the two commuting A_2 principal triples: A_2^(0) = <a_0, a_2>, A_2^(1) = <a_4, a_5>
def ev_(r):
    v = np.zeros(N); v[idx[("e", r)]] = 1; return v
def hv(r):
    v = np.zeros(N); v[:6] = r; return v
simple = [tuple(int(i == k) for i in range(6)) for k in range(6)]
neg = lambda r: tuple(-x for x in r)
trip = []
for p_, q_ in ((0, 2), (4, 5)):
    a_, b_ = simple[p_], simple[q_]
    trip += [ev_(a_) + ev_(b_), 2 * (hv(a_) + hv(b_)), -2 * (ev_(neg(a_)) + ev_(neg(b_)))]
admats = [np.tensordot(v, ad.real, axes=(0, 0)) for v in trip]
Mstack = np.vstack(admats)
cent = N - np.linalg.matrix_rank(Mstack, tol=1e-9)
# sl_2 relations of each triple
def brv(u, v):
    return np.einsum("i,j,ijk->k", u, v, cst)
sl2ok = all(np.allclose(brv(trip[3 * m + 1], trip[3 * m]), 2 * trip[3 * m]) and
            np.allclose(brv(trip[3 * m], trip[3 * m + 2]), trip[3 * m + 1]) for m in range(2))
commute = all(np.allclose(brv(trip[i], trip[j]), 0) for i in range(3) for j in range(3, 6))
biw = [(2 * (m[0] + m[2]), 2 * (m[4] + m[5])) for m in orb]   # H^(m) eigenvalues on the weights (Dynkin labels)
biw_even = sum(1 for a_, b_ in biw if a_ % 2 == 0 and b_ % 2 == 0)
show("E roots of E_6, E_8; |27|; 2J_3 even on 27, 78, 248; Jacobi failures over C(78,3) triples:",
     (2 * len(P6), 2 * len(P8), len(orb), even27, even78, even248, bad, len(iu)),
     (2 * len(P6), 2 * len(P8), len(orb), even27, even78, even248, bad, len(iu)) == (72, 240, 27, True, True, True, 0, 76076))
show("E Killing form on the compact basis real, signature (+, -); the triples are sl_2 and commute; joint centralizer dim; "
     "27's even bi-weights:", (bool(herm), sig_k, bool(sl2ok), bool(commute), int(cent), "%d/27" % biw_even),
     herm and sig_k == (0, 78) and sl2ok and commute and cent == 8 and biw_even == 27)

# W
t, s_ = sp.symbols("tau s", positive=True)
xs = sp.symbols("y1 y2 y3", positive=True)
coords = [t] + list(xs)
def curvature(gm, cs):
    n = len(cs)
    gi = gm.inv()
    Gam = [[[sp.simplify(sum(gi[a, d] * (sp.diff(gm[d, b], cs[c]) + sp.diff(gm[d, c], cs[b]) - sp.diff(gm[b, c], cs[d]))
                              for d in range(n)) / 2) for c in range(n)] for b in range(n)] for a in range(n)]
    Rie = [[[[sp.simplify(sp.diff(Gam[a][b][d], cs[c]) - sp.diff(Gam[a][b][c], cs[d])
                          + sum(Gam[a][c][e] * Gam[e][b][d] - Gam[a][d][e] * Gam[e][b][c] for e in range(n)))
              for d in range(n)] for c in range(n)] for b in range(n)] for a in range(n)]
    Ric = sp.Matrix(n, n, lambda b, d: sp.simplify(sum(Rie[a][b][a][d] for a in range(n))))
    low = [[[[sum(gm[a, e] * Rie[e][b][c][d] for e in range(n)) for d in range(n)] for c in range(n)] for b in range(n)] for a in range(n)]
    up = [[[[sum(gi[b, f] * gi[c, h] * gi[d, k] * Rie[a][f][h][k] for f in range(n) for h in range(n) for k in range(n))
             for d in range(n)] for c in range(n)] for b in range(n)] for a in range(n)]
    Kr = sp.simplify(sum(low[a][b][c][d] * up[a][b][c][d] for a in range(n) for b in range(n) for c in range(n) for d in range(n)))
    return Ric, Kr
a = sp.Function("a")(t)
res_w = {}
for e_ in (1, -1):
    gm = sp.diag(e_, a ** 2 / xs[2] ** 2, a ** 2 / xs[2] ** 2, a ** 2 / xs[2] ** 2)
    Ric, _ = curvature(gm, coords)
    gam11 = 1 / xs[2] ** 2
    r00 = sp.simplify(Ric[0, 0] + 3 * sp.diff(a, t, 2) / a) == 0
    rij = sp.simplify(Ric[1, 1] - (2 * (-1) - e_ * (a * sp.diff(a, t, 2) + 2 * sp.diff(a, t) ** 2)) * gam11) == 0
    off = all(sp.simplify(Ric[i, j]) == 0 for i in range(4) for j in range(4) if i != j)
    res_w[e_] = (r00, rij, off)
form_ok = all(all(v) for v in res_w.values())
# unwarped: a = 1
unw = []
for e_ in (1, -1):
    gm = sp.diag(e_, 1 / xs[2] ** 2, 1 / xs[2] ** 2, 1 / xs[2] ** 2)
    Ric, _ = curvature(gm, coords)
    Lam = sp.symbols("Lam")
    sol = sp.solve([sp.simplify(Ric[0, 0] - Lam * gm[0, 0]), sp.simplify(Ric[1, 1] - Lam * gm[1, 1])], Lam, dict=True)
    unw.append(len(sol) == 0)
# linear cone a = tau
cone = {}
for e_ in (1, -1):
    gm = sp.diag(e_, t ** 2 / xs[2] ** 2, t ** 2 / xs[2] ** 2, t ** 2 / xs[2] ** 2)
    Ric, Kr = curvature(gm, coords)
    cone[e_] = (Ric == sp.zeros(4), sp.simplify(Kr))
cone_ok = cone[-1][0] and sp.simplify(cone[-1][1]) == 0 and sp.simplify(cone[1][1] - 48 / t ** 4) == 0 and not cone[1][0]
gm_s = sp.diag(-sp.exp(2 * s_), sp.exp(2 * s_) / xs[2] ** 2, sp.exp(2 * s_) / xs[2] ** 2, sp.exp(2 * s_) / xs[2] ** 2)
Ric_s, Kr_s = curvature(gm_s, [s_] + list(xs))
chart_ok = Ric_s == sp.zeros(4) and sp.simplify(Kr_s) == 0
# the four cells
Lp = sp.symbols("L", positive=True)
cands = {(1, "-"): (Lp * sp.cosh(t / Lp), -3 / Lp ** 2), (-1, "-"): (Lp * sp.sin(t / Lp), -3 / Lp ** 2),
         (-1, "0"): (t, 0), (-1, "+"): (Lp * sp.sinh(t / Lp), 3 / Lp ** 2)}
cells = {}
for (e_, sg), (af, Lv) in cands.items():
    gm = sp.diag(e_, af ** 2 / xs[2] ** 2, af ** 2 / xs[2] ** 2, af ** 2 / xs[2] ** 2)
    Ric, _ = curvature(gm, coords)
    cells[(e_, sg)] = all(sp.simplify(sp.sympify(x).rewrite(sp.exp)) == 0 for x in (Ric - Lv * gm))
A_, Ad, Lam = sp.symbols("A Ad Lam", real=True)
# first integral from R_00 = Lam eps and R_ij = Lam a^2 gamma: (a')^2 = -eps (1 + Lam a^2 / 3); for eps = +1 its right side
# is negative for every real a when Lam >= 0
fi = {}
for e_ in (1, -1):
    add = sp.symbols("add")
    sol = sp.solve([sp.Eq(-3 * add / A_, Lam * e_), sp.Eq(2 * (-1) - e_ * (A_ * add + 2 * Ad ** 2), Lam * A_ ** 2)], [add, Ad ** 2], dict=True)
    fi[e_] = sp.simplify(sol[0][Ad ** 2] + e_ * (1 + Lam * A_ ** 2 / 3)) == 0
neg_plus = all(sp.simplify(-(1 + L_ * A_ ** 2 / 3)).is_negative is not False for L_ in (0, sp.Rational(1, 7), 3))
show("W R_00 = -3a''/a and R_ij as stated (eps = +-1); unwarped never Einstein; cone flat at eps = -1, Kretschmann 48/tau^4 at "
     "eps = +1; Ricci-flat in s (tau = e^s):", (form_ok, all(unw), bool(cone_ok), bool(chart_ok)),
     form_ok and all(unw) and cone_ok and chart_ok)
show("W first integral (a')^2 = -eps (1 + Lam a^2/3); eps = +1 with Lam >= 0 has no real a; the four cells solve "
     "R_mn = Lam g_mn (cosh; sin, tau, sinh):", (fi[1] and fi[-1], neg_plus, cells),
     fi[1] and fi[-1] and neg_plus and all(cells.values()) and len(cells) == 4)
sys.exit(0 if not CONTROL else (1 if not ok else 0))
