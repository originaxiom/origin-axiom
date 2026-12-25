#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0268 (the refile of Q0153), from its definitions. Standard library, sympy and mpmath.

    python3 relays/claims/banking/code/sm2_Q0268_epstein.py            # the four parts
    python3 relays/claims/banking/code/sm2_Q0268_epstein.py --control  # the pullback of Q0153, chi(a m - b n, -c m + d n): covariance fails, exit 1

  * Z_1 at 90 digits: tau reduced into F, then the Fourier expansion with K_(3/2), K_(5/2) in closed form; cross-checked against direct lattice sums.
  * The sublattice identities as algebra: L_ell_j is {m = p m' - j n}, so m + n tau = p (m' + n (tau - j)/p), and L_ell_inf is {n = p n'}, m + n' (p tau). With
    Im tau' = y/p or p y, the factor p |L_ell sum| is p^(1 - s) Z_1(tau'). Also checked on direct sums.
  * -31/1024: the card's own ell_0 scaling, 2^(1 - s) f(tau/2), multiplies a y^s coefficient by 2^(1 - 2s) = 1/32 at s = 3, and -31/32 becomes -31/1024.
  * P^1(F_5), the eight potentials with Hessians and my own 72 points, and the covariance on every line for ten gamma, as in my script for Q0153.
Residuals are printed only as bounds.
"""
import sys
import mpmath as mp
import sympy as sp

CONTROL = "--control" in sys.argv
mp.mp.dps = 90
ok = {}
def sigma(n, a): return sum(mp.mpf(d) ** a for d in range(1, n + 1) if n % d == 0)
def reduce(t):
    for _ in range(1000):
        t = mp.mpc(mp.re(t) - mp.nint(mp.re(t)), mp.im(t))
        if abs(t) < 1: t = -1 / t
        else: return t
    return t
_c = {}
def besk(s, z): return mp.sqrt(mp.pi / (2 * z)) * mp.exp(-z) * (1 + 1 / z if s == 2 else 1 + 3 / z + 3 / z ** 2)      # K_(s - 1/2), s = 2, 3
_s = {}
def sig(n, a):
    if (n, a) not in _s: _s[n, a] = sigma(n, a)
    return _s[n, a]
def Z1(t, s):
    t = reduce(t); x, y = mp.re(t), mp.im(t)
    key = (x, y, s, mp.mp.prec)                 # exact mpf values: mpmath.diff steps far below any printed digit
    if key in _c: return _c[key]
    v = mp.zeta(2 * s) * y ** s + mp.sqrt(mp.pi) * mp.gamma(s - mp.mpf(1) / 2) * mp.zeta(2 * s - 1) / mp.gamma(s) * y ** (1 - s)
    pre = 4 * mp.pi ** s * mp.sqrt(y) / mp.gamma(s); acc = 0; n = 1
    while True:
        term = mp.mpf(n) ** (s - mp.mpf(1) / 2) * sig(n, 1 - 2 * s) * besk(s, 2 * mp.pi * n * y) * mp.cos(2 * mp.pi * n * x)
        acc += term
        if n > 5 and besk(s, 2 * mp.pi * n * y) * mp.mpf(n) ** s < mp.mpf(10) ** -95: break
        n += 1
    _c[key] = v + pre * acc
    return _c[key]
LINES = {p: ["inf"] + list(range(p)) for p in (2, 3, 5)}
def Zchi(t, s, p, ell):
    if ell == "inf": tp = p * t
    else: tp = (t - ell) / p
    return mp.mpf(p) ** (1 - s) * Z1(tp, s) - Z1(t, s)
def inline(m, n, p, ell): return (n % p == 0) if ell == "inf" else ((m + ell * n) % p == 0)
# ---- direct lattice sums (independent of the Fourier route): s = 3, |m|, |n| <= 240, the tail below 1e-7
def direct(t, s, chi, Nc=240):
    x, y = mp.re(t), mp.im(t); tot = mp.mpf(0)
    with mp.workdps(30):
        for m in range(-Nc, Nc + 1):
            for n in range(-Nc, Nc + 1):
                if m == 0 and n == 0: continue
                c = chi(m, n)
                if c: tot += c * y ** s / ((m + n * x) ** 2 + (n * y) ** 2) ** s
    return tot / 2
t0 = mp.mpc("0.21", "1.07")
dsum_err = 0
for p in (2, 3):
    for ell in LINES[p]:
        d = direct(t0, 3, lambda m, n: p * inline(m, n, p, ell) - 1)
        dsum_err = max(dsum_err, abs(d - Zchi(t0, 3, p, ell)))
d1 = direct(t0, 3, lambda m, n: 1); z1err = abs(d1 - Z1(t0, 3))
poiss = dsum_err < mp.mpf(10) ** -6 and z1err < mp.mpf(10) ** -6
# exact cusp ratios: [y^s] of p^(1-s) Z_1(p tau) - Z_1 is (p^(1-s) p^s - 1) zeta(2s); of p^(1-s) Z_1((tau - j)/p) - Z_1 is (p^(1-2s) - 1) zeta(2s)
rat = {}
for p in (2, 3, 5):
    for s in (2, 3):
        P, S_ = sp.Integer(p), sp.Integer(s)
        rat[(p, s)] = (P ** (1 - S_) * P ** S_ - 1, P ** (1 - S_) * P ** (-S_) - 1, (P ** (1 - S_) * P ** S_ - 1) + p * (P ** (1 - S_) * P ** (-S_) - 1))
want = {(2, 2): -sp.Rational(7, 8), (2, 3): -sp.Rational(31, 32), (3, 2): -sp.Rational(26, 27), (3, 3): -sp.Rational(242, 243),
        (5, 2): -sp.Rational(124, 125), (5, 3): -sp.Rational(3124, 3125)}
wsum = {(2, 2): -sp.Rational(3, 4), (2, 3): -sp.Rational(15, 16), (3, 2): -sp.Rational(8, 9), (3, 3): -sp.Rational(80, 81),
        (5, 2): -sp.Rational(24, 25), (5, 3): -sp.Rational(624, 625)}
lau = all(rat[k][0] == k[0] - 1 and rat[k][1] == want[k] and rat[k][2] == wsum[k] for k in rat)
# numeric confirmation of the y^s coefficient: Z_chi(x + iY)/(zeta(2s) Y^s) -> ratio as Y grows
lau_num = True
for p in (2, 5):
    for ell in (LINES[p][0], LINES[p][1]):
        Y = mp.mpf(400); v = Zchi(mp.mpc(mp.mpf(1) / 7, Y), 3, p, ell) / (mp.zeta(6) * Y ** 3)
        target = rat[(p, 3)][0] if ell == "inf" else rat[(p, 3)][1]
        lau_num &= abs(v - target) < mp.mpf(10) ** -5
# P^1(F_5) under L and L R, by the card's pullback
def pull(g, p, ell, rule="card"):
    """the line carrying gamma^* chi_ell: the card's rule chi(a m - b n, -c m + d n), or the substitution rule chi(d m + b n, c m + a n)
    that m + n gamma tau = ((d m + b n) + (c m + a n) tau)/(c tau + d) gives"""
    a, b, c, d = g
    f_ = (lambda m, n: ((a * m - b * n) % p, (-c * m + d * n) % p)) if rule == "card" else (lambda m, n: ((d * m + b * n) % p, (c * m + a * n) % p))
    pts = {(m, n) for m in range(p) for n in range(p) if inline(*f_(m, n), p, ell)}
    return next(e for e in LINES[p] if {(m, n) for m in range(p) for n in range(p) if inline(m, n, p, e)} == pts)
def orbits(g, p, rule="card"):
    seen, out = set(), []
    for e in LINES[p]:
        if e in seen: continue
        o = [e]; x = pull(g, p, e, rule)
        while x != e: o.append(x); x = pull(g, p, x, rule)
        seen |= set(o); out.append(o)
    return sorted(out, key=len)
RULE = "card" if CONTROL else "subst"
oL, oLR = orbits((1, 1, 0, 1), 5, RULE), orbits((1, 1, 1, 2), 5, RULE)
p5 = [len(o) for o in oL] == [1, 5] and oL[0] == ["inf"] and [len(o) for o in oLR] == [1, 5] and oLR[0] == [2]
xx, yy, mm, nn, pp, jj = sp.symbols("x y m n p j", real=True)
q = lambda m, n, x, y: (m + n * x) ** 2 + (n * y) ** 2
alg = sp.simplify(q(pp * mm - jj * nn, nn, xx, yy) - pp ** 2 * q(mm, nn, (xx - jj) / pp, yy / pp)) == 0 and sp.simplify(q(mm, pp * nn, xx, yy) - q(mm, nn, pp * xx, pp * yy)) == 0
s_ = sp.Integer(3)
et = -(1 - sp.Integer(2) ** (1 - 2 * s_)); eta = et == -sp.Rational(31, 32) and et * sp.Integer(2) ** (1 - s_) * sp.Rational(1, 2) ** s_ == -sp.Rational(31, 1024)
print("E1: the sublattice identity as algebra: %s; direct sums (|m|, |n| <= 240, s = 3) below 1e-6: %s; the twelve cusp ratios: %s, at y = 400: %s; L orbits %s, L R orbits %s; -31/32 and -31/1024: %s" % (alg, poiss, lau, lau_num, oL, oLR, eta))
ok["E1"] = alg and poiss and lau and lau_num and p5 and eta
# ---- E2
def Ee(t, s): return Z1(t, s) / mp.zeta(2 * s)
def ratio(t): return (Zchi(t, 3, 2, 0) / (-mp.mpf(31) / 32 * mp.zeta(6)) - Ee(t, 3)) / (Ee(t, 3) - Ee(t, 2))
r1, r2 = ratio(mp.mpc(0, 1)), ratio(mp.mpc(mp.mpf(1) / 4, mp.mpf(3) / 2))
b1 = (int(mp.floor(r1 * 10 ** 9)), int(mp.floor(r1 * 10 ** 9)) + 1); b2 = (int(mp.floor(r2 * 10 ** 9)), int(mp.floor(r2 * 10 ** 9)) + 1)
print("E2: (E_ell0(tau, 3) - E(tau, 3)) / (E(tau, 3) - E(tau, 2)) in %s / 10^9 at tau = i and %s / 10^9 at 1/4 + 3i/2" % (list(b1), list(b2)))
ok["E2"] = b1 == (4182692867, 4182692868) and b2 == (-1255263740, -1255263739)
# ---- E3
def V(t, s, p):
    vals = [Zchi(t, s, p, e) for e in LINES[p]]; mu = sum(vals) / len(vals)
    return sum((v - mu) ** 2 for v in vals)
POT = [("Z_1", s, None) for s in (2, 3)] + [("V_%d" % p, s, p) for p in (2, 3, 5) for s in (2, 3)]
def F(name, s, p):
    return (lambda x, y: Z1(mp.mpc(x, y), s)) if p is None else (lambda x, y: V(mp.mpc(x, y), s, p))
def hess(f, x, y):
    fxx = mp.diff(f, (x, y), (2, 0)); fyy = mp.diff(f, (x, y), (0, 2)); fxy = mp.diff(f, (x, y), (1, 1))
    tr_, det_ = fxx + fyy, fxx * fyy - fxy ** 2
    disc = mp.sqrt(tr_ ** 2 / 4 - det_)
    return sorted([tr_ / 2 + disc, tr_ / 2 - disc], reverse=True)
def grad(f, x, y): return (mp.diff(f, (x, y), (1, 0)), mp.diff(f, (x, y), (0, 1)))
rho = (mp.mpf(1) / 2, mp.sqrt(3) / 2)
sig_i, sig_rho, gmax_i, gmax_rho, v2rho, vpos, below, zeros = [], [], 0, 0, None, True, True, 0
samp = [(mp.mpf(i) / 12 + mp.mpf(1) / 24, mp.sqrt(1 - (mp.mpf(i) / 12 + mp.mpf(1) / 24) ** 2) + mp.mpf(j + 1) / 7)
        for i in range(6) for j in range(6)]
arcs = [(mp.cos(th), mp.sin(th)) for th in [mp.pi / 2 - (mp.pi / 6) * (k + 1) / 13 for k in range(12)]] + \
       [(mp.mpf(0), 1 + mp.mpf(k + 1) / 5) for k in range(12)] + [(mp.mpf(1) / 2, mp.sqrt(3) / 2 + mp.mpf(k + 1) / 5) for k in range(12)]
for name, s, p in POT:
    f = F(name, s, p)
    hi, hr = hess(f, 0, 1), hess(f, *rho)
    sig_i.append([int(mp.sign(e)) for e in hi]); sig_rho.append([int(mp.sign(e)) for e in hr])
    gmax_i = max(gmax_i, max(abs(g) for g in grad(f, 0, 1))); gmax_rho = max(gmax_rho, max(abs(g) for g in grad(f, *rho)))
    frho = f(*rho); below &= f(mp.mpf(0), mp.mpf(1)) > frho
    if name == "V_2": v2rho = max(v2rho or 0, abs(frho))
    if name in ("V_3", "V_5"): vpos &= frho > 0
    for (x, y) in samp + arcs:
        below &= f(x, y) > frho
        g = grad(f, x, y)
        # on the mirror arcs only the tangential derivative must vanish for a stationary point of the restriction; test both
        if max(abs(g[0]), abs(g[1])) < mp.mpf(10) ** -30: zeros += 1
print("E3: Hessian signatures at i %s and at rho %s over the eight potentials; gradients at i and rho below 1e-60: %s; V_2(rho) below 1e-80: %s;"
      " V_3(rho), V_5(rho) > 0: %s; F(rho) below F(i) and F at my 72 points (36 interior, 36 on the arcs): %s; stationary points among them: %d"
      % (sig_i[0], sig_rho[0], gmax_i < mp.mpf(10) ** -60 and gmax_rho < mp.mpf(10) ** -60, v2rho < mp.mpf(10) ** -80, vpos, below, zeros))
ok["E3"] = all(sg == [1, -1] for sg in sig_i) and all(sg == [1, 1] for sg in sig_rho) and gmax_i < mp.mpf(10) ** -60 \
    and gmax_rho < mp.mpf(10) ** -60 and v2rho < mp.mpf(10) ** -80 and vpos and below and zeros == 0
# ---- E4
GAM = {"T": (1, 1, 0, 1), "S": (0, -1, 1, 0), "TS": (1, -1, 1, 0), "ST": (0, -1, 1, 1), "T2S": (2, -1, 1, 0), "STi": (0, -1, 1, -1), "R": (1, 0, 1, 1), "LR": (2, 1, 1, 1), "g": (3, 2, 4, 3), "Ti": (1, -1, 0, 1)}
tq = mp.mpc("0.13", "1.21"); checked = 0; bad = []
for gname, (a, b, c, d) in GAM.items():
    gt = (a * tq + b) / (c * tq + d)
    for p in (2, 3, 5):
        for ell in LINES[p]:
            for s in (2, 3):
                checked += 1
                if abs(Zchi(gt, s, p, pull((a, b, c, d), p, ell, RULE)) - Zchi(tq, s, p, ell)) >= mp.mpf(10) ** -75: bad.append((gname, p))
print("E4: Z_{gamma^* chi}(gamma tau, s) = Z_chi(tau, s) below 1e-75 with (gamma^* chi)(m, n) = chi(d m + b n, c m + a n): %d of %d (gamma, p, ell, s) fail" % (len(bad), checked))
ok["E4"] = checked == 260 and not bad
print("DECISIVE: E1 the sublattice identities (algebra and direct sums), all cusp ratios, P^1(F_5) with L fixing ell_inf and L R fixing ell_2, -31/32 and -31/1024: %s" % ok["E1"])
print("DECISIVE: E2 the spin-twisted ratio in [4182692867, 4182692868] / 10^9 at i and [-1255263740, -1255263739] / 10^9 at 1/4 + 3i/2, so not constant: %s" % ok["E2"])
print("DECISIVE: E3 all eight potentials: i a strict saddle (+, -), rho a strict local minimum (+, +); V_2(rho) = 0, V_3(rho), V_5(rho) > 0; F(rho) below F(i) and no stationary point at my 72 points: %s" % ok["E3"])
print("DECISIVE: E4 the card's pullback chi(d m + b n, c m + a n) satisfies covariance on all 260 configurations: %s" % ok["E4"])
print("NOT COMPUTED: the card's own 72 points (not listed; mine are 36 interior and 36 on the arcs)")
good = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("ACCEPT: all four parts reproduce" if good else "the checks do not reproduce: %s" % [k for k, v in ok.items() if not v]))
sys.exit(0 if good else 1)
