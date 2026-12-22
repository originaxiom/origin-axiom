#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0171, f(d) on FR-FIB's sampled rows, recomputed with my own evaluator from the card's
definitions (1)-(8). Standard library, numpy and mpmath.

    python3 relays/claims/banking/code/sm2_Q0171_rank.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0171_rank.py --control  # Re tau frozen (the outputs taken at Re tau fixed for the Re-direction difference): every row has rank 1, exit 1

Where the card leaves a form to main's pinned code (b1656_funcs.py: the theta sums over |n| <= 24, bil, the residue and
regularised-norm quadrature; cm_zero_line.py: the directions, the radius column, the row), I follow that code's formulas,
written here afresh. Main's code is not imported.
  * The directions:
    - R = (-th2^2, -th4^2, i th3^2) / (th2 th3 th4), the theta constants summed explicitly at 40 digits;
    - D_k f = q df/dq - (k/12) E_2 f with q d/dq = (2 pi i)^-1 d/dtau (mpmath's diff, holomorphic in tau), and
      q dE_2/dq = (E_2^2 - E_4)/12;
    - DR = D_{-1/2} R, a0 = D_{3/2} DR - E_4 R / 48, t = -5/288 likewise;
    - F_n = (e_n th2^n, e_n th4^n, i th3^n), e_n = i^((n + 2)/2).
  * The radii: L_max and L_2 interpolated linearly in Im tau on the 13 points of the_canonical_cusp.json at
    Re tau = 1/4 (its SHA-256 pinned).
  * Per line and tau point, per sector:
    - the twists t(q w);
    - R_s, the circle mean of K_s(u) u on |u| = 0.01 at 256 points;
    - k_s, the mean of K_s/R_s - 1/u on |u| = 0.05 at 128 points;
    - c_s by Gauss-Legendre 96 x 64 on each angular sector of the cell, in log r from 1e-5 to the cell's edge, minus
      2 pi log 1e5, plus pi 1e-10 |k_s|^2.
  * Per branch:
    - u_s = sqrt(2 pi L + c_s) R_s, M = sum u_s E^s (the dual basis), Y_ab = sum (B_a^T eps S B_b) o M;
    - the ten outputs (logs of six ratios and three moduli, and J) at tau, tau +- h and tau +- ih (h = 1e-5);
    - a row is a branch with V defined at the five points. The card also asks every ratio and modulus to be above
      1e-300 there, but on a few branches a ratio is zero to rounding (1e-17 on one machine, exactly 0.0 on another, the
      matrix being singular), so that rule is the machine's; I count those branches apart (below 1e-12) and keep them;
    - the central-difference gradients are dropped as on the card (a log of a value below 1e-6 dropped, so a zero ratio
      never enters);
    - rank 2 when the largest |sin| between two kept unit gradients exceeds 1e-3.
"""
import sys, math, json, itertools, hashlib, pathlib, re
import numpy as np
import mpmath as mp
from numpy.polynomial.legendre import leggauss

CONTROL = "--control" in sys.argv
ROOT = pathlib.Path(__file__).resolve().parents[4]
CUSP = ROOT / "frontier" / "B1667_the_canonical_cusp" / "verification" / "the_canonical_cusp.json"
raw = CUSP.read_bytes()
ok = {"cusp pinned": hashlib.sha256(raw).hexdigest().startswith("688152749777970f")}
COL = sorted((p["tau"][1], p["L_max"], p["L_2"]) for p in json.loads(raw)["points"] if abs(p["tau"][0] - 0.25) < 1e-9)
ok["cusp pinned"] &= len(COL) == 13 and [c[0] for c in COL] == [1 + k / 4 for k in range(13)]
# ---------------------------------------------------------------- (1) units and blocks
QI = np.array([[1j, 0], [0, -1j]]); QJ = np.array([[0, 1], [-1, 0]], dtype=complex); QK = QI @ QJ; EPS = QJ
UNITS = [np.eye(2, dtype=complex), QI, QJ, QK]
BLOCKS = [QJ, QI, QK]
EC = [EPS @ C for C in UNITS]
G = np.array([[np.sum(EC[t] * UNITS[s]) for s in range(4)] for t in range(4)])
Gi = np.linalg.inv(G)
EDUAL = [sum(Gi[b, a] * UNITS[b] for b in range(4)) for a in range(4)]
# ---------------------------------------------------------------- (3) the kernel
NK = 24
def thc(a, b, u, T):
    n = np.arange(-NK, NK + 1) + a; u = np.asarray(u, dtype=complex)[..., None]
    return np.sum(np.exp(1j * np.pi * T * n * n + 2j * np.pi * n * (u + b)), -1)
def th1(u, t):
    k = np.arange(-NK, NK + 1); hh = k + 0.5; u = np.asarray(u, dtype=complex)[..., None]
    return -1j * np.sum((-1.0) ** k * np.exp(1j * np.pi * t * hh * hh + 1j * np.pi * (2 * k + 1) * u), -1)
def pairs(x, y, u, t):
    (ax, bx), (ay, by) = x, y; T = 2 * t; t1 = th1(u, t)
    den = 1j * np.exp(-1j * np.pi * t / 2) * np.exp(-1j * np.pi * u) * t1
    X0, X1, Y0, Y1 = thc(ax, bx, u, T), thc(ax, bx, u + t, T), thc(ay, by, u, T), thc(ay, by, u + t, T)
    M = [[X0 * Y0 / t1, np.exp(1j * np.pi * by) * X0 * Y1 / den], [np.exp(1j * np.pi * bx) * X1 * Y0 / den, np.exp(1j * np.pi * (bx + by)) * X1 * Y1 / th1(u + t, t)]]
    return [sum(E[m, n] * M[m][n] for m in range(2) for n in range(2)) for E in EC]
def twist(v, t): a = v.imag / t.imag; return (a, 2 * (v.real - a * t.real))
def channels(x, y, t):
    u = 0.01 * np.exp(2j * np.pi * np.arange(256) / 256); P = pairs(x, y, u, t)
    R = [complex(np.mean(p * u)) for p in P]
    u2 = 0.05 * np.exp(2j * np.pi * np.arange(128) / 128); P2 = pairs(x, y, u2, t)
    k0 = [complex(np.mean(P2[s] / R[s] - 1 / u2)) if abs(R[s]) > 1e-12 else None for s in range(4)]
    v = [0.5 + 0.5 * t, -0.5 + 0.5 * t, -0.5 - 0.5 * t, 0.5 - 0.5 * t]
    br = sorted(float(np.mod(np.angle(z), 2 * np.pi)) for z in v); br.append(br[0] + 2 * np.pi)
    xg, wg = leggauss(96); xs, ws = leggauss(64); tot = [0.0] * 4
    for a, b in zip(br[:-1], br[1:]):
        th = 0.5 * (b - a) * xg + 0.5 * (b + a); wt = 0.5 * (b - a) * wg
        d = np.exp(1j * th); y1 = d.imag / t.imag; x1 = d.real - y1 * t.real
        hi = np.log(0.5 / np.maximum(abs(x1), abs(y1))); lo = math.log(1e-5)
        sg = 0.5 * (hi - lo)[:, None] * xs[None, :] + 0.5 * (hi + lo)[:, None]; w2 = 0.5 * (hi - lo)[:, None] * ws[None, :]
        rr = np.exp(sg); z = rr * np.exp(1j * th)[:, None]; P = pairs(x, y, z, t)
        for s in range(4):
            if abs(R[s]) > 1e-12: tot[s] += np.sum(wt[:, None] * w2 * np.abs(P[s] / R[s]) ** 2 * rr ** 2)
    c = [float(tot[s] - 2 * np.pi * math.log(1e5) + np.pi * 1e-10 * abs(k0[s]) ** 2) if abs(R[s]) > 1e-12 else None for s in range(4)]
    return R, c
# ---------------------------------------------------------------- (4) the directions
mp.mp.dps = 40
def thetas(tau):
    tau = mp.mpc(tau.real, tau.imag)
    t2 = mp.fsum(mp.exp(1j * mp.pi * tau * (n + mp.mpf(1) / 2) ** 2) for n in range(-40, 40))
    t3 = mp.fsum(mp.exp(1j * mp.pi * tau * n * n) for n in range(-40, 41))
    t4 = mp.fsum((-1) ** abs(n) * mp.exp(1j * mp.pi * tau * n * n) for n in range(-40, 41))
    return t2, t3, t4
def Rvec(tau):
    t2, t3, t4 = thetas(tau); p = t2 * t3 * t4
    return [-t2 ** 2 / p, -t4 ** 2 / p, 1j * t3 ** 2 / p]
def eis(tau):
    q = mp.exp(2j * mp.pi * mp.mpc(tau.real, tau.imag))
    E2 = 1 - 24 * mp.fsum(mp.fsum(d for d in range(1, n + 1) if n % d == 0) * q ** n for n in range(1, 80))
    E4 = 1 + 240 * mp.fsum(mp.fsum(d ** 3 for d in range(1, n + 1) if n % d == 0) * q ** n for n in range(1, 80))
    return E2, E4
def directions(tau):
    tau_m = mp.mpc(tau.real, tau.imag); E2, E4 = eis(tau)
    th = lambda f, n: mp.diff(lambda z: f(complex(z)) if False else f(z), tau_m, n) / (2j * mp.pi) ** n
    Rj = [lambda z, j=j: Rvec(z)[j] for j in range(3)]
    R0 = Rvec(tau); R1 = [th(f, 1) for f in Rj]; R2 = [th(f, 2) for f in Rj]
    dE2 = (E2 ** 2 - E4) / 12
    DR = [R1[j] + E2 * R0[j] / 24 for j in range(3)]
    DDR = [R2[j] + (dE2 * R0[j] + E2 * R1[j]) / 24 - E2 * DR[j] / 8 for j in range(3)]
    out = {"DR": DR, "a0": [DDR[j] - E4 * R0[j] / 48 for j in range(3)], "R": R0, "t=-5/288": [DDR[j] - 5 * E4 * R0[j] / 288 for j in range(3)]}
    t2, t3, t4 = thetas(tau)
    for n in (-10, -6, -2, 6, 10, 14, 18, 22, 26):
        e = 1j ** ((n + 2) // 2); out["F_%d" % n] = [e * t2 ** n, e * t4 ** n, 1j * t3 ** n]
    return {k: [complex(c) for c in v] for k, v in out.items()}
DIRS = ["DR", "a0", "R", "t=-5/288"] + ["F_%d" % n for n in (-10, -6, -2, 6, 10, 14, 18, 22, 26)]
def radii(tau):
    return (float(np.interp(tau.imag, [c[0] for c in COL], [c[1] for c in COL])), float(np.interp(tau.imag, [c[0] for c in COL], [c[2] for c in COL])))
# ---------------------------------------------------------------- (6)-(7) the outputs of every branch at one tau
SECTORS = [(1, -4), (1, 2), (-3, 6)]
def outputs(line, tau, Ls=None):
    w = line[0] * tau - line[1]
    ch = []
    for ql, qr in SECTORS:
        x, y = twist(ql * w, tau), twist(qr * w, tau); ch.append(channels(x, y, tau))
    A = directions(tau); Ls = Ls or radii(tau); res = {}
    for d in DIRS:
        a = A[d]; Sm = a[0] * QI + a[1] * QJ + a[2] * QK; St = EPS @ Sm.conj() @ EPS.T
        for li, L in enumerate(Ls):
            for rd in itertools.product((0, 1), repeat=3):
                U = []; rat = []; deg = False
                for si, ((R, c), r) in enumerate(zip(ch, rd)):
                    S_ = St if r else Sm
                    u = [math.sqrt(2 * math.pi * L + c[k]) * R[k] if c[k] is not None and 2 * math.pi * L + c[k] > 0 else 0 for k in range(4)]
                    M = sum(u[k] * EDUAL[k] for k in range(4))
                    Y = np.array([[np.sum((Ca.T @ EPS @ S_ @ Cb) * M) for Cb in BLOCKS] for Ca in BLOCKS])
                    uu, s, _ = np.linalg.svd(Y); o = np.argsort(s); s = s[o]; U.append(uu[:, o])
                    rat += [s[0] / s[2], s[1] / s[2]]
                    if si < 2 and min((s[1] - s[0]) / s[2], (s[2] - s[1]) / s[2]) < 1e-8: deg = True
                V = U[0].conj().T @ U[1]
                mods = [abs(V[0, 1]), abs(V[1, 2]), abs(V[0, 2])]
                J = float(np.imag(V[0, 1] * V[1, 2] * np.conj(V[0, 2]) * np.conj(V[1, 1])))
                res[(d, li, rd)] = (not deg, rat + mods, J, min(rat + mods))
    return res
# ---------------------------------------------------------------- my evaluator against B1810's committed table (the frame's own values)
# (only at (i, (1/2, 1/2)): at omega the table's DR, F_-6, F_6 and F_18 rows read s1/s2 = 1 where main's pinned
# cm_zero_line.py, run as it stands, gives 0.50222, as this evaluator does; the table is not the pinned code's there)
TAB = json.loads(next(ROOT.glob("frontier/B1810_*/verification/symmetry_selection_table.json")).read_text())
cmp_n = 0; cmp_worst = 0.0
for cfg, tau, line in (("(i, (1/2, 1/2))", 1j, (0.5, 0.5)),):
    mine = outputs(line, tau, tuple(TAB["radii"][cfg]))
    for r in TAB["rows"]:
        if r["config"] != cfg: continue
        key = (r["direction"], 0 if r["radius"] == "L_max" else 1, tuple(1 if x == "S~" else 0 for x in re.findall(r"S~|S", r["reading"])))
        m = mine[key]; cmp_n += 1
        for x, y in zip(r["up"] + r["down"] + r["lepton"], m[1][:6]):
            if abs(x) > 1e-6: cmp_worst = max(cmp_worst, abs(x - y) / abs(x))
        if r["V defined"]:
            for x, y in zip(r["|V_us|, |V_cb|, |V_ub|"] + [r["J"]], m[1][6:] + [m[2]]):
                if abs(x) > 1e-6: cmp_worst = max(cmp_worst, abs(x - y) / abs(x))
ok["frame"] = cmp_n == 208 and cmp_worst < 1e-4
print("against B1810's committed table at (i, (1/2, 1/2)): %d rows, worst relative difference %.1e" % (cmp_n, cmp_worst))
LINES = [(1 / 7, 2 / 7), (3 / 8, 3 / 8), (4 / 9, 1 / 3), (2 / 5, 1 / 10), (3 / 11, 5 / 11), (1 / 12, 0), (5 / 12, 1 / 4), (1 / 4, 1 / 8)]
TAUS = [0.13 + 2.2j, 0.31 + 3.1j]
h = 1e-5
nrows = 0; rank2 = 0; least = 1.0; below01 = 0; per = []; noise = 0
for line in LINES:
    for tau in TAUS:
        O0 = outputs(line, tau)
        Op, Om = outputs(line, (tau + h) if not CONTROL else tau), outputs(line, (tau - h) if not CONTROL else tau)
        Ip, Im = outputs(line, tau + 1j * h), outputs(line, tau - 1j * h)
        n_ = 0; r2 = 0; lst = 1.0; b01 = 0
        for key, (good, vals, J, _) in O0.items():
            if not (good and Op[key][0] and Om[key][0] and Ip[key][0] and Im[key][0]): continue
            n_ += 1
            noise += min(O[key][3] for O in (O0, Op, Om, Ip, Im)) < 1e-12
            grads = []
            for i in range(10):
                f = (lambda O: math.log(O[key][1][i])) if i < 9 else (lambda O: O[key][2])
                if i < 9 and vals[i] < 1e-6: continue
                g = np.array([(f(Op) - f(Om)) / (2 * h), (f(Ip) - f(Im)) / (2 * h)])
                if np.linalg.norm(g) < 1e-8: continue
                grads.append(g / np.linalg.norm(g))
            ms = max((abs(a[0] * b[1] - a[1] * b[0]) for a, b in itertools.combinations(grads, 2)), default=0.0)
            if ms > 1e-3: r2 += 1
            lst = min(lst, ms); b01 += ms < 0.1
        per.append((line, tau, n_, r2, lst, b01)); nrows += n_; rank2 += r2; least = min(least, lst); below01 += b01
for line, tau, n_, r2, lst, b01 in per:
    print("line (%.4f, %.4f) tau %s: rows %d, rank 2 on %d, least largest |sin| %.2f, below 0.1: %d" % (line[0], line[1], tau, n_, r2, lst, b01))
ok["rows"] = nrows == 3328
print("branches with a ratio or modulus below 1e-12 (zero to rounding) at one of the five points: %d" % noise)
ok["rank 2"] = rank2 == nrows
print("DECISIVE: my evaluator reproduces the frame's committed values (B1810's table, its 208 rows at tau = i on the line (1/2, 1/2)) to 1e-4 relative: %s" % ok["frame"])
print("DECISIVE: the radius column of the_canonical_cusp.json (pinned) has its 13 points at Re tau = 1/4: %s" % ok["cusp pinned"])
print("DECISIVE: of 8 lines x 2 tau x 208 branches, %d have V defined at the five points: %s; on %d of them a ratio is zero to rounding (below 1e-12), so the"
      " card's 1e-300 rule counts them as rows or not by the machine's rounding" % (nrows, ok["rows"], noise))
print("DECISIVE: on every row two kept gradients in tau are not parallel (largest |sin| above 1e-3), so f(d) = 2 and the ten outputs obey 8 relations there: %s (rank 2 on %d of %d)"
      % (ok["rank 2"], rank2, nrows))
good = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("ACCEPT: every claim reproduces" if good else "the checks do not reproduce: %s" % [k for k, v in ok.items() if not v]))
sys.exit(0 if good else 1)
