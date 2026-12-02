#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0173 (refiling Q0154), recomputed exactly from the card's definitions. Standard library,
sympy and python-flint. My Q0154 script (sm2_Q0154_fixc.py), its flat parts unchanged, extended to the curved quotient
Q_216 = O_243 / K_27, which this card now constructs.

    python3 relays/claims/banking/code/sm2_Q0173_fixc.py            # every part
    python3 relays/claims/banking/code/sm2_Q0173_fixc.py --control  # Y_1 without its cusp terms: the flat and curved rows change, exit 1

The card's definitions, used as written: L, R, their inverses, C, sigma, X = C L C^-1 as maps on triples mod 3^k, composed
as (f o g)(u) = f(g(u)); O_{3^k} the orbit of (3, 3, 3) under L, R and their inverses; permutation matrices (P_M)_{M(u), u} = 1;
W_6, K_cusp = R^-1 o L^-1 o R o L and Y_1 as on the card; Fix(C) + B with Fix(C) in ascending index order. K_27 is
generated, on O_243, by g_1 = C o L^12 o C^-1 o L^-12 and g_2 = C o R^12 o C^-1 o R^-12; checked: its order (27), Z/9 x Z/3,
normal under L, R, C and sigma, free, 216 orbits of 27. Q_216 is the set of K_27-orbits indexed by ascending minimum
representative, with the induced maps M([u]) = [M(u)].
The Q0154 docstring follows.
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
print("DECISIVE: E1 |Fix(C)| = 3 on O_27, O_81, O_243, O_729 at (3 + m 3^(k-1)), diameters [4, 12, 24, 24]; Neumann bound on all 718 pairs of"
      " O_27 and O_81: %s" % ok["E1"])
print("DECISIVE: E2 (flat) conductances 32/33, 6988510688/10378932597, 130560/3339181 and O_81's screened value; Sigma_DN(6 I - Y_1)"
      " symmetric on O_27 and O_81 (c_1 = c_2): %s" % ok["E2"])
print("DECISIVE: E3 Sym^2((L R)^n) spectrum (phi^4n, 1, phi^-4n) and the four condition numbers; Cesaro top multiplicity 2 with the gap"
      " sum (phi^2k - phi^-2k)^2: %s" % ok["E3"])
print("DECISIVE: K_27, generated by the card's g_1 and g_2, has order 27 (Z/9 x Z/3), is normal under L, R, C, sigma and free, with 216 orbits"
      " of 27: %s; on Q_216 Fix(C) is [(3,3,3)], [(3,30,219)], [(3,57,192)] at indices [0, 13, 24], diameter 8, Neumann bound on all 215 pairs: %s"
      % (ok["K_27"], ok["Q_216 Fix, diameter, Neumann"]))
print("DECISIVE: on Q_216 the conductances are 177497/223284 and 1053323095740416/1152200181167724465: %s; Sigma_DN(6I - Y_1) is the card's"
      " asymmetric circulant with chiral vorticity 1093042274919803276/11143813408942530379, and Sigma_eff(10I - Y_1)'s directional ratio is"
      " the card's: %s" % (ok["Q_216 conductances"], ok["curved chirality"]))
print("NOT COMPUTED: the U(3) x U(|B|) scrambling, invariant by construction (Sigma -> U Sigma U^dag)")
good = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("ACCEPT: every exact claim reproduces, flat and curved" if good else "the checks do not reproduce: %s" % [k for k, v in ok.items() if not v]))
sys.exit(0 if good else 1)
