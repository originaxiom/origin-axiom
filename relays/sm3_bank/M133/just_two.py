"""M133, hostile on B2149: is it just two?  python3 just_two.py [--control]
The eight numbers a displacement gives to the two records; the run with the turn on them; its trace place by place; the rim; the determinant;
the same with every phase that the run keeps.  The control forgets that the turn moves the eye (it puts 1 in its place): exit 1."""
import itertools, sys
from fractions import Fraction
from mpmath import mp, mpf, mpc, matrix, det, nstr, svd_c, acosh, expjpi, eig
from rooms import room, run_of
from words import l
CONTROL = "--control" in sys.argv
bad = []


def say(name, good, note=""):
    if not good:
        bad.append(name)
    print("%s: %s%s" % (name, bool(good), "; " + note if note else ""), flush=True)


def inv4(m):
    E = mp.diag([-1, 1, 1, 1])
    return E * m.T * E


def rank_gap(M, tol=mpf(10) ** -25):
    s = svd_c(M.apply(mpc), compute_uv=False)
    s = [abs(x) for x in s]
    top = max(s)
    s = sorted((x / top for x in s), reverse=True)
    r = sum(x > tol for x in s)
    return r, (s[r - 1] if r else None), (s[r] if r < len(s) else mpf(0))


def fox(w, G, chi):
    """the value on the word w of a displacement with values z(a), z(b): 4 rows, 8 columns; and the places"""
    Z, m, c = matrix(4, 8), mp.eye(4), mpc(1)
    places = []
    for x in w:
        k = abs(x)
        if x < 0:
            m, c = m * inv4(G[k]), c / chi[k]
        for i in range(4):
            for j in range(4):
                Z[i, 4 * (k - 1) + j] += (1 if x > 0 else -1) * c * m[i, j]
        places.append((k, m.copy(), c))
        if x > 0:
            m, c = m * G[k], c * chi[k]
    return Z, m, places


def classes(f):
    """the t classes of whole pairs modulo (run - 1)"""
    H = [[sum(1 if x > 0 else -1 for x in f[k] if abs(x) == j) for k in (1, 2)] for j in (1, 2)]
    N = [[H[0][0] - 1, H[0][1]], [H[1][0], H[1][1] - 1]]
    d = N[0][0] * N[1][1] - N[0][1] * N[1][0]
    adj = [[N[1][1], -N[0][1]], [-N[1][0], N[0][0]]]
    return H, d, lambda p: tuple((adj[i][0] * p[0] + adj[i][1] * p[1]) % abs(d) for i in (0, 1))


def kept(H, sign=1):
    """phases (p, q) with p, q in Q/Z that the run keeps (sign 1) or turns over (sign -1)"""
    A = [[H[0][0] - sign, H[1][0]], [H[0][1], H[1][1] - sign]]
    d = A[0][0] * A[1][1] - A[0][1] * A[1][0]
    adj = [[A[1][1], -A[0][1]], [-A[1][0], A[0][0]]]
    S = set()
    for u, v in itertools.product(range(abs(d)), repeat=2):
        S.add((Fraction(adj[0][0] * u + adj[0][1] * v, d) % 1, Fraction(adj[1][0] * u + adj[1][1] * v, d) % 1))
    return sorted(S)


def act(r, chi):
    G, f, Ti = {1: r["A"], 2: r["B"]}, r["f"], inv4(r["T"])
    if CONTROL:
        Ti = mp.eye(4)
    X, pl = matrix(8, 8), []
    for k in (1, 2):
        Z, _, places = fox(f[k], G, chi)
        B = Ti * Z
        for i in range(4):
            for j in range(8):
                X[4 * (k - 1) + i, j] = B[i, j]
        w = [0, 0]
        for (q, m, c), x in zip(places, f[k]):
            if q == k:
                g = Ti * m
                pl.append((tuple(w), sum(g[i, i] for i in range(4)), c))
            w[abs(x) - 1] += 1
    return X, pl


def order(p):
    from math import lcm
    return lcm(p[0].denominator, p[1].denominator)


def go(rows, phases=True):
    r = room(rows)
    if r is None:
        print(rows, "no room found")
        return None
    G, f = {1: r["A"], 2: r["B"]}, r["f"]
    H, d, cl = classes(f)
    t = H[0][0] + H[1][1]
    nm = ",".join(map(str, rows))
    E = mp.eye(8)
    one = {1: mpc(1), 2: mpc(1)}
    X, pl = act(r, one)
    N = sum(X[i, i] for i in range(8)).real
    # the places
    where = sorted((cl(w), v) for w, v, c in pl)
    good = len(where) == t == -d and len({c for c, v in where}) == t
    low = [v for c, v in where if c == (0, 0)]
    high = sorted(v for c, v in where if c != (0, 0))
    good_h = len(low) == 1 and abs(low[0] + 2) < mpf(10) ** -30 and all(v > 2 for v in high)
    # the rim: l is a bare shift; the value on l of what is left alone up to a displacement
    Zl, ml, _ = fox(l, G, one)
    rk_l, _, _ = rank_gap(ml - mp.eye(4))
    # on the eight: rows that see the rim = two covectors that kill (l - 1)
    # the four empty ones have trace -2, the rim +2 (checked: left null of l - 1 times (value on l) X = the same)
    U, S, V = mp.svd_r(ml - mp.eye(4))
    nullrows = matrix(2, 4)
    idx = sorted(range(4), key=lambda i: abs(S[i]))[:2]
    for a, i in enumerate(idx):
        for j in range(4):
            nullrows[a, j] = U[j, i]
    P = nullrows * Zl
    rim = max(abs(x) for x in (P * X - P)) / max(abs(x) for x in P)
    rim_seen = rank_gap(P)[0]
    D8 = det(X)
    r2, a2, b2 = rank_gap(X * X - E)
    rp, _, _ = rank_gap(X - E)
    rm, _, _ = rank_gap(X + E)
    # empty ones: one with +1, three with -1 (T on the four directions)
    hp, hm = 8 - rp - 1, 8 - rm - 3
    print("%-14s t = %2d, room %.5f | a place in each class %s, class nought %s, the others from %s to %s | N = %s, above %d | l - 1 has rank %d, rim seen %d, moved by %s | det %s | bendings %d + %d (all: %d; last not nought %s, first nought %s)" % (
        nm, t, 2 * r["vol"], good, nstr(low[0], 8) if low else None, nstr(high[0], 6), nstr(high[-1], 6), nstr(N, 10), 2 * t - 4, rk_l, rim_seen, nstr(rim, 2), nstr(D8, 8), hp, hm, 8 - r2 - 4, nstr(a2, 2), nstr(b2, 2)))
    if not (good and good_h and N > 2 * t - 4 and rk_l == 2 and rim_seen == 2 and rim < mpf(10) ** -25 and abs(D8 - 1) < mpf(10) ** -25 and (hp, hm) == (2, 0) and 8 - r2 == 6):
        bad.append(nm)
    res = []
    if phases:
        for p in kept(H):
            chi = {k: expjpi(2 * mpf(p[k - 1].numerator) / p[k - 1].denominator) for k in (1, 2)}
            X, pl = act(r, chi)
            Nc = sum(X[i, i] for i in range(8))
            r2, a2, b2 = rank_gap(X * X - E)
            rp, rm = rank_gap(X - E)[0], rank_gap(X + E)[0]
            res.append((p, order(p), Nc, 8 - rp - 1, 8 - rm - 3, a2, b2, det(X)))
    return r, H, N, res


def sphere():
    """the run of one tick closes to the round three-sphere.  Kostant and Parthasarathy: on a field of spin s the law's square is nought on (j, k)
    just if n n + m m = (2 s + 1)^2 / 2, with n = 2 j + 1, m = 2 k + 1; the number of times is that of the spins s - 1/2, s + 1/2 in j x k"""
    out = {}
    for two_s in (1, 3):
        for n in range(1, 9):
            for m in range(1, 9):
                if 2 * (n * n + m * m) == (two_s + 1) ** 2:
                    spins = set(range(abs(n - m), n + m - 1, 2))
                    out[two_s] = (n, m, len(spins & {two_s - 1, two_s + 1}))
    return out


if __name__ == "__main__":
    print("0. THE ROUND ROOM (one tick, trace 1)")
    s = sphere()
    turn = [1, -1, -1, -1]
    print("   spin 1/2 stands at (n, m, times) = %s: the size. Spin 3/2 at %s: the four directions themselves, which the turn takes with %s" % (s[1], s[3], turn))
    a, b = turn.count(-1) + 1, turn.count(1)
    print("   so %d of the one hand and %d of the other; net %d.  THE STATEMENT AS WRITTEN FAILS HERE" % (a, b, a - b))
    if s != {1: (1, 1, 1), 3: (2, 2, 1)} or (a, b) != (4, 1):
        bad.append("sphere")
    print("1. ROOMS CURVED LIKE A SADDLE: no phase, and on the first four every kept phase")
    runs = [(1, 1, 1, 1, 1), (2, 2, 2), (1, 1, 1, 2, 1), (1, 1, 1, 2, 2), (3, 3, 3), (1, 1, 1, 2, 3), (1, 1, 2, 2, 2), (1, 1, 2, 2, 3), (1, 1, 1, 1, 1, 1, 1), (1, 1, 1, 3, 1), (1, 2, 1, 2, 1), (1, 1, 1, 3, 3)]
    if CONTROL:
        runs = runs[:2]
    for i, rows in enumerate(runs):
        o = go(rows, i < 4)
        if o is None:
            bad.append("no room " + str(rows))
            continue
        r, H, N, res = o
        if not res:
            continue
        nought = [x for x in res if abs(x[2]) < mpf(10) ** -20]
        pair = [x for x in res if (x[3], x[4]) != (2, 0)]
        print("      phases kept %d; N(c) real to %s, from %s to %s; just nought at %d (orders %s); not two and none at %d; determinant 1 to %s" % (
            len(res), nstr(max(abs(x[2].imag) for x in res), 1), nstr(min(x[2].real for x in res), 6), nstr(max(x[2].real for x in res), 6), len(nought), sorted({x[1] for x in nought}), len(pair), nstr(max(abs(x[7] - 1) for x in res), 1)), flush=True)
        if [x for x in pair if x not in nought]:
            bad.append("a pair where N(c) is not nought " + str(rows))
    say("ALL AS SECTION 1 SAYS, FOR ROOMS LIKE A SADDLE", not bad, str(bad) if bad else "")
    print("DECISIVE:", "holds, for a saddle; fails on the round room" if not bad else "does not hold")
    sys.exit(1 if bad else 0)
