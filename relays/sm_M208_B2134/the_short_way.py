"""M208, question 2: a short way round at rest, by itself, everything solved: ds2 = e^(2A) (four) + dy2 + l(y)^2 dz2 + R(y)^2 dtheta2, z once round; what goes round is - c / l^7 for the energy, as a circle of length l gives it
for fields without length. Units 2 kappa^2 = 1, c = 1; the constant F and the curving left out near the way. With a = A', p = l'/l, q = R'/R, H = 4 a + p + q:
   a' + a H = q' + q H = - 1/(2 l^7),   p' + p H = 3 / l^7,   H H - (4 a a + p p + q q) = 1/l^7;    smooth at y = 0: R = y, a = p = 0, l = l0.
All l0 give one and the same solution, with y counted in l0^(7/2).  python3 the_short_way.py"""
import numpy as np
from scipy.integrate import solve_ivp
def law(x, v):
    A, l, lnR, a, p, q = v; H = 4 * a + p + q; g = l ** -7.; return [y_ * x_ for y_, x_ in zip((a, p * l, q, -g / 2 - a * H, 3 * g - p * H, -g / 2 - q * H), [np.exp(x)] * 6)]
y0 = 1e-4; a0 = -y0 / 4; p0 = 1.5 * y0; q2 = lambda: (-.5 - 4 * (-.25) - 1.5) / 3                                              # q = 1/y + q2 y: q' + q H at first order
v0 = [-y0 ** 2 / 8, 1 + .75 * y0 ** 2, np.log(y0) + q2() * y0 ** 2 / 2, a0, p0, 1 / y0 + q2() * y0]; s = solve_ivp(law, (np.log(y0), np.log(1e9)), v0, method="DOP853", rtol=1e-12, atol=1e-14, dense_output=True)
for y in (.1, 1, 3, 10, 100, 1e4, 1e6, 1e8): A, l, lnR, a, p, q = s.sol(np.log(y)); H = 4 * a + p + q; print("y = %-8g e^(2A) = %.4f  l = %-9.4g y A' = %+.4f  y l'/l = %+.4f  y R'/R = %+.4f  constraint %.0e" % (y, np.exp(2 * A), l, a * y, p * y, q * y, (H * H - 4 * a * a - p * p - q * q) * l ** 7 - 1))
A, l, lnR, a, p, q = s.y[:, -1]; y = np.exp(s.t[-1]); H = 4 * a + p + q; al, be, ga = a / H, p / H, q / H; print("far out: A' : l'/l : R'/R as %.5f : %.5f : %.5f of 1/y (4 a + p + q = %.6f, squares %.6f)" % (al, be, ga, 4 * al + be + ga, 4 * al ** 2 + be ** 2 + ga ** 2))
print("l grows as y^%.4f; two sevenths are %.4f; so at a fixed place far out l goes as l0^%.4f" % (be, 2 / 7, 1 - 3.5 * be))
x = np.linspace(np.log(y0), np.log(1e9), 200001); A, l, lnR, a, p, q = s.sol(x); y = np.exp(x); vol = l * np.exp(lnR); cum = lambda f: np.concatenate([[0], np.cumsum((f[1:] + f[:-1]) / 2 * np.diff(x))]); r_ = cum(vol / l ** 7 * y); X = cum(vol * a * a * y)
for at in (1, 3, 10, 30, 100, 1e3, 1e4): i = np.searchsorted(x, np.log(at)); print("out to y = %-6g the bend along my motion, 80 X - 35 [r], in parts of 35 [r]: %+.3f" % (at, 80 * X[i] / (35 * r_[i]) - 1))
# is it a hill or a hollow? The solutions that are smooth at the way are one for each l0. Hold the circle B and the round D of a tube at its outer rim: the rest inside loses its hold where two neighbours have the same B and D,
# J = d(ln B, ln D)/d(ln l0, ln y) = 0. By the scaling J = y R'/R - (7/2) y l'/l.
J = lambda y: (lambda v: v[5] * y - 3.5 * v[4] * y)(s.sol(np.log(y))); lo, hi = .1, 3.
for _ in range(60): mid = (lo + hi) / 2; lo, hi = (mid, hi) if J(mid) > 0 else (lo, mid)
print("J is above nought near the way and below nought from y = %.4f l0^(7/2) on (far out %.4f = - 12/11)" % (lo, 9 / 11 - 3.5 * 6 / 11)); f = lambda at: (lambda i: 80 * X[i] / (35 * r_[i]) - 1)(np.searchsorted(x, np.log(at))); lo, hi = 10., 1000.
for _ in range(60): mid = (lo * hi) ** .5; lo, hi = (mid, hi) if f(mid) < 0 else (lo, mid)
print("my motion of M207 is closed for a tube wider than y = %.1f l0^(7/2)" % lo)
# the same in a room that is evenly curved (radius 1) by a push that is alike everywhere and stays as it is: 2 is added to the laws of l and R and to the constraint
def tube(l0, Y, c=1.):
    def law(y, v): A, l, lnR, a, p, q = v; H = 4 * a + p + q; g = c * l ** -7.; return [a, p * l, q, -g / 2 - a * H, 3 * g + 2 - p * H, -g / 2 + 2 - q * H]
    e = min(1e-3, 1e-3 * l0 ** 3.5); g = c * l0 ** -7.; a1, p1 = -g / 4, (3 * g + 2) / 2; q1 = (-g / 2 + 2 - 4 * a1 - p1) / 3; v0 = [a1 * e * e / 2, l0 * (1 + p1 * e * e / 2), np.log(e) + q1 * e * e / 2, a1 * e, p1 * e, 1 / e + q1 * e]; r = solve_ivp(law, (e, Y), v0, method="DOP853", rtol=1e-11, atol=1e-13); return r.y[:, -1]
def J2(l0, Y): h = 1e-4; u, w = tube(l0 * (1 + h), Y), tube(l0 * (1 - h), Y); v = tube(l0, Y); dB, dD = (np.log(u[1]) - np.log(w[1])) / 2 / h, (u[2] - w[2]) / 2 / h; return dB * v[5] - v[4] * dD
for Y in (.5, 1., 1.5, 2., 3.):
    lo, hi = .3, 3.
    for _ in range(40): mid = (lo + hi) / 2; lo, hi = (mid, hi) if J2(mid, Y) < 0 else (lo, mid)
    print("evenly curved, a tube of radius %.1f: a way shorter than %.3f c^(1/7) has lost its hold" % (Y, lo))
