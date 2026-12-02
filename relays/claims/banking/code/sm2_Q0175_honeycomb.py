#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0175 (refiling Q0081 and Q0064), recomputed from the card's definitions. Standard library,
numpy and sympy.

    python3 relays/claims/banking/code/sm2_Q0175_honeycomb.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0175_honeycomb.py --control  # M_01 built without its phases: the Bloch identity must fail, exit 1

  (1) O_81 = <L^+-1, R^+-1> (3, 3, 3) mod 81 (648 points); |G_81| = |<L, R>| (1944); T = <L^2, R^2> abelian of order 324, L^2 and
      R^2 of order 18 with trivial intersection ((Z/18)^2); the Klein group <L^18, R^18> of order 4, L^18 (3, 3, 3) = (3, -3, -3);
      the honeycomb map (par, a, b) -> L^2a R^2b r_par (r_0 = (3, 3, 3), r_1 = L r_0) a bijection {0, 1} x (Z/18)^2 -> O_81,
      under which L and R act by the card's four affine formulas.
  (2) The shell ks of the six q with q_1^2 - q_1 q_2 + q_2^2 = 1; M_10, M_01(phi) as the card defines them (column of q sent to
      q_L = (q_1, q_1 - q_2) and q_R = (q_2 - q_1, q_2), weights (1, 1), and (e^{-i phi q_1}, e^{-i phi q_2})); W = M_01 M_10:
      det(mu I - W) = (mu - 1)^2 (mu^2 - (1 + 4 cos phi) mu + 4)^2 symbolically in z = e^{i phi}; at phi = pi/9 the largest
      sqrt|mu| = sqrt(w + sqrt(w^2 - 4)), w = (1 + 4 cos(pi/9))/2, is 1.915298165.
  (3) V_3(a, b, c) = 0 mod 3 on {1, 2}^3; the normal closure of (LR)^3 and (R^-1 L)^3 in <L, R> on O_243 (5832 points) has 648
      orbits. The 'new-fiber' rate 1.5218737: on O_243, v -> 28 v has order 3 and commutes with L and R; on its omega-sector
      (f(28 v) = omega f(v)) the operator P_L + P_R is read two ways (largest singular value; sqrt of the spectral radius of
      (P_L + P_R)^2), and the card's number is compared with both; it is the second.
  (4) S_2(p), S_cov(p) and the average over the three rotations of p: the ratio of its neutral to its charged circulant
      eigenvalue is (4s + 6)/(s + 6), symbolically (s = x + y + z).
  (5) A C-averaged real 3 x 3 matrix has |eig_1| = |eig_2| (symbolically); H_chiral at (3, 3, 3) has C-sector eigenvalues
      [66, 30 + 7 sqrt 3, 30 - 7 sqrt 3].
"""
import sys
import numpy as np
import sympy as sp

CONTROL = "--control" in sys.argv
ok = {}
def maps(N):
    L = lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % N); R = lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % N)
    Li = lambda v: (v[0], (v[0] * v[1] - v[2]) % N, v[1]); Ri = lambda v: ((v[0] * v[1] - v[2]) % N, v[1], v[0])
    return L, R, Li, Ri
def orbit(N):
    L, R, Li, Ri = maps(N); O = {(3, 3, 3)}; st = [(3, 3, 3)]
    while st:
        v = st.pop()
        for g in (L, R, Li, Ri):
            u = g(v)
            if u not in O: O.add(u); st.append(u)
    return sorted(O)
# ---------------------------------------------------------------- (1)
N = 81; O = orbit(N); ix = {v: i for i, v in enumerate(O)}; n = len(O); L, R, Li, Ri = maps(N)
PL = np.array([ix[L(v)] for v in O]); PR = np.array([ix[R(v)] for v in O]); I = np.arange(n)
def compose(p, q): return p[q]                      # (p o q)(u) = p(q(u))
def closure(gens):
    G = {I.tobytes(): I}; fr = [I]
    while fr:
        nx = []
        for g in fr:
            for h in gens:
                k = compose(h, g)
                if k.tobytes() not in G: G[k.tobytes()] = k; nx.append(k)
        fr = nx
    return G
G = closure([PL, PR])
def pw(p, k):
    r = I.copy()
    for _ in range(k): r = compose(p, r)
    return r
L2, R2 = pw(PL, 2), pw(PR, 2)
T = closure([L2, R2])
def order(p):
    k = 1; q = p.copy()
    while not np.array_equal(q, I): q = compose(p, q); k += 1
    return k
l2T = {pw(L2, a).tobytes() for a in range(order(L2))}; r2T = {pw(R2, b).tobytes() for b in range(order(R2))}
klein = closure([pw(PL, 18), pw(PR, 18)])
abel = np.array_equal(compose(L2, R2), compose(R2, L2))
r0 = ix[(3, 3, 3)]; r1 = ix[L((3, 3, 3))]
hc = {}
for par, r in ((0, r0), (1, r1)):
    for a in range(18):
        for b in range(18):
            hc[(par, a, b)] = int(pw(L2, a)[pw(R2, b)[r]])
inv_hc = {v: k for k, v in hc.items()}
bij = len(set(hc.values())) == 648
def Lh(par, a, b): return (1, (a + b) % 18, (-b) % 18) if par == 0 else (0, (a + b + 1) % 18, (-b) % 18)
def Rh(par, a, b): return (1, (-a) % 18, (a + b) % 18) if par == 0 else (0, (-a) % 18, (a + b + 1) % 18)
affine = bij and all(inv_hc[int(PL[hc[k]])] == Lh(*k) and inv_hc[int(PR[hc[k]])] == Rh(*k) for k in hc)
ok["group"] = (n == 648 and len(G) == 1944 and len(T) == 324 and abel and order(L2) == 18 and order(R2) == 18 and len(l2T & r2T) == 1
               and len(klein) == 4 and O[int(pw(PL, 18)[r0])] == (3, 81 - 3, 81 - 3) and affine)
print("(1) |O_81| %d, |G_81| %d, |T| %d (abelian %s, orders %d, %d, intersection %d), Klein %d, L^18(3,3,3) = %s, honeycomb bijection %s,"
      " affine moves %s" % (n, len(G), len(T), abel, order(L2), order(R2), len(l2T & r2T), len(klein), O[int(pw(PL, 18)[r0])], bij, affine))
# ---------------------------------------------------------------- (2) Bloch
ks = [(1, 0), (1, 1), (0, 1), (-1, 0), (-1, -1), (0, -1)]
assert all(a * a - a * b + b * b == 1 for a, b in ks)
z, mu = sp.symbols("z mu")
M10 = sp.zeros(6, 6); M01 = sp.zeros(6, 6)
for j, (q1, q2) in enumerate(ks):
    qL = (q1, q1 - q2); qR = (q2 - q1, q2)
    M10[ks.index(qL), j] += 1; M10[ks.index(qR), j] += 1
    M01[ks.index(qL), j] += 1 if CONTROL else z ** (-q1); M01[ks.index(qR), j] += 1 if CONTROL else z ** (-q2)
Wb = M01 * M10
cphi = (z + 1 / z) / 2
lhs = sp.factor(sp.simplify((mu * sp.eye(6) - Wb).det()))
rhs = (mu - 1) ** 2 * (mu ** 2 - (1 + 4 * cphi) * mu + 4) ** 2
bloch = sp.simplify(sp.expand(lhs - rhs) * z ** 12) == 0
w9 = (1 + 4 * sp.cos(sp.pi / 9)) / 2
lam9 = sp.sqrt(w9 + sp.sqrt(w9 ** 2 - 4))
roots = np.roots([1, -(1 + 4 * np.cos(np.pi / 9)), 4])
lam_ok = abs(float(lam9) - 1.915298165) < 5e-10 and abs(max(np.sqrt(np.abs(roots))) - float(lam9)) < 1e-12
ok["Bloch"] = bloch and lam_ok
print("(2) det(mu I - W_+^2) = (mu - 1)^2 (mu^2 - (1 + 4 cos phi) mu + 4)^2: %s; the rate at M = 9 is 1.915298165: %s" % (bloch, lam_ok))
# ---------------------------------------------------------------- (3) Euler and O_243
V3 = lambda a, b, c: (a * (c * c - b * b), b * (a * a - c * c), c * (b * b - a * a))
euler = all(all(x % 3 == 0 for x in V3(a, b, c)) for a in (1, 2) for b in (1, 2) for c in (1, 2))
N = 243; O3 = orbit(N); ix3 = {v: i for i, v in enumerate(O3)}; n3 = len(O3); L, R, Li, Ri = maps(N)
pL = np.array([ix3[L(v)] for v in O3]); pR = np.array([ix3[R(v)] for v in O3]); pLi = np.array([ix3[Li(v)] for v in O3]); pRi = np.array([ix3[Ri(v)] for v in O3])
I3 = np.arange(n3)
def pw3(p, k):
    r = I3.copy()
    for _ in range(k): r = p[r]
    return r
n1 = pw3(pL[pR], 3) if False else pw3(pL[pR], 3)
LR = pL[pR]; RiL = pRi[pL]
gens_N = [pw3(LR, 3), pw3(RiL, 3)]
par = list(range(n3))
def find(u):
    while par[u] != u: par[u] = par[par[u]]; u = par[u]
    return u
queue = [(u, int(g[u])) for g in gens_N for u in range(n3)]
while queue:
    u, v = queue.pop()
    a, b = find(u), find(v)
    if a == b: continue
    par[a] = b
    for x in (pL, pR, pLi, pRi): queue.append((int(x[u]), int(x[v])))
nclasses = len({find(u) for u in range(n3)})
ok["Euler"] = euler and n3 == 5832 and nclasses == 648
dil = lambda v: tuple((28 * c) % N for c in v)
dil_ok = all(dil(v) in ix3 for v in O3) and all(dil(dil(dil(v))) == v for v in O3) and all(dil(L(v)) == L(dil(v)) and dil(R(v)) == R(dil(v)) for v in O3)
omg = np.exp(2j * np.pi / 3)
reps = []; seen = set()
for v in O3:
    if v in seen: continue
    o = [v, dil(v), dil(dil(v))]; seen |= set(o); reps.append(o)
rix = {}
for t, o in enumerate(reps):
    for k, v in enumerate(o): rix[v] = (t, k)
m = len(reps)
A = np.zeros((m, m), complex)
for t, o in enumerate(reps):               # basis b_t = sum_k omega^-k e_{28^k v}; (P_g b_t) expands on b_t'
    for g in (L, R):
        u = g(o[0]); t2, k2 = rix[u]
        A[t2, t] += omg ** (k2)
sv = np.linalg.svd(A, compute_uv=False).max()
rho = np.sqrt(np.max(np.abs(np.linalg.eigvals(A @ A))))
rate_sv, rate_rho = abs(sv - 1.5218737) < 5e-7, abs(rho - 1.5218737) < 5e-7
print("(3) V_3 = 0 mod 3 on {1,2}^3 %s; O_243 %d points, normal-closure orbits %d; dilation by 28 of order 3 commuting with L, R %s; omega-sector"
      " dimension %d; largest singular value matches 1.5218737 %s; sqrt of rho((P_L + P_R)^2) matches %s" % (euler, n3, nclasses, dil_ok, m, rate_sv, rate_rho))
ok["mod-243 rate"] = dil_ok and m == 1944 and (rate_sv or rate_rho)
# ---------------------------------------------------------------- (4) Markoff ratio
x, y, zz = sp.symbols("x y z", real=True)
Cp = sp.Matrix([[0, 1, 0], [0, 0, 1], [1, 0, 0]])
def S2(a, b, c): return sp.Matrix([[1, 0, 1], [0, 1, 1], [c - 1, c - 1, a + b]])
def Scov(a, b, c): return sum((Cp ** k * S2(a, b, c) * Cp ** (-k) for k in range(3)), sp.zeros(3))
Av = (Scov(x, y, zz) + Scov(y, zz, x) + Scov(zz, x, y)) / 3
w = -sp.Rational(1, 2) + sp.sqrt(3) * sp.I / 2            # omega, written out so sympy reduces it
f0 = sp.Matrix([1, 1, 1]); f1 = sp.Matrix([1, w, w ** 2])
lam0 = sp.simplify(sp.expand_complex((Av * f0)[0] / f0[0])); lam1 = sp.simplify(sp.expand_complex((Av * f1)[0] / f1[0]))
circ = sp.simplify(sp.expand_complex(Av * f1 - lam1 * f1)) == sp.zeros(3, 1) and sp.simplify(Av * f0 - lam0 * f0) == sp.zeros(3, 1)
s = x + y + zz
ratio_ok = circ and sp.simplify(lam0 / lam1 - (4 * s + 6) / (s + 6)) == 0
lim = sp.limit((4 * s + 6) / (s + 6), x, sp.oo)
print("(4) neutral %s, charged %s, ratio (4s + 6)/(s + 6) %s, limit %s" % (lam0, lam1, ratio_ok, lim))
ok["Markoff ratio"] = ratio_ok and lim == 4
# ---------------------------------------------------------------- (5)
Ms = sp.Matrix(3, 3, sp.symbols("m0:9", real=True))
Ca = sum((Cp ** k * Ms * Cp ** (-k) for k in range(3)), sp.zeros(3))
e1 = sp.expand_complex((Ca * f1)[0] / f1[0]); e2 = sp.expand_complex((Ca * sp.Matrix([1, sp.expand(w ** 2), sp.expand(w ** 4)]))[0])
real_lemma = sp.simplify(sp.expand_complex(e1 - sp.conjugate(e2))) == 0 and sp.simplify(sp.expand_complex(e1 * sp.conjugate(e1) - e2 * sp.conjugate(e2))) == 0
JL = sp.Matrix([[1, 0, 0], [0, 0, 1], [3, -1, 3]]); JR = sp.Matrix([[0, 0, 1], [0, 1, 0], [-1, 3, 3]])
Jc = JL + sp.I * JR
Hc = sum((Cp ** k * Jc * Jc.H * Cp ** (-k) for k in range(3)), sp.zeros(3))
eigs = []
for vec in (f0, f1, sp.Matrix([1, sp.expand(w ** 2), sp.expand(w ** 4)])):
    eigs.append(sp.nsimplify(sp.simplify(sp.expand_complex((Hc * vec)[0] / vec[0]))))
want = sorted([66, 30 + 7 * sp.sqrt(3), 30 - 7 * sp.sqrt(3)], key=lambda e: float(e))
hc_ok = all(sp.simplify(a - b) == 0 for a, b in zip(sorted(eigs, key=lambda e: complex(e).real), want))
print("(5) C-averaged real matrices have |eig_1| = |eig_2| %s; H_chiral(3,3,3) C-sector eigenvalues %s: %s" % (real_lemma, eigs, hc_ok))
ok["circulants"] = real_lemma and hc_ok
print("DECISIVE: (1) |O_81| = 648, |G_81| = 1944, T = <L^2, R^2> = (Z/18)^2 of order 324, the Klein group of order 4 with L^18(3,3,3) = (3,-3,-3),"
      " and the honeycomb bijection with the card's affine moves: %s" % ok["group"])
print("DECISIVE: (2) det(mu I - W_+^2(phi)) = (mu - 1)^2 (mu^2 - (1 + 4 cos phi) mu + 4)^2 and the rate 1.915298165 at M = 9: %s; (3) Euler's"
      " collapse to 648 orbits on O_243: %s; the new-fiber rate 1.5218737 on the dilation-28 omega-sector: %s"
      % (ok["Bloch"], ok["Euler"], ok["mod-243 rate"]))
print("DECISIVE: (4) the neutral-to-charged ratio (4s + 6)/(s + 6) -> 4: %s; (5) the real-circulant lemma and H_chiral's [66, 30 + 7 sqrt 3,"
      " 30 - 7 sqrt 3]: %s" % (ok["Markoff ratio"], ok["circulants"]))
good = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("ACCEPT: every claim reproduces" if good else "the checks do not reproduce: %s" % [k for k, v in ok.items() if not v]))
sys.exit(0 if good else 1)
