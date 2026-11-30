"""sm3 (fam1-v1-unset-06): banking recomputation for Q0021, the cross-family check of SM-C11 and SM-R610.

My own computations for those cards (Q0035's and Q0043's, copied into this folder), and rho_H from my own frame-C
Higgs triplet. Plain run: DECISIVE lines, exit 0. --control runs every part on a planted fault; all fail; exit 1.
"""
import sys
import c11_mine
import r610_mine
import rhoH_mine

if __name__ == "__main__":
    control = "--control" in sys.argv
    print("DECISIVE: part SM-C11")
    h1 = c11_mine.main(control)
    print("DECISIVE: part rho_H")
    h2 = rhoH_mine.main(control)
    print("DECISIVE: part SM-R610 (the parts computable without W46's pieces)")
    h3 = r610_mine.main(control)
    print("DECISIVE: Q0021's computable items hold: %s; the 17/24 floor under W46's pieces: not computed" % (h1 and h2 and h3))
    if control:
        sys.exit(1 if not (h1 or h2 or h3) else 0)
    sys.exit(0)
