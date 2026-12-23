"""sm3 (fam1-v1-unset-06), Q0176 part A: W = sum_j C^j (L + R) C^-j in the principal series of SL(2, F_p)."""
import numpy as np
from flint import fmpz_mat, nmod_mat

L = ((1, 1), (0, 1))
R = ((1, 0), (1, 1))


def mul(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(2)) for j in range(2)) for i in range(2))


def inv(a):
    return ((a[1][1], -a[0][1]), (-a[1][0], a[0][0]))


def six(planted=False):
    """the six elements C^j L C^-j and C^j R C^-j, C = L R^-1"""
    c = mul(L, inv(R)) if not planted else mul(L, R)
    out, cj = [], ((1, 0), (0, 1))
    for _ in range(3):
        for g in (L, R):
            out.append(mul(mul(cj, g), inv(cj)))
        cj = mul(cj, c)
    return out


def primes(lo, hi):
    return [n for n in range(lo, hi + 1) if n > 1 and all(n % f for f in range(2, int(n ** 0.5) + 1))]


def isprime(n):
    """Miller-Rabin, exact below 3.3e24 with these bases"""
    if n < 2:
        return False
    bases = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
    if n in bases:
        return True
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in bases:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def prim_root(p):
    fs = [f for f in primes(2, p - 1) if (p - 1) % f == 0]
    return next(g for g in range(1, p) if all(pow(g, (p - 1) // f, p) != 1 for f in fs) or p == 2)


def field(d, start):
    """a prime q = 1 mod 5d above start, with an element of exact order d and sqrt 5"""
    m = 5 * d
    q = start - start % m + 1
    while not isprime(q):
        q += m
    fs = [f for f in primes(2, max(d, 5)) if m % f == 0]
    a = 2
    while True:
        z = pow(a, (q - 1) // m, q)
        if all(pow(z, m // f, q) != 1 for f in fs):
            break
        a += 1
    z5 = pow(z, d, q)
    r5 = (z5 + pow(z5, 4, q) - z5 * z5 - pow(z5, 3, q)) % q
    assert r5 * r5 % q == 5
    return q, pow(z, 5, q), r5


def sector(p, d, els, start=2 ** 40):
    """kernel dimensions of W - phi^2 and W - phi^-2 in Ind chi_d mod q (upper bounds for characteristic 0): functions
    on the nonzero vectors with f(t v) = chi(t) f(v), on the p + 1 line representatives"""
    q, w, r5 = field(d, start)
    g = prim_root(p)
    dlog, x = {}, 1
    for e in range(p - 1):
        dlog[x] = e
        x = x * g % p
    reps = [(1, t) for t in range(p)] + [(0, 1)]
    M = [[0] * (p + 1) for _ in range(p + 1)]
    pw = [pow(w, e, q) for e in range(d)]
    for i, (a, b) in enumerate(reps):
        for m in els:
            u, v = (m[0][0] * a + m[0][1] * b) % p, (m[1][0] * a + m[1][1] * b) % p
            t, j = (u, v * pow(u, -1, p) % p) if u else (v, p)
            M[i][j] = (M[i][j] + pw[dlog[t] % d]) % q
    half = pow(2, -1, q)
    ks = []
    for s in (1, -1):
        lam = (3 + s * r5) * half % q
        A = nmod_mat([[(M[i][j] - (lam if i == j else 0)) % q for j in range(p + 1)] for i in range(p + 1)], q)
        ks.append(p + 1 - A.rank())
    return tuple(ks)


def q_nullity(p, els, kind):
    """dim ker_Q (W^2 - 3W + 1) on functions on the rays (v ~ -v) or on the lines, exactly over the integers"""
    def key(v):
        if kind == "rays":
            return min(v, ((-v[0]) % p, (-v[1]) % p))
        return (1, v[1] * pow(v[0], -1, p) % p) if v[0] else (0, 1)
    pts = sorted({key((a, b)) for a in range(p) for b in range(p) if a or b})
    ix = {v: i for i, v in enumerate(pts)}
    n = len(pts)
    W = np.zeros((n, n), dtype=np.int64)
    for i, (a, b) in enumerate(pts):
        for m in els:
            W[i, ix[key(((m[0][0] * a + m[0][1] * b) % p, (m[1][0] * a + m[1][1] * b) % p))]] += 1
    A = W @ W - 3 * W + np.eye(n, dtype=np.int64)
    return n - fmpz_mat(A.tolist()).rank()


def run(planted=False, hi=251):
    els = six(planted)
    ps = primes(3, hi)
    hits, count = [], 0
    for p in ps:
        for d in range(1, p):
            if (p - 1) % d:
                continue
            count += 1
            ks = sector(p, d, els)
            if any(ks):
                ks = tuple(min(a, b) for a, b in zip(ks, sector(p, d, els, 2 ** 41)))
            if any(ks):
                hits.append((p, d) + ks + (sum(1 for a in range(1, d + 1) if np.gcd(a, d) == 1),))
    null = [q_nullity(p, els, "rays") - q_nullity(p, els, "lines") for p in (5, 7, 23, 31)]
    return len(ps), count, hits, null
