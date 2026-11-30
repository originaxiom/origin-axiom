"""sm3 (fam1-v1-unset-06): banking computation for Q0095, the items the card defines: the M-fixed points at order 30
and P96; the cube matrices W; frame C's matrix law under T, S, M on sm3's own frame (checked first against main's
published numbers); the D5 cover's cusps from the card's m004 presentation and permutations. The cut-free Floquet
readouts are not computed (their projector and slice assignment are not defined on the card).
Plain run: DECISIVE lines, exit 0 whatever they say. --control plants W(S) = I; the matrix law then fails and the run
exits 1.
"""
import sys
from fractions import Fraction as Fr
from math import gcd
from itertools import product
import mpmath as mp
import validate_mine
import fc_mine as fc

MM = (2, 1, 1, 1)


def order30():
    pts = []
    for i in range(30):
        for j in range(30):
            v = (Fr(i, 30), Fr(j, 30))
            d1, d2 = v[0].denominator, v[1].denominator
            if d1 * d2 // gcd(d1, d2) == 30:
                pts.append(v)
    return pts


def act(v, g, k=1):
    a, b, c, d = g
    for _ in range(k):
        v = ((v[0] * a + v[1] * c) % 1, (v[0] * b + v[1] * d) % 1)
    return v


def matmul(A, B):
    return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(3)) for j in range(3)) for i in range(3))


def main(control):
    out = []
    pts = order30()
    ordM = next(k for k in range(1, 200) if all(act(v, MM, k) == v for v in pts))
    divs = [k for k in range(1, ordM) if ordM % k == 0]
    least = next((k for k in divs if any(act(v, MM, k) == v for v in pts)), None)
    fixed = {v for v in pts if act(v, MM, least) == v}
    E2 = [(Fr(a, 2), Fr(b, 2)) for a in range(2) for b in range(2) if (a, b) != (0, 0)]
    E3 = [(Fr(a, 3), Fr(b, 3)) for a in range(3) for b in range(3) if (a, b) != (0, 0)]
    F5 = [(Fr(j, 5), Fr(2 * j, 5) % 1) for j in range(1, 5)]
    P96 = {((x[0] + y[0] + z[0]) % 1, (x[1] + y[1] + z[1]) % 1) for x in F5 for y in E2 for z in E3}
    orbits, seen = [], set()
    for v in sorted(fixed):
        if v in seen:
            continue
        o, w = [], v
        while w not in o:
            o.append(w)
            w = act(w, MM)
        seen.update(o)
        orbits.append(len(o))
    out.append("order-30 points %d; ord(M mod 30) = %d; least divisor with a fixed point %s; fixed set %d, equal to P96 "
               "(%d points) %s; M-orbits %s" % (len(pts), ordM, least, len(fixed), len(P96), fixed == P96, sorted(orbits)))
    WT = ((0, 0, 1), (0, 1, 0), (-1, 0, 0))
    WS = ((1, 0, 0), (0, 1, 0), (0, 0, 1)) if control else ((0, 1, 0), (1, 0, 0), (0, 0, 1))
    WM = ((0, 1, 0), (0, 0, -1), (-1, 0, 0))
    I3 = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    grp, todo = {I3}, [I3]
    while todo:
        g = todo.pop()
        for h in (WT, WS):
            n = matmul(g, h)
            if n not in grp:
                grp.add(n)
                todo.append(n)
    proj = {min(g, tuple(tuple(-x for x in r) for r in g)) for g in grp}
    ordW = next(k for k in range(1, 13) if wpower(WM, k) == I3)
    out.append("|<W(T), W(S)>| = %d, modulo +-I %d; ord W(M) = %d; W(M) in the group %s" % (len(grp), len(proj), ordW, WM in grp))
    # frame C's matrix law
    mp.mp.dps = 40
    Wd = {"T": WT, "S": WS, "M": WM}
    G = {"T": (1, 1, 0, 1), "S": (0, -1, 1, 0), "M": (2, 1, 1, 1)}
    worst = mp.mpf(0)
    moduli = [mp.mpc("0.13", "1.2"), mp.mpc("0.31", "1.5"), mp.mpc("-0.2", "2.0")]
    pts_test = [(Fr(1, 30), Fr(7, 30)), (Fr(4, 15), Fr(1, 30)), (Fr(1, 5), Fr(2, 5)), (Fr(1, 6), Fr(1, 3))]
    L = mp.mpf("2.66")
    for t in moduli:
        for v in pts_test:
            vm = (mp.mpf(v[0].numerator) / v[0].denominator, mp.mpf(v[1].numerator) / v[1].denominator)
            for name, g in G.items():
                t2, w, L2 = fc.act(g, t, vm, L)
                Wm = mp.matrix([list(r) for r in Wd[name]])
                for sec in ("up", "down", "lep"):
                    Y0 = fc.coupling(t, vm, L, sec)
                    Y1 = fc.coupling(t2, w, L2, sec)
                    Z = Wm * Y0 * Wm.T
                    k = max(((i, j) for i in range(3) for j in range(3)), key=lambda ij: abs(Z[ij]))
                    ph = Y1[k] / Z[k]
                    worst = max(worst, abs(abs(ph) - 1), max(abs(Y1[i, j] - ph * Z[i, j]) for i in range(3) for j in range(3)))
    law = worst < mp.mpf(10) ** -28
    out.append("frame C's law Y(g tau, p g^-1; L + ln|c tau + d|) = e^(i phi) W(g) Y W(g)^T, g = T, S, M, three sectors, "
               "three moduli, four points, below 1e-28: %s" % law)
    # the D5 cover
    pa, pb = (0, 4, 3, 2, 1), (1, 0, 4, 3, 2)
    inv = lambda p: tuple(p.index(i) for i in range(5))
    perm = {"a": pa, "b": pb, "A": inv(pa), "B": inv(pb)}

    def word(wd):
        p = tuple(range(5))
        for ch in wd:
            p = tuple(perm[ch][p[i]] for i in range(5))
        return p
    rel = word("aBAbaBabAB") == tuple(range(5))
    pl = word("bABaaBAb")
    reach, todo = {0}, [0]
    while todo:
        i = todo.pop()
        for p in (pa, pb):
            if p[i] not in reach:
                reach.add(p[i])
                todo.append(p[i])
    cyc, seen = [], set()
    for i in range(5):
        if i in seen:
            continue
        c, j = 0, i
        while j not in seen:
            seen.add(j)
            j = pa[j]
            c += 1
        cyc.append(c)
    out.append("D5 cover: relator holds %s, p_l = id %s, transitive %s, meridian degrees of the cusps %s"
               % (rel, pl == tuple(range(5)), len(reach) == 5, sorted(cyc)))
    ok = (least == 12 and fixed == P96 and len(fixed) == 96 and sorted(orbits) == [12] * 8 and len(grp) == 48
          and len(proj) == 24 and ordW == 3 and law and rel and pl == tuple(range(5)) and sorted(cyc) == [1, 2, 2])
    v = validate_mine.run()
    out.insert(0, "the frame against main's published numbers: %s" % sorted(v.items()))
    for l in out:
        print("DECISIVE: " + l)
    print("DECISIVE: the computed items agree with the card: %s; the cut-free Floquet readouts: not computed" % (ok and all(v.values())))
    return ok


def wpower(Wm, k):
    P = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    for _ in range(k):
        P = matmul(P, Wm)
    return P


if __name__ == "__main__":
    control = "--control" in sys.argv
    ok = main(control)
    sys.exit((0 if ok else 1) if control else 0)
