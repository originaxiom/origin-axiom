"""sm2 (fam1-v1-unset-05): card Q0211 (the refile of Q0133), recomputed from the card's definitions alone by my own Q0133 code
(sympy, Fractions, numpy, standard library), with the explicit N-only torus element added.
Run: python3 relays/claims/banking/code/sm2_Q0211_e6.py [--control]
Control: eta taken as (3 chi + 5 psi)/4 (the sign of psi flipped)."""
import sys, itertools
from fractions import Fraction as F
import numpy as np
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
CTRL = '--control' in sys.argv
ok = {}
A = sp.zeros(6, 6)
for i in range(6): A[i, i] = 2
for (i, j) in [(1, 3), (3, 4), (4, 2), (4, 5), (5, 6)]: A[i - 1, j - 1] = A[j - 1, i - 1] = -1
# roots: Weyl reflections of the simple roots (coordinates in the simple-root basis)
def refl(c, i): d = sum(c[j] * A[j, i] for j in range(6)); c = list(c); c[i] -= d; return tuple(c)
roots = {tuple(int(k == i) for k in range(6)) for i in range(6)}; fr = list(roots)
while fr:
    nx = []
    for c in fr:
        for i in range(6):
            r = refl(c, i)
            if r not in roots: roots.add(r); nx.append(r)
    fr = nx
# the 27: string lowering from (1, 0, 0, 0, 0, 0) in Dynkin labels
W27 = {(1, 0, 0, 0, 0, 0)}; fr = list(W27)
while fr:
    nx = []
    for mu in fr:
        for i in range(6):
            if mu[i] > 0:
                for k in range(1, mu[i] + 1):
                    nu = tuple(mu[j] - k * A[i, j] for j in range(6))
                    if nu not in W27: W27.add(nu); nx.append(nu)
    fr = nx
W27 = sorted(W27)
pair = lambda mu, x: sum(F(int(mu[i])) * F(x[i]) for i in range(6))
Ai = A.inv()
psi = tuple(F(int(sp.Rational(3) * Ai[i, 0].p), int(Ai[i, 0].q)) for i in range(6))
psi_vals = sorted({pair(m, psi) for m in W27})
wN = [m for m in W27 if pair(m, psi) == 4]
su5 = [2, 3, 4, 5]                               # nodes 3..6, 0-indexed
wnu = [m for m in W27 if pair(m, psi) == 1 and all(m[j] == 0 for j in su5)]
# chi: chi_1 = 0, (A chi)_j = 0 for j in 3..6, chi(w_nu^c) = -5
c = sp.symbols('c0:6'); eqs = [c[0]] + [sum(A[j, k] * c[k] for k in range(6)) for j in su5]
sol = sp.solve(eqs + [sum(wnu[0][i] * c[i] for i in range(6)) + 5], c, dict=True)
chi = tuple(F(str(sol[0][c[i]])) for i in range(6)) if len(sol) == 1 and all(c[i] in sol[0] for i in range(6)) else None
sm = [2, 4, 5]                                   # nodes 3, 5, 6
wec = [m for m in W27 if pair(m, psi) == 1 and chi and pair(m, chi) == -1 and all(m[j] == 0 for j in sm)]
eqY = [c[0], c[1]] + [sum(A[j, k] * c[k] for k in range(6)) for j in sm] + [sum(wec[0][i] * c[i] for i in range(6)) - 1]
solY = sp.solve(eqY, c, dict=True)
Y = tuple(F(str(solY[0][c[i]])) for i in range(6)) if len(solY) == 1 and all(c[i] in solY[0] for i in range(6)) else None
eta = tuple((3 * chi[i] + (5 if CTRL else -5) * psi[i]) / 4 for i in range(6))
want = dict(psi=(4, 3, 5, 6, 4, 2), chi=(0, 5, 3, 6, 4, 2), Y=(0, 0, F(-1, 2), -1, F(-2, 3), F(-1, 3)), eta=(-5, 0, -4, -3, -2, -1))
vecs_ok = (psi == tuple(map(F, want['psi'])) and chi == tuple(map(F, want['chi'])) and Y == tuple(map(F, want['Y'])) and eta == tuple(map(F, want['eta'])))
wts_ok = (wN == [(1, 0, 0, 0, 0, 0)] and wnu == [(1, -1, 0, 0, 0, 0)] and wec == [(1, 1, 0, -1, 0, 0)])
print('DECISIVE: E_6: %d roots, %d weights; psi = %s with values %s on the 27; chi = %s; Y = %s; eta = %s; w_N, w_nu^c, w_e^c = %s, %s, %s; all as the card states: %s'
      % (len(roots), len(W27), [str(x) for x in psi], [str(v) for v in psi_vals], [str(x) for x in chi], [str(x) for x in Y], [str(x) for x in eta], wN, wnu, wec, vecs_ok and wts_ok))
ok['vectors'] = len(roots) == 72 and len(W27) == 27 and psi_vals == [-2, 1, 4] and vecs_ok and wts_ok
# the multiplet table
from collections import Counter
tab = Counter((6 * pair(m, Y), pair(m, psi), pair(m, chi), pair(m, eta)) for m in W27)
card_tab = {'Q': ((1, 1, -1, -2), 6), 'u^c': ((-4, 1, -1, -2), 3), 'e^c': ((6, 1, -1, -2), 1), 'd^c': ((2, 1, 3, 1), 3), 'L': ((-3, 1, 3, 1), 2),
            'nu^c': ((0, 1, -5, -5), 1), 'H_u': ((3, -2, 2, 4), 2), 'D': ((-2, -2, 2, 4), 3), 'H_d': ((-3, -2, -2, 1), 2), 'Dbar': ((2, -2, -2, 1), 3), 'N': ((0, 4, 0, -5), 1)}
tab_ok = dict(tab) == {tuple(map(F, v[0])): v[1] for v in card_tab.values()}
etaY = tuple(eta[i] / 5 - (F(3, 5) * Y[i] - (F(1, 2) if i == 2 else 0)) for i in range(6))
print('DECISIVE: the 27 by (6Y, psi, chi, eta) equals the card\'s 11 multiplets with their dimensions: %s; eta(nu^c) = %s, eta(N) = %s; eta/5 - ((3/5) Y - e_3/2) = %s'
      % (tab_ok, pair(wnu[0], eta), pair(wN[0], eta), [str(x) for x in etaY]))
ok['table'] = tab_ok and pair(wnu[0], eta) == -5 == pair(wN[0], eta) and etaY == (-1, 0, 0, 0, 0, 0)
mult = {nm: [m for m in W27 if (6 * pair(m, Y), pair(m, psi), pair(m, chi)) == tuple(map(F, v[0][:3]))] for nm, v in card_tab.items()}   # (6Y, psi, chi) fix each multiplet
# ---------- Smith-form residuals ----------
def snf_order(Mm):
    D = smith_normal_form(sp.Matrix(Mm), domain=sp.ZZ); p = 1
    for i in range(min(D.shape)):
        if D[i, i] != 0: p *= abs(D[i, i])
    return int(p)
def int_kernel_basis(n):
    """a basis of {x in Z^6 : n . x = 0} by unimodular column operations"""
    n = [int(v) for v in n]; U = [[int(i == j) for j in range(6)] for i in range(6)]
    while sum(1 for v in n if v != 0) > 1:
        i = min((k for k in range(6) if n[k] != 0), key=lambda k: abs(n[k]))
        for j in range(6):
            if j != i and n[j] != 0:
                q = n[j] // n[i]; n[j] -= q * n[i]
                for r in range(6): U[r][j] -= q * U[r][i]
    piv = next(k for k in range(6) if n[k] != 0)
    return [[U[r][j] for r in range(6)] for j in range(6) if j != piv]
V5 = [tuple(int(k == 2) for k in range(6)), tuple(int(k == 4) for k in range(6)), tuple(int(k == 5) for k in range(6)), Y, eta]
Mv = sp.Matrix([[sp.Rational(x.numerator, x.denominator) for x in v] for v in V5])
ann = Mv.nullspace()
annv = ann[0].T * sp.ilcm(*[e.q for e in ann[0]]) if len(ann) == 1 else None
B5 = int_kernel_basis(list(annv)) if annv is not None else None
resid = {}
for nm, Wset in (('nu^c', [wnu[0]]), ('N', [wN[0]]), ('both', [wnu[0], wN[0]])):
    WT = sp.Matrix([list(w) for w in Wset]).T          # 6 x m
    resid[nm] = (snf_order(sp.Matrix(B5) * WT), snf_order(sp.eye(6) * WT))
print('DECISIVE: Smith-form residual orders (V_5, R^6) for {nu^c}, {N}, {nu^c, N}: %s; V_5 has codimension %d' % (resid, 6 - Mv.rank()))
ok['residual'] = all(v == (1, 1) for v in resid.values()) and Mv.rank() == 5
# ---------- matter parity ----------
Mu = sp.Matrix([list(m) for m in W27]); lat_ok = snf_order(Mu) == 1      # the 27 span Z^6, so exp(2 pi i x) = 1 exactly on Z^6
same_LHd = all(pair(mult['L'][0], v) == pair(mult['H_d'][0], v) for v in V5)
plus = ['H_u', 'H_d']; minus = ['Q', 'u^c', 'd^c', 'L', 'e^c']
SOLS = {}
def parity_count(vev):
    rows, rhs = [], []
    for nm in plus + vev:
        for m in mult[nm]: rows.append(list(m)); rhs.append(0)
    for nm in minus:
        for m in mult[nm]: rows.append(list(m)); rhs.append(1)          # in halves
    for j in sm: rows.append([int(A[j, k]) for k in range(6)]); rhs.append(0)
    R_ = np.array(rows, dtype=np.int64); b_ = np.array(rhs, dtype=np.int64)
    Dd = max(abs(int(x)) for x in smith_normal_form(sp.Matrix(rows), domain=sp.ZZ).diagonal()) * 2
    n_ = 0
    for xs in itertools.product(range(Dd), repeat=6):
        v = R_ @ np.array(xs, dtype=np.int64)                             # x = xs / Dd
        if np.all((2 * v - b_ * Dd) % (2 * Dd) == 0): n_ += 1; SOLS.setdefault(tuple(vev), []).append(tuple(F(x, Dd) for x in xs))
    return n_, Dd
par = {nm: parity_count(v) for nm, v in (('N', ['N']), ('nu^c', ['nu^c']), ('both', ['nu^c', 'N']))}
print('DECISIVE: matter parity: the 27 span Z^6: %s; in V_5, L and H_d have the same pairing with every basis vector, so no solution: %s; in R^6/Z^6, solutions for the vev sets {N}, {nu^c}, {nu^c, N}: %s'
      % (lat_ok, same_LHd, [par[k][0] for k in ('N', 'nu^c', 'both')]))
Csnf = {k: [int(x) for x in smith_normal_form(sp.Matrix([list(m) for nm in plus + v + minus for m in mult[nm]] + [[int(A[j, k_]) for k_ in range(6)] for j in sm]), domain=sp.ZZ).diagonal()] for k, v in (('N', ['N']), ('nu^c', ['nu^c']), ('both', ['nu^c', 'N']))}
print('   the constraint matrices have full rank with Smith invariants %s, so the solutions form at most one torus element' % Csnf)
ok['parity in V_5'] = lat_ok and same_LHd
# my finding: as torus elements in R^6/Z^6 the counts are (1, 0, 0), not the card's (20, 0, 0)
xN = SOLS.get(('N',), [None])[0]
def exact_ok(x):
    if x is None: return False
    good = all(sum(F(m[i]) * x[i] for i in range(6)).denominator == 1 for nm in plus + ['N'] for m in mult[nm])
    good &= all((sum(F(m[i]) * x[i] for i in range(6)) - F(1, 2)).denominator == 1 for nm in minus for m in mult[nm])
    good &= all(sum(int(A[j, k_]) * x[k_] for k_ in range(6)).denominator == 1 for j in sm)
    return good
print('DECISIVE: the N-only torus element is x = %s mod Z^6, the card\'s (0, 1/2, 1/2, 0, 0, 0): %s, satisfying every constraint exactly: %s'
      % (None if xN is None else tuple(str(v) for v in xN), xN == (0, F(1, 2), F(1, 2), 0, 0, 0), exact_ok(xN)))
ok['parity count'] = [par[k][0] for k in ('N', 'nu^c', 'both')] == [1, 0, 0] and xN == (0, F(1, 2), F(1, 2), 0, 0, 0) and exact_ok(xN)
# ---------- compact stabilisers ----------
def stab(Wset):
    rk = sp.Matrix([list(w) for w in Wset]).rank(); nr = sum(1 for c_ in roots if all(sum(w[i] * c_[i] for i in range(6)) == 0 for w in Wset))
    return (6 - rk + nr, 6 - rk, nr)
st = {nm: stab(Wset) for nm, Wset in (('N', [wN[0]]), ('nu^c', [wnu[0]]), ('both', [wN[0], wnu[0]]))}
diff = tuple(wN[0][i] - wnu[0][i] for i in range(6))
# w_N - w_nu^c in Dynkin labels is a root: compare with the roots' Dynkin labels
root_dyn = {tuple(sum(c_[j] * A[j, i] for j in range(6)) for i in range(6)) for c_ in roots}
print('DECISIVE: compact stabilisers (dim, rank, roots): N %s, nu^c %s, both %s; w_N - w_nu^c = %s is an E_6 root: %s' % (st['N'], st['nu^c'], st['both'], diff, diff in root_dyn))
ok['stabilisers'] = st['N'] == st['nu^c'] == (45, 5, 40) and st['both'] == (24, 4, 20) and diff == (0, 1, 0, 0, 0, 0) and diff in root_dyn
# ---------- the E5 mod-2 census ----------
tot = com = hits = 0
for h in itertools.product(range(2), repeat=6):
    if sum(h[i] * wnu[0][i] for i in range(6)) % 2 or sum(h[i] * wN[0][i] for i in range(6)) % 2: continue
    tot += 1
    if all(sum(int(A[j, k]) * h[k] for k in range(6)) % 2 == 0 for j in sm):
        com += 1
        s_ = lambda nm: (-1) ** (sum(h[i] * mult[nm][0][i] for i in range(6)) % 2)
        if all(s_(nm) == 1 for nm in plus + ['N', 'nu^c']) and all(s_(nm) == -1 for nm in minus): hits += 1
print('DECISIVE: E5 mod-2 census (total, commuting with SU(3) x SU(2), matter-parity hits): %s' % ((tot, com, hits),))
ok['census'] = (tot, com, hits) == (16, 2, 0)
print('RESULT: %s' % ('ACCEPT: every clause reproduces, with the torus count (1, 0, 0)' if all(ok.values()) and not CTRL else ', '.join('%s %s' % (k_, 'holds' if v else 'fails') for k_, v in ok.items())))
sys.exit(0 if all(ok.values()) and not CTRL else 1)
