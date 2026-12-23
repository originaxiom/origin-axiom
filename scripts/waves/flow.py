#!/usr/bin/env python3
"""The flow of a wave on the figure-eight knot complement, by the Ford domain (main's M139; register row P-885).

THE WAVE. A zero mode of the Dirac operator with values in a flat unitary bundle of rank d, given by its Fourier terms in the
cusp:

    Psi(z, t) = t * sum over the terms of  c (x) s(k) * exp(-|k| t + i Re(conj(k) z)),    s(k) = (1, -i k/|k|),

each term a frequency k (complex, not zero) and a vector c of d complex numbers in the bundle's own basis. The BUNDLE is given
by its action: the d x d unitary matrices R(a) and R(b) of the group's generators a = [[1, 1], [0, 1]] and
b = [[1, 0], [-w, 1]], w = exp(2 pi i / 3), the meridian a and its conjugate b. A section satisfies
Psi(gP) = R(g) (x) U(g, P) Psi(P), U the spinor's rotation (`rotation`).

THE FLOW. J = Psi* sigma Psi, summed over the bundle, is conserved and dies away in the cusp. Let f be any function on
hyperbolic space with f(gP) = f(P) + l(g), l the homomorphism with l(a) = l(b) = 1. Then

    flow = integral of J . df over the complement / integral of |Psi|^2,

which does not depend on f, and is the flux of J through the fibre, over the norm.

THE ROUTE. It is not B2037's, which sums the flux through the faces of two ideal tetrahedra: nothing of it was read for this
tool. Write Psi = t u. The flux of J through a surface is the Euclidean flux of j = u* sigma u, and the norm is the
integral of |u|^2 dx dy dt / t. The complement is the region D above the unit hemispheres centred on Z[w], over one period
(1 and 2 sqrt3 i) of the cusp: four hexagonal columns. The Fourier series converges on all of D, where t >= sqrt(2/3); no other
cusp is visited. x already has the periods of f along the cusp, so f = x + g with g periodic there, and by the divergence theorem

    integral of J . df = integral over D of j_x + 1/2 sum over the four faces F, g_F carrying F to its partner, of
                         the integral over F of [x(g_F P) - x(P) - l(g_F)] j.n dA,          n the normal out of D.

WHAT IT CHECKS before it answers, and refuses past TOL: that R is unitary; that each term is an eigenvector of the cusp's two
translations; that the series is a section, by its law under each g_F at points of F; that the flux leaving D by each face
comes back by its partner (the total over the four is zero for any such series, a wave or not); and that the answer does not
move when the quadrature is made finer.

Where a bundle holds several waves, the flow of one depends on the combination taken; `flows` gives the numbers that do not.

    python3 scripts/waves/flow.py WAVE.json        WAVE.json: {"a": matrix, "b": matrix, "terms": [[k, [c, ...]], ...]},
                                                   each number a [real, imaginary] pair or a real number
Exit 0 with the flow, 1 when the wave is refused. No data."""
import json
import math
import sys

import numpy as np

W = np.exp(2j * np.pi / 3)
A = np.array([[1, 1], [0, 1]], complex)
B = np.array([[1, 0], [-W, 1]], complex)
LONGITUDE = 2j * math.sqrt(3)                      # the cusp's second period
SIGMA = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])       # along x, y and t
TOL = 1e-6                                         # a wave whose checks miss by more is refused


class NotAWave(ValueError):
    """the terms and the action do not give a section, or the integral did not settle"""


# ---- the group: the four faces of the Ford domain -----------------------------------------------------------------------
def _inverse(g):
    return np.array([[g[1, 1], -g[0, 1]], [-g[1, 0], g[0, 0]]])


LETTERS = {"a": A, "b": B, "A": _inverse(A), "B": _inverse(B)}


def word(w, images=LETTERS):
    m = np.eye(len(images["a"]), dtype=complex)
    for c in w:
        m = m @ images[c]
    return m


def exponent(w):
    """l of a word: how many times it goes round the meridian"""
    return sum(1 if c.islower() else -1 for c in w)


def _in_cell(z):
    """z moved by the cusp's periods into 0 <= Re < 1, 0 <= Im < 2 sqrt3 (points of Z[w] kept off the edges by rounding)"""
    y = z.imag / LONGITUDE.imag
    y -= math.floor(y + 1e-9)
    x = z.real - math.floor(z.real + 1e-9)
    return complex(x, y * LONGITUDE.imag)


def faces():
    """[(the centre, the shortest word g found whose isometric sphere it is)]: the four unit hemispheres of one period. g
    carries the face over its own centre -d/c to the one over a/c"""
    found, layer = {}, [""]
    while len(found) < 4 and len(layer[0]) < 9:
        layer = [w + c for w in layer for c in "abAB" if not w or w[-1] != c.swapcase()]
        for w in layer:
            g = word(w)
            if abs(abs(g[1, 0]) - 1) < 1e-9:
                p = _in_cell(-g[1, 1] / g[1, 0])
                found.setdefault((round(p.real, 6), round(p.imag, 6)), (-g[1, 1] / g[1, 0], w))
    assert len(found) == 4
    return [found[k] for k in sorted(found)]


FACES = faces()


def partners(fs):
    """the index of the face each face is carried onto"""
    cell = [_in_cell(c) for c, _ in fs]
    onto = [_in_cell(word(w)[0, 0] / word(w)[1, 0]) for _, w in fs]
    return [min(range(len(fs)), key=lambda i: abs(cell[i] - p)) for p in onto]


def longitude_word():
    """a word commuting with a that moves z by the cusp's second period, up to the matrix's sign"""
    for w in ("BabAAbaB", "bABaaBAb"):
        g = word(w)
        if abs(g[1, 0]) < 1e-9 and abs(g[0, 1] / g[0, 0] - LONGITUDE) < 1e-9:
            return w
    raise AssertionError("no longitude")


def move(g, z, t):
    q = g[1, 0] * z + g[1, 1]
    n = abs(q) ** 2 + abs(g[1, 0]) ** 2 * t * t
    return ((g[0, 0] * z + g[0, 1]) * np.conj(q) + g[0, 0] * np.conj(g[1, 0]) * t * t) / n, t / n


def rotation(g, z, t):
    """U(g, P): the spinor's rotation, in SU(2), one matrix for each point"""
    q, c = g[1, 0] * z + g[1, 1], g[1, 0]
    n = np.sqrt(abs(q) ** 2 + abs(c) ** 2 * t * t)
    return np.moveaxis(np.array([[q, -c * t], [np.conj(c) * t, np.conj(q)]]) / n, (0, 1), (-2, -1))


# ---- the wave ------------------------------------------------------------------------------------------------------------
class Wave:
    def __init__(self, a, b, terms):
        self.a, self.b = np.atleast_2d(np.asarray(a, complex)), np.atleast_2d(np.asarray(b, complex))
        self.d = len(self.a)
        if self.a.shape != (self.d, self.d) or self.b.shape != (self.d, self.d):
            raise NotAWave("the action's two matrices are not square, of one size")
        self.k = np.array([complex(k) for k, _ in terms])
        c = np.array([np.atleast_1d(np.asarray(v, complex)) for _, v in terms])
        if not len(self.k) or c.shape != (len(self.k), self.d):
            raise NotAWave("each term is a frequency and a vector of the bundle's rank, %d" % self.d)
        if abs(self.k).min() < 1e-12:
            raise NotAWave("a term of frequency zero does not die away in the cusp")
        self.images = {"a": self.a, "b": self.b, "A": self.a.conj().T, "B": self.b.conj().T}
        spin = np.stack([np.ones_like(self.k), -1j * self.k / abs(self.k)], 1)
        self.c = c
        self.amp = np.einsum("nd,ns->nds", c, spin).reshape(len(self.k), 2 * self.d)

    def u(self, z, t):
        """Psi / t at the points, as (point, bundle, spin)"""
        out = np.zeros((len(z), 2 * self.d), complex)
        for i in range(0, len(z), 4096):
            e = np.exp(-np.outer(t[i:i + 4096], abs(self.k)) + 1j * np.outer(z[i:i + 4096], self.k.conj()).real)
            out[i:i + 4096] = e @ self.amp
        return out.reshape(len(z), self.d, 2)

    def cusp_misses(self):
        """how far the action is from unitary, and the terms from its eigenvectors under the cusp's two translations"""
        one = np.eye(self.d)
        unitary = max(abs(m @ m.conj().T - one).max() for m in (self.a, self.b))
        lw = longitude_word()
        sign = np.sign(word(lw)[0, 0].real)                       # the longitude's matrix is minus a translation
        size, miss = abs(self.c).max(), 0.0
        for m, p in ((self.a, 1.0), (sign * word(lw, self.images), LONGITUDE)):
            turn = np.exp(1j * (self.k.conj() * p).real)[:, None]
            miss = max(miss, abs(self.c @ m.T - turn * self.c).max() / size)
        return float(unitary), float(miss)

    def section_miss(self, n=6):
        """the worst relative failure of Psi(gP) = R(g) (x) U Psi(P) over points of the four faces"""
        worst = 0.0
        x, y, _ = hexagon(n)
        for centre, w in FACES:
            z, t = centre + x + 1j * y, np.sqrt(1 - x * x - y * y)
            g = word(w)
            z1, t1 = move(g, z, t)
            left = self.u(z1, t1) * t1[:, None, None]
            right = np.einsum("de,pst,pet->pds", word(w, self.images), rotation(g, z, t), self.u(z, t) * t[:, None, None])
            worst = max(worst, abs(left - right).max() / max(abs(left).max(), 1e-300))
        return float(worst)


def current(u):
    """j = u* sigma u, summed over the bundle: (point, 3)"""
    return np.einsum("pds,ast,pdt->pa", u.conj(), SIGMA, u).real


# ---- the quadrature --------------------------------------------------------------------------------------------------------
def hexagon(n):
    """points and weights on the hexagon of Z[w] about 0 (its neighbours at distance 1): six triangles, n x n Gauss each"""
    s, w = np.polynomial.legendre.leggauss(n)
    s, w = (s + 1) / 2, w / 2
    r, q = np.meshgrid(s, s, indexing="ij")
    wt = np.outer(w * s, w)
    xs, ys, ws = [], [], []
    for i in range(6):
        p0, p1 = (np.exp(1j * np.pi * (1 / 6 + j / 3)) / math.sqrt(3) for j in (i, i + 1))
        p = r * (p0 + q * (p1 - p0))
        xs.append(p.real.ravel())
        ys.append(p.imag.ravel())
        ws.append((wt * abs((p0.conjugate() * p1).imag)).ravel())
    return np.concatenate(xs), np.concatenate(ys), np.concatenate(ws)


def heights(slowest, n):
    """points and weights for the height above the floor, for integrands dying at least as fast as exp(-2 slowest s)"""
    end = 40 / (2 * slowest)
    edges = [0.0]
    step = 0.5
    while edges[-1] < end:
        edges.append(edges[-1] + step)
        step *= 1.6
    g, w = np.polynomial.legendre.leggauss(n)
    s = np.concatenate([(b - a) / 2 * g + (a + b) / 2 for a, b in zip(edges, edges[1:])])
    return s, np.concatenate([(b - a) / 2 * w for a, b in zip(edges, edges[1:])])


def integrals(wave, n):
    """{norm, inside, faces (the four), out (the flux leaving by each)}"""
    x, y, wt = hexagon(n)
    floor = np.sqrt(1 - x * x - y * y)
    s, ws = heights(abs(wave.k).min(), n)
    norm = inside = 0.0
    parts, out = [], []
    for centre, w in FACES:
        z = centre + x + 1j * y
        base = np.exp(-np.outer(floor, abs(wave.k)) + 1j * np.outer(z, wave.k.conj()).real)
        for si, wi in zip(s, ws):
            u = (base * np.exp(-abs(wave.k) * si)) @ wave.amp
            u = u.reshape(len(z), wave.d, 2)
            norm += wi * float((wt * (abs(u) ** 2).sum((1, 2)) / (floor + si)).sum())
            inside += wi * float((wt * 2 * (u[:, :, 0].conj() * u[:, :, 1]).real.sum(1)).sum())
        j = current(wave.u(z, floor))
        flux = -(j[:, 0] * x + j[:, 1] * y + j[:, 2] * floor) / floor * wt          # out of D, into the ball below it
        moved, _ = move(word(w), z, floor)
        parts.append(float(((moved.real - z.real - exponent(w)) * flux).sum()))
        out.append(float(flux.sum()))
    return {"norm": norm, "inside": inside, "faces": parts, "out": out}


def total(i):
    """the integral of J . df, from `integrals`"""
    return i["inside"] + sum(i["faces"]) / 2


def flow(a, b, terms, n=14, tol=TOL):
    """the flow, with what it was checked on; NotAWave when a check misses by more than `tol`"""
    wave = Wave(a, b, terms)
    unitary, cusp = wave.cusp_misses()
    if unitary > tol:
        raise NotAWave("the action is not unitary: it misses by %.1e" % unitary)
    if cusp > tol:
        raise NotAWave("a term is not an eigenvector of the cusp's translations at its frequency: it misses by %.1e" % cusp)
    section = wave.section_miss()
    if section > tol:
        raise NotAWave("the series is not a section of the bundle: its law under a face's pairing misses by %.1e" % section)
    coarse, fine = integrals(wave, max(4, n - 4)), integrals(wave, n)
    value = lambda i: total(i) / i["norm"]
    out = fine["out"]
    leak = max(abs(out[i] + out[j]) for i, j in enumerate(partners(FACES))) / fine["norm"]
    moved = abs(value(fine) - value(coarse))
    if leak > tol:
        raise NotAWave("what leaves by a face does not come back by its partner: %.1e of the norm" % leak)
    if moved > tol:
        raise NotAWave("the quadrature is not fine enough: the flow moves by %.1e; give a larger n" % moved)
    return {"flow": value(fine), "norm": fine["norm"], "terms": len(wave.k), "rank": wave.d,
            "misses": {"unitary": unitary, "cusp": cusp, "section": section, "partners": leak, "quadrature": moved}}


def flows(a, b, waves, n=14, tol=TOL):
    """for several waves of one bundle: (the flows that do not depend on the basis chosen among them, in rising order; the
    matrix of the current's flow; the matrix of the inner products). Each wave is checked as `flow` checks it. The current of
    a sum has cross terms, so the matrix F_ij = integral of (Psi_i* sigma Psi_j) . df is found from the sums Psi_i + Psi_j and
    Psi_i + i Psi_j, and the flows are the eigenvalues of F against the inner products"""
    for terms in waves:
        flow(a, b, terms, n, tol)
    m = len(waves)
    scaled = lambda terms, s: [(k, s * np.atleast_1d(np.asarray(c, complex))) for k, c in terms]
    pair = lambda terms: (lambda i: np.array([total(i), i["norm"]]))(integrals(Wave(a, b, terms), n))
    own = [pair(terms) for terms in waves]
    both = np.zeros((2, m, m), complex)
    for i in range(m):
        both[:, i, i] = own[i]
        for j in range(i + 1, m):
            plus = pair(scaled(waves[i], 1) + scaled(waves[j], 1)) - own[i] - own[j]           # 2 Re F_ij
            turned = pair(scaled(waves[i], 1) + scaled(waves[j], 1j)) - own[i] - own[j]        # -2 Im F_ij
            both[:, i, j] = (plus - 1j * turned) / 2
            both[:, j, i] = both[:, i, j].conj()
    f, g = both
    low = np.linalg.inv(np.linalg.cholesky(g))
    return np.linalg.eigvalsh(low @ f @ low.conj().T), f, g


def _number(v):
    return complex(*v) if isinstance(v, (list, tuple)) else complex(v)


def read(d):
    """(a, b, terms) from the file's table"""
    m = lambda x: np.array([[_number(v) for v in row] for row in x])
    return m(d["a"]), m(d["b"]), [(_number(k), [_number(v) for v in c]) for k, c in d["terms"]]


def main(argv):
    if len(argv) != 1:
        print(__doc__)
        return 1
    try:
        with open(argv[0], encoding="utf-8") as fh:
            got = flow(*read(json.load(fh)))
    except (OSError, ValueError, KeyError, TypeError) as exc:          # NotAWave is a ValueError
        print("refused: %s" % exc)
        return 1
    print("flow %.10f, norm %.10f, %d terms, rank %d" % (got["flow"], got["norm"], got["terms"], got["rank"]))
    print("checked, each by how much it misses: " + ", ".join("%s %.1e" % kv for kv in got["misses"].items()))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
