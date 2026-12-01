"""sm2 (fam1-v1-unset-05): card Q0167, the refile of Q0116, with my own Q0116 script and the refile's new all-k argument checked
at k = 3, 4, 5.
Formerly: sm2 (fam1-v1-unset-05): recomputation of Q0116 from the card's definitions alone (numpy, scipy, standard library).
Run: python3 relays/claims/banking/code/sm2_Q0116_spin.py [--control]
tilde_G_k = <(C, Q_C), (sigma, Q_S)> in G_k x 2O, an element a pair (permutation of O, quaternion), composed right to left. The bundles
are induced from tilde_H_k by the cocycle t_{g v}^-1 g t_v; operators are sparse; spectra on each C-sector by dense diagonalisation;
traces rounded to integers. The 2O multiplicities by Frobenius reciprocity on tilde_H_k; Hom(H_3^+-, tilde_B_j) at mod 27 by linear
algebra with S -> tilde_sigma, S T -> tilde_C. The all-k statements are checked at k = 3, 4, 5 only.
Control: tilde_psi(tilde_C) = +w^j in place of -w^j (a bosonic character on tilde_H_k)."""
import sys, math, cmath, itertools
from fractions import Fraction as Fr
import numpy as np
import scipy.sparse as sps
CTRL = '--control' in sys.argv
ok = {}
w = cmath.exp(2j * math.pi / 3); s2 = 1 / math.sqrt(2)
# ---------- 2O ----------
def qmul(p, q):
    a1, b1, c1, d1 = p; a2, b2, c2, d2 = q
    return (a1 * a2 - b1 * b2 - c1 * c2 - d1 * d2, a1 * b2 + b1 * a2 + c1 * d2 - d1 * c2, a1 * c2 - b1 * d2 + c1 * a2 + d1 * b2, a1 * d2 + b1 * c2 - c1 * b2 + d1 * a2)
key = lambda q: tuple(round(x, 9) + 0.0 for x in q)
QS, QC, QM = (0, s2, s2, 0), (0.5, 0.5, 0.5, 0.5), (0, s2, -s2, 0)
E = (1.0, 0, 0, 0)
grp = {key(E): E}; fr = [E]
while fr:
    nx = []
    for a in fr:
        for g in (QS, QC):
            b = qmul(g, a)
            if key(b) not in grp: grp[key(b)] = b; nx.append(b)
    fr = nx
Q = list(grp.values()); qi = {key(q): i for i, q in enumerate(Q)}
QMUL = np.array([[qi[key(qmul(a, b))] for b in Q] for a in Q]); QINV = [qi[key((q[0], -q[1], -q[2], -q[3]))] for q in Q]
i1, im1 = qi[key(E)], qi[key((-1.0, 0, 0, 0))]
def qp(q, n): r = E
def qpow(q, n):
    r = E
    for _ in range(n): r = qmul(q, r)
    return key(r)
rel = {'Q_S^2 = Q_C^3 = (Q_S Q_C)^4 = Q_M^2 = -1': qpow(QS, 2) == qpow(QC, 3) == qpow(qmul(QS, QC), 4) == qpow(QM, 2) == key((-1.0, 0, 0, 0)),
       'Q_M Q_C Q_M^-1 = Q_C^-1': key(qmul(qmul(QM, QC), (0, -s2, s2, 0))) == key((0.5, -0.5, -0.5, -0.5)),
       'Q_M Q_S Q_M^-1 = -Q_S': key(qmul(qmul(QM, QS), (0, -s2, s2, 0))) == key((0, -s2, -s2, 0)), '|<Q_S, Q_C>| = 48': len(Q) == 48}
# characters of 2O's spinorial irreps: 2_s (the SU(2) rep), 2_s' = 2_s x sgn, 4_s = 2_s x 2 (S_4's 2-dim irrep)
def s4type(q):
    a = abs(q[0])
    if abs(a - 1) < 1e-9: return 'e'
    if abs(a - 0.5) < 1e-9: return '3'
    if abs(a - s2) < 1e-9: return '4'
    return '22' if sum(1 for x in q[1:] if abs(x) > 1e-9) == 1 else '2'
SGN = {'e': 1, '22': 1, '3': 1, '4': -1, '2': -1}; CH2 = {'e': 2, '22': 2, '3': -1, '4': 0, '2': 0}
chi = {'2_s': lambda q: 2 * q[0], "2_s'": lambda q: 2 * q[0] * SGN[s4type(q)], '4_s': lambda q: 2 * q[0] * CH2[s4type(q)]}
# ---------- the orbit and the group ----------
def setup(N):
    Cf = lambda v: (v[1], v[2], v[0]); sf = lambda v: (v[1], v[0], (v[0] * v[1] - v[2]) % N)
    O = {(3, 3, 3)}; st = [(3, 3, 3)]
    while st:
        v = st.pop()
        for f in (Cf, sf):
            u = f(v)
            if u not in O: O.add(u); st.append(u)
    O = sorted(O); ix = {v: i for i, v in enumerate(O)}
    C = np.array([ix[Cf(v)] for v in O], dtype=np.int32); S = np.array([ix[sf(v)] for v in O], dtype=np.int32)
    M = np.array([ix[(v[1], v[0], v[2])] for v in O], dtype=np.int32)
    return O, ix, C, S, M
inv = lambda p: np.argsort(p).astype(np.int32)
def mul(a, b): return (a[0][b[0]], int(QMUL[a[1], b[1]]))        # a o b
def ginv(a): return (inv(a[0]), QINV[a[1]])
def level(k):
    N = 3 ** k; O, ix, C, S, M = setup(N); n = len(O); b0 = ix[(3, 3, 3)]
    gC, gS = (C, qi[key(QC)]), (S, qi[key(QS)])
    T = {b0: (np.arange(n, dtype=np.int32), i1)}; order = [b0]; j_ = 0
    while j_ < len(order):
        v = order[j_]; j_ += 1
        for g in (gC, gS):
            u = int(g[0][v])
            if u not in T: T[u] = mul(g, T[v]); order.append(u)
    probe = np.arange(0, n, max(1, n // 50))[:50]
    hkey = lambda h: (tuple(h[0][probe]), h[1])
    Hs = {}
    for v in order:
        for g in (gC, gS):
            u = int(g[0][v]); h = mul(ginv(T[u]), mul(g, T[v])); Hs[hkey(h)] = h
    fr = list(Hs.values())
    while fr:
        nx = []
        for a in fr:
            for c in list(Hs.values()):
                d = mul(a, c)
                if hkey(d) not in Hs: Hs[hkey(d)] = d; nx.append(d)
        fr = nx
    return dict(N=N, O=O, ix=ix, n=n, b0=b0, C=C, S=S, M=M, gC=gC, gS=gS, T=T, Hs=Hs, hkey=hkey, probe=probe)
def Kp_of(L5):
    C, S = L5['C'], L5['S']; Ci = inv(C)
    R = (S[C], qi[key(qmul(QS, QC))]); Lm = (S[Ci], qi[key(qmul(QS, (0.5, -0.5, -0.5, -0.5)))])
    K = (np.arange(L5['n'], dtype=np.int32), i1)
    for g, e in ((R, 27), (Lm, 2), (R, 3), (Lm, 2), (R, 4)):
        for _ in range(e): K = mul(K, g)
    return K
LV = {k: level(k) for k in (3, 4, 5)}
orders = {k: LV[k]['n'] * len(LV[k]['Hs']) for k in LV}
z = (np.arange(1), im1)
zc = {k: all(h[1] in (i1, im1) for h in [mul(LV[k]['gS'], LV[k]['gS'])]) for k in LV}
cent = {}
for k in LV:
    L_ = LV[k]; ident = np.arange(L_['n'], dtype=np.int32)
    s2_ = mul(L_['gS'], L_['gS']); c3 = mul(L_['gC'], mul(L_['gC'], L_['gC']))
    cent[k] = np.array_equal(s2_[0], ident) and np.array_equal(c3[0], ident) and s2_[1] == im1 and c3[1] == im1
Kp = Kp_of(LV[5]); Kt = (Kp[0], i1)
kp_ok = (LV[5]['hkey'](Kt) in LV[5]['Hs'] and Kp[1] in (i1, im1) and np.array_equal(mul(Kt, mul(Kt, Kt))[0], np.arange(LV[5]['n']))
         and LV[5]['O'][int(Kp[0][LV[5]['ix'][(3, 3, 6)]])] == (165, 84, 6))
print('DECISIVE: 2O: %s; |tilde_G_k| = %s, |tilde_H_k| = %s, |K_k| = |tilde_G_k| / 48 = %s, z = tilde_sigma^2 = tilde_C^3 = (id, -1): %s; tilde_K_p = (K_p, +1) in tilde_H_5 of order 3, K_p(3,3,6) = (165,84,6): %s'
      % (rel, [orders[k] for k in (3, 4, 5)], [len(LV[k]['Hs']) for k in (3, 4, 5)], [orders[k] // 48 for k in (3, 4, 5)], [cent[k] for k in (3, 4, 5)], kp_ok))
ok['group'] = all(rel.values()) and [orders[k] for k in (3, 4, 5)] == [432, 3888, 104976] and [len(LV[k]['Hs']) for k in (3, 4, 5)] == [6, 6, 18] \
              and all(cent.values()) and kp_ok
# ---------- labels on tilde_H_k and the bundles ----------
def labels(L_, k):
    lab = {}; gC = L_['gC']
    Kgen = Kt if k == 5 else (np.arange(L_['n'], dtype=np.int32), i1)
    for a in range(6):
        for b in range(3 if k == 5 else 1):
            h = (np.arange(L_['n'], dtype=np.int32), i1)
            for _ in range(a): h = mul(gC, h)
            for _ in range(b): h = mul(Kgen, h)
            lab[L_['hkey'](h)] = (a, b)
    return lab
def psi(j, m, a, b): return ((w ** j) if CTRL else (-(w ** j))) ** a * w ** (m * b)
def mono(L_, g, j, m, lab):
    n = L_['n']; T = L_['T']; rows = g[0]; vals = np.empty(n, dtype=complex)
    for v in range(n):
        u = int(g[0][v]); h = mul(ginv(T[u]), mul(g, T[v])); a, b = lab[L_['hkey'](h)]; vals[v] = psi(j, m, a, b)
    return sps.csr_matrix((vals, (rows, np.arange(n))), shape=(n, n))
def ops(L_, j, m, lab):
    Ct, St = mono(L_, L_['gC'], j, m, lab), mono(L_, L_['gS'], j, m, lab); Ci = Ct.conj().T
    conjs = lambda X: sum(Ct ** a @ X @ Ci ** a for a in range(3))
    D = 1j * conjs(St); Rt = St @ Ct; Wp = conjs(Rt); W6 = Wp + Wp.conj().T; Wch = -1j * (Wp - Wp.conj().T)
    Mg = -St @ Ct @ St @ Ci; Tc = conjs(Mg + Mg.conj().T)
    return Ct, St, D, Wp, W6, Wch, Tc
nz = lambda X: (abs(X).max() if X.nnz else 0.0)
def sectors(L_, Ct):
    n = L_['n']; Cn = (-Ct); P = {}
    for q in range(3):
        Pq = (sps.identity(n, dtype=complex, format='csr') + w ** (-q) * Cn + w ** (-2 * q) * (Cn @ Cn)) / 3
        cols, seen = [], set()
        for v in range(n):
            if v in seen: continue
            seen |= {v, int(L_['C'][v]), int(L_['C'][L_['C'][v]])}
            c = Pq[:, v].toarray().ravel(); nr = np.linalg.norm(c)
            if nr > 1e-9: cols.append(c / nr)
        P[q] = (Pq, np.array(cols).T if cols else np.zeros((n, 0)))
    return P
def spec(X, Qm): return np.linalg.eigvalsh((Qm.conj().T @ (X @ Qm) + (Qm.conj().T @ (X @ Qm)).conj().T) / 2) if Qm.shape[1] else np.array([])
# ---------- S2, S3, S4 on every bundle ----------
s2_res, s3_res, tow_D, tow_W, kerd, mir, specs = {}, {}, {}, {}, None, {}, {}
for k in (3, 4, 5):
    L_ = LV[k]; lab = labels(L_, k); n = L_['n']
    # Gamma from the words t_v (sgn C = +1, sgn sigma = -1), checked to be consistent
    Gm = {L_['b0']: 1}; order = [L_['b0']]; jj = 0
    while jj < len(order):
        v = order[jj]; jj += 1
        for g, sg in ((L_['gC'], 1), (L_['gS'], -1)):
            u = int(g[0][v])
            if u not in Gm: Gm[u] = sg * Gm[v]; order.append(u)
    gam_ok = all(Gm[int(L_['C'][v])] == Gm[v] and Gm[int(L_['S'][v])] == -Gm[v] for v in range(n))
    G_ = sps.diags([float(Gm[v]) for v in range(n)]).tocsr()
    bip = (sum(1 for v in range(n) if Gm[v] > 0), sum(1 for v in range(n) if Gm[v] < 0))
    for j in range(3):
        for m in (range(3) if k == 5 else [0]):
            Ct, St, D, Wp, W6, Wch, Tc = ops(L_, j, m, lab); I_ = sps.identity(n, format='csr')
            P = sectors(L_, Ct)
            sec = all(nz(P[q][0] @ (W6 - c * D)) < 1e-9 for q, c in ((0, 0), (1, -math.sqrt(3)), (2, math.sqrt(3)))) and \
                  all(nz(P[q][0] @ (Wch - c * D)) < 1e-9 for q, c in ((0, 2), (1, -1), (2, -1)))
            s2_res[(k, j, m)] = (nz(Wp - (-1j * D) @ Ct) < 1e-9, nz(W6 @ Wch - Wch @ W6) < 1e-9, sec, nz(D @ D - 3 * I_ - Tc) < 1e-9,
                                 nz(W6 @ W6 + Wch @ Wch - 4 * D @ D) < 1e-9, nz(St @ St + I_) < 1e-9)
            s3_res[(k, j, m)] = (gam_ok, nz(G_ @ Ct - Ct @ G_) < 1e-9, nz(G_ @ D + D @ G_) < 1e-9, nz(G_ @ W6 + W6 @ G_) < 1e-9,
                                 nz(G_ @ Wch + Wch @ G_) < 1e-9, [int(round((P[q][0] @ G_).diagonal().sum().real)) for q in range(3)])
            R_ = 10 if k == 5 else 6
            sp = {q: spec(D, P[q][1]) for q in range(3)}; specs[(k, j, m)] = sp
            tow_D[(k, j, m)] = [int(round(float(np.sum(sp[1] ** r) - np.sum(sp[2] ** r)))) for r in range(R_ + 1)]
            if m == 0:
                spw = {q: spec(W6, P[q][1]) for q in (1, 2)}
                tow_W[(k, j)] = [int(round(float(np.sum(spw[1] ** r) - np.sum(spw[2] ** r)))) for r in range(7)]
            if k == 3 and j == 0: kerd = [int(np.sum(np.abs(sp[q]) < 1e-9)) for q in range(3)]
            # the mirror: phi(g) = (M g M^-1, Q_M q Q_M^-1); U_M e_v = psi(t_{M v}^-1 phi(t_v)) e_{M v}; T = U_M K
            Mi = inv(L_['M']); qm, qmi = qi[key(QM)], qi[key((0, -s2, s2, 0))]
            phi = lambda g: (L_['M'][g[0][Mi]], int(QMUL[QMUL[qm, g[1]], qmi]))
            vals = np.empty(n, dtype=complex)
            for v in range(n):
                u = int(L_['M'][v]); h = mul(ginv(L_['T'][u]), phi(L_['T'][v])); a, b = lab[L_['hkey'](h)]; vals[v] = psi(j, m, a, b)
            UM = sps.csr_matrix((vals, (L_['M'], np.arange(n))), shape=(n, n))
            mir[(k, j, m)] = (nz(UM @ UM.conj() - I_) < 1e-9, nz(UM @ D.conj() - D @ UM) < 1e-9,
                              all(nz(UM @ P[q][0].conj() - P[q][0] @ UM) < 1e-9 for q in range(3)))
    s3_res[('bip', k)] = bip
allS2 = all(all(v) for v in s2_res.values())
print('DECISIVE: S2 on all %d bundles (W_+ = (-i D) C, [W_6, W_ch] = 0, the sector forms of W_6 and W_ch, D^2 = 3 I + T_cat, W_6^2 + W_ch^2 = 4 D^2, sigma^2 = -1): %s'
      % (len(s2_res), allS2))
ok['S2'] = allS2
idx = {kk: v[5] for kk, v in s3_res.items() if kk[0] != 'bip'}
allS3 = all(all(v[:5]) for kk, v in s3_res.items() if kk[0] != 'bip')
print('DECISIVE: S3: Gamma consistent, [Gamma, C] = 0, {Gamma, D} = {Gamma, W_6} = {Gamma, W_ch} = 0 on all bundles: %s; bipartition %s; Tr_q(Gamma) on tilde_B_j (m = 0) at mod 27, 81, 243: %s; kernel dimensions of D on tilde_B_0 at mod 27: %s; mirror T = U_M K: T^2 = +I, [T, D] = 0, sectors preserved, on all bundles: %s'
      % (allS3, [s3_res[('bip', k)] for k in (3, 4, 5)], {k: [idx[(k, j, 0)] for j in range(3)] for k in (3, 4, 5)}, kerd, all(all(v) for v in mir.values())))
ok['S3'] = (allS3 and [s3_res[('bip', k)] for k in (3, 4, 5)] == [(36, 36), (324, 324), (2916, 2916)]
            and all(idx[(k, j, 0)] == [(2 if q == j else -1) for q in range(3)] for k in (3, 4, 5) for j in range(3))
            and kerd == [2, 3, 3] and all(all(v) for v in mir.values()))
print('DECISIVE: S4 towers Delta_r = Tr_1 - Tr_2 of D (r = 0..6) on tilde_B_j at mod 27, 81 and m = 0 at 243: %s; of W_6: %s'
      % ({k: [tow_D[(k, j, 0)][:7] for j in range(3)] for k in (3, 4, 5)}, {k: [tow_W[(k, j)] for j in range(3)] for k in (3, 4, 5)}))
print('DECISIVE: S4 curved, mod 243, r = 0..10: %s' % {'%d,%d' % (j, m): tow_D[(5, j, m)] for j in range(3) for m in (1, 2)})
dual = all(tow_D[(5, (-j) % 3, (-m) % 3)] == [-x for x in tow_D[(5, j, m)]] for j in range(3) for m in range(3))
flow = all(all(np.allclose(np.sort(specs[(k, (j + 1) % 3, m)][(q + 1) % 3]), np.sort(specs[(k, j, m)][q]), atol=1e-8)
               for q in range(3)) for k in (3, 4, 5) for j in range(3) for m in (range(3) if k == 5 else [0]))
want_D, want_W = [3, 0, 18, 0, 90, 0, 486], [3, 0, 54, 0, 810, 0, 13122]
print('DECISIVE: S4 duality Delta(B_{-j,-m}) = -Delta(B_{j,m}) on all nine: %s; spectral flow tilde_B_{j+1,m} = tilde_B_{j,m} (x) chi_1 (sector q -> q + 1): %s' % (dual, flow))
ok['S4'] = (all(tow_D[(k, 1, 0)][:7] == want_D and tow_D[(k, 2, 0)][:7] == [-x for x in want_D] and tow_D[(k, 0, 0)][:7] == [0] * 7 for k in (3, 4, 5))
            and all(tow_W[(k, 1)] == want_W for k in (3, 4, 5)) and tow_D[(5, 0, 1)][:7] == [0, 0, 0, 0, -36, 0, -432]
            and tow_D[(5, 0, 2)] == [0, 0, 0, 0, 36, 0, 432, 0, 4068, 0, 34560] and tow_D[(5, 1, 1)][:7] == [3, 0, 18, 0, 162, 0, 1350]
            and tow_D[(5, 1, 2)][:7] == [3, 0, 18, 0, 126, 0, 918] and dual and flow)
# ---------- S5: the curvature multiplets on tilde_B_{0,1} ----------
sp = specs[(5, 0, 1)]; a_, b_ = sorted(sp[1]), sorted(sp[2]); used = [False] * len(b_); un1 = []
for x in a_:
    hit = next((i for i, y in enumerate(b_) if not used[i] and abs(x - y) < 1e-8), None)
    if hit is None: un1.append(x)
    else: used[hit] = True
un2 = [y for i, y in enumerate(b_) if not used[i]]
P1 = np.poly(un1) if un1 else np.array([1.0]); P2 = np.poly(un2) if un2 else np.array([1.0])
Q1 = np.polymul([1, -6, 6], [1, -6, 6]); Q2 = np.polymul(np.polymul([1, 0], [1, -3]), [1, -9, 12])
toX = lambda Qu: np.array([c if i % 2 == 0 else 0 for i, c in enumerate(np.ravel([[c_, 0] for c_ in Qu])[:-1])])
match1 = len(un1) == 8 and np.allclose(P1, toX(Q1), atol=1e-7); match2 = len(un2) == 8 and np.allclose(P2, toX(Q2), atol=1e-7)
m4 = (round(float(np.sum(np.array(un1) ** 4)), 6), round(float(np.sum(np.array(un2) ** 4)), 6))
print('DECISIVE: S5 on tilde_B_{0,1}: sector dimensions q = 1, 2: %d, %d; matched %d; unmatched %d vs %d; their polynomials are (u^2 - 6u + 6)^2 and u(u - 3)(u^2 - 9u + 12) in u = x^2: %s, %s; r = 4 moments %s, kappa_spin = %s'
      % (len(a_), len(b_), len(a_) - len(un1), len(un1), len(un2), match1, match2, m4, str(Fr(int(round(m4[0] - m4[1])), int(round(m4[0] + m4[1])))) if sum(m4) else None))
ok['S5'] = match1 and match2 and m4 == (96.0, 132.0)
# ---------- S1: the 2O multiplicities (Frobenius reciprocity on tilde_H_k) and Hom(H_3^+-, tilde_B_j) at mod 27 ----------
mult = {}
for k in (3, 4, 5):
    L_ = LV[k]; lab = labels(L_, k); Hs = list(L_['Hs'].values())
    for j in range(3):
        for m in (range(3) if k == 5 else [0]):
            for nm, ch in chi.items():
                tot = sum(ch(Q[h[1]]) * np.conj(psi(j, m, *lab[L_['hkey'](h)])) for h in Hs) / len(Hs)
                mult[(k, j, m, nm)] = int(round(tot.real))
mrow = {(k, m, nm): [mult[(k, j, m, nm)] for j in range(3)] for k in (3, 4, 5) for m in (range(3) if k == 5 else [0]) for nm in chi}
L3 = LV[3]; lab3 = labels(L3, 3); homs = {}
for nm, sgn in (('L_15', 2), ("L'_15", 1)):
    Tw = np.diag([1, w ** (2 if sgn == 2 else 1), w ** (2 if sgn == 2 else 1)])
    Sw = np.array([[(1j if sgn == 2 else -1j) / math.sqrt(3) * w ** ((-a * c) if sgn == 2 else (a * c)) for c in range(3)] for a in range(3)])
    for part, Bp in (('+', np.array([[1, 0], [0, s2], [0, s2]])), ('-', np.array([[0], [s2], [-s2]]))):
        SH, TH = Bp.conj().T @ Sw @ Bp, Bp.conj().T @ Tw @ Bp; d = SH.shape[0]; dims = []
        for j in range(3):
            Ct, St, D, Wp, W6, Wch, Tc = ops(L3, j, 0, lab3); SB = St.toarray(); TB = (St.conj().T @ Ct).toarray()   # T -> sigma^-1 C
            nB = SB.shape[0]
            A = np.vstack([np.kron(SH.T, np.eye(nB)) - np.kron(np.eye(d), SB), np.kron(TH.T, np.eye(nB)) - np.kron(np.eye(d), TB)])
            dims.append(int(nB * d - np.linalg.matrix_rank(A, tol=1e-8)))
        homs['%s %s' % (part, nm)] = dims
print('DECISIVE: S1: 2O spinor multiplicities in tilde_B_j (j = 0, 1, 2), m = 0 at mod 27, 81, 243 and m = 1, 2 at 243: %s; dim Hom(H_3^+-, tilde_B_j) at mod 27 with S -> tilde_sigma, S T -> tilde_C: %s'
      % ({'%d/%d %s' % (3 ** k, m, nm): v for (k, m, nm), v in mrow.items()}, homs))
ok['S1'] = (all(mrow[(k, 0, '2_s')] == [0, 1, 1] and mrow[(k, 0, "2_s'")] == [0, 1, 1] and mrow[(k, 0, '4_s')] == [2, 1, 1] for k in (3, 4, 5))
            and all(mrow[(5, m, nm)] == [0, 0, 0] for m in (1, 2) for nm in chi) and all(v == [0, 0, 0] for v in homs.values()))

# ---------- the refile's all-k argument, checked at k = 3, 4, 5 (bosonic G_k = <C, sigma> on O_{3^k}) ----------
def kgroup(k):
    """K_k = ker(G_k ->> S_4) from Schreier generators over the 24 cosets, as permutations of O_{3^k}"""
    N = 3 ** k; O, ix, C, S, M = setup(N); n = len(O)
    cube = sorted({tuple((c // 3) % 3 for c in v) for v in O})
    rep = {}
    for v in O:
        rep.setdefault(tuple((c // 3) % 3 for c in v), ix[v])
    def s4(p): return tuple(cube.index(tuple((c // 3) % 3 for c in O[p[rep[w]]])) for w in cube)
    ident = np.arange(n, dtype=np.int32)
    reps = {s4(ident): ident}; fr = [ident]
    while fr:
        nx = []
        for p in fr:
            for g in (C, S):
                q = g[p]; key_ = s4(q)
                if key_ not in reps: reps[key_] = q; nx.append(q)
        fr = nx
    gens = []
    for p in reps.values():
        for g in (C, S):
            q = g[p]; r = reps[s4(q)]
            h = inv(r)[q]                                   # r^-1 g p, in K_k
            if not np.array_equal(h, ident): gens.append(h)
    Kset = {ident.tobytes(): ident}; fr = [ident]
    while fr:
        nx = []
        for p in fr:
            for g in gens:
                q = g[p]; b = q.tobytes()
                if b not in Kset: Kset[b] = q; nx.append(q)
        fr = nx
    return O, ix, list(Kset.values()), len(reps)
def ppow(p, e):
    r = np.arange(len(p), dtype=np.int32)
    for _ in range(e): r = p[r]
    return r
allk = {}
for k in (3, 4, 5):
    O, ix, K, ncos = kgroup(k); N = 3 ** k; n = len(O); Oa = np.array(O)
    ident = np.arange(n, dtype=np.int32)
    mod3 = all(np.array_equal((Oa[g] // 3) % 3, (Oa // 3) % 3) for g in K)           # g(u) = u (mod 3) in u = v/3
    expo = all(np.array_equal(ppow(g, 3 ** (k - 2)), ident) for g in K)
    Nk = [g for g in K if np.array_equal(Oa[g] % 3 ** (k - 1), Oa % 3 ** (k - 1))]  # ker(G_k ->> G_{k-1})
    elab = all(np.array_equal(ppow(g, 3), ident) for g in Nk) and all(np.array_equal(a[b], b[a]) for a in Nk[:40] for b in Nk[:40])
    fib = {}
    for i_, v in enumerate(O): fib.setdefault(tuple(c % 3 ** (k - 1) for c in v), []).append(i_)
    transl = all(len({tuple(((Oa[g[i_]] - Oa[i_]) % N).tolist()) for i_ in F}) == 1 for g in Nk for F in fib.values())
    allk[k] = (ncos, len(K), mod3, expo, len(Nk), elab, transl)
print('the all-k argument at k = 3, 4, 5: (cosets of S_4, |K_k|, K_k = id mod 3 in u, g^(3^(k-2)) = 1 on K_k, |N_k|, N_k elementary abelian, N_k a constant'
      ' translation on every fibre): %s' % allk)
ok['all-k at 3..5'] = all(v[0] == 24 and v[2] and v[3] and v[5] and v[6] for v in allk.values()) and [allk[k][1] for k in (3, 4, 5)] == [9, 81, 2187]
print('DECISIVE: the refile\'s 3-group argument at k = 3, 4, 5: K_k of orders 9, 81, 2187 acts as the identity mod 3 in u, has exponent dividing'
      ' 3^(k-2), and N_k = ker(G_k ->> G_{k-1}) is elementary abelian, a constant F_3-translation on every fibre: %s' % ok['all-k at 3..5'])
print('NOT COMPUTED: the all-k statements beyond k = 5 (the refile proves them by the Jacobian argument, checked here at k = 3, 4, 5); the GF(1009), GF(1033) ranks (mine are over C); the Haar U(72) scrambling; exact Z[omega] traces (mine are rounded double-precision sums)')
print('RESULT:', ', '.join('%s %s' % (k_, 'holds' if v else 'fails') for k_, v in ok.items()))
sys.exit(0 if all(ok.values()) else 1)
