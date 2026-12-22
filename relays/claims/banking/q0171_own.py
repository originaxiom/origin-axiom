#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0171 (refiles Q0045): this seat's own Q0045 code, unchanged in its computation, with
the card's five pins checked against this tree's copy of main's files. An own recomputation of f(d) on FR-FIB's sampled
lines, sharing nothing with the producer's code. Derivation only: no output's value is printed or compared with anything; the decisive lines report
only the rank measure of the outputs' gradients.
The frame as main's premises define it (B1821's cm_zero_line row, B1691's sections and four-channel coupling, B1667's radii
column at Re tau = 1/4), rewritten here: the sections R, DR, D^2R are evaluated analytically (thetas and Eisenstein series in
mpmath, Serre derivatives by numerical differentiation), not as truncated q-series.
  For each of the 8 lines at tau = 0.13 + 2.2i and 0.31 + 3.1i: the 208 rows (13 directions, 2 radii, 8 readings); per row the
  ten outputs (logs of the six within-sector ratios and the three moduli |V_us|, |V_cb|, |V_ub|; J), their gradients in
  (Re tau, Im tau) by central differences at step 1e-5 (a log of a value below 1e-6 dropped, a gradient below 1e-8 dropped),
  and the largest |sin| between two kept unit gradients; rank 2 when it is above 1e-3.
    python3 relays/claims/banking/q0171_own.py               the decisive run
    python3 relays/claims/banking/q0171_own.py --control     the failing control: Re tau frozen in every evaluation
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
import itertools, json, math, pathlib
import numpy as np
import mpmath as mp
from numpy.polynomial.legendre import leggauss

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

# B1667's radii column (Re tau = 1/4), read from main's committed json
HERE = pathlib.Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "frontier").is_dir())
COL = sorted((p["tau"][1], p["L_max"], p["L_2"]) for p in json.loads(
    (ROOT / "frontier/B1667_the_canonical_cusp/verification/the_canonical_cusp.json").read_text())["points"]
    if abs(p["tau"][0] - 0.25) < 1e-9)
import hashlib
PINS = [("frontier/B1691_the_exponents_at_the_two_fixed_points/verification/qseries.py",
         "113b36d3da004a8a0b69d6f3fd8a38776f56ecbd14254e843c41232741ff1e6d"),
        ("frontier/B1691_the_exponents_at_the_two_fixed_points/verification/the_exponents.py",
         "a8d4ea9bae79dde894b192b7c3645685c1c97890665c96123be20ea6e9073aac"),
        ("frontier/B1691_the_exponents_at_the_two_fixed_points/verification/correction/b1656_funcs.py",
         "31f09c433c14312d9cee8cfa29a632a72ce13fc46ae838757bf9b22958f22528"),
        ("frontier/B1821_the_frames_mirror_symmetry_in_re_tau/verification/cm_zero_line.py",
         "78bf389b52f7a515e5a0f342476846959b1de24d3dcf1b1199cb1785e63901f4"),
        ("frontier/B1667_the_canonical_cusp/verification/the_canonical_cusp.json",
         "688152749777970f21a85b3278a39ae33884b9ae99623d5eec541f41de34a774")]
npin = sum(hashlib.sha256((ROOT / p).read_bytes()).hexdigest() == h for p, h in PINS)
show("the card's five pins: main's files in this tree matching the card's SHA-256", "%d of 5" % npin, npin == 5)
def radii(t):
    y = t.imag
    return (float(np.interp(y, [c[0] for c in COL], [c[1] for c in COL])), float(np.interp(y, [c[0] for c in COL], [c[2] for c in COL])))

# the sections (B1691): R = (-th2^2, -th4^2, i th3^2)/(th2 th3 th4), DR = D_{-1/2} R, D^2R = D_{3/2} DR,
# D_k f = (1/(2 pi i)) df/dtau - (k/12) E2 f
mp.mp.dps = 30
I = mp.mpc(0, 1)
def thetas(t):
    Q = mp.exp(I * mp.pi * t)
    th2 = 2 * mp.exp(I * mp.pi * t / 4) * mp.fsum(Q ** (n * (n + 1)) for n in range(0, 30))
    th3 = 1 + 2 * mp.fsum(Q ** (n * n) for n in range(1, 30))
    th4 = 1 + 2 * mp.fsum((-1) ** n * Q ** (n * n) for n in range(1, 30))
    return th2, th3, th4
def eis(t, k, c):
    q = mp.exp(2 * I * mp.pi * t)
    return 1 + c * mp.fsum(mp.fsum(d ** (k - 1) for d in range(1, n + 1) if n % d == 0) * q ** n for n in range(1, 60))
E2 = lambda t: eis(t, 2, -24)
E4 = lambda t: eis(t, 4, 240)
def Rsec(t, i):
    th2, th3, th4 = thetas(t)
    return [-th2 ** 2, -th4 ** 2, I * th3 ** 2][i] / (th2 * th3 * th4)
def D1(t, i):
    return mp.diff(lambda s: Rsec(s, i), t) / (2 * I * mp.pi) + E2(t) * Rsec(t, i) / 24
def D2(t, i):
    return mp.diff(lambda s: D1(s, i), t) / (2 * I * mp.pi) - mp.mpf(3) / 24 * E2(t) * D1(t, i)
def directions(t):
    t = mp.mpc(t.real, t.imag)
    B0 = [Rsec(t, i) for i in range(3)]; B1 = [D1(t, i) for i in range(3)]; B2 = [D2(t, i) for i in range(3)]
    e4 = E4(t)
    out = {"DR": B1, "a0": [B2[i] - e4 * B0[i] / 48 for i in range(3)], "R": B0,
           "t=-5/288": [B2[i] - mp.mpf(5) / 288 * e4 * B0[i] for i in range(3)]}
    th2, th3, th4 = thetas(t)
    for a in (-10, -6, -2, 6, 10, 14, 18, 22, 26):
        eps = 1j ** ((a + 2) // 2)
        out["F_%d" % a] = [eps * th2 ** a, eps * th4 ** a, 1j * th3 ** a]
    return {k: [complex(v) for v in vs] for k, vs in out.items()}

# the four-channel coupling (B1644, B1653 as b1656_funcs gives them), rewritten
qi = np.array([[1j, 0], [0, -1j]]); qj = np.array([[0, 1], [-1, 0]], dtype=complex); qk = qi @ qj; EP = qj
UN = {"1": np.eye(2, dtype=complex), "i": qi, "j": qj, "k": qk}
BL = [qj, qi, qk]
EC = {s: EP @ C for s, C in UN.items()}
NT = 30
def theta_char(a, b, u, T):
    n = np.arange(-NT, NT + 1) + a
    u = np.asarray(u, dtype=complex)[..., None]
    return np.exp(1j * np.pi * T * n * n + 2j * np.pi * n * (u + b)).sum(-1)
def theta1(u, t):
    k = np.arange(-NT, NT + 1); h = k + 0.5
    u = np.asarray(u, dtype=complex)[..., None]
    return -1j * (((-1.0) ** k) * np.exp(1j * np.pi * t * h * h + 1j * np.pi * (2 * k + 1) * u)).sum(-1)
def bilinear(x, y, u, t):
    (ax, bx), (ay, by) = x, y
    T = 2 * t; t1 = theta1(u, t)
    den = 1j * np.exp(-1j * np.pi * t / 2) * np.exp(-1j * np.pi * u) * t1
    X0, X1 = theta_char(ax, bx, u, T), theta_char(ax, bx, u + t, T)
    Y0, Y1 = theta_char(ay, by, u, T), theta_char(ay, by, u + t, T)
    return [[X0 * Y0 / t1, np.exp(1j * np.pi * by) * X0 * Y1 / den],
            [np.exp(1j * np.pi * bx) * X1 * Y0 / den, np.exp(1j * np.pi * (bx + by)) * X1 * Y1 / theta1(u + t, t)]]
def channels(x, y, u, t):
    M = bilinear(x, y, u, t)
    return {s: sum(EC[s][m, n] * M[m][n] for m in range(2) for n in range(2)) for s in UN}
def twist(w, t):
    a = w.imag / t.imag
    return (a, 2 * (w.real - a * t.real))
def residue(x, y, t):
    u = 0.01 * np.exp(2j * np.pi * np.arange(256) / 256)
    P = channels(x, y, u, t)
    return {s: complex(np.mean(P[s] * u)) for s in UN}
def rmax(th, t):
    d = np.exp(1j * th); y1 = d.imag / t.imag; x1 = d.real - y1 * t.real
    return 0.5 / np.maximum(abs(x1), abs(y1))
XG, WG = leggauss(96); XS, WS = leggauss(64)
def regnorm(x, y, t, R, eps=1e-5):
    u = 0.05 * np.exp(2j * np.pi * np.arange(128) / 128)
    P = channels(x, y, u, t)
    A0 = {s: (complex(np.mean(P[s] / R[s] - 1 / u)) if abs(R[s]) > 1e-12 else None) for s in UN}
    v = [0.5 + 0.5 * t, -0.5 + 0.5 * t, -0.5 - 0.5 * t, 0.5 - 0.5 * t]
    br = sorted(float(np.mod(np.angle(z), 2 * np.pi)) for z in v); br = br + [br[0] + 2 * np.pi]
    tot = {s: 0.0 for s in UN}
    for a, b in zip(br[:-1], br[1:]):
        th = 0.5 * (b - a) * XG + 0.5 * (b + a); wt = 0.5 * (b - a) * WG
        hi = np.log(rmax(th, t)); lo = math.log(eps)
        sg = 0.5 * (hi - lo)[:, None] * XS[None, :] + 0.5 * (hi + lo)[:, None]
        w2 = 0.5 * (hi - lo)[:, None] * WS[None, :]
        rr = np.exp(sg); z = rr * np.exp(1j * th)[:, None]
        P = channels(x, y, z, t)
        for s in UN:
            if abs(R[s]) > 1e-12:
                tot[s] += np.sum(wt[:, None] * w2 * np.abs(P[s] / R[s]) ** 2 * rr ** 2)
    return {s: (float(tot[s] - 2 * np.pi * math.log(1 / eps) + np.pi * eps ** 2 * abs(A0[s]) ** 2) if abs(R[s]) > 1e-12 else None)
            for s in UN}
Gm = np.array([[np.sum(EC[t_] * UN[s]) for s in UN] for t_ in UN]); Gi = np.linalg.inv(Gm); KEYS = list(UN)
DUAL = {KEYS[a]: sum(Gi[b, a] * UN[KEYS[b]] for b in range(4)) for a in range(4)}
def couple(Sm, u):
    M = sum(u[s] * DUAL[s] for s in UN)
    return np.array([[np.sum((Ca.T @ EP @ Sm @ Cb) * M) for Cb in BL] for Ca in BL])

SECT = [("up", 1, -4), ("down", 1, 2), ("lepton", -3, 6)]
DIRS = ["DR", "a0", "R", "t=-5/288"] + ["F_%d" % a for a in (-10, -6, -2, 6, 10, 14, 18, 22, 26)]
def rows(t, line):
    ch = {}
    for sn, ql, qr in SECT:
        w = line[0] * t - line[1]
        x, y = twist(ql * w, t), twist(qr * w, t)
        R = residue(x, y, t); ch[sn] = (R, regnorm(x, y, t, R))
    Lmax, L2 = radii(t)
    dirs = directions(t)
    out = []
    for d in DIRS:
        a = dirs[d]
        for L in (Lmax, L2):
            for rd in itertools.product((0, 1), repeat=3):
                U, vals, deg = {}, [], False
                for (sn, ql, qr), r in zip(SECT, rd):
                    R, c = ch[sn]
                    Sm = a[0] * qi + a[1] * qj + a[2] * qk
                    if r:
                        Sm = EP @ Sm.conj() @ EP.T
                    u = {k: (math.sqrt(2 * math.pi * L + c[k]) * R[k] if c[k] is not None and 2 * math.pi * L + c[k] > 0 else 0)
                         for k in UN}
                    uu, s, _ = np.linalg.svd(couple(Sm, u)); o = np.argsort(s); s = s[o]; U[sn] = uu[:, o]
                    vals += [s[0] / s[2], s[1] / s[2]]
                    if sn in ("up", "down") and min((s[1] - s[0]) / s[2], (s[2] - s[1]) / s[2]) < 1e-8:
                        deg = True
                V = U["up"].conj().T @ U["down"]
                vals += [abs(V[0, 1]), abs(V[1, 2]), abs(V[0, 2])]
                J = float(np.imag(V[0, 1] * V[1, 2] * np.conj(V[0, 2]) * np.conj(V[1, 1])))
                out.append((np.array(vals, dtype=float), J, not deg))
    return out
def feats(row, keep):
    vals, J, _ = row
    return np.array([math.log(v) for v, k in zip(vals, keep) if k] + [J])

LINES = [(1 / 7, 2 / 7), (3 / 8, 3 / 8), (4 / 9, 1 / 3), (2 / 5, 1 / 10), (3 / 11, 5 / 11), (1 / 12, 0.0), (5 / 12, 1 / 4), (1 / 4, 1 / 8)]
TAUS = [0.13 + 2.2j, 0.31 + 3.1j]
H = 1e-5
total, rank2, least, below01, undefined = 0, 0, 1.0, 0, 0
margin = 1.0   # the least distance of any row's measure from the thresholds 1e-3 and 0.1 and from its printed floor
per_line = []
for line in LINES:
    st = []
    for t in TAUS:
        c = rows(t, line)
        dre = 0.0 if CONTROL else H
        sh = {k: rows(t + dt, line) for k, dt in (("re+", dre), ("re-", -dre), ("im+", 1j * H), ("im-", -1j * H))}
        n_ok, n2, lo, b01 = 0, 0, 1.0, 0
        for i, row in enumerate(c):
            vals, J, vdef = row
            if not vdef or min(vals) <= 1e-300:
                undefined += 1; continue
            keep = [v >= 1e-6 for v in vals]
            f = {k: feats(sh[k][i], keep) for k in sh}
            gre = (f["re+"] - f["re-"]) / (2 * H)
            gim = (f["im+"] - f["im-"]) / (2 * H)
            G = np.stack([gre, gim], 1)
            nr = np.linalg.norm(G, axis=1)
            G = G[nr >= 1e-8] / nr[nr >= 1e-8][:, None]
            msin = 0.0
            for p in range(len(G)):
                for q in range(p + 1, len(G)):
                    msin = max(msin, abs(G[p, 0] * G[q, 1] - G[p, 1] * G[q, 0]))
            n_ok += 1; lo = min(lo, msin)
            margin = min(margin, abs(msin - 1e-3), abs(msin - 0.1))
            if msin > 1e-3:
                n2 += 1
            if msin < 0.1:
                b01 += 1
        fl = math.floor(lo * 100) / 100
        margin = min(margin, lo - fl, fl + 0.01 - lo)
        st.append((n_ok, n2, ">= %.2f" % fl, b01))
        total += n_ok; rank2 += n2; least = min(least, lo); below01 += b01
    per_line.append(("(%s)" % ", ".join("%.6g" % v for v in line), st))
    print("DECISIVE: line %s at (0.13 + 2.2i, 0.31 + 3.1i): (rows, rows of rank 2, least largest |sin|, rows with it below 0.1) %s"
          % per_line[-1], flush=True)
show("the sample: rows defined, rows of rank 2 (largest |sin| above 1e-3), least largest |sin|, rows below 0.1, rows undefined; "
     "every row rank 2, 10 - 2 = 8 relations per branch",
     (total, rank2, ">= %.2f" % (math.floor(least * 100) / 100), below01, undefined, rank2 == total == 3328),
     rank2 == total == 3328)
show("stability: every row's measure lies more than 1e-6 from 1e-3, from 0.1 and from the printed floors", margin > 1e-6, margin > 1e-6)
sys.exit(0 if not CONTROL else (1 if not ok else 0))
