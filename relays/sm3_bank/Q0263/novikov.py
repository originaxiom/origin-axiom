"""sm3 (fam1-v1-unset-06), Q0263: the 3-generator presentations: b_1, the Alexander polynomial, the triangular collapse.

Words are tuples of +-1, +-2, +-3. Heights and counts as on the card."""
import itertools
from math import gcd
from flint import fmpz_poly


def word(s):
    return tuple((ord(c.lower()) - 96) * (1 if c.islower() else -1) for c in s)


def cyc(w):
    out = []
    for x in w:
        if out and out[-1] == -x:
            out.pop()
        else:
            out.append(x)
    i, j = 0, len(out) - 1
    while i < j and out[i] == -out[j]:
        i, j = i + 1, j - 1
    return tuple(out[i:j + 1])


def ab(w):
    return [sum((x == g) - (x == -g) for x in w) for g in (1, 2, 3)]


def alpha(rels):
    """b_1 and, when it is 1, the primitive class"""
    u, v = map(ab, rels)
    c = [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]]
    g = gcd(*c)
    if g == 0:
        return (3 if not any(u + v) else 2), None
    return 1, tuple(x // g for x in c)


def fox(w, j, al):
    """d w / d x_j under x_i -> t^al_i, as {exponent: coefficient}"""
    h, out = 0, {}
    for x in w:
        a = al[abs(x) - 1] * (1 if x > 0 else -1)
        if x == j:
            out[h] = out.get(h, 0) + 1
        if x == -j:
            out[h + a] = out.get(h + a, 0) - 1
        h += a
    assert h == 0
    return out


def poly(d, m):
    top = max(d, default=m)
    return fmpz_poly([d.get(k + m, 0) for k in range(top - m + 1)])


def alexander(rels, al):
    """the gcd of the three 2 x 2 minors"""
    F = [[fox(w, j, al) for j in (1, 2, 3)] for w in rels]
    m = min((k for r in F for d in r for k in d), default=0)
    P = [[poly(d, m) for d in r] for r in F]
    g = fmpz_poly([])
    for i, j in ((0, 1), (0, 2), (1, 2)):
        g = g.gcd(P[0][i] * P[1][j] - P[0][j] * P[1][i])
    c = [int(x) for x in g.coeffs()]
    while c and c[0] == 0:
        c.pop(0)
    return c


def extreme(w, al, sg):
    """how often each generator occurs on the edges reaching the top (sg = 1) or the bottom (-1) height"""
    h, e = 0, []
    for x in w:
        n = h + al[abs(x) - 1] * (1 if x > 0 else -1)
        e.append((max(sg * h, sg * n), abs(x)))
        h = n
    M = max(a for a, _ in e)
    c = [0, 0, 0]
    for a, g in e:
        c[g - 1] += a == M
    return c


def collapses(rels, al, sg):
    c = [extreme(w, al, sg) for w in rels]
    return any(al[k] != 0 and c[r][i] == 1 and c[1 - r][i] == 0 and c[1 - r][j] == 1
               for r in (0, 1) for i, j, k in itertools.permutations(range(3)))


MOVES = [(i, j, s, side) for i in (1, 2, 3) for j in (1, 2, 3) if i != j for s in (1, -1) for side in (0, 1)]


def move(rels, mv):
    i, j, s, side = mv
    sub = (i, s * j) if side == 0 else (s * j, i)
    inv = tuple(-x for x in reversed(sub))
    return tuple(cyc([y for x in w for y in (sub if x == i else inv if x == -i else (x,))]) for w in rels)


def search(rels, depth=2, cap=45):
    """over at most `depth` Nielsen moves: does the top end, the bottom end, and both at one presentation, collapse"""
    rels = tuple(cyc(w) for w in rels)
    seen, layer = {rels}, [rels]
    up = down = both = False
    for d in range(depth + 1):
        for r in layer:
            if not all(r):
                continue
            al = alpha(r)[1]
            u, v = collapses(r, al, 1), collapses(r, al, -1)
            up, down, both = up or u, down or v, both or (u and v)
        if both or d == depth:
            break
        new = []
        for r in layer:
            for mv in MOVES:
                q = move(r, mv)
                if q not in seen and sum(map(len, q)) <= cap:
                    seen.add(q)
                    new.append(q)
        layer = new
    return up, down, both


def run(manifolds):
    out = {}
    for m in manifolds:
        if len(m["generators"]) != 3 or len(m["relators"]) != 2:
            continue
        rels = [word(w) for w in m["relators"]]
        b, al = alpha(rels)
        if b != 1:
            out[m["name"]] = (b, None, None)
            continue
        c = alexander(rels, al)
        out[m["name"]] = (1, abs(c[0]) == 1 and abs(c[-1]) == 1, search(rels))
    return out
