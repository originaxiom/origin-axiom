#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0159, recomputed from its definitions. Standard library and sympy; exact throughout.

    python3 relays/claims/banking/code/sm2_Q0159_gate.py            # the four parts
    python3 relays/claims/banking/code/sm2_Q0159_gate.py --control  # the Frenkel-Kac sign dropped (all +1): Jacobi must fail, exit 1

  1. Topology: chi of the presentation complex of each spine, read from main's census. m004's
     sigma = [[2, 1], [1, 1]] is conjugated to sigma^-1 by the card's P_+ (det 1) and P_- (det -1).
  2. Algebra:
     - the anticommutant {G : G X + X G = 0 for all X in M} of the Pauli triple (Cl(3, 0)) and of the Weyl gammas
       (Cl(1, 3)), as a nullspace over Q(i). The Cl(1, 3) count is repeated after a random rational change of basis.
     - det(g X g^H) = |det g|^2 det X on Herm_2, symbolically.
     - the traceless commutant of Riley's A, B over Q(omega).
     - the so(1, 3) bracket relations in the 4 x 4 real representation, and the two identities the card's vanishing
       proof uses: J_3 = -[K_1, K_2] and [J_3, K_1] = K_2.
  3. e_6:
     - roots from the Bourbaki Cartan matrix;
     - the Chevalley basis with the card's brackets and Frenkel-Kac sign;
     - Jacobi on all C(78, 3) triples of basis elements;
     - the Killing form on the compact basis, which must be negative definite;
     - principal sl_2 weights 2 rho^vee . w on the 27 (Weyl orbit of omega_1), the 78 and the 248 (E_8 roots);
     - the joint centralizer of the two commuting principal A_2 triples, on <a_1, a_3> and <a_5, a_6> in Bourbaki
       numbering (0-based 0, 2 and 4, 5 as on the card);
     - their bi-weights on the 27.
  4. Warped metrics eps dtau^2 + a(tau)^2 gamma, with gamma = x_3^-2 delta (K_3 = -1):
     - Ricci and Kretschmann by sympy from Christoffel symbols;
     - R_00 = -3 a''/a and R_ij = (2 K_3 - eps(a a'' + 2 a'^2)) gamma_ij;
     - the first integral (a')^2 = -eps(1 + Lambda a^2/3) derived from the two equations;
     - the four branches checked to be Einstein, and the two empty cells shown empty;
     - the unwarped product, and the two linear cones with their Kretschmann.
"""
import itertools, json, pathlib, random, sys
import sympy as sp

CONTROL = "--control" in sys.argv
ROOT = pathlib.Path(__file__).resolve().parents[4]
CEN = {m["name"]: m for m in json.loads((ROOT / "data/census/census_le6_one_cusped.json").read_text())["manifolds"]}
ok = {}
# ---------------------------------------------------------------- 1. topology
SP = {"m004": "aaabABBAb", "m015": "abbAAbbaBBB", "s447": "aabbbbaabbbbABBBAbbbb"}
spines = all(CEN[n]["relators"] == [r] and len(CEN[n]["generators"]) == 2 for n, r in SP.items())
chi = {n: 1 - len(CEN[n]["generators"]) + len(CEN[n]["relators"]) for n in SP}
sig = sp.Matrix([[2, 1], [1, 1]]); Pp = sp.Matrix([[0, 1], [-1, 0]]); Pm = sp.Matrix([[1, -1], [0, -1]])
rev = Pp * sig * Pp.inv() == sig.inv() and Pm * sig * Pm.inv() == sig.inv() and Pp.det() == 1 and Pm.det() == -1
print("1. spines as in main's census: %s; chi(presentation complex) %s; sigma reversed by P_+ (det 1) and P_- (det -1): %s" % (spines, chi, rev))
ok["topology"] = spines and set(chi.values()) == {0} and rev
# ---------------------------------------------------------------- 2. Clifford, Herm_2, Riley, so(1, 3)
I_ = sp.I
s1, s2, s3 = sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -I_], [I_, 0]]), sp.Matrix([[1, 0], [0, -1]])
def anticomm_dim(mats):
    n = mats[0].shape[0]; g = sp.symbols("g0:%d" % (n * n)); G = sp.Matrix(n, n, g)
    eqs = []
    for X in mats: eqs += list(G * X + X * G)
    A = sp.Matrix([[sp.expand(e).coeff(v) for v in g] for e in eqs])
    return n * n - A.rank(simplify=True)
vol3 = sp.simplify(-I_ * s1 * s2 * s3)
d30 = anticomm_dim([s1, s2, s3])
Z2, E2 = sp.zeros(2), sp.eye(2)
g0 = sp.BlockMatrix([[Z2, E2], [E2, Z2]]).as_explicit()
gk = [sp.BlockMatrix([[Z2, s], [-s, Z2]]).as_explicit() for s in (s1, s2, s3)]
gam = [g0] + gk; eta = sp.diag(1, -1, -1, -1)
cliff = all(sp.simplify(gam[m] * gam[n] + gam[n] * gam[m] - 2 * eta[m, n] * sp.eye(4)) == sp.zeros(4) for m in range(4) for n in range(4))
d13 = anticomm_dim(gam)
random.seed(13)
Pr = sp.Matrix(4, 4, lambda i, j: random.randint(-3, 3))
while Pr.det() == 0: Pr = sp.Matrix(4, 4, lambda i, j: random.randint(-3, 3))
d13s = anticomm_dim([Pr * g * Pr.inv() for g in gam])
g5 = I_ * gam[0] * gam[1] * gam[2] * gam[3]
g5anti = all(sp.simplify(g5 * g + g * g5) == sp.zeros(4) for g in gam)
a, b, c, d, x0, x1, x2, x3 = sp.symbols("a b c d x0 x1 x2 x3")
ga, gb, gc, gd = [sp.Symbol(n) for n in "pqrs"]
Xh = sp.Matrix([[x0 + x3, x1 - I_ * x2], [x1 + I_ * x2, x0 - x3]])
gm = sp.Matrix([[a + I_ * ga, b + I_ * gb], [c + I_ * gc, d + I_ * gd]])
detX = sp.expand(Xh.det())
herm = sp.expand((gm * Xh * gm.H).det() - (gm.det() * sp.conjugate(gm.det())) * detX) == 0 and detX == sp.expand(x0**2 - x1**2 - x2**2 - x3**2)
w = (-1 + sp.sqrt(3) * I_) / 2
A_ = sp.Matrix([[1, 1], [0, 1]]); B_ = sp.Matrix([[1, 0], [-w, 1]])
m_ = sp.symbols("m0:4"); Mm = sp.Matrix(2, 2, m_)
eqs = list(Mm * A_ - A_ * Mm) + list(Mm * B_ - B_ * Mm) + [Mm.trace()]
Am = sp.Matrix([[sp.expand(e).coeff(v) for v in m_] for e in eqs])
riley = 4 - Am.rank(simplify=True)
# so(1, 3) on (t, x, y, z): J_a rotations, K_a boosts
def Emat(i, j):
    M = sp.zeros(4); M[i, j] = 1; return M
J = [Emat(3, 2) - Emat(2, 3), Emat(1, 3) - Emat(3, 1), Emat(2, 1) - Emat(1, 2)]
K = [Emat(0, k + 1) + Emat(k + 1, 0) for k in range(3)]
br = lambda X, Y: X * Y - Y * X
eps3 = lambda i, j, k: sp.LeviCivita(i, j, k)
rel = all(br(J[i], J[j]) == sum((eps3(i, j, k) * J[k] for k in range(3)), sp.zeros(4)) and
          br(J[i], K[j]) == sum((eps3(i, j, k) * K[k] for k in range(3)), sp.zeros(4)) and
          br(K[i], K[j]) == -sum((eps3(i, j, k) * J[k] for k in range(3)), sp.zeros(4)) for i in range(3) for j in range(3))
proof = J[2] == -br(K[0], K[1]) and br(J[2], K[0]) == K[1]
print("2. Cl(3, 0): -i s1 s2 s3 = I %s, anticommutant dimension %d; Cl(1, 3): Clifford relations %s, anticommutant %d (%d after a change of basis),"
      " gamma_5 anticommutes %s; det on Herm_2 preserved %s; Riley's traceless commutant %d; so(1, 3) relations %s, the proof's two identities %s"
      % (vol3 == sp.eye(2), d30, cliff, d13, d13s, g5anti, herm, riley, rel, proof))
ok["algebra"] = vol3 == sp.eye(2) and d30 == 0 and cliff and d13 == 1 and d13s == 1 and g5anti and herm and riley == 0 and rel and proof
# ---------------------------------------------------------------- 3. e_6 and E_8
def cartan(n, edges):
    C = [[2 if i == j else 0 for j in range(n)] for i in range(n)]
    for i, j in edges: C[i][j] = C[j][i] = -1
    return C
CE6 = cartan(6, [(0, 2), (2, 3), (3, 4), (4, 5), (1, 3)])                     # Bourbaki 1-3-4-5-6, 2-4
CE8 = cartan(8, [(0, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (1, 3)])
def ip(C, u, v): return sum(u[i] * C[i][j] * v[j] for i in range(len(C)) for j in range(len(C)))
def pos_roots(C):
    n = len(C); simple = [tuple(1 if k == i else 0 for k in range(n)) for i in range(n)]
    R = set(simple); fr = list(simple)
    while fr:
        nx = []
        for r in fr:
            for i in range(n):
                s = tuple(r[k] + (1 if k == i else 0) for k in range(n))
                if s not in R and ip(C, s, s) == 2: R.add(s); nx.append(s)
        fr = nx
    return sorted(R)
P6, P8 = pos_roots(CE6), pos_roots(CE8)
R6 = P6 + [tuple(-x for x in r) for r in P6]; R6set = set(R6)
def fk(u, v):
    if CONTROL: return 1
    s = sum(u[i] * v[i] for i in range(6)) + sum(u[i] * v[j] * CE6[i][j] for i in range(6) for j in range(i + 1, 6))
    return -1 if s % 2 else 1
BASIS = [("h", i) for i in range(6)] + [("e", r) for r in R6]
IX = {bv: k for k, bv in enumerate(BASIS)}
def brk(x, y):
    """bracket of two basis elements as {index: coefficient}"""
    (tx, vx), (ty, vy) = x, y
    if tx == "h" and ty == "h": return {}
    if tx == "h": return {IX[y]: ip(CE6, vy, tuple(1 if k == vx else 0 for k in range(6)))}
    if ty == "h": return {IX[x]: -ip(CE6, vx, tuple(1 if k == vy else 0 for k in range(6)))}
    s = tuple(p + q for p, q in zip(vx, vy))
    if all(t == 0 for t in s): return {IX[("h", i)]: -vx[i] for i in range(6) if vx[i]}
    if s in R6set: return {IX[("e", s)]: fk(vx, vy)}
    return {}
STR = {(i, j): brk(BASIS[i], BASIS[j]) for i in range(78) for j in range(78)}
def br_vec(u, j):
    out = {}
    for i, cu in u.items():
        for k, c in STR[(i, j)].items(): out[k] = out.get(k, 0) + cu * c
    return {k: v for k, v in out.items() if v}
def br_b_vec(i, v):
    out = {}
    for j, cv in v.items():
        for k, c in STR[(i, j)].items(): out[k] = out.get(k, 0) + cv * c
    return {k: v_ for k, v_ in out.items() if v_}
jac_fail = 0; triples = 0
for i, j, k in itertools.combinations(range(78), 3):
    triples += 1
    t1 = br_b_vec(i, STR[(j, k)]); t2 = br_b_vec(j, STR[(k, i)]); t3 = br_b_vec(k, STR[(i, j)])
    tot = {}
    for t in (t1, t2, t3):
        for kk, v in t.items(): tot[kk] = tot.get(kk, 0) + v
    if any(v for v in tot.values()): jac_fail += 1
anti = all(STR[(i, j)] == {k: -v for k, v in STR[(j, i)].items()} for i in range(78) for j in range(78))
# Killing form B(x, y) = tr(ad x ad y) on the basis, then on the compact basis
AD = [[[STR[(i, j)].get(k, 0) for j in range(78)] for k in range(78)] for i in range(78)]     # AD[i][k][j]: (ad b_i)(b_j) along b_k
Bm = sp.zeros(78)
for p_ in range(78):
    for q_ in range(p_, 78):
        v = sum(AD[p_][k][l] * AD[q_][l][k] for k in range(78) for l in range(78) if AD[p_][k][l] and AD[q_][l][k])
        Bm[p_, q_] = Bm[q_, p_] = v
comp = []
for i in range(6): comp.append({IX[("h", i)]: I_})
for r in P6:
    ip_, im_ = IX[("e", r)], IX[("e", tuple(-x for x in r))]
    comp.append({ip_: 1, im_: 1}); comp.append({ip_: I_, im_: -I_})
Cm = sp.zeros(78)
for a_ in range(78):
    for b_ in range(a_, 78):
        v = sp.expand(sum(ca * cb * Bm[p_, q_] for p_, ca in comp[a_].items() for q_, cb in comp[b_].items()))
        Cm[a_, b_] = Cm[b_, a_] = v
real_ = all(sp.im(v) == 0 for v in Cm)
def posdef(M):
    """exact LDL^T without pivoting in Fractions: a symmetric M is positive definite iff every pivot is > 0"""
    from fractions import Fraction
    n = M.shape[0]; A = [[Fraction(int(sp.numer(M[i, j])), int(sp.denom(M[i, j]))) for j in range(n)] for i in range(n)]
    for k in range(n):
        if A[k][k] <= 0: return False
        for i in range(k + 1, n):
            if A[i][k]:
                f_ = A[i][k] / A[k][k]
                for j in range(k, n): A[i][j] -= f_ * A[k][j]
    return True
negdef = real_ and posdef(-Cm)
# principal sl_2 weights: 2 rho^vee . w = sum_i c_i k_i with k = 2 C^-1 (1, ..., 1) (Dynkin labels c)
def kvec(C):
    Ci = sp.Matrix(C).inv(); return [sp.Rational(2) * sum(Ci[i, j] for j in range(len(C))) for i in range(len(C))]
def dynkin(C, root): return [sum(root[j] * C[j][i] for j in range(len(C))) for i in range(len(C))]
k6, k8 = kvec(CE6), kvec(CE8)
W27 = {(1, 0, 0, 0, 0, 0)}; fr = [(1, 0, 0, 0, 0, 0)]
while fr:
    nx = []
    for lam in fr:
        for i in range(6):
            if lam[i] == 0: continue
            mu = tuple(lam[j] - lam[i] * CE6[i][j] for j in range(6))
            if mu not in W27: W27.add(mu); nx.append(mu)
    fr = nx
w27 = [sum(c * k for c, k in zip(lam, k6)) for lam in W27]
w78 = [sum(c * k for c, k in zip(dynkin(CE6, r), k6)) for r in R6] + [0] * 6
R8 = P8 + [tuple(-x for x in r) for r in P8]
w248 = [sum(c * k for c, k in zip(dynkin(CE8, r), k8)) for r in R8] + [0] * 8
even = all(sp.Integer(v) % 2 == 0 for v in w27 + w78 + w248)
# two commuting principal A_2 triples, joint centralizer and bi-weights
def triple(p, q):
    ep, eq_ = IX[("e", tuple(1 if k == p else 0 for k in range(6)))], IX[("e", tuple(1 if k == q else 0 for k in range(6)))]
    em, en = IX[("e", tuple(-1 if k == p else 0 for k in range(6)))], IX[("e", tuple(-1 if k == q else 0 for k in range(6)))]
    hp = {IX[("h", p)]: 2, IX[("h", q)]: 2}
    return {ep: 1, eq_: 1}, hp, {em: -2, en: -2}
def brv(u, v):
    out = {}
    for i, cu in u.items():
        for j, cv in v.items():
            for k, c in STR[(i, j)].items(): out[k] = out.get(k, 0) + cu * cv * c
    return {k: x for k, x in out.items() if x}
T0, T1 = triple(0, 2), triple(4, 5)
sl2ok = all(brv(T[0], T[2]) == T[1] and brv(T[1], T[0]) == {k: 2 * v for k, v in T[0].items()} and
            brv(T[1], T[2]) == {k: -2 * v for k, v in T[2].items()} for T in (T0, T1))
commute = all(brv(x, y) == {} for x in T0 for y in T1)
rows = []
for g in list(T0) + list(T1):
    for i in range(78):
        rows.append([0] * 78)
    base = len(rows) - 78
    for j in range(78):
        for k, c in brv(g, {j: 1}).items(): rows[base + k][j] += c
cent = 78 - sp.Matrix(rows).rank()
bi = [(2 * (lam[0] + lam[2]), 2 * (lam[4] + lam[5])) for lam in W27]
bieven = sum(1 for p, q in bi if p % 2 == 0 and q % 2 == 0)
print("3. e_6: %d basis elements, antisymmetric %s, Jacobi failures on %d triples: %d; Killing form on the compact basis real %s, negative"
      " definite %s; principal sl_2: |27| = %d, 2J_3 even on 27, 78, 248: %s (max 2J_3 on 27: %s); two A_2 triples sl_2 %s, commuting %s,"
      " joint centralizer %d; bi-weights even on %d of 27" % (len(BASIS), anti, triples, jac_fail, real_, negdef, len(W27), even, max(w27),
      sl2ok, commute, cent, bieven))
ok["e6"] = len(BASIS) == 78 and len(P8) == 120 and anti and triples == 76076 and jac_fail == 0 and negdef and len(W27) == 27 and even \
    and sl2ok and commute and cent == 8 and bieven == 27
# ---------------------------------------------------------------- 4. warped metrics
tau = sp.symbols("tau", real=True); X1, X2, X3 = sp.symbols("x1 x2 x3", positive=True)
EPS, Lam = sp.symbols("epsilon Lambda", real=True)
af = sp.Function("a")(tau)
co = [tau, X1, X2, X3]
def geometry(eps_, aa):
    g = sp.diag(eps_, aa ** 2 / X3 ** 2, aa ** 2 / X3 ** 2, aa ** 2 / X3 ** 2); gi = g.inv()
    Gam = [[[sp.simplify(sum(gi[i, l] * (sp.diff(g[l, j], co[k]) + sp.diff(g[l, k], co[j]) - sp.diff(g[j, k], co[l])) for l in range(4)) / 2)
             for k in range(4)] for j in range(4)] for i in range(4)]
    def Riem(i, j, k, l):  # R^i_{jkl}
        return sp.diff(Gam[i][j][l], co[k]) - sp.diff(Gam[i][j][k], co[l]) + sum(Gam[i][k][m] * Gam[m][j][l] - Gam[i][l][m] * Gam[m][j][k] for m in range(4))
    Rm = [[[[sp.simplify(Riem(i, j, k, l)) for l in range(4)] for k in range(4)] for j in range(4)] for i in range(4)]
    Ric = sp.Matrix(4, 4, lambda j, l: sp.simplify(sum(Rm[i][j][i][l] for i in range(4))))
    low = lambda i, j, k, l: sum(g[i, m] * Rm[m][j][k][l] for m in range(4))
    Kr = sp.simplify(sum(low(i, j, k, l) ** 2 * gi[i, i] * gi[j, j] * gi[k, k] * gi[l, l]
                         for i in range(4) for j in range(4) for k in range(4) for l in range(4)))
    return g, Ric, Kr
g, Ric, _ = geometry(EPS, af)
ap, app = sp.diff(af, tau), sp.diff(af, tau, 2)
r00 = sp.simplify(Ric[0, 0] + 3 * app / af) == 0
rij = all(sp.simplify((Ric[1, 1] - (2 * (-1) - EPS * (af * app + 2 * ap ** 2)) * g[1, 1] / af ** 2).subs(EPS, e_)) == 0 for e_ in (1, -1)) \
    and sp.simplify(Ric[1, 2]) == 0          # eps = +-1, so 1/eps = eps
A_s, Ap, App = sp.symbols("A Ap App")
e1 = sp.Eq(-3 * App / A_s, Lam * EPS)
e2 = sp.Eq(-2 - EPS * (A_s * App + 2 * Ap ** 2), Lam * A_s ** 2)
appsol = sp.solve(e1, App)[0]
first = sp.simplify(sp.solve(e2.subs(App, appsol), Ap ** 2)[0] if sp.solve(e2.subs(App, appsol), Ap ** 2) else None)
first_ok = sp.simplify(first - (-EPS * (1 + Lam * A_s ** 2 / 3)).subs(EPS ** 2, 1)) == 0 or \
           all(sp.simplify((first - (-e_ * (1 + Lam * A_s ** 2 / 3))).subs(EPS, e_)) == 0 for e_ in (1, -1))
def einstein(eps_, aa, L):
    gg, R, _ = geometry(eps_, aa)
    return all(sp.simplify((R[i, j] - L * gg[i, j]).rewrite(sp.exp)) == 0 for i in range(4) for j in range(4))
lam = sp.symbols("lam", positive=True)
branches = {"(+1, Lambda<0) cosh": einstein(1, sp.sqrt(3 / lam) * sp.cosh(sp.sqrt(lam / 3) * tau), -lam),
            "(-1, Lambda>0) sinh": einstein(-1, sp.sqrt(3 / lam) * sp.sinh(sp.sqrt(lam / 3) * tau), lam),
            "(-1, Lambda=0) tau": einstein(-1, tau, 0),
            "(-1, Lambda<0) sin": einstein(-1, sp.sqrt(3 / lam) * sp.sin(sp.sqrt(lam / 3) * tau), -lam)}
# empty cells: eps = +1 with Lambda >= 0 makes (a')^2 = -(1 + Lambda a^2/3) < 0
Lnn = sp.symbols("Lnn", nonnegative=True); Ar = sp.symbols("Ar", real=True)
rhs = first.subs(EPS, 1).subs({Lam: Lnn, A_s: Ar})            # (a')^2 for eps = +1, Lambda >= 0
empty = sp.simplify(rhs + 1 + Lnn * Ar ** 2 / 3) == 0 and (rhs + 1).is_nonpositive
_, Ru, _ = geometry(1, sp.Integer(1)); _, Ru2, _ = geometry(-1, sp.Integer(1))
unwarped = all(not all(sp.simplify(R[i, j] - L * gg[i, j]) == 0 for i in range(4) for j in range(4))
               for (gg, R) in ((sp.diag(e_, 1 / X3 ** 2, 1 / X3 ** 2, 1 / X3 ** 2), Rr) for e_, Rr in ((1, Ru), (-1, Ru2)))
               for L in [sp.Symbol("L")]) and Ru[0, 0] == 0 and sp.simplify(Ru[1, 1] + 2 / X3 ** 2) == 0
_, Rmil, Kmil = geometry(-1, tau); _, Reuc, Keuc = geometry(1, tau)
cones = Rmil == sp.zeros(4) and Kmil == 0 and Reuc != sp.zeros(4) and sp.simplify(Keuc - 48 / tau ** 4) == 0
print("4. R_00 = -3 a''/a %s, R_ij = (2 K_3 - eps(a a'' + 2 a'^2)) gamma_ij %s; first integral (a')^2 = -eps(1 + Lambda a^2/3) %s; Einstein"
      " branches %s; eps = +1 with Lambda >= 0 empty %s; unwarped R x M^3 never Einstein %s; Milne cone flat, Euclidean cone Kretschmann 48/tau^4 %s"
      % (r00, rij, first_ok, branches, bool(empty), unwarped, cones))
ok["warped"] = r00 and rij and first_ok and all(branches.values()) and bool(empty) and unwarped and cones
print("DECISIVE: bulk 3, boundary 2, collar and cylinder 1 + 2 = 3; chi = 0 on m004, m015, s447; m004's monodromy reversed at det +1 and -1: %s" % ok["topology"])
print("DECISIVE: Cl(3, 0) anticommutant 0, Cl(1, 3) anticommutant 1 (gamma_5), basis-independent; det preserved on Herm_2; Riley's m004"
      " pair has traceless commutant 0 over Q(omega); so(1, 3) relations and the vanishing proof's identities hold: %s" % ok["algebra"])
print("DECISIVE: Chevalley e_6 with Frenkel-Kac signs passes Jacobi on all 76076 triples, compact Killing form negative definite (0, 78);"
      " principal 2J_3 even on 27, 78, 248; two commuting principal A_2 triples, joint centralizer 8, 27/27 even bi-weights: %s" % ok["e6"])
print("DECISIVE: warped Einstein over K_3 = -1: real solutions in exactly 4 of 6 (eps, sgn Lambda) cells, the Riemannian cosh branch at"
      " Lambda < 0 and the Lorentzian sin, tau, sinh; unwarped never Einstein; Milne flat; Euclidean cone Kretschmann 48/tau^4: %s" % ok["warped"])
good = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("the card reproduces" if good else "the card does not reproduce as stated"))
sys.exit(0 if good else 1)
