"""EXPECT_OVER_A_DISTANCE.md. What binds goes over a distance as a bell curve e^-(z z / 4), in seven directions; matter has a twist. How does the strength that a pair needs go with the twist?
python3 over_a_distance.py trial [w ...]        by hand's formula: the solution without twist, and the lower bound C_t for 1/strength = (1 + C B B) / strength without
python3 over_a_distance.py exact w B ...        the pairing problem itself in a field B that twists about one line (Landau's levels), nothing left out; w = spinless: a pair of things without spin (control)
python3 over_a_distance.py edge                 up to which weight the two stand alone, for a bell curve and for the force's own wave stopped at L"""
import sys
import numpy as np
from scipy.special import eval_genlaguerre, eval_laguerre, ive, roots_laguerre, roots_legendre
def ring(d, l, p, wp):
    """what a bell curve does to a wave with the turning l in d directions, on the places p with the weights wp"""
    P, K = np.meshgrid(p, p, indexing="ij"); return 2 * (P * K) ** (1 - d / 2) * ive(d / 2 - 1 + l, 2 * P * K) * np.exp(-(P - K) ** 2) * K ** (d - 1) * wp
def places(n, top): x, w = roots_legendre(n); return (x + 1) * top / 2, w * top / 2
def flat(n=60, top=7.):
    p, wp = places(n, top); A = ring(7, 0, p, wp); w, v = np.linalg.eig(A / p ** 2); i = int(np.argmax(w.real)); m = np.abs(v[:, i].real); return w[i].real, p, wp, m / m[0]
def parts(n=4000):
    """the solution without twist as a sum of e^-(t p p): the share psi(t), 0 < t < 1"""
    t = (np.arange(n) + .5) / n; psi = np.ones(n); mu = 0
    for _ in range(400):
        P = np.concatenate([[0], np.cumsum(psi) / n]); new = (1 - t) ** 1.5 * np.interp(np.minimum(t / (1 - t), 1), np.arange(n + 1) / n, P); old, mu = mu, new.sum() / psi.sum(); psi = new / new.sum() * n
        if abs(mu - old) < 1e-14: break
    return mu, t, psi
def trial(w, n=800):
    mu, t, psi = parts(n); a, b = np.meshgrid(t, t, indexing="ij"); W = np.outer(psi, psi); up = W * (a + b) ** -2.5 * .4; rho = 1 / (1 / a + 1 / b - 1); down = W * (a * b) ** -3.5 * rho ** 3.5; up, down = up / up.sum(), down / down.sum(); tt = (up * a * a).sum(), (down * a * a).sum()
    return mu, tt, 5 / 3 * (up * (a + b) ** 2).sum() - (down * ((a * a + b * b) / 3 + a * b / w - rho * (a + b) / 3)).sum(), (3 - 1 / w) * tt[0]
def far(w, n=420):
    """the same for the force's own wave in seven directions, stopped at L = 1: G = the sum of s^-7/2 e^-(z z / 4 s) over s from 1 on. Returns the strength, C_t, and the solution as a sum of e^-(t p p)"""
    x = np.linspace(np.log(3e-3), np.log(3e3), n); h = x[1] - x[0]; t = np.exp(x); psi = np.where(t < 1, 1., t ** -2.5); mu = 0; y = (np.arange(400) + .5) / 400                                       # s = max(1, t) / y
    for _ in range(300):
        P = np.concatenate([[0], np.cumsum(psi * t) * h]); m = np.maximum(1, t)[:, None]; s = m / y; r = np.clip((s - t[:, None]) / s, 1e-12, 1); Ph = np.interp(np.log(t[:, None] / r), x + h / 2, P[1:], left=0.); new = (s ** -3.5 * Ph * r ** 1.5 * m / y ** 2).mean(1); old, mu = mu, (new * t).sum() / (psi * t).sum(); psi = new / (new * t).sum() / h
        if abs(mu - old) < 1e-12 * mu: break
    from scipy.special import gammainc, gamma
    z = np.exp(np.linspace(np.log(1e-2), np.log(400), 6000)); dz = z * (np.log(z[1]) - np.log(z[0])); G = (z * z / 4) ** -2.5 * gammainc(2.5, z * z / 4) * gamma(2.5); al = np.exp(np.linspace(np.log(1 / 7000.), np.log(200.), 500)); E = np.exp(-al[:, None] * z * z) / G * dz; J0, J2 = (E * z ** 6).sum(1), (E * z ** 8).sum(1)
    a, b = np.meshgrid(t, t, indexing="ij"); W = np.outer(psi * t, psi * t); up = W * (a + b) ** -2.5; q = np.log(1 / 4 / a + 1 / 4 / b); down = W * (a * b) ** -3.5 * np.exp(np.interp(q, np.log(al), np.log(J0))); z2 = 2 / 7 * np.exp(np.interp(q, np.log(al), np.log(J2 / J0))); up, down = up / up.sum(), down / down.sum(); tt = (up * a * a).sum(), (down * a * a).sum()
    return mu, tt, 5 / 3 * (up * (a + b) ** 2).sum() - (down * ((a * a + b * b) / 3 + a * b / w - z2 * (a + b) / 12)).sum(), t, psi * t * h
def edge(C, wave):
    """the greatest weight of the two while the one has none, over the range and in units of the curving: the pull on j = 3/2 is ahead of that on 1/2 by 3 C"""
    p, wp = places(4000, 9.); m = wave(p) / wave(np.zeros(1)); return np.sqrt(3 * C * (wp * p ** 4 * m ** 2).sum() / (wp * p ** 2 * m ** 4).sum())
def exact(w, B, spin=True, np_=30, top=6.2):
    """the greatest value of A L, L S = (1/D) S (1/D), A the bell curve, for S that the field leaves alone: on level n the numbers a (spin with the field, orbit n - 1), d (spin against, orbit n), b (between the two)"""
    N = int(top ** 2 / 2 / B) + 8; p, wp = places(np_, top); c = 1 / (2 * B); y, g = roots_laguerre(min(N + 6, 180)); assert N < 174; x = y / (1 + c); Lg = np.array([eval_laguerre(k, x) for k in range(N + 1)]); T0 = Lg @ (g[:, None] * Lg.T) / (1 + c); n = np.arange(1, N + 1); L1 = np.array([eval_genlaguerre(k - 1, 1, x) / np.sqrt(k) for k in n]); T1 = L1 @ ((g * x)[:, None] * L1.T) / (1 + c)
    K0, K1 = ring(5, 0, p, wp).T, ring(5, 1, p, wp).T; assert abs(T0[:, 3].sum() - 1) < 1e-6 and np.abs(K0.sum(0)[:6] - 1).max() < 1e-6, (T0[:, 3].sum(), K0.sum(0)[:6])
    p2 = p ** 2; mu = 0
    if not spin:
        a = np.exp(-(2 * np.arange(N + 1)[:, None] + 1) * B * .5 - p2 * .5)
        for _ in range(4000):
            new = T0 @ (a / ((2 * np.arange(N + 1)[:, None] + 1) * B + p2)) @ K0; old, mu = mu, new[0].sum() / a[0].sum(); a = new / np.abs(new).max()
            if abs(mu - old) < 1e-13 * mu: return mu
        return mu
    q2 = 2 * B * n[:, None]; q = np.sqrt(q2); den = (p2 + q2) ** 2; a = np.exp(-(np.arange(N + 1)[:, None] * 2 * B + p2) * .5); d = a.copy(); b = 0 * a[1:]
    for _ in range(4000):
        A, Dn = a[:-1], d[1:]; a1, d1 = np.zeros_like(a), np.zeros_like(d); a1[:-1] = (A * p2 + 2 * b * p * q + Dn * q2) / den; d1[1:] = (A * q2 - 2 * b * p * q + Dn * p2) / den; d1[0] = d[0] / p2; b1 = (p * q * (A - Dn) + b * (q2 - p2)) / den
        s, u = T0 @ ((a1 + d1) / 2) @ K0, w * T0 @ ((a1 - d1) / 2) @ K0; new_a, new_d, new_b = s + u, s - u, w * T1 @ b1 @ K1; old, mu = mu, (new_a[0] + new_d[0]).sum() / (a[0] + d[0]).sum(); z = np.abs(new_d).max(); a, d, b = new_a / z, new_d / z, new_b / z
        if abs(mu - old) < 1e-13 * mu: return mu
    return mu
if __name__ == "__main__":
    if sys.argv[1] == "trial":
        print("without twist: %.8f by the parts, %.8f by the waves" % (parts()[0], flat()[0]))
        for w in [float(eval(x)) for x in sys.argv[2:]] or [3 / 7, 1.]: mu, tt, ct, low = trial(w); print("  w = %.3f: <t t> above and below %.5f %.5f; C_t = %.5f, by the inequality at least %.5f" % (w, *tt, ct, low))
    if sys.argv[1] == "exact":
        m0 = flat()[0]; spin = sys.argv[2] != "spinless"; w = float(eval(sys.argv[2])) if spin else 0
        for B in map(float, sys.argv[3:]): mu = exact(w, B, spin, top=6.2 if B > .22 else 5.2); print("  %s, B = %.2f: %.8f, (%.8f without); C = %+.5f" % ("w = %.3f" % w if spin else "without spin", B, mu, m0, (mu / m0 - 1) / B ** 2), flush=True)
    if sys.argv[1] == "edge":
        mu, x, psi = parts(2000); wave = lambda p: np.array([(psi * np.exp(-x * q * q)).mean() for q in p])
        for w, C in ((3 / 7, float(sys.argv[2]) if len(sys.argv) > 2 else 0), (1., float(sys.argv[3]) if len(sys.argv) > 3 else 0)): print("a bell curve of range r, w = %.3f: the two alone up to a weight of at least %.2f r%s" % (w, edge(trial(w)[2], wave), "; with the exact C = %.2f up to %.2f r" % (C, edge(C, wave)) if C else ""))
        for w in (3 / 7, 1.): mu, tt, C, x, psi = far(w); wave = lambda p: np.array([(psi * np.exp(-x * q * q)).sum() for q in p]); print("the force's own wave stopped at L, w = %.3f: <t t> above and below %.4f %.4f; C_t = %.4f; the two alone up to at least %.2f / L" % (w, *tt, C, edge(C, wave)))
        print("(what binds sits at one place: 1.73 / L)")
