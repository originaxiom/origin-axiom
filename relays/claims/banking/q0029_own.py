#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0029: an own recomputation from the claim card's definitions, sharing nothing with
the producer's code. Derivation only: no value is compared with a measured one. numpy, sympy and mpmath; numerical where
the card is exact, with the tolerance stated in each line.
  A the Weil register at r = 1: the relations, the mod-4 pairing, the 3^k index, the eighteen sector spectra.
  B the Jacobian of W_{6,tr}: SOS form, cubic identity, peak; the tree to depth 7; repeated eigenvalues; two charpolys.
  C the (u, v) chart of S_{kappa=-2}: T_1, T_2 against F_L, F_R; Omega; metallic amphichirality.
  D closed orbits (mpmath Newton): the LLRR shapes and 4 Catalan; the step ratios of the excess volume; the bronze trace
    polynomial from the fixed points of T_1^3 T_2^3.
    python3 relays/claims/banking/q0029_own.py               the decisive run
    python3 relays/claims/banking/q0029_own.py --control     the failing control: W_hat_- built from rho(R)^2 in place of
                                                             rho(R) (rho(R) is symmetric, so rho(R)^T, the committed
                                                             expectation's control, is rho(R) itself and cannot fail)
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
import numpy as np
import sympy as sp
import mpmath as mp
def tiny(x):
    return "below 10^-30" if abs(x) < mp.mpf(10) ** -30 else mp.nstr(abs(x), 3)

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

# A
w3 = np.exp(2j * np.pi / 3)
def register(N):
    z = np.exp(2j * np.pi / N); h = (N + 1) // 2; j = np.arange(N)
    X = np.roll(np.eye(N), -1, axis=0)                 # (X psi)_j = psi_{j+1}
    Z = np.diag(z ** j)
    G = np.sum(z ** ((-h * j * j) % N))
    L = np.diag(z ** ((h * j * j) % N))
    S = z ** (np.outer(j, j) % N) / G
    R = S @ L.conj().T @ S.conj().T
    Cw = L @ R.conj().T
    C3 = S.conj().T @ L.conj().T
    Cwi = np.linalg.inv(Cw)
    Rm = R @ R if CONTROL else R
    Wp = sum(np.linalg.matrix_power(Cw, k) @ L @ np.linalg.matrix_power(Cwi, k) for k in range(3))
    Wm = sum(np.linalg.matrix_power(Cw, k) @ Rm @ np.linalg.matrix_power(Cwi, k) for k in range(3))
    W6 = Wp + Wm
    rel = max(np.abs(X @ Z - z * Z @ X).max(), np.abs(S @ S.conj().T - np.eye(N)).max(),
              np.abs(L @ S @ L - S @ L.conj().T @ S).max(), np.abs(np.linalg.matrix_power(C3, 3) - np.eye(N)).max(),
              np.abs(C3 - S @ S @ Cw).max(), np.abs(Wm - Wp.conj().T).max(),
              np.abs(Wp @ Wm - Wm @ Wp).max(), np.abs(W6 @ C3 - C3 @ W6).max())
    ev, V = np.linalg.eig(C3)
    spec, dims = {}, []
    for q in range(3):
        idx = np.abs(ev - w3 ** q) < 1e-6
        Q, _ = np.linalg.qr(V[:, idx]) if idx.any() else (np.zeros((N, 0)), None)
        dims.append(Q.shape[1])
        spec[q] = np.sort(np.linalg.eigvalsh((Q.conj().T @ W6 @ Q + (Q.conj().T @ W6 @ Q).conj().T) / 2)) if Q.shape[1] else np.array([])
    return dict(rel=rel, dims=dims, spec=spec, trC3=np.trace(C3))
PR = [3, 5, 7, 11, 13, 17, 19, 23]
regs = {N: register(N) for N in sorted(set(PR + [9, 15, 27, 81, 243]))}
relmax = max(regs[N]["rel"] for N in [3, 5, 7, 9, 15, 27] + PR)
paired = [p for p in PR if regs[p]["dims"][1] == regs[p]["dims"][2] and np.abs(regs[p]["spec"][1] - regs[p]["spec"][2]).max() < 1e-8]
split = [p for p in PR if p not in paired]
idx3 = {3 ** k: ("%.8f %+.8fi" % (abs(regs[3 ** k]["trC3"].real) if abs(regs[3 ** k]["trC3"].real) < 1e-9 else regs[3 ** k]["trC3"].real, regs[3 ** k]["trC3"].imag + 0.0), regs[3 ** k]["dims"]) for k in range(1, 6)}
idx_ok = all(abs(regs[3 ** k]["trC3"] - 1j * np.sqrt(3)) < 1e-9 and regs[3 ** k]["dims"] == [3 ** (k - 1), 3 ** (k - 1) + 1, 3 ** (k - 1) - 1]
             for k in range(1, 6))
x = sp.symbols("x"); r5, r21 = sp.sqrt(5), sp.sqrt(21)
POLYS = {
    (3, 0): x, (3, 1): x ** 2 - 9, (3, 2): sp.Integer(1),
    (5, 0): x + 2 * r5, (5, 1): (x - (3 - r5) / 2) * (x + (3 + 3 * r5) / 2), (5, 2): (x - (3 - r5) / 2) * (x + (3 + 3 * r5) / 2),
    (7, 0): x ** 2 * (x + 4), (7, 1): x ** 2 - 2 * x + (-9 + r21) / 2, (7, 2): x ** 2 - 2 * x + (-9 - r21) / 2,
    (9, 0): x * (x - 4) * (x - 6), (9, 1): (x ** 2 - x - 3) * (x ** 2 - 3 * x - 9), (9, 2): (x - 1) * (x - 3),
    (15, 0): x ** 3 * (x - r5 + 1) * (x + r5 + 3),
    (15, 1): (x - (3 + r5) / 2) * (x - (3 - 3 * r5) / 2) * (x ** 2 - (21 - 3 * r5) / 2) * (x ** 2 + (1 - r5) * x - (3 + 3 * r5) / 2),
    (15, 2): (x + r5) * (x - (1 - r5) / 2) * (x ** 2 - ((3 + 3 * r5) / 2) * x - (3 - 3 * r5) / 2),
    (27, 0): x ** 5 * (x ** 4 - 24 * x ** 2 - 16 * x + 48),
    (27, 1): x ** 2 * (x ** 8 - 30 * x ** 6 - 10 * x ** 5 + 300 * x ** 4 + 126 * x ** 3 - 1179 * x ** 2 - 324 * x + 1620),
    (27, 2): x ** 8 - 27 * x ** 6 + 14 * x ** 5 + 174 * x ** 4 - 180 * x ** 3 - 171 * x ** 2 + 270 * x - 81}
match, worst = {}, 0.0
for (N, q), P in POLYS.items():
    co = [complex(c) for c in sp.Poly(sp.expand(P), x).all_coeffs()]
    roots = np.sort(np.real(np.roots(co))) if len(co) > 1 else np.array([])
    got = regs[N]["spec"][q]
    if len(roots) == len(got):
        d = float(np.abs(roots - got).max()) if len(got) else 0.0
        worst = max(worst, d); match[(N, q)] = d < 1e-6
    else:
        match[(N, q)] = False
show("A the relations of hom_comm_ok at N = 3, 5, 7, 9, 15, 27 and p = 3..23 (largest residual, with C_3 = S^2 C_omega and "
     "W_- = W_+^dag); paired primes; split primes; N = 3^k, k = 1..5: (tr C_3, (d_0, d_1, d_2)) and d_1 - d_2 = 2; the eighteen "
     "sector spectra against the card's polynomials' roots (count matching, largest deviation)",
     ("%.0e" % relmax, paired, split, idx3, idx_ok, sum(match.values()), "%.0e" % worst),
     relmax < 1e-9 and paired == [5, 13, 17] and split == [3, 7, 11, 19, 23] and idx_ok and all(match.values()))

# B
X, Y, Zs = sp.symbols("x y z", positive=True)
Ltr = lambda v: (v[0], v[2], v[0] * v[2] - v[1])
Rtr = lambda v: (v[2], v[1], v[1] * v[2] - v[0])
Ctr = lambda v: (v[1], v[2], v[0])
Ctri = lambda v: (v[2], v[0], v[1])
def it(f, n, v):
    for _ in range(n):
        v = f(v)
    return v
V0 = (X, Y, Zs)
W6tr = [0, 0, 0]
for k in range(3):
    u = it(Ctri, k, V0)
    s_ = it(Ctr, k, [a + b for a, b in zip(Ltr(u), Rtr(u))])
    W6tr = [a + b for a, b in zip(W6tr, s_)]
J = sp.Matrix(W6tr).jacobian(V0)
t = sp.symbols("t")
cp = sp.expand((t * sp.eye(3) - J).det())
cubic_ok = sp.expand(cp - ((t - 2) * (t - 2 - (X + Y + Zs)) ** 2 - 4 * X * Y * Zs)) == 0
peak_ok = sp.simplify(cp.subs(t, 2 + (X + Y + Zs) / 3) - sp.Rational(4, 27) * ((X + Y + Zs) ** 3 - 27 * X * Y * Zs)) == 0
D = sp.diag(sp.sqrt(X), sp.sqrt(Y), sp.sqrt(Zs))
v1, v2, v3 = sp.symbols("v1 v2 v3")
vv = sp.Matrix([v1, v2, v3])
quad = sp.expand((vv.T * D.inv() * (J - 2 * sp.eye(3)) * D * vv)[0])
sos = sp.expand((sp.sqrt(Y) * v1 + sp.sqrt(X) * v2) ** 2 + (sp.sqrt(Zs) * v1 + sp.sqrt(X) * v3) ** 2 + (sp.sqrt(Zs) * v2 + sp.sqrt(Y) * v3) ** 2)
sos_ok = sp.simplify(quad - sos) == 0
disc = sp.discriminant(cp, t)
tree, frontier = {(3, 3, 3)}, [(3, 3, 3)]
for _ in range(7):
    nxt = []
    for (a, b, c) in frontier:
        for nb in ((b * c - a, b, c), (a, a * c - b, c), (a, b, a * b - c)):
            sn = tuple(sorted(nb))
            if min(sn) >= 3 and sn not in tree:
                tree.add(sn); nxt.append(sn)
    frontier = nxt
degen = sorted([list(tr) for tr in tree if disc.subs({X: tr[0], Y: tr[1], Zs: tr[2]}) == 0])
cp336 = str(sp.factor(cp.subs({X: 3, Y: 3, Zs: 6})))
cp3615 = str(sp.factor(cp.subs({X: 3, Y: 6, Zs: 15})))
show("B D^-1 (J - 2I) D as the 3-square SOS form; det(tI - J) = (t - 2)(t - 2 - (x + y + z))^2 - 4xyz; its value at "
     "t = 2 + (x + y + z)/3 = (4/27)((x + y + z)^3 - 27xyz); sorted positive Markoff triples to Vieta depth 7; those with a "
     "repeated eigenvalue (exact discriminant 0); det(tI - J) at (3, 3, 6) and (3, 6, 15)",
     (bool(sos_ok), bool(cubic_ok), bool(peak_ok), len(tree), degen, cp336, cp3615),
     sos_ok and cubic_ok and peak_ok and len(tree) == 65 and degen == [[3, 3, 3]])

# C
u_, w_ = sp.symbols("u v")
zc = (u_ ** 2 + w_ ** 2 + 1) / (u_ * w_)
xc, yc = u_ * zc, w_ * zc
on_S = sp.simplify(xc ** 2 + yc ** 2 + zc ** 2 - xc * yc * zc) == 0
FL = (u_ / (w_ ** 2 + 1), u_ * w_ / (w_ ** 2 + 1))
FR = (u_ * w_ / (u_ ** 2 + 1), w_ / (u_ ** 2 + 1))
def chart_of(T):
    a, b, c = T((xc, yc, zc))
    return (sp.simplify(a / c), sp.simplify(b / c))
T1 = lambda v: (v[2], v[1], v[1] * v[2] - v[0])
T2 = lambda v: (v[0], v[2], v[0] * v[2] - v[1])
corr = {}
for nT, T in (("T_1", T1), ("T_2", T2)):
    img = chart_of(T)
    corr[nT] = [nF for nF, F in (("F_L", FL), ("F_R", FR)) if all(sp.simplify(img[i] - F[i]) == 0 for i in range(2))]
jxy = sp.Matrix([xc, yc]).jacobian([u_, w_]).det()
omega_ok = sp.simplify(jxy / (2 * zc - xc * yc) + 1 / (u_ * w_)) == 0
def pull_ok(F):
    j = sp.Matrix(list(F)).jacobian([u_, w_]).det()
    return sp.simplify(j / (F[0] * F[1]) - 1 / (u_ * w_)) == 0
inv_ok = pull_ok(FL) and pull_ok(FR)
Lm, Rm_, Sm = sp.Matrix([[1, 1], [0, 1]]), sp.Matrix([[1, 0], [1, 1]]), sp.Matrix([[0, 1], [-1, 0]])
amph = all(Sm.inv() * (Lm ** m * Rm_ ** m) * Sm == (Lm ** m * Rm_ ** m).inv() for m in range(1, 6))
show("C the chart (u, v) = (x/z, y/z) lands on S_{kappa=-2}; which of F_L, F_R each of T_1, T_2 becomes; Omega = dx^dy/(2z - xy) "
     "= -du^dv/(uv); Omega invariant under F_L and F_R; S^-1 (L^m R^m) S = (L^m R^m)^-1 for m = 1..5",
     (bool(on_S), corr, bool(omega_ok), bool(inv_ok), bool(amph)),
     on_S and corr == {"T_1": ["F_L"], "T_2": ["F_R"]} and omega_ok and inv_ok and amph)

# D closed orbits in the chart, by a damped Newton on the whole cycle (every orbit point an unknown)
mp.mp.dps = 50
def Fs(c, z):
    u, v = z
    if c == "L":
        d = v * v + 1; return (u / d, u * v / d), v * v / d, ((1 / d, -2 * u * v / d ** 2), (v / d, u * (1 - v * v) / d ** 2))
    d = u * u + 1; return (u * v / d, v / d), 1 / d, ((v * (1 - u * u) / d ** 2, u / d), (-2 * u * v / d ** 2, 1 / d))
def DBW(w):
    return mp.im(mp.polylog(2, w)) + mp.arg(1 - w) * mp.log(abs(w))
def resid(st, zs):
    n = len(st); r = []
    for j in range(n):
        nz = Fs(st[j], zs[j])[0]; t_ = zs[(j + 1) % n]; r += [nz[0] - t_[0], nz[1] - t_[1]]
    return mp.matrix(r)
def cycle(word, zs, iters=60):
    st = list(reversed(word)); n = len(st); zs = [tuple(p) for p in zs]
    r = resid(st, zs); nr = mp.norm(r)
    for _ in range(iters):
        if nr < mp.mpf(10) ** (-mp.mp.dps + 6):
            break
        J_ = mp.zeros(2 * n, 2 * n)
        for j in range(n):
            jc = Fs(st[j], zs[j])[2]; k_ = (j + 1) % n
            for a in range(2):
                for b in range(2):
                    J_[2 * j + a, 2 * j + b] += jc[a][b]
                J_[2 * j + a, 2 * k_ + a] -= 1
        dx = mp.lu_solve(J_, -r); lam = mp.mpf(1)
        while lam > 1e-6:
            new = [(zs[j][0] + lam * dx[2 * j], zs[j][1] + lam * dx[2 * j + 1]) for j in range(n)]
            try:
                rn = resid(st, new); nn = mp.norm(rn)
            except ZeroDivisionError:
                nn = mp.inf
            if nn < nr:
                zs, r, nr = new, rn, nn; break
            lam /= 2
        else:
            raise ValueError("stalled")
    if nr > mp.mpf(10) ** (-mp.mp.dps + 10):
        raise ValueError("no convergence")
    return zs, [Fs(st[j], zs[j])[1] for j in range(n)], nr
import random as _rnd
def geometric_cycle(word, tries, seed):
    _rnd.seed(seed); best = None
    for _ in range(tries):
        pts = [(mp.mpc(_rnd.gauss(0, 1), _rnd.gauss(0, 1)), mp.mpc(_rnd.gauss(0, 1), _rnd.gauss(0, 1))) for _ in word]
        try:
            zs, ws, nr = cycle(word, pts, iters=50)
        except Exception:
            continue
        if all(mp.im(w) > 0 for w in ws):
            V = mp.fsum(DBW(w) for w in ws)
            if best is None or V > best[0] + mp.mpf(10) ** -30:
                best = (V, zs, ws, nr)
    return best
VS, zS, wS, nrS = geometric_cycle("LLRR", 60, 29)
want = [1 + 1j, (1 + 1j) / 2, 1j, (1 + 1j) / 2]
shape_dev = min(max(abs(wS[(j + s) % 4] - want[j]) for j in range(4)) for s in range(4))
cat_dev = abs(VS - 4 * mp.catalan)
# bronze: the fixed points of T_1^3 T_2^3 on S (F_L^3 F_R^3 in the chart), the trace of its 3 x 3 Jacobian minus 1 at each
Xs, Ys, Zv = sp.symbols("X Y Z")
mm = (Xs, Ys, Zv)
for _ in range(3):
    mm = T2(mm)
for _ in range(3):
    mm = T1(mm)
trJ = sp.lambdify((Xs, Ys, Zv), sum(sp.diff(sp.expand(mm[i]), (Xs, Ys, Zv)[i]) for i in range(3)), "mpmath")
fmap = sp.lambdify((Xs, Ys, Zv), [sp.expand(c) for c in mm], "mpmath")
_rnd.seed(11); fixed = []
for _ in range(800):
    pts = [(mp.mpc(_rnd.gauss(0, 1.2), _rnd.gauss(0, 1.2)), mp.mpc(_rnd.gauss(0, 1.2), _rnd.gauss(0, 1.2))) for _ in range(6)]
    try:
        zs, ws, nr = cycle("LLLRRR", pts, iters=50)
    except Exception:
        continue
    u0, v0 = zs[0]
    if abs(u0 * v0) < mp.mpf(10) ** -20:
        continue
    Z0 = (u0 * u0 + v0 * v0 + 1) / (u0 * v0); p0 = (u0 * Z0, v0 * Z0, Z0)
    if not any(sum(abs(a - b) for a, b in zip(p0, q_)) < mp.mpf(10) ** -20 for q_ in fixed):
        fixed.append(p0)
fixres = max(max(abs(a - b) for a, b in zip(fmap(*p0), p0)) for p0 in fixed)
traces = [trJ(*p0) - 1 for p0 in fixed]
distinct = []
for t_ in traces:
    if not any(abs(t_ - d_) < mp.mpf(10) ** -20 for d_ in distinct):
        distinct.append(t_)
nonint = [d_ for d_ in distinct if abs(mp.im(d_)) > 1e-20 or abs(mp.re(d_) - mp.nint(mp.re(d_))) > 1e-20]
mult = [sum(1 for t_ in traces if abs(t_ - d_) < mp.mpf(10) ** -20) for d_ in nonint]
poly = [1]
for d_ in nonint:
    poly = [a - d_ * b for a, b in zip(poly + [0], [0] + poly)]
coef = [int(mp.nint(mp.re(c))) for c in poly]
coef_dev = max(abs(c - k_) for c, k_ in zip(poly, coef))
umax = [d_ for d_ in nonint if abs(mp.im(d_)) < 1e-20 and 54 < mp.re(d_) < 55]
show("D the geometric LLRR cycle (damped Newton on the whole cycle): largest |w_j - (1 + i, (1 + i)/2, i, (1 + i)/2)| (up to a "
     "cyclic shift) and |V(LLRR) - 4 Catalan|; bronze: fixed points of T_1^3 T_2^3 found (largest map residual), their traces "
     "tr(dT) - 1 that are not integers with their multiplicities, the monic polynomial on those traces (rounded, largest "
     "distance to the integers), and its real root in (54, 55)",
     (tiny(shape_dev), tiny(cat_dev), len(fixed), tiny(fixres), mult, coef, tiny(coef_dev),
      [mp.nstr(mp.re(u0_), 12) for u0_ in umax]),
     shape_dev < mp.mpf(10) ** -30 and cat_dev < mp.mpf(10) ** -30 and coef == [1, -114, 4264, -58910, 192359] and len(umax) == 1)
sys.exit(0 if not CONTROL else (1 if not ok else 0))
