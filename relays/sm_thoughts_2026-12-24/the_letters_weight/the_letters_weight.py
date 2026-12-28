"""THE_LETTERS_WEIGHT.md: the two special points give the letter a weight of its own; how does that move the tables of a history that is its own reverse?
d is the part of the square of the letter's weight that comes from the points (curvature -1). To first order an entry T of the tables moves by - d k, k = sum over the points of w(x) (G T)(x) over sum of w(x) w(x); G is the inverse of the cost with the light wave taken out.
(G T)(x) = integral over time up to t of what spreads on the space without ends from x, carried into the cell, less t times the light wave's part; it must stand still in t, and be nothing for the size with the step. No measured number.
python3 the_letters_weight.py RUN chi [seed]"""
import os, sys
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.stats import qmc
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, "..", "..", "sm_M146_P952"))
from at_the_points import O, A2, R, tab, unit, sig, s2, eps2
ETA = O.ETA; C4 = np.array([1., .3, .7, -.4]); TIMES = (.4, .7, 1., 1.3)
def spread(T, r):
    """a one-form that starts as a unit direction at a point, summed over time up to T: its part along the way from there, and across, at the distances r"""
    t = np.geomspace(1e-9, T, 1900)[:, None]; e = np.exp(-r * r / (4 * t)) / (2 * np.sqrt(np.pi) * t ** 1.5); ct, sh = 1 / np.tanh(r), np.sinh(r); q, q1, q2 = r * e, (1 - r * r / (2 * t)) * e, (-3 * r / (2 * t) + r ** 3 / (4 * t * t)) * e
    P, dP = -(ct * q - q1) / (4 * np.pi), -(-q / sh ** 2 + ct * q1 - q2) / (4 * np.pi); k = (4 * np.pi * t) ** -1.5 * r / sh * np.exp(-t - r * r / (4 * t)); h = k * (ct - 1 / r + r / (2 * t)); I = lambda f: np.trapezoid(f * t, np.log(t), axis=0)
    g = I((T - t) * (dP - h)); return CubicSpline(r, g)(r, 1) - I(P), g / sh
def powers(Y, deg):
    u = Y[:, 1:] / (1 + Y[:, :1]) / .6; c = [np.polynomial.legendre.legvander(u[:, i], deg) for i in range(3)]; return np.stack([c[0][:, i] * c[1][:, j] * c[2][:, k] for i in range(deg + 1) for j in range(deg + 1 - i) for k in range(deg + 1 - i - j)], 1)
def frames(Y):
    E = np.zeros((len(Y), 4, 3)); E[:, 0] = Y[:, 1:]; E[:, 1:] = np.eye(3) + np.einsum("pi,pa->pia", Y[:, 1:], Y[:, 1:]) / (1 + Y[:, :1, None]); return E
def thrown(m, seed):
    """2^m distances and directions, thrown evenly after the size of what spreads"""
    r = np.concatenate([np.geomspace(3e-3, .1, 200), np.linspace(.1, 9, 1400)[1:]]); K = {T: spread(T, r) for T in TIMES}
    dens = (np.abs(K[TIMES[-1]][0]) + 2 * np.abs(K[TIMES[-1]][1])) * np.sinh(r) ** 2 + 1e-12; cum = np.concatenate([[0], np.cumsum((dens[1:] + dens[:-1]) / 2 * np.diff(r))]); u = qmc.Sobol(3, seed=seed).random_base2(m); rho = np.interp(u[:, 0] * cum[-1], cum, r); ct = 2 * u[:, 1] - 1; ph = 2 * np.pi * u[:, 2]; nn = np.stack([np.sqrt(1 - ct ** 2) * np.cos(ph), np.sqrt(1 - ct ** 2) * np.sin(ph), ct], 1); return K, r, dens, cum, rho, nn
def carried(D, chi, x, E, f, rho, nn):
    """the places at those distances and directions from x, and there the unit direction along the way and the part of f across, all carried into the cell, in the frame there and with the sign of the records"""
    G = np.array([ETA @ l.T @ ETA for l, _ in D["elems"]]); rec = np.array([(chi[0] * e[0] + chi[1] * e[1]) % 2 for _, e in D["elems"]])
    y = np.cosh(rho)[:, None] * x + np.sinh(rho)[:, None] * (nn @ E.T); a = np.sinh(rho)[:, None] * x + np.cosh(rho)[:, None] * (nn @ E.T); al = nn @ f; b = (f - al[:, None] * nn) @ E.T; sign = np.ones(len(y)); left = np.arange(len(y))
    for _ in range(60):
        c = np.einsum("jm,pm->pj", G[:, 0], y[left]); j = c.argmin(1); go = c[np.arange(len(left)), j] < y[left, 0] - 1e-10; left, j = left[go], j[go]
        if not len(left): break
        for v in (y, a, b): v[left] = np.einsum("pmn,pn->pm", G[j], v[left])
        sign[left] *= 1 - 2 * rec[j]
    assert not len(left); Fy = frames(y); comp = lambda v: -np.einsum("pma,mn,pn->pa", Fy, ETA, v); return y, comp(a) * sign[:, None], comp(b) * sign[:, None], al
def moved(run, chi, seed=1, lmax=15, m=17, deg=13):
    X, sg = O.FOUND[run]; X, _ = O.polish(run, np.array(X), sg); D = R.clean(O.cell(run, X, sg)); P, w = R.places(D, 16, 32, 7); w = w / w.sum(); Y = A2.points(D) @ np.eye(4); Y[0, 1] += 1e-5; Y /= np.sqrt(np.einsum("pi,ij,pj->p", Y, ETA, Y))[:, None]; near = O.inner_points(D, 9000, 5)[:4500]; Z = np.concatenate([P, Y, near]); F = frames(Z); n = len(P)
    ten = lambda c: np.einsum("pmnj,pma,pnb->pabj", O.field(D, O.solve(D, c, 3, lmax)[0][:, :2], Z, 3, 2, lmax), F, F, optimize=True); A, B = ten(chi), ten((0, 0)); s = np.einsum("pmj,pma->paj", O.field(D, O.solve(D, chi, 0, lmax)[0][:, :1], Z, 0, 1, lmax), F); A, B, s = A @ unit(A[:n], w), B @ unit(B[:n], w), (s @ unit(s[:n], w))[..., 0]
    up = lambda T: np.einsum("pmiq,mta->ptaiq", T, sig) / 2 ** .5; st = lambda f: np.einsum("pm,mts,isu,ua->ptai", f, s2, s2, eps2) / 6 ** .5; size = lambda k: np.einsum("ita,p->ptai", sig, np.ones(k)) / 6 ** .5; QU = lambda a, b, f: (np.concatenate([st(f)[..., None], up(a)], -1), np.concatenate([size(len(f))[..., None], up(b)], -1)); L = tab(*QU(A[:n], B[:n], s[:n]), s[:n], C4, w)
    flat = np.concatenate([A.reshape(len(Z), -1), B.reshape(len(Z), -1), s], 1); V = powers(Z, deg); co = np.linalg.lstsq(V[n + 2:], flat[n + 2:], rcond=None)[0]; miss = np.sqrt(np.mean((V[:n] @ co - flat[:n]) ** 2)) / np.sqrt(np.mean(flat[:n] ** 2))
    K, r, dens, cum, rho, nn = thrown(m, seed)
    out = {T: [] for T in TIMES}; own = []
    for x in (0, 1):
        f = s[n + x]; y, a, b, al = carried(D, chi, Y[x], F[n + x], f, rho, nn); at = powers(y, deg) @ co; N = len(y); Ay, By, sy = at[:, :18].reshape(N, 3, 3, 2), at[:, 18:36].reshape(N, 3, 3, 2), at[:, 36:]; Q, U = QU(Ay, By, sy); own.append(f @ f); d = np.interp(rho, r, dens)
        for T in TIMES: k1, k2 = (np.interp(rho, r, q) for q in K[T]); wt = 4 * np.pi * cum[-1] * np.sinh(rho) ** 2 / d / N; out[T].append(tab(Q, U, (k1 * al)[:, None] * a + k2[:, None] * b, C4, wt) - T * (f @ f) * L)
    u_, x_, vt = np.linalg.svd(L[1:, 1:]); i = int(np.argmin(np.abs(vt.conj() @ L[0, 1:]))); al_, be = np.array([u_[:, 1 - i], u_[:, i]]), np.array([vt[1 - i], vt[i]]); n0 = abs(L[0, 0]); g = lambda M: (M[0, 0] / n0, (be.conj() @ M[0, 1:]) / n0, (al_.conj() @ M[1:, 1:] @ be.conj().T) / n0)
    return g(L), {T: [g(o / f2) for o, f2 in zip(out[T], own)] for T in TIMES}, own, miss
if __name__ == "__main__":
    run, chi = sys.argv[1], tuple(int(c) for c in sys.argv[2]); (a, p, C), out, own, miss = moved(run, chi, int(sys.argv[3]) if len(sys.argv) > 3 else 1)
    print("%s, %s | the step at the two points: its square %.2f and %.2f of the mean | fit %.0e | over the size with the step: row other %.3f, lone %.0e; block other-other %.3f, lone-lone %.3f" % (" ".join(run), sys.argv[2], own[0], own[1], miss, abs(p[0]), abs(p[1]), abs(C[0, 0]), abs(C[1, 1])))
    for T in TIMES:
        for x, (a_, p_, C_) in enumerate(out[T]): print("     up to time %.1f, point %d: size with the step %+.3f (nothing) | row: other %.3f, *lone %.3f* | block: other-other %.3f, lone-lone %.3f, *other-lone %.3f, lone-other %.3f*" % (T, x + 1, (a_ / a).real, abs(p_[0]), abs(p_[1]), abs(C_[0, 0]), abs(C_[1, 1]), abs(C_[0, 1]), abs(C_[1, 0])))
    # both points alike, at time 1; the lone entries of the law along the history are nothing by the reversal and are set to nothing. Laws at random, masses far apart
    T = 1.; W = np.array(own) / sum(own); k_p, k_C = sum(q * np.array(o[1]) for q, o in zip(W, out[T])), sum(q * np.array(o[2]) for q, o in zip(W, out[T])); ph = a / abs(a); p0, C0 = np.array([p[0], 0]) / ph, np.diag(np.diag(C)) / ph; k_p, k_C = k_p / ph, k_C / ph; print("     both points alike, time 1: lone in the row %.4f d; other-lone %.4f d, lone-other %.4f d" % (abs(k_p[1]), abs(k_C[0, 1]), abs(k_C[1, 0])))
    rng = np.random.default_rng(1228); N = 60000; law = lambda wide: 10 ** rng.uniform(-wide, 0, N) * np.exp(2j * np.pi * rng.uniform(size=N)); sv = lambda M: np.linalg.svd(M, compute_uv=False)[:, ::-1]; q3 = lambda x: " ".join("%.4f" % v for v in np.quantile(x, (.5, .9, .99)))
    for wide in (2, 3):
        y1, y2, y3, y4, ye = (law(wide) for _ in range(5)); keep = None
        for d in (0., .1, .3, 1., 3.):
            p1, C1 = p0 - d * k_p, C0 - d * k_C; M, E_ = np.zeros((N, 3, 3), complex), np.zeros((N, 3, 3), complex); M[:, 0, 0], E_[:, 0, 0] = y1, ye; M[:, 0, 1:] = y2[:, None] * p1; M[:, 1:, 1:] = y4[:, None, None] * C1; E_[:, 1:, 0] = y3[:, None] * p1; E_[:, 1:, 1:] = -y4[:, None, None] * C1.T; m_, l_ = sv(M), sv(E_)
            if keep is None: keep = (m_[:, 1] > 4 * m_[:, 0]) & (m_[:, 2] > 8 * m_[:, 1]) & (l_[:, 1] > 4 * l_[:, 0]) & (l_[:, 2] > 8 * l_[:, 1])
            m_, l_ = m_[keep], l_[keep]; off = np.abs(np.log(l_[:, :2, None] / m_[:, None, :2])).reshape(len(m_), 4).min(1); r_ = np.log(l_[:, :2] / m_[:, :2]); win = (r_[:, 0] * r_[:, 1] < 0) & (np.abs(r_).min(1) > np.log(1.1)); w_ = np.linalg.svd(M[keep])[0][:, :, ::-1]; j = np.argmax(np.abs(w_[:, 2, :2]), 1); sh = np.abs(w_[np.arange(len(w_)), 0, j])
            print("     laws over %d powers of ten (%5d far apart), d %.1f | root of the lone one's share over d: %s | no light pair on the rule within 1.03, 1.1: %.1f %.1f of a thousand | looks like a no to the second sentence in %.1f" % (wide, keep.sum(), d, q3(sh / d) if d else "-", *(1000 * (off > np.log(f)).mean() for f in (1.03, 1.1)), 1000 * win.mean()))
