#!/usr/bin/env python3
"""Standalone 0-stderr failing control for Card A2-WEIL-CHIRAL-LAWS (refiles Q0025, 0 of 19).

Plants the false conjecture that tr rho_{N,r}(C_{3,omega}) = Jacobi(+3/N) for 3 not dividing N
and that N == 1 mod 4 suffices for mirror iso-spectrality (falsified at N = 7 and N = 9).
Must exit 1 with zero stderr.
"""
import sys

import mpmath as mp
import sympy as sp


def main() -> int:
    mp.mp.dps = 30
    I = mp.mpc(0, 1)
    # Falsified check 1: N = 7, r = 1 -> true tr = Jacobi(-3/7) = +1, planted Jacobi(+3/7) = -1
    z7 = mp.exp(2 * I * mp.pi / mp.mpf(7))
    G_r = mp.fsum(z7 ** (((-4) * b * b) % 7) for b in range(7))
    G_3r = mp.fsum(z7 ** (((-12) * b * b) % 7) for b in range(7))
    tr_7 = G_3r / mp.conj(G_r)
    wrong_tr = mp.mpf(int(sp.jacobi_symbol(3, 7)))
    ok1 = abs(tr_7 - wrong_tr) < mp.mpf(1) / mp.mpf(10 ** 10)
    # Falsified check 2: N = 9 == 1 mod 4 has no square root of -1 mod 9
    ok2 = any((a * a + 1) % 9 == 0 for a in range(9))
    print(f"CONTROL_FAIL: wrong_tr_ok={ok1} mod9_sqrt_neg1={ok2}")
    return 0 if (ok1 and ok2) else 1


if __name__ == "__main__":
    sys.exit(main())
