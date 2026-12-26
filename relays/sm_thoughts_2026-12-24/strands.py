"""NONE_WITHOUT_A_SIGN.md, section 3: a field that hears a sign on the two records, on the history of n ticks, n odd: one strand that goes round three times, or three that go round once. What stands, by the words alone (Fox), modulo a prime. No data. python3 strands.py"""
import itertools
p = next(q for q in range(999997, 2 * 10 ** 6, 12) if all(q % d for d in range(2, 1500))); root = next(pow(g, (p - 1) // 6, p) for g in range(2, 50) if pow(g, (p - 1) // 2, p) != 1 and pow(g, (p - 1) // 3, p) != 1)
inv = lambda w: tuple(-x for x in reversed(w))
def red(w): o = []; [o.pop() if o and o[-1] == -x else o.append(x) for x in w]; return tuple(o)
def tick(w): return red(sum((((2,) if x == 1 else (1, 2)) if x > 0 else inv((2,) if x == -1 else (1, 2)) for x in w), ()))
def run(n): A, B = (1,), (2,); [(A := tick(A), B := tick(B)) for _ in range(n)]; return A, B
def mm(A, B): return [[sum(x * y for x, y in zip(r, c)) % p for c in zip(*B)] for r in A]
def iv(A):
    n = len(A); M = [list(r) + [int(i == j) for j in range(n)] for i, r in enumerate(A)]
    for c in range(n):
        k = next(r for r in range(c, n) if M[r][c]); M[c], M[k] = M[k], M[c]; f = pow(M[c][c], p - 2, p); M[c] = [x * f % p for x in M[c]]
        for r in range(n):
            if r != c and M[r][c]: f = M[r][c]; M[r] = [(x - f * y) % p for x, y in zip(M[r], M[c])]
    return [r[n:] for r in M]
def rank(M):
    M, r = [list(x) for x in M], 0
    for c in range(len(M[0])):
        k = next((i for i in range(r, len(M)) if M[i][c]), None)
        if k is None: continue
        M[r], M[k] = M[k], M[r]; f = pow(M[r][c], p - 2, p); M[r] = [x * f % p for x in M[r]]
        for i in range(r + 1, len(M)):
            if M[i][c]: f = M[i][c]; M[i] = [(x - f * y) % p for x, y in zip(M[i], M[r])]
        r += 1
    return r
def stands(n, m, act):
    """constants and steps, up to trivial ones, of the closed history: generators a, b, T; T a T^-1 and T b T^-1 the words of the run, T done 2m times nothing"""
    A, B = run(n); T = 3; rel = [(T, 1, -T) + inv(A), (T, 2, -T) + inv(B), (T,) * (2 * m)]; d = len(act[1]); one = [[int(i == j) for j in range(d)] for i in range(d)]; act = dict(act); act.update({-g: iv(M) for g, M in list(act.items())}); rows = []
    for r in rel:
        P, D = one, {g: [[0] * d for _ in range(d)] for g in (1, 2, 3)}
        for x in r:
            if x > 0: D[x] = [[(u + v) % p for u, v in zip(a, b)] for a, b in zip(D[x], P)]; P = mm(P, act[x])
            else: P = mm(P, act[x]); D[-x] = [[(u - v) % p for u, v in zip(a, b)] for a, b in zip(D[-x], P)]
        assert P == one, (n, r[:6]); rows += [D[1][i] + D[2][i] + D[3][i] for i in range(d)]
    triv = rank([[(act[g][i][j] - (i == j)) % p for g in (1, 2, 3) for i in range(d)] for j in range(d)]); return d - triv, 3 * d - rank(rows) - triv
signs = [(1, 0), (0, 1), (1, 1)]; sg = lambda s, w: (sum(s[abs(x) - 1] for x in w)) % 2
for n in range(1, 16, 2):
    A, B = run(n); m = 1 if n % 3 == 0 else 3; to = [signs.index((sg(s, A), sg(s, B))) for s in signs]; res = {}
    for e in range(6 if m == 3 else 2):
        z = pow(root, e if m == 3 else 3 * e, p); T = [[z if j == to[i] else 0 for j in range(3)] for i in range(3)]                       # T takes each sign to the one that the run makes of it
        act = {1: [[(p - 1 if signs[i][0] else 1) if i == j else 0 for j in range(3)] for i in range(3)], 2: [[(p - 1 if signs[i][1] else 1) if i == j else 0 for j in range(3)] for i in range(3)], 3: T}; res[e] = stands(n, m, act)
    strands = len({min(i, to[i], to[to[i]]) for i in range(3)}); print("%2d ticks, crease %d: %d strand(s) | constants and steps, by the phase of the turn (sixths): %s" % (n, m, strands, {(e if m == 3 else 3 * e): v for e, v in res.items()}))
