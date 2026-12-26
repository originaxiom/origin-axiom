"""ON_THE_WAY_DOWN.md: what happens to the two relations between the size of the history and a larger one, by the known forces and the masses' own couplings, to the first order of what goes round. The whole numbers and fractions are made here from the charges; every strength is drawn at random. NO MEASURED NUMBER is used, and none is known to this program. python3 on_the_way.py"""
from fractions import Fraction as F
import numpy as np
rng = np.random.default_rng(137); cplx = lambda *n: rng.normal(size=n) + 1j * rng.normal(size=n)
# one family, in left-handed fields: colours, weak places, charge Y (Q = T3 + Y); and the doublet
KIND = {"Q": (3, 2, F(1, 6)), "u": (3, 1, F(-2, 3)), "d": (3, 1, F(1, 3)), "L": (1, 2, F(-1, 2)), "e": (1, 1, F(1))}
square = lambda k: (F(3, 5) * KIND[k][2] ** 2, F(3, 4) if KIND[k][1] == 2 else F(0), F(4, 3) if KIND[k][0] == 3 else F(0))      # what each of the three forces does to a kind, the first in the measure that makes the three one
pull = {n: tuple(3 * (a + b) for a, b in zip(square(x), square(y))) for n, x, y in (("u", "Q", "u"), ("d", "Q", "d"), ("e", "L", "e"))}
half = lambda k, i: (F(3, 5) * KIND[k][2] ** 2 * KIND[k][0] * KIND[k][1], F(1, 2) * KIND[k][0] * (KIND[k][1] == 2), F(1, 2) * KIND[k][1] * (KIND[k][0] == 3))[i]
def slide(families, doublets): return tuple(-F(11, 3) * c + F(2, 3) * families * sum(half(k, i) for k in KIND) + F(1, 3) * doublets * (F(3, 5) * F(1, 4) * 2, F(1, 2), F(0))[i] for i, c in enumerate((0, 2, 3)))
b = slide(3, 1)
print("made from the charges: how the three strengths slide", " ".join(map(str, b)), "| how the forces pull at the u-, d-, e-tables", " ; ".join("%s: %s" % (k, " ".join(map(str, v))) for k, v in pull.items()))
dif = tuple(x - y for x, y in zip(pull["d"], pull["e"])); print("d against e:", " ".join(map(str, dif)), "so rho = (first strength here / there)^(%s) x (third here / there)^(%s) x (second)^(%s)" % tuple(str(-x / y) for x, y in ((dif[0], b[0]), (dif[2], b[2]), (dif[1], b[1]))))
def tables(x): a, a2, B, g, n, C = x; return np.block([[np.array([[a]]), B * n[None]], [np.zeros((2, 1)), C]]), np.block([[np.array([[a2]]), np.zeros((1, 2))], [g * n[:, None], -C.T]])
def seen(U, D, E): w, v = np.linalg.eigh(D @ D.conj().T); top = np.linalg.eigh(U @ U.conj().T)[1][:, -1]; return w, np.linalg.eigvalsh(E @ E.conj().T), np.abs(v.conj().T @ top) ** 2
def long_(m, l, t):
    a = 1 / np.sum(t / m); A = np.sum(t * m); s = np.sum(m) - A; d = np.prod(m) / a; T = lambda x: x[0] * x[1] + x[0] * x[2] + x[1] * x[2]; n = (T(m) - a * s - d) / (A - a); al = np.prod(l) / d; return (T(l) - al * s - (np.sum(l) - s - al) * n - d) / T(l)
def down(U, D, E, g, way, steps=400, own=1.):
    """the three tables and strengths carried over a way (the logarithm of a size); own = 0 leaves out what the d- and e-tables do to themselves and to one another"""
    pu, pd, pe = (np.array([float(x) for x in pull[k]]) for k in "ude"); bb = np.array([float(x) for x in b]); k = 1 / (16 * np.pi ** 2)
    def f(s):
        U, D, E, g = s; uu, dd, ee = U @ U.conj().T, own * D @ D.conj().T, own * E.conj().T @ E; T = np.trace(3 * uu + 3 * dd + ee).real; I = np.eye(3)
        return k * (1.5 * (uu - dd) + (T - pu @ g ** 2) * I) @ U, k * (1.5 * (dd - uu) + (T - pd @ g ** 2) * I) @ D, k * E @ (1.5 * ee + (T - pe @ g ** 2) * I), k * bb * g ** 3
    s = (U, D, E, g); h = -way / steps
    for _ in range(steps):
        k1 = f(s); k2 = f(tuple(x + h / 2 * y for x, y in zip(s, k1))); k3 = f(tuple(x + h / 2 * y for x, y in zip(s, k2))); k4 = f(tuple(x + h * y for x, y in zip(s, k3))); s = tuple(x + h / 6 * (p + 2 * q + 2 * r + w) for x, p, q, r, w in zip(s, k1, k2, k3, k4))
    return s
rho = lambda g0, g: float(np.prod([(y / x) ** float(-2 * q / z) for x, y, q, z in zip(g0, g, dif, b)]))                      # squares of masses of the d-kinds over those of the e-kinds, by the forces alone
rows = []
for size in (0, .3, .1, .03):                                                                                              # how large the d- and e-tables are beside the one heavy u-kind
    w = [0, 0, 0, 0]
    for _ in range(12):
        x = (*cplx(2), *cplx(2), rng.normal(size=2), rng.normal(size=(2, 2)) * cplx(1)[0]); D, E = tables((x[0], -x[0] if _ % 2 else x[1], x[2], x[3], x[4], x[5])); s = max(np.linalg.norm(D, 2), np.linalg.norm(E, 2)); D, E = D / s, E / s; y = rng.uniform(.4, 1.1); U = np.zeros((3, 3), complex); U[0, 1:] = cplx(2); U *= y / np.linalg.norm(U); g0 = np.ones(3) * rng.uniform(.45, .65); way = rng.uniform(.5, 1) * (1 / g0[2] ** 2 - .8) * 8 * np.pi ** 2 / 7                 # not so far that the third strength runs away
        k = size if size else 1.; U1, D1, E1, g1 = down(U, D * k, E * k, g0, way, own=1. if size else 0.); m, l, t = seen(U1, D1, E1); r = rho(g0, g1); w[0] = max(w[0], abs(long_(m, r * l, t))); w[1] = max(w[1], abs(long_(m, l, t)))
        if _ % 2: m0, l0, t0 = seen(U, D * k, E * k); lost = np.prod(m) / np.prod(r * l); w[2] = max(w[2], abs(np.log(lost))); w[3] = max(w[3], 1 - abs(np.linalg.eigh(U1 @ U1.conj().T)[1][0, -1]) ** 2)
    rows.append((size, *w))
print("strengths, tables and ways drawn at random, 12 each; the d- and e-tables beside the heavy u-kind:")
for s, a, c, d, e in rows: print("   %-18s the long relation with rho put in, off by at most %.0e; without it %.0e | the short one, rho put in, still off by up to %.0f%% | the heavy u-kind's Q has turned by %.0e" % ("left out" if not s else "%.2f as large" % s, a, c, 100 * (np.exp(d) - 1), e))
# what a second u-kind does (agy-002, M171, found it missing): the same way, with the d- and e-tables left out
for square in (True, False):
    out = []
    for z in (.1, .03, .01, .003):
        rng = np.random.default_rng(6); c6 = lambda *n: rng.normal(size=n) + 1j * rng.normal(size=n); w = []
        for _ in range(24):
            D, E = tables((*c6(2), *c6(2), rng.normal(size=2), rng.normal(size=(2, 2)) * c6(1)[0])); s0 = max(np.linalg.norm(D, 2), np.linalg.norm(E, 2)); D, E = D / s0, E / s0; y = rng.uniform(.4, 1.1); U = np.zeros((3, 3), complex); U[0, 1:] = c6(2); U *= y / np.linalg.norm(U); q = np.concatenate([[0], c6(2)]); q /= np.linalg.norm(q); r_ = c6(3)
            if square: r_ -= U[0] * (U[0].conj() @ r_) / (U[0] @ U[0].conj()).real
            U = U + z * y * np.outer(q, r_ / np.linalg.norm(r_)); g0 = np.ones(3) * rng.uniform(.45, .65); way = .75 * (1 / g0[2] ** 2 - .8) * 8 * np.pi ** 2 / 7; U1, D1, E1, g1 = down(U, D, E, g0, way, own=0.); m, l, t = seen(U1, D1, E1); w.append(abs(long_(m, rho(g0, g1) * l, t)))
        out.append("%.3f: %.0e" % (z, np.median(w)))
    print("a second u-kind beside the heavy one, by its size, %s: the long relation off by (the middle of 24)  %s" % ("square to it" if square else "not square to it, so that the heavy one's Q leans", "  ".join(out)))
# and the size of the history, if the three strengths come from one: two of them give it, the third is a test by itself
x, L = rng.uniform(30, 50), rng.uniform(5, 30); here = [x + float(z) * L / (2 * np.pi) * -1 * -1 for z in b]; s_ = np.linalg.solve(np.array([[1, float(b[0]) / (2 * np.pi)], [1, float(b[2]) / (2 * np.pi)]]), [here[0], here[2]]); print("one strength and one size drawn at random, given back by the first and the third strength here: %s; and the second then comes out by itself: %s" % (np.allclose(s_, [x, L]), np.isclose(s_[0] + float(b[1]) / (2 * np.pi) * s_[1], here[1])))
