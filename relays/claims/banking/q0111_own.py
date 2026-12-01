#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0111: an own recomputation of part of the claim card from its definitions, sharing
nothing with the producer's code. Derivation only: no value is compared with a measured one.
  G |G_k| and |O_{3^k}| for k = 3, 4, 5 (orbit of the pair ((3,3,3), (3,3,6)) under C and sigma, left action);
  B on B_j = Ind_{<C>}^{G_k}(psi_j) at mod 27 and 81: sigma^2 = I, C^3 = I, Delta_r for r = 0..6;
  K K_p from its word R^27 L^2 R^3 L^2 R^4 (right to left) on the pair;
  C on the nine curved bundles B_{j,m} = Ind_{H_5}^{G_5}(psi_{j,m}) at mod 243: Delta_r, r = 0..6 (sparse traces), the
    conjugation duality and kappa_ch;
  W the card's Weil factor (T, S) for both lattices: S^2 and (S T)^3 against -P_flip;
  I dim Hom_{SL(2,Z)}(H_3^{+-}, B_j) at mod 27, with L <-> T and R <-> S T^-1 S^-1;
  J the Gram pair H(L) = M M^H from the lattice series (50 digits), J under the raw, K_spin, U_spin and K_even bridges at
    tau = 1/5 + 3i/2 and tau = 2.2678 i, the mirror and kappa symmetries, and U(3) invariance;
  D D_ch = F_3^H diag(0, 1, -1) F_3 = (i/sqrt3)(T_3 - T_3^-1), {D_ch, P_flip} = 0, [T_3, D_ch] = 0.
    python3 relays/claims/banking/q0111_own.py               the decisive run
    python3 relays/claims/banking/q0111_own.py --control     the failing control: psi_j trivial for every j
Exit 0 when the run computed (its findings are in the decisive lines); with --control, 1 when the card's outcome is lost."""
import sys
from collections import deque
import numpy as np

ARGS = sys.argv[1:]
if ARGS not in ([], ["--control"]):
    print("usage: no argument, or --control"); sys.exit(2)
CONTROL = ARGS == ["--control"]
ok = True


def show(label, got, good):
    global ok
    print("DECISIVE: %s %s" % (label, got), flush=True)
    if not good:
        ok = False


def gens(n):
    return {"C": lambda v: (v[1], v[2], v[0]), "s": lambda v: (v[1], v[0], (v[0] * v[1] - v[2]) % n)}


def pair_orbit(n):
    g = gens(n)
    start = ((3, 3, 3), (3, 3, 6))
    seen = {start}; dq = deque([start])
    while dq:
        a, b = dq.popleft()
        for f in g.values():
            nb = (f(a), f(b))
            if nb not in seen:
                seen.add(nb); dq.append(nb)
    return seen


orders = []
for k in (3, 4, 5):
    P = pair_orbit(3 ** k)
    orders.append((len(P), len({a for a, _ in P})))
show("G (|G_k|, |O_3^k|) for k = 3, 4, 5:", orders, orders == [(216, 72), (1944, 648), (52488, 5832)])

w = np.exp(2j * np.pi / 3)


def bundle(n, j):
    g = gens(n)
    om, om2 = (3, 3, 3), (3, 3, 6)
    word = {om: []}; order = [om]; dq = deque([om])
    while dq:
        v = dq.popleft()
        for nm in ("C", "s"):
            u = g[nm](v)
            if u not in word:
                word[u] = word[v] + [nm]; order.append(u); dq.append(u)
    ix = {v: i for i, v in enumerate(order)}
    def apply(wd, p):
        for nm in wd:
            p = g[nm](p)
        return p
    Hpts = [om2, g["C"](om2), g["C"](g["C"](om2))]                  # C^a (omega'), a = 0, 1, 2
    tH = {v: [apply(word[v], h) for h in Hpts] for v in order}
    N = len(order)
    mats = {}
    for nm in ("C", "s"):
        M = np.zeros((N, N), dtype=complex)
        for v in order:
            u = g[nm](v)
            p = g[nm](apply(word[v], om2))
            a = tH[u].index(p)
            M[ix[u], ix[v]] = 1 if CONTROL else w ** (j * a)
        mats[nm] = M
    return mats


bres = {}
inv_ok = True
for n in (27, 81):
    for j in range(3):
        M = bundle(n, j)
        Cm, Sm = M["C"], M["s"]
        I = np.eye(len(Cm))
        inv_ok &= np.allclose(Sm @ Sm, I) and np.allclose(Cm @ Cm @ Cm, I)
        Ci = Cm @ Cm
        Lm, Rm = Sm @ Ci, Sm @ Cm
        Xm = Cm @ Sm @ Cm
        W = Lm + Rm + np.linalg.inv(Lm) + np.linalg.inv(Rm) + Xm + np.linalg.inv(Xm)
        Pi = {q: (I + w ** (-q) * Cm + w ** (-2 * q) * Ci) / 3 for q in (1, 2)}
        D, Wr = [], I.copy()
        for r in range(7):
            D.append(int(round(np.trace(Pi[1] @ Wr).real - np.trace(Pi[2] @ Wr).real)))
            Wr = Wr @ W
        bres[(n, j)] = D
want = {0: [0] * 7, 1: [3, 0, 18, 0, 162, 0, 1458], 2: [-3, 0, -18, 0, -162, 0, -1458]}
good_b = inv_ok and all(bres[(n, j)] == want[j] or (j and bres[(n, j)] == [-x for x in want[j]])
                        for n in (27, 81) for j in range(3)) and bres[(27, 1)] == [-x for x in bres[(27, 2)]]
show("B sigma^2 = I and C^3 = I on every B_j; Delta_r (r = 0..6) for (mod, j):", (bool(inv_ok), bres), good_b)
# K_p and the curved bundles at mod 243
import scipy.sparse as sps
n5 = 243
g5 = gens(n5)
def word_apply(wd, p):                     # right-to-left word: the last letter acts first
    for nm in reversed(wd):
        p = g5[nm](p) if nm in ("C", "s") else nm(p)
    return p
Ci5 = lambda v: (v[2], v[0], v[1])
Lw = lambda v: g5["s"](Ci5(v))             # L = sigma C^-1
Rw = lambda v: g5["s"](g5["C"](v))         # R = sigma C
KP = [Rw] * 27 + [Lw] * 2 + [Rw] * 3 + [Lw] * 2 + [Rw] * 4
def Kp(v):
    return word_apply(KP, v)
om, om2 = (3, 3, 3), (3, 3, 6)
k1 = Kp(om2); k2 = Kp(k1); k3 = Kp(k2)
kp_ok = (Kp(om) == om and k1 == (165, 84, 6) and k2 == (84, 165, 6) and k3 == om2
         and Kp(g5["C"](om2)) == g5["C"](k1) and Kp(g5["C"](om)) == g5["C"](Kp(om)))
show("K K_p(3,3,3) = (3,3,3), K_p(3,3,6) = (165,84,6), K_p^2(3,3,6) = (84,165,6), K_p^3 = I, C K_p = K_p C (on the pair):",
     (k1, k2, bool(kp_ok)), kp_ok)
Hpts = {}
for a_ in range(3):
    for b_ in range(3):
        p = om2
        for _ in range(b_):
            p = Kp(p)
        for _ in range(a_):
            p = g5["C"](p)
        Hpts[p] = (a_, b_)
word = {om: []}; order = [om]; dq = deque([om])
while dq:
    v = dq.popleft()
    for nm in ("C", "s"):
        u = g5[nm](v)
        if u not in word:
            word[u] = [nm] + word[v]; order.append(u); dq.append(u)
ix = {v: i for i, v in enumerate(order)}
N5 = len(order)
tH = {v: {word_apply(word[v], h): ab for h, ab in Hpts.items()} for v in order}
def curved(j, m):
    mats = {}
    for nm in ("C", "s"):
        rows, cols, vals = [], [], []
        for v in order:
            u = g5[nm](v)
            pnt = g5[nm](word_apply(word[v], om2))
            a_, b_ = tH[u][pnt]
            rows.append(ix[u]); cols.append(ix[v])
            vals.append(1 if CONTROL else w ** (j * a_ + m * b_))
        mats[nm] = sps.csr_matrix((vals, (rows, cols)), shape=(N5, N5), dtype=complex)
    return mats
def tr_prod(A, B):
    return complex(A.multiply(B.T).sum())
curv, dual_ok = {}, True
for j in range(3):
    for m in range(3):
        M = curved(j, m)
        Cm, Sm = M["C"], M["s"]
        Ci = Cm @ Cm
        Lm, Rm, Xm = Sm @ Ci, Sm @ Cm, Cm @ Sm @ Cm
        W = Lm + Rm + Lm.conj().T + Rm.conj().T + Xm + Xm.conj().T     # monomial unitaries: inverse = adjoint
        Ipow = sps.identity(N5, dtype=complex, format="csr")
        Wp = {0: Ipow, 1: W}
        Wp[2] = W @ W; Wp[3] = Wp[2] @ W
        Ck = {0: Ipow, 1: Cm, 2: Ci}
        D = []
        for r in range(7):
            a_, b_ = min(r, 3), r - min(r, 3)
            trk = [tr_prod(Ck[k] @ Wp[a_], Wp[b_]) for k in range(3)]
            tq = {q: sum(w ** (-q * k) * trk[k] for k in range(3)) / 3 for q in (1, 2)}
            D.append(int(round((tq[1] - tq[2]).real)))
        curv[(j, m)] = D
for j in range(3):
    for m in range(3):
        dual_ok &= curv[((-j) % 3, (-m) % 3)] == [-x for x in curv[(j, m)]]
wantc = {(0, 0): [0] * 7, (1, 0): [3, 0, 18, 0, 162, 0, 1458], (0, 1): [0, 0, 0, 0, 36, 0, 324],
         (1, 1): [3, 0, 18, 0, 90, 0, 486], (1, 2): [3, 0, 18, 0, 126, 0, 810]}
match = all(curv[k] == v or curv[k] == [-x for x in v] for k, v in wantc.items())
kappa = curv[(0, 1)][4] / (72 + 36)
show("C Delta_r on the nine B_{j,m} at mod 243; duality Delta(B_{-j,-m}) = -Delta(B_{j,m}); kappa_ch = Delta_4(B_{0,1})/108:",
     (curv, bool(dual_ok), kappa), match and dual_ok and abs(abs(kappa) - 1 / 3) < 1e-12)

# the Weil factor as the card writes it, and the intertwiners at mod 27
Pf = np.array([[1, 0, 0], [0, 0, 1], [0, 1, 0]])
def weil_card(r):
    if r == 2:
        T = np.diag([1, w ** 2, w ** 2]); S = np.array([[(1j / np.sqrt(3)) * w ** (-a * b) for b in range(3)] for a in range(3)])
    else:
        T = np.diag([1, w, w]); S = np.array([[(-1j / np.sqrt(3)) * w ** (a * b) for b in range(3)] for a in range(3)])
    return T, S
wrows = []
Bev = np.array([[1, 0], [0, 1 / np.sqrt(2)], [0, 1 / np.sqrt(2)]], dtype=complex)
Bod = np.array([[0], [1 / np.sqrt(2)], [-1 / np.sqrt(2)]], dtype=complex)
def hom_dim(hL, hR, UL, UR):
    d = hL.shape[0]; nn = UL.shape[0]
    A = np.vstack([np.kron(h.T, np.eye(nn)) - np.kron(np.eye(d), U) for h, U in ((hL, UL), (hR, UR))])
    sv = np.linalg.svd(A, compute_uv=False)
    return int(np.sum(sv < 1e-8 * max(1, sv.max())))
B27 = {}
for j in range(3):
    M = bundle(27, j)
    B27[j] = (M["s"] @ M["C"] @ M["C"], M["s"] @ M["C"])      # (L, R) = (sigma C^-1, sigma C)
homs = {}
for r, nm in ((2, "L_15"), (1, "L'_15")):
    T, S = weil_card(r)
    S2 = S @ S; ST3 = np.linalg.matrix_power(S @ T, 3)
    wrows.append((nm, bool(np.allclose(S2, -Pf)), bool(np.allclose(ST3, -Pf))))
    # the register's own rho(L) (Weil(3, r), rho(L) = diag(z^(r h j^2))) is the inverse of the card's T, so the Markoff
    # L is read as T^-1 and R as S T S^-1; the other orientation is printed as information
    Ti = np.linalg.inv(T)
    for blk, B in (("+", Bev), ("-", Bod)):
        hL, hR = B.conj().T @ Ti @ B, B.conj().T @ (S @ T @ np.linalg.inv(S)) @ B
        homs["%s %s" % (nm, blk)] = [hom_dim(hL, hR, *B27[j]) for j in range(3)]
show("W S^2 = -P_flip and (S T)^3 = -P_flip for the card's (T, S):", wrows, all(x[1] and x[2] for x in wrows))
hom_ok = (homs["L_15 +"] == [0, 0, 0] and homs["L'_15 +"] == [0, 0, 0] and homs["L_15 -"] == [0, 0, 1]
          and homs["L'_15 -"] == [0, 1, 0])
show("I dim Hom_{SL(2,Z)}(H_3^{+-}, B_j) at mod 27 (Markoff L <-> T^-1, R <-> S T S^-1):", homs, hom_ok)
rL3 = np.diag([np.exp(2j * np.pi / 3) ** ((2 * 2 * jj * jj) % 3) for jj in range(3)])
print("information: rho(L) of Weil(3, 2) equals the card's T^-1 for L_15: %s; with L <-> T the odd-block pairing is the "
      "conjugate one (L_15 with B_1, L'_15 with B_2) (not decisive)" % bool(np.allclose(rL3, np.linalg.inv(weil_card(2)[0]))))

# the three-lock theorem for J, 50 digits
import mpmath as mpm
mpm.mp.dps = 70
mw = mpm.exp(2j * mpm.pi / 3)
def theta_H(a, b, c, tau):
    g0, g1 = 2 * c, -b
    th = []
    for r in range(15):
        s_ = mpm.mpc(0)
        for mm in range(-11, 12):
            for nn in range(-11, 12):
                x = mm + mpm.mpf(r * g0) / 15; y = nn + mpm.mpf(r * g1) / 15
                s_ += mpm.exp(2j * mpm.pi * tau * (a * x * x + b * x * y + c * y * y))
        th.append(s_)
    M = mpm.matrix([[th[(10 * a3 + 6 * a5) % 15] for a5 in range(5)] for a3 in range(3)])
    return M * M.H
T3m = mpm.matrix([[0, 0, 1], [1, 0, 0], [0, 1, 0]])
Dm = (1j / mpm.sqrt(3)) * (T3m - T3m.T)
Kev = mpm.eye(3) + (T3m + T3m.T) / 3
def J(Hu, Hd):
    comm = Hu * Hd - Hd * Hu
    def disc(H):
        e = sorted([mpm.re(x) for x in mpm.eighe(H)[0]])
        return (e[1] - e[0]) * (e[2] - e[0]) * (e[2] - e[1])
    return -mpm.im(mpm.det(comm)) / (2 * disc(Hu) * disc(Hd))
def bridges(tau, kappa):
    H15, H15p = theta_H(1, 1, 4, tau), theta_H(2, 1, 2, tau)
    K = mpm.eye(3) + kappa * Dm
    U = mpm.expm(1j * kappa * Dm)
    return {"raw": J(H15, H15p), "K_spin": J(K * H15 * K, H15p), "U_spin": J(U * H15 * U.H, H15p),
            "K_even": J(Kev * H15 * Kev, H15p)}
tg = mpm.mpf(1) / 5 + mpm.mpf(3) / 2 * 1j
ti = mpm.mpf("2.2678") * 1j
k3 = mpm.mpf(1) / 3
Jg = bridges(tg, k3)
Jm = bridges(-mpm.conj(tg), k3)
Jn = bridges(tg, -k3)
Ji = bridges(ti, k3)
J0 = bridges(tg, 0)
small = lambda x, e: abs(x) < mpm.mpf(10) ** (-e)
locks = {"raw (kappa = 1/3) J = 0": small(Jg["raw"], 38), "K_even J = 0": small(Jg["K_even"], 38),
         "kappa = 0 J = 0": small(J0["K_spin"], 38) and small(J0["U_spin"], 38),
         "Re tau = 0 J = 0": small(Ji["K_spin"], 35) and small(Ji["U_spin"], 35),
         "mirror odd": small(Jm["K_spin"] + Jg["K_spin"], 38) and small(Jm["U_spin"] + Jg["U_spin"], 38),
         "kappa even": small(Jn["K_spin"] - Jg["K_spin"], 38) and small(Jn["U_spin"] - Jg["U_spin"], 38)}
vals = (mpm.nstr(Jg["K_spin"], 10), mpm.nstr(Jg["U_spin"], 10))
want_vals = abs(Jg["K_spin"] - mpm.mpf("0.007462751934")) < 5e-13 and abs(Jg["U_spin"] - mpm.mpf("0.002567502350")) < 5e-13
show("J at tau = 1/5 + 3i/2, kappa = 1/3: (K_spin, U_spin); the locks and symmetries:", (vals, locks),
     want_vals and all(locks.values()))
# Haar invariance: a fixed unitary from the QR of a fixed complex matrix
Z = mpm.matrix([[mpm.mpc(mpm.sin(3 * i + j + 1), mpm.cos(5 * i - 2 * j)) for j in range(3)] for i in range(3)])
Qm, _ = mpm.qr(Z)
H15, H15p = theta_H(1, 1, 4, tg), theta_H(2, 1, 2, tg)
K = mpm.eye(3) + k3 * Dm
Hu = K * H15 * K
drift = abs(J(Qm * Hu * Qm.H, Qm * H15p * Qm.H) - Jg["K_spin"])
show("U(3) invariance of J under a unitary conjugation of both (< 1e-38):", bool(drift < mpm.mpf(10) ** -38),
     drift < mpm.mpf(10) ** -38)

T3 = np.roll(np.eye(3), 1, axis=0)
F3 = np.array([[w ** (-q * a) for a in range(3)] for q in range(3)]) / np.sqrt(3)
Dch = F3.conj().T @ np.diag([0, 1, -1]) @ F3
Pf = np.array([[1, 0, 0], [0, 0, 1], [0, 1, 0]])
d1 = np.abs(Dch - (1j / np.sqrt(3)) * (T3 - T3.T)).max()
d2 = np.abs(Dch @ Pf + Pf @ Dch).max()
d3 = np.abs(T3 @ Dch - Dch @ T3).max()
show("D D_ch = (i/sqrt3)(T3 - T3^-1), {D_ch, P_flip} = 0, [T3, D_ch] = 0 (to 1e-12):", (bool(d1 < 1e-12), bool(d2 < 1e-12),
     bool(d3 < 1e-12)), d1 < 1e-12 and d2 < 1e-12 and d3 < 1e-12)
sys.exit(0 if not CONTROL else (1 if not ok else 0))
