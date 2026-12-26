"""B2080, section 6, point 5, says that one loop pushes three ticks open, and that the turns of the bosons were left out and not computed. Here they are in.
Energy of massless free fields, four further flat dimensions: for a boson minus, for a fermion plus, the sum over the space's motions g of (trace of g on the states) x (a sum over closed ways).
Counted on the box X, Y, Z, before the group of eight divides it, bosons and fermions alike. Minus one knows no length and drops out. No data. Ten seconds."""
import numpy as np
from itertools import product
from math import exp, pi
N = 14; G = np.array([v for v in product(range(-N, N + 1), repeat=3) if any(v)]); h = np.arange(4000) + .5
gl = np.stack(np.meshgrid(np.arange(-60, 60) + .5, np.arange(-60, 61), indexing="ij"), -1).reshape(-1, 2)
def ways(L):
    L = np.array(L, float)
    s = L.prod() * (((G * L) ** 2).sum(1) ** -3.5).sum()                                        # shifts
    t = np.array([2 * pi / 5 * L[i] * 2 * ((h * L[i]) ** -5.).sum() for i in range(3)])         # half-turns about x, y, z, each with half a shift
    P = [(L[(i + 1) % 3], L[(i + 2) % 3]) for i in range(3)]
    m = np.array([a * b * 16 / 15 * (((gl * (a, b)) ** 2).sum(1) ** -3.).sum() for a, b in P])  # mirrors across x, y, z, each with half a shift
    return s, t, m
def check(L, T):
    """the number of functions at heat T, by the waves and by the closed ways, for each of the seven motions"""
    n = np.arange(-60, 61); k = [np.exp(-T * (2 * pi * n / a) ** 2) for a in L]; alt = (-1.) ** n; g = lambda s: (4 * pi * T) ** -.5 * np.exp(-s ** 2 / (4 * T))
    out = [k[0].sum() * k[1].sum() * k[2].sum() - np.prod([a * g(n * a).sum() for a in L])]
    out += [(alt * k[i]).sum() - L[i] * g((n + .5) * L[i]).sum() for i in range(3)]
    out += [(alt * k[i]).sum() * k[(i + 1) % 3].sum() - L[i] * g((n + .5) * L[i]).sum() * L[(i + 1) % 3] * g(n * L[(i + 1) % 3]).sum() for i in range(3)]
    return max(map(abs, out))
BOX = (24 * 5, 24 * 1, 24 * 3); ROD = (14, 2, 6)              # SU(5)'s bosons and the lengths of seven dimensions: traces on a shift, a half-turn, a mirror (five polarisations; the symmetric traceless ones of those)
def energy(L, copies, odd=0, rods=True, double=1):            # odd: how many of the 24 carry the sign that is + on the half-turn about x and - about y and z
    s, t, m = ways(L); sign = np.array([24., 24. - 2 * odd, 24. - 2 * odd])
    b = 120 * s + (sign * (t + 3 * m)).sum(); b += (14 * s + 2 * t.sum() + 6 * m.sum()) if rods else 0
    return double * 256 * copies * s - b, b / (256 * double * s)
if __name__ == "__main__":
    print("waves against ways, greatest difference: %.1e" % max(check(L, T) for L in ((1, 1, 1), (1, 1.3, .7)) for T in (.02, .1)))
    s, t, m = ways((1, 1, 1)); print("equal lengths: shifts %.3f, half-turns %.1f, mirrors %.1f" % (s, t.sum(), m.sum()))
    print("shifts alone, as in B2080: 768 against 134: %+.0f" % (768 * s - 134 * s))
    for odd, name in ((0, "SU(5) whole"), (12, "parted 3 + 2")):
        for rods in (False, True):
            e, n = energy((1, 1, 1), 3, odd, rods); print("%-13s lengths' own waves %-5s three copies: %+.0f; open from more than %.2f copies (with matter counted twice over: %.2f)" % (name, rods, e, n, n / 2))
    rng = np.random.default_rng(1); U = rng.uniform(-1, 1, size=(400, 2)); shapes = [(exp(u), exp(v), exp(-u - v)) for u, v in U]
    for odd, name in ((0, "SU(5) whole"), (12, "parted 3 + 2")):
        E = [energy(L, 3, odd)[0] for L in shapes]; e0 = energy((1, 1, 1), 3, odd)[0]; E2 = [energy(L, 3, odd, True, 2)[0] for L in shapes]
        print("%-13s 400 shapes of one volume, three copies: pulled shut %d, less energy than equal lengths %d (matter twice over: %d and %d)" % (name, sum(e < 0 for e in E), sum(e < e0 for e in E), sum(e < 0 for e in E2), sum(e < energy((1, 1, 1), 3, odd, True, 2)[0] for e in E2)))
    d = .02
    for odd, name in ((0, "SU(5) whole"), (12, "parted 3 + 2")):
        f = lambda u, v: energy((exp(u), exp(v), exp(-u - v)), 3, odd)[0]; f0 = f(0, 0)
        H = np.array([[f(d, 0) + f(-d, 0) - 2 * f0, (f(d, d) + f(-d, -d) - f(d, -d) - f(-d, d)) / 4], [0, f(0, d) + f(0, -d) - 2 * f0]]) / d ** 2; H[1, 0] = H[0, 1]
        print("%-13s at equal lengths: slope %.0f %.0f, second differences %s" % (name, (f(d, 0) - f(-d, 0)) / 2 / d, (f(0, d) - f(0, -d)) / 2 / d, np.linalg.eigvalsh(H).round()))
