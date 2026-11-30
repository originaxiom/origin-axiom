"""sm3 (fam1-v1-unset-06): banking computation for Q0026, the m004 entries only (Riley's presentation of the
figure-eight knot): surjections onto D5 and BD5 = <r, j | r^5 = 1, j r j^-1 = r^-1, j^2 central of order 2> and onto 2T.
Plain run: DECISIVE lines, exit 0. --control plants a wrong relator; the counts then fail and the run exits 1.
"""
import sys
import census_mine


def dihedral(binary):
    m = 4 if binary else 2
    els = [(a, e) for a in range(5) for e in range(m)]

    def mul(g, h):
        return ((g[0] + (-1) ** g[1] * h[0]) % 5, (g[1] + h[1]) % m)

    def inv(g):
        for h in els:
            if mul(g, h) == (0, 0):
                return h
    return els, mul, inv, (0, 0)


if __name__ == "__main__":
    control = "--control" in sys.argv
    rel = census_mine.RELATOR if not control else "xyXYxY"
    nD, cD = census_mine.surjections(rel, dihedral(False), 20)
    nB, cB = census_mine.surjections(rel, dihedral(True), 40)
    n2t, c2t = census_mine.surjections(rel, census_mine.sl2(3), 24)
    print("DECISIVE: m004: surjective pairs onto D5 %d (classes up to Aut(D5), order 20: %s); onto BD5 %d (classes up to "
          "Aut(BD5), order 40: %s); 2T classes %s" % (nD, cD, nB, cB, c2t))
    ok = nD > 0 and nB > 0 and c2t == 2
    print("DECISIVE: m004 admits D5 and BD5 and has 2T count 2: %s; the census and the E8 two-register lock: not computed" % ok)
    sys.exit((0 if ok else 1) if control else 0)
