"""A crowd of rings on the surface on which the two records are the ways round, asked with two sorts of sizes: with those that the rings have in the space of the tick, where a ring and what the tick makes of it are one,
each counting e^(-2 size) (a space of three directions has that many more); and with those on an evenly curved surface, each counting e^(-size).
How often does it meet twelve simple rings?  Do two numbers say it, times the meetings with the tick's two weavings?  Does one number say it, times the lengths on the even surface?     python3 two_weavings.py N
Letters: 0 = a, 1 = its opposite, 2 = b, 3 = its opposite.  In the space of the tick the traces of a, b, ab are x, x*, x* with x = (3 + i sqrt 3)/2: x x + y y + z z = x y z, and the tick (a to ab, b to a) takes them to
their conjugates, for it turns space over.  The even surface is the one on which the two records are equally short and at a right angle: traces 2 sqrt 2, 2 sqrt 2, 4."""
import sys
import numpy as np
PHI = (1 + 5 ** .5) / 2
SIMPLE = [(1, 0), (0, 1), (1, 1), (1, -1), (2, 1), (1, 2), (2, -1), (1, -2), (3, 1), (1, 3), (3, 2), (2, 3)]
opposite = lambda w: [l ^ 1 for l in reversed(w)]


def reduced(w):
    o = []
    for l in w:
        if o and o[-1] == l ^ 1: o.pop()
        else: o.append(l)
    return o


def put_in(w, A, B):
    """the word w with A for a and B for b, reduced"""
    T = [A, opposite(A), B, opposite(B)]; return reduced([l for v in w for l in T[v]])


def matrices(x, y, z):
    """two matrices with the traces x, y and the trace z of the product; the ring round the hole is then a shift, if x x + y y + z z = x y z"""
    u = (z + np.sqrt(complex(z * z - 4))) / 2; a = np.array([[x, -1], [1, 0]], complex); b = np.array([[0, u], [-1 / u, y]], complex)
    c = a @ b @ np.linalg.inv(a) @ np.linalg.inv(b); assert abs(np.trace(a @ b) - z) < 1e-12 and abs(np.trace(c) + 2) < 1e-9; return [a, np.linalg.inv(a), b, np.linalg.inv(b)]


TICK = matrices((3 + 1j * 3 ** .5) / 2, (3 - 1j * 3 ** .5) / 2, (3 - 1j * 3 ** .5) / 2)
EVEN = matrices(8 ** .5, 8 ** .5, 4.0)


def rings(N):
    """all rings of up to N letters, each once for each direction, none that is a shorter one gone round again, none with a letter beside its opposite"""
    out = [[] for _ in range(N + 1)]; w = [0] * N
    def go(n, p):
        if n and n == p and (n == 1 or w[n - 1] != w[0] ^ 1): out[n].append(tuple(w[:n]))
        if n == N: return
        lo = w[n - p] if n else 0
        for l in range(lo, 4):
            if n and l == w[n - 1] ^ 1: continue
            w[n] = l; go(n + 1, p if n and l == lo else n + 1)
    go(0, 1); return out


def size(w, M):
    m = np.eye(2)
    for l in w: m = m @ M[l]
    t = m[0, 0] + m[1, 1]; s = np.sqrt(t * t - 4 + 0j); return 2 * np.log(max(abs(t + s), abs(t - s)) / 2)


def meets_a(w):
    """how often a ring crosses the simple ring a. Cut along a: what is left has two ways round, a and a' = b a b^-1; a ring crosses at each b that cannot be taken out, and b a^k b^-1 = a'^k can (Britton)"""
    def times(p, q):
        p = list(p)
        for v in q:
            if p and p[-1] == -v: p.pop()
            else: p.append(v)
        return p
    def push(st, g, e):
        if st and st[-1][1] == -e:
            if e == -1 and all(abs(v) == 1 for v in g): p, _ = st.pop(); return st, times(p, [2 * v for v in g])
            if e == 1 and all(abs(v) == 2 for v in g): p, _ = st.pop(); return st, times(p, [v // abs(v) for v in g])
        st.append((g, e)); return st, []
    st, g = [], []
    for l in w:
        if l < 2: g = times(g, [1 - 2 * l])
        else: st, g = push(st, g, 5 - 2 * l)
    while st:
        p, e = st.pop(0); n = len(st); st, g = push(st, times(g, p), e)
        if len(st) == n + 1: break
    return len(st)


def ways_back():
    """for each simple ring (p, q): the images of a and b under a change of names that takes it to a"""
    steps = [([0, 2], [2]), ([0], [2, 0]), ([0, 3], [2]), ([0], [2, 1])]; undo = [2, 3, 0, 1]; out = {(0, 1): ([2], [0])}; todo = [(([0], [2]), ([0], [2]))]
    while todo and any(v not in out for v in SIMPLE):
        (A, B), (Ai, Bi) = todo.pop(0); v = (A.count(0) - A.count(1), A.count(2) - A.count(3)); v = v if v[0] > 0 else (-v[0], -v[1]); out.setdefault(v, (Ai, Bi))
        for k, (g, h) in enumerate(steps):
            gi, hi = steps[undo[k]]; X = put_in(g, A, B), put_in(h, A, B)
            if len(X[0]) + len(X[1]) < 14: todo.append((X, (put_in(Ai, gi, hi), put_in(Bi, gi, hi))))
    return [out[v] for v in SIMPLE]


def ask(N):
    """for each number of letters up to N: how often the twelve are met by the crowd with the sizes of the tick's space, and by the crowd with those of the even surface"""
    back = ways_back(); a, b, out = np.zeros(12), np.zeros(12), {}
    for n, R in enumerate(rings(N)):
        for w in R:
            s = size(w, TICK)
            if s < 1e-6: continue                                                           # the ring round the hole meets nobody
            i = np.array([meets_a(put_in(w, A, B)) for A, B in back]); a += np.exp(-2 * s) * i; b += np.exp(-size(w, EVEN)) * i
        out[n] = a.copy(), b.copy()
    return out


def words():
    """the twelve simple rings as words, and their lengths on the even surface"""
    out = []
    for p, q in SIMPLE:
        n = p + abs(q); s = [((k + 1) * abs(q)) // n - (k * abs(q)) // n for k in range(n)]; out.append(tuple((2 if q > 0 else 3) if x else 0 for x in s))
    return out


cross = lambda p, q: abs(p[0] * q[1] - p[1] * q[0])
WEAVE = np.array([[cross(v, (PHI, 1)), cross(v, (1, -PHI))] for v in SIMPLE]); LONG = np.array([[size(w, EVEN)] for w in words()])


def off(met, by):
    """(how far off the best combination of the columns is, as a part of each, in the mean of squares; its coefficients)"""
    F = by / met[:, None]; c, *_ = np.linalg.lstsq(F, np.ones(len(met)), rcond=None); return float(np.sqrt(np.mean((F @ c - 1) ** 2))), c


def lines(N):
    out = ["letters | the tick's sizes: off by the two weavings, by the even lengths; the first weaving over the second | the even surface's sizes: off by the even lengths, by the two weavings"]
    for n, (a, b) in ask(N).items():
        if n >= 4: (x, c), (y, _), (z, _), (v, _) = off(a, WEAVE), off(a, LONG), off(b, LONG), off(b, WEAVE); out.append("%7d | %.1f %.1f in 100; %.3f | %.1f %.1f in 100" % (n, 100 * x, 100 * y, c[0] / c[1], 100 * z, 100 * v))
    return out


if __name__ == "__main__":
    print("\n".join(lines(int(sys.argv[1]))))
