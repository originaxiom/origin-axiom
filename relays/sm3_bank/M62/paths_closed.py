"""M62: all paths at once, with the hole open and with the hole closed along the turn done twice. Own code, 25 digits for the states and ordinary numbers for the sums.
python3 relays/sm3_bank/M62/paths_closed.py [--control]   (the control weighs the paths of a closed history as if its hole were a point: exit 1)"""
import cmath, random, sys
import numpy as np
from mpmath import mp, mpf, mpc, matrix, sqrt, log, exp, cos, acosh, pi, findroot, fabs, conj, eye, lu_solve

CONTROL = "--control" in sys.argv[1:]
mp.dps = 25
ok = True


def say(name, good, note=""):
    global ok
    ok = ok and bool(good)
    print("%s: %s%s" % (name, bool(good), ("; " + note) if note else ""))


sh = lambda z, n=8: mp.nstr(mp.chop(mpc(z), 1e-11), n)


# ------------------------------------------------ paths: a path is a pair of whole numbers; traces by neighbours
def beyond(x, y, z, weigh, cut=1e7):
    """all paths beyond the neighbours with traces x and y, away from the one with trace z"""
    tot, stack = 0, [(x, y, z)]
    while stack:
        x, y, z = stack.pop()
        n = x * y - z
        tot += weigh(n)
        if abs(n) < cut:
            stack += [(x, n, y), (n, y, x)]
    return tot


def big(x):                                          # e to the length of a path with trace x
    s = x * x - 2
    r = cmath.sqrt(s * s - 4)
    return (s + r) / 2 if abs(s + r) > abs(s - r) else (s - r) / 2


share = lambda x: 2 / (1 + big(x))

print("1. The hole a point, lengths of my own: the shares of all paths")
good = True
for x, y in ((mpf("2.3"), mpf("7.1")), (mpf(3), mpf(3)), (mpf("5.5"), mpf("2.9"))):
    z = (x * y - sqrt(x * x * y * y - 4 * (x * x + y * y))) / 2
    if z <= 2:
        z = x * y - z
    x, y, z = (complex(c) for c in (x, y, z))
    s = share(x) + share(y) + share(z) + beyond(x, y, z, share) + beyond(y, z, x, share) + beyond(x, z, y, share)
    good = good and fabs(s - 1) < mpf(10) ** -12
    print("   traces %s, %s, %s: %s" % (sh(x), sh(y), sh(z), sh(s, 16)))
say("they add up to one", good)

# ------------------------------------------------ histories: a word in L (add) and P (exchange)
MOVE = {"L": ({"a": "ab", "b": "b"}, ((1, 0), (1, 1))), "P": ({"a": "b", "b": "a"}, ((0, 1), (1, 0)))}


def history(w):
    im, H = {"a": "a", "b": "b"}, ((1, 0), (0, 1))
    for m in w:
        im = {k: "".join(MOVE[m][0][c] for c in v) for k, v in im.items()}
    H = ((im["a"].count("a"), im["b"].count("a")), (im["a"].count("b"), im["b"].count("b")))
    return im, H


def pair(x, y, z):
    """two motions with traces x, y and trace z for both together"""
    t = (x + sqrt(x * x - 4)) / 2
    A = matrix([[t, 0], [0, 1 / t]])
    p = (z - y / t) / (t - 1 / t)
    q = y - p
    B = matrix([[p, 1], [p * q - 1, q]])
    return A, B


def word(w, A, B):
    M = eye(2)
    for c in w:
        M = M * (A if c == "a" else B)
    return M


tr = lambda M: M[0, 0] + M[1, 1]


def rounds(w, A, B):
    """what two rounds make of the two motions, move by move"""
    for m in reversed(w + w):
        A, B = (A * B, B) if m == "L" else (B, A)
    return A, B


def carrier(A, B, A2, B2):
    """M with M A = A2 M and M B = B2 M, of determinant one, and how far off it is"""
    rows = []
    for X, X2 in ((A, A2), (B, B2)):
        for i in range(2):
            for j in range(2):
                r = [mpc(0)] * 4
                for k in range(2):
                    r[2 * i + k] += X[k, j]
                    r[2 * k + j] -= X2[i, k]
                rows.append(r)
    R = matrix(rows)
    U, S, V = mp.svd_c(R)
    v = [conj(V[3, k]) for k in range(4)]
    M = matrix([[v[0], v[1]], [v[2], v[3]]])
    return M / sqrt(M[0, 0] * M[1, 1] - M[0, 1] * M[1, 0]), S[3]


def twice(w):
    im, H = history(w)
    im2 = {k: "".join(im[c] for c in v) for k, v in im.items()}
    return im2, H, tuple(tuple(sum(H[i][k] * H[k][j] for k in (0, 1)) for j in (0, 1)) for i in (0, 1))


def about(A, B, M):
    """M = c + s K with K K = -1 along l: the pair (c, s K, K), one entry each"""
    l = A * B * A ** -1 * B ** -1
    h = tr(l) / 2
    return tr(M) / 2, M[0, 1], l[0, 1] / (mpc(0, 1) * sqrt(h * h - 1))


def solve(w, turn, start, side=0):
    """traces (x, y, z) that two rounds leave, the turn done twice being a rotation by this angle about l"""
    def eqs(x, y, z):
        A, B = pair(x, y, z)
        A2, B2 = rounds(w, A, B)
        M, _ = carrier(A, B, A2, B2)
        c, m, k = about(A, B, M)
        last = m * cos(mpf(turn) / 2) - side * k * c * mp.sin(mpf(turn) / 2) if side else tr(M) ** 2 - 4 * cos(mpf(turn) / 2) ** 2
        return [tr(A2) - x, tr(B2) - y, last]
    return findroot(eqs, start, tol=mpf(10) ** -30, maxsteps=25, verify=False), eqs


def geometry(w, X):
    im2, H, H2 = twice(w)
    A, B = pair(*X)
    M, off = carrier(A, B, *rounds(w, A, B))
    l = A * B * A ** -1 * B ** -1
    return A, B, M, l, off


def one_side(w, X, weigh, cut=1e7):
    """the paths of one side of the track, each once for two rounds, and the other side"""
    _, H, H2 = twice(w)
    mul = lambda M, v: (M[0][0] * v[0] + M[0][1] * v[1], M[1][0] * v[0] + M[1][1] * v[1])
    v = (mpf(1), mpf(1))
    for _ in range(200):
        v = mul(H2, v)
        s = v[0] + v[1]
        v = (v[0] / s, v[1] / s)
    x, y, z = (complex(c) for c in X)
    r, l, tr_r, tr_l, opp = (1, 0), (0, 1), x, y, x * y - z       # opp: the path r - l, behind
    end = (mul(H2, r), mul(H2, l))
    tot = [0, 0]
    count = 0
    while (r, l) != end:
        n = (r[0] + l[0], r[1] + l[1])
        t = tr_r * tr_l - opp
        d = v[0] * n[1] - v[1] * n[0]
        dl = v[0] * l[1] - v[1] * l[0]
        if d * dl > 0:                               # the new one is on the side of l
            tot[0] += weigh(tr_l) + beyond(tr_l, t, tr_r, weigh, cut)
            l, tr_l, opp = n, t, tr_l
        else:
            tot[1] += weigh(tr_r) + beyond(tr_r, t, tr_l, weigh, cut)
            r, tr_r, opp = n, t, tr_r
        count += 1
        assert count < 500
    return tot


def shift(M):                                        # the complex length of a motion
    t = tr(M)
    return 2 * acosh(t / 2)


print("2. The hole open")
rng = random.Random(4)


def fast(w):
    """what one round does to the traces is their conjugate, up to signs: Newton in ordinary numbers from many starts at once"""
    def go(X):
        x, y, z = X
        for m in reversed(w):
            x, y, z = (z, y, z * y - x) if m == "L" else (y, x, z)
        return np.array([x, y, z])
    rs = np.random.default_rng(2)
    for eps in ((1, 1, 1), (-1, 1, -1), (1, -1, -1), (-1, -1, 1)):
        N = 3000
        X = rs.uniform(-3, 3, (3, N)) + 1j * rs.uniform(-3, 3, (3, N))

        def F(X):
            f, g = go(X) - np.array(eps)[:, None] * X.conj(), (X ** 2).sum(0) - X.prod(0)
            return np.concatenate([f.real, f.imag, g.real[None], g.imag[None]])
        with np.errstate(all="ignore"):
            for _ in range(60):
                f, J = F(X), np.zeros((N, 8, 6))
                for k in range(6):
                    E = np.zeros((3, 1), complex)
                    E[k % 3] = 1 if k < 3 else 1j
                    J[:, :, k] = ((F(X + 1e-6 * E) - F(X - 1e-6 * E)) / 2e-6).T
                bad = ~(np.isfinite(J).all((1, 2)) & np.isfinite(f).all(0) & (abs(J).max((1, 2)) < 1e12))
                J[bad], f[:, bad] = 0, 0
                size = 1 + abs(J).max((1, 2))
                K = np.einsum("nij,nik->njk", J, J) + (1e-9 * size ** 2)[:, None, None] * np.eye(6)
                d = np.linalg.solve(K, np.einsum("nij,in->nj", J, f)[..., None])[..., 0]
                d *= np.minimum(1, 0.7 / (np.linalg.norm(d, axis=1) + 1e-300))[:, None]
                X = X - (d[:, :3] + 1j * d[:, 3:]).T
            r = np.linalg.norm(F(X), axis=0)
        good = (r < 1e-7) & (abs(X).min(0) > 1e-2) & (abs(X).max(0) < 100) & (abs(X.imag).max(0) > 1e-5)
        seen = []
        for v in X[:, good].T:
            if not any(np.allclose(v, u, atol=1e-5) for u in seen):
                seen.append(v)
                if discrete(w, [complex(c) for c in v]):
                    return v
    return None


def discrete(w, X):
    """do the traces grow on both sides, and do the two sides cancel?"""
    lim = [0]

    def sh_(x):
        lim[0] += 1
        if lim[0] > 4000 or (abs(x.imag) < 1e-7 and abs(x.real) < 2):
            raise ValueError
        q = x * x - 2
        r = cmath.sqrt(q * q - 4)
        e = (q + r) / 2 if abs(q + r) > abs(q - r) else (q - r) / 2
        return 2 / (1 + e)
    try:
        s_ = one_side(w, X, sh_, 1e6)
    except (ValueError, ZeroDivisionError, OverflowError, AssertionError):
        return False
    return abs(s_[0] + s_[1]) < 1e-6


def complete(w):
    X = fast(w)
    if X is None:
        return None
    im2, _, _ = twice(w)

    def eqs(x, y, z):
        A, B = pair(x, y, z)
        A2, B2 = rounds(w, A, B)
        return [tr(A2) - x, tr(B2) - y, x * x + y * y + z * z - x * y * z]
    return findroot(eqs, [mpc(complex(c)) for c in X], tol=mpf(10) ** -30, maxsteps=30, verify=False)


HIST = ["LP", "LLP", "LLLP", "LPLPLP", "LPLPLPLPLP", "LLPLPLPLPLP"]
opened = {}
good2 = True
for w in HIST:
    X = complete(w)
    if X is None:
        print("   %s: no start found" % w)
        good2 = False
        continue
    X = list(X)
    A, B, M, l, off = geometry(w, X)
    # the shape: both fix one point; bring it to infinity
    v = None
    N = l + eye(2) if fabs(tr(l) + 2) < 1e-15 else l - eye(2)
    v = (N[0, 1], -N[0, 0]) if fabs(N[0, 1]) > 1e-12 else (N[1, 1], -N[1, 0])
    c = matrix([[v[0], 0], [v[1], 1 / v[0]]]) if fabs(v[0]) > 1e-12 else matrix([[0, -1 / v[1]], [v[1], 0]])
    f = lambda Z: (lambda Y: Y[0, 1] / Y[0, 0])(c ** -1 * Z * c)
    shape = f(l) / f(M)
    s = one_side(w, X, share)
    im, _ = history(w)
    once = one_side(w, X, share)
    good2 = good2 and fabs(s[0] + s[1]) < 1e-12 and fabs(fabs(s[0] * shape) - 2) < 1e-10 and fabs(mp.re(s[0])) < 1e-12
    opened[w] = X
    print("   %-10s one side %s, the other %s, shape of the end %s, the two together times: %s" % (w, sh(s[0]), sh(s[1]), sh(shape), sh(fabs(s[0] * shape), 12)))
say("both sides cancel; one side is TWICE one over the shape, with the shares of theorem 1, and has no real part", good2)

print("3. The hole closed along the turn done twice")
good3 = shareok = True
rows = 0


def weight(nu):
    p, q = cmath.exp(complex(nu)), cmath.exp(-complex(nu))
    return lambda x: cmath.log((p + big(x)) / (q + big(x)))


def follow(w, last, steps=16):
    """from the open end, turn by turn, to a rotation by the angle last"""
    X = list(opened[w])
    prev, side = None, 0
    angles = [last * mpf(k) / steps for k in range(1, steps + 1)]
    # leave the cusp by a small step: tries around the open state
    out = None
    for th in angles:
        guess = X if prev is None else [2 * a - b for a, b in zip(X, prev)]
        if th > 2 and side == 0 and prev is not None:    # long before the half turn: the sign of the axis from the state before
            A, B = pair(*X)
            c, m, k = about(A, B, carrier(A, B, *rounds(w, A, B))[0])
            q = mpf(th - last / steps) / 2
            side = min((1, -1), key=lambda e: fabs(m * cos(q) - e * k * c * mp.sin(q)))
        got = None
        for t in range(12):
            g = [c + mpc(rng.uniform(-1, 1), rng.uniform(-1, 1)) * th * mpf("0.05") * (t > 0) for c in guess]
            try:
                r, eqs = solve(w, th, g, side)
            except Exception:
                continue
            if max(fabs(e) for e in eqs(*r)) < 1e-13 and max(fabs(a - b) for a, b in zip(r, guess)) < 0.6:
                got = list(r)
                break
        if got is None:
            return None
        prev, X = X, got
    return X


for w, n in (("LP", 4), ("LLP", 3), ("LLLP", 3), ("LPLPLP", 2), ("LPLPLPLPLP", 1), ("LLPLPLPLPLP", 1)):
    if w not in opened:
        continue
    X = follow(w, 2 * pi / n, 48 if n == 1 else 16)
    if X is None:
        print("   %-8s axis %d: not reached" % (w, n))
        continue
    A, B, M, l, off = geometry(w, X)
    nu = acosh(-tr(l) / 2)
    if mp.re(nu) < 0:
        nu = -nu
    if mp.re(nu) < 1e-9:
        print("   %-8s axis %d: l has no length" % (w, n))
        continue
    s = one_side(w, X, share if CONTROL else weight(nu))
    raw = one_side(w, X, share)
    val = mp.im(s[0]) / (2 * pi) * n
    fit = fabs(mp.re(s[0])) < 1e-9 and fabs(fabs(val) - 1) < 1e-9 and fabs(s[0] + s[1]) < 1e-9
    good3 = good3 and fit
    rows += 1
    print("   %-8s axis %d: length of l %s | one side %s = %s x (2 pi i / n), the other %s | as shares of L/2: %s | with the old weights: %s" % (w, n, sh(2 * nu), sh(s[0]), sh(val, 10), sh(s[1]), sh(s[0] / complex(nu)), sh(raw[0])))
say("one side, or one round, is the n-th part of a full turn, 2 pi i / n, whatever the history; both sides are nothing", good3 and rows == 6, "%d closed histories, two of them with no axis" % rows)
print("ALL AS SAID" if ok else "SOMETHING IS NOT AS SAID")
sys.exit(0 if ok else 1)
