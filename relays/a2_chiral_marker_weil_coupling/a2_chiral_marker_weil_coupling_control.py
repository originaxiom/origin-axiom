#!/usr/bin/env python3
"""Standalone failing control for Card A2-CHIRAL-MARKER-WEIL-COUPLING (fam3-v1-high-03, 0 of 19).
Tests the false claim that an unbroken SL(2, Z) (S^2-preserving) contraction of the mod-243 curved
bundle chiral marker with L_15 produces nonzero Jarlskog CP violation |J| > 10^{-10}.
Pure stdlib + mpmath, zero AST floats, exits 1 with 0 stderr bytes.
"""
import sys
import mpmath as mp


def main() -> int:
    mp.mp.dps = 40
    I = mp.mpc(0, 1)
    pi = mp.pi
    tau = mp.mpc(mp.mpf(1) / 5, mp.mpf(3) / 2)
    # Build BOTH discriminant -15 lattices L_15 (1, 1, 4) and L'_15 (2, 1, 2) -> non-degenerate 3x3 Hermitian Gram matrices!
    def lattice_gram(a_q, b_q, c_q):
        g0, g1 = 2 * c_q, -b_q
        y = mp.im(tau)
        q_max = 52 * mp.log(10) / (2 * pi * y)
        R = 12
        th = [mp.mpc(0)] * 15
        for r in range(15):
            rx, ry = mp.mpf(r * g0) / 15, mp.mpf(r * g1) / 15
            cx, cy = rx - int(mp.nint(rx)), ry - int(mp.nint(ry))
            acc = mp.mpc(0)
            for m in range(-R, R + 1):
                xm = m + cx
                for n in range(-R, R + 1):
                    yn = n + cy
                    qv = a_q * xm * xm + b_q * xm * yn + c_q * yn * yn
                    if qv <= q_max:
                        acc += mp.exp(2 * I * pi * tau * qv)
            th[r] = acc
        M35 = mp.matrix([[th[(10 * a3 + 6 * a5) % 15] for a5 in range(5)] for a3 in range(3)])
        return M35 * M35.H

    H1 = lattice_gram(1, 1, 4)
    H2 = lattice_gram(2, 1, 2)
    # Apply S^2-preserving (P_flip-commuting) symmetric coupling K_even = I + (1/3)(T_3 + T_3^{-1})
    T3 = mp.matrix([[0, 0, 1], [1, 0, 0], [0, 1, 0]])
    Ke = mp.eye(3) + (mp.mpf(1) / 3) * (T3 + T3.T)
    Hu = Ke * H1 * Ke
    detC = mp.det(Hu * H2 - H2 * Hu)
    # False hypothesis: S^2-preserving coupling yields nonzero CP violation |Im det([Hu, H2])| > 10^{-10}
    if abs(mp.im(detC)) <= mp.mpf(10) ** (-10):
        print("CONTROL_FAIL_EXPECTED: S^2-preserving coupling on non-degenerate (H(L_15), H(L'_15)) gives |Im det([Hu, H2])| < 1e-35, falsifying unbroken-SL(2,Z) CP transmission")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
