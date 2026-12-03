"""card Q0140: 2T as the 24 Hurwitz unit quaternions, Ad(2T) = A_4 on the imaginary quaternions, Fox cohomology over Q (sm3)"""
import itertools
from fractions import Fraction
import sympy as sp

H = Fraction(1, 2)


def qmul(p, q):
    a1, b1, c1, d1 = p
    a2, b2, c2, d2 = q
    return (a1 * a2 - b1 * b2 - c1 * c2 - d1 * d2, a1 * b2 + b1 * a2 + c1 * d2 - d1 * c2,
            a1 * c2 - b1 * d2 + c1 * a2 + d1 * b2, a1 * d2 + b1 * c2 - c1 * b2 + d1 * a2)


def qinv(p):
    return (p[0], -p[1], -p[2], -p[3])


ONE = (Fraction(1), Fraction(0), Fraction(0), Fraction(0))
UNITS = [tuple(Fraction(s) if k == i else Fraction(0) for k in range(4)) for i in range(4) for s in (1, -1)] + \
        [tuple(H * s for s in sg) for sg in itertools.product((1, -1), repeat=4)]


def ad(q):
    """the 3 x 3 matrix of x -> q x q^-1 on (i, j, k)"""
    cols = []
    for e in range(3):
        x = tuple(Fraction(int(k == e + 1)) for k in range(4))
        y = qmul(qmul(q, x), qinv(q))
        cols.append([y[1], y[2], y[3]])
    return sp.Matrix(3, 3, lambda r, c: sp.Rational(cols[c][r].numerator, cols[c][r].denominator))


CUBE = [sp.Matrix(3, 3, lambda r, c: s[r] * int(p[r] == c)) for p in itertools.permutations(range(3))
        for s in itertools.product((1, -1), repeat=3)]
CUBE = [m for m in CUBE if m.det() == 1]


def evalw(word, gens, imgs):
    gi = {g: i for i, g in enumerate(gens)}
    out = ONE
    for ch in word:
        q = imgs[gi[ch.lower()]]
        out = qmul(out, qinv(q) if ch.isupper() else q)
    return out


def generated(qs):
    seen, front = {ONE}, [ONE]
    gens = list(qs) + [qinv(q) for q in qs]
    while front:
        new = []
        for x in front:
            for g in gens:
                y = qmul(x, g)
                if y not in seen:
                    seen.add(y)
                    new.append(y)
        front = new
    return seen


def surjections(m):
    g = m["generators"]
    out = []
    for imgs in itertools.product(UNITS, repeat=len(g)):
        if all(evalw(r, g, imgs) == ONE for r in m["relators"]) and len(generated(imgs)) == 24:
            out.append(imgs)
    return out


def act(R, q):
    """the automorphism of 2T induced by the rotation R of the cube group (conjugation in 2O), on a quaternion"""
    v = R * sp.Matrix([q[1], q[2], q[3]])
    return (q[0], Fraction(int(sp.numer(v[0])), int(sp.denom(v[0]))), Fraction(int(sp.numer(v[1])), int(sp.denom(v[1]))),
            Fraction(int(sp.numer(v[2])), int(sp.denom(v[2]))))


def orbits(surjs):
    left, reps = set(surjs), []
    while left:
        s = min(left)
        orb = {tuple(act(R, q) for q in s) for R in CUBE}
        assert orb <= set(surjs) and len(orb) == 24
        left -= orb
        reps.append(s)
    return reps


def cocycle_map(word, gens, mats):
    """z(word) as a 3 x 3k matrix in the unknowns (z(g_1), ..., z(g_k)); z(uv) = z(u) + rho(u) z(v)"""
    k = len(gens)
    gi = {g: i for i, g in enumerate(gens)}
    Z = sp.zeros(3, 3 * k)
    rho = sp.eye(3)
    for ch in word:
        i = gi[ch.lower()]
        blk = sp.zeros(3, 3 * k)
        if ch.isupper():
            Minv = mats[i].inv()
            blk[:, 3 * i:3 * i + 3] = -Minv
            step = Minv
        else:
            blk[:, 3 * i:3 * i + 3] = sp.eye(3)
            step = mats[i]
        Z = Z + rho * blk
        rho = rho * step
    return Z, rho


def cohomology(m, mats):
    g = m["generators"]
    k = len(g)
    D1 = sp.Matrix.vstack(*[cocycle_map(r, g, mats)[0] for r in m["relators"]])
    Z1 = D1.nullspace()
    h0 = len(sp.Matrix.vstack(*[M - sp.eye(3) for M in mats]).nullspace())
    b1 = 3 - h0
    h1 = len(Z1) - b1
    # parabolic: z in Z^1 with (z(m), z(l)) = ((rho(m) - 1) v, (rho(l) - 1) v) for some v
    Zm, Rm = cocycle_map(m["meridian"], g, mats)
    Zl, Rl = cocycle_map(m["longitude"], g, mats)
    Zb = sp.Matrix.hstack(*Z1) if Z1 else sp.zeros(3 * k, 0)
    A = sp.Matrix.vstack(sp.Matrix.hstack(Zm * Zb, -(Rm - sp.eye(3))), sp.Matrix.hstack(Zl * Zb, -(Rl - sp.eye(3))))
    ker = A.nullspace()
    proj = sp.Matrix.hstack(*[v[:len(Z1), :] for v in ker]) if ker else sp.zeros(len(Z1), 0)
    kdim = proj.rank() if ker else 0
    return h0, h1, kdim - b1
