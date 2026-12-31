"""M208: is the short way at rest a hill or a hollow? Counted from the energy itself, without the_short_way.py's turning point. The tube is cut into rings; its rim is held (length of the circle, round, weight).
Energy (2 kappa^2 = c = 1):  - 2 e^(4A) l at the way  - sum of e^(4A) [8 A' (l R)' + 2 l' R' + 12 A'^2 l R]  - sum of e^(4A) R / l^6,  as a function of the weights A and of the lengths l, R and the depth s.
First the place where it is level (from the solution), then the weights are solved for at each change of the lengths, and what is left is asked: in how many directions does it fall?   python3 hill_or_hollow.py"""
import numpy as np
from scipy.integrate import solve_ivp
def rest(Y):
    """the solution that is smooth at the way, l = 1 and A = 0 there"""
    def law(y, v): A, l, R, a, l1, R1 = v; H = 4 * a + l1 / l + R1 / R; g = l ** -7.; return [a, l1, R1, -g / 2 - a * H, l * (3 * g - l1 / l * H) + l1 * l1 / l, R * (-g / 2 - R1 / R * H) + R1 * R1 / R]
    e = 1e-5; r = solve_ivp(law, (e, Y), [-e * e / 8, 1 + .75 * e * e, e, -e / 4, 1.5 * e, 1.], method="DOP853", rtol=1e-12, atol=1e-14, dense_output=True); return lambda y: r.sol(np.maximum(y, e))
def energy(q, M, rim):
    A = np.concatenate([q[:M], [rim[0]]]); l = np.concatenate([q[M:2 * M], [rim[1]]]); R = np.concatenate([[0], q[2 * M:3 * M - 1], [rim[2]]]); s = q[3 * M - 1]; h = 1 / M; d = lambda f: (f[1:] - f[:-1]) / h
    out = -2 * np.exp(4 * A[0]) * l[0]
    for x, w in ((.5 - .5 / 3 ** .5, .5), (.5 + .5 / 3 ** .5, .5)):
        m = lambda f: f[:-1] * (1 - x) + f[1:] * x; a, L, r = m(A), m(l), m(R); A1, l1, R1 = d(A), d(l), d(R); out = out - w * h * (np.exp(4 * a) * ((8 * A1 * (l1 * r + L * R1) + 2 * l1 * R1 + 12 * A1 ** 2 * L * r) / s + s * r / L ** 6)).sum()
    return out
def slope(q, M, rim): e = 1e-30; return np.array([energy(q + 1j * e * np.eye(len(q))[k], M, rim).imag / e for k in range(len(q))])
def bend(q, M, rim): h = 1e-5; H = np.array([(slope(q + h * u, M, rim) - slope(q - h * u, M, rim)) / 2 / h for u in np.eye(len(q))]); return (H + H.T) / 2
def count(Y, M=24):
    v = rest(Y); y = np.linspace(0, Y, M + 1); A, l, R = v(y)[:3]; R[0] = 0; rim = (A[-1], l[-1], R[-1]); q = np.concatenate([A[:-1], l[:-1], R[1:-1], [Y]])
    for _ in range(12):
        g, H = slope(q, M, rim), bend(q, M, rim); dq = np.linalg.solve(H, -g); q = q + dq
        if np.abs(dq).max() < 1e-11: break
    H = bend(q, M, rim); a, b = slice(0, M), slice(M, None); left = H[b, b] - H[b, a] @ np.linalg.solve(H[a, a], H[a, b]); w = np.linalg.eigvalsh(left); return (np.linalg.eigvalsh(H[a, a]) > 0).sum(), (w < 0).sum(), np.sort(w)[:3], q[M]
for M in (16, 24):
    for Y in (.2, .4, .5, .56, .6, .65, .8, 1.2, 2.):
        up, down, w, l0 = count(Y, M); print("%d rings, tube of radius %.2f: weights with the wrong sign to rise %d, directions of the lengths in which it falls: %d (least three %s); the way is %.4f long" % (M, Y, up, down, " ".join("%+.3g" % x for x in w), l0), flush=True)
