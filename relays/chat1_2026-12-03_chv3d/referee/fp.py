"""Referee's own F_p linear algebra (int64, p < 2^26)."""
import numpy as np
from sympy.polys.domains import ZZ
from sympy.polys.galoistools import gf_factor


def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


def pick_prime(M, start, avoid_mod=None):
    k = start // M + 1
    while True:
        p = k * M + 1
        if p >= (1 << 26):
            raise ValueError
        if is_prime(p) and (avoid_mod is None or (p - 1) % avoid_mod != 0):
            return p
        k += 1


def prim_root(p):
    n, fac, m, d = p - 1, [], p - 1, 2
    while d * d <= m:
        if m % d == 0:
            fac.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        fac.append(m)
    g = 2
    while any(pow(g, n // q, p) == 1 for q in fac):
        g += 1
    return g


def mul(p, *Ms):
    out = Ms[0] % p
    for M in Ms[1:]:
        out = (out @ M) % p
    return out


def rref(p, A):
    """reduced row echelon form; returns (R, pivots)."""
    A = np.array(A, dtype=np.int64) % p
    m, n = A.shape
    piv = []
    r = 0
    for c in range(n):
        if r >= m:
            break
        nz = np.nonzero(A[r:, c])[0]
        if len(nz) == 0:
            continue
        i = r + nz[0]
        if i != r:
            A[[r, i]] = A[[i, r]]
        A[r] = (A[r] * pow(int(A[r, c]), p - 2, p)) % p
        col = A[:, c].copy()
        col[r] = 0
        nzr = np.nonzero(col)[0]
        if len(nzr):
            A[nzr] = (A[nzr] - np.outer(col[nzr], A[r]) % p) % p
        piv.append(c)
        r += 1
    return A[:r], piv


def rank(p, A):
    return len(rref(p, A)[1])


def kernel(p, A):
    """basis (list of vectors) of {v : A v = 0}."""
    A = np.array(A, dtype=np.int64)
    n = A.shape[1]
    R, piv = rref(p, A)
    free = [c for c in range(n) if c not in set(piv)]
    out = []
    for f in free:
        v = np.zeros(n, dtype=np.int64)
        v[f] = 1
        for i, c in enumerate(piv):
            v[c] = (-R[i, f]) % p
        out.append(v)
    return out


def solve(p, B, Y):
    """X with B X = Y, B full column rank (columns)."""
    n, k = B.shape
    R, piv = rref(p, np.hstack([B, Y]))
    assert piv[:k] == list(range(k)) and (len(piv) == k), 'not solvable/full rank'
    return R[:k, k:] % p


def charpoly(p, M):
    """det(xI - M) coefficients, highest first, via Hessenberg-free Faddeev-LeVerrier (p > d)."""
    d = len(M)
    I = np.eye(d, dtype=np.int64)
    coeffs = [1]
    Mk = I.copy()
    for k in range(1, d + 1):
        AM = mul(p, M, Mk)
        ck = (-int(np.trace(AM) % p)) % p * pow(k, p - 2, p) % p
        coeffs.append(ck)
        Mk = (AM + ck * I) % p
    return coeffs


def factor(p, coeffs):
    lc, fs = gf_factor([int(c) % p for c in coeffs], p, ZZ)
    return [([int(x) % p for x in f], e) for f, e in fs]


class Echelon:
    """incremental RREF of row vectors (p < 2^24 so that a full reduction fits in int64)."""

    def __init__(self, p, n):
        self.p, self.n = p, n
        self.R = np.zeros((0, n), dtype=np.int64)
        self.piv = []

    def reduce(self, v):
        v = np.array(v, dtype=np.int64) % self.p
        if self.piv:
            v = (v - (v[self.piv] @ self.R) % self.p) % self.p
        return v

    def add(self, v):
        p = self.p
        v = self.reduce(v)
        nz = np.nonzero(v)[0]
        if not len(nz):
            return False
        c = nz[0]
        v = (v * pow(int(v[c]), p - 2, p)) % p
        if self.piv:
            col = self.R[:, c].copy()
            self.R = (self.R - np.outer(col, v) % p) % p
        self.R = np.vstack([self.R, v])
        self.piv.append(c)
        return True

    def __len__(self):
        return len(self.piv)


def algebra_dim(p, gens):
    d = len(gens[0])
    I = np.eye(d, dtype=np.int64)
    E = Echelon(p, d * d)
    E.add(I.flatten())
    frontier = [I]
    while frontier and len(E) < d * d:
        new = []
        for B in frontier:
            for G in gens:
                P = mul(p, G, B)
                if E.add(P.flatten()):
                    new.append(P)
                    if len(E) == d * d:
                        break
            if len(E) == d * d:
                break
        frontier = new
    return len(E)


def spin(p, gens, vecs):
    d = len(gens[0])
    E = Echelon(p, d)
    frontier = []
    for v in vecs:
        if E.add(v):
            frontier.append(np.array(v, dtype=np.int64) % p)
    while frontier:
        new = []
        for v in frontier:
            for G in gens:
                w = (G @ v) % p
                if E.add(w):
                    new.append(w)
        frontier = new
    return E


def proj_order(p, M, cap=100000):
    d = len(M)

    def norm(X):
        v = X.flatten()
        i = np.nonzero(v)[0][0]
        return (X * pow(int(v[i]), p - 2, p)) % p
    P = norm(M)
    cur = P.copy()
    for k in range(1, cap):
        s = cur[0, 0]
        if np.count_nonzero(cur - s * np.eye(d, dtype=np.int64)) == 0:
            return k
        cur = norm(mul(p, cur, P))
    return None
