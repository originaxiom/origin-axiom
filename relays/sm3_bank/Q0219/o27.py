"""O_27, G_3, the induced walk operators W_6(B_j) and the Fix(C) Schur complement, exact over Q(omega)"""
from fractions import Fraction as Fr


class Eis:
    """a + b omega, omega^2 = -1 - omega, a, b rational"""
    __slots__ = ("a", "b")

    def __init__(self, a, b=0):
        self.a, self.b = Fr(a), Fr(b)

    def __add__(s, o):
        return Eis(s.a + o.a, s.b + o.b)

    def __sub__(s, o):
        return Eis(s.a - o.a, s.b - o.b)

    def __mul__(s, o):
        # (a + b w)(c + d w) = ac + (ad + bc) w + bd w^2 = (ac - bd) + (ad + bc - bd) w
        return Eis(s.a * o.a - s.b * o.b, s.a * o.b + s.b * o.a - s.b * o.b)

    def conj(s):
        # conj(w) = w^2 = -1 - w
        return Eis(s.a - s.b, -s.b)

    def norm(s):
        return s.a * s.a - s.a * s.b + s.b * s.b

    def inv(s):
        n = s.norm()
        c = s.conj()
        return Eis(c.a / n, c.b / n)

    def iszero(s):
        return s.a == 0 and s.b == 0

    def __eq__(s, o):
        return s.a == o.a and s.b == o.b

    def sqrt3_part(s):
        # a + b(-1 + sqrt(-3))/2 = (a - b/2) + (b/2) sqrt(-3)
        return s.b / 2

    def rational_part(s):
        return s.a - s.b / 2

    def __repr__(s):
        return "%s + %s sqrt(-3)" % (s.rational_part(), s.sqrt3_part())


ZERO, ONE, W = Eis(0), Eis(1), Eis(0, 1)


def Cmap(p):
    x, y, z = p
    return (y, z, x)


def sigma(p):
    x, y, z = p
    return ((3 * y * z - x) % 9, z, y)


def orbit():
    start = (1, 1, 1)
    S, fr = {start}, [start]
    while fr:
        new = []
        for p in fr:
            for q in (Cmap(p), sigma(p)):
                if q not in S:
                    S.add(q)
                    new.append(q)
        fr = new
    return sorted(S)


def perm(f, idx, pts):
    return tuple(idx[f(p)] for p in pts)


def compose(a, b):
    """(a o b)(i) = a[b[i]]"""
    return tuple(a[i] for i in b)


def inverse(a):
    out = [0] * len(a)
    for i, j in enumerate(a):
        out[j] = i
    return tuple(out)


def group(gens):
    e = tuple(range(len(gens[0])))
    S, fr = {e}, [e]
    while fr:
        new = []
        for g in fr:
            for h in gens:
                k = compose(h, g)
                if k not in S:
                    S.add(k)
                    new.append(k)
        fr = new
    return S


def setup(section_seed=0):
    pts = orbit()
    idx = {p: i for i, p in enumerate(pts)}
    c, s = perm(Cmap, idx, pts), perm(sigma, idx, pts)
    G = group([c, s])
    o = idx[(1, 1, 1)]
    H = [g for g in G if g[o] == o]
    c2 = compose(c, c)
    L, R, X = compose(s, c2), compose(s, c), compose(c, compose(s, c))
    Wg = [L, inverse(L), R, inverse(R), X, inverse(X)]
    # a coset section: for each x, an element sending o to x; seed chooses among the three
    reps = {}
    for g in sorted(G):
        reps.setdefault(g[o], []).append(g)
    r = {x: reps[x][(section_seed * (x + 1)) % len(reps[x])] for x in reps}
    r[o] = tuple(range(len(pts)))
    return pts, idx, c, s, G, H, Wg, r, o


def char(h, c, j):
    """chi_j on H = <C>: chi_j(C^k) = omega^(j k)"""
    e = tuple(range(len(h)))
    k, g = 0, e
    while g != h:
        g = compose(c, g)
        k += 1
        assert k < 3
    v = ONE
    for _ in range((j * k) % 3):
        v = v * W
    return v


def walk(j, setup_out):
    pts, idx, c, s, G, H, Wg, r, o = setup_out
    n = len(pts)
    M = [[ZERO] * n for _ in range(n)]
    for x in range(n):
        for g in Wg:
            y = g[x]
            h = compose(inverse(r[y]), compose(g, r[x]))
            assert h[o] == o
            M[y][x] = M[y][x] + char(h, c, j)
    return M


def schur(M, F):
    n = len(M)
    Bk = [i for i in range(n) if i not in F]
    # solve L_BB X = L_BF by Gauss-Jordan
    A = [[M[i][j] for j in Bk] + [M[i][f] for f in F] for i in Bk]
    m = len(Bk)
    for col in range(m):
        piv = next(r_ for r_ in range(col, m) if not A[r_][col].iszero())
        A[col], A[piv] = A[piv], A[col]
        iv = A[col][col].inv()
        A[col] = [v * iv for v in A[col]]
        for r_ in range(m):
            if r_ != col and not A[r_][col].iszero():
                f = A[r_][col]
                A[r_] = [a - f * b for a, b in zip(A[r_], A[col])]
    X = [row[m:] for row in A]
    S = [[M[F[a]][F[b]] - sum((M[F[a]][Bk[k]] * X[k][b] for k in range(m)), ZERO) for b in range(3)] for a in range(3)]
    return S
