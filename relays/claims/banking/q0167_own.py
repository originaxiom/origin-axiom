#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0167: an own recomputation from the claim card's definitions, sharing nothing with
the producer's code. Derivation only: no value is compared with a measured one. 2O as 2 x 2 SU(2) matrices (numerical,
signs decided against well-separated alternatives); bundles as sparse monomial matrices; exact integers where traces are.
  S1 |tilde_G_k|, |K_k| (k = 3, 4, 5); exponents on K_3, K_4; Hom(H_3^+-, tilde_B_j) at mod 27; 2O spinor multiplicities;
  S2 the operator identities at mod 27;
  S3 Gamma, its anticommutation, the halves, Tr_q(Gamma) at mod 27, 81 and on the nine mod-243 bundles; the mirror T;
  S4 Delta_r of D_sigma on tilde_B_j (mod 27, 81) and the nine mod-243 bundles; duality; C_spin(r), r = 0..10;
  S5 u = D_sigma^2 on q = 1, 2 of tilde_B_{0,1} at mod 243: the unmatched eigenvalues, their polynomials, kappa_spin.
    python3 relays/claims/banking/q0167_own.py               the decisive run
    python3 relays/claims/banking/q0167_own.py --control     the failing control: tilde_psi bosonic (omega^j for -omega^j)
Exit 0 when the run computed (its findings are in the decisive lines); with --control, 1 when the card's outcome is lost."""
import sys
from collections import deque
import numpy as np
import scipy.sparse as sps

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


W = np.exp(2j * np.pi / 3)
Q1 = np.eye(2, dtype=complex)
Qi = np.array([[1j, 0], [0, -1j]]); Qj = np.array([[0, 1], [-1, 0]], dtype=complex); Qk = Qi @ Qj
QS = (Qi + Qj) / np.sqrt(2); QC = (Q1 + Qi + Qj + Qk) / 2; QM = (Qi - Qj) / np.sqrt(2)
QCinv = QC.conj().T


def qkey(q):
    return tuple(np.round(np.concatenate([q.real.ravel(), q.imag.ravel()]) * 1e6).astype(np.int64))


def gens(n):
    return {"C": lambda v: (v[1], v[2], v[0]), "s": lambda v: (v[1], v[0], (v[0] * v[1] - v[2]) % n)}


QOF = {"C": QC, "s": QS}
# the mirror's automorphism on words: C -> C^-1 (letter "c"), s -> s^-1 = (sigma, -Q_S) (letter "t")


LEVELS = {}


def level(k):
    if k in LEVELS:
        return LEVELS[k]
    n = 3 ** k
    g = gens(n)
    om, om2 = (3, 3, 3), (3, 3, 6)
    word = {om: []}; order = [om]; dq = deque([om])
    while dq:
        v = dq.popleft()
        for nm in ("C", "s"):
            u = g[nm](v)
            if u not in word:
                word[u] = word[v] + [nm]; order.append(u); dq.append(u)
    LEVELS[k] = (n, g, om, om2, word, order)
    return LEVELS[k]


def apply_word(g, wd, p):
    for nm in wd:
        p = g[nm](p)
    return p


def qword(wd, mirror=False):
    q = Q1.copy()
    for nm in wd:
        if mirror:
            q = (QCinv if nm == "C" else -QS) @ q
        else:
            q = QOF[nm] @ q
    return q


def Kp_map(g, n):
    Ci = lambda v: (v[2], v[0], v[1])
    L = lambda v: g["s"](Ci(v)); R = lambda v: g["s"](g["C"](v))
    word = [R] * 27 + [L] * 2 + [R] * 3 + [L] * 2 + [R] * 4
    def f(v):
        for m in reversed(word):
            v = m(v)
        return v
    return f


def bundle(k, j, m=0, mirror_too=False):
    """the monomial matrices of tilde_C, tilde_sigma on tilde_B_{j,m} (and the mirror's U_M at k = 3), and Gamma"""
    n, g, om, om2, word, order = level(k)
    ix = {v: i for i, v in enumerate(order)}
    N = len(order)
    Hpts = {}
    if k == 5:
        Kp = Kp_map(g, n)
    for a in range(3):
        for b in range(3 if k == 5 else 1):
            p = om2
            for _ in range(b):
                p = Kp(p)
            for _ in range(a):
                p = g["C"](p)
            Hpts[p] = (a, b)
    tH = {v: {apply_word(g, word[v], h): ab for h, ab in Hpts.items()} for v in order}
    Qt = {v: qword(word[v]) for v in order}
    QCa = [np.linalg.matrix_power(QC, a) for a in range(3)]
    base = (W ** j) if CONTROL else (-(W ** j))
    def psi(a, b, eps):
        return base ** a * W ** (m * b) * (1 if CONTROL else eps)
    def entry(u, p, qh):
        a, b = tH[u][p]
        if np.allclose(qh, QCa[a], atol=1e-9):
            eps = 1
        else:
            assert np.allclose(qh, -QCa[a], atol=1e-9)
            eps = -1
        return psi(a, b, eps)
    mats = {}
    for nm in ("C", "s"):
        rows, cols, vals = [], [], []
        for v in order:
            u = g[nm](v)
            p = g[nm](apply_word(g, word[v], om2))
            qh = Qt[u].conj().T @ QOF[nm] @ Qt[v]
            rows.append(ix[u]); cols.append(ix[v]); vals.append(entry(u, p, qh))
        mats[nm] = sps.csr_matrix((vals, (rows, cols)), shape=(N, N), dtype=complex)
    gam = np.array([(-1) ** word[v].count("s") for v in order], dtype=float)
    out = {"C": mats["C"], "s": mats["s"], "Gamma": sps.diags(gam), "N": N}
    if mirror_too:
        Mm = lambda v: (v[1], v[0], v[2])
        gm = {"C": lambda v: (v[2], v[0], v[1]), "s": g["s"]}         # the mirror's images of the letters, on points
        rows, cols, vals = [], [], []
        for v in order:
            u = Mm(v)
            p = apply_word(gm, word[v], om2)                          # alpha(t_v)(omega')
            qh = Qt[u].conj().T @ qword(word[v], mirror=True)
            rows.append(ix[u]); cols.append(ix[v]); vals.append(entry(u, p, qh))
        out["UM"] = sps.csr_matrix((vals, (rows, cols)), shape=(N, N), dtype=complex)
    return out


def operators(B):
    C, s = B["C"], B["s"]
    Ci = C.conj().T
    Cp = [sps.identity(B["N"], dtype=complex, format="csr"), C, C @ C]
    Cm = [Cp[0], Ci, Ci @ Ci]
    D = 1j * sum(Cp[a] @ s @ Cm[a] for a in range(3))
    R = s @ C
    Wp = sum(Cp[a] @ R @ Cm[a] for a in range(3))
    W6 = Wp + Wp.conj().T
    Wch = -1j * (Wp - Wp.conj().T)
    Mg = -(s @ C @ s @ Ci)
    Tcat = sum(Cp[a] @ (Mg + Mg.conj().T) @ Cm[a] for a in range(3))
    Pi = [sum((W ** (-q * kk)) * ((-C) ** kk if kk else Cp[0]) for kk in range(3)) / 3 for q in range(3)]
    return dict(D=D, Wp=Wp, W6=W6, Wch=Wch, Tcat=Tcat, Pi=Pi, C=C)


def sector_bases(C, N):
    """orthonormal bases of the tilde_C-eigenspaces (eigenvalue -omega^q), built orbit by orbit of the monomial C"""
    Cc = C.tocsr()
    colnz = Cc.tocsc()
    img = np.empty(N, dtype=np.int64)
    for v in range(N):
        img[v] = colnz.indices[colnz.indptr[v]]
    seen = np.zeros(N, dtype=bool)
    cols = {0: [], 1: [], 2: []}
    for v in range(N):
        if seen[v]:
            continue
        orb = [v]; seen[v] = True
        u = img[v]
        while u != v:
            orb.append(u); seen[u] = True; u = img[u]
        blk = Cc[orb][:, orb].toarray()
        ev, vec = np.linalg.eig(blk)
        for q in range(3):
            sel = np.abs(ev - (-(W ** q))) < 1e-8
            if sel.any():
                Bq, _ = np.linalg.qr(vec[:, sel])
                for c in range(Bq.shape[1]):
                    cols[q].append((orb, Bq[:, c]))
    V = []
    for q in range(3):
        rows, cs, vals = [], [], []
        for c, (orb, vec) in enumerate(cols[q]):
            rows += orb; cs += [c] * len(orb); vals += list(vec)
        V.append(sps.csr_matrix((vals, (rows, cs)), shape=(N, len(cols[q])), dtype=complex))
    return V


def sector_spectra(B, O):
    V = sector_bases(O["C"], B["N"])
    out = []
    for q in range(3):
        d = V[q].shape[1]
        if d == 0:
            out.append(np.zeros(0)); continue
        Dq = (V[q].conj().T @ O["D"] @ V[q]).toarray()
        out.append(np.linalg.eigvalsh((Dq + Dq.conj().T) / 2))
    return out, V


def tr_q(spec, q, r):
    return int(round(float(np.sum(spec[q] ** r))))


def err(A):
    A = A.toarray() if sps.issparse(A) else A
    return float(np.abs(A).max()) if A.size else 0.0


# ---------------- S1: orders, kernels, exponents, the fibre-translation law ----------------
from sympy.combinatorics import Permutation, PermutationGroup
s1 = []
fibre_ok = True
for k in (3, 4, 5):
    n, g, om, om2, word, order = level(k)
    N = len(order); ix = {v: i for i, v in enumerate(order)}
    cube = sorted({tuple((x // 3) % 3 for x in v) for v in order})
    cix = {c: N + i for i, c in enumerate(cube)}
    def perm_of(f):
        arr = [ix[f(v)] for v in order]
        im = {}
        for v in order:
            im[tuple((x // 3) % 3 for x in v)] = tuple((x // 3) % 3 for x in f(v))
        arr += [cix[im[c]] for c in cube]
        return Permutation(arr)
    G = PermutationGroup([perm_of(g["C"]), perm_of(g["s"])])
    K = G.pointwise_stabilizer(list(range(N, N + len(cube))))
    oG, oK = int(G.order()), int(K.order())
    Gimg = PermutationGroup([Permutation([p - N for p in perm_of(f).array_form[N:]]) for f in (g["C"], g["s"])])
    # in tilde_G_k: tilde_sigma^2 = (id, Q_S^2) = (id, -1) = z, so tilde_G_k = G_k x_{S_4} 2O has order 2 |G_k|
    z_in = bool(np.allclose(QS @ QS, -Q1))
    els = np.array([e.array_form[:N] for e in K.generate()], dtype=np.int64)
    pts = np.array(order, dtype=np.int64)
    expo = 3 ** (k - 2)
    pw_ok = True
    for e in els:
        p = np.arange(N)
        for _ in range(expo):
            p = e[p]
        pw_ok &= bool(np.all(p == np.arange(N)))
    # J_g == I_3 (mod 3) on the fibres: x == x' (mod 3^(k-1)) => g(x) - g(x') == x - x' (mod 3^k)
    fib = {}
    for i, v in enumerate(order):
        fib.setdefault(tuple(x % (n // 3) for x in v), []).append(i)
    pairs = np.array([(f[0], f[t]) for f in fib.values() for t in range(1, len(f))], dtype=np.int64)
    if len(pairs):
        dx = (pts[pairs[:, 0]] - pts[pairs[:, 1]]) % n
        for e in els:
            dg = (pts[e[pairs[:, 0]]] - pts[e[pairs[:, 1]]]) % n
            if not np.all(dg == dx):
                fibre_ok = False; break
    s1.append((k, 2 * oG, oK, int(Gimg.order()), all(o == 3 for o in [3]) and oK == 3 ** round(np.log(oK) / np.log(3)),
               pw_ok, int(len(pairs)), z_in))
show("S1 (k, |tilde_G_k|, |K_k|, |image on the cube|, K_k a 3-group, g^(3^(k-2)) = 1 on K_k, fibre pairs checked, z in tilde_G)",
     s1, [(r[1], r[2], r[3]) for r in s1] == [(432, 9, 24), (3888, 81, 24), (104976, 2187, 24)] and all(r[4] and r[5] and r[7] for r in s1))
show("S1 J_g == I_3 (mod 3) on every fibre for every g in K_3, K_4, K_5", fibre_ok, fibre_ok)

# Hom_{SL(2,Z)}(H_3^+-, tilde_B_j) at mod 27, Phi(S) = tilde_sigma, Phi(ST) = tilde_C
r3 = np.sqrt(3)
WEIL = {}
for name, cc in (("L_15", False), ("L'_15", True)):
    Sp = (1j / r3) * np.array([[1, 2], [1, -1]]); STp = (1j / r3) * np.array([[1, 2 * W ** 2], [1, -W ** 2]])
    Sm = np.array([[1]], dtype=complex); STm = np.array([[W ** 2]])
    if cc:
        Sp, STp, Sm, STm = Sp.conj(), STp.conj(), Sm.conj(), STm.conj()
    WEIL[(name, "+")] = (Sp, STp); WEIL[(name, "-")] = (Sm, STm)
weil_chk = [(nm, bool(np.allclose(S @ S, -np.eye(2))), bool(np.allclose(np.linalg.matrix_power(ST, 3), -np.eye(2))))
            for (nm, b), (S, ST) in WEIL.items() if b == "+"]


def hom_dim(rS, rST, US, UC):
    d = rS.shape[0]; n = US.shape[0]
    A = np.vstack([np.kron(rS.T, np.eye(n)) - np.kron(np.eye(d), US), np.kron(rST.T, np.eye(n)) - np.kron(np.eye(d), UC)])
    sv = np.linalg.svd(A, compute_uv=False)
    return int(np.sum(sv < 1e-8 * max(1.0, sv.max())))


B27 = {j: bundle(3, j, mirror_too=True) for j in range(3)}
homs = {"%s %s" % kk: [hom_dim(rS, rST, B27[j]["s"].toarray(), B27[j]["C"].toarray()) for j in range(3)]
        for kk, (rS, rST) in WEIL.items()}
show("S1 H_3^+ relations (S^2 = (ST)^3 = -I) and dim Hom(H_3^+-, tilde_B_j) at mod 27, j = 0, 1, 2", (weil_chk, homs),
     all(w[1] and w[2] for w in weil_chk) and all(v == [0, 0, 0] for v in homs.values()))

# 2O spinor multiplicities in tilde_B_j at mod 27, by characters over all of tilde_G_3
n, g, om, om2, word, order = level(3)
ix = {v: i for i, v in enumerate(order)}
P = {nm: tuple(ix[g[nm](v)] for v in order) for nm in ("C", "s")}
mult = {}
for j in range(3):
    M = {nm: B27[j][nm].toarray() for nm in ("C", "s")}
    e0 = (tuple(range(72)), qkey(Q1))
    elems = {e0: (Q1, np.eye(72, dtype=complex), 1)}
    dq = deque([e0])
    while dq:
        key = dq.popleft()
        q, A, sg = elems[key]
        for nm in ("C", "s"):
            pp = tuple(P[nm][i] for i in key[0]); qq = QOF[nm] @ q
            kk = (pp, qkey(qq))
            if kk not in elems:
                elems[kk] = (qq, M[nm] @ A, sg * (-1 if nm == "s" else 1)); dq.append(kk)
    chi = {"2_s": 0, "2_s'": 0, "4_s": 0}
    for key, (q, A, sg) in elems.items():
        t = np.trace(q).real; tb = np.trace(A)
        c = q[0, 0].real
        if abs(c - 1) < 1e-9 or abs(c + 1) < 1e-9:
            c2 = 2
        elif abs(abs(c) - 0.5) < 1e-9:
            c2 = -1
        elif abs(c) < 1e-9:
            c2 = 2 if sg == 1 else 0
        else:
            c2 = 0
        chi["2_s"] += np.conj(t) * tb; chi["2_s'"] += np.conj(t * sg) * tb; chi["4_s"] += np.conj(t * c2) * tb
    mult[j] = {kk: int(round((v / len(elems)).real)) for kk, v in chi.items()}
    mult[j]["|tilde_G_3|"] = len(elems)
show("S1 2O spinor multiplicities in tilde_B_j at mod 27 (j = 0, 1, 2)", mult,
     [mult[j]["2_s"] for j in range(3)] == [0, 1, 1] and [mult[j]["2_s'"] for j in range(3)] == [0, 1, 1]
     and [mult[j]["4_s"] for j in range(3)] == [2, 1, 1])

# ---------------- S2 and S3 at mod 27 ----------------
s2, s3 = [], []
for j in range(3):
    B = B27[j]; O = operators(B); D = O["D"]; I = sps.identity(B["N"], format="csr")
    e = {}
    e["W+ - (-iD)C"] = err(O["Wp"] - (-1j * D) @ O["C"])
    e["W6 sectors"] = max(err((O["W6"] - c * D) @ O["Pi"][q]) for q, c in enumerate((0, -r3, r3)))
    e["Wch sectors"] = max(err((O["Wch"] - c * D) @ O["Pi"][q]) for q, c in enumerate((2, -1, -1)))
    e["[W6, Wch]"] = err(O["W6"] @ O["Wch"] - O["Wch"] @ O["W6"])
    e["D^2 - 3I - Tcat"] = err(D @ D - 3 * I - O["Tcat"])
    e["W6^2 + Wch^2 - 4D^2"] = err(O["W6"] @ O["W6"] + O["Wch"] @ O["Wch"] - 4 * D @ D)
    s2.append(max(e.values()))
show("S2 max error of the six identities on tilde_B_j at mod 27 (j = 0, 1, 2)", ["%.1e" % x for x in s2], max(s2) < 1e-12)

idx_all = {}
for k in (3, 4):
    for j in range(3):
        B = B27[j] if k == 3 else bundle(4, j)
        O = operators(B); Gm = B["Gamma"]; D = O["D"]
        wd = max(err(Gm @ B["C"] - B["C"] @ Gm), err(Gm @ B["s"] + B["s"] @ Gm))
        anti = max(err(Gm @ X + X @ Gm) for X in (D, O["W6"], O["Wch"]))
        dg = Gm.diagonal(); halves = (int(np.sum(dg > 0)), int(np.sum(dg < 0)))
        ind = [int(round(float((Gm @ O["Pi"][q]).diagonal().sum().real))) for q in range(3)]
        idx_all[(k, j, 0)] = ind
        s3.append((k, j, halves, wd < 1e-12 and anti < 1e-12, ind))
        if k == 3:
            UM = B["UM"]
            T2 = err(UM @ UM.conj() - sps.identity(B["N"]))
            TD = err(UM @ D.conj() - D @ UM)
            TP = max(err(UM @ O["Pi"][q].conj() - O["Pi"][q] @ UM) for q in range(3))
            s3[-1] = s3[-1] + (T2 < 1e-12, TD < 1e-12, TP < 1e-12)
show("S3 (k, j, halves, Gamma well defined and anticommuting, Tr_q Gamma, [T^2 = +I, [T, D] = 0, T keeps sectors at k = 3])",
     s3, all(r[3] for r in s3) and all(r[2] == ((36, 36) if r[0] == 3 else (324, 324)) for r in s3)
     and all(r[4] == [[2, -1, -1][(q - r[1]) % 3] for q in range(3)] for r in s3) and all(all(r[5:]) for r in s3 if r[0] == 3))

# ---------------- S4 and S3 at mod 27, 81, 243 ----------------
DELTA = {}
spec01 = None
s3b = []
for k in (3, 4, 5):
    for j in range(3):
        for m in ((0,) if k < 5 else (0, 1, 2)):
            B = B27[j] if k == 3 else bundle(k, j, m)
            O = operators(B)
            spec, V = sector_spectra(B, O)
            DELTA[(k, j, m)] = [tr_q(spec, 1, r) - tr_q(spec, 2, r) for r in range(7)]
            if k == 5:
                Gm = B["Gamma"]
                ind = [int(round(float(np.real((V[q].conj().T @ Gm @ V[q]).diagonal().sum())))) for q in range(3)]
                dg = Gm.diagonal()
                s3b.append(((j, m), (int(np.sum(dg > 0)), int(np.sum(dg < 0))), ind,
                            err(Gm @ O["D"] + O["D"] @ Gm) < 1e-12))
            if (k, j, m) == (5, 0, 1):
                spec01 = spec
                CSP = [tr_q(spec, 2, r) - tr_q(spec, 1, r) for r in range(11)]
show("S3 at mod 243: ((j, m), halves, Tr_q Gamma, {Gamma, D} = 0) on the nine bundles", s3b,
     all(r[1] == (2916, 2916) and r[2] == [[2, -1, -1][(q - r[0][0]) % 3] for q in range(3)] and r[3] for r in s3b))
show("S4 Delta_r (r = 0..6) of D_sigma on tilde_B_{j,m} at mod 27, 81 (m = 0) and 243", {"%d:%d,%d" % kk: v for kk, v in DELTA.items()},
     DELTA[(5, 0, 1)] == [0, 0, 0, 0, -36, 0, -432] and DELTA[(5, 1, 1)] == [3, 0, 18, 0, 162, 0, 1350]
     and DELTA[(5, 1, 2)] == [3, 0, 18, 0, 126, 0, 918])
dual = all(DELTA[(5, (-j) % 3, (-m) % 3)] == [-x for x in DELTA[(5, j, m)]] for j in range(3) for m in range(3))
show("S4 duality Delta_r(tilde_B_{-j,-m}) = -Delta_r(tilde_B_{j,m}) at mod 243; C_spin(r), r = 0..10", (dual, CSP),
     dual and CSP == [0, 0, 0, 0, 36, 0, 432, 0, 4068, 0, 34560])

# ---------------- S5 ----------------
a, b = np.sort(spec01[1]), np.sort(spec01[2])
i = jx = 0; ua, ub = [], []
while i < len(a) and jx < len(b):
    if abs(a[i] - b[jx]) < 1e-7:
        i += 1; jx += 1
    elif a[i] < b[jx]:
        ua.append(a[i]); i += 1
    else:
        ub.append(b[jx]); jx += 1
ua += list(a[i:]); ub += list(b[jx:])
pa = np.atleast_1d(np.poly(np.array(ua) ** 2).real); pb = np.atleast_1d(np.poly(np.array(ub) ** 2).real)
wa = np.polymul(np.poly1d([1, -6, 6]).c, [1, -6, 6]); wa = np.polymul(wa, wa)
wb = np.polymul(np.polymul([1, 0], [1, -3]), [1, -9, 12]); wb = np.polymul(wb, wb)
m4a, m4b = float(np.sum(np.array(ua) ** 4)), float(np.sum(np.array(ub) ** 4))
kap = (m4a - m4b) / (m4a + m4b) if m4a + m4b else float("nan")
show("S5 dims q = 1, 2; unmatched counts; |P_1 - ((u^2-6u+6)^2)^2|, |P_2 - (u(u-3)(u^2-9u+12))^2|; r = 4 moments; kappa_spin",
     (len(a), len(b), len(ua), len(ub), "%.1e" % (np.abs(pa - wa).max() if len(pa) == len(wa) else 99),
      "%.1e" % (np.abs(pb - wb).max() if len(pb) == len(wb) else 99), round(m4a, 9), round(m4b, 9), round(kap, 12)),
     len(ua) == 8 and len(ub) == 8 and len(pa) == len(wa) and np.abs(pa - wa).max() < 1e-7
     and len(pb) == len(wb) and np.abs(pb - wb).max() < 1e-7 and abs(kap + 3 / 19) < 1e-12)
print("all reproduce" if ok else "not all reproduce")
sys.exit((1 if not ok else 0) if CONTROL else 0)
