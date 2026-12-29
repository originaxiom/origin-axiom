"""M161 (B2131, section 3): histories of three ticks, L^p F L^q F L^n F, with rows as long as one likes and a shortest length a (all times begin at its square). Own shapes: the even shape from the traces of the two records, carried from L F L F L F in small steps of the row's length, the power of a record written so that it is there between whole numbers too; the closing asked as G conj(G) = + or - 1.
From each: the ring of every row with its turning, and the ring where the hole was closed; what they are worth at one loop and a fixed curving with no letter, two or four carrying the sign. All rounds, both directions. The rest of the ways and a place's own part are left out.
python3 ring_and_length.py shapes FIRST_P LAST_P MOST OUT.json      (all rows p <= q <= n up to MOST, p from FIRST_P to LAST_P)
python3 ring_and_length.py long KIND MOST OUT.json                    (KIND: 11n, 1nn, nnn, 3nn, nnm: two rows n and one n + 2, and so on)
python3 ring_and_length.py worth PART/PARTS shapes.json      (writes worth_PART.json)
python3 ring_and_length.py best worth_*.json                  (the best history of each law, for each shortest length)
"""
import sys, json, itertools, time
import numpy as np
from scipy.optimize import least_squares
pair = lambda x, y, z: (lambda u: (np.array([[x, -1], [1, 0]], complex), np.array([[0, u], [-1 / u, y]], complex)))((z + np.sqrt(z * z - 4 + 0j)) / 2)
def power(A, n, s):
    """(s A)^n, for any n, by the eigenvalue: even in it, so that no branch is chosen"""
    m = np.arccosh(s * np.trace(A) / 2 + 0j); return (np.sinh(n * m) * s * A - np.sinh((n - 1) * m) * np.eye(2)) / np.sinh(m)
def through(X, n, s):
    A, B = pair(*X); rows = []; first = (A, B)
    for k, e in zip(n, s): rows.append(A); B = B @ power(A, k, e); A, B = B @ A, A
    return first, (A, B), rows
def move(X, n, s):
    """the three traces after a row and its tick"""
    x, y, z = X; m = np.arccosh(s * x / 2 + 0j); S = lambda k: np.sinh(k * m) / np.sinh(m); a, b = s * S(n) * z - S(n - 1) * y, S(n + 1) * z - s * S(n) * y; return np.array([b, x, x * b - a])
def link(P, Q):
    """C with P = C Q C^-1 for two pairs"""
    I = np.eye(2); M = np.vstack([np.kron(P[k], I) - np.kron(I, Q[k].T) for k in (0, 1)]); C = np.linalg.svd(M)[2][-1].conj().reshape(2, 2); return C / np.sqrt(np.linalg.det(C) + 0j)
def miss(p, n, s, g):
    """the traces at the start of each row are unknowns of their own, so that nothing long is multiplied out"""
    X = (p[:9] + 1j * p[9:]).reshape(3, 3); r = []; G = np.eye(2)
    for i in range(3):
        to = X[i + 1] if i < 2 else np.array([g[0], g[1], g[0] * g[1]]) * X[0].conj(); got = move(X[i], n[i], s[i]); r.append((got - to) / (1 + np.abs(to))); A, B = pair(*X[i]); C = B @ power(A, n[i], s[i])
        if i < 2: Q = pair(*X[i + 1])
        else: Q = pair(*X[0]); Q = (g[0] * Q[0].conj(), g[1] * Q[1].conj())
        G = G @ link((C @ A, A), Q)
    r.append((G @ G.conj() - g[2] * np.eye(2)).ravel()); r = np.concatenate(r); return np.concatenate([r.real, r.imag])
def length(M): t = np.trace(M); l = 2 * np.arccosh(t / 2 + 0j); l = l if l.real > 0 else -l; return l.real, abs((l.imag + np.pi) % (2 * np.pi) - np.pi)
X0 = [0.9783183434785 + 0.676096724727j, -0.9783183434785 + 0.676096724727j, -0.7071067811865 + 1.870828693387j]       # L F L F L F, a place to begin; solved again
def carry(p, a, b, s, g, step=.25):
    """from the rows a to the rows b; where it does not close the step is halved"""
    a, b = np.array(a, float), np.array(b, float); far = np.abs(b - a).max()
    if far == 0: return p
    t, h, old = 0., min(1., step / far), None
    while t < 1 - 1e-12:
        h = min(h, 1 - t); guess = p if old is None else p + (p - old[0]) * h / (t - old[1]); q = least_squares(miss, guess, args=(a + (b - a) * (t + h), s, g), method="lm", xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=120)
        if np.abs(q.fun).max() < 1e-9 and np.abs(q.x - guess).max() < .15: old, p, t = (p, t), q.x, t + h; h *= 1.5
        else:
            h /= 2
            if h * far < 1e-3: return None
    return p
def begin():
    for s in itertools.product((1, -1), repeat=3):
        X = [np.array(X0)]
        for k in (0, 1): X.append(move(X[-1], 1, s[k]))
        if not all((e * x[0]).real > 0 for e, x in zip(s, X)): continue
        p = np.concatenate(X); p = np.concatenate([p.real, p.imag])
        for g in itertools.product((1, -1), repeat=3):
            if np.abs(miss(p, (1, 1, 1), s, g)).max() < 1e-6: return p, s, g
def signs(n):
    """the signs on the two records that the history keeps, and which rows hear each"""
    out = []
    for c in ((0, 1), (1, 0), (1, 1)):
        a, b = c; h = []
        for k in n: h.append(a); b = (b + k * a) % 2; a, b = (a + b) % 2, a
        if (a, b) == c: out.append(h)
    return out
SHORT = (0., .003, .005, .01, .02, .03, .05, .1, .15, .2, .3); u, q = np.polynomial.legendre.leggauss(160)
def times(a): lo = np.log(max(a * a, 1e-9)); t = np.exp(lo * (1 - u) / 2); return t, q / 2 * -lo / t ** 2
GRID = [times(a) for a in SHORT]; TS, DT = np.concatenate([t for t, _ in GRID]), np.concatenate([d for _, d in GRID]); E1 = np.exp(-TS)
def ring(l0, x0):
    """one ring, both directions, all rounds; for each shortest length what the odd rounds and the even ones bring of the force, and of matter: [length, odd or even, force or matter]"""
    out = np.zeros((len(SHORT), 2, 2)); M_ = np.arange(1, int(9 / l0) + 2)
    for m in np.array_split(M_, len(M_) // 250 + 1):
        l, x = m * l0, m * x0; c, c2, b = np.cos(x)[:, None], np.cos(2 * x)[:, None], (l0 / (2 * (np.cosh(l) - np.cos(x))))[:, None]; E = b * np.exp(-l[:, None] ** 2 / 4 / TS) / np.sqrt(4 * np.pi * TS) * DT
        for h, z in enumerate((E * (3 * E1 + 2 * c), E * (2 * E1 + 2 * c + 2 * E1 ** 4 + 4 * c * E1 ** 3 + 2 * c2))):
            z = z.reshape(len(m), len(SHORT), -1).sum(2)
            for j in (0, 1): out[:, j, h] += z[m % 2 == 1 - j].sum(0)
    return out
COUNT = {"none": (24, 64), "two": (0, 0), "four": (8, 0)}                    # on the odd rounds of a ring that hears the sign; 24 and 64 on all others
def worth(r, hears, law): f, m = COUNT[law] if hears else (24, 64); return r[:, 0, 0] * f - r[:, 0, 1] * m + r[:, 1, 0] * 24 - r[:, 1, 1] * 64
def edge(r):
    """by hand: along a long row (l, x) = 2 pi i/(n + tau), so that l/(l l + x x) is Im tau/(2 pi) for every n, and with four letters the ring is worth Im tau/(2 pi) times this over a^5, r = l/a"""
    v, w_ = (u + 1) / 2, q / 2; m = np.arange(1, 200)[:, None]; return ((np.where(m % 2 == 1, 40., -648.) / m ** 2 * np.exp(-(m * r) ** 2 / 4 * v) * v ** 1.5 * w_).sum()) / np.sqrt(4 * np.pi)
KIND = {"11n": lambda n: (1, 1, n), "1nn": lambda n: (1, n, n), "nnn": lambda n: (n, n, n), "3nn": lambda n: (3, n, n), "nnm": lambda n: (n, n, n + 2), "nmm": lambda n: (n, n + 2, n + 2), "nmk": lambda n: (n, n + 2, n + 4)}
def told(x, n, s):
    X = (x[:9] + 1j * x[9:]).reshape(3, 3); A, B = pair(*X[0]); return [[*map(float, length(np.diag([0, a]) + np.array([[0, -1], [1, 0]])))] for a in X[:, 0]] + [[*map(float, length(A @ B @ np.linalg.inv(A) @ np.linalg.inv(B)))]]
if __name__ == "__main__" and sys.argv[1] == "worth":
    import glob; Z = {}; memo = {}; rows = []
    for f in sys.argv[3:]: Z.update(json.load(open(f)))
    def of(l, x):
        k = (round(l, 9), round(x, 9))
        if k not in memo: memo[k] = ring(l, x)
        return memo[k]
    part, parts = map(int, sys.argv[2].split("/"))
    for k in sorted(Z)[part::parts]:
        n = tuple(map(int, k.split())); R = Z[k]; hs = signs(n)
        if not hs: continue
        rr = [of(*r) for r in R[:3]]; close = of(R[3][0], 0.)
        for h in hs: rows.append([k, h, [r[0] for r in R[:3]], {law: list(map(float, sum(2 * worth(r, a, law) for r, a in zip(rr, h)) + worth(close, 0, law))) for law in COUNT}])
    json.dump(rows, open("worth_%d.json" % part, "w")); print("%d signs" % len(rows))
elif __name__ == "__main__" and sys.argv[1] == "best":
    rows = [r for f in sys.argv[2:] for r in json.load(open(f))]; print("%d signs on %d histories" % (len(rows), len({r[0] for r in rows})))
    for law in ("four", "two", "none"):
        for i, a in enumerate(SHORT): b = max(rows, key=lambda r: r[3][law][i]); print("%-4s  a = %-5g best: rows %-9s hears %s  worth %10.4g  rings over a: %s" % (law, a, b[0], "".join(map(str, b[1])), b[3][law][i], " ".join("%.2f" % (x / a) if a else "%.4f" % x for x in b[2])))
elif __name__ == "__main__":
    p0, s, g = begin(); out = {}; t0 = time.time(); N = int(sys.argv[-2]); lost = []
    if sys.argv[1] == "shapes":
        for p in range(int(sys.argv[2]), int(sys.argv[3]) + 1):
            y = carry(p0, (1, 1, 1), (p, p, p), s, g)
            for r in range(p, N + 1):
                if r > p: y = carry(y, (p, r - 1, r - 1), (p, r, r), s, g)
                if y is None: lost.append((p, r)); break
                x = y
                for n in range(r, N + 1):
                    if n > r: x = carry(x, (p, r, n - 1), (p, r, n), s, g)
                    if x is None: lost.append((p, r, n)); break
                    out["%d %d %d" % (p, r, n)] = told(x, (p, r, n), s)
    else:
        k = KIND[sys.argv[2]]; x = carry(p0, (1, 1, 1), k(1), s, g); out["%d %d %d" % k(1)] = told(x, k(1), s)
        for n in range(2, N + 1):
            x = carry(x, k(n - 1), k(n), s, g)
            if x is None: lost.append(k(n)); break
            out["%d %d %d" % k(n)] = told(x, k(n), s)
    json.dump(out, open(sys.argv[-1], "w")); print(" ".join(sys.argv[1:-1]), ": %d histories (%.0f s), lost: %s" % (len(out), time.time() - t0, lost))
