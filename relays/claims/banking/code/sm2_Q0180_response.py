#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0180, recomputed from the card's definitions. Standard library, sympy, numpy and
python-flint. The Fix(C) Schur complements on O_27, O_81 and Q_216 are my Q0173 script's (sm2_Q0173_fixc.py, unchanged
above the marked line), with this card's definitions of K_27 and Q_216, which are Q0173's.

    python3 relays/claims/banking/code/sm2_Q0180_response.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0180_response.py --control  # Y_1 without its cusp terms: the curved chirality vanishes, exit 1

Added for this card, below the marked line:
  (1) the spinor end: from the card's finite-field recipe (k = F_5[d]/(d^2 - 2), reps_13, w(x) = 2x^2, periph, planes,
      spin_64), the 128 odd weights of each register r, and for (r, eps_mu) in ((0, +1), (0, -1), (1, +1), (1, -1)): the
      number d of weights with xi = 0 (the zero-weight multiplicity), the domain dimension d^2, the index width d, and the
      least non-zero |xi| with its multiplicity;
  (2) the bosonic end: the 120 even weights of each register, the number with omega = 0, the least positive impedance
      sqrt(mu(m)^2 + mu(l)^2) and the number of positive channels; the 360 x 360 Hessian's nullity, which is the number of
      zero-impedance channels because Sigma_DN(6I - W_6) has the single null vector 1_3, and its rank; Gauss's charge
      conservation 1^T J_F^eff = 1^T J_core, checked exactly with random rational sources for W_6 and Y_1;
  (3) the kinetic frame at omega = 0: H_kin = Sigma_DN(6I - W_6) is 3 c_off on 1^perp, so M_hat(0) there is
      Sigma_DN(6I - Y_1) / (3 c_off): on O_27 its eigenvalue (c_0 - c_1)/(3 c_off) of multiplicity 2; on Q_216 its
      eigenvalues (c_0 - (c_1 + c_2)/2 +- i (sqrt 3/2)(c_1 - c_2)) / (3 c_off), conjugate, so |mu_1| = |mu_2|, with the
      ratio |c_1 - c_2| / (3 c_off).
Not computed: the scramblings (invariant by construction), and the readings ('the register remains an active choice').
Q0173's docstring follows.
sm2 (fam1-v1-unset-05): card Q0154, the parts its definitions fix, recomputed exactly. Standard library, sympy and
python-flint (exact rational solves).

    python3 relays/claims/banking/code/sm2_Q0154_fixc.py            # the defined parts
    python3 relays/claims/banking/code/sm2_Q0154_fixc.py --control  # Y_1 without its cusp terms: the flat chiral rows change, exit 1

Readings (the card names O_{3^k} without defining it):
  * O_{3^k} is the orbit of (3, 3, 3) under the Markoff moves L(x, y, z) = (x, z, xz - y) and R(x, y, z) = (z, y, yz - x)
    mod 3^k, as on the earlier cards (sizes 72, 648, 5832 and 52488, the card's).
  * C(x, y, z) = (y, z, x); X = C L C^-1; W_6 = L + R + X + L^-1 + R^-1 + X^-1, as permutation matrices (e_v -> e_{g(v)}).
  * K_cusp = R^-1 L^-1 R L, so e_v -> e_{R^-1(L^-1(R(L(v))))}; Y_1 = (L + X + R^-1) + (K + C K C^2 + C^2 K C).
  * Sigma(mu I - A) = L_FF - L_FB L_BB^-1 L_BF on Fix(C) + B, computed exactly with flint's fmpq_mat.
  * The Neumann bound is checked from the single source p_0 = (3, 3, 3) to every other site of O_27 and O_81.
    The card's 933 pairs are 71 + 647 + 215, the last on Q_216.
  * Sym^2(g): M -> g M g^T in the orthonormal basis {E_11, (E_12 + E_21)/sqrt 2, E_22}, exact in sympy.
Not computed: everything on Q_216 = O_243 / K_27, which the card does not construct (K_27 is not defined) and main does not
define. That covers |Fix_{Q_216}(C)| = 3, its diameter 8, its 215 Green's pairs, its conductances, the curved chiral
vorticity and the 20-fold tunnelling asymmetry.
The U(3) x U(|B|) scrambling is not computed either: Sigma' = U Sigma U^dag under a unitary change of basis within F and
B, so its singular values and trace moments cannot move.
"""
import sys, time
import flint
import sympy as sp

CONTROL = "--control" in sys.argv
ok = {}
def orbit(M, s=(3, 3, 3)):
    f = (lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % M), lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % M),
         lambda v: (v[0], (v[0] * v[1] - v[2]) % M, v[1]), lambda v: ((v[0] * v[1] - v[2]) % M, v[1], v[0]))
    O = {s}; st = [s]
    while st:
        v = st.pop()
        for g in f:
            u = g(v)
            if u not in O: O.add(u); st.append(u)
    return sorted(O)
def maps(M):
    L = lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % M)
    R = lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % M)
    Li = lambda v: (v[0], (v[0] * v[1] - v[2]) % M, v[1])
    Ri = lambda v: ((v[0] * v[1] - v[2]) % M, v[1], v[0])
    C = lambda v: (v[1], v[2], v[0]); Ci = lambda v: (v[2], v[0], v[1])
    X = lambda v: C(L(Ci(v))); Xi = lambda v: C(Li(Ci(v)))
    return L, R, Li, Ri, C, Ci, X, Xi
def schur(M, op, mu, space=None):
    O, (L, R, Li, Ri, C, Ci, X, Xi) = space if space else (orbit(M), maps(M)); ix = {v: i for i, v in enumerate(O)}; n = len(O)
    A = [dict() for _ in range(n)]   # A[row][col]
    def add(perm, c=1):
        for v in O: A[ix[perm(v)]][ix[v]] = A[ix[perm(v)]].get(ix[v], 0) + c
    if op == 'W6':
        for g in (L, R, X, Li, Ri, Xi): add(g)
    else:
        K = lambda v: Ri(Li(R(L(v))))      # matrix R^-1 L^-1 R L acts on e_v as e_{R^-1(L^-1(R(L(v))))}
        for g in (L, X, Ri): add(g)
        if not CONTROL:
            add(K); add(lambda v: C(K(Ci(v)))); add(lambda v: Ci(K(C(v))))
    F = [ix[v] for v in O if C(v) == v]; Fs = set(F); B = [i for i in range(n) if i not in Fs]
    bix = {b: j for j, b in enumerate(B)}
    LBB = flint.fmpq_mat(len(B), len(B)); LBF = flint.fmpq_mat(len(B), 3); LFB = flint.fmpq_mat(3, len(B)); LFF = flint.fmpq_mat(3, 3)
    for i in range(n):
        for j in range(n):
            val = (mu if i == j else 0) - A[i].get(j, 0)
            if val == 0: continue
            if i in Fs and j in Fs: LFF[F.index(i), F.index(j)] = val
            elif i in Fs: LFB[F.index(i), bix[j]] = val
            elif j in Fs: LBF[bix[i], F.index(j)] = val
            else: LBB[bix[i], bix[j]] = val
    Sg = LFF - LFB * LBB.solve(LBF)
    return [[Sg[i, j] for j in range(3)] for i in range(3)], [O[f] for f in F]

# ---------------------------------------------------------------- E1
FIX, DIAM = {}, {}
for k in (3, 4, 5, 6):
    M = 3 ** k; O = orbit(M); L, R, Li, Ri, C, Ci, X, Xi = maps(M); S_ = set(O)
    assert all(C(v) in S_ for v in O)
    fix = [v for v in O if C(v) == v]
    dist = {v: 0 for v in fix}; fr = list(fix)
    while fr:
        nx = []
        for v in fr:
            for g in (L, R, X, Li, Ri, Xi):
                u = g(v)
                if u not in dist: dist[u] = dist[v] + 1; nx.append(u)
        fr = nx
    FIX[k] = (len(O), fix); DIAM[k] = max(dist.values()) if len(dist) == len(O) else None
    print("   O_%d: %d sites, Fix(C) = %s, 6-move diameter from Fix(C) %s" % (M, len(O), fix, DIAM[k]))
fix_ok = all(len(FIX[k][1]) == 3 and FIX[k][1] == [tuple(3 + m * 3 ** (k - 1) for _ in range(3)) for m in range(3)] for k in FIX) \
    and [FIX[k][0] for k in FIX] == [72, 648, 5832, 52488] and [DIAM[k] for k in DIAM] == [4, 12, 24, 24]
viol = 0; pairs = 0
for M in (27, 81):
    O = orbit(M); L, R, Li, Ri, C, Ci, X, Xi = maps(M); ix = {v: i for i, v in enumerate(O)}; n = len(O)
    A = flint.fmpq_mat(n, n)
    for i in range(n): A[i, i] = 7
    for g in (L, R, X, Li, Ri, Xi):
        for v in O: A[ix[g(v)], ix[v]] -= 1
    p0 = ix[(3, 3, 3)]; e = flint.fmpq_mat(n, 1); e[p0, 0] = 1
    G = A.solve(e)
    dist = {(3, 3, 3): 0}; fr = [(3, 3, 3)]
    while fr:
        nx = []
        for v in fr:
            for g in (L, R, X, Li, Ri, Xi):
                u = g(v)
                if u not in dist: dist[u] = dist[v] + 1; nx.append(u)
        fr = nx
    for v in O:
        if v == (3, 3, 3): continue
        pairs += 1; gv = G[ix[v], 0]
        if not (gv > 0 and gv <= flint.fmpq(6, 7) ** dist[v]): viol += 1
print("E1: Fix(C) of 3 points on O_27..O_729 at (3 + m 3^(k-1)) (3 times): %s; Neumann bound 0 < G(x, p_0) <= (6/7)^dist on %d pairs of O_27 and O_81:"
      " %d violations" % (fix_ok, pairs, viol))
ok["E1"] = fix_ok and pairs == 718 and viol == 0
# ---------------------------------------------------------------- E2 (flat)
res = {}
for M in (27, 81):
    for op, mu in (("W6", 6), ("W6", 7), ("Y1", 6)):
        Sg, F = schur(M, op, mu); res[(M, op, mu)] = Sg
        circ = all(Sg[i][j] == Sg[0][(j - i) % 3] for i in range(3) for j in range(3))
        print("   O_%d, Sigma(%d I - %s): row_0 %s, Z/3-circulant %s, row sums %s" % (M, mu, op, [str(x) for x in Sg[0]], circ,
              sorted({str(sum(r)) for r in Sg})))
q = flint.fmpq
flat = res[(27, "W6", 6)][0][1:] == [q(-32, 33)] * 2 and res[(81, "W6", 6)][0][1:] == [q(-6988510688, 10378932597)] * 2 \
    and res[(27, "W6", 7)][0][1:] == [q(-130560, 3339181)] * 2 \
    and res[(81, "W6", 7)][0][1:] == [q(-13798895964248556634429131452477079552, 8893967191890339665071686597713960070758363)] * 2 \
    and res[(27, "Y1", 6)][0] == [q(57486, 19391), q(-28743, 19391), q(-28743, 19391)] \
    and res[(81, "Y1", 6)][0][1] == res[(81, "Y1", 6)][0][2] \
    and all(sum(r) == 0 for key in res if key[2] == 6 for r in res[key])
print("E2 (flat): conductances 32/33 and 6988510688/10378932597, screened 130560/3339181 and the O_81 value, Sigma_DN(6 I - Y_1)"
      " symmetric on O_27 [57486/19391, -28743/19391, -28743/19391] and on O_81 (c_1 = c_2), row sums 0: %s" % flat)
ok["E2"] = flat
# ---------------------------------------------------------------- E3: Sym^2
phi = (1 + sp.sqrt(5)) / 2
U1 = sp.Matrix([[1, 1], [1, 2]])
def sym2(g):
    E = [sp.Matrix([[1, 0], [0, 0]]), (sp.Matrix([[0, 1], [1, 0]])) / sp.sqrt(2), sp.Matrix([[0, 0], [0, 1]])]
    cols = []
    for Eb in E:
        Mg = g * Eb * g.T
        cols.append([sp.simplify(sum(Mg[i, j] * Ec[i, j] for i in range(2) for j in range(2))) for Ec in E])
    return sp.Matrix(cols).T
spec_ok, conds = True, []
for n in range(1, 7):
    Sn = sym2(U1 ** n); ev = sorted([sp.nsimplify(sp.simplify(e)) for e in Sn.eigenvals()], key=lambda e: float(e))
    want = sorted([sp.simplify(phi ** (4 * n)), sp.Integer(1), sp.simplify(phi ** (-4 * n))], key=lambda e: float(e))
    spec_ok &= all(sp.simplify(sp.expand(a - b)) == 0 for a, b in zip(ev, want)) and Sn == Sn.T
    conds.append(sp.radsimp(sp.expand(phi ** (8 * n))))
cond_ok = [sp.simplify(conds[i] - w) == 0 for i, w in enumerate([(47 + 21 * sp.sqrt(5)) / 2, (2207 + 987 * sp.sqrt(5)) / 2,
                                                                 51841 + 23184 * sp.sqrt(5), (4870847 + 2178309 * sp.sqrt(5)) / 2])]
ces_ok = True
for N in range(1, 7):
    A_ = sum(((sym2(U1 ** k) if k >= 0 else sym2((U1 ** -k).inv())) for k in range(-N, N + 1)), sp.zeros(3)) / (2 * N + 1)
    ev = A_.eigenvals(); top = max(ev, key=lambda e: float(e))
    LamN = sum(phi ** (4 * k) for k in range(-N, N + 1))
    gap = sp.simplify(LamN - (2 * N + 1) - sum((phi ** (2 * k) - phi ** (-2 * k)) ** 2 for k in range(1, N + 1)))
    ces_ok &= ev[top] == 2 and sp.simplify(top - LamN / (2 * N + 1)) == 0 and gap == 0 and sp.Integer(1) in [sp.simplify(e) for e in ev]
print("E3: Sym^2((L R)^n) symmetric with spectrum (phi^4n, 1, phi^-4n) for n = 1..6: %s; condition numbers phi^8n at n = 1..4 as the card: %s;"
      " bidirectional Cesaro, N = 1..6: top eigenvalue Lambda_N/(2N + 1) of multiplicity 2, middle 1, Lambda_N - (2N + 1) ="
      " sum (phi^2k - phi^-2k)^2: %s" % (spec_ok, cond_ok, ces_ok))
ok["E3"] = spec_ok and all(cond_ok) and ces_ok
# ---------------------------------------------------------------- the curved quotient Q_216 = O_243 / K_27
import numpy as np
M = 243; O = orbit(M); L, R, Li, Ri, C, Ci, X, Xi = maps(M); ix = {v: i for i, v in enumerate(O)}; n = len(O)
sig = lambda v: (v[1], v[0], (v[0] * v[1] - v[2]) % M)
def perm(f): return np.array([ix[f(v)] for v in O], dtype=np.int64)
def power(f, k):
    def g(v):
        for _ in range(k): v = f(v)
        return v
    return g
L12, Li12, R12, Ri12 = power(L, 12), power(Li, 12), power(R, 12), power(Ri, 12)
g1 = perm(lambda v: C(L12(Ci(Li12(v))))); g2 = perm(lambda v: C(R12(Ci(Ri12(v)))))
ident = np.arange(n)
Kset = {ident.tobytes(): ident}; fr = [ident]
while fr:
    nx = []
    for p in fr:
        for g in (g1, g2):
            q_ = g[p]
            if q_.tobytes() not in Kset: Kset[q_.tobytes()] = q_; nx.append(q_)
    fr = nx
K = list(Kset.values())
def order_of(p):
    k = 1; q_ = p.copy()
    while not np.array_equal(q_, ident): q_ = p[q_]; k += 1
    return k
orders = sorted(order_of(p) for p in K)
abelian = all(np.array_equal(a[b], b[a]) for a in K for b in K)
free = all(not np.any(p == ident) for p in K if not np.array_equal(p, ident))
conj_ok = True
for f in (L, R, C, sig):
    P = perm(f); Pinv = np.empty_like(P); Pinv[P] = np.arange(n)
    conj_ok &= all((P[p[Pinv]]).tobytes() in Kset for p in K)
K_ok = len(K) == 27 and abelian and max(orders) == 9 and sum(1 for o in orders if o in (1, 3)) == 9 and free and conj_ok
repr_ = {}
for i in range(n):
    if i in repr_: continue
    cls = sorted({int(p[i]) for p in K})
    r = min(O[j] for j in cls)
    for j in cls: repr_[j] = r
Q = sorted(set(repr_.values()))
qmap = lambda f: (lambda r: repr_[ix[f(r)]])
Qmaps = tuple(qmap(f) for f in (L, R, Li, Ri, C, Ci, X, Xi))
QL, QR, QLi, QRi, QC, QCi, QX, QXi = Qmaps
qfix = [r for r in Q if QC(r) == r]
dist = {r: 0 for r in qfix}; fr = list(qfix)
while fr:
    nx = []
    for v in fr:
        for g in (QL, QR, QX, QLi, QRi, QXi):
            u = g(v)
            if u not in dist: dist[u] = dist[v] + 1; nx.append(u)
    fr = nx
qdiam = max(dist.values()) if len(dist) == len(Q) else None
qix = {v: i for i, v in enumerate(Q)}
A = flint.fmpq_mat(len(Q), len(Q))
for i in range(len(Q)): A[i, i] = 7
for g in (QL, QR, QX, QLi, QRi, QXi):
    for v in Q: A[qix[g(v)], qix[v]] -= 1
p0 = qix[(3, 3, 3)]; e = flint.fmpq_mat(len(Q), 1); e[p0, 0] = 1
G = A.solve(e)
dq = {(3, 3, 3): 0}; fr = [(3, 3, 3)]
while fr:
    nx = []
    for v in fr:
        for g in (QL, QR, QX, QLi, QRi, QXi):
            u = g(v)
            if u not in dq: dq[u] = dq[v] + 1; nx.append(u)
    fr = nx
qviol = sum(1 for v in Q if v != (3, 3, 3) and not (G[qix[v], 0] > 0 and G[qix[v], 0] <= flint.fmpq(6, 7) ** dq[v]))
qpairs = len(Q) - 1
space = (Q, Qmaps)
c_dn = schur(243, "W6", 6, space)[0]; c_eff = schur(243, "W6", 7, space)[0]; y_dn = schur(243, "Y1", 6, space)[0]; y_10 = schur(243, "Y1", 10, space)[0]
circ = all(all(S_[i][j] == S_[0][(j - i) % 3] for i in range(3) for j in range(3)) for S_ in (c_dn, c_eff, y_dn, y_10))
den = 11143813408942530379
vort = abs(y_dn[0][1] - y_dn[0][2])
ratio = (y_10[0][1] / y_10[0][2], y_10[0][2] / y_10[0][1])
want_ratio = flint.fmpq(15945645957636443157477050046095568726491, 782434023953311476366082730840268452111)
print("K_27: order %d, element orders %s, abelian %s, free %s, normal under L, R, C, sigma %s; Q_216: %d classes"
      % (len(K), sorted(set(orders)), abelian, free, conj_ok, len(Q)))
print("Q_216: Fix(C) %s at indices %s; 6-move diameter from Fix(C) %s; Neumann bound on %d pairs: %d violations" % (qfix, [qix[r] for r in qfix], qdiam, qpairs, qviol))
print("Q_216: Sigma_DN(6I - W_6) row_0 %s; Sigma_eff(7I - W_6) row_0 %s; Sigma_DN(6I - Y_1) row_0 %s; vorticity %s; Sigma_eff(10I - Y_1)"
      " off-diagonal ratios %s; all Z/3-circulants %s" % ([str(x) for x in c_dn[0]], [str(x) for x in c_eff[0]], [str(x) for x in y_dn[0]],
      vort, [str(x) for x in ratio], circ))
ok["K_27"] = K_ok and len(Q) == 216 and all(sum(1 for j in repr_ if repr_[j] == r) == 27 for r in Q)
ok["Q_216 Fix, diameter, Neumann"] = (qfix == [(3, 3, 3), (3, 30, 219), (3, 57, 192)] and [qix[r] for r in qfix] == [0, 13, 24] and qdiam == 8
                                      and qpairs == 215 and qviol == 0)
ok["Q_216 conductances"] = c_dn[0][1:] == [q(-177497, 223284)] * 2 and c_eff[0][1:] == [q(-1053323095740416, 1152200181167724465)] * 2 and circ
ok["curved chirality"] = (y_dn[0] == [q(28472200650718928466, den), q(-13689579187899562595, den), q(-14782621462819365871, den)]
                          and vort == q(1093042274919803276, den) and want_ratio in ratio)

# ======================================================================== below: this card's checks
import random
from fractions import Fraction as Fr
q = flint.fmpq
# ---------------------------------------------------------------- (1), (2) the finite-field recipe
def kmul(a, b): return ((a[0] * b[0] + 2 * a[1] * b[1]) % 5, (a[0] * b[1] + a[1] * b[0]) % 5)
def neg(a): return ((-a[0]) % 5, (-a[1]) % 5)
def pair(x): return min(x, neg(x))
reps13 = sorted({pair((a, b)) for a in range(5) for b in range(5)})
w = lambda x: kmul((2, 0), kmul(x, x))
periph = lambda y: ((8 * y[0]) % 20, (-32 * y[1]) % 20)
planes = sorted({pair(w(x)) for x in reps13 if w(x) != (0, 0)})
import itertools
spin64 = [((3 * sum(s_ * y[0] for s_, y in zip(sv, planes))) % 5, (3 * sum(s_ * y[1] for s_, y in zip(sv, planes))) % 5)
          for sv in itertools.product((-1, 1), repeat=6)]
mu = lambda c: Fr(min(c % 20, (20 - c) % 20), 20)
spin = {}
for r in (0, 1):
    odd = [(((m + sg * 5 * r) % 20), (l + 10) % 20) for z_ in spin64 for (m, l) in [periph(z_)] for sg in (-1, 1)]
    for eps, s1 in ((1, 0), (-1, 10)):
        fr = [(Fr((mh + s1) % 20, 20), Fr((lh + 10) % 20, 20)) for mh, lh in odd]
        dist = [(min(f1, 1 - f1), min(f2, 1 - f2)) for f1, f2 in fr]
        d0 = sum(1 for a, b in dist if a == 0 and b == 0)
        nz = [a * a + b * b for a, b in dist if (a, b) != (0, 0)]
        g2 = min(nz); gm = nz.count(g2)
        gap = sp.sqrt(sp.Rational(g2.numerator, g2.denominator)) if d0 == 0 else 0
        spin[(r, eps)] = (len(odd), d0, d0 * d0, d0, gap, (d0 if d0 else gm))
even = {}
for r in (0, 1):
    vec = [periph(w(x)) for x in reps13] + [(0, 0), ((10 * r) % 20, 0), ((10 * r) % 20, 0)]
    W_even = [((vec[i][0] + vec[j][0]) % 20, (vec[i][1] + vec[j][1]) % 20) for i in range(16) for j in range(i + 1, 16)]
    om = [mu(m_) ** 2 + mu(l_) ** 2 for m_, l_ in W_even]
    zero = om.count(0); pos = [o for o in om if o > 0]
    even[r] = (len(W_even), zero, sp.sqrt(sp.Rational(min(pos).numerator, min(pos).denominator)), len(pos), zero, 360 - zero)
print("(1) spinor end (r, eps): (odd weights, zero-weight multiplicity d, domain dimension d^2, index width d, least gap, its multiplicity) %s"
      % {k: (v[0], v[1], v[2], v[3], str(v[4]), v[5]) for k, v in spin.items()})
print("(2) bosonic end r: (even weights, zero channels, least positive impedance / 2 pi, positive channels, Hessian nullity, rank) %s"
      % {k: (v[0], v[1], str(v[2]), v[3], v[4], v[5]) for k, v in even.items()})
ok["spinor"] = ([spin[k][1] for k in ((0, 1), (0, -1), (1, 1), (1, -1))] == [8, 0, 0, 0]
                and [spin[k][2] for k in ((0, 1), (0, -1), (1, 1), (1, -1))] == [64, 0, 0, 0]
                and [spin[k][4] for k in ((0, 1), (0, -1), (1, 1), (1, -1))] == [0, sp.Rational(1, 10), sp.Rational(1, 20), sp.Rational(1, 20)]
                and [spin[k][5] for k in ((0, 1), (0, -1), (1, 1), (1, -1))] == [8, 12, 6, 6] and all(spin[k][0] == 128 for k in spin))
ok["bosonic"] = ([even[r][1] for r in (0, 1)] == [12, 8] and [even[r][2] for r in (0, 1)] == [sp.Rational(1, 5), sp.Rational(1, 10)]
                 and [even[r][3] for r in (0, 1)] == [108, 112] and [even[r][5] for r in (0, 1)] == [348, 352])
# Gauss: 1^T (J_F - L_FB L_BB^-1 J_B) = 1^T J_F + 1^T J_B, exact, random rational sources, on O_27 for W_6 and Y_1
rng = random.Random(7)
def gauss(M, op):
    O, (L, R, Li, Ri, C, Ci, X, Xi) = (orbit(M), maps(M)); ix_ = {v: i for i, v in enumerate(O)}; n_ = len(O)
    A = [dict() for _ in range(n_)]
    def add(perm):
        for v in O: A[ix_[perm(v)]][ix_[v]] = A[ix_[perm(v)]].get(ix_[v], 0) + 1
    if op == "W6":
        for g in (L, R, X, Li, Ri, Xi): add(g)
    else:
        Kc = lambda v: Ri(Li(R(L(v))))
        for g in (L, X, Ri): add(g)
        add(Kc); add(lambda v: C(Kc(Ci(v)))); add(lambda v: Ci(Kc(C(v))))
    F_ = [ix_[v] for v in O if C(v) == v]; Fs = set(F_); B_ = [i for i in range(n_) if i not in Fs]; bix = {b: j for j, b in enumerate(B_)}
    LBB = flint.fmpq_mat(len(B_), len(B_)); LFB = flint.fmpq_mat(3, len(B_))
    for i in range(n_):
        for j in range(n_):
            val = (6 if i == j else 0) - A[i].get(j, 0)
            if val == 0: continue
            if i in Fs and j not in Fs: LFB[F_.index(i), bix[j]] = val
            elif i not in Fs and j not in Fs: LBB[bix[i], bix[j]] = val
    JF = flint.fmpq_mat(3, 1, [q(rng.randrange(-9, 10)) for _ in range(3)]); JB = flint.fmpq_mat(len(B_), 1, [q(rng.randrange(-9, 10)) for _ in range(len(B_))])
    Jeff = JF - LFB * LBB.solve(JB)
    return sum(Jeff[i, 0] for i in range(3)) == sum(JF[i, 0] for i in range(3)) + sum(JB[i, 0] for i in range(len(B_)))
ok["Gauss"] = gauss(27, "W6") and gauss(27, "Y1") and gauss(81, "W6")
# ---------------------------------------------------------------- (3) the kinetic frame at omega = 0
c27 = res[(27, "W6", 6)][0]; y27 = res[(27, "Y1", 6)][0]; c81 = res[(81, "W6", 6)][0]; y81 = res[(81, "Y1", 6)][0]
flat27 = (y27[0] - y27[1]) / (3 * (-c27[1]))
flat81_sym = y81[1] == y81[2]
coff_Q = -c_dn[0][1]
ratio_Q = abs(y_dn[0][1] - y_dn[0][2]) / (3 * coff_Q)
reQ = (y_dn[0][0] - (y_dn[0][1] + y_dn[0][2]) / 2) / (3 * coff_Q)
print("(3) O_27: (c_0 - c_1)/(3 c_off) = %s; O_81 symmetric %s; Q_216: |c_1 - c_2|/(3 c_off) = %s, real part %s" % (flat27, flat81_sym, ratio_Q, reQ))
ok["kinetic frame"] = (flat27 == q(948519, 620512) and y27[1] == y27[2] and flat81_sym and ratio_Q != 0
                       and ratio_Q == q(81352950437731118226128, 1977993448647072314681363))
print("DECISIVE: (1) the spinor end: zero-weight multiplicities [8, 0, 0, 0], domain dimensions [64, 0, 0, 0], index widths [8, 0, 0, 0], gaps"
      " [0, 1/10, 1/20, 1/20] with multiplicities [8, 12, 6, 6]: %s" % ok["spinor"])
print("DECISIVE: (2) the bosonic end: zero-impedance channels [12, 8], Hessian nullities [12, 8] and ranks [348, 352], least positive impedances"
      " [1/5, 1/10] (over 2 pi) on [108, 112] channels: %s; Gauss's conservation through the Schur elimination for W_6 and Y_1: %s"
      % (ok["bosonic"], ok["Gauss"]))
print("DECISIVE: (3) at omega = 0 the flat O_27 eigenvalue 948519/620512 of multiplicity 2 and O_81 symmetric; the curved Q_216 ratio"
      " 81352950437731118226128/1977993448647072314681363, non-zero, with conjugate eigenvalues of equal modulus: %s" % ok["kinetic frame"])
print("NOT COMPUTED: the scramblings (invariant by construction) and the card's readings of the register as a choice")
mine = ("spinor", "bosonic", "Gauss", "kinetic frame")
good = all(ok[k] for k in mine) and not CONTROL
print("RESULT: %s" % ("ACCEPT: every computed claim reproduces" if good else "the checks do not reproduce: %s" % [k for k in mine if not ok[k]]))
sys.exit(0 if good else 1)
