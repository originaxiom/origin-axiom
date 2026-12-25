#!/usr/bin/env python3
"""PLAN_5.md: five rules for the tick's strength. numpy, scipy. python3 strength.py"""
import itertools, numpy as np
from multiprocessing import Pool
from scipy.optimize import minimize, minimize_scalar, brentq
from pair import member, group, pair
from pair_bound import B, C
from below import commutant, g0
from below_exact import two, best
PI = np.pi; c15 = np.cos(PI / 12)
def HP(l, r, p): n = len(l); I = p * np.eye(n); return np.block([[l + l.conj().T, I], [I, r + r.conj().T]])
def search(a):
    p, n, s, seed = a; rng = np.random.default_rng(seed); out = []
    for ns in itertools.product(range(n + 1), repeat=3):
        if sum(ns) != n: continue
        for k in range(n + 1):
            if n > 1 and (max(ns) == n or k in (0, n)): continue
            f = lambda Q: -np.abs(np.linalg.eigvalsh(HP(*member(ns, k, Q), p))).max()
            r = min((minimize(f, rng.normal(size=2 * n * n), method="BFGS", options={"maxiter": 60, "gtol": 1e-7}) for _ in range(s)), key=lambda r: r.fun); out.append((-r.fun, n, ns, k, r.x))
    return max(out, key=lambda x: x[0])
def tight(p):                                               # the bound for every dimension, with P in place of T: <a, b> = <a', b'>
    Cs = np.array(C(1, 0)); Cs[:, 0, 2] += p; Cs[:, 2, 0] += p; Bs = np.array(B); M = lambda y: Cs + np.tensordot(y, Bs, 1)
    def fg(y, t):
        w, v = np.linalg.eigh(M(y)); m = w.max(); q = np.exp((w - m) / t); z = q.sum(); q /= z; rho = np.einsum("jak,jk,jbk->ab", v, q, v.conj()); return m + t * np.log(z), np.einsum("nab,ba->n", Bs, rho).real
    y = np.zeros(len(B)); b = 9.
    for t in np.geomspace(0.3, 1e-8, 40): y = minimize(fg, y, args=(t,), jac=True, method="BFGS", options={"maxiter": 600, "gtol": 1e-11}).x; b = min(b, 2 * np.linalg.eigvalsh(M(y)).max())
    return b
topP = lambda f, p: np.linalg.eigvalsh(HP(*two(f), p)).max()
if __name__ == "__main__":
    ps = (0.05, 0.1, 0.2, 0.3, 0.5, 1.0, 2.0)
    with Pool(4) as q: tb = q.map(tight, ps); sr = q.map(search, [(p, n, s, 5 + n) for p in ps for n, s in ((1, 1), (2, 6), (3, 3))], chunksize=1)
    print("C1: g = 1; the line is at %.6f" % g0)
    for i, p in enumerate(ps):
        x = np.linspace(0, PI, 1441); y = [topP(f, p) for f in x]; f = x[int(np.argmax(y))]
        print("C2, p = %.2f: the pair 2 cos 15 + p = %.6f; by member dimension %s; bound for every dimension %.6f; best angle in dimension 2 near %.3f deg" % (p, 2 * c15 + p, {r[1]: round(float(r[0]), 6) for r in sr[3 * i:3 * i + 3]}, tb[i], np.degrees(f)))
    print("C3: determinants of L and T: 1, -1; L is conjugate to L^-1 (by the mirror diag(1, -1)); T has trace 1 and T^-1 trace -1, so T is not conjugate to its inverse, and no automorphism of the group takes L to T")
    v = lambda g: best(g)[0][0] if g < g0 else 2 * c15 + 2 * g
    gs = np.concatenate([np.linspace(1e-3, g0, 60), np.linspace(g0 + 1e-3, 40, 4000)]); a = np.array([v(g) for g in gs])
    for nm, d in (("sqrt(1 + g^2)", np.sqrt(1 + gs ** 2)), ("1 + g", 1 + gs)):
        z = a / d; loc = [("max" if z[i] > z[i - 1] else "min", round(float(gs[i]), 3), round(float(z[i]), 5)) for i in range(1, len(gs) - 1) if (z[i] - z[i - 1]) * (z[i + 1] - z[i]) < 0]; print("C4, size %s: stationary points %s; at the ends %.5f, %.5f" % (nm, loc, z[0], z[-1]))
    print("    1/cos 15 = %.6f" % (1 / c15)); phi = (1 + 5 ** 0.5) / 2; print("C5: phi^-1 = %.4f, phi^-2 = %.4f; the line would need s = %.3f" % (1 / phi, phi ** -2, -np.log(g0) / np.log(phi)))
    # added after the first run: the two numbers read off a grid above
    cv = lambda p, h=1e-3: (topP(h, p) - 2 * topP(0, p) + topP(-h, p)) / h ** 2; p0 = brentq(cv, 0.3, 0.9); r = minimize_scalar(lambda g: best(g)[0][0] / (1 + g), bounds=(0.1, g0), method="bounded", options={"xatol": 1e-10})
    print("the line of C2: p0 = %.6f (pair above, structured below)" % p0); print("C4, size 1 + g: a minimum at g = %.6f, value %.6f, angle f = %.3f deg, below the line; the pair alone only rises, d/dg (2 cos 15 + 2g)/(1 + g) > 0: %s" % (r.x, r.fun, np.degrees(best(r.x)[0][1]), 2 - 2 * c15 > 0))
