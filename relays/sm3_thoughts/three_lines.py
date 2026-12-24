"""What each of the three parity lines carries on a closed run with an odd number of swaps: twisted first cohomology, exact."""
from itertools import product
from collections import Counter
def red(w):
    o = []
    for x in w:
        if o and o[-1] == -x: o.pop()
        else: o.append(x)
    return tuple(o)
inv = lambda w: tuple(-x for x in reversed(w))
def app(f, w):
    o = []
    for x in w: o += f[x] if x > 0 else inv(f[-x])
    return red(o)
L = {1: (1, 2), 2: (2,)}; P = {1: (2,), 2: (1,)}           # a = 1, b = 2
comp = lambda f, g: {k: app(f, g[k]) for k in (1, 2)}
l = (1, 2, -1, -2)
# quaternion group: (sign, axis), axis 0 = 1
T = {(1, 2): (1, 3), (2, 3): (1, 1), (3, 1): (1, 2), (2, 1): (-1, 3), (3, 2): (-1, 1), (1, 3): (-1, 2)}
def mul(p, q):
    s = p[0] * q[0]
    if p[1] == 0: return s, q[1]
    if q[1] == 0: return s, p[1]
    if p[1] == q[1]: return -s, 0
    t = T[p[1], q[1]]; return s * t[0], t[1]
def rho(w):
    r = (1, 0)
    for x in w: r = mul(r, (1, x) if x > 0 else (-1, -x))
    return r
AX = (1, 2, 3)
def ad(q):                                                 # rotation by a unit: diagonal signs on the three axes
    return tuple(1 if q[1] in (0, x) else -1 for x in AX)
def coc(v, w):                                             # crossed hom into the triplet, values v on a, b
    t, s = [0, 0, 0], (1, 1, 1)
    for x in w:
        e = ad(rho((abs(x),)))
        if x < 0: s = tuple(p * q for p, q in zip(s, e))
        t = [p + (1 if x > 0 else -1) * q * r for p, q, r in zip(t, s, v[abs(x)])]
        if x > 0: s = tuple(p * q for p, q in zip(s, e))
    return t
E3 = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
O = (0, 0, 0)
BAS = [{1: E3[0], 2: O}, {1: O, 2: E3[1]}, {1: E3[2], 2: O}]   # one class for each line, none of them trivial
seen = Counter(); n = 0
for size in range(1, 12):
    for bits in product((0, 1), repeat=size):              # each step L, or L then swap
        if sum(bits) % 2 == 0: continue
        f = {1: (1,), 2: (2,)}
        for b in bits:
            f = comp(f, L)
            if b: f = comp(f, P)
        w = app(f, l); c = []
        while w[0] == -w[-1]: c.append(w[0]); w = w[1:-1]
        g = tuple(c)
        while w != inv(l):                                 # rotate to l^-1 itself
            g += (w[0],); w = w[1:] + (w[0],)
        h = {k: red(inv(g) + f[k] + g) for k in (1, 2)}    # the lift with l -> l^-1
        assert app(h, l) == inv(l)
        A, B = rho(h[1]), rho(h[2]); C = mul(A, B)
        R = [[0] * 3 for _ in AX]                          # the cube's rotation: i -> A, j -> B, k -> AB
        for col, q in enumerate((A, B, C)): R[q[1] - 1][col] = q[0]
        # (T c)(x) = R c(h^-1 x); equivalently c(h x) = R c'(x).  Read at l, where h l = l^-1.
        # c is determined by c(l): check that, then the action on c(l) in R^3 is read off.
        z = [coc(v, l) for v in BAS]
        assert all(z[i][j] != 0 if i == j else z[i][j] == 0 for i in range(3) for j in range(3))
        M = [[0] * 3 for _ in AX]
        Rt = [[R[j][i] for j in range(3)] for i in range(3)]
        for m, v in enumerate(BAS):                        # c'(x) = R^-1 c(h x), again a crossed hom
            v2 = {k: tuple(sum(Rt[i][j] * coc(v, h[k])[j] for j in range(3)) for i in range(3)) for k in (1, 2)}
            q = coc(v2, l)
            for i in range(3): M[i][m] = q[i] // z[m][m]
        assert M == [[-x for x in row] for row in Rt]      # the claim: the act on the three lines is minus the rotation
        tr = sum(R[i][i] for i in range(3))
        kind = {3: "unturned", 1: "a quarter", 0: "a third", -1: "a half"}[tr]
        plus = {3: 0, 1: 0, 0: 0, -1: 2}[tr]; minus = {3: 3, 1: 1, 0: 1, -1: 1}[tr]
        seen[kind, "classes kept with +: %d, with -: %d" % (plus, minus)] += 1; n += 1
print("closed runs (words) with an odd number of swaps, up to size 11, no exception to: act = -(rotation):", n)
for k, v in sorted(seen.items()): print(*k, "| runs:", v)
