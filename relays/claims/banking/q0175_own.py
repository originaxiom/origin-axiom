#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0175: an own recomputation from the claim card's definitions, sharing nothing
with the producer's code: O_81, G_81, T_18 and the honeycomb bijection; the Bloch matrix W_+^2(phi_M) and its
determinant; V_3 mod 3 and the normal closure's orbits on O_243; the omega-sector rate of P_L + P_R under the dilation
v -> 28 v on O_243 (this seat's reading); the Markoff ratio, the real circulant, and H_chiral at (3, 3, 3).
    python3 relays/claims/banking/q0175_own.py             the decisive run
    python3 relays/claims/banking/q0175_own.py --control   the failing control: L^2 in place of L in the honeycomb map
Exit 0 when the run computed (its findings are in the decisive lines); with --control, 1 when the card's outcome is lost."""
import sys
from collections import deque
import numpy as np
import mpmath as mp
import sympy as sp
from sympy.combinatorics import Permutation, PermutationGroup

ARGS = sys.argv[1:]
if ARGS not in ([], ["--control"]):
    print("usage: no argument, or --control"); sys.exit(2)
CONTROL = ARGS == ["--control"]
ok = True
mp.mp.dps = 35


def show(label, got, good):
    global ok
    print("DECISIVE: %s %s" % (label, got), flush=True)
    if not good:
        ok = False


def orbit(n):
    L = lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % n); R = lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % n)
    Li = lambda v: (v[0], (v[0] * v[1] - v[2]) % n, v[1]); Ri = lambda v: ((v[0] * v[1] - v[2]) % n, v[1], v[0])
    seen = {(3, 3, 3)}; dq = deque([(3, 3, 3)])
    while dq:
        v = dq.popleft()
        for f in (L, R, Li, Ri):
            u = f(v)
            if u not in seen:
                seen.add(u); dq.append(u)
    pts = sorted(seen); ix = {v: i for i, v in enumerate(pts)}
    return pts, ix, [ix[L(v)] for v in pts], [ix[R(v)] for v in pts]


def pw(p, e):
    out = list(range(len(p)))
    for _ in range(e):
        out = [p[i] for i in out]
    return out


# ---------------- O_81, G_81, T_18, the honeycomb ----------------
pts, ix, PL, PR = orbit(81)
G = PermutationGroup([Permutation(PL), Permutation(PR)])
L2, R2 = Permutation(pw(PL, 2)), Permutation(pw(PR, 2))
T = PermutationGroup([L2, R2])
abel = L2 * R2 == R2 * L2
L18, R18 = pw(PL, 18), pw(PR, 18)
o = ix[(3, 3, 3)]
show("O_81: points, |G_81|, |T_18|, T_18 abelian, orders of L^2 and R^2; L^18(3, 3, 3); L^18, R^18 commuting involutions",
     (len(pts), G.order(), T.order(), abel, L2.order(), R2.order(), pts[L18[o]],
      pw(L18, 2) == list(range(len(pts))) and pw(R18, 2) == list(range(len(pts))) and
      [L18[R18[i]] for i in range(len(pts))] == [R18[L18[i]] for i in range(len(pts))]),
     len(pts) == 648 and G.order() == 1944 and T.order() == 324 and abel and L2.order() == 18 and R2.order() == 18
     and pts[L18[o]] == (3, 78, 78))
Lh = pw(PL, 2) if CONTROL else PL
r = [o, Lh[o]]
L2a = [pw(PL, 2 * a) for a in range(18)]; R2b = [pw(PR, 2 * b) for b in range(18)]
point = {}
for par in (0, 1):
    for a in range(18):
        for b in range(18):
            point[(par, a, b)] = L2a[a][R2b[b][r[par]]]
bij = len(set(point.values())) == 648
form = bij and all(
    PL[point[(0, a, b)]] == point[(1, (a + b) % 18, (-b) % 18)] and PR[point[(0, a, b)]] == point[(1, (-a) % 18, (a + b) % 18)]
    and PL[point[(1, a, b)]] == point[(0, (a + b + 1) % 18, (-b) % 18)] and PR[point[(1, a, b)]] == point[(0, (-a) % 18, (a + b + 1) % 18)]
    for a in range(18) for b in range(18))
show("honeycomb: (par, a, b) -> L^(2a) R^(2b) r_par a bijection onto O_81; the card's four formulas for L and R", (bij, form), bij and form)

# ---------------- the Bloch matrix ----------------
ks = [(1, 0), (1, 1), (0, 1), (-1, 0), (-1, -1), (0, -1)]
kix = {q: i for i, q in enumerate(ks)}
def W2(phi):
    M10 = mp.zeros(6, 6); M01 = mp.zeros(6, 6)
    for j, (q1, q2) in enumerate(ks):
        qL, qR = (q1, q1 - q2), (q2 - q1, q2)
        M10[kix[qL], j] += 1; M10[kix[qR], j] += 1
        M01[kix[qL], j] += mp.exp(-1j * phi * q1); M01[kix[qR], j] += mp.exp(-1j * phi * q2)
    return M01 * M10
def charpoly(A):
    """coefficients of det(mu I - A), by Faddeev-LeVerrier"""
    n = A.rows; c = [mp.mpf(1)]; Mk = mp.zeros(n, n); I = mp.eye(n)
    for k in range(1, n + 1):
        Mk = A * Mk + c[-1] * I
        c.append(-sum((A * Mk)[i, i] for i in range(n)) / k)
    return c
errs = []
for M in range(3, 13):
    phi = mp.pi / M
    c = charpoly(W2(phi))
    w = 1 + 4 * mp.cos(phi)
    target = [1, -2, 1]
    q = [1, -w, 4]
    q2 = [sum(q[i] * q[k - i] for i in range(3) if 0 <= k - i < 3) for k in range(5)]
    tgt = [sum(target[i] * q2[k - i] for i in range(3) if 0 <= k - i < 5) for k in range(7)]
    errs.append(max(abs(a - b) for a, b in zip(c, tgt)))
phi9 = mp.pi / 9
w9 = (1 + 4 * mp.cos(phi9)) / 2
mus = mp.polyroots([1, -(1 + 4 * mp.cos(phi9)), 4])
lam9 = max(mp.sqrt(abs(m_)) for m_ in mus)
show("W_+^2(phi_M): max |coefficient error| of det(mu I - W) against (mu - 1)^2 (mu^2 - (1 + 4 cos phi) mu + 4)^2, M = 3..12; "
     "max sqrt|mu| at M = 9 and sqrt(w_9 + sqrt(w_9^2 - 4))", ("below 1e-30" if max(errs) < mp.mpf(10) ** -30 else mp.nstr(max(errs), 3),
     mp.nstr(lam9, 10), mp.nstr(mp.sqrt(w9 + mp.sqrt(w9 ** 2 - 4)), 10)),
     max(errs) < mp.mpf(10) ** -30 and abs(lam9 - mp.mpf("1.915298165")) < 5e-10)

# ---------------- V_3, the normal closure, the dilation sector ----------------
v3_zero = all(all(t % 3 == 0 for t in (a * (c * c - b * b), b * (a * a - c * c), c * (b * b - a * a)))
              for a in (1, 2) for b in (1, 2) for c in (1, 2))
pts5, ix5, PL5, PR5 = orbit(243)
N5 = len(pts5)
G5 = PermutationGroup([Permutation(PL5), Permutation(PR5)])
LR = Permutation(PL5) * Permutation(PR5)                         # sympy: p*q applies p first, then q
RiL = (~Permutation(PR5)) * Permutation(PL5)
h1 = Permutation(PR5) * Permutation(PL5)                          # the map L o R (R first)
h2 = Permutation(PL5) * (~Permutation(PR5))                       # the map R^-1 o L (L first)
NC = G5.normal_closure(PermutationGroup([h1 ** 3, h2 ** 3]))
norb = len(NC.orbits())
D = [ix5.get(tuple((28 * x) % 243 for x in v), -1) for v in pts5]
dil_ok = min(D) >= 0 and all(D[PL5[i]] == PL5[D[i]] and D[PR5[i]] == PR5[D[i]] for i in range(N5))
omega = np.exp(2j * np.pi / 3)
seen = np.zeros(N5, dtype=bool); cos_ = []
for i in range(N5):
    if not seen[i]:
        orb = [i, D[i], D[D[i]]]; seen[orb] = True; cos_.append(orb)
pos = {}
for c_, orb in enumerate(cos_):
    for t, v in enumerate(orb):
        pos[v] = (c_, t)
A = np.zeros((len(cos_), len(cos_)), dtype=complex)
for c_, orb in enumerate(cos_):                                   # f_c = sum_t omega^-t e_{D^t v}, D f_c = omega f_c
    for t, v in enumerate(orb):
        for P in (PL5, PR5):
            c2, t2 = pos[P[v]]
            A[c2, c_] += omega ** (-t) / omega ** (-t2) / 3
sv = np.linalg.svd(A, compute_uv=False)
rho = float(np.abs(np.linalg.eigvals(A)).max())
show("V_3 == 0 mod 3 on {1, 2}^3; |O_243|; orbits of the normal closure of <(LR)^3, (R^-1 L)^3> on O_243; dilation 28 keeps "
     "O_243 and commutes with L, R; its cosets; on the omega-sector, P_L + P_R's spectral radius and top singular value",
     (v3_zero, N5, norb, dil_ok, len(cos_), "%.7f" % rho, "%.7f" % sv[0]),
     v3_zero and N5 == 5832 and norb == 648 and dil_ok and len(cos_) == 1944 and abs(rho - 1.5218737) < 5e-7 and rho < 1.915298)

# ---------------- the Markoff ratio, the real circulant, H_chiral ----------------
x, y, z = sp.symbols("x y z")
Cp = sp.Matrix([[0, 1, 0], [0, 0, 1], [1, 0, 0]])
def S2(a, b, c):
    return sp.Matrix([[1, 0, 1], [0, 1, 1], [c - 1, c - 1, a + b]])
def cav(M):
    return sum((Cp ** m * M * Cp.inv() ** m for m in range(3)), sp.zeros(3, 3))
Savg = cav(S2(x, y, z)) + cav(S2(y, z, x)) + cav(S2(z, x, y))
w3 = sp.Rational(-1, 2) + sp.sqrt(3) * sp.I / 2
F = [sp.Matrix([1, w3 ** k, w3 ** (2 * k)]) for k in range(3)]
lam = [sp.simplify((F[k].H * Savg * F[k])[0] / 3) for k in range(3)]
s = x + y + z
ratio_ok = sp.simplify(lam[0] / lam[1] - (4 * s + 6) / (s + 6)) == 0
nodes, cur = [], (3, 3, 3)
for _ in range(6):
    a, b, c = cur
    nodes.append(sp.Rational(4 * (a + b + c) + 6, a + b + c + 6))
    a, b, c = sorted(cur)
    cur = (b, c, b * c - a)                                       # the Markoff move x^2 + y^2 + z^2 = xyz, outward
mono = all(nodes[i] < nodes[i + 1] for i in range(len(nodes) - 1)) and nodes[0] == sp.Rational(14, 5)
circ_ok = True
for seed in range(1, 6):
    Mr = sp.Matrix(3, 3, lambda i, j: ((seed * 7 + i * 5 + j * 3) ** 2) % 11 - 5)
    Hm = cav(Mr)
    e = [complex((F[k].H * Hm * F[k])[0] / 3) for k in range(3)]
    circ_ok &= abs(abs(e[1]) - abs(e[2])) < 1e-12
JL = sp.Matrix([[1, 0, 0], [0, 0, 1], [3, -1, 3]]); JR = sp.Matrix([[0, 0, 1], [0, 1, 0], [-1, 3, 3]])
Jc = JL + sp.I * JR
Hc = cav(Jc * Jc.H)
hev = sorted([sp.nsimplify(sp.simplify((F[k].H * Hc * F[k])[0] / 3)) for k in range(3)], key=lambda t: -float(t))
show("Markoff: neutral / charged of the rotation-averaged S_cov equals (4s + 6)/(s + 6) identically; along nodes from (3, 3, 3) "
     "it rises from 14/5 (limit 4); real circulants' q = 1, 2 moduli equal; H_chiral's sector eigenvalues at (3, 3, 3)",
     (ratio_ok, mono, circ_ok, [str(h) for h in hev]),
     ratio_ok and mono and circ_ok and hev == [66, 30 + 7 * sp.sqrt(3), 30 - 7 * sp.sqrt(3)])
sys.exit((1 if not ok else 0) if CONTROL else 0)
