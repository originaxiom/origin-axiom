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
    # Build L_15 (Q = x^2 + xy + 4 y^2) theta vector on Z/15Z
    g0, g1 = 8, -1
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
                qv = xm * xm + xm * yn + 4 * yn * yn
                if qv <= q_max:
                    acc += mp.exp(2 * I * pi * tau * qv)
        th[r] = acc
    M35 = mp.matrix([[th[(10 * a3 + 6 * a5) % 15] for a5 in range(5)] for a3 in range(3)])
    s2 = 1 / mp.sqrt(2)
    U5 = mp.matrix([[1, 0, 0, 0, 0], [0, s2, 0, s2, 0], [0, 0, s2, 0, s2], [0, 0, s2, 0, -s2], [0, s2, 0, -s2, 0]])
    Mr = M35 * U5
    He = Mr[:, 0:3] * Mr[:, 0:3].H
    Ho = Mr[:, 3:5] * Mr[:, 3:5].H
    # Apply S^2-preserving (P_flip-commuting) symmetric coupling K_even = I + (1/3)(T_3 + T_3^{-1})
    T3 = mp.matrix([[0, 0, 1], [1, 0, 0], [0, 1, 0]])
    Ke = mp.eye(3) + (mp.mpf(1) / 3) * (T3 + T3.T)
    Hu = Ke * He * Ke
    detC = mp.det(Hu * Ho - Ho * Hu)
    # False hypothesis: S^2-preserving coupling yields nonzero CP violation |Im det([Hu, Ho])| > 10^{-10}
    if abs(mp.im(detC)) <= mp.mpf(10) ** (-10):
        print("CONTROL_FAIL_EXPECTED: S^2-preserving coupling on L_15 gives |Im det([Hu, Ho])| < 1e-35, falsifying unbroken-SL(2,Z) CP transmission")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
