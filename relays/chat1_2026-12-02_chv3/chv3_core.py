"""Core for card CH-V3 (listening to Voice 3, quantization), the web seat's own code.

Exact arithmetic over F_p (p prime, p = 1 mod 240 N, p < 2^26 so int64 products cannot overflow), with every root of
unity written as zeta^k for one primitive M-th root zeta, M = 240 N.

The objects, all in the object's own terms:
- A: a primitive 2N-th root of unity (A^N = -1); lam = A^-2 is a primitive N-th root, mu = A^-1 its square root.
- The Chekhov-Fock square-root algebra of the once-punctured torus: Z1, Z2, Z3 with Z1 Z2 = lam Z2 Z1, Z2 Z3 = lam Z3 Z2,
  Z3 Z1 = lam Z1 Z3. Its N-dimensional irreducibles: Z1 = a C, Z2 = b S, Z3 = c (Z1 Z2)^-1 (C = diag(lam^k), S the
  cyclic shift). Shadow shears w_i = Z_i^N; the N values of c with the same c^N are the N puncture weights.
- The quantum trace of the three curves x = (1,0), y = (0,1), z = (1,1): X = [Z1 Z2] + [Z1^-1 Z2^-1] + [Z1 Z2^-1] and its
  cyclic images, Weyl ordered ([Z1^i Z2^j] = mu^(-ij) Z1^i Z2^j). These satisfy the skein algebra's relations
  A x y - A^-1 y x = (A^2 - A^-2) z (cyclically); the core checks this on every representation it builds.
- The mapping class group acts on the skein algebra: tau = (x, y, z) -> (y, z, x); S = (x, y, z) -> (y, x, A x y - A^2 z);
  T = (x, y, z) -> (x, z, A^-1 x z - A^-2 y). The core checks that each image triple satisfies the relations.
"""
import numpy as np


def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


def find_prime(M, lo=1 << 24, skip=0):
    k = lo // M + 1
    found = 0
    while True:
        p = k * M + 1
        if p >= (1 << 26):
            raise ValueError("no prime below 2^26")
        if is_prime(p):
            if found == skip:
                return p
            found += 1
        k += 1


def prim_root(p):
    n = p - 1
    fac, m, d = [], n, 2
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


class Field:
    def __init__(self, N, skip=0):
        self.N = N
        self.M = 240 * N
        self.p = find_prime(self.M, skip=skip)
        self.g = prim_root(self.p)
        self.zeta = pow(self.g, (self.p - 1) // self.M, self.p)
        self._dlog = None

    def e(self, k, den):
        """exp(2 pi i k / den) as zeta^(k M / den); den must divide M."""
        assert self.M % den == 0
        return pow(self.zeta, (k * (self.M // den)) % self.M, self.p)

    def inv(self, a):
        return pow(int(a) % self.p, self.p - 2, self.p)

    def dlog(self, a):
        """discrete log base g, baby-step giant-step."""
        p, g = self.p, self.g
        m = int((p - 1) ** 0.5) + 1
        if self._dlog is None:
            tab, cur = {}, 1
            for j in range(m):
                tab.setdefault(cur, j)
                cur = cur * g % p
            self._dlog = (tab, pow(g, (p - 1 - m) % (p - 1), p), m)
        tab, gm, m = self._dlog
        y = int(a) % p
        for i in range(m + 1):
            if y in tab:
                return (i * m + tab[y]) % (p - 1)
            y = y * gm % p
        raise ValueError("no log")

    def roots(self, a, k):
        """all k-th roots of a in F_p (empty if none)."""
        p = self.p
        a = int(a) % p
        if a == 0:
            return [0]
        L = self.dlog(a)
        d = int(np.gcd(k, p - 1))
        if L % d:
            return []
        # solve k t = L mod p-1
        kk, LL, mm = k // d, L // d, (p - 1) // d
        t0 = (LL * pow(kk, -1, mm)) % mm
        return sorted({pow(self.g, t0 + j * mm, p) for j in range(d)})


# ---------- matrices over F_p ----------
def mm(Pm, X, Y):
    return (X @ Y) % Pm


def mmul(F, *Ms):
    out = Ms[0]
    for Mx in Ms[1:]:
        out = (out @ Mx) % F.p
    return out


def eye(n):
    return np.eye(n, dtype=np.int64)


def rank_basis(F, vecs):
    """row-reduce a list of vectors; return the echelon basis rows (list) and pivots."""
    p = F.p
    rows, piv = [], []
    for v in vecs:
        v = np.array(v, dtype=np.int64) % p
        for r, c in zip(rows, piv):
            if v[c]:
                v = (v - v[c] * r) % p
        nz = np.nonzero(v)[0]
        if len(nz):
            c = nz[0]
            v = (v * F.inv(v[c])) % p
            # keep rows reduced
            for i in range(len(rows)):
                if rows[i][c]:
                    rows[i] = (rows[i] - rows[i][c] * v) % p
            rows.append(v)
            piv.append(c)
    return rows, piv


def nullspace(F, Mx):
    """basis of {v : Mx v = 0} over F_p."""
    p = F.p
    A = np.array(Mx, dtype=np.int64) % p
    m, n = A.shape
    A = A.copy()
    pivc, r = [], 0
    for c in range(n):
        if r >= m:
            break
        nz = np.nonzero(A[r:, c])[0]
        if len(nz) == 0:
            continue
        i = r + nz[0]
        if i != r:
            A[[r, i]] = A[[i, r]]
        A[r] = (A[r] * F.inv(A[r, c])) % p
        col = A[:, c].copy()
        col[r] = 0
        nzr = np.nonzero(col)[0]
        if len(nzr):
            A[nzr] = (A[nzr] - np.outer(col[nzr], A[r])) % p
        pivc.append(c)
        r += 1
    free = [c for c in range(n) if c not in pivc]
    basis = []
    for f in free:
        v = np.zeros(n, dtype=np.int64)
        v[f] = 1
        for i, c in enumerate(pivc):
            v[c] = (-A[i, f]) % p
        basis.append(v)
    return basis


# ---------- the representation ----------
class Rep:
    """the N-dimensional Chekhov-Fock irreducible with Z1 = a C, Z2 = b S, Z3 = c (Z1 Z2)^-1, A = e(t / 2N)."""

    def __init__(self, F, t, a, b, c):
        N, p = F.N, F.p
        self.F, self.N, self.t = F, N, t
        self.A = F.e(t, 2 * N)
        self.Ai = F.inv(self.A)
        self.lam = self.Ai * self.Ai % p
        self.mu = self.Ai
        self.a, self.b, self.c = a % p, b % p, c % p
        lam = self.lam
        C = np.diag([pow(lam, k, p) for k in range(N)]).astype(np.int64)
        Ci = np.diag([pow(lam, (N - k) % N, p) for k in range(N)]).astype(np.int64)
        S = np.zeros((N, N), dtype=np.int64)
        for k in range(N):
            S[(k + 1) % N, k] = 1
        Si = S.T.copy()
        ai, bi, ci = F.inv(a), F.inv(b), F.inv(c)
        Z1, Z1i = (a * C) % p, (ai * Ci) % p
        Z2, Z2i = (b * S) % p, (bi * Si) % p
        Z3 = (c * mmul(F, Z2i, Z1i)) % p
        Z3i = (ci * mmul(F, Z1, Z2)) % p
        self.Z = (Z1, Z2, Z3)
        self.Zi = (Z1i, Z2i, Z3i)
        mu_i = F.inv(self.mu)

        def tr(i, j):
            P, Pi, Q, Qi = self.Z[i], self.Zi[i], self.Z[j], self.Zi[j]
            t1 = (mu_i * mmul(F, P, Q)) % p          # [P Q] = mu^-1 P Q
            t2 = (mu_i * mmul(F, Pi, Qi)) % p        # [P^-1 Q^-1] = mu^-1 P^-1 Q^-1
            t3 = (self.mu * mmul(F, P, Qi)) % p      # [P Q^-1] = mu^+1 P Q^-1
            return (t1 + t2 + t3) % p

        self.X, self.Y, self.Zc = tr(0, 1), tr(1, 2), tr(2, 0)
        lamN = pow(lam, N * (N + 1) // 2, p)
        self.w = (pow(a, N, p), pow(b, N, p),
                  pow(c, N, p) * F.inv(pow(a * b % p, N, p)) % p * F.inv(lamN) % p)
        self.H = c * F.inv(self.mu) % p

    def gens(self):
        return (self.X, self.Y, self.Zc)


def check_relations(F, A, X, Y, Z):
    p = F.p
    Ai = F.inv(A)
    k = (A * A - Ai * Ai) % p
    bad = 0
    for (P, Q, R) in ((X, Y, Z), (Y, Z, X), (Z, X, Y)):
        r = (A * mmul(F, P, Q) - Ai * mmul(F, Q, P) - k * R) % p
        bad += int(np.count_nonzero(r))
    return bad == 0


def casimir(F, A, X, Y, Z):
    """the boundary element A xyz - A^2 x^2 - A^-2 y^2 - A^2 z^2 + A^2 + A^-2 (Bullock-Przytycki form)."""
    p = F.p
    Ai = F.inv(A)
    A2, Ai2 = A * A % p, Ai * Ai % p
    I = eye(len(X))
    return (A * mmul(F, X, Y, Z) - A2 * mmul(F, X, X) - Ai2 * mmul(F, Y, Y) - A2 * mmul(F, Z, Z)
            + (A2 + Ai2) * I) % p


def act(F, A, g, X, Y, Z):
    """images of x, y, z under the mapping class g in {'tau', 'S', 'T', 'id'}."""
    p = F.p
    Ai = F.inv(A)
    if g == 'id':
        return X, Y, Z
    if g == 'tau':
        return Y, Z, X
    if g == 'S':
        W = (A * mmul(F, X, Y) - A * A % p * Z) % p
        return Y, X, W
    if g == 'T':
        W = (Ai * mmul(F, X, Z) - Ai * Ai % p * Y) % p
        return X, Z, W
    raise ValueError(g)


def cheb(F, Mx, n):
    """Chebyshev T_n(Mx) with T_0 = 2, T_1 = x."""
    I = eye(len(Mx))
    if n == 0:
        return (2 * I) % F.p
    T0, T1 = (2 * I) % F.p, Mx % F.p
    for _ in range(n - 1):
        T0, T1 = T1, (mmul(F, Mx, T1) - T0) % F.p
    return T1


def scalar_of(Mx):
    d = Mx[0, 0]
    if np.count_nonzero(Mx - d * np.eye(len(Mx), dtype=np.int64)):
        return None
    return int(d)


# ---------- the generated algebra ----------
def algebra(F, gens):
    """basis (flattened, echelon) of the unital algebra generated by gens."""
    N = len(gens[0])
    I = eye(N)
    rows, piv = rank_basis(F, [I.flatten()])
    frontier = [I]
    mats = [I]
    while frontier:
        new = []
        for Bm in frontier:
            for G in gens:
                Pm = mmul(F, G, Bm)
                before = len(rows)
                rows, piv = rank_basis_add(F, rows, piv, Pm.flatten())
                if len(rows) > before:
                    new.append(Pm)
                    mats.append(Pm)
        frontier = new
    return mats


def rank_basis_add(F, rows, piv, v):
    p = F.p
    v = np.array(v, dtype=np.int64) % p
    for r, c in zip(rows, piv):
        if v[c]:
            v = (v - v[c] * r) % p
    nz = np.nonzero(v)[0]
    if len(nz):
        c = nz[0]
        v = (v * F.inv(v[c])) % p
        rows = [((r - r[c] * v) % p) if r[c] else r for r in rows]
        rows = rows + [v]
        piv = piv + [c]
    return rows, piv


def radical(F, mats):
    """trace-form radical {b in B : tr(b c) = 0 for all c in B} (valid for p > N); returns matrices."""
    p = F.p
    n = len(mats)
    G = np.zeros((n, n), dtype=np.int64)
    for i in range(n):
        for j in range(n):
            G[i, j] = int(np.trace(mmul(F, mats[i], mats[j]))) % p
    ns = nullspace(F, G)
    out = []
    for v in ns:
        Mx = np.zeros_like(mats[0])
        for coef, Bm in zip(v, mats):
            if coef:
                Mx = (Mx + int(coef) * Bm) % p
        out.append(Mx)
    return out


def span_cols(F, vecs, N):
    rows, piv = rank_basis(F, [v for v in vecs])
    return rows


def apply_to_space(F, mats, space_rows, N):
    """span of {m v : m in mats, v in space}."""
    vecs = []
    for Mx in mats:
        for v in space_rows:
            vecs.append(mmul(F, Mx, v.reshape(N, 1)).flatten())
    if not vecs:
        return []
    return rank_basis(F, vecs)[0]


def common_kernel(F, mats, N):
    if not mats:
        return [r for r in eye(N)]
    big = np.vstack(mats)
    return nullspace(F, big)


def restricted_dim(F, gens, sub_rows, quot_rows, N):
    """dimension of the algebra generated by gens acting on U2/U1 (U1 = quot_rows span, U2 = sub_rows span, U1 in U2)."""
    # basis of U2 extending U1
    U1 = list(quot_rows)
    rows, piv = rank_basis(F, U1)
    ext = []
    for v in sub_rows:
        before = len(rows)
        rows, piv = rank_basis_add(F, rows, piv, v)
        if len(rows) > before:
            ext.append(v)
    k = len(ext)
    if k == 0:
        return 0, 0
    Bmat = np.array(U1 + ext, dtype=np.int64).T  # N x (dim U2)
    induced = []
    for G in gens:
        img = mmul(F, G, Bmat)  # columns
        sol = solve_cols(F, Bmat, img)
        induced.append(sol[len(U1):, len(U1):] % F.p)
    alg = algebra(F, induced)
    return k, len(alg)


def solve_cols(F, Bmat, img):
    """solve Bmat X = img (Bmat full column rank)."""
    p = F.p
    n, k = Bmat.shape
    aug = np.hstack([Bmat, img]) % p
    A = aug.copy()
    r = 0
    pivc = []
    for c in range(k):
        nz = np.nonzero(A[r:, c])[0]
        i = r + nz[0]
        if i != r:
            A[[r, i]] = A[[i, r]]
        A[r] = (A[r] * F.inv(A[r, c])) % p
        col = A[:, c].copy()
        col[r] = 0
        nzr = np.nonzero(col)[0]
        if len(nzr):
            A[nzr] = (A[nzr] - np.outer(col[nzr], A[r])) % p
        pivc.append(c)
        r += 1
    assert not np.count_nonzero(A[k:, k:]), "not in span"
    return A[:k, k:]


def intertwiners(F, gens, gimg):
    """basis of {L : L g = g' L for each pair}."""
    N = len(gens[0])
    p = F.p
    I = eye(N)
    blocks = []
    for G, Gp in zip(gens, gimg):
        # vec(L G) = (G^T kron I) vec(L) ; vec(Gp L) = (I kron Gp) vec(L), column-major vec
        blocks.append((np.kron(G.T, I) - np.kron(I, Gp)) % p)
    ns = nullspace(F, np.vstack(blocks))
    return [v.reshape(N, N, order='F') for v in ns]


def proj_norm(F, Mx):
    v = Mx.flatten()
    nz = np.nonzero(v)[0]
    return (Mx * F.inv(v[nz[0]])) % F.p


def proj_order(F, Mx, cap=100000):
    I = eye(len(Mx))
    P = proj_norm(F, Mx)
    cur = P.copy()
    for k in range(1, cap):
        if scalar_of(cur) is not None:
            return k
        cur = proj_norm(F, mmul(F, cur, P))
    return None


def proj_closure(F, gens, cap=300000):
    gens = [proj_norm(F, g) for g in gens]
    n = len(gens[0])
    start = proj_norm(F, eye(n))
    seen = {start.tobytes()}
    frontier = [start]
    elems = [start]
    while frontier:
        new = []
        for Mx in frontier:
            for G in gens:
                P = proj_norm(F, mmul(F, Mx, G))
                key = P.tobytes()
                if key not in seen:
                    seen.add(key)
                    new.append(P)
                    elems.append(P)
                    if len(seen) >= cap:
                        return None, elems
        frontier = new
    return len(seen), elems


def proj_order_bsgs(F, g, B=3000, imax=3000):
    """exact projective order of g in PGL(d, F_p) if it is at most B * imax, else None (baby-step giant-step)."""
    P = proj_norm(F, g)
    n = len(g)
    base = {}
    cur = proj_norm(F, eye(n))
    for j in range(B):
        key = cur.tobytes()
        if key in base:
            return j - base[key] if base[key] == 0 else None
        base[key] = j
        cur = proj_norm(F, mmul(F, cur, P))
    # cur = g^B (projectively); giant steps g^(iB)
    GB = cur
    cur = GB
    for i in range(1, imax + 1):
        key = cur.tobytes()
        if key in base:
            return i * B - base[key]
        cur = proj_norm(F, mmul(F, cur, GB))
    return None
