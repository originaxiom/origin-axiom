#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0025: an own recomputation, sharing nothing with the producer's code, of the card's
four decisive lines from its own definitions (numpy, mpmath).
  W1 the Weil matrices rho_{N,r}: tr C_3, its order, tr(P_flip C_3), the even/odd split, rho(-I) = S^2 on the even part,
     the anti-unitary mirror U_a K over every a with a^2 = -1 mod N, the CRT and r = 4 equivalences.
  W2 Leg(5) as signed permutations, K_5 over the class of L in PSL(2, F_5), the R_5 ratios from wp at the 5-torsion;
     G_3 on the 72 points, the character (1, 5, 2, 3) mod 6, the 6-block quotient Q_6; the bundle operator W_6 and its
     chiral moments, read as tr((Pi_1 - Pi_2) W_6^m) with Pi_q the card's chiral projectors of g_C (the reading that
     reproduces the recorded numbers; see the verdict).
  W3 the odd lattice theta forms on L_N and L'_15 by direct lattice sums; V_odd on the fundamental domain.
  W4 the CRT 3 x 5 ranks of the even and odd vectors; AD + BC = 0, B T0 = D T1, A T0 = -C T1 as functions, with
     T0 = sum q^(m^2 + mn + n^2) and T1 its coset (m, n) + (1/3, 1/3), checked at random tau.
    python3 relays/claims/banking/q0025_own.py                 the decisive run
    python3 relays/claims/banking/q0025_own.py --plant-c       the failing control: C_3 = S^H L in place of S^H L^H
Exit 0 when every value comes out as the card states; 1 otherwise."""
import sys
from collections import deque
from itertools import product
from math import gcd
import numpy as np
import mpmath as mp

ARGS = sys.argv[1:]
if ARGS not in ([], ["--plant-c"]):
    print("usage: no argument, or --plant-c"); sys.exit(2)
PLANT = ARGS == ["--plant-c"]
ok = True
def clean(x):
    if isinstance(x, (list, tuple)):
        return type(x)(clean(y) for y in x)
    if isinstance(x, np.bool_):
        return bool(x)
    if isinstance(x, np.floating):
        return float(x)
    return x
def show(label, got, good):
    global ok
    print("DECISIVE: %s %s" % (label, clean(got)))
    if not good:
        ok = False


def jac(a, n):
    a %= n; res = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                res = -res
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3:
            res = -res
        a %= n
    return res if n == 1 else 0


def gauss(N, a):
    z = np.exp(2j * np.pi / N)
    return sum(z ** ((a * b * b) % N) for b in range(N))


def weil(N, r):
    inv2 = (N + 1) // 2; z = np.exp(2j * np.pi / N); j = np.arange(N)
    L = np.diag(z ** ((r * inv2 * j * j) % N))
    S = np.array([[z ** ((r * a * c) % N) for c in range(N)] for a in range(N)]) / gauss(N, (-r * inv2) % N)
    C = S.conj().T @ (L if PLANT else L.conj().T)
    return L, S, C


def flip(N):
    P = np.zeros((N, N))
    for jj in range(N):
        P[(-jj) % N, jj] = 1
    return P


def even_odd(N):
    ev, od = [], []
    for jj in range(N):
        k = (-jj) % N
        if jj <= k:
            v = np.zeros(N); v[jj] += 1; v[k] += 1; ev.append(v / np.linalg.norm(v))
        if jj < k:
            v = np.zeros(N); v[jj] = 1; v[k] = -1; od.append(v / np.sqrt(2))
    return np.array(ev).T, np.array(od).T


def chiral_mult(C, B):
    ev = np.linalg.eigvals(B.conj().T @ C @ B); w = np.exp(2j * np.pi / 3)
    return [int(np.sum(np.abs(ev - w ** k) < 1e-6)) for k in range(3)]

# W1
pairs, tr_ok, flip_ok, split_ok, par_ok = 0, True, True, True, True
for N in range(3, 50, 2):
    Be, Bo = even_odd(N); P = flip(N)
    for r in range(1, N):
        if gcd(r, N) != 1:
            continue
        pairs += 1
        L, S, C = weil(N, r)
        want = jac(-3, N) if N % 3 else 1j * np.sqrt(3) * jac(r, 3)
        gform = gauss(N, (3 * r) % N) / np.conj(gauss(N, r))
        t = np.trace(C)
        tr_ok &= abs(t - want) < 1e-9 and abs(t - gform) < 1e-9 and \
            np.abs(np.linalg.matrix_power(C, 3) - np.eye(N)).max() < 1e-9
        flip_ok &= abs(np.trace(P @ C) - 1) < 1e-9 and np.abs(P @ C - C @ P).max() < 1e-9
        de, do = chiral_mult(C, Be), chiral_mult(C, Bo)
        dd = (de[1] + do[1]) - (de[2] + do[2])
        split_ok &= (de[1] - de[2]) == (do[1] - do[2]) == dd // 2 and dd == (0 if N % 3 else 2 * jac(r, 3))
        par_ok &= np.abs(Be.conj().T @ S @ S @ Be - jac(-1, N) * np.eye(Be.shape[1])).max() < 1e-9


def W6(N, r):
    L, S, C = weil(N, r); Ci = C.conj().T
    Wp = sum(np.linalg.matrix_power(C, k) @ L @ np.linalg.matrix_power(Ci, k) for k in range(3))
    return Wp + Wp.conj().T, C
iso, split = [], []
for N in range(3, 36, 2):
    W, C = W6(N, 1); found = False
    for a in range(N):
        if (a * a + 1) % N:
            continue
        U = np.zeros((N, N))
        for jj in range(N):
            U[(a * jj) % N, jj] = 1
        found |= np.abs(U @ W.conj() @ U.T - W).max() < 1e-9 and np.abs(U @ C.conj() @ U.T - C).max() < 1e-9
    (iso if found else split).append(N)
crit = [N for N in range(3, 36, 2) if all(p % 4 == 1 for p in range(3, N + 1, 2) if N % p == 0 and
                                          all(p % k for k in range(2, p)))]
L15, S15, C15 = weil(15, 1); L3, S3, C3 = weil(3, 2); L5, S5, C5 = weil(5, 2)
Pm = np.zeros((15, 15))
for jj in range(15):
    Pm[(jj % 3) * 5 + jj % 5, jj] = 1
crt = np.abs(Pm @ L15 @ Pm.T - np.kron(L3, L5)).max() < 1e-12 and np.abs(Pm @ C15 @ Pm.T - np.kron(C3, C5)).max() < 1e-12
L4, S4, C4 = weil(15, 4); U2 = np.zeros((15, 15))
for jj in range(15):
    U2[(2 * jj) % 15, jj] = 1
r4 = np.abs(U2.T @ C4 @ U2 - C15).max() < 1e-12 and np.abs(U2.T @ L4 @ U2 - L15).max() < 1e-12
show("W1 pairs (N odd to 49, every unit r), the trace law and order 3, tr(P_flip C_3) = 1, the even/odd split of "
     "d_1 - d_2, rho(-I) = (-1/N) on the even part; the mirror's N (and the prime-factor criterion); CRT 15 = 3 x 5; "
     "rho_{15,4} = rho_{15,1}", (pairs, tr_ok, flip_ok, split_ok, par_ok, iso, split, iso == crit, crt, r4),
     tr_ok and flip_ok and split_ok and par_ok and iso == [5, 13, 17, 25, 29] and iso == crit and
     split == [3, 7, 9, 11, 15, 19, 21, 23, 27, 31, 33, 35] and crt and r4)

# W2: Leg(5), K_5 and R_5
P5 = 5
pts5 = [(1, 0), (0, 1), (1, 1), (1, 2), (1, 3), (1, 4)]
LEG = {1: 1, 4: 1, 2: -1, 3: -1}
def proj(v):
    x, y = v[0] % P5, v[1] % P5
    if x:
        return (1, y * pow(x, P5 - 2, P5) % P5), x
    return (0, 1), y
def rho5(M):
    R = np.zeros((6, 6))
    for jj, l in enumerate(pts5):
        p, s = proj((M[0][0] * l[0] + M[0][1] * l[1], M[1][0] * l[0] + M[1][1] * l[1]))
        R[pts5.index(p), jj] = LEG[s]
    return R
SL5 = [((a, b), (c, d)) for a, b, c, d in product(range(P5), repeat=4) if (a * d - b * c) % P5 == 1]
mm5 = lambda A, B: tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2)) % P5 for j in range(2)) for i in range(2))
inv5 = lambda A: ((A[1][1], -A[0][1] % P5), (-A[1][0] % P5, A[0][0]))
neg5 = lambda A: tuple(tuple((-x) % P5 for x in r) for r in A)
hom5 = all(np.allclose(rho5(mm5(A, B)), rho5(A) @ rho5(B)) for A in SL5 for B in SL5[::7])
cls = {mm5(mm5(g, ((1, 1), (0, 1))), inv5(g)) for g in SL5}
pcls = []
for A in cls:
    if neg5(A) not in pcls:
        pcls.append(A)
K5 = sum(rho5(A) for A in pcls)
eig = sorted(set(np.round(np.linalg.eigvals(K5).real, 9)))
s5 = np.sqrt(5)
Pa = (K5 - (2 - 2 * s5) * np.eye(6)) / (4 * s5); Pb = ((2 + 2 * s5) * np.eye(6) - K5) / (4 * s5)
proj_ok = np.allclose(Pa @ Pa, Pa) and np.allclose(Pb @ Pb, Pb) and np.allclose(Pa + Pb, np.eye(6))
mp.mp.dps = 30
def wp(z, tau):
    q = mp.exp(1j * mp.pi * tau)
    t2, t3 = mp.jtheta(2, 0, q), mp.jtheta(3, 0, q)
    zz = mp.pi * z
    return (mp.pi * t2 * t3 * mp.jtheta(4, zz, q) / mp.jtheta(1, zz, q)) ** 2 - mp.pi ** 2 / 3 * (t2 ** 4 + t3 ** 4)
def R5(tau):
    v = np.array([complex((wp(mp.mpf(a) / 5 * tau + mp.mpf(b) / 5, tau) -
                           wp(mp.mpf(2 * a % 5) / 5 * tau + mp.mpf(2 * b % 5) / 5, tau)) / mp.sqrt(2)) for a, b in pts5])
    Phi = rho5(((0, P5 - 1), (1, 0))) @ v
    return np.linalg.norm(Pb @ Phi) ** 2 / np.linalg.norm(Pa @ Phi) ** 2
r_om, r_i = R5(mp.mpf(1) / 2 + 1j * mp.sqrt(3) / 2), R5(1j)

# W2: G_3, Q_6 and the bundle
n27 = 27
gens = [lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % n27), lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % n27),
        lambda v: (v[1], v[2], v[0]), lambda v: (v[1], v[0], (v[0] * v[1] - v[2]) % n27)]
seen = {(3, 3, 3)}; dq = deque([(3, 3, 3)])
while dq:
    v = dq.popleft()
    for g in gens:
        u = g(v)
        if u not in seen:
            seen.add(u); dq.append(u)
pts = sorted(seen); ix = {p: i for i, p in enumerate(pts)}
perm = [tuple(ix[g(p)] for p in pts) for g in gens]
e = tuple(range(len(pts)))
comp = lambda a, b: tuple(a[b[i]] for i in range(len(a)))
val = {e: 0}; dq = deque([e]); defects = 0
for _ in [0]:
    while dq:
        a = dq.popleft()
        for g, c in zip(perm, (1, 5, 2, 3)):
            b = comp(g, a); vv = (val[a] + c) % 6
            if b in val:
                defects += val[b] != vv
            else:
                val[b] = vv; dq.append(b)
def blocks(a, b):
    par = list(range(len(pts)))
    def f(x):
        while par[x] != x:
            par[x] = par[par[x]]; x = par[x]
        return x
    todo = [(a, b)]
    while todo:
        x, y = todo.pop()
        fx, fy = f(x), f(y)
        if fx == fy:
            continue
        par[fx] = fy
        for g in perm:
            todo.append((g[x], g[y]))
    cl = {}
    for x in range(len(pts)):
        cl.setdefault(f(x), []).append(x)
    return tuple(sorted(map(tuple, cl.values())))
systems = {blocks(0, b) for b in range(1, len(pts))}
six = [s for s in systems if len(s) == 6]
bl = six[0]
bix = {x: k for k, B in enumerate(bl) for x in B}
qperm = [tuple(bix[g[B[0]]] for B in bl) for g in perm]
fixC = sum(1 for k in range(6) if qperm[2][k] == k)
def pmat(p):
    M = np.zeros((len(p), len(p)))
    for i, k in enumerate(p):
        M[k, i] = 1
    return M
def chiral_moments(pp, N, ms):
    L, S, C = weil(N, 1); R = S @ L.conj().T @ S.conj().T
    gL, gR, gC = np.kron(pmat(pp[0]), L), np.kron(pmat(pp[1]), R), np.kron(pmat(pp[2]), C)
    gCi = np.linalg.inv(gC)
    W = sum(np.linalg.matrix_power(gC, k) @ (gL + gR) @ np.linalg.matrix_power(gCi, k) for k in range(3))
    w = np.exp(2j * np.pi / 3); d = W.shape[0]; gC2 = gC @ gC
    Pi = [(np.eye(d) + w ** (-q) * gC + w ** q * gC2) / 3 for q in range(3)]
    D = Pi[1] - Pi[2]
    return [np.trace(D @ np.linalg.matrix_power(W, m)) for m in ms]
freeze = 0.0
for N in (3, 5, 7, 15):
    a, b = chiral_moments(perm, N, range(5)), chiral_moments(qperm, N, range(5))
    freeze = max(freeze, max(abs(x - y) for x, y in zip(a, b)))
m3 = [complex(x) for x in chiral_moments(qperm, 3, range(7))]
m7 = [complex(x) for x in chiral_moments(qperm, 7, range(7))]
show("W2 Leg(5) a homomorphism, |PSL(2, F_5)| class of L, K_5's eigenvalues, projectors; R_5^wp(omega_+), R_5^wp(i); "
     "|G_3|, character defects, 6-block systems, Fix(C) on Q_6; the O_27 - Q_6 chiral-moment difference (N = 3, 5, 7, 15, "
     "m = 0..4); Q_6 x Weil_3 moments; at N = 7, m = 4 and 6, against -108 sqrt(21) and -720 sqrt(21)",
     (hom5, len(pcls), eig, proj_ok, round(r_om, 10), round(r_i, 10), len(val), defects, len(six), fixC,
      "%.1e" % freeze, [round(x.real, 6) for x in m3], round(m7[4].real, 7), round(m7[6].real, 5)),
     hom5 and eig == sorted([round(2 - 2 * s5, 9), round(2 + 2 * s5, 9)]) and proj_ok and abs(r_om - 0.25) < 1e-12 and
     abs(r_i - 7 / 23) < 1e-12 and len(val) == 216 and defects == 0 and len(six) == 1 and fixC == 3 and freeze < 1e-8 and
     np.allclose([x.real for x in m3], [6, 0, 36, 0, 324, 0, 2916], atol=1e-8) and
     abs(m7[4] + 108 * np.sqrt(21)) < 1e-8 and abs(m7[6] + 720 * np.sqrt(21)) < 1e-7)

# W3
RL = 14
UU, VV = np.meshgrid(np.arange(-RL, RL + 1), np.arange(-RL, RL + 1), indexing="ij")
def lat(N, prime=False):
    if prime:
        return (lambda u, v: 2 * u * u + u * v + 2 * v * v), (lambda j: (4 * j / 15, -j / 15)), \
            (1 + 1j * np.sqrt(15)) / 4, 15
    c = (N + 1) / 4
    return (lambda u, v: u * u + u * v + c * v * v), (lambda j: (2 * c * j / N, -j / N)), (1 + 1j * np.sqrt(N)) / 2, N
def comps(tau, N, prime=False, odd=True):
    Q, sh, al, n = lat(N, prime); out = []
    for j in range(n):
        a, b = sh(j); u = UU + a; v = VV + b
        out.append(np.sum(((u + v * al) if odd else 1.0) * np.exp(2j * np.pi * tau * Q(u, v))))
    return np.array(out)
def V(x, y, N, prime=False):
    return y * y * float(np.sum(np.abs(comps(complex(x, y), N, prime)) ** 2))
def argmax_y(x, N, prime, lo, hi):
    g = (np.sqrt(5) - 1) / 2; a, b = lo, hi
    c, d = b - g * (b - a), a + g * (b - a)
    for _ in range(80):
        if V(x, c, N, prime) > V(x, d, N, prime):
            b = d
        else:
            a = c
        c, d = b - g * (b - a), a + g * (b - a)
    return (a + b) / 2
def vxx(x, y, N, prime, hh=1e-3):
    return (V(x + hh, y, N, prime) - 2 * V(x, y, N, prime) + V(x - hh, y, N, prime)) / hh ** 2
res3 = {}
for N, pr in ((7, False), (15, True), (11, False), (15, False), (19, False)):
    best = -1.0
    for x in np.linspace(-0.5, 0.5, 21):
        for y in np.linspace(0.85, 4.5, 74):
            if x * x + y * y >= 1:
                best = max(best, V(x, y, N, pr))
    vom = V(0.5, np.sqrt(3) / 2, N, pr)
    ys = argmax_y(0.0, N, pr, 1.0, 4.5)
    yh = argmax_y(0.5, N, pr, 0.9, 4.5)
    res3[(N, pr)] = (best <= vom + 1e-9, ys, V(0, ys, N, pr), vxx(0, ys, N, pr) < 0, V(0.5, yh, N, pr) < V(0, ys, N, pr),
                     vxx(0.5, yh, N, pr) > 0)
b7, b15p = res3[(7, False)][0], res3[(15, True)][0]
y11, y15, v15, y19 = res3[(11, False)][1], res3[(15, False)][1], res3[(15, False)][2], res3[(19, False)][1]
inter = all(res3[k][3] and res3[k][4] and res3[k][5] and not res3[k][0] for k in ((11, False), (15, False), (19, False)))
show("W3 boundary max at omega_+ for L_7 and L'_15; interior max on Re tau = 0 (V_xx < 0) with a saddle on Re tau = 1/2 "
     "(V_xx > 0, lower) for L_11, L_15, L_19; y* for L_11, L_15 (with V*), L_19",
     (b7, b15p, inter, "%.9f" % y11, "%.9f" % y15, "%.10f" % v15, "%.9f" % y19),
     b7 and b15p and inter and abs(y11 - 1.510994739) < 2e-8 and abs(y15 - 2.267789662) < 2e-8 and
     abs(v15 - 0.1043626076) < 1e-9 and abs(y19 - 2.910076101) < 2e-8)

# W4
def crtm(vec):
    M = np.zeros((3, 5), complex)
    for j in range(15):
        M[j % 3, j % 5] = vec[j]
    return M
rng = np.random.default_rng(20261128)
taus = [complex(rng.uniform(-.5, .5), rng.uniform(0.9, 1.6)) for _ in range(6)]
def rank(prime, odd):
    rs = []
    for t in taus:
        s = np.linalg.svd(crtm(comps(t, 15, prime, odd)), compute_uv=False)
        rs.append(int(np.sum(s / s[0] > 1e-9)))
    return sorted(set(rs))
ranks = (rank(False, False), rank(False, True), rank(True, False), rank(True, True))
def TA2(tau, shift):
    m, n = np.meshgrid(np.arange(-RL, RL + 1), np.arange(-RL, RL + 1), indexing="ij")
    a, b = m + shift, n + shift
    return np.sum(np.exp(2j * np.pi * tau * (a * a + a * b + b * b)))
idw = 0.0
for t in taus:
    ser = comps(t, 15) / (1j * np.sqrt(15) / 2)
    A, B, Cc, D = ser[6], ser[3], ser[1] - ser[4], ser[7] + ser[2]
    T0, T1 = TA2(t, 0), TA2(t, 1 / 3)
    sc = max(abs(A * D), abs(B * T0), abs(A * T0))
    idw = max(idw, abs(A * D + B * Cc) / sc, abs(B * T0 - D * T1) / sc, abs(A * T0 + Cc * T1) / sc)
show("W4 CRT 3 x 5 ranks at six tau (L_15 even, odd; L'_15 even, odd); AD + BC = 0, B T0 = D T1, A T0 = -C T1 as "
     "functions at six tau, worst relative residual", (ranks, "%.1e" % idw),
     ranks == ([3], [2], [2], [3]) and idw < 1e-10)
sys.exit(0 if ok else 1)
