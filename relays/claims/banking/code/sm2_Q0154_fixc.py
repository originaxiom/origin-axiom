#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0154, the parts its definitions fix, recomputed exactly. Standard library, sympy and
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
def schur(M, op, mu):
    O = orbit(M); L, R, Li, Ri, C, Ci, X, Xi = maps(M); ix = {v: i for i, v in enumerate(O)}; n = len(O)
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
print("DECISIVE: E1 |Fix(C)| = 3 on O_27, O_81, O_243, O_729 at (3 + m 3^(k-1)), diameters [4, 12, 24, 24]; Neumann bound on all 718 pairs of"
      " O_27 and O_81: %s" % ok["E1"])
print("DECISIVE: E2 (flat) conductances 32/33, 6988510688/10378932597, 130560/3339181 and O_81's screened value; Sigma_DN(6 I - Y_1)"
      " symmetric on O_27 and O_81 (c_1 = c_2): %s" % ok["E2"])
print("DECISIVE: E3 Sym^2((L R)^n) spectrum (phi^4n, 1, phi^-4n) and the four condition numbers; Cesaro top multiplicity 2 with the gap"
      " sum (phi^2k - phi^-2k)^2: %s" % ok["E3"])
print("NOT COMPUTED: Q_216 = O_243 / K_27 (Fix, diameter 8, the 215 Green's pairs, conductances, curved chiral vorticity, the 20-fold"
      " asymmetry), which the card does not construct and main does not define; the U(3) x U(|B|) scrambling, invariant by construction")
good = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("RETURN: the defined parts hold; the Q_216 parts are not decidable from the card" if good else "the defined parts do not reproduce"))
sys.exit(0 if good else 1)
