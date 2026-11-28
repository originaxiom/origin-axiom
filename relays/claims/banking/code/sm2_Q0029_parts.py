#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): an independent recomputation for card Q0029, from its definitions. numpy, sympy, mpmath and the
standard library.

    python3 relays/claims/banking/code/sm2_Q0029_parts.py            # parts 1 to 4 (the step ratios are not recomputed)
    python3 relays/claims/banking/code/sm2_Q0029_parts.py --control  # the Weil pairing tested at r = 1 against r = 2 mixed:
                                                                     # the mod-4 dichotomy must not come out

1. The Weil register rho_{N,1} as the card defines it (numpy, double precision): the relations; [W+, W-] = 0; [W6, C3] = 0;
   W- = W+^dagger; the dimensions d_q; the q = 1, 2 pairing for p in {3..23}; tr C3 and (d_0, d_1, d_2) at N = 3^k, k <= 5;
   my characteristic polynomials of W6 on H_q against the card's 18 closed forms (their coefficients).
2. The Jacobian of W_{6,tr} = sum_j C^j (L + R) C^-j symbolically: det(t - J) against (t - 2)(t - 2 - s)^2 - 4xyz, the SOS form;
   the sorted positive Markoff triples to depth 7 and those where J has a repeated eigenvalue.
3. Silver: the closed orbits of LLRR under F_L, F_R (word acting right to left), found by Newton from many starts; the one with
   all Im w_j > 0; its shapes and V = sum D_BW(w_j) against 4 Catalan. Golden LR likewise, against the figure-eight's volume.
4. Bronze: at each of the 8 roots z of the card's fac_8, the fixed point of T_1^3 o T_2^3 on x^2 + y^2 + z^2 = xyz with that z
   (Newton in x, y), and tr(dT/d(x,y,z)) - 1 there,
   against u^4 - 114u^3 + 4264u^2 - 58910u + 192359; its real root in (54, 55).
"""
import cmath, itertools, sys
import numpy as np
import sympy as sp
import mpmath as mp

CONTROL = "--control" in sys.argv
out = {}

# ---------------- 1. the Weil register
def weil(N, r=1):
    inv2 = (N + 1) // 2
    z = lambda k: cmath.exp(2j * cmath.pi * (k % N) / N)
    Lm = np.diag([z(r * inv2 * j * j) for j in range(N)])
    G = sum(z(-r * inv2 * b * b) for b in range(N))
    S = np.array([[z(r * a * c) for c in range(N)] for a in range(N)]) / G
    D = lambda A: A.conj().T
    R = S @ D(Lm) @ D(S)
    Cw = Lm @ D(R)
    C3 = D(S) @ D(Lm)
    Ci = np.linalg.inv(Cw)
    Wp = sum(np.linalg.matrix_power(Cw, j) @ Lm @ np.linalg.matrix_power(Ci, j) for j in range(3))
    Wm = sum(np.linalg.matrix_power(Cw, j) @ R @ np.linalg.matrix_power(Ci, j) for j in range(3))
    X = np.roll(np.eye(N), -1, axis=0)                      # (X psi)_j = psi_{j+1}
    Z = np.diag([z(r * j) for j in range(N)])
    I = np.eye(N)
    rel = max(np.abs(X @ Z - z(r) * Z @ X).max(), np.abs(S @ D(S) - I).max(),
              np.abs(Lm @ S @ Lm - S @ D(Lm) @ S).max(), np.abs(np.linalg.matrix_power(C3, 3) - I).max(),
              np.abs(Wp @ Wm - Wm @ Wp).max(), np.abs((Wp + Wm) @ C3 - C3 @ (Wp + Wm)).max(), np.abs(Wm - D(Wp)).max(),
              np.abs(S @ S - C3 @ np.linalg.inv(Cw)).max())
    return Wp + Wm, C3, rel

w3 = cmath.exp(2j * cmath.pi / 3)
def sectors(W6, C3):
    res = {}
    for q in range(3):
        P = sum(w3 ** (-q * j) * np.linalg.matrix_power(C3, j) for j in range(3)) / 3
        U, sv, _ = np.linalg.svd(P)
        B = U[:, sv > 0.5]
        res[q] = np.sort(np.linalg.eigvalsh(B.conj().T @ W6 @ B)) if B.shape[1] else np.array([])
    return res

worst_rel = 0.0; paired, split = [], []
for p in (3, 5, 7, 11, 13, 17, 19, 23):
    W6, C3, rel = weil(p, 1)
    worst_rel = max(worst_rel, rel)
    sec = sectors(W6, C3)
    if CONTROL:                                                  # q = 1 at r = 1 against q = 2 at r = 2
        sec2 = sectors(*weil(p, 2)[:2]); sec = {1: sec[1], 2: sec2[1]}
    same = len(sec[1]) == len(sec[2]) and np.allclose(sec[1], sec[2], atol=1e-9)
    (paired if same else split).append(p)
print("1. Weil relations, [W+, W-], [W6, C3], W- = W+^dagger, S^2 = C3 C_omega^-1 at p = 3..23: worst residual %.1e" % worst_rel)
print("DECISIVE: q = 1 and q = 2 iso-spectral on W6 at r = 1 for p in %s; split for p in %s" % (paired, split))
ok1 = paired == [5, 13, 17] and split == [3, 7, 11, 19, 23] and worst_rel < 1e-9
tr3, dims3 = [], []
for k in range(1, 6):
    N = 3 ** k
    W6, C3, rel = weil(N, 1)
    ev = np.linalg.eigvals(C3)
    d = [int(np.sum(np.abs(ev - w3 ** q) < 1e-6)) for q in range(3)]
    tr3.append(np.trace(C3)); dims3.append(d)
okk = all(abs(t - 1j * 3 ** 0.5) < 1e-8 for t in tr3) and all(d == [3 ** (k - 1), 3 ** (k - 1) + 1, 3 ** (k - 1) - 1]
                                                             for k, d in zip(range(1, 6), dims3))
print("   N = 3^k, k = 1..5: tr C3 = %s; (d_0, d_1, d_2) = %s" % (["%.6f%+.6fi" % (t.real, t.imag) for t in tr3], dims3))
r5, r21 = 5 ** 0.5, 21 ** 0.5
X = sp.symbols("x")
s5, s21 = sp.sqrt(5), sp.sqrt(21)
closed = {
    (3, 0): X, (3, 1): X**2 - 9, (3, 2): sp.Integer(1),
    (5, 0): X + 2*s5, (5, 1): (X - (3 - s5)/2)*(X + (3 + 3*s5)/2), (5, 2): (X - (3 - s5)/2)*(X + (3 + 3*s5)/2),
    (7, 0): X**2*(X + 4), (7, 1): X**2 - 2*X + (-9 + s21)/2, (7, 2): X**2 - 2*X + (-9 - s21)/2,
    (9, 0): X*(X - 4)*(X - 6), (9, 1): (X**2 - X - 3)*(X**2 - 3*X - 9), (9, 2): (X - 1)*(X - 3),
    (15, 0): X**3*(X - s5 + 1)*(X + s5 + 3),
    (15, 1): (X - (3 + s5)/2)*(X - (3 - 3*s5)/2)*(X**2 - (21 - 3*s5)/2)*(X**2 + (1 - s5)*X - (3 + 3*s5)/2),
    (15, 2): (X + s5)*(X - (1 - s5)/2)*(X**2 - ((3 + 3*s5)/2)*X - (3 - 3*s5)/2),
    (27, 0): X**5*(X**4 - 24*X**2 - 16*X + 48), (27, 1): X**2*(X**8 - 30*X**6 - 10*X**5 + 300*X**4 + 126*X**3 - 1179*X**2 - 324*X + 1620),
    (27, 2): X**8 - 27*X**6 + 14*X**5 + 174*X**4 - 180*X**3 - 171*X**2 + 270*X - 81}
bad_closed = []
for N in (3, 5, 7, 9, 15, 27):
    sec = sectors(*weil(N, 1)[:2])
    for q in range(3):
        poly = sp.Poly(sp.expand(closed[(N, q)]), X)
        want = np.array([complex(sp.N(c, 30)) for c in poly.all_coeffs()])      # the card's coefficients
        mine = np.poly(sec[q]) if len(sec[q]) else np.array([1.0])            # my characteristic polynomial's
        if len(want) != len(mine) or not np.allclose(want, mine, atol=1e-7 * max(1, np.abs(want).max())):
            bad_closed.append((N, q, len(sec[q]), poly.degree()))
print("DECISIVE: Weil: dichotomy %s; chiral index +2 with tr C3 = i sqrt(3) at k = 1..5 %s; 18 closed forms agree %s %s"
      % (ok1, okk, not bad_closed, bad_closed))
out["weil"] = ok1 and okk and not bad_closed

# ---------------- 2. the Jacobian cubic
x, y, zz, t = sp.symbols("x y z t")
Ltr = lambda v: (v[0], v[2], v[0]*v[2] - v[1]); Rtr = lambda v: (v[2], v[1], v[1]*v[2] - v[0])
Ctr = lambda v: (v[1], v[2], v[0]); Cinv = lambda v: (v[2], v[0], v[1])
def conj(f, j):
    def g(v):
        for _ in range(j): v = Cinv(v)
        v = f(v)
        for _ in range(j): v = Ctr(v)
        return v
    return g
W6 = [0, 0, 0]
for j in range(3):
    for f in (Ltr, Rtr):
        w = conj(f, j)((x, y, zz)); W6 = [a + b for a, b in zip(W6, w)]
J = sp.Matrix(W6).jacobian([x, y, zz])
cp = sp.expand((t * sp.eye(3) - J).det())
target = sp.expand((t - 2) * (t - 2 - (x + y + zz)) ** 2 - 4 * x * y * zz)
cubic_ok = sp.simplify(cp - target) == 0
v1, v2, v3 = sp.symbols("v1 v2 v3")
Dm = sp.diag(sp.sqrt(x), sp.sqrt(y), sp.sqrt(zz)); vv = sp.Matrix([v1, v2, v3])
quad = sp.expand((vv.T * Dm.inv() * (J - 2 * sp.eye(3)) * Dm * vv)[0])
sos = sp.expand((sp.sqrt(y)*v1 + sp.sqrt(x)*v2)**2 + (sp.sqrt(zz)*v1 + sp.sqrt(x)*v3)**2 + (sp.sqrt(zz)*v2 + sp.sqrt(y)*v3)**2)
sos_ok = sp.simplify(quad - sos) == 0
seen, layer = {(3, 3, 3)}, [(3, 3, 3)]
for _ in range(7):
    nxt = []
    for (a, b, c) in layer:
        for u in ((b*c - a, b, c), (a, a*c - b, c), (a, b, a*b - c)):
            s = tuple(sorted(u))
            if min(s) >= 3 and s not in seen: seen.add(s); nxt.append(s)
    layer = nxt
trip = sorted(seen)
degen = []
for tr_ in trip:
    pol = sp.Poly(target.subs({x: tr_[0], y: tr_[1], zz: tr_[2]}), t)
    if sp.discriminant(pol) == 0: degen.append(list(tr_))
print("DECISIVE: Jacobian: det(t - J) identity %s, SOS form %s; triples to depth 7: %d; repeated eigenvalue at %s"
      % (cubic_ok, sos_ok, len(trip), degen))
out["jac"] = cubic_ok and sos_ok and len(trip) == 65 and degen == [[3, 3, 3]]

# ---------------- 3. Silver and Golden volumes
mp.mp.dps = 60
FL = lambda u, v: (u / (v*v + 1), u * v / (v*v + 1)); wL = lambda u, v: v*v / (v*v + 1)
FR = lambda u, v: (u * v / (u*u + 1), v / (u*u + 1)); wR = lambda u, v: 1 / (u*u + 1)
MAP = {"L": (FL, wL), "R": (FR, wR)}
def orbit(word, z0):
    zs, ws = [z0], []
    for c in reversed(word):
        F, w = MAP[c]; u, v = zs[-1]
        ws.append(w(u, v)); zs.append(F(u, v))
    return zs, ws
def DBW(w): return mp.im(mp.polylog(2, w)) + mp.arg(1 - w) * mp.log(abs(w))
def closed_orbits(word, starts=400, seed=1):
    import random
    rnd = random.Random(seed); found = []
    for _ in range(starts):
        z0 = (mp.mpc(rnd.uniform(-2, 2), rnd.uniform(-2, 2)), mp.mpc(rnd.uniform(-2, 2), rnd.uniform(-2, 2)))
        try:
            sol = mp.findroot(lambda a, b: [orbit(word, (a, b))[0][-1][0] - a, orbit(word, (a, b))[0][-1][1] - b], z0)
        except Exception:
            continue
        s = (sol[0], sol[1])
        if abs(s[0]) < 1e-8 or abs(s[1]) < 1e-8 or abs(s[0]) > 1e8: continue
        if not any(abs(s[0] - f[0]) + abs(s[1] - f[1]) < 1e-20 for f in found): found.append(s)
    return found
def geometric(word):
    best = []
    for s in closed_orbits(word):
        zs, ws = orbit(word, s)
        if all(mp.im(w) > 0 for w in ws): best.append((ws, sum(DBW(w) for w in ws)))
    return best
sil = geometric("LLRR")
gold = geometric("LR")
cat = mp.catalan
sil_ok = bool(sil) and all(abs(V - 4 * cat) < mp.mpf("1e-30") for _, V in sil)
exp = [1 + 1j, (1 + 1j) / 2, 1j, (1 + 1j) / 2]
shapes_ok = any(all(abs(complex(w) - e) < 1e-25 for w, e in zip(ws[k:] + ws[:k], exp)) for ws, _ in sil for k in range(4))
print("   Silver LLRR: geometric closed orbits %d; V - 4 Catalan = %s; shapes (1+i, (1+i)/2, i, (1+i)/2) up to rotation %s"
      % (len(sil), [mp.nstr(V - 4 * cat, 3) for _, V in sil], shapes_ok))
print("   Golden LR: geometric closed orbits %d; V = %s (the figure-eight knot's 2.0298832128...)"
      % (len(gold), [mp.nstr(V, 15) for _, V in gold]))
out["silver"] = sil_ok and shapes_ok

# ---------------- 4. Bronze
def T1(v): return (v[2], v[1], v[1]*v[2] - v[0])
def T2(v): return (v[0], v[2], v[0]*v[2] - v[1])
def T(v):
    for _ in range(3): v = T2(v)
    for _ in range(3): v = T1(v)
    return v
xs = sp.Matrix(T((x, y, zz))); JT = xs.jacobian([x, y, zz]); trJ = sp.lambdify((x, y, zz), JT.trace(), "mpmath")
# the card's component: the 8 roots z of fac_8; at each, the fixed point (x, y) found by Newton from many starts
fac8 = [1, -1, 6, -5, 21, 15, 7, -3, 3]
import random
rnd = random.Random(11); uvals = []
for zr in mp.polyroots(fac8, maxsteps=200, extraprec=200):
    got = None
    for _ in range(3000):
        sc = rnd.choice([0.5, 2, 5])
        x0 = (mp.mpc(rnd.gauss(0, sc), rnd.gauss(0, sc)), mp.mpc(rnd.gauss(0, sc), rnd.gauss(0, sc)))
        try:
            sol = mp.findroot(lambda a, b: [T((a, b, zr))[0] - a, T((a, b, zr))[1] - b], x0, tol=mp.mpf(10) ** -40)
        except Exception:
            continue
        P3 = (sol[0], sol[1], zr)
        if abs(P3[0] ** 2 + P3[1] ** 2 + zr ** 2 - P3[0] * P3[1] * zr) < 1e-30 and \
           max(abs(a - b) for a, b in zip(T(P3), P3)) < 1e-30:
            got = P3; break
    if got is None: uvals.append(None); continue
    uvals.append(trJ(*got) - 1)
fps = uvals
q4 = lambda u: u**4 - 114*u**3 + 4264*u**2 - 58910*u + 192359
on_quartic = all(u is not None and abs(q4(u)) < mp.mpf("1e-20") * max(1, abs(u)) ** 4 for u in uvals)
distinct = []
for u in uvals:
    if u is not None and not any(abs(u - w) < 1e-20 for w in distinct): distinct.append(u)
real_roots = sorted(mp.re(r) for r in mp.polyroots([1, -114, 4264, -58910, 192359], maxsteps=200) if abs(mp.im(r)) < 1e-20)
umax = [r for r in real_roots if 54 < r < 55]
print("   Bronze: roots of fac_8 with a fixed point of T_1^3 T_2^3 found %d of 8; distinct tr - 1 values %d: %s; all on the "
      "quartic %s; its real root in (54, 55): %s" % (sum(u is not None for u in uvals), len(distinct),
      [mp.nstr(mp.chop(u, 1e-20), 12) for u in distinct], on_quartic, [mp.nstr(r, 15) for r in umax]))
out["bronze"] = on_quartic and len(distinct) == 4 and len(umax) == 1
print("DECISIVE: Silver V = 4 Catalan with the card's shapes %s; Bronze trace values on the card's quartic %s"
      % (out["silver"], out["bronze"]))
ok = all(out.values()) and not CONTROL
print("RESULT: parts 1 to 4 %s" % ("hold" if ok else "do not all come out"))
sys.exit(0 if ok else 1)
