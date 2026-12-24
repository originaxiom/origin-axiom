"""sm3 (fam1-v1-unset-06), Q0217 EL1: the group <C, S> on the cusp orbit mod 3^k by a polycyclic closure of its own.

A point (3a, 3b, 3c) mod 3^k has a, b, c mod 3^e with e = k - 1. Over a corner (c0, c1, c2) in {1, 2}^3 it is
a = c0 + 3u, b = c1 + 3v and c the Hensel root of a^2 + b^2 + c^2 = 3abc. A group element is a power series in (3u, 3v)
over the 3-adic integers, so mod 3^e a polynomial of degree < e, fixed by its values at the nodes u + v < e. An element
is kept as those values: (a', b') and the target corner. Composition evaluates by Newton's forward differences."""
import itertools
import numpy as np


class Group:
    """what the closure needs of a representation: one, gen, mul, disp"""

    def isone(self, g):
        return np.array_equal(g, self.one)

    def key(self, g):
        return (self.disp(g) % 3).tobytes()

    def power(self, g, n):
        r = self.one
        while n:
            if n & 1:
                r = self.mul(r, g)
            g = self.mul(g, g)
            n >>= 1
        return r

    def inverse(self, g):
        """by the order of g: the least power trivial mod 3, then cubes"""
        n = 1
        h = g
        while (self.disp(h) % 3).any():
            h = self.mul(h, g)
            n += 1
        # h = g^n is trivial mod 3, so its order is a power of 3
        t, m = h, 1
        while not self.isone(t):
            t = self.power(t, 3)
            m *= 3
        return self.power(g, n * m - 1)


class Chart(Group):
    def __init__(self, e, planted=False):
        self.e, self.q = e, 3 ** e
        self.sgn = 1 if planted else -1
        self.corners = list(itertools.product((1, 2), repeat=3))
        self.nodes = [(i, j) for i in range(e) for j in range(e - i)]
        self.nix = {n: t for t, n in enumerate(self.nodes)}
        m = len(self.nodes)
        # D: values at nodes -> forward differences at 0
        D = np.zeros((m, m), dtype=np.int64)
        binom = [[1]]
        for r in range(1, e + 1):
            binom.append([1] + [binom[-1][s - 1] + binom[-1][s] for s in range(1, r)] + [1])
        for (i, j), t in self.nix.items():
            for a in range(i + 1):
                for b in range(j + 1):
                    D[t, self.nix[(a, b)]] = (-1) ** (i + j - a - b) * binom[i][a] * binom[j][b]
        self.D = D
        self.u = np.array([n[0] for n in self.nodes])
        self.v = np.array([n[1] for n in self.nodes])
        C = np.array(self.corners)
        self.c = np.repeat(np.arange(8), m)
        self.A = C[self.c, 0] + 3 * np.tile(self.u, 8)
        self.B = C[self.c, 1] + 3 * np.tile(self.v, 8)
        self.Z = self.lift(self.A, self.B, C[self.c, 2])
        self.one = np.stack([self.A, self.B, self.Z]) % self.q
        self.gen = {"C": np.stack([self.one[1], self.one[2], self.one[0]]),
                    "S": np.stack([self.one[1], self.one[0], (3 * self.one[0] * self.one[1] + self.sgn * self.one[2]) % self.q])}

    def lift(self, a, b, z0):
        """the root z = z0 mod 3 of z^2 - 3ab z + a^2 + b^2 = 0 mod 3^e (z0 a unit), by Newton"""
        q = self.q
        z = np.array(z0) % q
        inv = lambda t: np.array([pow(int(s), -1, q) for s in t])
        for _ in range(5):
            f = (z * z - 3 * a * b % q * z + a * a + b * b) % q
            z = (z - f * inv((2 * z - 3 * a * b) % q)) % q
        assert not ((z * z - 3 * a * b % q * z + a * a + b * b) % q).any()
        return z

    def coeffs(self, g):
        """the Newton coefficients of g, per corner and coordinate"""
        m = len(self.nodes)
        return np.einsum("ij,ckj->cki", self.D, g.reshape(3, 8, m).transpose(1, 0, 2)) % self.q

    def mul(self, g, h):
        """g after h"""
        e, q = self.e, self.q
        cor = ((h[0] % 3 - 1) * 4 + (h[1] % 3 - 1) * 2 + h[2] % 3 - 1).astype(int)
        u, v = h[0] // 3, h[1] // 3                         # representatives in [0, 3^(e-1))
        bu, bv = [np.ones_like(u)], [np.ones_like(v)]
        for i in range(1, e):
            bu.append(bu[-1] * (u - i + 1) // i)
            bv.append(bv[-1] * (v - i + 1) // i)
        bu, bv = [x % q for x in bu], [x % q for x in bv]
        K = np.stack([bu[i] * bv[j] % q for i, j in self.nodes])   # node polynomial values at h's images
        F = self.coeffs(g)[cor]                                    # (points, 3, nodes)
        return np.einsum("pkn,np->kp", F, K) % q

    def disp(self, g):
        """(a', b', c') - (a, b, c) at the nodes, mod 3^e"""
        return (g - self.one) % self.q


class Points(Group):
    """the same group as permutations of every point (3a, 3b, 3c) mod 3^k, with no chart"""

    def __init__(self, k, planted=False):
        N, s = 3 ** k, 1 if planted else -1
        self.e, self.q = k - 1, 3 ** (k - 1)
        f = {"C": lambda t: (t[1], t[2], t[0]), "S": lambda t: (t[1], t[0], (t[0] * t[1] + s * t[2]) % N)}
        ix, pts = {(3, 3, 3): 0}, [(3, 3, 3)]
        for t in pts:
            for g in f.values():
                u = g(t)
                if u not in ix:
                    ix[u] = len(pts)
                    pts.append(u)
        self.X = np.array(pts).T // 3
        self.one = np.arange(len(pts))
        self.gen = {n: np.array([ix[g(t)] for t in pts]) for n, g in f.items()}

    def mul(self, g, h):
        return g[h]

    def disp(self, g):
        return (self.X[:, g] - self.X) % self.q


class Tower:
    """G > N_1 > N_2 > ... where N_j is trivial on (a, b, c) mod 3^j; layer j -> displacement / 3^j mod 3 at the nodes.
    N_1 is the kernel to the corners' permutation group (the level mod 9)"""

    def __init__(self, ch):
        self.ch = ch
        self.basis = {j: [] for j in range(1, ch.e)}       # (pivot, element, inverse, vector)
        self.todo = []

    def layer(self, g):
        d = self.ch.disp(g)
        if not d.any():
            return None
        for j in range(1, self.ch.e):
            if (d % 3 ** (j + 1)).any():
                assert not (d % 3 ** j).any(), "not in the kernel to mod 9"
                return j, ((d // 3 ** j) % 3).ravel()

    def sift(self, g):
        while True:
            lv = self.layer(g)
            if lv is None:
                return None
            j, vec = lv
            for piv, b, bi, w in self.basis[j]:
                c = int(vec[piv])                           # w[piv] = 1
                if c:
                    f = bi if c == 1 else self.ch.mul(bi, bi)
                    g = self.ch.mul(f, g)
                    vec = (vec - c * w) % 3
            lv2 = self.layer(g)
            if lv2 is None:
                return None
            if lv2[0] == j:
                assert np.array_equal(lv2[1], vec), "the layer map is not additive"
                return j, vec, g

    def add(self, g):
        r = self.sift(g)
        if r is None:
            return False
        j, vec, g = r
        piv = int(np.flatnonzero(vec)[0])
        if vec[piv] == 2:
            g, vec = self.ch.mul(g, g), 2 * vec % 3
        gi = self.ch.inverse(g)
        self.basis[j].append((piv, g, gi, vec))
        return True

    def elements(self):
        return [(j, b, bi) for j in sorted(self.basis) for _, b, bi, _ in self.basis[j]]


def quotient(ch):
    """the image on the 8 corners' nodes mod 3, with a transversal of words: G -> G_2"""
    key = ch.key
    tr = {key(ch.one): ch.one}
    todo = [ch.one]
    for t in todo:
        for s in ("C", "S"):
            n = ch.mul(ch.gen[s], t)
            if key(n) not in tr:
                tr[key(n)] = n
                todo.append(n)
    return key, tr


def closure(ch, log=None):
    key, tr = quotient(ch)
    inv = {k: ch.inverse(t) for k, t in tr.items()}
    T = Tower(ch)
    for t in tr.values():                                    # Schreier generators of the kernel to mod 9
        for s in ("C", "S"):
            n = ch.mul(ch.gen[s], t)
            T.add(ch.mul(inv[key(n)], n))
    gi = {s: ch.inverse(ch.gen[s]) for s in ("C", "S")}
    done, checked = set(), 0
    while True:
        els = T.elements()
        fresh = False
        for a, (ja, x, xi) in enumerate(els):
            for tag, w in ([("p", None)] + [(s, None) for s in ("C", "S")] + [(id(y), (y, yi)) for _, y, yi in els[:a]]):
                k = (id(x), tag)
                if k in done:
                    continue
                done.add(k)
                checked += 1
                if tag == "p":
                    r = ch.power(x, 3)
                elif w is None:
                    r = ch.mul(ch.mul(ch.gen[tag], x), gi[tag])
                else:
                    r = ch.mul(ch.mul(xi, w[1]), ch.mul(x, w[0]))
                if T.add(r):
                    fresh = True
        if log:
            log(len(tr), {j: len(b) for j, b in T.basis.items()}, checked)
        if not fresh:
            return ch, T, len(tr), checked
