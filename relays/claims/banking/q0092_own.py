#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0092: an own recomputation from the claim card's definitions, sharing nothing with
the producer's code. Derivation only: no value is compared with a measured one. Double precision where the card is exact;
every integer read off is rounded only after its distance to the integer is shown below the stated tolerance.
  E1 the GL(2, Z) and SL(2, Z) identities and the tick picks; sqrt(3) X_reg Y_reg on Weil(N, r) at fourteen odd levels.
  E2 O_{3^k}, k = 2..6: F_k, the fixed counts of p_{LR} p_K for the picked and unpicked K, and sqrt(3) X_b Y_b on
     O_{3^k} (x) Weil(N, r), with each bundle trace the base fixed count times the fibre trace.
  E3 O_27 (x) Weil(3, +-1), dim 216: J_P, U_g, and the triple [X, sqrt(3) Y, sqrt(3) X Y] under the renamings.
  E4 O_243: A_243, K_27 = [p_C, A_243], normality, the 216 K_27-orbits, the deck shift, the fixed counts and tr_{B_q}.
    python3 relays/claims/banking/q0092_own.py               the decisive run
    python3 relays/claims/banking/q0092_own.py --control     the failing control: g replaced by L R^2
Exit 0 when the run computed (its findings are in the decisive lines); with --control, 1 when the card's outcome is lost."""
import sys
import re as _re
_print = print
def _stable(s):
    """decisive lines free of machine noise: a number at or below 1e-9 in scientific notation prints as ~0, and a decimal
    with nine or more places as nine significant digits"""
    s = _re.sub(r"(?<![<>=] )-?\d+(?:\.\d+)?e([-+])(\d+)",
                lambda m: "~0" if float(m.group(0)) == 0 or (m.group(1) == "-" and int(m.group(2)) >= 9) else m.group(0), s)
    return _re.sub(r"-?\d+\.\d{9,}", lambda m: "%.9g" % float(m.group(0)), s)
def print(*a, **k):
    if a and isinstance(a[0], str) and a[0].startswith("DECISIVE:"):
        a = (_stable(a[0]),) + a[1:]
    _print(*a, **k)
from collections import deque
import numpy as np
from sympy.combinatorics import Permutation, PermutationGroup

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
TOL = 1e-8
w = np.exp(2j * np.pi / 3)
s3 = np.sqrt(3)

# E1
def M(a, b, c, d):
    return np.array([[a, b], [c, d]], dtype=np.int64)
L, R, S, P = M(1, 1, 0, 1), M(1, 0, 1, 1), M(0, 1, -1, 0), M(0, 1, 1, 0)
I2 = np.eye(2, dtype=np.int64)
def inv(A):
    return np.array([[A[1, 1], -A[0, 1]], [-A[1, 0], A[0, 0]]]) * int(round(np.linalg.det(A)))
C = inv(S) @ inv(L)
G_ = L @ R @ R if CONTROL else inv(L) @ R @ R
mp = np.linalg.matrix_power
e1m = dict(C_ok=(C == M(0, -1, 1, -1)).all() and (C == -L @ inv(R)).all() and (mp(C, 3) == I2).all(),
           sigma=(L @ P == P @ R).all() and (mp(P @ R, 2) == L @ R).all() and np.trace(L @ P) == 1 and np.trace(inv(L @ P)) == -1,
           swap=(P @ L @ R @ P == R @ L).all() and (P @ C @ P == inv(C)).all(),
           g4=(mp(G_, 4) == I2).all(), gLR=(G_ @ L @ R @ inv(G_) == inv(L @ R)).all(),
           gC=(G_ @ C @ inv(G_)).tolist())
e1m = {k: (v if k == "gC" else bool(v)) for k, v in e1m.items()}
def pick(T):
    out = []
    for K in (C, inv(C)):
        if np.trace(T @ K) == -1 and np.sign((T @ K)[1, 0]) == np.sign(K[1, 0]):
            out.append("C" if K is C else "C^-1")
    return out, [int(np.trace(T @ K)) for K in (C, inv(C))]
picks = {name: pick(T) for name, T in (("LR", L @ R), ("(LR)^-1", inv(L @ R)), ("RL", R @ L))}
def weil(N, r):
    z = np.exp(2j * np.pi / N); h = (N + 1) // 2; j = np.arange(N)
    rL = np.diag(z ** ((r * h * j * j) % N))
    Gs = np.sum(z ** ((-r * h * j * j) % N))
    rS = z ** ((r * np.outer(j, j)) % N) / Gs
    rR = rS @ rL.conj().T @ rS.conj().T
    C3 = rS.conj().T @ rL.conj().T
    rg = (rL @ rR @ rR) if CONTROL else (rL.conj().T @ rR @ rR)
    return dict(L=rL, S=rS, R=rR, C3=C3, g=rg, T=rL @ rR, G2=abs(Gs) ** 2)
def XY(trK, trTK):
    """trK[j] = tr K^j, trTK[j] = tr T K^j, j = 0, 1, 2: (X, Y)"""
    d = [sum(w ** (-q * j) * trK[j] for j in range(3)) / 3 for q in range(3)]
    Y = sum(sum(w ** (-q * j) * trTK[j] for j in range(3)) / 3 for q in (1, 2))
    return (d[1] - d[2]).real, Y.imag, d
LEVELS = [3, 9, 27, 81, 243, 15, 21, 45, 5, 7, 11, 13, 17, 25]
reg, reg_dev, c3dev = {}, 0.0, 0.0
for N in LEVELS:
    for r in (1, -1):
        W = weil(N, r)
        K = W["C3"]
        c3dev = max(c3dev, np.abs(mp(K, 3) - np.eye(N)).max(), abs(W["G2"] - N))
        trK = [np.trace(mp(K, j)) for j in range(3)]
        trTK = [np.trace(W["T"] @ mp(K, j)) for j in range(3)]
        X, Y, _ = XY(trK, trTK)
        v = s3 * X * Y
        reg_dev = max(reg_dev, abs(v - round(v)))
        reg[(N, r)] = int(round(v))
reg_by = sorted({(N, tuple(reg[(N, r)] for r in (1, -1))) for N in LEVELS}, key=lambda t: LEVELS.index(t[0]))
show("E1 C = S^-1 L^-1 = -L R^-1, order 3; sigma = L P = P R, (P R)^2 = L R, traces +1, -1; P (L R) P = R L, P C P = C^-1; "
     "g^4 = I; g (L R) g^-1 = (L R)^-1; g C g^-1; picks (and tr T C, tr T C^-1); max |C_3^3 - I|, ||G|^2 - N|; "
     "sqrt(3) X_reg Y_reg by level for r = (+1, -1), largest distance to an integer",
     (e1m, picks, "%.0e" % c3dev, reg_by, "%.0e" % reg_dev),
     all(e1m[k] for k in ("C_ok", "sigma", "swap", "g4", "gLR")) and e1m["gC"] == [[-5, -3], [7, 4]] and
     picks == {"LR": (["C"], [-1, -2]), "(LR)^-1": (["C^-1"], [-2, -1]), "RL": (["C^-1"], [-2, -1])} and c3dev < TOL and
     reg_dev < TOL and all(reg[(N, r)] == (-2 if N % 3 == 0 else 0) for N in LEVELS for r in (1, -1)))

# E2
pL = lambda v, n: (v[0], v[2], (v[0] * v[2] - v[1]) % n)
pR = lambda v, n: (v[2], v[1], (v[1] * v[2] - v[0]) % n)
pLi = lambda v, n: (v[0], (v[0] * v[1] - v[2]) % n, v[1])
pRi = lambda v, n: ((v[0] * v[1] - v[2]) % n, v[1], v[0])
pC = lambda v, n: pL(pRi(v, n), n)
pCi = lambda v, n: pR(pLi(v, n), n)
pT = lambda v, n: pL(pR(v, n), n)
def orbit(n):
    st = (3 % n, 3 % n, 3 % n); seen = {st}; q = deque([st])
    while q:
        v = q.popleft()
        for f in (pL, pR):
            u = f(v, n)
            if u not in seen:
                seen.add(u); q.append(u)
    return sorted(seen)
def it(f, j, v, n):
    for _ in range(j):
        v = f(v, n)
    return v
def fixcount(O, n, f):
    return sum(1 for v in O if f(v) == v)
sizes, F, fixes, bund = [], [], {}, {}
Ns = [3, 9, 27, 81, 243, 15, 5, 13]
fib = {}
for N in Ns:
    for r in (1, -1):
        W = weil(N, r); K = W["C3"]; Ki = K.conj().T
        fib[(N, r)] = ([np.trace(mp(K, j)) for j in range(3)], [np.trace(W["T"] @ mp(K, j)) for j in range(3)],
                       [np.trace(mp(Ki, j)) for j in range(3)], [np.trace(W["T"] @ mp(Ki, j)) for j in range(3)])
bdev = 0.0
for k in range(2, 7):
    n = 3 ** k; O = orbit(n); sizes.append(len(O))
    fK = [fixcount(O, n, lambda v, j=j: it(pC, j, v, n)) for j in range(3)]
    fTK = [fixcount(O, n, lambda v, j=j: pT(it(pC, j, v, n), n)) for j in range(3)]
    fKi = [fixcount(O, n, lambda v, j=j: it(pCi, j, v, n)) for j in range(3)]
    fTKi = [fixcount(O, n, lambda v, j=j: pT(it(pCi, j, v, n), n)) for j in range(3)]
    F.append(fK[1]); fixes[k] = (fTK[1], fTKi[1])
    for N in Ns:
        for r in (1, -1):
            tK, tTK, tKi, tTKi = fib[(N, r)]
            X, Y, _ = XY([fK[j] * tK[j] for j in range(3)], [fTK[j] * tTK[j] for j in range(3)])
            Xu, Yu, _ = XY([fKi[j] * tKi[j] for j in range(3)], [fTKi[j] * tTKi[j] for j in range(3)])
            v, vu = s3 * X * Y, s3 * Xu * Yu
            bdev = max(bdev, abs(v - round(v)), abs(vu - round(vu)))
            bund[(k, N, r)] = (int(round(v)), int(round(vu)), int(round(X)))
summ = {k: sorted({(bund[(k, N, r)]) for N in Ns for r in (1, -1) if N % 3 == 0}) for k in range(2, 7)}
prime = sorted({bund[(k, N, r)] for k in range(2, 7) for N in (5, 13) for r in (1, -1)})
show("E2 |O_{3^k}|, k = 2..6; F_k = |Fix p_C|; (|Fix p_{LR} p_C|, |Fix p_{LR} p_C^-1|) by k; for 3 | N the set of "
     "(sqrt(3) X_b Y_b picked, unpicked, X_b) by k; the same at N = 5, 13; largest distance to an integer",
     (sizes, F, fixes, summ, prime, "%.0e" % bdev),
     sizes == [8, 72, 648, 5832, 52488] and F == [2, 3, 3, 3, 3] and all(fixes[k][0] == F[k - 2] and fixes[k][1] == 0 for k in fixes)
     and all(all(t[0] == (-8 if k == 2 else -18) for t in summ[k]) for k in summ) and all(t[0] == 0 for t in prime)
     and bdev < TOL)

# E3
n = 27; O = orbit(n); ix = {v: i for i, v in enumerate(O)}
def bperm(f):
    A = np.zeros((72, 72))
    for v in O:
        A[ix[f(v)], ix[v]] = 1
    return A
pP = lambda v: (v[1], v[0], v[2])
Bl, Br, Bc, Bt = bperm(lambda v: pL(v, n)), bperm(lambda v: pR(v, n)), bperm(lambda v: pC(v, n)), bperm(lambda v: pT(v, n))
Bp = bperm(pP)
Bg = bperm(lambda v: pL(pR(pR(v, n), n), n)) if CONTROL else bperm(lambda v: pLi(pR(pR(v, n), n), n))
def triple(T, K):
    trK = [np.trace(mp(K, j)) for j in range(3)]; trTK = [np.trace(T @ mp(K, j)) for j in range(3)]
    X, Y, _ = XY(trK, trTK)
    return [X, s3 * Y, s3 * X * Y]
rng = np.random.default_rng(92)
qr = np.linalg.qr(rng.normal(size=(216, 216)) + 1j * rng.normal(size=(216, 216)))[0]
e3, e3dev = {}, 0.0
for r in (1, -1):
    W = weil(3, r)
    L216, R216 = np.kron(Bl, W["L"]), np.kron(Br, W["R"])
    C216, T216 = np.kron(Bc, W["C3"]), np.kron(Bt, W["T"])
    Mj = np.kron(Bp, W["S"])
    Jc = lambda A: Mj @ A.conj() @ np.linalg.inv(Mj)
    Ug = np.kron(Bg, W["g"])
    rel = dict(J2=np.abs(Mj @ Mj.conj() - np.eye(216)).max(), JL=np.abs(Jc(L216) - R216).max(),
               JC=np.abs(Jc(C216) - C216.conj().T).max(), U4=np.abs(mp(Ug, 4) - np.eye(216)).max(),
               UT=np.abs(Ug @ T216 @ Ug.conj().T - np.linalg.inv(T216)).max())
    trip = dict(base=triple(T216, C216), J=triple(Jc(T216), Jc(C216)),
                U=triple(Ug @ T216 @ Ug.conj().T, Ug @ C216 @ Ug.conj().T),
                scr=triple(qr @ T216 @ qr.conj().T, qr @ C216 @ qr.conj().T))
    e3dev = max(e3dev, max(abs(x - round(x)) for t in trip.values() for x in t))
    e3[r] = ({k: "%.0e" % v for k, v in rel.items()}, {k: [int(round(x)) for x in t] for k, t in trip.items()})
rel_ok = all(float(v) < TOL for r in e3 for v in e3[r][0].values())
show("E3 O_27 (x) Weil(3, r), r = +1, -1: max deviations of J_P^2 = I, J_P L J_P^-1 = R, J_P C J_P^-1 = C^dag, U_g^4 = I, "
     "U_g T U_g^dag = T^-1; [X, sqrt(3) Y, sqrt(3) X Y] as is, after J_P, after U_g, after a random unitary; "
     "largest distance to an integer", (e3, "%.0e" % e3dev),
     rel_ok and e3dev < TOL and e3[1][1] == dict(base=[6, -3, -18], J=[-6, 3, -18], U=[6, -3, -18], scr=[6, -3, -18])
     and e3[-1][1]["base"] == [-6, 3, -18])

# E4
n5 = 243; O5 = orbit(n5); i5 = {v: i for i, v in enumerate(O5)}
nb = len(O5)
o27 = {v: i for i, v in enumerate(orbit(27))}
def gen(f, fb):
    arr = [i5[f(v, n5)] for v in O5] + [nb + o27[fb(v, 27)] for v in orbit(27)]
    return Permutation(arr)
gL, gR = gen(pL, pL), gen(pR, pR)
G5 = PermutationGroup([gL, gR])
A = G5.pointwise_stabilizer(list(range(nb, nb + 72)))
Aorder = A.order()
cperm = gen(pC, pC)
Aels = list(A.generate())
comm = [~cperm * ~a * cperm * a for a in Aels]
K27 = PermutationGroup([c for c in comm if not c.is_Identity] or [Permutation(nb + 72 - 1)])
Korder = K27.order()
normal = all(K27.contains(~s * k * s) and K27.contains(s * k * ~s) for s in (gL, gR) for k in K27.generators)
# K_27-orbits on O_243
cls = [-1] * nb; ncls = 0
kg = [k.array_form for k in K27.generators]
for i in range(nb):
    if cls[i] < 0:
        cls[i] = ncls; q = deque([i])
        while q:
            u = q.popleft()
            for g in kg:
                t = g[u]
                if cls[t] < 0:
                    cls[t] = ncls; q.append(t)
        ncls += 1
def induced(arr):
    out = [None] * ncls
    for i in range(nb):
        out[cls[i]] = cls[arr[i]]
    return tuple(out)
Aimg = {induced(a.array_form) for a in Aels}
indL, indR = induced(gL.array_form), induced(gR.array_form)
comp = lambda f, g: tuple(f[g[i]] for i in range(ncls))      # f after g
central = all(comp(z, indL) == comp(indL, z) and comp(z, indR) == comp(indR, z) for z in Aimg)
ident = tuple(range(ncls))
zs = [z for z in Aimg if z != ident]
z3 = zs[0] if zs else ident
free = all(z3[i] != i for i in range(ncls))
indC = induced(cperm.array_form)
indT = induced(gen(pT, pT).array_form)
def deck_fix(f):
    zj, out = ident, []
    for _ in range(3):
        g = comp(f, zj)
        out.append(sum(1 for i in range(ncls) if g[i] == i)); zj = comp(z3, zj)
    return out
fc, ftc = deck_fix(indC), deck_fix(comp(indT, indC))
trB = lambda fx: [complex(sum(w ** (-q * j) * fx[j] for j in range(3)) / 3) for q in range(3)]
tb = [[round(x.real, 9) + 0.0 for x in trB(fx)] for fx in (fc, ftc)]
show("E4 |A_243|; |K_27|; K_27 normal in <p_L, p_R>; K_27-orbits; |image of A_243| on them, central, the shift free; "
     "deck-shift fixed counts of p_C and p_{LR} p_C; tr on (B_0, B_1, B_2) for each",
     (Aorder, Korder, normal, ncls, len(Aimg), central, free, fc, ftc, tb),
     Aorder == 243 and Korder == 27 and normal and ncls == 216 and len(Aimg) == 3 and central and free and fc == [3, 3, 3]
     and ftc == [3, 3, 3] and tb == [[3.0, 0.0, 0.0], [3.0, 0.0, 0.0]])
sys.exit(0 if not CONTROL else (1 if not ok else 0))
