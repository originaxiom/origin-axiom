"""M71: rings of two records on the surface with a hole, and how often they meet. Own code."""
from math import sqrt
import numpy as np

# ------------------------------------------------ words: 1 = a, 2 = b, minus for the inverse; rings are words read round, either way
def ring(w):
    o = []
    for x in w:
        if o and o[-1] == -x:
            o.pop()
        else:
            o.append(x)
    i = 0
    while len(o) - 2 * i > 1 and o[i] == -o[-1 - i]:
        i += 1
    return tuple(o[i:len(o) - i])


def name(w):
    n = len(w)
    v = tuple(-x for x in reversed(w))
    return min(min(u[i:] + u[:i] for i in range(n)) for u in (w, v))


def apply(f, w):
    o = []
    for x in w:
        o.extend(f[x] if x > 0 else tuple(-y for y in reversed(f[-x])))
    return ring(o)


def rings(N):
    """all rings of up to N letters, once each (either way round), powers left in"""
    out = []
    for n in range(1, N + 1):
        stack = [(x,) for x in (-2, -1, 1, 2)]
        while stack:
            w = stack.pop()
            if len(w) == n:
                if w[0] != -w[-1] and name(w) == w:
                    out.append(w)
                continue
            for x in (-2, -1, 1, 2):
                if x != -w[-1] and x >= w[0]:             # the least spelling begins with its least letter
                    stack.append(w + (x,))
    return out


TICK, BACK = {1: (1, 2), 2: (1,)}, {1: (2,), 2: (-2, 1)}
assert apply(BACK, apply(TICK, (1, 1, 2))) == (1, 1, 2)
K = (1 + sqrt(5)) / 2


def cross_a(w):
    """how often a ring meets the ring a on the surface with a hole: letters b, less two for every b a^k b^-1, which does not come out on the other side"""
    n = len(w)
    p = [i for i in range(n) if abs(w[i]) == 2]
    m = len(p)
    if m < 2:
        return m
    return m - 2 * sum(1 for j in range(m) if w[p[j]] == 2 and w[p[(j + 1) % m]] == -2)


def to_a(p, q):
    """a map that takes the simple ring of slope (p, q), p letters a and q letters b, to a: by Euclid's steps; also that ring's word"""
    f, g = {1: (1,), 2: (2,)}, {1: (1,), 2: (2,)}          # f the map, g its inverse
    A, B = {1: (1, -2), 2: (2,)}, {1: (1,), 2: (2, -1)}
    Ai, Bi = {1: (1, 2), 2: (2,)}, {1: (1,), 2: (2, 1)}
    s = 1 if q >= 0 else -1
    if s < 0:
        f = {1: (1,), 2: (-2,)}
        g = {1: (1,), 2: (-2,)}
        q = -q
    red = lambda h, k: {i: reduce_(sum(((h[x] if x > 0 else tuple(-y for y in reversed(h[-x]))) for x in k[i]), ())) for i in (1, 2)}
    v = np.array([p, q])
    while v[1] != 0:
        if v[0] >= v[1]:                                  # take b's from a's: a -> a b^-1 on classes: (p, q) -> (p, q - p)?  use both and see
            h, hi, M = B, Bi, np.array([[1, -1], [0, 1]])
        else:
            h, hi, M = A, Ai, np.array([[1, 0], [-1, 1]])
        if v[0] == 0:                                     # only b left: exchange
            h, hi, M = {1: (2,), 2: (-1,)}, {1: (-2,), 2: (1,)}, np.array([[0, -1], [1, 0]])
        v = M @ v
        f, g = red(h, f), red(g, hi)
    w = ring(g[1])
    return f, w


def reduce_(w):
    o = []
    for x in w:
        if o and o[-1] == -x:
            o.pop()
        else:
            o.append(x)
    return tuple(o)


SLOPES = [(1, 0), (0, 1), (1, 1), (1, -1), (2, 1), (1, -2), (1, 2), (2, -1), (3, 2), (2, -3), (3, 1), (1, -3)]   # twelve, in pairs: a quarter turn takes (p, q) to (q, -p)
MAPS = []
for p, q in SLOPES:
    f, w = to_a(p, q)
    ab = (sum(np.sign(x) for x in w if abs(x) == 1), sum(np.sign(x) for x in w if abs(x) == 2))
    assert abs(ab[0]) == abs(p) and abs(ab[1]) == abs(q) and ab[0] * ab[1] == p * q, ((p, q), ab)
    assert len(apply(f, w)) == 1 and abs(apply(f, w)[0]) == 1
    MAPS.append(f)
