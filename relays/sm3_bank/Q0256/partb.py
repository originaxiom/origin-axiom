"""sm3 (fam1-v1-unset-06), Q0176 part B: every <L, R>-orbit on (Z/N)^3, its two sector polynomials and its category."""
import numpy as np
from flint import nmod_mat, fmpz_mat, fmpz_poly, fmpq_poly, fmpq, nmod_poly

Q = next(q for q in range(2 ** 30 + 1, 2 ** 31) if q % 3 == 1 and all(q % f for f in range(2, 46400)))


CHARPOLY = []                                  # sizes of the orbits the traces did not refute


def points(N, planted=False):
    """all of (Z/N)^3 as indices; the maps L, R, C and the six conjugates C^j m C^-j as index arrays"""
    a = np.arange(N ** 3, dtype=np.int64)
    x, y, z = a // (N * N), (a // N) % N, a % N
    enc = lambda x, y, z: (x * N + y) * N + z
    s = 1 if planted else -1
    Lm = enc(x, z, (x * z + s * y) % N)
    Rm = enc(z, y, (y * z - x) % N)
    C = enc(y, z, x)
    Ci = enc(z, x, y)
    mv = []
    for m in (Lm, Rm):
        g = m
        for _ in range(3):
            mv.append(g)
            g = C[g[Ci]]                      # C m C^-1 as maps on points
    return Lm, Rm, C, mv


def components(maps, n):
    """orbits of a group given by generating permutations (label propagation)"""
    lab = np.arange(n)
    while True:
        old = lab
        for m in maps:
            lab = np.minimum(lab, lab[m])
            new = lab.copy()
            np.minimum.at(new, m, lab)
            lab = new
        lab = lab[lab]
        if np.array_equal(lab, old):
            return lab


def blocks(X, C, mv):
    """W on the C-orbits of X: for a representative r and a move m, m(r) = C^s(r'), kept as (r, r', s)"""
    X = np.sort(X)
    c1, c2 = C[X], C[C[X]]
    rep = np.minimum(np.minimum(X, c1), c2)
    reps = X[rep == X]
    free = C[reps] != reps
    ent = []
    for m in mv:
        t = m[reps]
        r = np.minimum(np.minimum(t, C[t]), C[C[t]])
        s = np.where(r == t, 0, np.where(C[r] == t, 1, 2))
        ent.append((np.searchsorted(reps, r), s))
    return reps, free, ent


def mats(X, C, mv):
    """W on H_0 as an integer matrix, and on H_1 as A + B w (w the primitive cube root), integer A, B"""
    reps, free, ent = blocks(X, C, mv)
    n = len(reps)
    M0, S = np.zeros((n, n), np.int64), np.zeros((3, n, n), np.int64)
    r = np.arange(n)
    for j, s in ent:
        np.add.at(M0, (r, j), 1)
        np.add.at(S, (s, r, j), 1)
    S = S[:, free][:, :, free]
    return M0, S


def charpolys_mod(M0, S, q=Q):
    w = next(pow(a, (q - 1) // 3, q) for a in range(2, 50) if pow(a, (q - 1) // 3, q) != 1)
    M1 = (S[0] + w * S[1] + (w * w % q) * S[2]) % q
    p0 = nmod_mat((M0 % q).tolist(), q).charpoly() if len(M0) else nmod_poly([1], q)
    p1 = nmod_mat(M1.tolist(), q).charpoly() if len(M1) else nmod_poly([1], q)
    return p0, p1


def half_scaled(p0, q=Q):
    """h(x) = 2^-d p0(2x) mod q"""
    d = p0.degree()
    i2 = pow(2, -1, q)
    return nmod_poly([int(p0[i]) * pow(i2, d - i, q) % q for i in range(d + 1)], q)


def exact(M0, S):
    """p_neu and S_1 over Z: the polynomial on H_1 + H_2 (over Z[w] seen as Z^2) is S_1 squared if S_1 is rational"""
    p0 = fmpz_mat(M0.tolist()).charpoly()
    n = S.shape[1]
    A, B = S[0] - S[2], S[1] - S[2]                 # A + B w with w^2 = -1 - w
    big = np.block([[A, -B], [B, A - B]])
    p2 = fmpz_mat(big.tolist()).charpoly()
    # S_1 S_1-bar = p2; S_1 is real-rational exactly when p2 is a square
    c, fac = p2.factor()
    assert c == 1 and all(e % 2 == 0 for _, e in fac)
    s1 = fmpz_poly([1])
    for f, e in fac:
        s1 *= f ** (e // 2)
    assert s1.degree() == n
    return p0, s1


QT = next(q for q in range(2 ** 20, 2 ** 19, -1) if q % 3 == 1 and all(q % f for f in range(2, 1025)))


def traces(rows, n, top=8):
    """yields tr W^j mod QT for j = 1..2 top, W given by (columns, weights) lists, one entry per row in each"""
    P = np.zeros((n, n))
    for j, w in rows:
        np.add.at(P, (np.arange(n), j), w)
    P %= QT
    yield int(np.trace(P)) % QT
    pair = lambda A, B: int(np.sum(np.einsum("ij,ji->i", A, B) % QT)) % QT
    yield pair(P, P)
    for _ in range(top - 1):
        N = sum(w[:, None] * P[j] for j, w in rows) % QT
        yield pair(P, N)
        P = N
        yield pair(P, P)


def refuted_by_traces(X, C, mv):
    """True proves that S_1 does not divide h. If it did, h = S_1 g with g monic of degree f = d_0 - d_1, so the power
    sums of g, tr(W_0^j)/2^j - tr(W_1^j), would obey Newton's identities of degree f; all of it is read mod QT"""
    reps, free, ent = blocks(X, C, mv)
    n = len(reps)
    f = n - int(free.sum())
    w = next(pow(a, (QT - 1) // 3, QT) for a in range(2, 50) if pow(a, (QT - 1) // 3, QT) != 1)
    pw = np.array([1, w, w * w % QT], dtype=float)
    one = np.ones(n)
    pos = np.cumsum(free) - 1
    rows0 = [(j, one) for j, _ in ent]
    rows1 = [(np.where(free[j], pos[j], 0)[free], np.where(free[j], pw[s], 0.0)[free]) for j, s in ent]
    i2 = pow(2, -1, QT)
    p, e = [], [1]
    for k, (a, b) in enumerate(zip(traces(rows0, n), traces(rows1, n - f)), 1):
        p.append((a * pow(i2, k, QT) - b) % QT)           # k e_k = sum_i (-1)^(i-1) e_(k-i) p_i; e_k = 0 for k > f
        v = sum((-1) ** (i - 1) * e[k - i] * p[i - 1] for i in range(1, k + 1)) % QT
        ek = v * pow(k, -1, QT) % QT
        if k > f and ek:
            return True
        e.append(ek)
    return False


def category(X, C, mv):
    n0, n1 = len(X), int(np.sum(C[X] == X))
    if n0 == n1:
        return "c", n0, 0
    if refuted_by_traces(X, C, mv):
        return "c", (n0 + 2 * n1) // 3, (n0 - n1) // 3
    M0, S = mats(X, C, mv)
    d0, d1 = len(M0), S.shape[1]
    CHARPOLY.append(len(X))
    p0, p1 = charpolys_mod(M0, S)
    h = half_scaled(p0)
    if h % p1 != nmod_poly([0], Q):
        return "c", d0, d1                         # S_1 monic: no division mod q, so none over Z
    e0, s1 = exact(M0, S)
    hq = fmpq_poly([fmpq(e0[i], 2 ** (d0 - i)) for i in range(d0 + 1)])
    s1q = fmpq_poly(s1)
    x = fmpq_poly([0, 1])
    if hq == x * (x * x - 9) * s1q:
        return "a", d0, d1
    if d0 == d1 and hq == s1q:
        return "a'", d0, d1
    if hq % s1q == 0:
        return "b", d0, d1
    return "c", d0, d1


def run(N, planted=False):
    Lm, Rm, C, mv = points(N, planted)
    lab = components([Lm, Rm], N ** 3)
    assert np.array_equal(lab[C], lab)                                # C keeps every <L, R>-orbit
    order = np.argsort(lab, kind="stable")
    cuts = np.flatnonzero(np.diff(lab[order])) + 1
    orbs = np.split(order, cuts)
    out, leaves = {"a": 0, "a'": 0, "b": 0, "c": 0}, {"a": {}, "a'": {}, "b": {}}
    for X in orbs:
        cat, d0, d1 = category(X, C, mv)
        out[cat] += 1
        if cat != "c":
            t = int(X.min())
            x, y, z = t // (N * N), (t // N) % N, t % N
            k = (x * x + y * y + z * z - x * y * z) % N
            leaves[cat].setdefault(k, []).append((len(X), int(np.sum(C[X] == X))))
    return [out[c] for c in ("a", "a'", "b", "c")], leaves, sorted(map(len, orbs))
