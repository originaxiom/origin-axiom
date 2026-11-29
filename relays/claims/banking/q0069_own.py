#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0069: an own recomputation, sharing nothing with the producer's code.
  G exactly in SL(2, Z), g_C = [[1, 1], [-1, 0]] as the card writes it: the nine products of W_+ W_-, of W_- W_+, and the
    3 + 6 terms of 3 I + S_6 as multisets of integer matrices; W_+^* (the inverses) against W_-; also R^-1 L itself.
  X on l^2(O_M) (x) Weil_{N,1} from the card's definitions: C_joint = P_C (x) rho(g_C), dim H_1 - dim H_2 against
    |Fix(C_perm)| (d_1 - d_2) on the three sisters mod 27 at N = 3, 5, 9, 15.
  W W_6 = sum_j G^j (P_L (x) rho(L) + P_R (x) rho(R)) G^-j, G = C_joint, on O_27 and O_81 (x) Weil_3: eigenvalues at +-6,
    the largest squared modulus at mod 27; on O_243 (x) Weil_3 its largest eigenvalue on the complement of the
    fibre-averaged functions (scipy's eigsh), against mod 81's.
    python3 relays/claims/banking/q0069_own.py                 the decisive run
    python3 relays/claims/banking/q0069_own.py --plant-mismatch the failing control: rho(g_C) replaced by rho(L R^-1)
                                                               with P_C kept, which must break [W_+, W_-] = 0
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
    print("DECISIVE: %s %s" % (label, got))
    if not good:
        ok = False

# G: the group ring in SL(2, Z)
def mm(A, B):
    return ((A[0][0] * B[0][0] + A[0][1] * B[1][0], A[0][0] * B[0][1] + A[0][1] * B[1][1]),
            (A[1][0] * B[0][0] + A[1][1] * B[1][0], A[1][0] * B[0][1] + A[1][1] * B[1][1]))
def minv(A):
    return ((A[1][1], -A[0][1]), (-A[1][0], A[0][0]))
I2 = ((1, 0), (0, 1))
Lm, Rm = ((1, 1), (0, 1)), ((1, 0), (1, 1))
gC = ((1, 1), (-1, 0))
RiL = mm(minv(Rm), Lm)
gpow = [I2, gC, mm(gC, gC)]
conj = lambda X, j: mm(mm(gpow[j], X), minv(gpow[j]))
Wp = [conj(Lm, j) for j in range(3)]
Wm = [conj(Rm, j) for j in range(3)]
prod_pm = Counter(mm(a, b) for a in Wp for b in Wm)
prod_mp = Counter(mm(b, a) for a in Wp for b in Wm)
rhs = Counter([I2] * 3 + [conj(mm(Lm, Rm), j) for j in range(3)] + [conj(mm(Rm, Lm), j) for j in range(3)])
star = Counter(minv(a) for a in Wp) == Counter(Wm)
show("G R^-1 L; the card's g_C; W_+ W_- = W_- W_+ as multisets; W_+ W_- = 3 I + S_6 as multisets; W_+^* = W_-",
     (RiL, gC, prod_pm == prod_mp, prod_pm == rhs, star), prod_pm == prod_mp and prod_pm == rhs and star)

# the Weil register
def weil(N):
    z = np.exp(2j * np.pi / N); h = (N + 1) // 2; j = np.arange(N)
    rL = np.diag(z ** ((h * j * j) % N))
    G = np.sum(z ** ((j * j) % N))
    rSi = z ** (np.outer(j, j) % N) / G
    rR = rSi @ rL.conj().T @ rSi.conj().T
    rg = rSi @ rSi @ rR.conj().T @ rL
    if PLANT:
        rg = rL @ np.linalg.inv(rR)
    return rL, rR, rg

def orbit(start, n):
    mv = (lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % n), lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % n),
          lambda v: (v[0], (v[0] * v[1] - v[2]) % n, v[1]), lambda v: ((v[0] * v[1] - v[2]) % n, v[1], v[0]))
    seen = {start}; q = deque([start])
    while q:
        v = q.popleft()
        for f in mv:
            u = f(v)
            if u not in seen:
                seen.add(u); q.append(u)
    return sorted(seen)

def perms(O, n):
    ix = {v: i for i, v in enumerate(O)}
    def push(f):
        r = [ix[f(v)] for v in O]
        return sp.csr_matrix((np.ones(len(O)), (r, np.arange(len(O)))), shape=(len(O), len(O)))
    return (push(lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % n)), push(lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % n)),
            push(lambda v: (v[1], v[2], v[0])), sum(1 for v in O if (v[1], v[2], v[0]) == v))

def eig_dims(M, tol=1e-6):
    ev = np.linalg.eigvals(M); w = np.exp(2j * np.pi / 3)
    return [int(np.sum(np.abs(ev - w ** q) < tol)) for q in range(3)]

# X: the chiral excess
rows, good_x = [], True
for start, want in (((3, 3, 3), 6), ((3, 3, 12), 6), ((3, 3, 15), 0)):
    O = orbit(start, 27)
    PL, PR, PC, fixC = perms(O, 27)
    for N in (3, 5, 9, 15):
        rL, rR, rg = weil(N)
        Cj = np.kron(PC.toarray(), rg)
        d = eig_dims(Cj)
        dw = eig_dims(rg)
        exc, pred = d[1] - d[2], fixC * (dw[1] - dw[2])
        rows.append((start, N, len(O), fixC, exc, pred))
        good_x &= exc == pred
        if N in (3, 15):
            good_x &= exc == want
show("X sisters mod 27 at N = 3, 5, 9, 15: (sister, N, points, |Fix(C)|, dim H_1 - dim H_2, |Fix(C)| (d_1 - d_2))",
     rows, good_x)

# W: the coupled six-move sum
def W6(O, n, N):
    PL, PR, PC, _ = perms(O, n)
    rL, rR, rg = weil(N)
    G = sp.kron(PC, sp.csr_matrix(rg)).tocsr()
    Gi = sp.kron(PC.T, sp.csr_matrix(rg.conj().T)).tocsr()
    base = sp.kron(PL, sp.csr_matrix(rL)) + sp.kron(PR, sp.csr_matrix(rR))
    Wp_ = sp.kron(PL, sp.csr_matrix(rL)); Wm_ = sp.kron(PR, sp.csr_matrix(rR))
    acc_p, acc_m, Gk, Gik = Wp_, Wm_, G, Gi
    for _ in range(2):
        acc_p = acc_p + Gk @ Wp_ @ Gik; acc_m = acc_m + Gk @ Wm_ @ Gik
        Gk, Gik = Gk @ G, Gik @ Gi
    return acc_p.tocsr(), acc_m.tocsr()
res = {}
for n in (27, 81):
    O = orbit((3, 3, 3), n)
    Ap, Am = W6(O, n, 3)
    comm = abs(Ap @ Am - Am @ Ap).max()
    W = (Ap + Am).toarray()
    herm = np.abs(W - W.conj().T).max()
    ev = np.linalg.eigvals(W)
    res[n] = (W.shape[0], "%.1e" % comm, "%.1e" % herm, int(np.sum(np.abs(np.abs(ev) - 6) < 1e-8)),
              round(float(np.max(np.abs(ev)) ** 2), 9), float(np.max(ev.real)))
show("W O_M (x) Weil_3 at M = 27, 81: (dimension, ||[W_+, W_-]||, Hermitian defect, eigenvalues of modulus 6, largest "
     "squared modulus, largest real eigenvalue)", {n: res[n][:5] for n in res},
     all(res[n][3] == 0 and float(res[n][1]) < 1e-9 for n in res) and abs(res[27][4] - 28) < 1e-6)
n = 243
O = orbit((3, 3, 3), n)
Ap, Am = W6(O, n, 3)
W = (Ap + Am).tocsr()
fib = {}
for i, v in enumerate(O):
    fib.setdefault(tuple(c % 81 for c in v), []).append(i)
rows_, cols_ = [], []
for c, idx in enumerate(fib.values()):
    for i in idx:
        rows_.append(c); cols_.append(i)
A = sp.csr_matrix((np.full(len(rows_), 1 / 3.0), (rows_, cols_)), shape=(len(fib), len(O)))   # 9-point averages
J = sp.kron(A, sp.identity(3)).tocsr()
def mv(x):
    x = x - J.T @ (J @ x)
    y = W @ x
    return y - J.T @ (J @ y)
op = spl.LinearOperator(W.shape, matvec=mv, dtype=complex)
top = float(np.max(spl.eigsh(op, k=4, which="LA", return_eigenvectors=False).real))
ceil81 = res[81][5]
newdim = W.shape[0] - J.shape[0]
show("W O_243 (x) Weil_3: dimension, the new fibre's dimension, its largest eigenvalue; mod 81's largest; below",
     (W.shape[0], newdim, "%.5f" % top, "%.5f" % ceil81, top < ceil81),
     W.shape[0] == 17496 and newdim == 15552 and abs(top - 5.67209) < 1e-5 and abs(ceil81 - 5.91904) < 1e-5)
sys.exit(0 if ok else 1)
