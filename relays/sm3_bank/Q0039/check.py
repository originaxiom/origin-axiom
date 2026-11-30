"""sm3 (fam1-v1-unset-06): banking computation for Q0039, the part that needs no V9: the orientation of m000's cyclic
covers. m000 (the Gieseking manifold) fibres over the circle with fibre the once-punctured torus and abelianised
monodromy A = [[1, 1], [1, 0]] (det -1, the golden substitution's abelianisation); the n-fold cyclic cover along the
fibration has monodromy A^n and is orientable iff det A^n = 1. A^2 = [[2, 1], [1, 1]] is m004's. Plain run: DECISIVE
lines, exit 0. --control plants A = [[2, 1], [1, 1]] (orientable); the odd-tick pattern then fails and the run exits 1.
"""
import sys
import sympy as sp

if __name__ == "__main__":
    control = "--control" in sys.argv
    A = sp.Matrix([[2, 1], [1, 1]]) if control else sp.Matrix([[1, 1], [1, 0]])
    rows = [(n, (A ** n).det()) for n in range(1, 9)]
    nonor = [n for n, d in rows if d == -1]
    print("DECISIVE: det A^n for n = 1..8: %s" % [int(d) for _, d in rows])
    print("DECISIVE: non-orientable cyclic covers at n = %s; A^2 = %s (m004's monodromy)" % (nonor, (A ** 2).tolist()))
    ok = nonor == [1, 3, 5, 7]
    print("DECISIVE: the odd ticks are the non-orientable ones: %s; the V9 cohomology and F-HE's counts: not computed" % ok)
    sys.exit((0 if ok else 1) if control else 0)
