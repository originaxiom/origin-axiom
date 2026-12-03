"""sm3 (fam1-v1-unset-06): banking recomputation for Q0181, the parts decidable from the card alone (M1a on X(N), N | 30;
M2's trace classification of positive words; M5's class-number-one heights, Fricke heights and geodesic apexes).

Standard library integers. Elliptic lifts: M^k mod N against the SL(2, Z/N)-conjugacy classes of the images of S, ST,
(ST)^2, S^-1, (ST)^-1, up to sign; for N = 30 the necessary trace condition tr in {0, +-1} mod N.
Reading the card leaves unstated: r and the discretization of M3a, B, w, c_0 of M4a, the locus of M3c's peaks, M4b's rule
and B1945's laws (M6); nothing reading them is computed.
Plain run: DECISIVE lines, exit 0. --control replaces M by S, which is elliptic; exit 1.
"""
import sys, itertools, math
from math import gcd


def mm(A, B, N=None):
    C = (A[0] * B[0] + A[1] * B[2], A[0] * B[1] + A[1] * B[3], A[2] * B[0] + A[3] * B[2], A[2] * B[1] + A[3] * B[3])
    return tuple(x % N for x in C) if N else C


def canon(A, N):
    return min(tuple(x % N for x in A), tuple((-x) % N for x in A))


def mpow(A, k, N):
    X = (1, 0, 0, 1)
    for _ in range(k):
        X = mm(X, A, N)
    return X


def order(A, N):
    k, X = 1, tuple(x % N for x in A)
    while canon(X, N) != canon((1, 0, 0, 1), N):
        X, k = mm(X, A, N), k + 1
    return k


def inv(A, N):
    return (A[3] % N, (-A[1]) % N, (-A[2]) % N, A[0] % N)


def main(control):
    M = (0, -1, 1, 0) if control else (2, 1, 1, 1)
    N = 30
    pairs = sorted({min((a, b), ((-a) % N, (-b) % N)) for a in range(N) for b in range(N) if gcd(gcd(a, b), N) == 1})

    def act(v, A):
        w = ((v[0] * A[0] + v[1] * A[2]) % N, (v[0] * A[1] + v[1] * A[3]) % N)
        return min(w, ((-w[0]) % N, (-w[1]) % N))
    left, orbs = set(pairs), []
    while left:
        v = left.pop()
        n, w = 1, act(v, M)
        while w != v:
            left.discard(w)
            w, n = act(w, M), n + 1
        orbs.append(n)
    fix = {k: sum(1 for v in pairs if act(v, mpow(M, k, N)) == v) for k in (1, 12, 24, 36, 48)}
    tr = lambda A: A[0] + A[3]
    trs = sorted({tr(mpow(M, k, 10 ** 12)) % 5 for k in range(1, 61)})
    lifts, trhits = {}, {}
    for n in (5, 6, 10, 15, 30):
        o = order(M, n)
        trhits[n] = [k for k in range(1, o) if tr(mpow(M, k, n)) % n in {0, 1, n - 1}]
        if n <= 15:
            G = [(a, b, c, d) for a in range(n) for b in range(n) for c in range(n) for d in range(n) if (a * d - b * c) % n == 1]
            S = (0, (-1) % n, 1, 0)
            ST = mm(S, (1, 1, 0, 1), n)
            ell = [S, ST, mm(ST, ST, n), inv(S, n), inv(ST, n)]
            cls = {canon(mm(mm(g, e, n), inv(g, n), n), n) for g in G for e in ell}
            lifts[n] = [k for k in range(1, o) if canon(mpow(M, k, n), n) in cls]
        else:
            lifts[n] = "none (no trace hit)" if not trhits[n] else "trace hits %s" % trhits[n]
    print("DECISIVE: M1a: order of M in PSL(2, Z/30) %d; X(30) cusps %d, M-orbit sizes %s, fixed cusps of M^k %s; tr(M^k) mod 5 in %s; "
          "elliptic lifts of M^k on Y(N) %s; trace hits (0, +-1 mod N) %s"
          % (order(M, 30), len(pairs), sorted(orbs), fix, trs, lifts, trhits))
    L, R = (1, 1, 0, 1), (1, 0, 1, 1)
    cnt = {"parabolic": 0, "hyperbolic": 0, "elliptic": 0}
    tot = 0
    for n in range(1, 11):
        for w in itertools.product((L, R), repeat=n):
            X = (1, 0, 0, 1)
            for g in w:
                X = mm(X, g)
            t = tr(X)
            tot += 1
            cnt["parabolic" if t == 2 else ("hyperbolic" if t > 2 else "elliptic")] += 1
    print("DECISIVE: M2: positive words of length <= 10: %d, %s" % (tot, cnt))

    def h(D):
        n = 0
        for a in range(1, int(math.isqrt(-D // 3)) + 2):
            for b in range(-a + 1, a + 1):
                if (b * b - D) % (4 * a):
                    continue
                c = (b * b - D) // (4 * a)
                if c < a or gcd(gcd(a, abs(b)), c) != 1 or (b < 0 and a == c):
                    continue
                n += 1
        return n
    Ds = [D for D in range(-200, -2) if D % 4 in (0, 1) and h(D) == 1]
    fr = ["%.6f" % math.sqrt(n) for n in (1, 2, 3, 5, 6, 10, 15, 30)]
    ap = ["%.6f" % (math.sqrt(n * n + 4 * n) / 2) for n in range(1, 13)]
    print("DECISIVE: M5: class number one discriminants in [-200, -3]: %d %s, heights sqrt(|D|)/2 from %.6f to %.6f; Fricke heights %s; "
          "apex heights of L^n R, n = 1..12: %s" % (len(Ds), Ds, math.sqrt(-max(Ds)) / 2, math.sqrt(-min(Ds)) / 2, fr, ap))
    return all(not v for k, v in lifts.items() if k <= 15) and not trhits[30]


if __name__ == "__main__":
    control = "--control" in sys.argv
    ok = main(control)
    sys.exit((0 if ok else 1) if control else 0)
