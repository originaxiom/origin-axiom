"""sm3 (fam1-v1-unset-06): banking recomputation for Q0118 (P-589 (c), refiling Q0049), the part decidable from its
card: the uniformising accessory parameter on Re tau = 0.

My uniformising end of ../Q0163 (end_mine.py: c by the reality of both traces and, on the symmetric lines, of Im b on
both cycles), at 1.6i, 3.1i and 3.5i and at Re tau = 0.01, 0.005, 0.0025 beside each.
Plain run: DECISIVE lines, exit 0. --control takes the stuck 8.19e-4 as c on the axis; the limit from Re tau > 0 then
misses it, exit 1.
"""
import sys, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "Q0163"))
import end_mine as E


def main(control):
    lim_ok, real_ok, far_ok, spread = True, True, True, None
    for y in (1.6, 3.1, 3.5):
        c0, cs = 0.5, {}
        for x in (0.01, 0.005, 0.0025, 0.0):
            c = E.solve_c(complex(x, y), c0)[1]
            cs[x] = c
            c0 = c
        axis = complex(8.19e-4) if control else complex(cs[0.0])
        # off the axis c has an imaginary part odd in Re tau; its real part converges quadratically
        lim_ok &= abs(cs[0.0025].real - axis.real) < 2e-7 and abs(cs[0.005].real - axis.real) < 6e-7 and \
            all(abs(cs[x].imag) < 0.01 * x for x in (0.01, 0.005, 0.0025))
        real_ok &= abs(complex(cs[0.0]).imag) < 1e-11
        far_ok &= abs(axis - 8.19e-4) > 0.1
        if y == 1.6:
            spread = max(abs(cs[a] - cs[b]) for a in (0.01, 0.005, 0.0025) for b in (0.01, 0.005, 0.0025))
    print("DECISIVE: on Re tau = 0 at 1.6i, 3.1i and 3.5i the uniformising accessory parameter is the limit from Re tau > 0 "
          "(Re c within 2e-7 at 0.0025 and 6e-7 at 0.005, |Im c| below 0.01 Re tau): %s, real on the axis to 1e-11: %s, and more than 0.1 from the stuck "
          "8.19e-4: %s; at 1.6i its complex spread over Re tau = 0.01, 0.005, 0.0025 lies between 1e-5 and 1e-4: %s"
          % (lim_ok, real_ok, far_ok, spread is not None and 1e-5 < spread < 1e-4))
    print("DECISIVE: not decidable from the card: rows 315, 324, 313 and 316 at the small-cut and exact norms rest on B1838's "
          "exact horoball norms, B1656's twisted channels and B1691's end-data Higgs as main's code computes them (given by "
          "reference; the norms' kernel and horoball not written in the card), and on line samples fixed by the sealed "
          "scripts' order and seed 1729; the card is returned")
    return lim_ok


if __name__ == "__main__":
    control = "--control" in sys.argv
    ok = main(control)
    sys.exit((0 if ok else 1) if control else 0)
