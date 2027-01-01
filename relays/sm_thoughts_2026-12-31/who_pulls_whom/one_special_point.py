"""As after_the_neutral_pair_free.py, by another way, for a law that goes very far up: one special point in endless room, M . s = M(r) n . s running outward, the law stopped at L = 1.
Waves with one J at a time; the turn leaves even L for M and odd L for - M. M(r) = m h(m r / z), h from the first two terms, m from the strength far out, z settled by the whole loop.
python3 one_special_point.py strength [strength ...] [--R= --K=]"""
import sys, time
import numpy as np
from scipy.special import spherical_jn, expn
from scipy.optimize import brentq
from scipy.integrate import solve_bvp
t0 = time.time(); opt = lambda k, d: next((float(a[len(k) + 3:]) for a in sys.argv if a.startswith("--%s=" % k)), d); RB, KC = opt("R", 15.), opt("K", 3.3)
z_, w_ = np.polynomial.legendre.leggauss(420); r = (z_ + 1) * RB / 2; w = w_ * RB / 2 * r * r
S_ = np.exp(np.linspace(0, 12, 6001)); e2 = lambda a: expn(2, np.maximum(a, 0)); tb = lambda m: (4 * np.pi) ** -1.5 * np.trapezoid(np.exp(-m * m * S_) * S_ ** -2.5, np.log(S_))      # what M far out asks for
# the profile of the first two terms
y0 = np.linspace(1e-4, 40, 1500); so = solve_bvp(lambda y, h: np.array([h[1], -2 * h[1] / y + 2 * h[0] / y ** 2 - 2 * (1 - h[0] ** 2) * h[0]]), lambda a, b: np.array([a[0] - 1e-4 * a[1], b[0] - (1 - 1 / (2 * 40 ** 2))]), y0, np.array([np.tanh(.8 * y0), .8 / np.cosh(np.minimum(.8 * y0, 50)) ** 2]), tol=1e-8, max_nodes=100000)
def h(y): y = np.asarray(y); return np.where(y < 40, so.sol(np.minimum(y, 40))[0], 1 - 1 / (2 * np.maximum(y, 1) ** 2)), np.where(y < 40, so.sol(np.minimum(y, 40))[1], np.maximum(y, 1) ** -3.)
def cg(L, l, J):                                                                                   # < L 0 1 l | J l >, by the table for spin one
    if L == J - 1: return np.sqrt((J + 1) / (2 * (2 * J - 1)) if l else J / (2 * J - 1))
    if L == J: return -l / np.sqrt(2.) if J else 0.
    return np.sqrt(J / (2 * (2 * J + 3))) if l else -np.sqrt((J + 1) / (2 * J + 3))
ZER = {}
def radial(L):
    if L not in ZER:
        k = np.linspace(1e-6, KC, 4000); f = spherical_jn(L, k * RB); i = np.nonzero(f[:-1] * f[1:] < 0)[0]; ks = np.array([brentq(lambda q: spherical_jn(L, q * RB), k[a], k[a + 1]) for a in i]); u = np.array([spherical_jn(L, q * r) for q in ks]).reshape(len(ks), len(r)); ZER[L] = (ks, u / np.sqrt((w * u * u).sum(1))[:, None] if len(ks) else u)
    return ZER[L]
def channels(J, odd): return [(s, L) for s in (0, 1) for L in ((J,) if s == 0 else (J - 1, J, J + 1)) if L >= 0 and L % 2 == odd and not (s == 1 and J == 0 and L != 1)]
def hel(s, L, J): return np.array([1., 0, 0, 0]) if s == 0 else np.array([0.] + [np.sqrt((2 * L + 1) / (2 * J + 1)) * cg(L, l, J) for l in (0, 1, -1)])      # the states by the spin along n: nought; 0, +, -
SNN = np.diag([-1., -1, 1, 1]); SS = np.diag([-3., 1, 1, 1]); SN = np.zeros((4, 4)); SN[0, 1] = SN[1, 0] = 1; SN[2, 2], SN[3, 3] = 1, -1
def solve(M, dM, J, sg):
    ch = [(s, L) for s, L in channels(J, 0 if sg > 0 else 1) if len(radial(L)[0])]
    if not ch: return None
    U = [hel(s, L, J) for s, L in ch]; off = np.cumsum([0] + [len(radial(L)[0]) for _, L in ch]); H = np.zeros((off[-1],) * 2)
    for a, (s, L) in enumerate(ch):
        for b, (s2, L2) in enumerate(ch):
            v = (a == b) * M * M + sg * ((U[a] @ (SS - SNN) @ U[b]) * M / r + (U[a] @ SNN @ U[b]) * dM); H[off[a]:off[a + 1], off[b]:off[b + 1]] = (radial(L)[1] * (w * v)) @ radial(L2)[1].T
            if a == b: H[range(off[a], off[a + 1]), range(off[a], off[a + 1])] += radial(L)[0] ** 2
    l, v = np.linalg.eigh(H); W = [v[off[a]:off[a + 1]].T @ radial(L)[1] for a, (s, L) in enumerate(ch)]; return l, W, U
def loop(m, z):
    a, b = h(m * r / z); M, dM = m * a, m * m / z * b; lev = {}
    for J in range(int(KC * RB) + 2):
        for sg in (1, -1): lev[J, sg] = solve(M, dM, J, sg)
    return M, dM, lev
def pull(M, dM, lev):
    """minus the slope of the loop by M(r), place by place: g(r), so that at rest g = 2 t M r^2 ... ; as the integral against any change f(r)"""
    def act(f, df):
        tot = np.zeros(len(r))
        for (J, sg), x in lev.items():
            if x is None: continue
            l, W, U = x; E = e2(l) * (2 * J + 1)
            for a in range(len(W)):
                for b in range(len(W)): c1, c2 = U[a] @ (SS - SNN) @ U[b], U[a] @ SNN @ U[b]; d = np.einsum("m,mr,mr->r", E, W[a], W[b]); tot += d * ((a == b) * 2 * M * f + sg * (c1 * f / r + c2 * df))
        return tot / 8
    return act
def strongest(lev, widths):
    D = [np.exp(-r * r / (2 * b * b)) for b in widths]; dD = [-r / b ** 2 * d for b, d in zip(widths, D)]; n = len(D); Q = np.zeros((n, n)); G = np.array([[(w * a * b).sum() for b in D] for a in D]) * 4 * np.pi / 2
    for (J, sg), x in lev.items():
        if x is None: continue
        l, W, U = x; dens = sum(np.einsum("m,mr->r", e2(l) * (2 * J + 1), a * a) for a in W); Q += np.array([[(w * dens * a * b).sum() for b in D] for a in D])
        if sg > 0 and lev[J, -1] is not None:
            l2, W2, U2 = lev[J, -1]; df = l[:, None] - l2[None]; near = np.abs(df) < 1e-8; E1, E2 = e2(l), e2(l2); F = np.where(near, expn(1, np.maximum(l, 1e-9))[:, None], (E2[None] - E1[:, None]) / np.where(near, 1, df)); g = []
            for d in dD: g.append(sum((U[a] @ SN @ U2[b]) * ((W[a] * (w * d)) @ W2[b].T) for a in range(len(W)) for b in range(len(W2))))
            for i in range(n):
                for j in range(n): Q[i, j] -= (2 * J + 1) * (F * g[i] * g[j]).sum()
    Q /= 8; ci = np.linalg.inv(np.linalg.cholesky(G)); a, u = np.linalg.eigh(ci @ Q @ ci.T); c = ci.T @ u[:, -1]; return a[-1], sum(x * d for x, d in zip(c, D))
if __name__ == "__main__":
    WID = (.8, 1.2, 1.8, 2.8, 4.2); M0 = np.zeros(len(r)); _, _, lev = (0, 0, {(J, sg): solve(M0, M0, J, sg) for J in range(int(KC * RB) + 2) for sg in (1, -1)}); a, D = strongest(lev, WID); print("no M: a wide D has %.4f of what M asks far out (ball %.0f, waves to %.1f) (%.0f s)" % (a / tb(0), RB, KC, time.time() - t0), flush=True)
    for y in [float(a) for a in sys.argv[1:] if a[0] != "-"]:
        m = brentq(lambda q: tb(q) * y / tb(0) - 1, 1e-3, 3); t = tb(m); cut = r < RB - 4
        def miss(z):
            M, dM, lev = loop(m, z); f0, f1 = [h(m * r / (z * q)) for q in (1.02, .98)]; f, df = m * (f0[0] - f1[0]), m * m / z * (f0[1] / 1.02 - f1[1] / .98); g = pull(M, dM, lev)(f, df); return (w / r ** 2 * r ** 2 * (g - 2 * t * 4 * np.pi / 2 * M * f) * cut).sum(), lev
        zs = [.55, .7, .85, 1.]; ms = [miss(z) for z in zs]; v = [q[0] for q in ms]; i = next((i for i in range(3) if v[i] * v[i + 1] < 0), None)
        if i is None: print("strength %.2f: no rest found for z: %s" % (y, np.round(v, 5))); continue
        z = zs[i] + (zs[i + 1] - zs[i]) * v[i] / (v[i] - v[i + 1]); q, lev = miss(z); a, D = strongest(lev, WID); D /= D[np.argmax(np.abs(D))]; lo = min(x[0].min() for x in lev.values() if x is not None)
        print("strength %.2f: M far out %.3f L, z %.3f | the doublet has %.3f of what it needs, half as wide as %.2f / L | lowest level %.0e (%.0f s)" % (y, m, z, a / t / 1.5, r[np.argmax(np.abs(D) < .5)], lo, time.time() - t0), flush=True)
