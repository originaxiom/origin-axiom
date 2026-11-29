#!/usr/bin/env python3
"""Standalone Self-Contained Failing Control for Card AGY-C80 (Zero sys.path / Sibling Imports):
Tests two deliberate mutations on the canonical cusp torus tau = omega:
1. Flips one sign in Jacobi's even spin sum (theta_00^4 + theta_01^4 - theta_10^4), breaking q^0 cancellation (gives 2 != 0).
2. Evaluates bare quasi-modular E_2(omega) without the non-holomorphic -3/(pi Im(omega)) connection, failing E_2_hat(omega) = 0.
Prints diagnostics to stdout (0 stderr) and exits 1.
"""

import sys
import mpmath as mp
import sympy as sp


def main():
    p_var = sp.Symbol("p")
    th00_p = sp.Integer(1) + 2 * (p_var + p_var ** 4)
    th01_p = sp.Integer(1) + 2 * (-p_var + p_var ** 4)
    th10_4 = 16 * p_var * ((sp.Integer(1) + p_var ** 2) ** 4)
    mutated_spin_sum = sp.Poly(sp.expand(th00_p ** 4 + th01_p ** 4 - th10_4), p_var, domain="ZZ")
    q0_coeff = int(mutated_spin_sum.nth(0))
    spin_cancel_holds = (q0_coeff == 0)

    mp.mp.dps = 50
    i_mp = mp.mpc(0, 1)
    tau_om = (-mp.mpf(1) + i_mp * mp.sqrt(3)) / mp.mpf(2)
    q_md = mp.exp(mp.mpf(2) * mp.pi * i_mp * tau_om)
    e2_bare = mp.mpf(1)
    for n in range(1, 45):
        s1 = sum(d for d in range(1, n + 1) if n % d == 0)
        e2_bare -= mp.mpf(24 * s1) * (q_md ** n)
    e2_zero_holds = (abs(e2_bare) < mp.mpf(10) ** (-30))

    verdict = bool(spin_cancel_holds and e2_zero_holds)
    print(f"CONTROL_FAILED: mutated_q0_coeff={q0_coeff} bare_E2_zero={e2_zero_holds} verdict={verdict}")
    sys.exit(0 if verdict else 1)


if __name__ == "__main__":
    main()
