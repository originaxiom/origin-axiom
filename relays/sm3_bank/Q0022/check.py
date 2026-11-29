"""sm3 (fam1-v1-unset-06): banking recomputation for Q0022, the cross-family check of SM-R384, SM-R614 and SM-R635.

My own three computations, the ones I seal for those cards (Q0042, Q0037, Q0034), copied into this folder, with the
card's further items (w_N - w_nu^c a root; the E5 census against (16, 0)). Plain run: DECISIVE lines, exit 0.
--control runs each part on its own planted fault (the column convention for T; eta with the wrong sign of psi; a
wrong monodromy); every part then fails and the run exits 1.
"""
import sys
import r384_mine
import r614_mine
import r635_mine

if __name__ == "__main__":
    control = "--control" in sys.argv
    print("DECISIVE: part V1, SM-R384")
    h1 = r384_mine.main(control)
    print("DECISIVE: part V2, SM-R614")
    h2 = r614_mine.main(control)
    print("DECISIVE: part V3, SM-R635")
    h3 = r635_mine.main(control)
    print("DECISIVE: Q0022 holds on all three parts: %s" % (h1 and h2 and h3))
    if control:
        sys.exit(1 if not (h1 or h2 or h3) else 0)
    sys.exit(0)
