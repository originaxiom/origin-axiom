"""Q0252 (refiles Q0216), banking seat V1 (fam1-v1-unset-04): own recomputation over SL(2, F_25) of the Weil character, Lambda^2 W_13 =
P_2 + P_6 + P_10, the invariant symmetric form counts (15 geometric, 7 joined), the Riley image of m004, the peripheral
values, Delta_chi's distribution and the shortest witness.
--control replaces psi_6 by psi_4 in the decomposition, which must fail (exit 1)."""
import cmath
import math
import sys
from collections import Counter, deque

import numpy as np

CONTROL = "--control" in sys.argv[1:]
fails = []


def check(ok, what):
    if not ok:
        fails.append(what)


# F_25 = F_5[d]/(d^2 - 2); x = a0 + 5 a1
Q = 25
def enc(a0, a1):
    return a0 % 5 + 5 * (a1 % 5)


ADD = [[enc(x % 5 + y % 5, x // 5 + y // 5) for y in range(Q)] for x in range(Q)]
MUL = [[enc((x % 5) * (y % 5) + 2 * (x // 5) * (y // 5), (x % 5) * (y // 5) + (x // 5) * (y % 5)) for y in range(Q)]
       for x in range(Q)]
NEG = [enc(-(x % 5), -(x // 5)) for x in range(Q)]
INV = [None] + [next(y for y in range(1, Q) if MUL[x][y] == 1) for x in range(1, Q)]
ONE, D = 1, 5
assert MUL[D][D] == 2 and all(MUL[x][INV[x]] == 1 for x in range(1, Q))


def power(x, n):
    r = ONE
    for _ in range(n):
        r = MUL[r][x]
    return r


def sub(x, y):
    return ADD[x][NEG[y]]


ETA = [0] + [1 if power(x, 12) == 1 else -1 for x in range(1, Q)]
TR = [(2 * (x % 5)) % 5 for x in range(Q)]
XI = next(x for x in range(1, Q) if all(power(x, 24 // p) != 1 for p in (2, 3)))
LOG = {power(XI, j): j for j in range(24)}
assert len(LOG) == 24

# the group
G = [(a, b, c, d) for a in range(Q) for b in range(Q) for c in range(Q) for d in range(Q)
     if sub(MUL[a][d], MUL[b][c]) == ONE]
N = len(G)
IDX = {g: i for i, g in enumerate(G)}


def mm(g, h):
    a, b, c, d = g
    e, f, k, l = h
    return (ADD[MUL[a][e]][MUL[b][k]], ADD[MUL[a][f]][MUL[b][l]], ADD[MUL[c][e]][MUL[d][k]], ADD[MUL[c][f]][MUL[d][l]])


def neg(g):
    return tuple(NEG[x] for x in g)


SQ = [IDX[mm(g, g)] for g in G]
NG = [IDX[neg(g)] for g in G]

# 1. the card's closed-form Weil character
def chi_card(g):
    a, b, c, d = g
    if c == 0:
        if a == ONE and b == 0:
            return 25.0
        if a == ONE:
            return -5.0 * ETA[MUL[2][b]]
        return float(ETA[a])
    t = MUL[MUL[2][sub(ADD[a][d], 2)]][INV[c]]
    Gt = 25.0 if t == 0 else -5.0 * ETA[t]
    return -(ETA[c] / 5.0) * Gt


chi = np.array([chi_card(g) for g in G])

# an explicit Weil representation on C[F_25], built on generators and propagated by breadth-first search; consistency on
# every edge proves it a representation; conventions (sign of the Fourier kernel, normalising fourth root, the torus
# action) are searched and every consistent one reported
PSI = [cmath.exp(2j * math.pi * TR[x] / 5) for x in range(Q)]
SQR = [MUL[x][x] for x in range(Q)]


def gen_mats(kappa, s, inv_t):
    Ub = {}
    for bb in (ONE, D):
        Ub[bb] = np.diag([PSI[MUL[bb][SQR[x]]] for x in range(Q)])
    H = np.zeros((Q, Q), complex)
    t = INV[XI] if inv_t else XI
    for x in range(Q):
        H[x, MUL[t][x]] = ETA[XI]
    Wm = np.array([[kappa * PSI[MUL[s][MUL[2][MUL[x][y]]]] / 5 for y in range(Q)] for x in range(Q)])
    return [((ONE, ONE, 0, ONE), Ub[ONE]), ((ONE, D, 0, ONE), Ub[D]), ((XI, 0, 0, INV[XI]), H), ((0, ONE, NEG[ONE], 0), Wm)]


def bfs(gens):
    rho = {IDX[(ONE, 0, 0, ONE)]: np.eye(Q, dtype=complex)}
    dq = deque([IDX[(ONE, 0, 0, ONE)]])
    while dq:
        i = dq.popleft()
        for gg, M in gens:
            j = IDX[mm(G[i], gg)]
            P = rho[i] @ M
            if j in rho:
                if np.max(np.abs(rho[j] - P)) > 1e-8:
                    return None
            else:
                rho[j] = P
                dq.append(j)
    return np.array([np.trace(rho[i]).real if abs(np.trace(rho[i]).imag) < 1e-8 else np.nan for i in range(N)]) \
        if len(rho) == N else None


consistent, match = 0, 0
for kappa in (1, -1, 1j, -1j):
    for s in (ONE, NEG[ONE]):
        for inv_t in (False, True):
            tr = bfs(gen_mats(kappa, s, inv_t))
            if tr is None:
                continue
            consistent += 1
            if not np.isnan(tr).any() and np.max(np.abs(tr - chi)) < 1e-8:
                match += 1
check(match >= 1, "closed-form Weil character matches no explicit Weil representation (%d consistent)" % consistent)

# conjugacy classes
cls = [-1] * N
reps = []
for i in range(N):
    if cls[i] >= 0:
        continue
    k = len(reps)
    reps.append(i)
    for g in G:
        gi = (g[3], NEG[g[1]], NEG[g[2]], g[0])
        j = IDX[mm(mm(g, G[i]), gi)]
        cls[j] = k
ncls = len(reps)
sizes = Counter(cls)


def ip(x, y):
    return float(np.real(np.sum(x * np.conj(y)))) / N


chiW = (chi + chi[NG]) / 2
L2 = (chiW**2 - chiW[SQ]) / 2
check(abs(ip(chiW, chiW) - 1) < 1e-9 and abs(chiW[IDX[(ONE, 0, 0, ONE)]] - 13) < 1e-9, "W_13 irreducible of dim 13")


# 2. principal series by the fixed-point formula on P^1(F_25)
P1 = [(ONE, y) for y in range(Q)] + [(0, ONE)]  # lines (x : y) normalised; (0 : 1) is the line of e_2, (1 : 0) of e_1


def norm_line(u, v):
    if u != 0:
        iu = INV[u]
        return (ONE, MUL[v][iu])
    return (0, ONE)


def chi_P(k):
    z = [cmath.exp(2j * math.pi * k * j / 24) for j in range(24)]
    out = np.zeros(N, complex)
    for i, (a, b, c, d) in enumerate(G):
        s = 0
        for (u, v) in P1:  # column vector (u, v)
            u2, v2 = ADD[MUL[a][u]][MUL[b][v]], ADD[MUL[c][u]][MUL[d][v]]
            if norm_line(u2, v2) == (u, v):
                lam = MUL[u2][INV[u]] if u != 0 else MUL[v2][INV[v]]
                s += z[LOG[lam]]
        out[i] = s
    return out


CH = {k: chi_P(k) for k in (2, 4, 6, 8, 10)}
irr = all(abs(ip(CH[k], CH[k]) - 1) < 1e-9 for k in CH)
distinct = all(abs(ip(CH[k], CH[l])) < 1e-9 for k in CH for l in CH if k < l)
fs = {k: round(float(np.real(np.sum(CH[k][SQ]))) / N, 9) for k in CH}
use = (2, 4, 10) if CONTROL else (2, 6, 10)
mult = {k: round(ip(L2, CH[k]), 9) + 0.0 for k in CH}
rest = L2 - sum(CH[k] for k in use)
dec_ok = all(abs(mult[k] - 1) < 1e-9 for k in use) and np.max(np.abs(rest)) < 1e-8
ind_sum = round(float(np.sum(L2[SQ])) / N, 9)
check(irr and distinct and dec_ok and abs(ind_sum - 3) < 1e-9 and all(abs(fs[k] - 1) < 1e-9 for k in use),
      "Lambda^2 W_13 = P_2 + P_6 + P_10 (mult %s, indicator sum %s)" % (mult, ind_sum))
FROB = [IDX[tuple(power(x, 5) for x in g)] for g in G]
frob_ok = (np.max(np.abs(CH[2][FROB] - CH[10])) < 1e-9 and np.max(np.abs(CH[6][FROB] - CH[6])) < 1e-9
           and np.max(np.abs(CH[10][FROB] - CH[2])) < 1e-9)
check(frob_ok, "Frobenius on P_2, P_6, P_10")

# 3. invariant forms. W_13 and the trivial character: their multiplicity in Lambda^2 W and their indicators
triv = np.ones(N)
fsW = round(float(np.sum(chiW[SQ])) / N, 9)
mW_L2, m1_L2 = round(ip(L2, chiW), 9) + 0.0, round(ip(L2, triv), 9) + 0.0
# geometric: so(16) = Lambda^2 W + 3 W + 3 triv; joined: Lambda^2 W + W (x) sgn + W (x) V_2 + Lambda^2(sgn + V_2)
# D_5 characters (rotations r^j, reflections): triv, sgn, V_1, V_2
d5 = [("r", j) for j in range(5)] + [("s", j) for j in range(5)]
def d5chi(name, e):
    kind, j = e
    if name == "triv":
        return 1.0
    if name == "sgn":
        return 1.0 if kind == "r" else -1.0
    m = 1 if name == "V1" else 2
    return 2 * math.cos(2 * math.pi * m * j / 5) if kind == "r" else 0.0


def d5sq(e):
    kind, j = e
    return ("r", (2 * j) % 5) if kind == "r" else ("r", 0)


R3 = [d5chi("sgn", e) + d5chi("V2", e) for e in d5]
L2R3 = [(R3[i] ** 2 - (d5chi("sgn", d5sq(e)) + d5chi("V2", d5sq(e)))) / 2 for i, e in enumerate(d5)]
d5dec = {nm: round(sum(L2R3[i] * d5chi(nm, e) for i, e in enumerate(d5)) / 10, 9) + 0.0 for nm in ("triv", "sgn", "V1", "V2")}
d5fs = {nm: round(sum(d5chi(nm, d5sq(e)) for e in d5) / 10, 9) for nm in ("triv", "sgn", "V1", "V2")}
geo = {"P2": 1, "P6": 1, "P10": 1, "W": 3 + mW_L2, "triv": 3 + m1_L2}
joined = {"P2": 1, "P6": 1, "P10": 1, "W(x)sgn": 1, "W(x)V2": 1}
for nm, m in d5dec.items():
    if m:
        joined["1(x)" + nm] = int(m)
all_real = abs(fsW - 1) < 1e-9 and all(abs(d5fs[n] - 1) < 1e-9 for n in d5fs)
dim_geo = 3 * 26 + int(geo["W"]) * 13 + int(geo["triv"])
dim_joined = 3 * 26 + 13 + 26 + int(sum(d5dec[n] * (1 if n in ("triv", "sgn") else 2) for n in d5dec))
comm_geo = sum(int(m) ** 2 for m in geo.values())
forms_geo = sum(int(m) * (int(m) + 1) // 2 for m in geo.values())
comm_j = sum(m * m for m in joined.values())
forms_j = sum(m * (m + 1) // 2 for m in joined.values())
check(all_real and dim_geo == 120 and dim_joined == 120 and (comm_geo, forms_geo, comm_j, forms_j) == (21, 15, 7, 7),
      "forms: %s" % ((comm_geo, forms_geo, comm_j, forms_j),))

# 4. m004: Riley's a, b with omega -> 3 + 3d
OM = enc(3, 3)
om_ok = ADD[sub(MUL[OM][OM], OM)][ONE] == 0
A = (ONE, ONE, 0, ONE)
Bm = (ONE, 0, OM, ONE)


def ginv(g):
    return (g[3], NEG[g[1]], NEG[g[2]], g[0])


seen = {IDX[(ONE, 0, 0, ONE)]}
dq = deque(seen)
while dq:
    i = dq.popleft()
    for s in (A, Bm, ginv(A), ginv(Bm)):
        j = IDX[mm(G[i], s)]
        if j not in seen:
            seen.add(j)
            dq.append(j)
surj = len(seen) == N
w = mm(mm(mm(Bm, ginv(A)), ginv(Bm)), A)
rel_ok = mm(A, w) == mm(w, Bm)
lam = mm(mm(mm(mm(w, A), ginv(Bm)), ginv(A)), Bm)
lam_ok = lam == neg((ONE, MUL[3][D], 0, ONE))
U = [IDX[(ONE, x, 0, ONE)] for x in range(Q)]
periph = all(abs(CH[k][U[0]] - 26) < 1e-9 and all(abs(CH[k][U[x]] - 1) < 1e-9 for x in range(1, Q)) for k in (2, 6, 10))
deg = {k: 26 * (24 // math.gcd(k, 24)) for k in (2, 6, 10)}


# cusps of the cover G/K_k (K_k = kernel of psi_k on the Borel): orbits of the peripheral image on the cosets
def cusp_count(k, periph_gens):
    order = 24 // math.gcd(k, 24)
    # coset of g: (line g e_1, psi_k-class of the scalar by which g acts on e_1 modulo the kernel) -> (line, j mod order)
    def coset(g):
        a, b, c, d = g
        line = norm_line(a, c)
        lamv = a if line[0] != 0 else c  # g e_1 = (a, c) = lamv * representative
        return (line, LOG[lamv] % order)
    pts = {coset(g) for g in G}
    rep = {}
    for g in G:
        rep.setdefault(coset(g), g)
    seen2, orbits = set(), 0
    for p in pts:
        if p in seen2:
            continue
        orbits += 1
        dq2 = deque([rep[p]])
        seen2.add(p)
        while dq2:
            g = dq2.popleft()
            for s in periph_gens:
                h = mm(s, g)
                q = coset(h)
                if q not in seen2:
                    seen2.add(q)
                    dq2.append(h)
    return len(pts), orbits


cusps_pm = {k: cusp_count(k, [A, lam]) for k in (2, 6, 10)}
cover_ok = all(cusps_pm[k][0] == deg[k] for k in deg) and tuple(cusps_pm[k][1] for k in (2, 6, 10)) == (24, 8, 24)
check(om_ok and surj and rel_ok and lam_ok and periph and cover_ok, "m004 image, longitude, peripheral or cover counts %s" % cusps_pm)

# 5. Delta_chi
Dl = np.real(CH[2] + CH[10] - 2 * CH[6])
dist = Counter(int(round(v)) for v in Dl)
dist_ok = dict(dist) == {-6: 1300, 0: 13000, 6: 1300} and all(abs(Dl[u]) < 1e-9 for u in U)
# Delta_chi is a function of the trace: check on the group, then the length bound over Z[omega] (omega = exp(pi i/3))
by_tr = {}
tr_fn = True
for i, g in enumerate(G):
    t = ADD[g[0]][g[3]]
    v = int(round(Dl[i]))
    if by_tr.setdefault(t, v) != v:
        tr_fn = False
w_c = cmath.exp(1j * math.pi / 3)


def lam_abs(t):
    r = cmath.sqrt(t * t - 4)
    return max(abs((t + r) / 2), abs((t - r) / 2))


t_ab = 2 + w_c
L_ab = 2 * math.log(lam_abs(t_ab))
fourcosh = 4 * math.cosh(L_ab)
cosh_ok = abs(fourcosh - (7 + math.sqrt(21))) < 1e-9
bound = lam_abs(t_ab) + 1 / lam_abs(t_ab)
shorter_nonzero, n_shorter, n_equal_nonzero = [], 0, 0
for m in range(-12, 13):
    for n in range(-12, 13):
        t = m + n * w_c
        if abs(t) > bound + 1e-9:
            continue
        la = lam_abs(t)
        if la <= 1 + 1e-12:  # elliptic or parabolic, not loxodromic
            continue
        Lt = 2 * math.log(la)
        tf = ADD[enc(m, 0)][MUL[enc(n, 0)][OM]]
        v = by_tr[tf]
        if Lt < L_ab - 1e-12:
            n_shorter += 1
            if v != 0:
                shorter_nonzero.append((m, n))
        elif abs(Lt - L_ab) < 1e-12 and v != 0:
            n_equal_nonzero += 1
d_ab = int(round(Dl[IDX[mm(A, Bm)]]))
tr_ab_ok = ADD[ONE][ADD[ONE][OM]] == ADD[mm(A, Bm)[0]][mm(A, Bm)[3]]
check(dist_ok and tr_fn and cosh_ok and not shorter_nonzero and d_ab == 6 and tr_ab_ok,
      "Delta_chi or the shortest witness (shorter nonzero %s)" % shorter_nonzero)

# 6. new: the bound 4 cosh L = |t|^2 + |t^2 - 4| >= 2 |t|^2 - 4, so L <= L(ab) needs N(t) <= 7 (N(t) is an integer)
import itertools
from fractions import Fraction


def nw(m, n):                                       # N(m + n w), w^2 = w - 1
    return m * m + m * n + n * n


formula = max(abs(4 * math.cosh(2 * math.log(lam_abs(m + n * w_c))) - (abs(m + n * w_c) ** 2 + abs((m + n * w_c) ** 2 - 4)))
              for m in range(-6, 7) for n in range(-6, 7) if lam_abs(m + n * w_c) > 1 + 1e-9) < 1e-8
nmax = math.floor((4 + 7 + math.sqrt(21)) / 2)
low_ok, n_low = True, 0
for m in range(-4, 5):
    for n in range(-4, 5):
        if nw(m, n) > 7:
            continue
        sq = (m * m - n * n - 4, 2 * m * n + n * n)  # t^2 - 4 in the basis 1, w
        A2, B2 = nw(m, n), nw(*sq)                  # 4 cosh L = A2 + sqrt(B2); compare with 7 + sqrt(21) exactly
        n_low += 1
        v = by_tr[ADD[enc(m, 0)][MUL[enc(n, 0)][OM]]]
        shorter = (B2 < (7 - A2) ** 2 + 21) or (7 - A2) ** 2 + 21 <= B2 and (B2 - (7 - A2) ** 2 - 21) ** 2 < 4 * (7 - A2) ** 2 * 21
        if shorter and v != 0 and A2 + math.sqrt(B2) > 4 + 1e-12:
            low_ok = False
edge = max(max(abs(m), abs(n)) for m in range(-9, 10) for n in range(-9, 10) if nw(m, n) <= 7)
wit = nw(2, 1) == 7 and nw(-1, 5) == 21 and (2 * 2 - 1 - 4, 2 * 2 + 1) == (-1, 5)
check(formula and nmax == 7 and low_ok and edge <= 4 and wit, "norm enumeration")
# the 120 generators on the even half-spin of Cl(16): T_ab = (i/2) g_a g_b as signed permutations times powers of i
def gam(a, st):                                     # Jordan-Wigner: g_{2k}, g_{2k+1} on 8 qubits; returns (state, power of i)
    k, odd = divmod(a, 2)
    ph = 2 * bin(st & ((1 << k) - 1)).count("1")
    if odd:
        ph += 1 if not (st >> k) & 1 else 3
    return st ^ (1 << k), ph % 4


even = [s_ for s_ in range(256) if bin(s_).count("1") % 2 == 0]
ops = []
for a_, b_ in itertools.combinations(range(16), 2):
    row = {}
    for s_ in even:
        u_, p1 = gam(b_, s_)
        v_, p2 = gam(a_, u_)
        row[s_] = (v_, (p1 + p2 + 1) % 4)           # the extra i of T = (i/2) g_a g_b
    ops.append(row)
IP = [(1, 0), (0, 1), (-1, 0), (0, -1)]
spin_ok, pairs = True, 0
for i_, A_ in enumerate(ops):
    for j_, B_ in enumerate(ops):
        re = im = 0
        for s_ in even:
            u_, p1 = B_[s_]
            v_, p2 = A_[u_]
            if v_ == s_:
                q_ = IP[(p1 + p2) % 4]
                re += q_[0]
                im += q_[1]
        pairs += 1
        if (Fraction(re, 4), im) != (32 if i_ == j_ else 0, 0):
            spin_ok = False
check(spin_ok and pairs == 14400 and len(even) == 128, "half-spin traces")
cusps_u = {k: cusp_count(k, [A, neg(lam)]) for k in (2, 6, 10)}
two = tuple(cusps_u[k][1] for k in (2, 6, 10)) == (24, 8, 24)
check(two, "cusp counts without -1 %s" % cusps_u)

print("DECISIVE: |SL(2, F_25)| = %d, %d classes; closed-form Weil character equals the trace of %d of %d consistent explicit Weil representations on C[F_25]; <chi_W, chi_W> = 1, chi_W(I) = 13: %s" % (N, ncls, match, consistent, abs(ip(chiW, chiW) - 1) < 1e-9))
print("DECISIVE: P_2, P_4, P_6, P_8, P_10 irreducible and distinct: %s; Frobenius-Schur %s; multiplicities in Lambda^2 W_13 %s; Lambda^2 W_13 = P_2 + P_6 + P_10 exactly: %s; indicator sum %s; Frobenius swaps P_2 and P_10, fixes P_6: %s" % (irr and distinct, sorted(fs.items()), sorted(mult.items()), dec_ok, ind_sum, frob_ok))
print("DECISIVE: W_13 indicator %s, in Lambda^2 W: W %s, triv %s; D_5 Lambda^2(sgn + V_2) = %s; geometric commutant %d, symmetric forms %d; joined commutant %d, symmetric forms %d; dims %d, %d" % (fsW, mW_L2, m1_L2, {k: v for k, v in d5dec.items() if v}, comm_geo, forms_geo, comm_j, forms_j, dim_geo, dim_joined))
print("DECISIVE: Riley <a, b> mod 5 is all of SL(2, F_25): %s; a w = w b: %s; longitude = -U(3d): %s; chi_P(U(x)) = 26, 1: %s; cover degrees %s; cusps (+-U peripheral) %s" % (surj, rel_ok, lam_ok, periph, [deg[k] for k in (2, 6, 10)], [cusps_pm[k][1] for k in (2, 6, 10)]))
print("DECISIVE: Delta_chi distribution %s, zero on U(F_25), a function of the trace: %s; Delta_chi(ab) = %d, 4 cosh L(ab) = 7 + sqrt(21): %s; loxodromic traces in Z[omega] shorter than ab: %d, with Delta_chi != 0: %d; as long as ab with Delta_chi != 0: %d" % (sorted(dist.items()), tr_fn, d_ab, cosh_ok, n_shorter, len(shorter_nonzero), n_equal_nonzero))
print("DECISIVE: 4 cosh L = |t|^2 + |t^2 - 4| for loxodromic t: %s; so L <= L(ab) needs N(t) <= %d; of the %d traces with N(t) <= 7 none shorter than ab has Delta_chi != 0, by exact integers: %s; N(2 + w) = 7, N(-1 + 5w) = 21: %s" % (formula, nmax, n_low, low_ok, wit))
print("DECISIVE: Tr(T_a T_b) = 32 delta_ab on the 128-dimensional even half-spin of Cl(16), %d pairs, exact: %s; cusp counts with the peripheral image free of -1: %s" % (pairs, spin_ok, [cusps_u[k][1] for k in (2, 6, 10)]))
if fails:
    print("FAILED: " + "; ".join(fails))
    sys.exit(1)
print("all checks hold")
