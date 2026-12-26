"""M132: Liouville's equation on pairs of ends, with a gap size that is continuous and nothing more. Three things, each two-sided.
1. Any two rough boundary lines: solve the box rule  D(s,t) - D(s,t0) - D(s0,t) + D(s0,t0) = - k int int e^D  by the closed form of the page (no derivative of D is ever taken), and check the rule itself on boxes.
2. The same solution is F'(s) G'(t) / (k/2 (F(s) - G(t))^2) with F and G made from the two lines: the cross ratio of F and G gives back the crowd between two pieces of the edge.
3. Not every positive e^D does it: the same with one place changed, and with the exponent of the crowd other than that of the size.          python3 only_continuous.py"""
import sys
import numpy as np
rng = np.random.default_rng(5); n = 4000; k = 2.0
def rough(x, h=.35):
    """a line that is continuous and has a slope nowhere (Weierstrass), Hoelder with h"""
    a = rng.uniform(0, 2 * np.pi, 22); return .35 * sum(2. ** (-h * j) * np.cos(2 ** j * 2 * np.pi * x + a[j]) for j in range(22))
s, t = np.linspace(0, 1, n + 1), np.linspace(0, 1, n + 1); ds = s[1]; mid = lambda f: (f[1:] + f[:-1]) / 2; run = lambda f: np.concatenate([[0], np.cumsum(mid(f)) * ds])
f, g = rough(s), rough(t); g = g - g[0] + f[0]                                                                          # D on the line t = 0 and on the line s = 0; the same in the corner
# the page's way: with sigma = int e^f ds, J(s,t) = int_0^t e^(D(s,t') - D(s,0)) dt' obeys dJ/dsigma = - (k/2) J^2, so J = 1 / ((k/2) sigma + 1/J0(t)), J0 = int e^(g - g(0))
sig, J0 = run(np.exp(f)), run(np.exp(g - g[0])); J = lambda i, j: J0[j] / (1 + k / 2 * sig[i] * J0[j]); D = lambda i, j: f[i] + (g[j] - g[0]) - 2 * np.log(1 + k / 2 * sig[i] * J0[j])
I = np.arange(0, n + 1); E = np.exp(D(I[:, None], I[None, :]))
def crowd(a, b, c, d, E=E): q = E[a:b + 1, c:d + 1]; w = lambda m: np.r_[.5, np.ones(m - 1), .5]; return (w(b - a) @ q @ w(d - c)) * ds * ds
box = lambda a, b, c, d, D=D: D(b, d) - D(a, d) - D(b, c) + D(a, c)
boxes = [np.sort(rng.integers(0, n + 1, 2)).tolist() + np.sort(rng.integers(0, n + 1, 2)).tolist() for _ in range(400)]; boxes = [b for b in boxes if b[1] - b[0] > 200 and b[3] - b[2] > 200]
one = max(abs(box(*b) + k * crowd(*b)) / (k * crowd(*b)) for b in boxes); print("1. the box rule on %d boxes, two lines with a slope nowhere: off by at most %.1e of itself (steps of 1/%d)" % (len(boxes), one, n))
F = k / 2 * sig; G = -1 / np.where(J0 > 0, J0, np.nan); cr = lambda a, b, c, d: np.log((F[b] - G[d]) * (F[a] - G[c]) / ((F[a] - G[d]) * (F[b] - G[c]))); boxes2 = [b for b in boxes if b[2] > 50]; two = max(abs(cr(*b) - k / 2 * crowd(*b)) / (k / 2 * crowd(*b)) for b in boxes2); print("2. the logarithm of the cross ratio of F and G against k/2 times the crowd between the two pieces: off by at most %.1e" % two)
grow = [np.abs(np.diff(f[::m])).max() / (m * ds) for m in (400, 100, 25, 5, 1)]; print("   and the line has no slope: its steepest piece, for pieces 400, 100, 25, 5 and 1 steps long: " + ", ".join("%.0f" % x for x in grow))
E2 = E * (1 + .1 * np.exp(-((s[:, None] - .5) ** 2 + (t[None] - .5) ** 2) / .02)); D2 = lambda a, b: np.log(E2[a, b]); three = max(abs(box(*b, D=D2) + k * crowd(*b, E=E2)) / (k * crowd(*b, E=E2)) for b in boxes); E3 = E ** 1.1; four = max(abs(box(*b) * 1.0 + k * crowd(*b, E=E3) * crowd(0, n, 0, n) / crowd(0, n, 0, n, E=E3)) / (k * crowd(*b)) for b in boxes); print("3. one place a tenth larger: off by up to %.2f; the crowd by another power of the size, e^(1.1 D): off by up to %.2f" % (three, four))
sys.exit(0 if one < 3e-3 and two < 3e-3 and three > .05 and four > .02 else 1)
