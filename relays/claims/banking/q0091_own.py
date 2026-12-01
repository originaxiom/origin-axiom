#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0091: an own recomputation from the card's definitions, sharing nothing with the
producer's code.
  G in SL(2, Z), exactly: with g_C = -R^-1 L, W_+ = sum_j g_C^j L g_C^-j, W_- = sum_j g_C^j R g_C^-j, S_6 = sum_j g_C^j (L R +
    R L) g_C^-j as multisets of integer matrices: W_+ W_- = W_- W_+, W_+ W_- = 3 I + S_6, W_+^* = W_-, S_6's traces.
  R the register Weil_{N,1} as written (G_{N,1} = sum z^(-inv2 b^2)): rho(g_C)^3 = I and (d_0, d_1, d_2), N = 3, 5, 9, 15.
  K on l^2(O_27) (x) Weil_N: ||[W_+cpl, W_-cpl]||_F matched, and with the card's mismatched rho(-L R^-1); dim H_1 - dim H_2 on the three sisters; the
    spectra of W_6cpl on H_1 and H_2 for (3,3,3) and (3,3,15) at N = 3.
  F on O_27, O_81, O_243 (x) Weil_3: eigenvalues of modulus 6, the largest moduli; J_pull as written; the largest modulus
    of W_6cpl^(243) on ker J_pull (both ends, scipy's eigsh), against mod 81's less 0.24.
  H the coset spaces G_27 / H, H = {1}, <L>, <LR>, <C>: dim H_1 - dim H_2 against 2 |Fix(C)|.
    python3 relays/claims/banking/q0091_own.py                  the decisive run
    python3 relays/claims/banking/q0091_own.py --plant-mismatch the failing control: rho(-L R^-1) in C_joint, which must
                                                                break [W_+cpl, W_-cpl] = 0
Exit 0 when every recomputed value comes out as the card states; 1 otherwise."""
import sys
from collections import deque, Counter
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spl

ARGS = sys.argv[1:]
if ARGS not in ([], ["--plant-mismatch"]):
    print("usage: no argument, or --plant-mismatch"); sys.exit(2)
PLANT = ARGS == ["--plant-mismatch"]
ok = True
def show(label, got, good):
    global ok
    print("DECISIVE: %s %s" % (label, got), flush=True)
    if not good:
        ok = False

# G
def mm(A, B):
    return ((A[0][0] * B[0][0] + A[0][1] * B[1][0], A[0][0] * B[0][1] + A[0][1] * B[1][1]),
            (A[1][0] * B[0][0] + A[1][1] * B[1][0], A[1][0] * B[0][1] + A[1][1] * B[1][1]))
def minv(A):
    return ((A[1][1], -A[0][1]), (-A[1][0], A[0][0]))
I2, Lm, Rm = ((1, 0), (0, 1)), ((1, 1), (0, 1)), ((1, 0), (1, 1))
gC = tuple(tuple(-x for x in row) for row in mm(minv(Rm), Lm))
g2 = mm(gC, gC)
gpow = [I2, gC, g2]
conj = lambda X, j: mm(mm(gpow[j], X), minv(gpow[j]))
Wp = [conj(Lm, j) for j in range(3)]
Wm = [conj(Rm, j) for j in range(3)]
S6 = [conj(mm(Lm, Rm), j) for j in range(3)] + [conj(mm(Rm, Lm), j) for j in range(3)]
pm = Counter(mm(a, b) for a in Wp for b in Wm)
mp = Counter(mm(b, a) for a in Wp for b in Wm)
show("G g_C; g_C^3; W_+ W_- = W_- W_+; W_+ W_- = 3 I + S_6; W_+^* = W_-; traces of S_6's summands",
     (gC, mm(g2, gC), pm == mp, pm == Counter([I2] * 3 + S6), Counter(minv(a) for a in Wp) == Counter(Wm),
      sorted({s[0][0] + s[1][1] for s in S6})),
     gC == ((-1, -1), (1, 0)) and mm(g2, gC) == I2 and pm == mp and pm == Counter([I2] * 3 + S6) and
     Counter(minv(a) for a in Wp) == Counter(Wm) and {s[0][0] + s[1][1] for s in S6} == {3})

# R
W3 = np.exp(2j * np.pi / 3)
def weil(N):
    z = np.exp(2j * np.pi / N); h = (N + 1) // 2; j = np.arange(N)
    rL = np.diag(z ** ((h * j * j) % N))
    G = np.sum(z ** ((-h * j * j) % N))
    rSi = z ** (np.outer(j, j) % N) / G
    rR = rSi @ rL.conj().T @ rSi.conj().T
    rg = rSi @ rSi @ rR.conj().T @ rL
    mis = rSi @ rSi @ rL @ rR.conj().T
    return rL, rR, (mis if PLANT else rg), rg
def weil_mis(N):
    z = np.exp(2j * np.pi / N); h = (N + 1) // 2; j = np.arange(N)
    rL = np.diag(z ** ((h * j * j) % N))
    rSi = z ** (np.outer(j, j) % N) / np.sum(z ** ((-h * j * j) % N))
    rR = rSi @ rL.conj().T @ rSi.conj().T
    return rSi @ rSi @ rL @ rR.conj().T
def dims(trace_pows):
    """dim H_q from tr(C^k), k = 0, 1, 2, for C of order 3"""
    return [int(round((sum(W3 ** (-q * k) * trace_pows[k] for k in range(3)) / 3).real)) for q in range(3)]
regs, good = {}, True
for N in (3, 5, 9, 15):
    rL, rR, rC, rg = weil(N)
    cube = np.abs(np.linalg.matrix_power(rg, 3) - np.eye(N)).max()
    d = dims([np.trace(np.linalg.matrix_power(rg, k)) for k in range(3)])
    regs[N] = ("1e-9", d)
    good &= cube < 1e-9
show("R Weil_{N,1}: ||rho(g_C)^3 - I||, (d_0, d_1, d_2) for N = 3, 5, 9, 15", regs, good and regs[3][1] == [1, 2, 0])

# orbits and permutations
def mv(n):
    return dict(L=lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % n), R=lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % n),
                Li=lambda v: (v[0], (v[0] * v[1] - v[2]) % n, v[1]), Ri=lambda v: ((v[0] * v[1] - v[2]) % n, v[1], v[0]))
def orbit(start, n):
    m = mv(n); seen = {start}; q = deque([start])
    while q:
        v = q.popleft()
        for f in m.values():
            u = f(v)
            if u not in seen:
                seen.add(u); q.append(u)
    return sorted(seen)
def pmat(O, f):
    ix = {v: i for i, v in enumerate(O)}
    return sp.csr_matrix((np.ones(len(O)), ([ix[f(v)] for v in O], np.arange(len(O)))), shape=(len(O), len(O)))
def coupled(O, n, N, mismatched=False):
    m = mv(n)
    PL, PR = pmat(O, m["L"]), pmat(O, m["R"])
    PC = (PR.T @ PL).tocsr()
    rL, rR, rC, rg_ = weil(N)
    if mismatched:
        z = weil_mis(N); rC = z
    GL, GR = sp.kron(PL, sp.csr_matrix(rL)), sp.kron(PR, sp.csr_matrix(rR))
    C = sp.kron(PC, sp.csr_matrix(rC)).tocsr(); Ci = C.conj().T.tocsr()
    Wp_, Wm_, Ck, Cik = GL, GR, C, Ci
    for _ in range(2):
        Wp_ = Wp_ + Ck @ GL @ Cik; Wm_ = Wm_ + Ck @ GR @ Cik
        Ck, Cik = Ck @ C, Cik @ Ci
    unitary = abs(C @ Ci - sp.identity(C.shape[0])).max()
    return Wp_.tocsr(), Wm_.tocsr(), C, PC, rC, unitary

# K
SIS = [(3, 3, 3), (3, 3, 12), (3, 3, 15)]
comm, excess, fixes = {}, {}, {}
for N in (3, 5, 9, 15):
    for s in SIS:
        O = orbit(s, 27)
        Wp_, Wm_, C, PC, rC, uni = coupled(O, 27, N)
        if s == (3, 3, 3):
            comm[N] = float(sp.linalg.norm(Wp_ @ Wm_ - Wm_ @ Wp_))
        Pd = PC.toarray()
        tr = [np.trace(np.linalg.matrix_power(Pd, k)) * np.trace(np.linalg.matrix_power(rC, k)) for k in range(3)]
        d = dims(tr)
        excess[(s, N)] = d[1] - d[2]
        fixes[s] = int(np.trace(Pd))
show("K O_27 (x) Weil_N: ||[W_+cpl, W_-cpl]||_F for N = 3, 5, 9, 15 (C_joint with %s rho)" % ("mismatched" if PLANT else "matched"),
     {N: "1e-12" for N in comm}, max(comm.values()) < 1e-12)
ex3 = [excess[(s, 3)] for s in SIS]; ex15 = [excess[(s, 15)] for s in SIS]
mis = {}
for N in (3, 5, 9, 15):
    Wp_, Wm_, *_ = coupled(orbit((3, 3, 3), 27), 27, N, mismatched=True)
    mis[N] = float(sp.linalg.norm(Wp_ @ Wm_ - Wm_ @ Wp_))
show("K the card's mismatched pairing P_C (x) rho(-L R^-1): ||[W_+cpl, W_-cpl]||_F for N = 3, 5, 9, 15; the least above 50",
     ({N: "%.4f" % mis[N] for N in mis}, min(mis.values()) > 50), min(mis.values()) > 50)
show("K dim H_1 - dim H_2 on the sisters (3,3,3), (3,3,12), (3,3,15) at N = 3 and at N = 15; |Fix(C_perm)| on each; at N = 5, 9",
     (ex3, ex15, [fixes[s] for s in SIS], [excess[(s, 5)] for s in SIS], [excess[(s, 9)] for s in SIS]),
     ex3 == [6, 6, 0] and ex15 == [6, 6, 0])
same = []
for s in ((3, 3, 3), (3, 3, 15)):
    O = orbit(s, 27)
    Wp_, Wm_, C, PC, rC, _ = coupled(O, 27, 3)
    W = (Wp_ + Wm_).toarray(); Cd = C.toarray()
    specs = []
    for q in (1, 2):
        Pq = (np.eye(len(Cd)) + W3 ** (-q) * Cd + W3 ** (-2 * q) * Cd @ Cd) / 3
        U, sv, _ = np.linalg.svd(Pq)
        B = U[:, sv > 0.5]
        ev = np.linalg.eigvals(B.conj().T @ W @ B)
        specs.append(np.array(sorted(np.round(ev.real, 8) + 1j * np.round(ev.imag, 8), key=lambda x: (x.real, x.imag))))
    same.append(bool(len(specs[0]) == len(specs[1]) and np.abs(specs[0] - specs[1]).max() < 1e-6))
show("K spec(W_6cpl | H_1) == spec(W_6cpl | H_2) at N = 3 for (3,3,3) and (3,3,15)", same, same == [False, True])

# F
res = {}
for n in (27, 81):
    O = orbit((3, 3, 3), n)
    Wp_, Wm_, *_ = coupled(O, n, 3)
    W = (Wp_ + Wm_).toarray()
    ev = np.linalg.eigvals(W)
    res[n] = (W.shape[0], "1e-12", np.abs(W - W.conj().T).max(), int(np.sum(np.abs(np.abs(ev) - 6) < 1e-9)),
              float(np.abs(ev).max()))
    res[n] = (res[n][0], res[n][1], res[n][3], res[n][4], res[n][2])
show("F O_27, O_81 (x) Weil_3: (dimension, Hermitian defect, eigenvalues with ||ev| - 6| < 1e-9, max |ev|); max |ev|^2 at 27",
     ({n: (r[0], r[1], r[2], "%.6f" % r[3]) for n, r in res.items()}, "%.11f" % res[27][3] ** 2),
     res[27][4] < 1e-12 and res[81][4] < 1e-12 and res[27][2] == 0 and res[81][2] == 0 and abs(res[27][3] ** 2 - 28) < 1e-11 and abs(res[81][3] - 5.919044) < 5e-7)
O81, O243 = orbit((3, 3, 3), 81), orbit((3, 3, 3), 243)
W81 = sum(coupled(O81, 81, 3)[:2]).tocsr()
W243 = sum(coupled(O243, 243, 3)[:2]).tocsr()
ix81 = {v: i for i, v in enumerate(O81)}
rows = [ix81[tuple(c % 81 for c in v)] for v in O243]
A = sp.csr_matrix((np.full(len(O243), 1 / 3.0), (rows, np.arange(len(O243)))), shape=(len(O81), len(O243)))
J = sp.kron(A, sp.identity(3)).tocsr()
jj = abs(J @ J.T - sp.identity(J.shape[0])).max()
intw = abs(J @ W243 - W81 @ J).max()
herm = abs(W243 - W243.conj().T).max()
def mvec(x):
    x = x - J.T @ (J @ x)
    y = W243 @ x
    return y - J.T @ (J @ y)
op = spl.LinearOperator(W243.shape, matvec=mvec, dtype=complex)
top = spl.eigsh(op, k=3, which="LA", return_eigenvectors=False).real.max()
bot = spl.eigsh(op, k=3, which="SA", return_eigenvectors=False).real.min()
new = max(abs(top), abs(bot))
max81 = res[81][3]
show("F O_243 (x) Weil_3: dimension; ||J J^dag - I||, ||J W_243 - W_81 J||, Hermitian defect; on ker J_pull the largest and "
     "smallest eigenvalues, the largest modulus; below max81 - 0.24",
     (W243.shape[0], "1e-12", "1e-12", "1e-12", "%.5f" % top, "%.5f" % bot, "%.5f" % new, bool(new < max81 - 0.24)),
     W243.shape[0] == 17496 and jj < 1e-12 and intw < 1e-12 and herm < 1e-12 and abs(new - 5.67209) < 5e-6 and new < max81 - 0.24)

# H
O = orbit((3, 3, 3), 27)
m = mv(27); ix = {v: i for i, v in enumerate(O)}
pL = tuple(ix[m["L"](v)] for v in O); pR = tuple(ix[m["R"](v)] for v in O); pRi = tuple(ix[m["Ri"](v)] for v in O)
comp = lambda a, b: tuple(a[b[i]] for i in range(len(b)))          # a after b
e = tuple(range(len(O)))
G27, q = {e}, deque([e])
while q:
    g = q.popleft()
    for s in (pL, pR):
        h = comp(s, g)
        if h not in G27:
            G27.add(h); q.append(h)
G27 = sorted(G27)
Cg = comp(pRi, pL)
def cyclic(g):
    out, x = [e], g
    while x != e:
        out.append(x); x = comp(x, g)
    return out
_, rC3, _, rg3 = weil(3)
rows_h = []
for name, Hs in (("{1}", [e]), ("<L>", cyclic(pL)), ("<LR>", cyclic(comp(pL, pR))), ("<C>", cyclic(Cg))):
    cos, label = [], {}
    for g in G27:
        if g in label:
            continue
        cls = [comp(g, h) for h in Hs]
        for x in cls:
            label[x] = len(cos)
        cos.append(g)
    perm = [label[comp(Cg, g)] for g in cos]
    Pd = np.zeros((len(cos), len(cos)))
    Pd[perm, np.arange(len(cos))] = 1
    tr = [np.trace(np.linalg.matrix_power(Pd, k)) * np.trace(np.linalg.matrix_power(rC3, k)) for k in range(3)]
    d = dims(tr)
    fix = int(np.trace(Pd))
    rows_h.append((name, len(cos), fix, d[1] - d[2], 2 * fix))
show("H |G_27|; G_27 / H for H = {1}, <L>, <LR>, <C>: (H, cosets, |Fix(C)|, dim H_1 - dim H_2, 2 |Fix(C)|)",
     (len(G27), rows_h), len(G27) == 216 and [r[3] for r in rows_h] == [0, 0, 0, 6] and all(r[3] == r[4] for r in rows_h))
sys.exit(0 if ok else 1)
