"""sm3's computations for the census cards that need no census: m004 alone (the figure-eight knot's Riley presentation
<x, y | x W = W y, W = y x^-1 y^-1 x>), and the three steps after E6. Standard library and sympy.
Words use x, y and X, Y for the inverses."""
from fractions import Fraction as Fr
from itertools import product
import sympy as sp

W_ = "yXYx"
RELATOR = "x" + W_ + "Y" + "".join({"x": "X", "X": "x", "y": "Y", "Y": "y"}[c] for c in reversed(W_))


# ---------- finite groups as tuples, with a multiplication
def sl2(p):
    els = [(a, b, c, d) for a, b, c, d in product(range(p), repeat=4) if (a * d - b * c) % p == 1]

    def mul(g, h):
        a, b, c, d = g
        e, f, gg, hh = h
        return ((a * e + b * gg) % p, (a * f + b * hh) % p, (c * e + d * gg) % p, (c * f + d * hh) % p)

    def inv(g):
        a, b, c, d = g
        return (d % p, (-b) % p, (-c) % p, a % p)
    return els, mul, inv, (1, 0, 0, 1)


class Q2:
    """a + b sqrt(2), a and b rational"""
    __slots__ = ("a", "b")

    def __init__(self, a, b=0):
        self.a, self.b = Fr(a), Fr(b)

    def __add__(self, o):
        return Q2(self.a + o.a, self.b + o.b)

    def __sub__(self, o):
        return Q2(self.a - o.a, self.b - o.b)

    def __mul__(self, o):
        return Q2(self.a * o.a + 2 * self.b * o.b, self.a * o.b + self.b * o.a)

    def __neg__(self):
        return Q2(-self.a, -self.b)

    def key(self):
        return (self.a, self.b)


def binary_octahedral():
    def qmul(p, q):
        a1, b1, c1, d1 = p
        a2, b2, c2, d2 = q
        return (a1 * a2 - b1 * b2 - c1 * c2 - d1 * d2, a1 * b2 + b1 * a2 + c1 * d2 - d1 * c2,
                a1 * c2 - b1 * d2 + c1 * a2 + d1 * b2, a1 * d2 + b1 * c2 - c1 * b2 + d1 * a2)
    h = Q2(0, Fr(1, 2))                        # 1/sqrt(2)
    gens = [(h, h, Q2(0), Q2(0)), (Q2(Fr(1, 2)), Q2(Fr(1, 2)), Q2(Fr(1, 2)), Q2(Fr(1, 2)))]
    key = lambda q: tuple(c.key() for c in q)
    one = (Q2(1), Q2(0), Q2(0), Q2(0))
    seen = {key(one): one}
    todo = [one]
    while todo:
        g = todo.pop()
        for s in gens:
            n = qmul(g, s)
            if key(n) not in seen:
                seen[key(n)] = n
                todo.append(n)
    els = list(seen)
    table = {}

    def mul(g, hh):
        if (g, hh) not in table:
            table[(g, hh)] = key(qmul(seen[g], seen[hh]))
        return table[(g, hh)]

    def inv(g):
        a, b, c, d = seen[g]
        return key((a, -b, -c, -d))
    return els, mul, inv, key(one)


def evaluate(word, img, mul, inv, one):
    g = one
    for ch in word:
        g = mul(g, img[ch] if ch in "xy" else inv(img[ch.lower()]))
    return g


def generated(gens, mul, one):
    seen, todo = {one}, [one]
    while todo:
        g = todo.pop()
        for s in gens:
            n = mul(g, s)
            if n not in seen:
                seen.add(n)
                todo.append(n)
    return len(seen)


def surjections(relator, G, aut_order):
    els, mul, inv, one = G
    n = 0
    for gx in els:
        for gy in els:
            img = {"x": gx, "y": gy}
            if evaluate(relator, img, mul, inv, one) == one and generated([gx, gy], mul, one) == len(els):
                n += 1
    return n, Fr(n, aut_order)


def alexander(relator):
    t = sp.symbols("t")
    # Fox derivative d/dx, abelianised x, y -> t
    total, prefix = sp.Integer(0), sp.Integer(1)
    for ch in relator:
        if ch == "x":
            total += prefix
            prefix *= t
        elif ch == "X":
            prefix /= t
            total -= prefix
        elif ch == "y":
            prefix *= t
        else:
            prefix /= t
    poly = sp.factor(sp.simplify(total))
    num = sp.Poly(sp.numer(sp.together(poly)), t)
    # normalise: strip powers of t and the sign
    c = num.all_coeffs()
    while c and c[-1] == 0:
        c.pop()
    p = sp.Poly(c, t)
    if p.LC() < 0:
        p = -p
    return p.as_expr(), abs(p.as_expr().subs(t, -1))


def plants(relator):
    """homomorphisms onto Z/3 (nonzero) and whether H1 surjects onto (Z/2)^3 (rank of H1 mod 2 >= 3)"""
    ex = relator.count("x") - relator.count("X")
    ey = relator.count("y") - relator.count("Y")
    z3 = sum(1 for a, b in product(range(3), repeat=2) if (a or b) and (ex * a + ey * b) % 3 == 0)
    rank2 = 2 - (1 if (ex % 2 or ey % 2) else 0)
    return z3, rank2 >= 3, (ex, ey)


def post_e6():
    # (i) the kernel of SU(3) x SU(2) x U(1) -> S(U(3) x U(2)), U(1) as diag(z^2, z^2, z^2, z^-3, z^-3): z = e^(2 pi i x)
    N = 360
    ker = [Fr(k, N) for k in range(N) if (Fr(-2 * k, N) * 3).denominator == 1 and (Fr(3 * k, N) * 2).denominator == 1]
    cyclic = len(ker) > 0 and all(any((m * min(x for x in ker if x)) % 1 == x for m in range(len(ker))) for x in ker)
    # (ii) traceless commutant of su(3) + su(2) in su(5)
    n = 5
    Xs = sp.symbols("x0:%d" % (n * n))
    X = sp.Matrix(n, n, Xs)
    gens = []
    for blk in ((0, 1, 2), (3, 4)):
        for i in blk:
            for j in blk:
                if i != j:
                    E = sp.zeros(n, n)
                    E[i, j] = 1
                    gens.append(E)
    eqs = [e for E in gens for e in (X * E - E * X)] + [X.trace()]
    sol = sp.linsolve(eqs, Xs)
    (vec,) = sol
    free = sorted(set().union(*[sp.sympify(v).free_symbols for v in vec]), key=str)
    dirs = []
    for f in free:
        dirs.append(sp.Matrix(n, n, [sp.sympify(v).subs({g: (1 if g == f else 0) for g in free}) for v in vec]))
    one_dim = len(dirs) == 1
    along = one_dim and all(dirs[0][i, i] * 3 == -2 * dirs[0][4, 4] if i < 3 else dirs[0][i, i] == dirs[0][4, 4]
                            for i in range(5)) and all(dirs[0][i, j] == 0 for i in range(5) for j in range(5) if i != j)
    # (iii) sin^2 theta_W on the 5
    T3 = [Fr(0), Fr(0), Fr(0), Fr(1, 2), Fr(-1, 2)]
    Y = [Fr(-1, 3)] * 3 + [Fr(1, 2)] * 2
    Q = [a + b for a, b in zip(T3, Y)]
    s2 = sum(a * a for a in T3) / sum(q * q for q in Q)
    return len(ker), cyclic, one_dim, along, s2


def m004_report(control=False):
    rel = RELATOR if not control else "xyXYxY"          # planted: a wrong relator
    lines = []
    alex, d1 = alexander(rel)
    T = sl2(3)
    O = binary_octahedral()
    I = sl2(5)
    n2t, c2t = surjections(rel, T, 24)
    n2o, c2o = surjections(rel, O, 48)
    n2i, c2i = surjections(rel, I, 120)
    z3, z2cube, ab = plants(rel)
    lines.append("m004 (Riley's presentation): abelianisation exponents %s, Alexander polynomial %s, |Delta(-1)| = %s"
                 % (ab, alex, d1))
    lines.append("m004: |2T| = %d, |2O| = %d, |2I| = %d; surjections up to automorphisms: 2T %s, 2O %s, 2I %s"
                 % (len(T[0]), len(O[0]), len(I[0]), c2t, c2o, c2i))
    lines.append("m004 plants: nonzero homomorphisms onto Z/3 %d (3^d - 1 with d = 1 is 2); onto (Z/2)^3 %s" % (z3, z2cube))
    t = sp.symbols("t")
    ok = (sp.expand(alex - (t ** 2 - 3 * t + 1)) == 0 and d1 == 5 and c2t == 2 and c2o == 0 and c2i == 0
          and z3 == 2 and not z2cube and len(T[0]) == 24 and len(O[0]) == 48 and len(I[0]) == 120)
    return ok, lines, {"alex": alex, "d1": d1, "2T": c2t, "2O": c2o, "2I": c2i}


def post_e6_report():
    k, cyc, one, along, s2 = post_e6()
    ok = k == 6 and cyc and one and along and s2 == Fr(3, 8)
    return ok, ["after E6: kernel of order %d, cyclic %s; traceless commutant one-dimensional %s, along diag(2,2,2,-3,-3) %s; "
                "Tr T3^2 / Tr Q^2 on the 5 = %s" % (k, cyc, one, along, s2)]
