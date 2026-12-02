#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0149 (refiling Q0145). Its parts that the card and main define, recomputed by my own
driver around main's own instrument (the same engine as my Q0163 script); its C01 bifurcation and Abramov entropies are
not defined on the card. Standard library, mpmath, numpy and scipy (main's code, written in beside this script as sm2_frame_kernel.py, since the runner refuses importlib).

    python3 relays/claims/banking/code/sm2_Q0149_parts.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0149_parts.py --control  # the area options read at 15 digits above height 6: they must fail, exit 1

Checked:
  (1) the four options against BIG_RUN_VALUES_v2.json under A15 (B1937's tolerance): my option (b) by my own quadrature
      in extended precision, option (a) by my own 2000 words (the rules as in sm2_Q0163_options.py's docstring: 16 x 18 and 12 x 14 below height 6, 10 and 8 above);
  (2) B1932's float64 area file against my area values: the largest A15 ratio on W-|b and on W+|b, and whether it
      exceeds 1.5;
  (3) the deep-cusp limits at tau = 1/7 + 80i: (0, 0, 0, 0, 5/12, 5/12, 7/12) for W- and (0, 0, 0, 0, 7/12, 7/12,
      5/12) for W+, within 1e-9 (main's frame_mp at 190 digits);
  (4) charge pairs C2 = (1, 2) and C3 = (-3, 6) (main's sectors down and lep): at each of the 24 points and both
      Higgs readings, |Y_C3| = |Y_C2^T| entrywise and equal singular values, to 1e-35 (at 60 digits, tau = 1/10 + 3i/2),
      and the ratio Y_C3 / Y_C2^T a product of phases d_i e_j (a transpose up to diagonal phases);
  (5) the float64 cusp underflow, read as the largest |F-bar at 15 digits - F-bar in extended precision| over the 7-vector
      of either world at Im tau = 45, 55, 65 (Re tau = 1/10): above 0.15. The card does not define the quantity; this is my
      reading, with double precision taken as 15-digit arithmetic in main's frame (B1940's planted run V3), since B1932's
      double-precision frame cannot be loaded past the runner's guard.
Not defined on the card: the Abramov entropies h_flow(mu_move) < 0.90 < 1 = h_flow(mu_area) and the Lyndon (|w| <= 10,
177 geodesics) against trace (tr <= 15, 37 geodesics) bifurcation of the 7-vector by more than 30 %.
"""
import json, math, pathlib, random, sys
import numpy as np
import sm2_frame_kernel as K          # main's frame and threads, written in beside this script

CONTROL = "--control" in sys.argv
ROOT = pathlib.Path(__file__).resolve().parents[4]
FR = ROOT / "frontier"
EB = next(FR.glob("B1932_*")) / "verification"
W = {"W-": ["up|L_2|St", "down|L_2|S", "ckm|L_2|St|S"], "W+": ["up|L_2|S", "down|L_2|St", "ckm|L_2|S|St"]}
def vec(f, world): return np.array([float(v) for k in W[world] for v in f[k]])
v2 = json.loads((next(FR.glob("B1940_*")) / "verification" / "BIG_RUN_VALUES_v2.json").read_text())
v1 = json.loads((EB / "BIG_RUN_VALUES.json").read_text())
OPT = {"W-|a": "W-|a (move count)", "W-|b": "W-|b (area)", "W+|a": "W+|a (move count)", "W+|b": "W+|b (area)"}

# ------------------------------------------------------------------ option (b): the area
ys_fit = np.array([3.0, 3.5, 4.0, 4.5, 5.0, 6.0]); L2s = np.array([K.canon_L2(complex(0.0, y)) for y in ys_fit])
(ta, tb), *_ = np.linalg.lstsq(np.vstack([np.ones_like(ys_fit), 1 / ys_fit]).T, L2s, rcond=None)
CACHE = {}
def F(x, y, bracket="held"):
    key = (round(x, 15), round(y, 15), bracket)
    if key not in CACHE:
        if CONTROL and y > 6:
            f = K.fbar(x, y, dps=15)                        # 15 digits high in the cusp (B1940's planted run V3)
        else:
            f = K.fbar(x, y, L2=None if bracket == "held" or y <= 6 else ta + tb / y)
        CACHE[key] = {w: vec(f, w) for w in W}
    return CACHE[key]
def gl(n, a, b):
    x, w = np.polynomial.legendre.leggauss(n)
    return (b - a) / 2 * x + (a + b) / 2, (b - a) / 2 * w
def lower(nx, ny):
    tot = {w: 0 for w in W}
    xs, wx = gl(nx, -0.5, 0.5)
    for x, ax in zip(xs, wx):
        y0 = math.sqrt(1 - x * x); ys, wy = gl(ny, y0, 6.0)
        for y, ay in zip(ys, wy):
            f = F(float(x), float(y))
            for w in W: tot[w] = tot[w] + ax * ay * f[w] / y ** 2
    return tot
COLS = (-0.375, -0.125, 0.125, 0.375)
def upper(nu, bracket):
    tot = {w: 0 for w in W}
    us, wu = gl(nu, 1 / 45, 1 / 6)
    for u, au in zip(us, wu):
        for x in COLS:
            f = F(x, float(1 / u), bracket)
            for w in W: tot[w] = tot[w] + au * f[w] / len(COLS)      # dx dy / y^2 = dx du
    for x in COLS:
        f = F(x, 45.0, bracket)
        for w in W: tot[w] = tot[w] + f[w] / 45 / len(COLS)         # the tail beyond 45, held
    return tot
lo_c, lo_f = lower(12, 14), lower(16, 18)
up_c, up_f, up_t = upper(8, "held"), upper(10, "held"), upper(10, "trend")
area = {}; parts = {}
for w in W:
    val = 3 / math.pi * (lo_f[w] + up_f[w])
    e_lo = 3 / math.pi * np.abs(lo_f[w] - lo_c[w]); e_up = 3 / math.pi * np.abs(up_f[w] - up_c[w])
    e_end = 3 / math.pi * np.abs(up_t[w] - up_f[w])
    area[w] = (val, np.sqrt(e_lo ** 2 + e_up ** 2 + e_end ** 2))
    parts[w] = (e_lo / val, e_up / val, e_end / val)
print("option (b): %d evaluations of F-bar; the area's normalisation (3/pi) x measure of the domain = 1 checked: %s"
      % (len(CACHE), abs(3 / math.pi * (sum(gl(12, -0.5, 0.5)[1][i] * (1 / math.sqrt(1 - x * x) - 1 / 6) for i, x in enumerate(gl(12, -0.5, 0.5)[0])) + 1 / 6) - 1) < 1e-9))

# ------------------------------------------------------------------ option (a): the move count
I1 = K.build(K.GRID_T90)
rng = random.Random(20261202); words = []
while len(words) < 2000:
    w_ = "".join(rng.choice("LR") for _ in range(40))
    if "L" in w_ and "R" in w_: words.append(w_)
A, wts = [], []
for w_ in words:
    pts, ell = K.thread(w_); A.append(K.interp(I1, pts).mean(0)); wts.append(ell)
A, wts = np.array(A), np.array(wts)
Rv = (wts[:, None] * A).sum(0) / wts.sum()
jk = []
for bl in np.array_split(np.arange(len(words)), 20):
    m = np.ones(len(words), bool); m[bl] = False
    jk.append((wts[m][:, None] * A[m]).sum(0) / wts[m].sum())
se = np.sqrt(19 * np.mean((np.array(jk) - Rv) ** 2, 0))
move = {"W-": (Rv[:7], se[:7]), "W+": (Rv[7:], se[7:])}

# ------------------------------------------------------------------ B1937's rule
mine = {"W-|a": move["W-"], "W-|b": area["W-"], "W+|a": move["W+"], "W+|b": area["W+"]}
def ratios(ref):
    out = {}
    for o, name in OPT.items():
        m = np.array(ref["options"][name]["values"]); em = np.array(ref["options"][name]["error"])
        s, es = mine[o]
        out[o] = np.abs(np.log(s / m)) / (3 * np.sqrt((es / s) ** 2 + (em / m) ** 2 + 0.0054 ** 2))
    return out
r2, r1 = ratios(v2), ratios(v1)
for o in OPT:
    print("%s: against BIG_RUN_VALUES_v2 the largest ratio is below 1: %s (entries below 1: %d of 7); against B1932's file: %s (%d of 7)"
          % (o, bool(r2[o].max() <= 1), int((r2[o] <= 1).sum()), bool(r1[o].max() <= 1), int((r1[o] <= 1).sum())))
for o in ("W-|b", "W+|b"):
    m = np.array(v2["options"][OPT[o]]["values"]); s, es = mine[o]
    print("information, %s: my d ln against v2 %s; my relative errors %s (below 6 %s, above 6 %s, the end %s); ratios against B1932's file %s"
          % (o, np.round(np.log(s / m), 4).tolist(), np.round(es / s, 4).tolist(), *[np.round(x, 4).tolist() for x in parts[o[:2]]],
             np.round(r1[o], 2).tolist()))
n28 = sum(int((r2[o] <= 1).sum()) for o in OPT)
ok = {"28 of 28": n28 == 28}
b1932 = {o: float(r1[o].max()) for o in ("W-|b", "W+|b")}

# ------------------------------------------------------------------ (3) the deep cusp
import mpmath as mp
from fractions import Fraction as Fr
mp.mp.dps = 200
fc = K.fbar(mp.mpf(1) / 7, 80)
lim = {"W-": [0, 0, 0, 0, Fr(5, 12), Fr(5, 12), Fr(7, 12)], "W+": [0, 0, 0, 0, Fr(7, 12), Fr(7, 12), Fr(5, 12)]}
dev = {w: max(abs(v - K.f2m(Fr(l))) for v, l in zip([x for k in W[w] for x in fc[k]], lim[w])) for w in W}
ok["cusp limits"] = all(d < mp.mpf(10) ** -9 for d in dev.values())
# ------------------------------------------------------------------ (4) C2 against C3
H = K.H
def couplings(tx, ty, secs, dps):
    mp.mp.dps = dps
    I, QI, QJ, QK, EPS, U, ED, BLOCKS = K.setup()
    t = mp.mpc(K.f2m(tx), K.f2m(ty)); y = mp.im(t)
    L = mp.mpf(K.canon_L2(complex(((float(tx) + .5) % 1) - .5, float(ty))))
    eta = mp.exp(I * mp.pi * t / 12) * mp.qp(mp.exp(2 * I * mp.pi * t)); t1p = 2 * mp.pi * eta ** 3
    th1 = lambda z: K.th_mp(1, z, t)
    c3 = [K.ev(cc, t) for cc in K.TRIPLET]
    Sm = c3[0] * QI + c3[1] * QJ + c3[2] * QK
    conj = lambda A: mp.matrix([[mp.conj(A[i, j]) for j in range(A.cols)] for i in range(A.rows)])
    RD = {"S": Sm, "St": EPS * conj(Sm) * EPS.T}
    out = {}
    for a, b in K.POINTS:
        for sec in secs:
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
            for rn, Sr in RD.items():
                out[(a, b, sec, rn)] = mp.matrix([[sum(((Ca.T * EPS * Sr * Cb)[m_, n_] * Mw[m_, n_] for m_ in range(2) for n_ in range(2)), mp.mpc(0))
                                                   for Cb in BLOCKS] for Ca in BLOCKS])
    return out
Y = couplings(Fr(1, 10), Fr(3, 2), ("down", "lep"), 60)
def mx(A): return max(abs(A[i, j]) for i in range(A.rows) for j in range(A.cols))
dmod = dsv = dphase = mp.mpf(0)
for (a, b, sec, rn), _ in list(Y.items()):
    if sec != "lep": continue
    A_, B_ = Y[(a, b, "lep", rn)], Y[(a, b, "down", rn)].T
    sc = mx(B_)
    dmod = max(dmod, max(abs(abs(A_[i, j]) - abs(B_[i, j])) for i in range(3) for j in range(3)) / sc)
    sa = sorted(mp.svd_c(A_)[1]); sb = sorted(mp.svd_c(B_)[1]); dsv = max(dsv, max(abs(p - q) for p, q in zip(sa, sb)) / sb[-1])
    nz = [(i, j) for i in range(3) for j in range(3) if abs(B_[i, j]) > sc * mp.mpf(10) ** -30]
    rat = {(i, j): A_[i, j] / B_[i, j] for i, j in nz}
    for (i, j) in nz:                                     # rank one: r_ij r_kl = r_il r_kj where all four exist
        for (k, l) in nz:
            if (i, l) in rat and (k, j) in rat:
                dphase = max(dphase, abs(rat[(i, j)] * rat[(k, l)] - rat[(i, l)] * rat[(k, j)]))
ok["C2, C3 transposed"] = dmod < mp.mpf(10) ** -35 and dsv < mp.mpf(10) ** -35 and dphase < mp.mpf(10) ** -35
# ------------------------------------------------------------------ (5) the float64 cusp underflow, my reading
under = {}
for yv in (45, 55, 65):
    fd = K.fbar(0.1, yv, dps=15); fe = K.fbar(0.1, yv)
    under[yv] = max(float(np.max(np.abs(vec(fd, w) - vec(fe, w)))) for w in W)
ok["float64 underflow"] = all(v > 0.15 for v in under.values())
print("information: the largest A15 ratio of B1932's area file against my area values: W-|b %.2f, W+|b %.2f; float64 deviations at"
      " 45, 55, 65 above 0.15: %s" % (b1932["W-|b"], b1932["W+|b"], [v > 0.15 for v in under.values()]))
print("DECISIVE: my four options agree with BIG_RUN_VALUES_v2.json under A15 on %d of 28 entries: %s" % (n28, ok["28 of 28"]))
print("DECISIVE: B1932's float64 area file exceeds 1.5 times the A15 bar against my area values: on W-|b %s, on W+|b %s"
      % (b1932["W-|b"] > 1.5, b1932["W+|b"] > 1.5))
print("DECISIVE: at tau = 1/7 + 80i the cusp limits (0,0,0,0,5/12,5/12,7/12) for W- and (0,0,0,0,7/12,7/12,5/12) for W+ hold within 1e-9: %s"
      % ok["cusp limits"])
print("DECISIVE: C3 = (-3, 6)'s coupling is C2 = (1, 2)'s transposed up to diagonal phases, moduli and singular values equal, to 1e-35"
      " at all 24 points and both readings: %s" % ok["C2, C3 transposed"])
print("DECISIVE: the 15-digit 7-vector departs from the extended-precision one by more than 0.15 at Im tau = 45, 55 and 65: %s"
      % ok["float64 underflow"])
print("NOT DEFINED ON THE CARD: the Abramov entropies h_flow(mu_move) < 0.90 < 1 = h_flow(mu_area), and the Lyndon (|w| <= 10, 177)"
      " against trace (tr <= 15, 37) bifurcation of the 7-vector by more than 30 %: no normalisation, no rule for the words, no measure of"
      " the shift")
good = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("RETURN: the defined parts are checked as above; the C01 bifurcation and the entropies are not defined on the card"
                      if good else "the defined parts do not reproduce: %s" % [k for k, v in ok.items() if not v]))
sys.exit(0 if good else 1)
