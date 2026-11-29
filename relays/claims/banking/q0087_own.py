#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0087: an own recomputation from the card's definitions, sharing nothing with the
producer's code (the halving read as in this seat's Q0052).
  G |G_N| for N = 27, 81, 243 (sympy's Schreier-Sims on <L, R, C>), |O_N|, the stabiliser orders.
  X chi_1 well defined: |<(P_L, w^2), (P_R, w)>| on O_N x Z_3 against |G_N|; X = C L C^-1, C = R^-1 L as maps.
  B the twisted model C_j = w^j P_C, s_j on l^2(O_N): the C_j-sectors, the q = 0 spectrum halved, the core, the
    exceptional modes, N = 27, 81, 243, j = 0, 1, 2; the ninth-root values in q = 1, 2; the Mackey intertwiner from the
    induced bundle (coset representatives by search) at N = 27, 81.
  W Weil_3(+1): neg_i's eigenspaces, u_+'s character; on O_N (x) u_- the walk W_+ + W_- and spec(q=1) - spec(q=2).
  P m004: g (LR) g^-1, tr rho_1([a, b]) and its conjugate, the Pin(3) lift on Gamma_chir.
    python3 relays/claims/banking/q0087_own.py                  the decisive run
    python3 relays/claims/banking/q0087_own.py --plant-chi      the failing control: chi_1(R) = w^2, which must fail to
                                                                be a homomorphism
Exit 0 when every recomputed value comes out as the card states; 1 otherwise."""
import sys
from collections import deque, Counter
import numpy as np
import scipy.sparse as sps
from sympy.combinatorics import Permutation, PermutationGroup

ARGS = sys.argv[1:]
if ARGS not in ([], ["--plant-chi"]):
    print("usage: no argument, or --plant-chi"); sys.exit(2)
PLANT = ARGS == ["--plant-chi"]
ok = True
def show(label, got, good):
    global ok
    print("DECISIVE: %s %s" % (label, got), flush=True)
    if not good:
        ok = False
w = np.exp(2j * np.pi / 3)
CH = {"L": 2, "R": 2 if PLANT else 1}

def mv(n):
    return dict(L=lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % n), R=lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % n),
                Li=lambda v: (v[0], (v[0] * v[1] - v[2]) % n, v[1]), Ri=lambda v: ((v[0] * v[1] - v[2]) % n, v[1], v[0]),
                X=lambda v: (v[1], (v[1] * v[2] - v[0]) % n, v[2]), Xi=lambda v: ((v[0] * v[2] - v[1]) % n, v[0], v[2]),
                C=lambda v: (v[1], v[2], v[0]), Ci=lambda v: (v[2], v[0], v[1]))
def orbit(n):
    m = mv(n); seen = {(3, 3, 3)}; q = deque([(3, 3, 3)]); word = {(3, 3, 3): 0}
    while q:
        v = q.popleft()
        for k, c in (("L", CH["L"]), ("R", CH["R"]), ("Li", -CH["L"]), ("Ri", -CH["R"])):
            u = m[k](v)
            if u not in seen:
                seen.add(u); q.append(u); word[u] = (word[v] + c) % 3      # chi_1(t_u) as a power of w
    return sorted(seen), word

data = {}
for n in (27, 81, 243):
    O, tw = orbit(n); ix = {v: i for i, v in enumerate(O)}; m = mv(n)
    perm = {k: [ix[m[k](v)] for v in O] for k in m}
    G = PermutationGroup([Permutation(perm["L"]), Permutation(perm["R"]), Permutation(perm["C"])])
    order = int(G.order())
    N = len(O)
    ext = lambda k: Permutation([3 * perm[k][i] + (c + CH[k]) % 3 for i in range(N) for c in range(3)])
    Gx = PermutationGroup([ext("L"), ext("R")])
    data[n] = (O, ix, perm, tw, order, int(Gx.order()))
maps_ok = all(mv(27)["C"](mv(27)["L"](mv(27)["Ci"](v))) == mv(27)["X"](v) and
              mv(27)["Ri"](mv(27)["L"](v)) == mv(27)["C"](v) for v in data[27][0])
show("G |G_N| = |<L, R, C>| on O_N for N = 27, 81, 243; |O_N|; stabiliser orders",
     ([data[n][4] for n in data], [len(data[n][0]) for n in data], [data[n][4] // len(data[n][0]) for n in data]),
     [data[n][4] for n in data] == [216, 1944, 52488] and [data[n][4] // len(data[n][0]) for n in data] == [3, 3, 9])
show("X |<(P_L, w^2), (P_R, w)>| on O_N x Z_3 against |G_N| (chi_1 well defined); X = C L C^-1 and C = R^-1 L as maps",
     ([(data[n][5], data[n][4]) for n in data], maps_ok), all(data[n][5] == data[n][4] for n in data) and maps_ok)

def P(perm_list, N):
    return sps.csr_matrix((np.ones(N), (perm_list, np.arange(N))), shape=(N, N))
def cycles(Cp):
    seen, cyc = set(), []
    for i in range(len(Cp)):
        if i in seen:
            continue
        c = [i]; j = Cp[i]
        while j != i:
            c.append(j); j = Cp[j]
        seen.update(c); cyc.append(c)
    return cyc
def sector_basis(cyc, N, r, fvec=None):
    """columns: for each C-cycle with P_C eigenvalue w^r available, sum_k w^(-r k) e_{C^k v} (x) fvec"""
    rows, cols, vals, col = [], [], [], 0
    d = 1 if fvec is None else len(fvec)
    for c in cyc:
        if len(c) == 1 and r % 3:
            continue
        for k, idx in enumerate(c):
            amp = (w ** (-r * k)) / np.sqrt(len(c))
            for a in range(d):
                f = 1 if fvec is None else fvec[a]
                if f != 0:
                    rows.append(idx * d + a); cols.append(col); vals.append(amp * f)
        col += 1
    return sps.csr_matrix((vals, (rows, cols)), shape=(N * d, col))
NINE = sorted({s * 2 * np.cos(2 * np.pi * k / 9) for k in (1, 2, 4) for s in (1, -1)})
mark, nine, inter = {}, {}, {}
for n in (27, 81, 243):
    O, ix, perm, tw, order, _ = data[n]; N = len(O)
    Pm = {k: P(perm[k], N) for k in ("L", "R", "Li", "Ri", "X", "Xi", "C")}
    cyc = cycles(perm["C"])
    for jj in range(3):
        s = (w ** (-jj) * (Pm["L"] + Pm["X"] + Pm["Ri"]) + w ** jj * (Pm["R"] + Pm["Li"] + Pm["Xi"])).tocsr()
        Cj = (w ** jj * Pm["C"]).tocsr()
        herm = abs(s - s.conj().T).max() < 1e-12 and abs(Cj @ s - s @ Cj).max() < 1e-12
        spec, raw = [], []
        for q in range(3):
            r = (q - jj) % 3                    # P_C eigenvalue w^r on sector q of C_j
            Bq = sector_basis(cyc, N, r)
            ev = np.linalg.eigvalsh((Bq.conj().T @ s @ Bq).toarray())
            raw.append(list(ev)); spec.append(Counter(round(float(x), 4) + 0.0 for x in ev))
        half = Counter(round(x / 2, 4) + 0.0 for x in raw[0])
        core = half & spec[1] & spec[2]
        exc = [sorted(((half if k == 0 else spec[k]) - core).elements()) for k in range(3)]
        want = [[-3.0, 0.0, 3.0] if k == jj else [] for k in range(3)]
        mark[(n, jj)] = (herm, exc, exc == want)
        if n in (81, 243):
            cnt = [[sum(1 for x in raw[q] if abs(x - t) < 1e-6) for t in NINE] for q in (1, 2)]
            nine[(n, jj)] = cnt[0] == cnt[1] and all(c > 0 for c in cnt[0])
        if n in (27, 81) and jj == 1:
            # the induced bundle: g e_v = chi_1(t_v^-1 g^-1 t_{gv})^-1 ... written through chi_1's values on representatives
            res = 0.0
            U = np.diag([w ** (-tw[v]) for v in O])           # (U psi)(v) = chi_1(t_v)^-1 psi(v), the card's U_{k,1}
            for k in ("L", "R"):
                D = np.zeros((N, N), complex)
                for i, v in enumerate(O):
                    gv = perm[k][i]
                    s_ = (CH[k] + tw[v] - tw[O[gv]]) % 3          # chi_1 of the stabiliser element t_{gv}^-1 g t_v
                    D[gv, i] = w ** s_
                tw_op = w ** CH[k] * Pm[k].toarray()
                res = max(res, np.abs(np.linalg.inv(U) @ D @ U - tw_op).max())
            inter[n] = res
show("B the twisted bundles B_j on O_N, N = 27, 81, 243, j = 0, 1, 2: s_j Hermitian and commuting with C_j; exceptional modes "
     "by sector after halving q = 0 (the marker [-3, 0, 3] in q = j and nothing else): count of the nine",
     ({"%d,%d" % k: v[1] for k, v in mark.items()}, sum(v[2] and v[0] for v in mark.values())),
     sum(v[2] and v[0] for v in mark.values()) == 9)
show("B the six values +-2 cos(2 pi m/9), m = 1, 2, 4, in q = 1 and q = 2 with equal positive multiplicity (N = 81, 243, all j); "
     "the Mackey intertwiner's residual at N = 27, 81",
     (sum(nine.values()), len(nine), {n: "%.1e" % r for n, r in inter.items()}),
     all(nine.values()) and all(r < 1e-12 for r in inter.values()))

# W
lw = np.diag([1, w ** 2, w ** 2])
sinv = np.array([[w ** (a * c) for c in range(3)] for a in range(3)]) / (1 + 2 * w ** 2)
rw = sinv @ lw.conj().T @ sinv.conj().T
negi = sinv @ sinv
c3 = negi @ rw.conj().T @ lw
up = np.array([0, 1, -1]) / np.sqrt(2)
chars = [complex(np.vdot(up, M @ up)) for M in (lw, rw, c3)]
up_ok = all(np.allclose(M @ up, ch * up) for M, ch in zip((lw, rw, c3), chars))
ev_negi = np.linalg.eigvals(negi)
Um = np.array([[1, 0], [0, 1 / np.sqrt(2)], [0, 1 / np.sqrt(2)]], dtype=complex)
um_ok = np.allclose(negi @ Um, -Um)
xw = c3 @ lw @ np.linalg.inv(c3)
virt = {}
for n in (27, 81, 243):
    O, ix, perm, tw, order, _ = data[n]; N = len(O)
    Pm = {k: P(perm[k], N) for k in ("L", "R", "Li", "Ri", "X", "Xi", "C")}
    def red(M):
        return Um.conj().T @ M @ Um
    rho = {"L": red(lw), "X": red(xw), "Ri": red(np.linalg.inv(rw)), "R": red(rw), "Li": red(np.linalg.inv(lw)),
           "Xi": red(np.linalg.inv(xw)), "C": red(c3)}
    T = sum(sps.kron(Pm[k], sps.csr_matrix(rho[k])) for k in ("L", "X", "Ri", "R", "Li", "Xi")).tocsr()
    Cj = sps.kron(Pm["C"], sps.csr_matrix(rho["C"])).tocsr()
    lam, F = np.linalg.eig(rho["C"])
    cyc = cycles(perm["C"])
    sp_ = []
    for q in (1, 2):
        blocks = []
        for a_ in range(2):
            sa = int(round(np.angle(lam[a_]) / (2 * np.pi / 3))) % 3
            blocks.append(sector_basis(cyc, N, (q - sa) % 3, F[:, a_] / np.linalg.norm(F[:, a_])))
        Bq = sps.hstack(blocks).tocsr()
        Mq = (Bq.conj().T @ T @ Bq).toarray(); Gq = (Bq.conj().T @ Bq).toarray()
        Lc = np.linalg.cholesky(Gq); Li_ = np.linalg.inv(Lc)
        sp_.append(Counter(round(float(x), 6) + 0.0 for x in np.linalg.eigvalsh(Li_ @ Mq @ Li_.conj().T)))
        resid = abs(Cj @ Bq - w ** q * Bq).max()
        assert resid < 1e-10, ("sector basis", n, q, resid)
    virt[n] = (sorted((sp_[0] - sp_[1]).elements()), sorted((sp_[1] - sp_[0]).elements()),
               bool(abs(T - T.conj().T).max() < 1e-12))
want_v = sorted([round(-3 * np.sqrt(2), 6), -3.0, 3.0, round(3 * np.sqrt(2), 6)])
show("W Weil_3(+1): neg_i's eigenvalues; u_+ an eigenvector of (l_w, r_w, c3_w) with characters; u_- in neg_i = -1; on O_N (x) u_-, "
     "N = 27, 81, 243: spec(q=1) minus spec(q=2), spec(q=2) minus spec(q=1), Hermitian",
     (sorted(np.round(ev_negi.real, 6).tolist()), up_ok, [("%.3f%+.3fi" % (c.real, c.imag)) for c in chars], um_ok, virt),
     up_ok and np.allclose(chars, [w ** 2, w, w]) and um_ok and
     all(v[0] == want_v and v[1] == [0.0] and v[2] for v in virt.values()))

# P
LR = np.array([[2, 1], [1, 1]]); g = np.array([[-1, -1], [2, 1]])
rev = np.array_equal(g @ LR @ np.round(np.linalg.inv(g)).astype(int), np.round(np.linalg.inv(LR)).astype(int))
a_ = np.array([[1, 1], [0, 1]], dtype=complex); b_ = np.array([[1, 0], [-w, 1]], dtype=complex)
comm = lambda A, B: A @ B @ np.linalg.inv(A) @ np.linalg.inv(B)
t1 = np.trace(comm(a_, b_)); t2 = np.trace(comm(np.conj(a_), np.conj(b_)))
s1 = np.array([[0, 1], [1, 0]], dtype=complex); s2 = np.array([[0, -1j], [1j, 0]]); s3 = np.diag([1, -1]).astype(complex)
Gm = [np.kron(s1, s) for s in (s1, s2, s3)]; Gch = np.kron(s3, np.eye(2))
upin = Gm[2] @ (np.eye(4) - Gm[0] @ Gm[1]) / np.sqrt(2)
flip = np.allclose(upin @ Gch @ np.linalg.inv(upin), -Gch)
show("P det g; g (LR) g^-1 = (LR)^-1; tr rho_1([a, b]) against 1 - w; tr conj(rho_1)([a, b]) against 1 - w^2; u_Pin Gamma_chir "
     "u_Pin^-1 = -Gamma_chir", (int(round(np.linalg.det(g))), rev, bool(abs(t1 - (1 - w)) < 1e-12), bool(abs(t2 - (1 - w ** 2)) < 1e-12),
                                bool(abs(t1 - t2) > 1), flip),
     rev and abs(t1 - (1 - w)) < 1e-12 and abs(t2 - (1 - w ** 2)) < 1e-12 and flip)
sys.exit(0 if ok else 1)
