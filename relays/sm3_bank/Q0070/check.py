"""sm3 (fam1-v1-unset-06): banking computation for Q0070, the part that needs no census presentation: m004.
The five other survivors' presentations are not on the card, so their items are not computed. Plain run: DECISIVE lines,
exit 0. --control plants a wrong relator for m004; its items then fail and the run exits 1.
"""
import sys
import sympy as sp
import census_mine

if __name__ == "__main__":
    control = "--control" in sys.argv
    ok1, lines, d = census_mine.m004_report(control)
    t = sp.symbols("t")
    p = sp.Poly(d["alex"], t)
    monic_pal = p.LC() == 1 and p.all_coeffs() == p.all_coeffs()[::-1]
    for l in lines:
        print("DECISIVE: " + l)
    print("DECISIVE: m004: 5 divides |Delta(-1)| %s; Delta monic and palindromic %s, degree %d (fibre genus %d)"
          % (d["d1"] % 5 == 0, monic_pal, p.degree(), p.degree() // 2))
    ok = ok1 and d["d1"] % 5 == 0 and monic_pal and p.degree() == 2
    print("DECISIVE: the m004 items agree with the card: %s; the other five survivors: not computed" % ok)
    if control:
        sys.exit(1 if not ok else 0)
    sys.exit(0)
