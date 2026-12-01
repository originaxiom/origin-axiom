#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0153: an own recomputation from the claim card's definitions alone, sharing nothing
with the producer's code. Derivation only: no value is compared with a measured one. mpmath (60 to 170 digits) and sympy.
Z_1 by Chowla-Selberg after reduction to the fundamental domain, with K_{3/2}, K_{5/2} in closed form.
  E1 direct coset sums (1D Poisson in m within each residue class) against p^(1-s) Z_1(g_ell tau) - Z_1(tau); the cusp
     Laurent ratios; P^1(F_5) under L and L R;
  E2 -31/32, -31/1024; the spin-twisted ratio at tau = i and 1/4 + 3i/2 against the card's brackets;
  E3 the 8 potentials: Hessians at i and rho, V_2(rho), V_3(rho), V_5(rho), F(rho) against F(i) and 72 own points, gradients
     at those points;
  E4 Z_{gamma^* chi}(gamma tau) = Z_chi(tau) for gamma in {S, T, S T, T S^-1}.
    python3 relays/claims/banking/q0153_own.py               the decisive run
    python3 relays/claims/banking/q0153_own.py --control     the failing control: chi_ell = 1 (untwisted)
Exit 0 when the run computed (its findings are in the decisive lines); with --control, 1 when the card's outcome is lost."""
import sys
from fractions import Fraction
import mpmath as mp
import sympy as sp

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
    # the card's action on lattice vectors (its gamma^*): (m, n) -> (a m - b n, -c m + d n)
    act = lambda l: line_of((M[0][0] * lab[l][0] - M[0][1] * lab[l][1], -M[1][0] * lab[l][0] + M[1][1] * lab[l][1]), p)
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

# E4
mp.mp.dps = 90
G = {"S": (0, -1, 1, 0), "T": (1, 1, 0, 1), "ST": (0, -1, 1, 1), "TS^-1": (1, 1, -1, 0)}
t0 = mp.mpc("0.1234", "1.1789")
def L_of(p, l):
    return {(m, n) for m in range(p) for n in range(p) if (n == 0 if l == "inf" else (m + l * n) % p == 0)}
# two conventions: the card's written pullback chi(a m - b n, -c m + d n), and the one Z's sum gives under tau -> gamma tau,
# chi(d m + b n, c m + a n) (from m + n gamma tau = ((d m + b n) + (c m + a n) tau)/(c tau + d))
tol = mp.mpf(10) ** -75
res4 = {}
for conv in ("card", "sum"):
    cnt, good, first_bad = 0, 0, None
    for nm, (a, b, c, d) in G.items():
        gt = (a * t0 + b) / (c * t0 + d)
        for p in (2, 3, 5):
            for l in LINES[p]:
                Lset = L_of(p, l)
                f = (lambda m, n: ((a * m - b * n) % p, (-c * m + d * n) % p)) if conv == "card" else \
                    (lambda m, n: ((d * m + b * n) % p, (c * m + a * n) % p))
                pull = {(m, n) for m in range(p) for n in range(p) if f(m, n) in Lset}
                l2 = next(x for x in LINES[p] if L_of(p, x) == pull)
                for s_ in (2, 3):
                    dev = abs(Zchi(gt, s_, p, l2) - Zchi(t0, s_, p, l)) / abs(Z1(t0, s_))
                    cnt += 1
                    if dev < tol:
                        good += 1
                    elif first_bad is None:
                        first_bad = (nm, p, str(l), s_)
    res4[conv] = (good, cnt, first_bad)
show("E4 Z_{gamma^* chi}(gamma tau) = Z_chi(tau) below 1e-75, gamma in {S, T, ST, TS^-1} (passing/configurations, first "
     "failure): the card's written gamma^*; the pullback Z's sum gives:", res4,
     res4["sum"][0] == res4["sum"][1] == 104 and res4["card"][0] == 104)
sys.exit(0 if not CONTROL else (1 if not ok else 0))
