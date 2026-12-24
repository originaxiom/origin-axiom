#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0268 (refiles Q0153): an own recomputation from the claim card's definitions alone, sharing nothing
with the producer's code. Derivation only: no value is compared with a measured one. mpmath (60 to 170 digits), numpy for one grid.
Z_1 by Chowla-Selberg after reduction to the fundamental domain, with K_{3/2}, K_{5/2} in closed form.
  E1 direct coset sums (1D Poisson in m within each residue class) against p^(1-s) Z_1(g_ell tau) - Z_1(tau); the cusp
     Laurent ratios; P^1(F_5) under L and L R, with the card's corrected action on (m, n);
  E2 -31/32, -31/1024; the spin-twisted ratio at tau = i and 1/4 + 3i/2 against the card's brackets; whether a varying ratio can show
     that a function is not a linear combination of E(., 3) and E(., 2): the same test on 2 E(., 3); then a determinant at three points;
  E3 the 8 potentials: Hessians at i and rho, V_2(rho), V_3(rho), V_5(rho), F(rho) against F(i) and 72 own points, gradients
     at those points; Z_1 on a grid of the fundamental domain;
  E4 Z_{gamma^* chi}(gamma tau) = Z_chi(tau) with the card's gamma^*, for gamma in {S, T, S T, T S^-1} and for random gamma.
    python3 relays/claims/banking/q0268_own.py               the decisive run
    python3 relays/claims/banking/q0268_own.py --control     the failing control: chi_ell = 1 (untwisted)
Exit 0 when the run computed (its findings are in the decisive lines); with --control, 1 when the card's outcome is lost."""
import sys
from fractions import Fraction
import random
import mpmath as mp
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


def K(nu2, z):                                   # K_{3/2} (nu2 = 3) and K_{5/2} (nu2 = 5) in closed form
    base = mp.sqrt(mp.pi / (2 * z)) * mp.exp(-z)
    return base * (1 + 1 / z) if nu2 == 3 else base * (1 + 3 / z + 3 / z ** 2)


def reduce(t):
    for _ in range(200):
        t = t - mp.nint(mp.re(t))
        if abs(t) < 1 - mp.mpf(10) ** (-mp.mp.dps + 5):
            t = -1 / t
        else:
            return t
    return t


SIG = {}
def sigma(N, e):
    key = (N, e, mp.mp.dps)
    if key not in SIG:
        SIG[key] = sum(mp.mpf(d) ** e for d in range(1, N + 1) if N % d == 0)
    return SIG[key]


def Z1(t, s):
    t = reduce(t)
    x, y = mp.re(t), mp.im(t)
    s = mp.mpf(s)
    out = mp.zeta(2 * s) * y ** s + mp.sqrt(mp.pi) * mp.gamma(s - 0.5) / mp.gamma(s) * mp.zeta(2 * s - 1) * y ** (1 - s)
    pref = 4 * mp.pi ** s / mp.gamma(s) * mp.sqrt(y)
    zmax = mp.mp.dps * 2.31 + 12
    N = 1
    acc = mp.mpf(0)
    while 2 * mp.pi * N * y < zmax:
        acc += mp.mpf(N) ** (s - 0.5) * sigma(N, 1 - 2 * s) * K(int(2 * s - 1), 2 * mp.pi * N * y) * mp.cos(2 * mp.pi * N * x)
        N += 1
    return out + pref * acc


LINES = {p: ["inf"] + list(range(p)) for p in (2, 3, 5)}


def Zchi(t, s, p, l):
    if CONTROL:
        return Z1(t, s)
    g = p * t if l == "inf" else (t - l) / p
    return mp.mpf(p) ** (1 - s) * Z1(g, s) - Z1(t, s)


def Zchi_direct(t, s, p, l):
    """p * S_L - Z_1 with S_L = (1/2) sum over the coset lattice, by 1D Poisson in m within each residue class"""
    x, y = mp.re(t), mp.im(t)
    s = mp.mpf(s)
    c0 = mp.sqrt(mp.pi) * mp.gamma(s - 0.5) / mp.gamma(s)
    pre = 4 * mp.pi ** s / mp.gamma(s)
    zmax = mp.mp.dps * 2.31 + 12
    if l == "inf":                                # n = p n', all m
        SL = mp.zeta(2 * s) * y ** s + c0 * y ** (1 - s) * mp.mpf(p) ** (1 - 2 * s) * mp.zeta(2 * s - 1)
        n = 1
        while 2 * mp.pi * p * n * y < zmax:
            b = p * n * y; a = p * n * x
            j = 1
            while 2 * mp.pi * j * b < zmax:
                SL += y ** s * pre * mp.mpf(j) ** (s - 0.5) * b ** (0.5 - s) * K(int(2 * s - 1), 2 * mp.pi * j * b) * mp.cos(2 * mp.pi * j * a)
                j += 1
            n += 1
    else:                                         # m = -l n + p k
        SL = mp.zeta(2 * s) * mp.mpf(p) ** (-2 * s) * y ** s + y ** s * mp.mpf(p) ** (-2 * s) * c0 * (y / p) ** (1 - 2 * s) * mp.zeta(2 * s - 1)
        n = 1
        while 2 * mp.pi * n * y / p < zmax:
            b = n * y / p; a = n * (x - l) / p
            j = 1
            while 2 * mp.pi * j * b < zmax:
                SL += y ** s * mp.mpf(p) ** (-2 * s) * pre * mp.mpf(j) ** (s - 0.5) * b ** (0.5 - s) * K(int(2 * s - 1), 2 * mp.pi * j * b) * mp.cos(2 * mp.pi * j * a)
                j += 1
            n += 1
    return p * SL - Z1(t, s)


# E1
mp.mp.dps = 90
worst = mp.mpf(0); n1 = 0
for t in (mp.mpc(0, 1), mp.mpc("0.1234", "1.1789")):
    for p in (2, 3, 5):
        for l in LINES[p]:
            for s in (2, 3):
                worst = max(worst, abs(Zchi_direct(t, s, p, l) - Zchi(t, s, p, l)) / abs(Z1(t, s)))
                n1 += 1
lau, lau_ok = {}, True
for p in (2, 3, 5):
    for s in (2, 3):
        inf = Fraction(p - 1)
        hor = -(1 - Fraction(p) ** (1 - 2 * s))
        tot = inf + p * hor
        lau[(p, s)] = (str(inf), str(hor), str(tot))
        lau_ok &= tot == -(1 - Fraction(p) ** (2 - 2 * s))
card_h = {(2, 2): "-7/8", (2, 3): "-31/32", (3, 2): "-26/27", (3, 3): "-242/243", (5, 2): "-124/125", (5, 3): "-3124/3125"}
card_t = {(2, 2): "-3/4", (2, 3): "-15/16", (3, 2): "-8/9", (3, 3): "-80/81", (5, 2): "-24/25", (5, 3): "-624/625"}
lau_ok &= all(lau[k][1] == card_h[k] and lau[k][2] == card_t[k] for k in card_h)
def line_of(v, p):
    m, n = v[0] % p, v[1] % p
    if n == 0:
        return "inf"
    return (-m * pow(n, -1, p)) % p                # m + j n = 0
def orbits(M, p):
    pts = [(1, 0)] + [(-j % p, 1) for j in range(p)]
    lab = {line_of(v, p): v for v in pts}
    # the card's action on lattice vectors (its gamma^*): (m, n) -> (d m + b n, c m + a n)
    act = lambda l: line_of((M[1][1] * lab[l][0] + M[0][1] * lab[l][1], M[1][0] * lab[l][0] + M[0][0] * lab[l][1]), p)
    seen, out = set(), []
    for l in lab:
        if l in seen:
            continue
        o, c = [l], act(l)
        while c != l:
            o.append(c); c = act(c)
        seen |= set(o); out.append(len(o))
    return sorted(out), [l for l in lab if act(l) == l]
oL, oLR = orbits(((1, 1), (0, 1)), 5), orbits(((1, 1), (1, 2)), 5)
show("E1 direct coset sums agree with p^(1-s) Z_1(g tau) - Z_1(tau) below 1e-75 (configurations); Laurent ratios as the card "
     "states; P^1(F_5) orbits and fixed lines under L and L R:", (bool(worst < mp.mpf(10) ** -75), n1, lau_ok, oL, oLR),
     worst < mp.mpf(10) ** -75 and lau_ok and oL == ([1, 5], ["inf"]) and oLR == ([1, 5], [2]))

# E2
eta3 = -(1 - Fraction(2) ** (1 - 6))
mp.mp.dps = 40
def ratio(t):
    E = lambda s: Z1(t, s) / mp.zeta(2 * s)
    El0 = Zchi(t, 3, 2, 0) / (mp.mpf(-31) / 32 * mp.zeta(6))
    return (El0 - E(3)) / (E(3) - E(2))
r_i, r_g = ratio(mp.mpc(0, 1)), ratio(mp.mpc("0.25", "1.5"))
br = (int(mp.floor(r_i * 10 ** 9)), int(mp.floor(r_g * 10 ** 9)))
show("E2 -(1 - 2^(1-2s)) at s = 3 and its /32; floor(10^9 ratio) at tau = i and 1/4 + 3i/2:",
     (str(eta3), str(eta3 / 32), br), eta3 == Fraction(-31, 32) and eta3 / 32 == Fraction(-31, 1024) and br == (4182692867, -1255263740))

# the card's inference: the ratio (X - E3) / (E3 - E2) varies, "proving" that X is not a constant linear combination of E3 and E2.
# a constant ratio c is X = (1 + c) E3 - c E2, coefficients of sum 1 only. The same test on X = 2 E3, which is a linear combination:
E_ = lambda t, s: Z1(t, s) / mp.zeta(2 * s)
two = [E_(t, 3) / (E_(t, 3) - E_(t, 2)) for t in (mp.mpc(0, 1), mp.mpc("0.25", "1.5"))]
two_b = tuple(int(mp.floor(x * 10 ** 9)) for x in two)
# the claim itself, tested on its own definition: X, E3, E2 at three points
ts = (mp.mpc(0, 1), mp.mpc("0.25", "1.5"), mp.mpc("0.1234", "1.1789"))
El = lambda t: Zchi(t, 3, 2, 0) / (mp.mpf(-31) / 32 * mp.zeta(6))
def det_(r):                                     # written out: the second matrix is singular
    (a, b, c), (d, e, f), (g, h_, k) = r
    return a * (e * k - f * h_) - b * (d * k - f * g) + c * (d * h_ - e * g)
det3 = abs(det_([[El(t), E_(t, 3), E_(t, 2)] for t in ts]))
det2 = abs(det_([[2 * E_(t, 3), E_(t, 3), E_(t, 2)] for t in ts]))
# and at the cusp: E_l0 - y^3 dies off, so X = a E3 + b E2 forces a = 1, b = 0; but E_l0 is not E3
yy = mp.mpf(40); cusp = abs(El(mp.mpc(0, yy)) - yy ** 3) < 1 and abs(E_(mp.mpc(0, yy), 2) - yy ** 2) < 1
show("E2 the card's test on 2 E(., 3), which is a linear combination of E(., 3) and E(., 2): floor(10^9 ratio) at tau = i and 1/4 + 3i/2, so a varying ratio does not show that a function is none:",
     (two_b, two_b[0] != two_b[1]), two_b[0] != two_b[1])
show("E2 the claim by its own definition: the 3 x 3 determinant of (E_l0(., 3), E(., 3), E(., 2)) at three points is not 0 (above 1e-3), while that of (2 E(., 3), E(., 3), E(., 2)) is (below 1e-30); at y = 40 E_l0 is y^3 up to less than 1, with no y^2:",
     (bool(det3 > mp.mpf("1e-3")), bool(det2 < mp.mpf(10) ** -30), bool(cusp)), det3 > mp.mpf("1e-3") and det2 < mp.mpf(10) ** -30 and cusp)

# E3
mp.mp.dps = 60
def pots(t):
    out = {}
    for s in (2, 3):
        out[("Z1", s)] = Z1(t, s)
        for p in (2, 3, 5):
            v = [Zchi(t, s, p, l) for l in LINES[p]]
            mu = sum(v) / len(v)
            out[("V%d" % p, s)] = sum((a - mu) ** 2 for a in v)
    return out
h = mp.mpf(10) ** -12
def grad_hess(t):
    c = pots(t)
    P = {(dx, dy): pots(t + dx * h + 1j * dy * h) for dx in (-1, 0, 1) for dy in (-1, 0, 1) if (dx, dy) != (0, 0)}
    P[(0, 0)] = c
    res = {}
    for k in c:
        fx = (P[(1, 0)][k] - P[(-1, 0)][k]) / (2 * h); fy = (P[(0, 1)][k] - P[(0, -1)][k]) / (2 * h)
        fxx = (P[(1, 0)][k] - 2 * c[k] + P[(-1, 0)][k]) / h ** 2; fyy = (P[(0, 1)][k] - 2 * c[k] + P[(0, -1)][k]) / h ** 2
        fxy = (P[(1, 1)][k] - P[(1, -1)][k] - P[(-1, 1)][k] + P[(-1, -1)][k]) / (4 * h ** 2)
        tr, det = fxx + fyy, fxx * fyy - fxy ** 2
        disc = mp.sqrt(max((fxx - fyy) ** 2 + 4 * fxy ** 2, 0))
        res[k] = (c[k], mp.sqrt(fx ** 2 + fy ** 2), ((tr - disc) / 2, (tr + disc) / 2))
    return res
rho = mp.mpc(0.5, mp.sqrt(3) / 2)
Hi, Hr = grad_hess(mp.mpc(0, 1)), grad_hess(rho)
keys = sorted(Hi)
scale = {k: max(abs(Hr[k][2][1]), mp.mpf(10) ** -40) for k in keys}
sad = all(Hi[k][2][0] < 0 < Hi[k][2][1] for k in keys)
mins = all(Hr[k][2][0] > 0 and abs(Hr[k][2][1] - Hr[k][2][0]) / scale[k] < mp.mpf(10) ** -10 for k in keys)
below_i = all(Hr[k][0] < Hi[k][0] for k in keys)
grid = [mp.mpc(x_, y_) for x_ in ("-0.4", "-0.25", "-0.1", "0.05", "0.2", "0.35") for y_ in ("1.1", "1.3", "1.6", "2.0", "2.5", "3.2")]
arc = [mp.expjpi(mp.mpf(a) / 180) for a in range(62, 90, 2)][:12]
xs0 = [mp.mpc(0, mp.mpf(1) + mp.mpf(k) / 5) for k in range(1, 13)]
xh = [mp.mpc(0.5, mp.mpf("0.9") + mp.mpf(k) / 5) for k in range(0, 12)]
pts72 = grid + arc + xs0 + xh
above, nonstat = True, True
for t in pts72:
    c = pots(t)
    Pp, Pm, Qp, Qm = pots(t + h), pots(t - h), pots(t + 1j * h), pots(t - 1j * h)
    for k in keys:
        above &= c[k] > Hr[k][0]
        g = mp.sqrt(((Pp[k] - Pm[k]) / (2 * h)) ** 2 + ((Qp[k] - Qm[k]) / (2 * h)) ** 2)
        nonstat &= g > mp.mpf(10) ** -20 * max(1, abs(c[k]))
mp.mp.dps = 170
rho = mp.mpc(0.5, mp.sqrt(3) / 2)
v2r = max(abs(sum((a - sum(v) / 3) ** 2 for a in v)) for v in ([Zchi(rho, s, 2, l) for l in LINES[2]] for s in (2, 3)))
mp.mp.dps = 60
rho = mp.mpc(0.5, mp.sqrt(3) / 2)
v35 = all(Hr[("V%d" % p, s)][0] > mp.mpf(10) ** -30 for p in (3, 5) for s in (2, 3))
show("E3 8 potentials: strict saddle at i; isotropic strict local minimum at rho; F(rho) < F(i); F(rho) below F at 72 own "
     "points; no stationary point among them; V_2(rho) < 1e-140; V_3(rho), V_5(rho) > 0:",
     (len(keys), bool(sad), bool(mins), bool(below_i), bool(above), bool(nonstat), bool(v2r < mp.mpf(10) ** -140), bool(v35)),
     len(keys) == 8 and sad and mins and below_i and above and nonstat and v2r < mp.mpf(10) ** -140 and v35)

# Z_1 over the fundamental domain (x and -x give the same), in double precision: a look, not a proof
def Z1_grid(X, Y, s):
    z4, z3, z6, z5 = np.pi ** 4 / 90, 1.2020569031595942, np.pi ** 6 / 945, 1.03692775514337
    a, b, g = (z4, z3, 1.0) if s == 2 else (z6, z5, 2.0)
    half = {2: np.sqrt(np.pi) / 2, 3: 3 * np.sqrt(np.pi) / 4}[s]
    out = a * Y ** s + np.sqrt(np.pi) * half / g * b * Y ** (1 - s)
    for N in range(1, 9):
        v = 2 * np.pi * N * Y; base = np.sqrt(np.pi / (2 * v)) * np.exp(-v); Kb = base * (1 + 1 / v) if s == 2 else base * (1 + 3 / v + 3 / v ** 2)
        out += 4 * np.pi ** s / g * np.sqrt(Y) * N ** (s - .5) * sum(d ** (1. - 2 * s) for d in range(1, N + 1) if N % d == 0) * Kb * np.cos(2 * np.pi * N * X)
    return out
xg = np.linspace(0, .5, 401); up = np.linspace(0, 3, 1201); Xg = np.repeat(xg[:, None], len(up), 1); Yg = np.sqrt(1 - Xg ** 2) + up[None, :]
glob = []
for s_ in (2, 3):
    V_ = Z1_grid(Xg, Yg, s_); k_ = np.unravel_index(int(np.argmin(V_)), V_.shape)
    glob.append(abs(V_[-1, 0] / float(Z1(rho, s_)) - 1) < 1e-12 and k_ == (400, 0) and bool((V_ >= V_[-1, 0]).all()))
show("E3 Z_1(., 2) and Z_1(., 3) on a grid of 401 x 1201 points of the fundamental domain: the least value is at rho", glob, all(glob))

# E4
mp.mp.dps = 90
G = {"S": (0, -1, 1, 0), "T": (1, 1, 0, 1), "ST": (0, -1, 1, 1), "TS^-1": (1, 1, -1, 0)}
t0 = mp.mpc("0.1234", "1.1789")
def L_of(p, l):
    return {(m, n) for m in range(p) for n in range(p) if (n == 0 if l == "inf" else (m + l * n) % p == 0)}
# the card's gamma^* now: chi(d m + b n, c m + a n); the one it replaces, chi(a m - b n, -c m + d n), for contrast
rnd = random.Random(268)
R6 = {}
while len(R6) < 6:
    M = (1, 0, 0, 1)
    for _ in range(rnd.randint(4, 8)):
        x = rnd.choice([(0, -1, 1, 0), (1, 1, 0, 1), (1, -1, 0, 1)])
        M = (M[0] * x[0] + M[1] * x[2], M[0] * x[1] + M[1] * x[3], M[2] * x[0] + M[3] * x[2], M[2] * x[1] + M[3] * x[3])
    if M[2] and max(map(abs, M)) > 2: R6[str(M)] = M
tol = mp.mpf(10) ** -75
def covariance(gs, new):
    cnt = good = 0
    for a, b, c, d in gs.values():
        gt = (a * t0 + b) / (c * t0 + d)
        for p in (2, 3, 5):
            for l in LINES[p]:
                Lset = L_of(p, l)
                f = (lambda m, n: ((d * m + b * n) % p, (c * m + a * n) % p)) if new else (lambda m, n: ((a * m - b * n) % p, (-c * m + d * n) % p))
                pull = {(m, n) for m in range(p) for n in range(p) if f(m, n) in Lset}
                l2 = next(x for x in LINES[p] if L_of(p, x) == pull)
                for s_ in (2, 3):
                    cnt += 1; good += abs(Zchi(gt, s_, p, l2) - Zchi(t0, s_, p, l)) / abs(Z1(t0, s_)) < tol
    return int(good), cnt
c4, c6, old = covariance(G, True), covariance(R6, True), covariance(G, False)
show("E4 Z_{gamma^* chi}(gamma tau) = Z_chi(tau) below 1e-75, the card's gamma^*: gamma in {S, T, ST, TS^-1}, and 6 random gamma (passing, configurations); the rule it replaces:", (c4, c6, old),
     c4 == (104, 104) and c6 == (156, 156) and old[0] < 104)
sys.exit(0 if not CONTROL else (1 if not ok else 0))
