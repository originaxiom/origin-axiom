"""sm3, own lead: N(V) = c(T on V^l). Parts A (solutions), B (counting), C (the one shape left on axis ten).
usage: meeting_fixes_hand.py [A] [B] [C] [--control]   the control takes the vectors l turns by -1 in the place of those it leaves; it must fail"""
import sys, numpy as np
from itertools import combinations_with_replacement as cwr, combinations
from multiprocessing import Pool
from collections import defaultdict
from no_circle_left import solve, commutant, D
CONTROL = "--control" in sys.argv
def c(n, x):                                   # x in 1/2n
    x %= 2 * n; return int(n < 4 * x < 3 * n) - int(5 * n < 4 * x < 7 * n)
def phases(n, M):
    x = np.angle(np.linalg.eigvals(M)) / np.pi * n; r = np.round(x); assert len(x) == 0 or np.abs(x - r).max() < 1e-3
    return tuple(sorted(int(v) % (2 * n) for v in r))
def left(n, T, l, s=1):
    u, w, vh = np.linalg.svd(l - s * np.eye(len(l))); E = D(vh[w < 1e-6]); 
    return phases(n, D(E) @ T @ E) if E.shape[1] else ()
def one(z):
    n, u, starts, seed = z; a, b, t = solve([v / (2 * n) for v in u], starts, seed); f = defaultdict(int); T = np.diag(t)
    for x, y in zip(a, b):
        irr = commutant([y, T]) == 1; l = x @ y @ D(x) @ D(y); p, q = phases(n, T), phases(n, T @ l)
        e = left(n, T, l, -1 if CONTROL else 1)
        f[(irr, q, e, sum(c(n, v) for v in p + q) / 2, sum(c(n, v) for v in e))] += 1
    return n, u, len(a), dict(f)
def A():
    bad = tot = 0; print("A. N(V) from the two points against c(T on V^l)")
    with Pool(4) as P:
        for k, n, st in ((3, 6, 200), (3, 10, 60), (4, 6, 200), (4, 10, 60), (5, 6, 150)):
            U = [(n, u, st, 7) for u in cwr(range(2 * n), k) if sum(u) % (2 * n) == 0 and u <= tuple(sorted(-v % (2 * n) for v in u)) and max(u.count(v) for v in u) < k]
            if k == 5: U += [(6, u, 3000, 8) for u in ((1, 3, 4, 5, 11), (1, 3, 5, 7, 8), (1, 2, 4, 7, 10), (1, 3, 4, 7, 9))]
            m = b = 0; F = defaultdict(int); I = defaultdict(int)
            for n_, u, _, f in P.imap_unordered(one, U):
                for (irr, q, e, N, M), h in f.items():
                    m += h; b += h * (N != M); F[len(e)] += h
                    if irr: I[(u, q, e, N)] += h
            tot += m; bad += b
            print(f"  k {k} axis {n}: {m} solutions, {b} where the two differ | f met {dict(sorted(F.items()))}", flush=True)
            for (u, q, e, N), h in sorted(I.items()): print("     one part: T", u, "Tl", q, "| T on V^l", e, "| N", int(N), "|", h, "times")
    print("DECISIVE: N(V) = c(T on V^l) on", tot - bad, "of", tot); return bad == 0 and tot > 0
def all_sums(n, p):
    """l = 1, V in the rings p: the sums of the circles really left, with the force twice, with gravity, and cubed; q is one number on a ring, sum nought"""
    X = [v for r in p for v in r]; lab = [i for i, r in enumerate(p) for _ in r]; pr = list(combinations(range(5), 2)); R = np.random.default_rng(3)
    for _ in range(12):
        q0 = [int(z) for z in R.integers(-9, 10, len(p))]; tot = sum(q0[i] for i in lab); q = [5 * q0[i] - tot for i in lab]
        S = lambda t, f, o, e: t * sum(c(n, X[i]) * q[i] ** e for i in range(5)) + f * sum(c(n, X[i] + X[j]) * (q[i] + q[j]) ** e for i, j in pr) + o * sum(c(n, X[i] - X[j]) * (q[i] - q[j]) ** e for i, j in pr)
        if S(3, 1, 0, 1) or S(10, 5, 1, 1) or S(10, 5, 1, 3): return False
    return True
def parts(x, d):
    """every way to put the phases x into evenly spaced rings"""
    if not x: yield []; return
    for m in range(1, len(x) + 1):
        if d % m: continue
        ring = [(x[0] + i * d // m) % d for i in range(m)]; r = list(x)
        try:
            for v in ring: r.remove(v)
        except ValueError: continue
        for p in parts(tuple(r), d): yield [ring] + p
def B():
    print("B. counting, axes 2 to 30"); ok = True; clean = 0
    for n in range(2, 31, 4):
        d = 2 * n; three = []; bal5 = ways = 0; keep = []
        for x in cwr(range(d), 3):
            N = sum(c(n, v) for v in x); M = sum(c(n, v + w) for v, w in combinations(x, 2)) + c(n, -sum(x))
            if N == M == 3: three.append(x)
        say = [x for x in cwr(range(d), 3) if all(n < 4 * v < 3 * n for v in x) and all(4 * (v + w) < 3 * n for v, w in combinations(x, 2))]
        for y in cwr(range(d), 4):
            v = -sum(y) % d
            if v < y[-1]: continue
            x = y + (v,); N = sum(c(n, v) for v in x)
            if N <= 0 or N != sum(c(n, v + w) for v, w in combinations(x, 2)): continue
            bal5 += 1
            for p in parts(x, d):
                ways += 1
                if all_sums(n, p): keep.append((N, p))
        ok &= three == say; clean += len(keep)
        print(f"  axis {n}: f = 3 and three and three:", three if len(three) < 9 else f"{len(three)} triples", "| as said by hand:", three == say, "| f = 5: equal numbers not nought", bal5, "in", ways, "ways to fall into rings, free of all sums:", keep, flush=True)
    print("DECISIVE: the list by hand for f = 3 is right on all axes:", ok, "| f = 5, free of all sums:", clean); return ok and clean == 0
def C(st=3000, rounds=10):
    n = 10; U = sorted({tuple(sorted((3, 3, 4, y, (10 - y) % 20))) for y in range(20)}); hit = defaultdict(int); conv = defaultdict(int); one_part = 0
    print(f"C. axis 10, T = (3, 3, 4, y, 10 - y)/20: {len(U)} sorts, {st * rounds} starts each")
    with Pool(4) as P:
        for _, u, m, f in P.imap_unordered(one, [(n, u, st, 100 + r) for u in U for r in range(rounds)]):
            conv[u] += m
            for (irr, q, e, N, M), h in f.items(): hit[(u, irr, q, e, int(N))] += h; one_part += h * irr
    for u in U: print("  T", u, "solutions", conv[u])
    for z, h in sorted(hit.items(), key=str): print("    ", z[0], "ONE PART" if z[1] else "parts", "Tl", z[2], "T on V^l", z[3], "N", z[4], "|", h)
    print("DECISIVE: solutions with one part and T on V^l = (3, 3, 4):", sum(h for z, h in hit.items() if z[1] and z[3] == (3, 3, 4)), "| with one part at all:", one_part); return True
if __name__ == "__main__":
    do = [z for z in sys.argv[1:] if z in "ABC"] or ["A", "B", "C"]
    sys.exit(0 if all([{"A": A, "B": B, "C": C}[z]() for z in do]) else 1)
