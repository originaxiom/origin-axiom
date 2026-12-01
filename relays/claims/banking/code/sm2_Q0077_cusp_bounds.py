#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): card Q0077's checkable parts. Over Z: R^-1 L = C, L^-1 R = C^-1, tau K_cusp tau = K_cusp^-1 and the
Jacobians of K_cusp and tau. At mod 9 and 243: ord(L), [L^4, R^4] = K_cusp^-3, K_p = K_cusp^-3 (L^4 R^-4)^9. On O_243: W_+^(C), W_-^(C)
commute with C, swap under tau and commute. On the six curved bundles B_{j,m} (built as in my Q0055): the Lichnerowicz-Weitzenbock law
W_norm|_q^2 = 3 Pi_q + Pi_q T_cusp Pi_q, T_cusp's eigenvalues, and Tr_{q=1}(J_hat) - Tr_{q=2}(J_hat). numpy, scipy, sympy, the
standard library.

    python3 relays/claims/banking/code/sm2_Q0077_cusp.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0077_cusp.py --control  # L in place of K_cusp inside T_cusp: the law must fail
"""
import cmath, math, sys
from collections import Counter
import numpy as np
import scipy.sparse as sps
import sympy as sp
def _bnd(x, b):
    """M15: a residual below the bound this script tests is printed as that bound"""
    return b if x < b else x
CONTROL = "--control" in sys.argv
W3 = cmath.exp(2j * math.pi / 3)
ok = {}

def setup(N):
    f = {"L": lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % N), "R": lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % N),
         "Li": lambda v: (v[0], (v[0] * v[1] - v[2]) % N, v[1]), "Ri": lambda v: ((v[0] * v[1] - v[2]) % N, v[1], v[0]),
         "C": lambda v: (v[1], v[2], v[0]), "tau": lambda v: (v[1], v[0], v[2])}
    O = {(3, 3, 3)}; st = [(3, 3, 3)]
    while st:
        v = st.pop()
        for k in ("L", "R", "Li", "Ri"):
            u = f[k](v)
            if u not in O: O.add(u); st.append(u)
    O = sorted(O); ix = {v: i for i, v in enumerate(O)}
    P = {k: np.array([ix[g(v)] for v in O], dtype=np.int32) for k, g in f.items() if all(g(v) in ix for v in O[:50]) and
         all(g(v) in ix for v in O)}
    return O, ix, P

def inv(p):
    q = np.empty_like(p); q[p] = np.arange(len(p), dtype=p.dtype); return q

def cosets(P, n, b):
    """t_v with t_v(b) = v, by breadth-first search over L, R and their inverses"""
    T = {b: np.arange(n, dtype=np.int32)}; order = [b]; k = 0
    while k < len(order):
        v = order[k]; k += 1
        for g in ("L", "R", "Li", "Ri"):
            u = int(P[g][v])
            if u not in T: T[u] = P[g][T[v]]; order.append(u)
    return T

def stabiliser(r):
    """H_k from the Schreier elements t_{g v}^-1 g t_v, closed under composition; each element as a full permutation"""
    P, n, b = r["P"], r["n"], r["b"]
    T = cosets(P, n, b); Ti = {v: inv(t) for v, t in T.items()}
    els = {np.arange(n, dtype=np.int32).tobytes(): np.arange(n, dtype=np.int32)}
    rng = list(T)
    for v in rng:
        for g in ("L", "R", "C"):
            u = int(P[g][v]); c = Ti[u][P[g][T[v]]]
            els.setdefault(c.tobytes(), c)
    while True:
        new = {}
        for a in list(els.values()):
            for c in list(els.values()):
                d = a[c]
                if d.tobytes() not in els: new[d.tobytes()] = d
        if not new: break
        els.update(new)
    return T, Ti, list(els.values())


# ---------- over Z
x, y, z = sp.symbols("x y z")
M = {"L": (x, z, x * z - y), "R": (z, y, y * z - x), "Li": (x, x * y - z, y), "Ri": (x * y - z, y, x), "C": (y, z, x),
     "Ci": (z, x, y), "tau": (y, x, z)}
def comp(*names):   # comp(a, b, c) = a o b o c
    f = (x, y, z)
    for nme in reversed(names):
        g = M[nme]
        f = tuple(sp.expand(t) for t in g) if f == (x, y, z) else tuple(sp.expand(t.subs({x: f[0], y: f[1], z: f[2]}, simultaneous=True)) for t in g)
    return f
kw = ("Ri", "Li", "R", "L")                                                 # K_cusp = R^-1 o L^-1 o R o L
e1 = comp("Ri", "L") == M["C"]; e2 = comp("Li", "R") == M["Ci"]
K = comp(*kw)
M["K"] = K
Kinv_names = tuple({"R": "Ri", "Ri": "R", "L": "Li", "Li": "L"}[n] for n in reversed(kw))
M["Ki"] = comp(*Kinv_names)
tkt = comp("tau", "K", "tau") == M["Ki"]
jac = lambda f: sp.simplify(sp.Matrix(f).jacobian([x, y, z]).det())
print("DECISIVE: over Z: R^-1 L = C %s, L^-1 R = C^-1 %s, tau K_cusp tau = K_cusp^-1 %s; Jacobian of K_cusp %s, of tau %s"
      % (e1, e2, tkt, jac(K), jac(M["tau"])))
ok["integer"] = e1 and e2 and tkt and jac(K) == 1 and jac(M["tau"]) == -1

# ---------- permutations mod 9 and mod 243
def perms(N):
    O, ix, P = setup(N)
    P["Ci"] = inv(P["C"])
    def w(*names):
        out = np.arange(len(O), dtype=np.int32)
        for nme in reversed(names): out = P[nme][out]
        return out
    return O, ix, P, w
O9, ix9, P9, w9 = perms(9)
def order(p):
    q, k = p.copy(), 1
    while not np.array_equal(q, np.arange(len(p))): q, k = p[q], k + 1
    return k
ordL = order(P9["L"])
O, ix, P, w = perms(243); n = len(O); e = np.arange(n, dtype=np.int32)
def pw(p, k):
    out = e.copy()
    for _ in range(k % 1000): out = p[out]
    return out
Kc = w(*kw); Kci = inv(Kc)
L4, R4 = pw(P["L"], 4), pw(P["R"], 4)
comm = L4[R4[inv(L4)[inv(R4)]]]                       # [a, b] = a o b o a^-1 o b^-1
km3 = pw(Kci, 3)
Kp = km3[pw(L4[inv(R4)], 9)]
b = ix[(3, 3, 3)]
print("DECISIVE: |O_9| = %d, ord(L) there %d; mod 243: [L^4, R^4] = K_cusp^-3 %s; K_p = K_cusp^-3 (L^4 R^-4)^9 fixes (3,3,3) %s, maps "
      "(3,3,6) to %s, has order %d" % (len(O9), ordL, np.array_equal(comm, km3), int(Kp[b]) == b, O[int(Kp[ix[(3, 3, 6)]])],
      order(Kp)))
ok["words"] = ordL == 4 and np.array_equal(comm, km3) and int(Kp[b]) == b and O[int(Kp[ix[(3, 3, 6)]])] == (165, 84, 6)

# ---------- W_+^(C), W_-^(C) on O_243
pm = lambda p: sps.csc_matrix((np.ones(n), (p, np.arange(n))), shape=(n, n))
X = P["C"][P["L"][P["Ci"]]]; Xi = inv(X)
Wp = pm(P["L"]) + pm(X) + pm(P["Ri"]); Wm = pm(P["R"]) + pm(P["Li"]) + pm(Xi)
Cm, Tm = pm(P["C"]), pm(P["tau"])
nz = lambda A: abs(A).max() if A.nnz else 0
print("DECISIVE: on O_243: [C, W_+] = %d, [C, W_-] = %d, tau W_+ tau - W_- = %d, [W_+, W_-] = %d (largest entries)"
      % (nz(Cm @ Wp - Wp @ Cm), nz(Cm @ Wm - Wm @ Cm), nz(Tm @ Wp @ Tm - Wm), nz(Wp @ Wm - Wm @ Wp)))
ok["weave"] = nz(Cm @ Wp - Wp @ Cm) == 0 and nz(Cm @ Wm - Wm @ Cm) == 0 and nz(Tm @ Wp @ Tm - Wm) == 0 and nz(Wp @ Wm - Wm @ Wp) == 0

# ---------- the six curved bundles
r5 = {"P": P, "n": n, "b": b}
T, Ti, Hels = stabiliser(r5)
probe = np.arange(0, n, max(1, n // 60))[:60]
key = {tuple(h[probe]): h.tobytes() for h in Hels}
ab = {}
for a_ in range(3):
    for bb in range(3):
        g = e.copy()
        for _ in range(a_): g = P["C"][g]
        for _ in range(bb): g = Kp[g]
        ab[g.tobytes()] = (a_, bb)
def cocycle(g):
    rows = np.array([int(g[v]) for v in range(n)]); ph = [key[tuple(Ti[int(g[v])][g[T[v][probe]]])] for v in range(n)]
    return rows, ph
KT = P["L"] if CONTROL else Kc
gens = {"L": P["L"], "R": P["R"], "Li": P["Li"], "Ri": P["Ri"], "X": X, "Xi": Xi, "C": P["C"], "K": KT, "Ki": inv(KT)}
cyc = {k_: cocycle(g) for k_, g in gens.items()}
law_err, Teig, jtr, herm = 0.0, {}, {}, 0.0
for j in range(3):
    for m in (1, 2):
        psi = {h: W3 ** (j * a_ + m * bb) for h, (a_, bb) in ab.items()}
        op = {k_: sps.csc_matrix((np.array([psi[p_] for p_ in c[1]]), (c[0], np.arange(n))), shape=(n, n)) for k_, c in cyc.items()}
        W = op["L"] + op["R"] + op["Li"] + op["Ri"] + op["X"] + op["Xi"]
        Cb = op["C"]; Cb2 = Cb @ Cb
        Tc = sum(Cr @ (op["K"] + op["Ki"]) @ Cri for Cr, Cri in
                 ((sps.identity(n, format="csc"), sps.identity(n, format="csc")), (Cb, Cb2), (Cb2, Cb)))
        J = (2 * W3 + 1) * sum(Cr @ (op["K"] - op["Ki"]) @ Cri for Cr, Cri in
                                ((sps.identity(n, format="csc"), sps.identity(n, format="csc")), (Cb, Cb2), (Cb2, Cb)))
        herm = max(herm, nz(J - J.conj().T))
        tr = {}
        for q in range(3):
            Pq = (sps.identity(n, dtype=complex, format="csc") + W3 ** (-q) * Cb + W3 ** (-2 * q) * Cb2) / 3
            seen = set(); cols = []
            for v in range(n):
                if v in seen: continue
                seen |= {v, int(P["C"][v]), int(P["C"][P["C"][v]])}
                col = Pq[:, v].toarray().ravel()
                if np.linalg.norm(col) > 1e-9: cols.append(col / np.linalg.norm(col))
            Q = sps.csc_matrix(np.array(cols).T)
            A = (Q.conj().T @ W @ Q).toarray() / (2 if q == 0 else 1)
            Tq = (Q.conj().T @ Tc @ Q).toarray()
            law_err = max(law_err, abs(A @ A - 3 * np.eye(A.shape[0]) - Tq).max())
            Teig[(j, m, q)] = sorted(set(round(float(t), 6) for t in np.linalg.eigvalsh((Tq + Tq.conj().T) / 2)))
            tr[q] = np.trace((Q.conj().T @ J @ Q).toarray()).real
        jtr[(j, m)] = int(round(tr[1] - tr[2]))
print("DECISIVE: on the six curved bundles B_{j,m}: W_norm|_q^2 = 3 Pi_q + Pi_q T_cusp Pi_q to %.1e; J_hat_cusp Hermitian to %.1e"
      % (_bnd(law_err, 1e-9), _bnd(herm, 1e-9)))
print("DECISIVE: T_cusp on B_{0,1}: -3, 0, 3 among its eigenvalues in each sector %s" % [set([-3.0, 0.0, 3.0]) <= set(Teig[(0, 1, q)]) for q in range(3)])
print("DECISIVE: Tr_{q=1}(J_hat_cusp) - Tr_{q=2}(J_hat_cusp) on B_{j,m}: %s" % jtr)
ok["bundles"] = law_err < 1e-9 and herm < 1e-9 and jtr[(0, 1)] == -18 and all(set([-3.0, 0.0, 3.0]) <= set(Teig[(0, 1, q)]) for q in range(3))
print("NOT COMPUTED: the K_27 summands of B_{j,m} and J_hat_cusp's core, quotients N_0, N_+, N_- and commutator ranks [18, 14, 16] on "
      "them; everything at mod 729 (|G_6| = 114791256, H_6 of order 2187 and its commutator 27, A_6 and its duals, the 81 bundles, "
      "[34992, 17280, 216], [74, 71, 71] and the [23, 24, 25] staircase): beyond what I can certify within one card")
print("RESULT: %s; the card is not decidable by me in full" % ", ".join("%s %s" % (k_, "holds" if v else "fails") for k_, v in ok.items()))
sys.exit(0 if all(ok.values()) and not CONTROL else 1)
