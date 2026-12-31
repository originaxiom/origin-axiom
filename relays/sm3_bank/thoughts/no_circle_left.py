"""sm3, a lead of my own: irreducible five-dimensional unitary V of the closed history L L P with the axis n, and what they leave.
a = T b T^-1, T a T^-1 = b a a, T^(2n) = 1, det 1. Random starts, Gauss-Newton. usage: no_circle_left.py n starts [k] [balanced]
k = 5 leaves SU(5) (tens, fivebars), 4 leaves Spin(10) (sixteens, tens of it), 3 leaves E6 (27, 27bar again)"""
import sys, numpy as np
from itertools import combinations_with_replacement as cwr, combinations
from multiprocessing import Pool
from collections import defaultdict

def basis(k):
    B = []
    for i in range(k):
        for j in range(i):
            m = np.zeros((k, k), complex); m[i, j] = 1; m[j, i] = -1; B.append(m)
            m = np.zeros((k, k), complex); m[i, j] = m[j, i] = 1j; B.append(m)
    for i in range(k - 1):
        m = np.zeros((k, k), complex); m[i, i] = 1j; m[i + 1, i + 1] = -1j; B.append(m)
    return np.array(B)
D = lambda x: np.conj(np.swapaxes(x, -1, -2))

def solve(phases, starts, seed, its=60):
    k = len(phases); B = basis(k); t = np.exp(2j * np.pi * np.array(phases)); K = t[:, None] / t[None, :]   # T x T^-1 = K * x
    r = np.random.default_rng(seed)
    q, R = np.linalg.qr(r.normal(size=(starts, k, k)) + 1j * r.normal(size=(starts, k, k)))
    b = q / (np.linalg.det(q) ** (1 / k))[:, None, None]
    lam = np.full(starts, 1e-2); last = np.full(starts, np.inf)
    TB = K * B
    for _ in range(its):
        a = K * b; ta = K * a; w = b @ a @ a
        # left updates: b -> (1+x) b, a -> (1+Tx) a, ta -> (1+TTx) ta
        res = ta - w
        J = (K * TB)[None] @ ta[:, None] - (B[None] @ w[:, None] + b[:, None] @ TB[None] @ (a @ a)[:, None] + (b @ a)[:, None] @ TB[None] @ a[:, None])
        J = J.reshape(starts, len(B), -1); J = np.concatenate([J.real, J.imag], -1)
        y = res.reshape(starts, -1); y = np.concatenate([y.real, y.imag], -1)
        n2 = (y ** 2).sum(-1); lam = np.where(n2 < last, lam * .3, lam * 4).clip(1e-14, 1e2); last = n2
        if (n2 < 1e-24).all(): break
        A = J @ np.swapaxes(J, 1, 2) + lam[:, None, None] * np.eye(len(B))
        c = -np.linalg.solve(A, (J @ y[..., None]))[..., 0]
        s = np.linalg.norm(c, axis=1); c *= np.minimum(1, 1 / (s + 1e-30))[:, None]
        X = np.einsum('si,ijk->sjk', c, B)
        ev, V = np.linalg.eigh(-1j * X)
        b = V @ (np.exp(1j * ev)[..., None] * D(V)) @ b
        u, _, vh = np.linalg.svd(b); b = u @ vh
    a = K * b; ok = np.abs(K * a - b @ a @ a).max((1, 2)) < 1e-9
    return a[ok], b[ok], t

def commutant(ms):
    k = ms[0].shape[0]; I = np.eye(k)
    M = np.concatenate([np.kron(m, I) - np.kron(I, m.T) for m in ms])
    return int((np.linalg.svd(M, compute_uv=False) < 1e-6).sum())

def hands(n, x):                       # window less mirror; x in whole 1/2n
    x = x % (2 * n) / (2 * n)
    return int(1/8 < x < 3/8) - int(5/8 < x < 7/8)
def look(n, a, b, t):
    T = np.diag(t); l = a @ b @ D(a) @ D(b); Tl = T @ l
    assert np.abs(np.linalg.matrix_power(Tl, 2 * n) - np.eye(len(t))).max() < 1e-6 and np.abs(T @ l @ D(T) - D(l)).max() < 1e-6
    out = []
    for m in (T, Tl):
        x = np.angle(np.linalg.eigvals(m)) / (2 * np.pi) * 2 * n; r = np.round(x); assert np.abs(x - r).max() < 1e-3
        out.append(sorted(int(v) % (2 * n) for v in r))
    ten = sum(hands(n, v) for o in out for v in o); five = sum(hands(n, v + w) for o in out for v, w in combinations(o, 2))
    return tuple(out[0]), tuple(out[1]), ten / 2, five / 2

def can(n, u):
    """is there a second point with the same squares, sum nought, and as many tens as fivebars, not nought?"""
    from itertools import product
    c = lambda w: (sum(hands(n, v) for v in w), sum(hands(n, v + x) for v, x in combinations(w, 2)))
    p = c(u)
    for h in product((0, n), repeat=len(u)):
        if sum(h) % (2 * n) == 0:
            q = c([v + x for v, x in zip(u, h)])
            if p[0] + q[0] == p[1] + q[1] != 0: return True
    return False
def job(z):
    n, u, starts = z
    a, b, t = solve([v / (2 * n) for v in u], starts, hash(u) % 2**32)
    f = defaultdict(int)
    for x, y in zip(a, b):
        c = commutant([y, np.diag(t)])
        if c == 1:
            w = look(n, x, y, t); inv = round(np.trace(x @ y @ D(x) @ D(y)).real, 4), round(abs(np.trace(y)), 4), round(abs(np.trace(x @ y)), 4)
            f[(w, inv)] += 1
    return u, len(a), dict(f)

if __name__ == "__main__":
    n, starts = int(sys.argv[1]), int(sys.argv[2]); k = int(sys.argv[3]) if len(sys.argv) > 3 else 5; bal = 'balanced' in sys.argv
    # check: the common point, a -> i, b -> j, T of angles +-1/8 up to a phase that closes
    a, b, t = solve([1/8, -1/8], 40, 1); ls = [np.trace(x @ y @ D(x) @ D(y)).real for x, y in zip(a, b)]
    print("check, two dimensions, T = +-1/8: the common point (l = -1) found", sum(abs(v + 2) < 1e-6 for v in ls), "times of", len(ls))
    d = 2 * n; U = []
    for u in cwr(range(d), k):
        if sum(u) % d == 0 and u <= tuple(sorted((-v) % d for v in u)) and max(u.count(v) for v in u) < k and (not bal or can(n, u)): U.append((n, u, starts))
    print(f"k = {k}, axis {n}: {len(U)} spectra of T up to the mirror, {starts} starts each", flush=True)
    tab = defaultdict(lambda: defaultdict(int)); conv = 0
    with Pool(4) as p:
        for u, c, f in p.imap_unordered(job, U):
            conv += c
            for (w, inv), m in f.items(): tab[w][inv] += m
    print("solutions met", conv, "| irreducible", sum(sum(v.values()) for v in tab.values()), "| pairs of spectra", len(tab))
    for w, v in sorted(tab.items(), key=lambda z: (-abs(z[0][2]), z[0])):
        print("  T", w[0], "Tl", w[1], "in 1/%d" % d, *{5: ("tens", w[2], "fivebars", w[3]), 4: ("sixteens", w[2], "tens", w[3]), 3: ("27s", w[2])}[k], "| found", sum(v.values()), "times,", len(v), "shapes")
