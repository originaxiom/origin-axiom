"""One use of the rule on a closed surface, by closed ways and by counting who crosses whom (B2109, section 3a). By a cold reader of Review 102; main has gone through it, put it into one file and run it again.
The surface: the regular octagon with angles of 45 degrees, opposite sides joined; two handles. Its closed ways up to the length T are found exactly, in whole numbers of Z[zeta], zeta an eighth root of one: a motion is a pair
(a, b), and every closed way is found through all its lifts that meet the octagon, which are joined into classes by the eight sides.
The stroke: w a smooth bump of radius rho round a place, u = Laplace(w)/2, the sizes the lengths and e times the sum of u. To first order the rule gives a way c back
    - (the sum over the others of how often they cross c, times their own sum of u) over (the sum of their lengths), over 1/(2 pi pi), which is what one crossing is worth on a surface with the area 4 pi;
the others are the closed ways longer than a number, each counted alike. Theorem 1 says that this is the sum of w along c, less the mean of w times its length.
    python3 closed_surface.py T number_of_ways shortest_of_the_others seed rho"""
import sys
import numpy as np
from scipy.integrate import quad
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
B0 = np.sqrt(2 + 2 * np.sqrt(2.)); Z8 = np.exp(1j * np.pi / 4) ** np.arange(4); BB2 = np.array([2, 2, 0, -2])                    # 2 + 2 sqrt 2
GA = np.tile(np.array([1, 1, 0, -1]), (8, 1)); GB = np.array([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1], [-1, 0, 0, 0], [0, -1, 0, 0], [0, 0, -1, 0], [0, 0, 0, -1]])
RC = np.arccosh(1 / np.tan(np.pi / 8) ** 2); CORNER = np.tanh(RC) * np.exp(1j * (np.pi / 8 + np.arange(8) * np.pi / 4)); APO = np.tanh(RC) * np.cos(np.pi / 8); NOR = np.exp(1j * np.arange(8) * np.pi / 4)
LOT = np.random.default_rng(12345).integers(1, 2 ** 62, 8, dtype=np.int64) | 1


def zm(x, y):
    """the product in Z[zeta], zeta^4 = -1"""
    o = np.zeros(np.broadcast(x, y).shape, np.int64)
    for i in range(4):
        for j in range(4):
            v = x[..., i] * y[..., j]; o[..., (i + j) % 4] += v if i + j < 4 else -v
    return o


conj = lambda x: np.stack([x[..., 0], -x[..., 3], -x[..., 2], -x[..., 1]], -1)
mul = lambda a, b, c, d: (zm(a, c) + zm(BB2, zm(b, conj(d))), zm(a, d) + zm(b, conj(c)))
val = lambda x: x @ Z8


def name(a, b):
    """one whole number for a motion and minus the motion"""
    v = np.concatenate([a, b], 1); i = (v != 0).argmax(1); v = v * np.sign(v[np.arange(len(v)), i])[:, None]
    with np.errstate(over='ignore'): return (v * LOT).sum(1)


def closed_ways(T):
    """(length, the two ends on the circle, the class) of every lift that meets the octagon"""
    lim = np.cosh((T + 2 * np.log(np.cosh(RC)) + .02) / 2) + 1e-9; a, b = np.array([[1, 0, 0, 0]]), np.zeros((1, 4), int); seen, AA, BB = name(a, b), [a], [b]
    while len(a):
        n = len(a); x, y = mul(np.repeat(a, 8, 0), np.repeat(b, 8, 0), np.tile(GA, (n, 1)), np.tile(GB, (n, 1))); k = np.abs(val(x)) <= lim; x, y = x[k], y[k]
        h, i = np.unique(name(x, y), return_index=True); k = ~np.isin(h, seen); a, b = x[i][k], y[i][k]; seen = np.concatenate([seen, h[k]]); AA.append(a); BB.append(b)
    a, b = np.concatenate(AA), np.concatenate(BB); x, y = val(a), B0 * val(b); k = np.abs(x.real) > 1 + 1e-9; a, b, x, y = a[k], b[k], x[k], y[k]; l = 2 * np.arccosh(np.abs(x.real)); k = l <= T; a, b, x, y, l = a[k], b[k], x[k], y[k], l[k]
    r, s = np.sqrt(x.real ** 2 - 1), np.sign(x.real); p, q = (1j * x.imag - s * r) / np.conj(y), (1j * x.imag + s * r) / np.conj(y)
    side = np.stack([(np.conj(q - p) * (v - p)).imag for v in CORNER], 1); k = ~((side > 1e-9).all(1) | (side < -1e-9).all(1)); a, b, l, p, q = a[k], b[k], l[k], p[k], q[k]
    h = name(a, b); o = np.argsort(h); hs = h[o]; n = len(a); assert (np.diff(hs) > 0).all(); E = []
    for g in range(8):
        c, d = np.tile(GA[g], (n, 1)), np.tile(GB[g], (n, 1)); t = name(*mul(*mul(conj(c), -d, a, b), c, d)); i = np.minimum(np.searchsorted(hs, t), n - 1); ok = hs[i] == t; E.append((np.nonzero(ok)[0], o[i[ok]]))
    r, c = (np.concatenate([e[j] for e in E]) for j in (0, 1)); return l, p, q, connected_components(coo_matrix((np.ones(len(r)), (r, c)), shape=(n, n)), directed=False)[1]


def trial(T, ways, beyond, seed, rho, places=6):
    """(how many closed ways, how many of them are asked, crossings over the known number, what comes back over the sum of w along the way, its spread by leaving out tenths of the crowd, the correlation)"""
    l, p, q, lab = closed_ways(T); N = lab.max() + 1; L = np.zeros(N); L[lab] = l; assert np.abs(L[lab] - l).max() < 1e-6
    axis = np.unique(np.round(np.angle(p) * 1e8).astype(np.int64) * 7000000001 + np.round(np.angle(q) * 1e8).astype(np.int64), return_inverse=True)[1]; least = np.full(axis.max() + 1, 1e9); np.minimum.at(least, axis, l); times = np.zeros(N); times[lab] = np.round(l / least[axis])
    S = np.cosh(rho); f = lambda s: np.maximum(1 - (s - 1) / (S - 1), 0) ** 4; f1 = lambda s: -4 / (S - 1) * np.maximum(1 - (s - 1) / (S - 1), 0) ** 3; f2 = lambda s: 12 / (S - 1) ** 2 * np.maximum(1 - (s - 1) / (S - 1), 0) ** 2; u = lambda s: ((s * s - 1) * f2(s) + 2 * s * f1(s)) / 2
    de = np.linspace(0, rho, 400); tt, ww = np.polynomial.legendre.leggauss(200); m = np.arccosh(np.maximum(S / np.cosh(de), 1.)); line = lambda g: np.array([2 * (ww * k / 2 * g(np.cosh(d) * np.cosh((tt + 1) / 2 * k))).sum() for d, k in zip(de, m)])
    W1, U1, mean = line(f), line(u), quad(lambda s: float(f(s)), 1, S)[0] / 2                    # the surface has the area 4 pi
    def along(J, r, th):
        X = (np.cosh(r), np.sinh(r) * np.cos(th), np.sinh(r) * np.sin(th)); det = X[0] * (p.real * q.imag - p.imag * q.real) - X[1] * (q.imag - p.imag) + X[2] * (q.real - p.real); d = np.arcsinh(np.abs(det) / np.abs(1 - (p.real * q.real + p.imag * q.imag)))
        return np.bincount(lab, np.where(d < rho, np.interp(d, de, J), 0), N) * times
    def crossed(c):
        """how often every closed way crosses c: the places in the octagon where a lift of the one crosses a lift of the other, those on a side counting half"""
        out = np.zeros(N)
        for i in np.nonzero(lab == c)[0]:
            a, b = p[i], q[i]; s1, s2 = (np.conj(b - a) * (p - a)).imag, (np.conj(b - a) * (q - a)).imag; k = np.nonzero(s1 * s2 < -1e-14)[0]; x = p[k] + (q[k] - p[k]) * (s1[k] / (s1[k] - s2[k]))
            h = (x[:, None] * np.conj(NOR)).real - APO; ins = (h < 1e-9).all(1); on = (np.abs(h) < 1e-9).sum(1); np.add.at(out, lab[k[ins]], np.where(on == 0, 1., np.where(on == 1, .5, .125))[ins])
        return out * times
    lot = np.random.default_rng(seed); short = np.nonzero((times < 1.5) & (L < 8.5))[0]; asked = lot.choice(short, ways, replace=False); at = np.random.default_rng(seed + 100); at = [(at.uniform(0, 1.52 - rho), at.uniform(0, 6.28)) for _ in range(places)]
    Uu, Ww = np.array([along(U1, *x) for x in at]), np.array([along(W1, *x) for x in at]); use = (L > beyond) & (times < 1.5); C = np.array([crossed(c)[use] for c in asked]); known = 1 / (2 * np.pi ** 2)
    dens = float(np.mean([C[j].sum() / (known * L[c] * L[use].sum()) for j, c in enumerate(asked)])); back = -(C @ Uu[:, use].T) / (known * L[use].sum()); told = np.array([Ww[:, c] - mean * L[c] for c in asked]); fit = lambda m: float((m * told).sum() / (told ** 2).sum())
    part = np.random.default_rng(3).integers(0, 10, N)[np.unique(np.round(L[use], 7), return_inverse=True)[1]]; sp = np.array([fit(-(C[:, part != j] @ Uu[:, use][:, part != j].T) / (known * L[use][part != j].sum())) for j in range(10)])
    return N, int(use.sum()), dens, fit(back), float(np.sqrt(.9 * ((sp - sp.mean()) ** 2).sum())), float(np.corrcoef(back.ravel(), told.ravel())[0, 1])


if __name__ == '__main__':
    T, ways, beyond, seed, rho = (float(x) for x in sys.argv[1:6]); r = trial(T, int(ways), beyond, int(seed), rho)
    print("closed ways up to the length %g: %d, asked those beyond %g: %d ; crossings over the known number %.4f ; what comes back over the sum of w along the way, %d ways and 6 places: %.3f +- %.3f, correlation %.3f" % (T, r[0], beyond, r[1], r[2], int(ways), *r[3:]))
