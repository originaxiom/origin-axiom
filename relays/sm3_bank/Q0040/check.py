"""sm3 (fam1-v1-unset-06): banking computation for Q0040, the parts that need no census (m004 alone; the steps after E6).
The census-wide counts are not computed (no allowed tool gives the census's presentations here). Plain run: DECISIVE
lines, exit 0. --control plants a wrong relator for m004; its counts then fail and the run exits 1.
"""
import sys
import census_mine

if __name__ == "__main__":
    control = "--control" in sys.argv
    ok1, lines, _ = census_mine.m004_report(control)
    ok2, lines2 = census_mine.post_e6_report()
    for l in lines + lines2:
        print("DECISIVE: " + l)
    print("DECISIVE: the parts computed agree with the card: %s; the census-wide counts: not computed" % (ok1 and ok2))
    if control:
        sys.exit(1 if not ok1 else 0)
    sys.exit(0)
