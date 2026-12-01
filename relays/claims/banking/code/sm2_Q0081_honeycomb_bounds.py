#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): card Q0081 (the refiling of Q0064). The honeycomb coordinates on O_81, the 6 x 6 Bloch product
W_+^2(phi) and its determinant law, the normal-closure quotient of O_243, the omega-twisted L + R on the dilation-28 classes, the Markoff
ratio from S_cov, real circulant averages, and H_chiral at (3,3,3). numpy, scipy, sympy, the standard library.

    python3 relays/claims/banking/code/sm2_Q0081_honeycomb.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0081_honeycomb.py --control  # weights exp(+i phi q_1) in M_01: the determinant law must fail
"""
import cmath, math, sys
import numpy as np
import scipy.sparse as sps
from sympy.combinatorics import Permutation, PermutationGroup
def _bnd(x, b):
    """M15: a residual below the bound this script tests is printed as that bound"""
    return b if x < b else x
CONTROL = "--control" in sys.argv
ok = {}
def orbit(N):
    L = lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % N); R = lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % N)
    Li = lambda v: (v[0], (v[0] * v[1] - v[2]) % N, v[1]); Ri = lambda v: ((v[0] * v[1] - v[2]) % N, v[1], v[0])
    O = {(3, 3, 3)}; st = [(3, 3, 3)]
    while st:
        v = st.pop()
        for g in (L, R, Li, Ri):
            u = g(v)
            if u not in O: O.add(u); st.append(u)
    O = sorted(O); ix = {v: i for i, v in enumerate(O)}
    return O, ix, np.array([ix[L(v)] for v in O]), np.array([ix[R(v)] for v in O])
# ---- O_81: the group, the torus, the honeycomb
O, ix, pL, pR = orbit(81); n = len(O)
G = PermutationGroup([Permutation(pL.tolist()), Permutation(pR.tolist())])
L2, R2 = pL[pL], pR[pR]
T = PermutationGroup([Permutation(L2.tolist()), Permutation(R2.tolist())])
r0 = ix[(3, 3, 3)]; r1 = int(pL[r0])
def apow(p, k):
    q = np.arange(n)
    for _ in range(k % 18): q = p[q]
    return q
L2a = [apow(L2, a) for a in range(18)]; R2b = [apow(R2, b) for b in range(18)]
pt = {(par, a, b): int(L2a[a][R2b[b][r]]) for par, r in ((0, r0), (1, r1)) for a in range(18) for b in range(18)}
bij = len(set(pt.values())) == n
rules = all(int(pL[pt[(0, a, b)]]) == pt[(1, (a + b) % 18, (-b) % 18)] and int(pR[pt[(0, a, b)]]) == pt[(1, (-a) % 18, (a + b) % 18)]
            and int(pL[pt[(1, a, b)]]) == pt[(0, (a + b + 1) % 18, (-b) % 18)] and int(pR[pt[(1, a, b)]]) == pt[(0, (-a) % 18, (a + b + 1) % 18)]
            for a in range(18) for b in range(18))
L18 = O[int(apow(L2, 9)[r0])]
print("DECISIVE: O_81: %d points, |G_81| = %d, <L^2, R^2> abelian %s of order %d, L^18 (3,3,3) = %s; honeycomb (par, a, b) -> "
      "L^2a R^2b r_par a bijection: %s, the four transition rules hold: %s" % (n, G.order(), T.is_abelian, T.order(), L18, bij, rules))
ok["honeycomb"] = n == 648 and G.order() == 1944 and T.is_abelian and T.order() == 324 and L18 == (3, 78, 78) and bij and rules
# ---- the Bloch shell
ks = [(1, 0), (1, 1), (0, 1), (-1, 0), (-1, -1), (0, -1)]
def Wsq(phi):
    M10 = np.zeros((6, 6), dtype=complex); M01 = np.zeros((6, 6), dtype=complex)
    for j, (q1, q2) in enumerate(ks):
        qL, qR = (q1, q1 - q2), (q2 - q1, q2)
        M10[ks.index(qL), j] += 1; M10[ks.index(qR), j] += 1
        s = 1 if CONTROL else -1
        M01[ks.index(qL), j] += cmath.exp(s * 1j * phi * q1); M01[ks.index(qR), j] += cmath.exp(-1j * phi * q2)
    return M01 @ M10
err = 0.0
for phi in [math.pi / M for M in (3, 9, 5, 25, 7)] + [0.37, 1.1]:
    got = np.poly(np.linalg.eigvals(Wsq(phi)))
    want = np.polymul(np.polymul([1, -1], [1, -1]), np.polymul(*([[1, -(1 + 4 * math.cos(phi)), 4]] * 2)))
    err = max(err, abs(got - want).max())
lam = max(math.sqrt(abs(m)) for m in np.linalg.eigvals(Wsq(math.pi / 9)))
w9 = (1 + 4 * math.cos(math.pi / 9)) / 2
print("DECISIVE: det(mu - W_+^2(phi)) = (mu - 1)^2 (mu^2 - (1 + 4 cos phi) mu + 4)^2 at phi = pi/M, M = 3, 9, 5, 25, 7 and two other "
      "angles: largest coefficient error %.1e; at M = 9 max sqrt|mu| = %.9f, sqrt(w_9 + sqrt(w_9^2 - 4)) = %.9f" % (_bnd(err, 1e-10), lam, math.sqrt(w9 + math.sqrt(w9 * w9 - 4))))
ok["bloch"] = err < 1e-10 and abs(lam - 1.915298165) < 1e-9 and abs(lam - math.sqrt(w9 + math.sqrt(w9 * w9 - 4))) < 1e-12
# ---- O_243: V_3, the normal-closure quotient, the omega-twisted L + R
V3 = lambda a, b, c: (a * (c * c - b * b), b * (a * a - c * c), c * (b * b - a * a))
v3 = sum(1 for a in (1, 2) for b in (1, 2) for c in (1, 2) if any(t % 3 for t in V3(a, b, c)))
O5, ix5, qL, qR = orbit(243); m = len(O5)
PL, PR = Permutation(qL.tolist()), Permutation(qR.tolist())
G5 = PermutationGroup([PL, PR])
NC = G5.normal_closure(PermutationGroup([(PR * PL) ** 3, (PL * PR ** -1) ** 3]))
norb = len(NC.orbits())
Dm = np.array([ix5[tuple((28 * t) % 243 for t in v)] for v in O5])
D3 = Dm[Dm[Dm]]
commute = np.array_equal(qL[Dm], Dm[qL]) and np.array_equal(qR[Dm], Dm[qR])
w = cmath.exp(2j * math.pi / 3)
seen = set(); cols = []
for v in range(m):
    if v in seen: continue
    o = [v, int(Dm[v]), int(Dm[Dm[v]])]; seen |= set(o)
    col = np.zeros(m, dtype=complex)
    for k, u in enumerate(o): col[u] += w ** k        # f(28 v) = omega f(v)
    cols.append(col / np.linalg.norm(col))
Q = sps.csc_matrix(np.array(cols).T)
A = sps.csc_matrix((np.ones(m), (qL, np.arange(m))), shape=(m, m)) + sps.csc_matrix((np.ones(m), (qR, np.arange(m))), shape=(m, m))
H = (Q.conj().T @ A @ Q).toarray()
rho = max(abs(np.linalg.eigvals(H))); sv = np.linalg.svd(H, compute_uv=False).max()
print("DECISIVE: V_3 = 0 mod 3 on {1,2}^3 (exceptions %d); O_243 (%d points) modulo the normal closure of <(LR)^3, (R^-1 L)^3>: %d orbits; "
      "the dilation v -> 28 v: order 3 on O_243 %s, commutes with L, R %s, %d classes; L + R on the omega-twisted sector: spectral radius "
      "%.7f, top singular value %.7f" % (v3, m, norb, np.array_equal(D3, np.arange(m)), commute, len(cols), rho, sv))
ok["mod243"] = v3 == 0 and norb == 648 and np.array_equal(D3, np.arange(m)) and commute and len(cols) == 1944 and rho < 1.915298 \
               and abs(rho - 1.5218737) < 1e-6
# ---- Markoff ratio, circulants, H_chiral
Cp = np.array([[0, 1, 0], [0, 0, 1], [1, 0, 0]], dtype=float)
avgC = lambda M_: sum(np.linalg.matrix_power(Cp, k) @ M_ @ np.linalg.matrix_power(Cp, -k) for k in range(3))
F = np.array([[w ** (q * a) for a in range(3)] for q in range(3)]) / math.sqrt(3)
def sector_eigs(M_):
    return [complex(F[q].conj() @ M_ @ F[q]) for q in range(3)]
S2 = lambda x, y, z: np.array([[1, 0, 1], [0, 1, 1], [z - 1, z - 1, x + y]], dtype=float)
def ratio(p):
    x, y, z = p
    Sa = sum(avgC(S2(*r)) for r in ((x, y, z), (y, z, x), (z, x, y))) / 3
    e = sector_eigs(Sa); return (e[0] / abs(e[1])).real, abs(abs(e[1]) - abs(e[2]))
nodes = [(3, 3, 3)]; p = (3, 3, 3)
for _ in range(25):
    p = (p[0], p[2], p[0] * p[2] - p[1]); nodes.append(p)
rat = [(sum(q), ratio(q)[0], (4 * sum(q) + 6) / (sum(q) + 6)) for q in nodes]
merr = max(abs(r - f) / f for s_, r, f in rat)
rng = np.random.default_rng(7)
circ = max(abs(abs(e[1]) - abs(e[2])) for e in (sector_eigs(avgC(rng.normal(size=(3, 3)))) for _ in range(20)))
JL = np.array([[1, 0, 0], [0, 0, 1], [3, -1, 3]], dtype=complex); JR = np.array([[0, 0, 1], [0, 1, 0], [-1, 3, 3]], dtype=complex)
K = JL + 1j * JR
Hc = avgC(K @ K.conj().T)
he = sorted(e.real for e in sector_eigs(Hc))
want_h = sorted([66, 30 + 7 * math.sqrt(3), 30 - 7 * math.sqrt(3)])
print("DECISIVE: S_cov ratio at (3,3,3) %.6f (14/5 = 2.8); along the L-ray (4s + 6)/(s + 6) to relative error %.1e, last %.9f; real circulant "
      "averages: q = 1, 2 moduli differ by at most %.1e over 20 random matrices; H_chiral at (3,3,3) sector eigenvalues %s against %s"
      % (rat[0][1], _bnd(merr, 1e-12), rat[-1][1], _bnd(circ, 1e-12), [round(x, 9) for x in he], [round(x, 9) for x in want_h]))
ok["markoff"] = abs(rat[0][1] - 2.8) < 1e-12 and merr < 1e-12 and abs(rat[-1][1] - 4) < 1e-6 and circ < 1e-12 \
                and max(abs(a - b) for a, b in zip(he, want_h)) < 1e-9
print("RESULT: %s" % ", ".join("%s %s" % (k, "holds" if v else "fails") for k, v in ok.items()))
sys.exit(0 if all(ok.values()) and not CONTROL else 1)
