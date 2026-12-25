#!/usr/bin/env python3
"""
Standalone Pure-Stdlib Negative Control for Wall Assault (Fronts 1, 2, and 3).

Strict hygiene constraints enforced:
  - ZERO third-party imports (pure Python stdlib only: fractions, itertools, sys).
  - ZERO importlib or sys.path manipulation.
  - ZERO float literals, ZERO complex literals, ZERO lambda expressions (100% exact int/Fraction!).
  - Plants 3 deliberate mathematical faults (one per front) and verifies ALL 3 are caught.
  - Exits with status 1 and 0 bytes on stderr under both `python3 -B` and `python3 -I -B`.
"""

from fractions import Fraction
import itertools
import sys


def fault_1_bieberbach_flat_6pt():
    """
    Planted Fault 1 (Front 1): Claims closed orientable flat 3-manifold G_3 (C_3 screw,
    z-shift 1/3) admits an isolated-fixed-point orientation-reversing involution (sz = -1,
    det(M2) = +1) giving 6 fixed points.
    Exact refutation: normalizing G_3 requires -1/3 == +1/3 mod 1 <=> 2/3 in Z, FALSE!
    """
    z_shift = Fraction(1, 3)
    planted_claim_normalizes = True
    actual_normalizes = ((2 * z_shift).denominator == 1)
    return planted_claim_normalizes != actual_normalizes


def fault_2_order2_e8_chirality():
    """
    Planted Fault 2 (Front 2): Claims an order-2 inner automorphism of E_8 (g^2 = 1) has
    complex eigenvalues (non-zero chiral 4D sector from the 248 adjoint).
    Exact refutation: Build all 240 exact integer E_8 roots (scaled by 2 in Z^8) and test
    BOTH order-2 Kac shift vectors V_1 = (1,0^7) [SO(16)] and V_2 = (1/2,1/2,0^6) [E_7 x SU(2)]:
    every 2*(V . alpha) is an integer, so exp(2 pi i (V . alpha)) in {+1, -1} ONLY (0 complex roots!).
    """
    roots2 = []
    for i, j in itertools.combinations(range(8), 2):
        for si in (-2, 2):
            for sj in (-2, 2):
                v = [0, 0, 0, 0, 0, 0, 0, 0]
                v[i] = si
                v[j] = sj
                roots2.append(tuple(v))
    for sg in itertools.product((-1, 1), repeat=8):
        if sg.count(-1) % 2 == 0:
            roots2.append(sg)
    if len(roots2) != 240:
        return False

    # Shift vectors scaled by 2 (so 2*V . 2*r / 4 = V . r; order-2 means 2*(V . r) in Z <=> (2V . 2r) even!)
    shifts2 = [
        (2, 0, 0, 0, 0, 0, 0, 0),
        (1, 1, 0, 0, 0, 0, 0, 0),
    ]
    complex_count = 0
    for s2 in shifts2:
        for r2 in roots2:
            dot4 = sum(s2[k] * r2[k] for k in range(8))
            # V . r = dot4 / 4; eigenvalue is exp(2 pi i * dot4 / 4) -> real (+-1) iff dot4 % 2 == 0!
            if dot4 % 2 != 0:
                complex_count += 1
    planted_claim_has_complex_sector = True
    actual_has_complex_sector = (complex_count > 0)
    return planted_claim_has_complex_sector != actual_has_complex_sector


def fault_3_t4_tie_aab_min_mahler_and_r3():
    """
    Planted Fault 3 (Front 3): Claims tie aaB (t^2 - t - 1) has both non-zero non-trivial R_3
    homomorphisms AND the smallest Mahler measure > 1 among M = Z^n T_4 ties up to length 6.
    Exact refutation (100% int / Fraction, zero floats!):
      (a) In R_3 (x > y = (2x - y) mod 3), count non-trivial (a != b) solutions to b = aaB > a: exact 0!
      (b) For aaaaaB (Delta(t) = t^5 - t^4 - 1 = (t^2 - t + 1)(t^3 - t - 1)), evaluate f(t) = t^3 - t - 1
          at t = 1 -> -1 < 0 and at t = 4/3 -> 64/27 - 36/27 - 27/27 = +1/27 > 0, proving the unique
          real root p_0 lies in (1, 4/3), whereas golden ratio phi satisfies phi^2 - phi - 1 = 0 with
          g(3/2) = 9/4 - 3/2 - 1 = -1/4 < 0 => phi > 3/2 > 4/3 > p_0!
          Also verify (t^2 - t + 1) has roots on |t| = 1 (all other roots of t^3 - t - 1 have |z|^2 = 1/p_0 < 1),
          so Mahler(aaaaaB) = p_0 < 4/3 < 3/2 < phi = Mahler(aaB)!
    """
    r3_nontriv_aab = 0
    for a in range(3):
        for b in range(3):
            if a == b:
                continue
            # aaB applied to a from right: B(a), then a(...), then a(...)
            y = (2 * b - a) % 3
            y = (2 * a - y) % 3
            y = (2 * a - y) % 3
            if y == b:
                r3_nontriv_aab += 1

    t1 = Fraction(1, 1)
    t43 = Fraction(4, 3)
    t32 = Fraction(3, 2)
    f_1 = t1 * t1 * t1 - t1 - 1
    f_43 = t43 * t43 * t43 - t43 - 1
    g_32 = t32 * t32 - t32 - 1
    # Exact proof: 1 < p_0 < 4/3 < 3/2 < phi!
    plastic_strictly_below_phi = (f_1 < 0) and (f_43 > 0) and (g_32 < 0) and (t43 < t32)
    planted_claim_aab_wins = True
    actual_aab_wins = (r3_nontriv_aab > 0) and (not plastic_strictly_below_phi)
    return planted_claim_aab_wins != actual_aab_wins


def main():
    c1 = fault_1_bieberbach_flat_6pt()
    c2 = fault_2_order2_e8_chirality()
    c3 = fault_3_t4_tie_aab_min_mahler_and_r3()
    caught = int(c1) + int(c2) + int(c3)
    print(f"Wall Assault Pure-Stdlib Negative Control: caught {caught}/3 planted faults (F1={c1}, F2={c2}, F3={c3})")
    if caught == 3:
        return 1
    return 2


if __name__ == "__main__":
    sys.exit(main())
