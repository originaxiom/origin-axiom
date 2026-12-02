#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0130 (refiling Q0020), frame C as the card writes it out, at single points, with main's
frame code written in beside this script (sm2_frame_kernel.py: B1940's frame_mp, whose inner loop is B1945's parts, in
extended precision). Standard library and mpmath.
The triplet S_mat(tau) is the card's (2), from theta_2, theta_3, theta_4 and eta: the frame's own q-series stops at q^30, which
limits the M images (Im g tau down to 0.38) to about 1e-22, short of the card's 1e-40 (a first run with it found S, M
covariance to 1e-31 and 1e-22 only; the two agree to 1e-57 at Im tau = 1.2). theta_2 carries the card's exp(i pi tau / 4):
mpmath's jtheta(2, 0, q) takes the principal q^(1/4), which differs once |Re tau| > 1 (the T and M images).

    python3 relays/claims/banking/code/sm2_Q0130_frame.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0130_frame.py --control  # the M covariance read with v g in place of v g^-1: it must fail, exit 1

The 15 invariants at (tau, v = (a, b), L): for each sector (up, down, lep) the coupling Y in reading S (the card's (1)-(5),
the frame's inner loop at one point with the end L), its singular values s_1 <= s_2 <= s_3 and ascending left frame U;
(s_1/s_3, s_2/s_3) per sector and the nine |V_ij|, V = U_up^H U_down.
  SM-C23: at the moduli (13/100 + 6i/5, L 266/100), (31/100 + 3i/2, L 252/100), (-1/5 + 2i, L 242/100) and the 20 points
  (the 12-point orbit of (4/15, 1/30) under v -> v M^-1, k(1, 2)/5 for k = 1..4, and (1/6, 0), (0, 1/6), (1/6, 1/6), (1/6, 1/2)),
  for g = T, S, M: invariants(g tau, v g^-1, L + ln|c tau + d|) = invariants(tau, v, L) within 1e-40, at 55 digits; and the
  plants (v unmoved; L unshifted; v g in place of v g^-1) break by more than 1e-3.
  SM-C24: the 288 pairs +-v of points of exact order 30, at x = 13/100, y = 30, 40, 50, L = 22493/10000 (30 + 2y digits).
  For the nine quantities (s_2/s_3, s_1/s_3 up and down and lep, |V_12|, |V_23|, |V_13|) the rates -(ln q(y_2) - ln q(y_1))/
  (pi (y_2 - y_1)) on 30-40 and 40-50; snapped to the nearest multiple of 1/60. A pair converges when both intervals snap to
  the same 9-tuple with every rate within 1e-3 of it on 40-50; aligned when min |V_kk| >= 9/10 at y = 50; hierarchical when
  the second-to-third rates are >= 1/10 and the first-to-third >= 1/5 in up and down.
"""
import sys
from fractions import Fraction as Fr
import mpmath as mp
import sm2_frame_kernel as K          # main's frame, written in beside this script

CONTROL = "--control" in sys.argv
H = K.H
def couplings(t, a, b, L):
    I, QI, QJ, QK, EPS, U, ED, BLOCKS = K.setup()
    y = mp.im(t)
    eta = mp.exp(I * mp.pi * t / 12) * mp.qp(mp.exp(2 * I * mp.pi * t)); t1p = 2 * mp.pi * eta ** 3
    th1 = lambda z: K.th_mp(1, z, t)
    qn = mp.exp(I * mp.pi * t); et = mp.exp(I * mp.pi * t / 12) * mp.qp(qn ** 2)   # the card's (2): theta form, not the q^30 series
    t2 = 2 * mp.exp(I * mp.pi * t / 4) * mp.jtheta(2, 0, qn) / (2 * mp.exp(mp.log(qn) / 4))   # the card's exp(i pi tau/4), not mpmath's principal q^(1/4)
    t3, t4 = mp.jtheta(3, 0, qn), mp.jtheta(4, 0, qn)
    c3 = [-t2 ** 2 * (t3 ** 4 + t4 ** 4) / (24 * et ** 3), t4 ** 2 * (t2 ** 4 + t3 ** 4) / (24 * et ** 3),
          I * t3 ** 2 * (t2 ** 4 - t4 ** 4) / (24 * et ** 3)]
    S = c3[0] * QI + c3[1] * QJ + c3[2] * QK
    out = {}
    for sec in ("up", "down", "lep"):
        ql, qr = K.SIXY[K.SECTORS[sec][0]], K.SIXY[K.SECTORS[sec][1]]
        x = (ql * a, 2 * ql * b); yy = (qr * a, 2 * qr * b)
        ap, am = x[0] + yy[0], x[0] - yy[0]; bp, bm = (x[1] + yy[1]) / 2, (x[1] - yy[1]) / 2
        e = mp.exp(-2 * I * mp.pi * K.f2m(x[0]))
        kap = {"1": -I * e, "i": mp.mpf(-1), "j": -e, "k": I}
        cs = {"1": (ap + H, bp + H), "i": (ap + H, bp), "j": (ap, bp + H), "k": (ap, bp)}
        ds = {"1": (am + H, bm + H), "i": (am + H, bm), "j": (am, bm + H), "k": (am, bm)}
        u = {}
        for s_ in K.UNITS:
            if K.is_zero(cs[s_]) or K.is_zero(ds[s_]): u[s_] = 0; continue
            R = kap[s_] * K.thc_mp(K.f2m(cs[s_][0]), K.f2m(cs[s_][1]), 0, t) * K.thc_mp(K.f2m(ds[s_][0]), K.f2m(ds[s_][1]), 0, t) / t1p
            al, be = cs[s_][0] - H, cs[s_][1] - H; z = K.f2m(al) * t + K.f2m(be)
            a0 = 2 * I * mp.pi * K.f2m(al) + mp.diff(th1, z) / th1(z)
            c = K.F_u(cs[s_][0] - H, cs[s_][1] - H, t, y) + mp.pi * mp.log(y) - 2 * mp.pi * (mp.euler + mp.log(mp.pi))
            c = c - mp.pi * abs(a0) ** 2 * mp.exp(-2 * L)
            arg = 2 * mp.pi * L + c
            u[s_] = mp.sqrt(arg) * R if arg > 0 else 0
        Mw = sum((u[s_] * ED[s_] for s_ in K.UNITS), mp.zeros(2, 2))
        out[sec] = mp.matrix([[sum(((Ca.T * EPS * S * Cb)[m, n] * Mw[m, n] for m in range(2) for n in range(2)), mp.mpc(0))
                               for Cb in BLOCKS] for Ca in BLOCKS])
    return out
def invariants(t, a, b, L):
    Y = couplings(t, a % 1, b % 1, L); res = []; Us = {}
    for sec in ("up", "down", "lep"):
        Uu, Sv, Vv = mp.svd_c(Y[sec])
        order = sorted(range(3), key=lambda i: Sv[i])
        sv = [Sv[i] for i in order]
        res += [sv[0] / sv[2], sv[1] / sv[2]]
        Us[sec] = mp.matrix([[Uu[r, order[c]] for c in range(3)] for r in range(3)])
    V = Us["up"].H * Us["down"]
    res += [abs(V[i, j]) for i in range(3) for j in range(3)]
    return res
ok = {}
# ---------------------------------------------------------------- SM-C23
mp.mp.dps = 55
moduli = [(mp.mpc(mp.mpf(13) / 100, mp.mpf(6) / 5), mp.mpf(266) / 100), (mp.mpc(mp.mpf(31) / 100, mp.mpf(3) / 2), mp.mpf(252) / 100),
          (mp.mpc(-mp.mpf(1) / 5, 2), mp.mpf(242) / 100)]
G = {"T": (1, 1, 0, 1), "S": (0, -1, 1, 0), "M": (2, 1, 1, 1)}
def act_v(v, g, inverse=True):
    p, q, r, s = g; a, b = v
    return ((a * s - b * r) % 1, (-a * q + b * p) % 1) if inverse else ((a * p + b * r) % 1, (a * q + b * s) % 1)
orb = [(Fr(4, 15), Fr(1, 30))]
while True:
    w = act_v(orb[-1], G["M"])
    if w == orb[0]: break
    orb.append(w)
pts = orb + [(Fr(k, 5), Fr(2 * k, 5) % 1) for k in range(1, 5)] + [(Fr(1, 6), Fr(0)), (Fr(0), Fr(1, 6)), (Fr(1, 6), Fr(1, 6)), (Fr(1, 6), Fr(1, 2))]
worst = mp.mpf(0); plants = {"unmoved": mp.inf, "unshifted": mp.inf, "wrong": mp.inf}; cases = 0
for t, L in moduli:
    for v in pts:
        base = invariants(t, v[0], v[1], L)
        for gname, (p, q, r, s) in G.items():
            gt = (p * t + q) / (r * t + s); Lg = L + mp.log(abs(r * t + s))
            v2 = act_v(v, (p, q, r, s), inverse=not CONTROL)
            d = max(abs(x - y) for x, y in zip(base, invariants(gt, v2[0], v2[1], Lg))); worst = max(worst, d); cases += 1
            if gname == "M" and v == pts[0]:
                plants["unmoved"] = min(plants["unmoved"], max(abs(x - y) for x, y in zip(base, invariants(gt, v[0], v[1], Lg))))
                plants["unshifted"] = min(plants["unshifted"], max(abs(x - y) for x, y in zip(base, invariants(gt, v2[0], v2[1], L))))
                vw = act_v(v, (p, q, r, s), inverse=False)
                plants["wrong"] = min(plants["wrong"], max(abs(x - y) for x, y in zip(base, invariants(gt, vw[0], vw[1], Lg))))
ok["SM-C23"] = len(orb) == 12 and cases == 180 and worst < mp.mpf(10) ** -40 and all(v > mp.mpf(10) ** -3 for v in plants.values())
print("SM-C23: %d points (orbit %d), %d cases, worst deviation %s, covariance within 1e-40: %s; plants break by more than 1e-3: %s"
      % (len(pts), len(orb), cases, mp.nstr(worst, 5), worst < mp.mpf(10) ** -40, {k: bool(v > mp.mpf(10) ** -3) for k, v in plants.items()}))
# ---------------------------------------------------------------- SM-C24
pairs = []
seen = set()
for i in range(30):
    for j in range(30):
        from math import gcd
        if gcd(gcd(i, j), 30) != 1: continue
        v = (Fr(i, 30), Fr(j, 30)); mv = ((-v[0]) % 1, (-v[1]) % 1)
        if mv in seen: continue
        seen.add(v); pairs.append(v)
x0 = mp.mpf(13) / 100; L24 = mp.mpf(22493) / 10000
def nine(inv): return [inv[3], inv[2], inv[5], inv[4], inv[1], inv[0], inv[7], inv[11], inv[8]]   # u23, u13 ... see below
# invariants order: up (s1/s3, s2/s3), down (..), lep (..), |V_00| .. |V_22|; the nine quantities, in the card's order:
# (u23, u13, d23, d13, e23, e13, |V_12|, |V_23|, |V_13|) = (s2/s3 up, s1/s3 up, s2/s3 down, s1/s3 down, s2/s3 lep, s1/s3 lep, V01, V12, V02)
def nine(inv): return [inv[1], inv[0], inv[3], inv[2], inv[5], inv[4], inv[7], inv[11], inv[8]]
stats = {}
for v in pairs:
    vals = {}
    for yv in (30, 40, 50):
        mp.mp.dps = 30 + 2 * yv
        inv = invariants(mp.mpc(x0, yv), v[0], v[1], L24)
        vals[yv] = (nine(inv), min(inv[6], inv[10], inv[14]))
    r1 = [-(mp.log(b) - mp.log(a)) / (mp.pi * 10) for a, b in zip(vals[30][0], vals[40][0])]
    r2 = [-(mp.log(b) - mp.log(a)) / (mp.pi * 10) for a, b in zip(vals[40][0], vals[50][0])]
    s1 = tuple(Fr(int(mp.nint(r * 60)), 60) for r in r1); s2 = tuple(Fr(int(mp.nint(r * 60)), 60) for r in r2)
    conv = s1 == s2 and max(abs(r - mp.mpf(g.numerator) / g.denominator) for r, g in zip(r2, s2)) < mp.mpf(10) ** -3
    stats[v] = dict(conv=conv, tup=s2, aligned=vals[50][1] >= mp.mpf(9) / 10,
                    hier=all(t_ >= Fr(1, 10) for t_ in (s2[0], s2[2])) and all(t_ >= Fr(1, 5) for t_ in (s2[1], s2[3])))
five = [v for v in pairs if v[0].denominator % 5 == 0]
other = [v for v in pairs if v[0].denominator % 5 != 0]
act = [v for v in pairs if (((6 * v[0]) % 1, (6 * v[1]) % 1) in {(Fr(k, 5), Fr(2 * k, 5) % 1) for k in range(1, 5)})]
def classes(vs):
    c = {}
    for v in vs: c.setdefault(stats[v]["tup"], []).append(v)
    return c
cf, ca = classes(five), classes(act)
size_f = sorted((len(x) for x in cf.values()), reverse=True); size_a = sorted((len(x) for x in ca.values()), reverse=True)
same_classes = set(cf) == set(ca) and all(len(cf[k]) == 5 * len(ca[k]) for k in ca)
ok["SM-C24"] = (len(pairs) == 288 and len(five) == 240 and len(other) == 48 and len(act) == 48
                and all(stats[v]["conv"] and stats[v]["aligned"] and stats[v]["hier"] for v in five)
                and size_a == [6, 6, 6, 6, 4, 4, 3, 3, 3, 3, 2, 2] and same_classes and not any(stats[v]["conv"] for v in other))
print("SM-C24: %d pairs, %d with 5 | den(a), %d act-line; all 240 converged %s, aligned %s, hierarchical %s; class sizes 5-part %s, act-line %s,"
      " same classes x5 %s; non-5-part pairs converging: %d"
      % (len(pairs), len(five), len(act), all(stats[v]["conv"] for v in five), all(stats[v]["aligned"] for v in five),
         all(stats[v]["hier"] for v in five), size_f, size_a, same_classes, sum(1 for v in other if stats[v]["conv"])))
print("DECISIVE: SM-C23, frame C's 15 invariants are covariant under T, S and M at the 180 named cases within 1e-40, and the unmoved-point,"
      " unshifted-end and wrong-action plants break: %s" % ok["SM-C23"])
print("DECISIVE: SM-C24, all 240 order-30 pairs with 5 | den(a) are aligned, hierarchical and converged on the 1/60 grid, in the act line's"
      " 12 classes at 5 times their sizes [6,6,6,6,4,4,3,3,3,3,2,2], and none of the 48 others converges: %s" % ok["SM-C24"])
good = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("ACCEPT: both cards' claims reproduce" if good else "the checks do not reproduce: %s" % [k for k, v in ok.items() if not v]))
sys.exit(0 if good else 1)
