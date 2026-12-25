"""sm3 (fam1-v1-unset-06), Q0280: the group <L, R> on the card's section S_k, by values at integer nodes.

An element of the kernel, or any word, is kept by its values (sheet', t1', t2') at the nodes (i, j), i + j <= m, on the two
sheets. A function given by a polynomial of degree <= m modulo 3^m is fixed by those values, and Newton's forward
differences D_ij are the falling-factorial coefficients times i! j!. No polynomial coefficient is formed."""
import numpy as np

MOVES = {"L": lambda x, y, z, n: (x, z, (x * z - y) % n), "R": lambda x, y, z, n: (z, y, (y * z - x) % n),
         "l": lambda x, y, z, n: (x, (x * y - z) % n, y), "r": lambda x, y, z, n: ((x * y - z) % n, y, x)}
OPP = {"L": "l", "l": "L", "R": "r", "r": "R"}


def inv3(a, q):
    """inverse of units modulo q = 3^s, by Newton"""
    x = a % 3
    for _ in range(5):
        x = x * (2 - a * x) % q
    assert ((a * x - 1) % q == 0).all()
    return x


class Section:
    def __init__(self, k):
        self.k, self.m = k, k - 2
        m, self.q, self.N = self.m, 3 ** self.m, 3 ** k
        self.nodes = [(i, d - i) for d in range(m + 1) for i in range(d + 1)]
        ix = {n: a for a, n in enumerate(self.nodes)}
        n = len(self.nodes)
        bi = [[1 if j == 0 else 0 for j in range(m + 1)] for _ in range(m + 1)]
        for a in range(1, m + 1):
            for b in range(1, m + 1):
                bi[a][b] = bi[a - 1][b - 1] + bi[a - 1][b]
        self.D = np.array([[(-1) ** (i + j - a - b) * bi[i][a] * bi[j][b] if a <= i and b <= j else 0
                            for a, b in self.nodes] for i, j in self.nodes], dtype=np.int64)
        self.sh = np.repeat([0, 1], n)
        self.t1 = np.tile([i for i, _ in self.nodes], 2).astype(np.int64)
        self.t2 = np.tile([j for _, j in self.nodes], 2).astype(np.int64)
        self.n = n
        self.ni, self.nj = [np.array(c) for c in zip(*self.nodes)]
        self.bt = np.zeros((self.q, m + 1), dtype=np.int64)         # binomials t over i modulo q
        self.bt[0, 0] = 1
        for a in range(1, self.q):
            self.bt[a, 0] = 1
            self.bt[a, 1:] = (self.bt[a - 1, 1:] + self.bt[a - 1, :-1]) % self.q
        self.one = (self.sh.copy(), self.t1 % self.q, self.t2 % self.q)
        self.gen = {w: self.act(w) for w in "LRlr"}
        fac = [1]
        for i in range(1, m + 1):
            fac.append(fac[-1] * i)
        self.w = np.array([fac[i] * fac[j] for i, j in self.nodes])
        self.keep = self.w % 3 ** m != 0
        self.col = [(c, a) for c in range(4) for a in range(n) if self.keep[a]]

    def third(self, a1, a2, eps):
        """the root a3 = eps mod 3 of a3^2 - 3 a1 a2 a3 + a1^2 + a2^2 modulo 3^(k-1)"""
        q = 3 ** (self.k - 1)
        z = eps % q
        for _ in range(6):
            f = (z * z - 3 * (a1 * a2 % q) * z + a1 * a1 + a2 * a2) % q
            z = (z - f * inv3((2 * z - 3 * a1 * a2) % q, q)) % q
        assert ((z * z - 3 * (a1 * a2 % q) * z + a1 * a1 + a2 * a2) % q == 0).all()
        return z

    def act(self, w):
        q = 3 ** (self.k - 1)
        a1, a2 = 1 + 3 * self.t1, 1 + 3 * self.t2
        a3 = self.third(a1, a2, self.sh + 1)
        b = [v // 3 for v in MOVES[w](3 * a1, 3 * a2, 3 * a3, 3 * q)]
        s1, s2 = [np.where(v % 3 == 1, 1, -1) for v in b[:2]]
        b1, b2, b3 = b[0] * s1 % q, b[1] * s2 % q, b[2] * s1 * s2 % q
        assert (b1 % 3 == 1).all() and (b2 % 3 == 1).all()
        return (b3 % 3 - 1, (b1 - 1) // 3, (b2 - 1) // 3)

    def mul(self, g, h):
        """g after h"""
        q, n = self.q, self.n
        co = [(g[c].reshape(2, n) @ self.D.T) % q for c in (1, 2)]
        K = self.bt[h[1]][:, self.ni] * self.bt[h[2]][:, self.nj] % q
        s = g[0].reshape(2, n)[:, 0]
        return (s[h[0]], (co[0][h[0]] * K).sum(1) % q, (co[1][h[0]] * K).sum(1) % q)

    def isone(self, g):
        return all(np.array_equal(a, b) for a, b in zip(g, self.one))

    def key(self, g):
        return b"".join(np.asarray(x, dtype=np.int64).tobytes() for x in g)

    def diff(self, g):
        """forward differences of the four shifts, in the card's order of components; None if a sheet moves"""
        if not np.array_equal(g[0], self.sh):
            return None
        d = np.stack([(g[c].reshape(2, self.n)[e] - self.one[c].reshape(2, self.n)[e]) for e in (0, 1) for c in (1, 2)])
        return (d @ self.D.T) % self.q

    def coordinates(self, g):
        """the card's vector: falling-factorial residues 3^(e-1) v; None unless g is trivial one level down"""
        d = self.diff(g)
        if d is None or (d % 3 ** (self.m - 1)).any():
            return None
        d = d // 3 ** (self.m - 1)
        out = []
        for c, a in self.col:
            u = int(self.w[a])
            while u % 3 == 0:
                u //= 3
            out.append(int(d[c, a]) * u % 3)                    # u = +-1 mod 3 is its own inverse
        rest = [int(d[c, a]) for c in range(4) for a in range(self.n) if not self.keep[a]]
        return np.array(out) if not any(rest) else None


def down(g, S, T):
    """an element on the section S seen on the lower section T"""
    ix = {n: a for a, n in enumerate(S.nodes)}
    pick = [ix[n] + e * S.n for e in (0, 1) for n in T.nodes]
    return (g[0][pick], g[1][pick] % T.q, g[2][pick] % T.q)
