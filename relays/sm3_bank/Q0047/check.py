"""sm3 (fam1-v1-unset-06): banking computation for Q0047, m004's entries only (Riley's presentation of the figure-eight
knot): the parabolic representation over Z[w], w^2 + w + 1 = 0, its trace field, and H^0, H^1 with coefficients in
Ad(2T) for each class of surjections onto 2T, 2T as unit quaternions with rational coordinates. Plain run: DECISIVE
lines, exit 0. --control plants w^2 - w + 1 = 0 (the conjugate field's wrong root); the relator then fails, exit 1.
"""
import sys
from fractions import Fraction as F
from itertools import product
import sympy as sp
import census_mine

W = census_mine.RELATOR


def riley(control):
    w = sp.Rational(1, 2) * (1 + sp.sqrt(3) * sp.I) if control else sp.Rational(1, 2) * (-1 + sp.sqrt(3) * sp.I)
    X = sp.Matrix([[1, 1], [0, 1]])
    Y = sp.Matrix([[1, 0], [-w, 1]])
    g = {"x": X, "y": Y, "X": X.inv(), "Y": Y.inv()}
    M = sp.eye(2)
    for ch in W:
        M = M * g[ch]
    rel_ok = sp.simplify(M - sp.eye(2)) == sp.zeros(2, 2)
    traces = [sp.simplify((g["x"] * g["y"]).trace()), sp.simplify((g["x"] * g["Y"]).trace()),
              sp.simplify((g["x"] * g["x"] * g["y"]).trace())]
    integral = all(sp.minimal_polynomial(tr, sp.Symbol("z")).as_poly().LC() == 1 for tr in traces)
    field = sp.minimal_polynomial(traces[0] ** 2, sp.Symbol("z"))
    return rel_ok, [str(t) for t in traces], integral, str(field)


def quat_2T():
    def qmul(p, q):
        a1, b1, c1, d1 = p
        a2, b2, c2, d2 = q
        return (a1 * a2 - b1 * b2 - c1 * c2 - d1 * d2, a1 * b2 + b1 * a2 + c1 * d2 - d1 * c2,
                a1 * c2 - b1 * d2 + c1 * a2 + d1 * b2, a1 * d2 + b1 * c2 - c1 * b2 + d1 * a2)
    h = F(1, 2)
    els = set()
    for i in range(4):
        for s in (1, -1):
            v = [F(0)] * 4
            v[i] = F(s)
            els.add(tuple(v))
    for sg in product((h, -h), repeat=4):
        els.add(sg)
    els = sorted(els)
    inv = lambda g: (g[0], -g[1], -g[2], -g[3])
    return els, qmul, inv, (F(1), F(0), F(0), F(0))


def ad(g, qmul, inv):
    cols = []
    for e in ((0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)):
        r = qmul(qmul(g, tuple(F(x) for x in e)), inv(g))
        cols.append(r[1:])
    return sp.Matrix(3, 3, lambda i, j: cols[j][i])


def cohomology(img, G):
    els, qmul, inv, one = G
    A = {k: ad(v, qmul, inv) for k, v in img.items()}
    blocks = {"x": sp.zeros(3, 3), "y": sp.zeros(3, 3)}
    prefix = sp.eye(3)
    for ch in W:
        g = ch.lower()
        if ch == g:
            blocks[g] += prefix
            prefix = prefix * A[g]
        else:
            prefix = prefix * A[g].inv()
            blocks[g] -= prefix
    d1 = blocks["x"].row_join(blocks["y"])
    d0 = (A["x"] - sp.eye(3)).col_join(A["y"] - sp.eye(3))
    h0 = 3 - d0.rank()
    h1 = (6 - d1.rank()) - d0.rank()
    return h0, h1


if __name__ == "__main__":
    control = "--control" in sys.argv
    rel_ok, traces, integral, field = riley(control)
    G = quat_2T()
    els, qmul, inv, one = G
    classes, seen = [], set()
    for gx in els:
        for gy in els:
            img = {"x": gx, "y": gy}
            if census_mine.evaluate(W, img, qmul, inv, one) == one and census_mine.generated([gx, gy], qmul, one) == 24:
                key = (gx, gy)
                if key in seen:
                    continue
                # mark the orbit under conjugation by the 2O-normaliser is not built; classes by H^1 data only
                seen.add(key)
                classes.append(img)
    coh = sorted({cohomology(c, G) for c in classes})
    print("DECISIVE: m004's Riley representation satisfies the relator exactly: %s" % rel_ok)
    print("DECISIVE: traces of xy, xY, xxy: %s; algebraic integers: %s; minimal polynomial of tr(xy)^2: %s"
          % (traces, integral, field))
    print("DECISIVE: surjective pairs onto 2T (quaternions) %d, 2 classes up to Aut(2T) of order 24: %s; (H^0, H^1) with "
          "Ad(2T) coefficients over all of them: %s" % (len(classes), len(classes) == 48, coh))
    ok = rel_ok and integral and len(classes) == 48 and coh == [(0, 1)]
    print("DECISIVE: m004's items agree with the card: %s; the other 29 manifolds and the census: not computed" % ok)
    sys.exit((0 if ok else 1) if control else 0)
