"""M207. A history at rest beside four flat directions: ds2 = e^(2A(y)) (four) + g_ij(y) dy dy, by Einstein's law in all seven with a constant and with what goes round. One motion is always open:
       g_ij -> g_ij (1 + 2 u e),  A -> A - (3/2) u e,   e = e^(-2A(y)),  u small and slow in the four.
(1) it keeps the laws that hold at each time, G_mu_nu off the diagonal and G_mu_i (by symbols, for lengths that go with one direction of the history);
(2) the bend of the energy along it, without the answer of what goes round to its own change, is  80 X - 33 r - 8 t,  X, r, t = the sums over the history of the slope of A squared, of the energy and of the trace of the
    stresses of what goes round, each with the plain volume (by numbers, for weights and lengths by lot; r and t from Einstein's law).      python3 one_motion.py      --control: e left out of the motion"""
import sys
import numpy as np
import sympy as sp
BAD = "--control" in sys.argv
# (1) coordinates: t, x (two of the four), y (of the history), and the other directions flat with weights
t, x, z1, z2, y, y2, y3, eps = sp.symbols("t x z1 z2 y y2 y3 epsilon"); A, b1, b2, b3 = [sp.Function(n)(y) for n in ("A", "b1", "b2", "b3")]; u = sp.Function("u")(t, x); e = 1 if BAD else sp.exp(-2 * A); X = [t, x, z1, z2, y, y2, y3]
four, his = sp.exp(2 * A) * (1 - 3 * eps * u * e), [sp.exp(2 * b) * (1 + 2 * eps * u * e) for b in (b1, b2, b3)]; g = sp.diag(-four, four, four, four, *his); gi = sp.diag(*[1 / g[i, i] for i in range(7)])
G = [[[sum(gi[a, a] * (sp.diff(g[a, b], X[c]) + sp.diff(g[a, c], X[b]) - sp.diff(g[b, c], X[a])) for _ in (0,)) / 2 for c in range(7)] for b in range(7)] for a in range(7)]
def ricci(b, c): return sum(sp.diff(G[a][b][c], X[a]) - sp.diff(G[a][b][a], X[c]) + sum(G[a][a][d] * G[d][b][c] - G[a][c][d] * G[d][b][a] for d in range(7)) for a in range(7))
first = lambda q: sp.simplify(sp.diff(q, eps).subs(eps, 0)); tx, ty = first(ricci(0, 1)), first(ricci(0, 4)); print("(1) to first order in the motion: R_tx = %s, R_ty = %s" % (tx, ty))
# (2) by numbers
rng = np.random.default_rng(2); n = 96; Y = np.arange(n) * 2 * np.pi / n; k = np.fft.fftfreq(n, 1 / n) * 1j; d = lambda f: np.fft.ifft(k * np.fft.fft(f)).real; wave = lambda s: sum(rng.normal() * s / (1 + m) * np.cos(m * Y + rng.uniform(0, 7)) for m in range(1, 5)); mean = lambda f: f.mean() * 2 * np.pi; worst = 0.
def energy(A, B, La):
    """-(the sum over the history of e^(4A) (R + 12 slope of A squared)) + La times the weighted volume; R of dy2 e^(2 B0) + e^(2 B1) dy2 + e^(2 B2) dy3"""
    N, p, q = B; s = np.exp(-N); D = lambda f: s * d(f); H = D(p) + D(q); R = -2 * D(H) - H ** 2 - D(p) ** 2 - D(q) ** 2; vol = np.exp(N + p + q); return -mean(vol * np.exp(4 * A) * (R + 12 * D(A) ** 2)) + La * mean(vol * np.exp(4 * A)), R, vol
for _ in range(12):
    A0, B0, La = wave(.5), [wave(.4) for _ in range(3)], rng.normal(); E = 1 if BAD else np.exp(-2 * A0); V = lambda h: energy(A0 - 1.5 * h * E, [b + np.log(1 + 2 * h * E) / 2 for b in B0], La)[0]; h = 2e-3
    second = (-V(2 * h) + 16 * V(h) - 30 * V(0) + 16 * V(-h) - V(-2 * h)) / (12 * h * h); _, R, vol = energy(A0, B0, La); s = np.exp(-B0[0]); lap = lambda f: d(vol * s * s * d(f)) / vol; sl = (s * d(A0)) ** 2; w = np.exp(4 * A0)
    # Einstein's law, turned round: what energy r and what trace t has to be there; from the change of the energy with A and with a common length
    r = (R + 12 * sl) - 6 * d(vol * w * s * s * d(A0)) / vol / w - La; tau = -(R + 12 * sl) + 4 * lap(w) / w + 3 * La; first_ = lambda f, q: None
    # the energy's second change along the motion holds the first change too, for the motion is no straight one: at rest that is made good by what goes round, so it is taken off
    P = vol * w; psi2, phi2 = -2 * E ** 2 * np.ones(n), 0 * Y; bend = second - mean(P * (-4 * r) * phi2 + P * tau * psi2)
    want = 80 * mean(vol * sl) - 33 * mean(vol * r) - 8 * mean(vol * tau); worst = max(worst, abs(bend / want - 1))
print("(2) twelve histories by lot: the bend against 80 X - 33 r - 8 t, worst part by which they differ: %.1e" % worst); sys.exit(0 if tx == ty == 0 and worst < 1e-4 else 1)
