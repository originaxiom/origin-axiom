"""B2059, last section: why no history without a circle was found with three whole families.  sm3's lines (relays/sm3_bank/thoughts/EXPECT_THE_MEETING_FIXES_THE_HAND.md), gone through by main, without the seat's program.
T l T^-1 = l^-1, l = a b a^-1 b^-1.  So the hand of V is the hand of T on what l leaves alone (V^l, f dimensions), and k - f is even.
  first    on every V that main's own search finds: is that so?  and is T never one number on more than half of V?
  second   l = 1 and V irreducible: the k phases of T are evenly spaced; how large can the hand be, for any window (b, 1/2 - b)?
  third    five dimensions, f = 3: which three phases give three tens and three fivebars, for every order of the axis up to 60?
  fourth   l = 1, V in rings, circles left between them: as many tens as fivebars and not nought: is the sum of any circle with the force twice, with gravity, and cubed, nought for all circles left?
python3 no_circle_never_three.py [plant]      the plant takes the hand on what l turns over, and has to be seen"""
import itertools, sys
from fractions import Fraction as F
import numpy as np
import no_circle_left_main as M
PLANT = "plant" in sys.argv; bad = []


def c(x, b=F(1, 8)): x = x % 1; return int(b < x < F(1, 2) - b) - int(b < 1 - x < F(1, 2) - b)


def first(N, d, starts):
    seen = {}; rng = np.random.default_rng(7 * N + d); G = M.basis(d)
    for s in itertools.combinations_with_replacement(range(N), d):
        if sum(s) % N or max(s.count(x) for x in s) == d: continue
        T = np.diag(np.exp(2j * np.pi * np.array(s) / N)); b, e, cc = M.solve(np.diag(T).copy(), starts, rng, G)
        for B in b[e < 1e-20]:
            a = cc * B; l = a @ B @ a.conj().T @ B.conj().T
            if abs(np.linalg.det(B) - 1) > 1e-6 or not M.alone([T, B]): continue
            if np.abs(T @ l @ T.conj().T - l.conj().T).max() > 1e-6: bad.append("T does not turn l over"); continue
            w, v = np.linalg.eig(l); at = -1 if PLANT else 1; Q, _ = np.linalg.qr(v[:, abs(w - at) < 1e-5]) if (abs(w - at) < 1e-5).any() else (np.zeros((d, 0)), 0); f = Q.shape[1]
            on = M.phases(Q.conj().T @ T @ Q) if f else np.array([]); one = max([int((abs(np.exp(2j * np.pi * (on - x)) - 1) < 1e-5).sum()) for x in on], default=0)
            whole = (M.hand(M.phases(T)) + M.hand(M.phases(T @ l))) / 2; key = (f, whole)
            if (d - f) % 2 or 2 * one > d: bad.append("parity or the half: %s" % (s,))
            if whole != (M.hand(on) if f else 0): bad.append("the hand is not that of T on V^l: %s" % (s,))
            seen[key] = seen.get(key, 0) + 1
    return seen


def second(): return {k: max(abs(sum(c(x + F(j, k), b) for j in range(k))) for b in (F(i, 48) for i in range(0, 12)) for x in (F(i, 480) for i in range(480))) for k in range(2, 8)}


def third(N):
    out = []
    for x in itertools.combinations_with_replacement([F(i, N) for i in range(N)], 3):
        tens = sum(map(c, x)); bars = sum(c(p + q) for p, q in itertools.combinations(x, 2)) + c(-sum(x))
        if tens == bars == 3: out.append(tuple(int(y * N) for y in x))
    return out


def rings(N):
    """five phases in rings, evenly spaced each, that add up to nothing: (length, first phase) of each ring, in 1/N"""
    one = [(r, x) for r in range(1, 6) if N % r == 0 for x in range(N // r)]
    def go(left, start):
        if not left: yield (); return
        for i in range(start, len(one)):
            if one[i][0] <= left:
                for rest in go(left - one[i][0], i): yield (one[i],) + rest
    for way in go(5, 0):
        # the turn done r times on a ring is one number; its r phases are x + jN/r, and the determinant of all has to be one
        if sum(x + j * N // r for r, x in way for j in range(r)) % N == 0: yield way


def fourth(N):
    ways = equal = 0; free = []
    for way in rings(N):
        at = [((F(x, N) + F(j, r)) % 1, i) for i, (r, x) in enumerate(way) for j in range(r)]; ways += 1
        two = [(p[0] + q[0], p[1], q[1]) for p, q in itertools.combinations(at, 2)]; off = [(p[0] - q[0], p[1], q[1]) for p, q in itertools.permutations(at, 2)]
        tens, bars = sum(c(x) for x, _ in at), sum(c(x) for x, _, _ in two)
        if tens != bars or not tens: continue
        equal += 1; m = len(way); left = [[(way[k][0] if i == k + 1 else -way[k + 1][0] if i == k else 0) for i in range(m)] for k in range(m - 1)]          # the circles between two rings; and sums of two and three of them, since the cube is not linear
        Q = left + [[a + s * b for a, b in zip(u, v)] for u, v in itertools.combinations(left, 2) for s in (1, -1, 2)]
        def ok(q):
            force = sum(3 * c(x) * q[i] for x, i in at) + sum(c(x) * (q[i] + q[j]) for x, i, j in two)
            cube = lambda e: 2 * (sum(10 * c(x) * q[i] ** e for x, i in at) + sum(5 * c(x) * (q[i] + q[j]) ** e for x, i, j in two)) + sum(c(x) * (q[i] - q[j]) ** e for x, i, j in off)
            return force == 0 and cube(1) == 0 and cube(3) == 0
        if all(map(ok, Q)): free.append((way, tens))
    return ways, equal, free


if __name__ == "__main__":
    for N, d, starts in ((8, 2, 40), (12, 3, 60), (12, 4, 60), (12, 5, 30)): print("order %d, dimensions %d: (what l leaves alone, the hand) and how often" % (N, d), dict(sorted(first(N, d, starts).items())))
    print("l = 1, evenly spaced: the most that the hand can be, by dimensions", second())
    T3 = {N: third(N) for N in range(4, 62, 4)}; print("five dimensions, f = 3, three tens and three fivebars, phases in 1/N:"); [print("  axis", N // 2, "N", N, len(v), v[:6], "all alike" if v and all(len(set(t)) == 1 for t in v) else "") for N, v in T3.items()]
    for n in (2, 4, 6, 10, 14):
        w, e, free = fourth(2 * n); print("l = 1, axis %d: %d ways to fall into rings, %d with as many tens as fivebars and not nought; free of all sums: %s" % (n, w, e, free)); bad += ["a way that is free of all sums"] * bool([1 for way, h in free if abs(h) == 3])
    print("WRONG: %d %s" % (len(bad), sorted(set(bad))[:3]) if bad else "all as sm3 has it"); sys.exit(1 if bad else 0)
