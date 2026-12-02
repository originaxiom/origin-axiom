"""sm3 (fam1-v1-unset-06): banking recomputation for Q0136 (refiling Q0109) from the card's definitions (sympy exact; mpmath).

B1 the metallic trace maps' cone-point spectrum at V = 0; B2 T_1's six-cycle; B3 a tropical computation of B1788's
exponents written here from the card's definitions, against the closed form, on every slope k/n with n <= 120.
Plain run: DECISIVE lines, exit 0. --control plants T_(m+1) in place of T_m in B1's Jacobian (the card's own plant);
the spectrum check then fails and the run exits 1.
"""
import sys
from fractions import Fraction as Fr
from math import gcd
import sympy as sp
import mpmath as mp

x, y, z, V = sp.symbols("x y z V", real=True)


def U(n, t):
    if n == -2:
        return sp.Integer(-1)
    if n == -1:
        return sp.Integer(0)
    return sp.chebyshevu(n, t)


def Tm(m, v):
    a, b, c = v
    return (b, sp.expand(U(m - 1, b) * c - U(m - 2, b) * a), sp.expand(U(m, b) * c - U(m - 1, b) * a))


def I(v):
    a, b, c = v
    return a ** 2 + b ** 2 + c ** 2 - 2 * a * b * c - 1


def b1(control):
    rows = []
    for m in range(1, 9):
        img = Tm(m, (x, y, z))
        preserved = sp.expand(I(img) - I((x, y, z))) == 0
        fixed = tuple(sp.simplify(t.subs({x: 1, y: 1, z: 1})) for t in img) == (1, 1, 1)
        J = sp.Matrix(Tm(m + 1 if control else m, (x, y, z))).jacobian([x, y, z]).subs({x: 1, y: 1, z: 1})
        lam = (m + sp.sqrt(m * m + 4)) / 2
        ys = []
        for ev, mult in J.eigenvals().items():
            val = sp.N(sp.log(abs(sp.N(ev, 60))) / sp.log(lam), 40)
            ys += [round(float(val), 12)] * mult
        rows.append((m, preserved, fixed, sorted(ys)))
    return rows


def b2():
    c = sp.sqrt(1 + V)
    p0 = (sp.Integer(0), sp.Integer(0), c)
    orbit = [p0]
    for _ in range(6):
        orbit.append(tuple(sp.simplify(t) for t in Tm(1, (orbit[-1][0], orbit[-1][1], orbit[-1][2]))))
    period6 = all(sp.simplify(orbit[6][k] - p0[k]) == 0 for k in range(3)) and \
        all(any(sp.simplify(orbit[j][k] - p0[k]) != 0 for k in range(3)) for j in range(1, 6))
    Jf = sp.Matrix(Tm(1, (x, y, z))).jacobian([x, y, z])
    M = sp.eye(3)
    for j in range(6):
        M = Jf.subs({x: orbit[j][0], y: orbit[j][1], z: orbit[j][2]}) * M
    M = sp.simplify(M)
    cp = sp.factor(M.charpoly(sp.Symbol("t")).as_expr())
    has_one = sp.simplify(M.charpoly(sp.Symbol("t")).as_expr().subs(sp.Symbol("t"), 1)) == 0
    phi = (1 + sp.sqrt(5)) / 2

    def mult(v):
        Mv = sp.N(M.subs(V, v), 50)
        evs = mp.eig(mp.matrix(Mv.tolist()))[0]
        return max(abs(e) for e in evs)
    mp.mp.dps = 40
    m0 = mult(0)
    grid = [mult(sp.Rational(k, 2)) for k in range(0, 21)]
    incr = all(grid[k + 1] > grid[k] for k in range(len(grid) - 1))
    return period6, str(cp), has_one, m0, abs(m0 - sp.N(phi ** 6, 40)), incr


# ---------- B3
QI = sp.Matrix([[sp.I, 0], [0, -sp.I]])
QJ = sp.Matrix([[0, 1], [-1, 0]])
QK = QI * QJ
B = (QJ, QI, QK)
EPS = QJ
s, p, r = sp.symbols("s p r")
Ms = sp.symbols("M00 M01 M10 M11")
MM = sp.Matrix([[Ms[0], Ms[1]], [Ms[2], Ms[3]]])
GENS = (s, p, r) + Ms


def support(expr):
    poly = sp.Poly(sp.expand(expr), *GENS)
    return [mon for mon, cf in poly.terms() if cf != 0]


def readings():
    out = {}
    for name, S in (("S", sp.Matrix([[s, p], [r, -s]])), ("S~", sp.Matrix([[s, r], [p, -s]]))):
        Y = sp.zeros(3, 3)
        for a in range(3):
            for b in range(3):
                G = B[a].T * EPS * S * B[b]
                Y[a, b] = sp.expand(sum(G[i, j] * MM[i, j] for i in range(2) for j in range(2)))
        entries = [support(Y[a, b]) for a in range(3) for b in range(3)]
        minors = []
        for r1 in range(3):
            for r2 in range(r1 + 1, 3):
                for c1 in range(3):
                    for c2 in range(c1 + 1, 3):
                        minors.append(support(Y[r1, c1] * Y[r2, c2] - Y[r1, c2] * Y[r2, c1]))
        det = support(Y.det())
        out[name] = (entries, minors, det)
    return out


def nn(t):
    t = t - (t.numerator // t.denominator)
    return min(t, 1 - t)


def b3(R):
    sectors = {"(Q,u)": (1, -4), "(Q,d)": (1, 2), "(L,e)": (-3, 6)}
    slopes = sorted({Fr(k, n) for n in range(1, 121) for k in range(n)})
    bad, total, ties = [], 0, 0
    for al in slopes:
        for sec, (qL, qR) in sectors.items():
            w = {s: Fr(1, 8), p: Fr(-1, 8), r: Fr(3, 8)}
            for i in range(2):
                for j in range(2):
                    w[Ms[2 * i + j]] = nn(qL * al + Fr(i, 2)) ** 2 + nn(qR * al + Fr(j, 2)) ** 2 - Fr(1, 8)
            wv = [w[g] for g in GENS]
            for name, (entries, minors, det) in R.items():
                def least(supports):
                    return min(sum(e * c for e, c in zip(mon, wv)) for sup in supports for mon in sup if sup)
                e1, e12 = least(entries), least(minors)
                pred = e12 - 2 * e1
                closed = Fr(1, 2) - (nn(2 * qL * al) + nn(2 * qR * al)) / 2
                total += 1
                if pred != closed:
                    bad.append((str(al), sec, name, str(pred), str(closed)))
    return total, bad, len(slopes)


def main(control):
    r1 = b1(control)
    ok1 = all(pr and fx and ys == [-2.0, 0.0, 2.0] for _, pr, fx, ys in r1)
    for m, pr, fx, ys in r1:
        print("DECISIVE: B1 T_%d preserves I %s, fixes (1,1,1) %s, exponents %s" % (m, pr, fx, ys))
    per6, cp, one, m0, d0, incr = b2()
    print("DECISIVE: B2 period six %s, has eigenvalue 1 %s, multiplier at V = 0 %s, distance to phi^6 %s, increasing on "
          "[0, 10] %s" % (per6, one, mp.nstr(m0, 15), mp.nstr(d0, 3), incr))
    ok2 = per6 and one and d0 < mp.mpf(10) ** -30 and incr
    R = readings()
    total, bad, ns = b3(R)
    print("DECISIVE: B3 slopes k/n with n <= 120: %d slopes, %d cases, m2/m3 exponent off the closed form in %d"
          % (ns, total, len(bad)))
    for row in bad[:10]:
        print("DECISIVE: B3 off: alpha %s %s %s exponent %s closed form %s" % row)
    holds = ok1 and ok2 and not bad
    print("DECISIVE: the card's claim holds on this recomputation: %s" % holds)
    return holds


if __name__ == "__main__":
    control = "--control" in sys.argv
    holds = main(control)
    sys.exit((0 if holds else 1) if control else 0)
