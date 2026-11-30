"""sm3 (fam1-v1-unset-06): banking recomputation for Q0038, SM-C23, frame C's joint covariance.

On sm3's own frame C (fc_mine.py, mpmath), checked first against main's published numbers (validate_mine.py: B1945's
Higgs leading terms, the Kronecker limit and F_u's covariance, B1945's rate table and its cusp mixing). Plain run:
DECISIVE lines, exit 0 whatever they say. --control plants the point unmoved as the law; the covariance then fails, and the run exits 1.
"""
import sys
import validate_mine
import c23_mine

if __name__ == "__main__":
    control = "--control" in sys.argv
    v = validate_mine.run()
    print("DECISIVE: the frame against main's published numbers: %s" % sorted(v.items()))
    oks = []
    ok_c23, lines = c23_mine.report(control)
    for l in lines:
        print("DECISIVE: " + l)
    oks.append(ok_c23)
    holds = all(v.values()) and all(oks)
    print("DECISIVE: the card's claim holds on this recomputation: %s" % holds)
    if control:
        sys.exit(1 if not any(oks) else 0)
    sys.exit(0)
