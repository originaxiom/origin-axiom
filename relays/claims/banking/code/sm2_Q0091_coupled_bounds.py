#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): card Q0091 (the refiling of Q0069). The Z[SL(2,Z)] identities with g_C = -R^-1 L; Weil_{N,1} as the card
defines it; the coupled weave on l^2(O_M) (x) Weil_{N,1}: commutators, chiral excesses, the spectra at mod 27, 81 and on ker J_pull at
243; the G_27/H coset excesses. numpy, scipy, sympy, the standard library.

    python3 relays/claims/banking/code/sm2_Q0091_coupled.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0091_coupled.py --control  # the mismatched rho(-L R^-1) in place of rho(g_C): the commutator must open
"""
import cmath, math, sys
from collections import Counter
import numpy as np
import scipy.sparse as sps
import scipy.sparse.linalg as spla
from sympy.combinatorics import Permutation, PermutationGroup
def _bnd(x, b):
    """M15: a residual below the bound this script tests is printed as that bound"""
    return b if x < b else x
CONTROL = "--control" in sys.argv
ok = {}
om = cmath.exp(2j * math.pi / 3)
# ---- the group ring
mm = lambda A, B: tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
inv = lambda A: ((A[1][1], -A[0][1]), (-A[1][0], A[0][0]))
neg = lambda A: tuple(tuple(-x for x in r) for r in A)
I2 = ((1, 0), (0, 1)); L = ((1, 1), (0, 1)); R = ((1, 0), (1, 1))
gC = ((-1, -1), (1, 0))
sgn_ok = gC == neg(mm(inv(R), L)) and mm(mm(gC, gC), gC) == I2
def csum(X):
    out = Counter(); g = I2
    for _ in range(3): out[mm(mm(g, X), inv(g))] += 1; g = mm(g, gC)
    return out
def prod(A, B):
    out = Counter()
    for a, x in A.items():
        for b, y in B.items(): out[mm(a, b)] += x * y
    return out
Wp, Wm = csum(L), csum(R); S6 = csum(mm(L, R)) + csum(mm(R, L))
gr = (Counter({inv(g): c for g, c in Wp.items()}) == Wm, prod(Wp, Wm) == prod(Wm, Wp), prod(Wp, Wm) == Counter({I2: 3}) + S6)
trs = sorted({g[0][0] + g[1][1] for g in S6.elements()})
print("DECISIVE: g_C = -R^-1 L = [[-1,-1],[1,0]] with g_C^3 = I: %s; W_- = W_+^*, [W_+, W_-] = 0, W_+ W_- = 3I + S_6: %s; S_6 traces %s"
      % (sgn_ok, gr, trs))
ok["ring"] = sgn_ok and all(gr) and trs == [3]
# ---- Weil_{N,1}
def weil(N):
    z = cmath.exp(2j * math.pi / N); h = (N + 1) // 2
    G = sum(z ** (-h * b * b % N) for b in range(N))
    rL = np.diag([z ** (h * j * j % N) for j in range(N)])
    rSi = np.array([[z ** (a * c % N) for c in range(N)] for a in range(N)]) / G
    rR = rSi @ rL.conj().T @ rSi.conj().T
    gc = rSi @ rSi @ rR.conj().T @ rL
    mis = rSi @ rSi @ rL @ rR.conj().T
    return rL, rR, (mis if CONTROL else gc), gc
def dq(gc):
    N = gc.shape[0]; g2 = gc @ gc
    return [round((np.trace(np.eye(N) + om ** (-q) * gc + om ** (-2 * q) * g2) / 3).real) for q in range(3)]
print("DECISIVE: Weil_{3,1}: rho(g_C)^3 = I %s, (d_0, d_1, d_2) = %s" % (np.allclose(np.linalg.matrix_power(weil(3)[3], 3), np.eye(3)), dq(weil(3)[3])))
ok["weil"] = dq(weil(3)[3]) == [1, 2, 0]
# ---- orbits and coupled operators
def orbit(M, s):
    f = (lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % M), lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % M),
         lambda v: (v[0], (v[0] * v[1] - v[2]) % M, v[1]), lambda v: ((v[0] * v[1] - v[2]) % M, v[1], v[0]))
    O = {s}; st = [s]
    while st:
        v = st.pop()
        for g in f:
            u = g(v)
            if u not in O: O.add(u); st.append(u)
    O = sorted(O); ix = {v: i for i, v in enumerate(O)}
    return O, ix, np.array([ix[f[0](v)] for v in O]), np.array([ix[f[1](v)] for v in O])
def pmat(p):
    n = len(p); return sps.csc_matrix((np.ones(n), (p, np.arange(n))), shape=(n, n))
def coupled(M, s, N):
    O, ix, pL, pR = orbit(M, s)
    PL, PR = pmat(pL), pmat(pR); PC = (PR.T @ PL).tocsc()
    rL, rR, rg, _ = weil(N)
    GL, GR, Cj = sps.kron(PL, rL, format="csc"), sps.kron(PR, rR, format="csc"), sps.kron(PC, rg, format="csc")
    Ci = Cj.conj().T
    Wp = GL + Cj @ GL @ Ci + Cj @ Cj @ GL @ Ci @ Ci; Wm = GR + Cj @ GR @ Ci + Cj @ Cj @ GR @ Ci @ Ci
    return O, (Wp, Wm, Cj), (pL, pR)
def sectors(Wd, Cd):
    ce, cv = np.linalg.eig(Cd)
    sp_ = {}
    for q in (1, 2):
        idx = [i for i in range(len(ce)) if abs(ce[i] - om ** q) < 1e-6]
        Q, _ = np.linalg.qr(cv[:, idx]) if idx else (np.zeros((len(ce), 0)), None)
        H = Q.conj().T @ Wd @ Q
        sp_[q] = np.sort(np.linalg.eigvalsh((H + H.conj().T) / 2)) if idx else np.array([])
    return sp_
comm = {}
for N in (3, 5, 9, 15):
    _, (Wp_, Wm_, _), _ = coupled(27, (3, 3, 3), N)
    comm[N] = sps.linalg.norm(Wp_ @ Wm_ - Wm_ @ Wp_)
print("DECISIVE: ||[W_+,cpl, W_-,cpl]||_F on O_27 for N = 3, 5, 9, 15: %s" % {N: float("%.2e" % _bnd(v, 1e-12)) for N, v in comm.items()})
ok["comm"] = max(comm.values()) < 1e-12
exc, eq = {}, {}
for N in (3, 15):
    row = []
    for s in ((3, 3, 3), (3, 3, 12), (3, 3, 15)):
        _, (Wp_, Wm_, Cj), _ = coupled(27, s, N)
        sp_ = sectors((Wp_ + Wm_).toarray(), Cj.toarray())
        row.append(len(sp_[1]) - len(sp_[2]))
        if N == 3 and s in ((3, 3, 3), (3, 3, 15)):
            eq[s] = len(sp_[1]) == len(sp_[2]) and np.allclose(sp_[1], sp_[2], atol=1e-8)
    exc[N] = row
print("DECISIVE: dim H_1 - dim H_2 for the sisters (3,3,3), (3,3,12), (3,3,15): N = 3 %s, N = 15 %s; spec H_1 = spec H_2 at N = 3 for "
      "(3,3,3), (3,3,15): %s" % (exc[3], exc[15], [eq[(3, 3, 3)], eq[(3, 3, 15)]]))
ok["excess"] = exc[3] == [6, 6, 0] and exc[15] == [6, 6, 0] and [eq[(3, 3, 3)], eq[(3, 3, 15)]] == [False, True]
# ---- spectra with Weil_3 at 27, 81 and on ker J_pull at 243
tops, abs6 = {}, []
for M in (27, 81):
    _, (Wp_, Wm_, _), _ = coupled(M, (3, 3, 3), 3)
    ev = np.linalg.eigvalsh((Wp_ + Wm_).toarray())
    tops[M] = max(abs(ev)); abs6.append(int(sum(1 for e in ev if abs(abs(e) - 6) < 1e-9)))
O243, (Wp_, Wm_, _), _ = coupled(243, (3, 3, 3), 3)
O81 = orbit(81, (3, 3, 3))[0]; i81 = {v: i for i, v in enumerate(O81)}
red = np.array([i81[tuple(t % 81 for t in v)] for v in O243])
rows = np.concatenate([3 * red + a for a in range(3)]); cols = np.concatenate([3 * np.arange(len(O243)) + a for a in range(3)])
Jp = sps.csc_matrix((np.full(len(rows), 1 / 3), (rows, cols)), shape=(3 * len(O81), 3 * len(O243)))
W243 = (Wp_ + Wm_).tocsc()
_, (Wp81, Wm81, _), _ = coupled(81, (3, 3, 3), 3)
JJt = abs(Jp @ Jp.conj().T - sps.identity(Jp.shape[0])).max()
inter = abs(Jp @ W243 - (Wp81 + Wm81) @ Jp).max()
Pk = lambda x: x - Jp.conj().T @ (Jp @ x)                 # projector onto ker J_pull (J J^dag = I)
op = spla.LinearOperator(W243.shape, matvec=lambda x: Pk(W243 @ Pk(x)), dtype=complex)
vals = spla.eigsh(op, k=6, which="LM", return_eigenvectors=False, tol=1e-12)
new_top = max(abs(vals))
print("DECISIVE: Weil_3 coupling: abs6 at 27, 81 = %s; (max |ev| at 27)^2 = %.11f; max |ev| at 81 = %.6f; J_pull intertwines W^(243) and "
      "W^(81) to %.1e (J J^dag = I to %.1e); max |ev| of W^(243) on ker J_pull = %.5f; below max81 - 0.24: %s"
      % (abs6, tops[27] ** 2, tops[81], _bnd(inter, 1e-12), _bnd(JJt, 1e-12), new_top, new_top < tops[81] - 0.24))
ok["spectra"] = abs6 == [0, 0] and abs(tops[27] ** 2 - 28) < 1e-9 and abs(tops[81] - 5.919044) < 5e-7 and abs(new_top - 5.67209) < 5e-6 \
                and new_top < tops[81] - 0.24 and inter < 1e-12 and JJt < 1e-12
# ---- G_27 / H coset spaces
O27, ix27, pL, pR = orbit(27, (3, 3, 3))
G = PermutationGroup([Permutation(pL.tolist()), Permutation(pR.tolist())])
els = list(G.generate())
PLp, PRp = Permutation(pL.tolist()), Permutation(pR.tolist())
Cp = PLp * PRp ** -1           # sympy p*q applies p first: L then R^-1, i.e. R^-1 o L
d = dq(weil(3)[3])
cos = []
for H in ([Permutation(list(range(72)))], [PLp], [PRp * PLp], [Cp]):
    Hg = PermutationGroup(H); Hs = set(Hg.generate())
    cosets = {}
    for g in els:
        key = min(tuple((h * g).array_form) for h in Hs)
        cosets.setdefault(key, g)
    reps = list(cosets.values()); keyof = lambda g: min(tuple((h * g).array_form) for h in Hs)
    fix = [sum(1 for g in reps if keyof(g * (Cp ** a)) == keyof(g)) for a in (1, 2)]
    tr = [len(reps), fix[0], fix[1]]
    rg = weil(3)[3]; tw = [np.trace(np.linalg.matrix_power(rg, a)) for a in range(3)]
    dims = [round(((tr[0] * tw[0] + om ** (-q) * tr[1] * tw[1] + om ** (-2 * q) * tr[2] * tw[2]) / 3).real) for q in range(3)]
    cos.append((len(reps), fix[0], dims[1] - dims[2]))
print("DECISIVE: G_27 of order %d; coset spaces G_27/H for H = 1, <L>, <LR>, <C>: (size, fixed points of C, dim H_1 - dim H_2) %s"
      % (G.order(), cos))
ok["cosets"] = G.order() == 216 and [c[2] for c in cos] == [0, 0, 0, 6] and all(c[2] == c[1] * (d[1] - d[2]) for c in cos)
print("RESULT: %s" % ", ".join("%s %s" % (k, "holds" if v else "fails") for k, v in ok.items()))
sys.exit(0 if all(ok.values()) and not CONTROL else 1)
