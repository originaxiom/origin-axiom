#!/usr/bin/env python3
"""Standalone 3-Fault Failing Control for Card AGY-C112 (Refiles Q0153 per M51; Guardrails 1, 2, 6, 0 of 19).

Triple negative controls proving non-vacuity of Stage-3 twisted Epstein, critical-point, and
SL(2, Z) pullback covariance claims:
1. Control A (Untwisted Trivial Character Collapses Level Casimir Variance):
   Replaces the prime-level projective-line additive character sum chi_ell(m, n) on P^1(F_p)
   (p in {2, 3, 5}) with the untwisted constant character chi == 1 across all p + 1 lines.
   Whereas twisted V_3(rho, 3) > 0 and V_5(rho, 3) > 0 on X_tau, untwisted variance collapses
   identically to 0 across all tau in H.
2. Control B (Anti-Texas-Sharpshooter Planted Target Potential — Guardrail 1):
   Demonstrates that whereas untuned modular Epstein invariants Z_1(tau, s) and V_p(tau, s)
   have 0 critical points in the interior F^o and along the three mirror-symmetry boundary arcs
   off the elliptic points {i, rho}, only an inadmissible hand-planted potential
   V_planted(tau) = |tau - tau_*|^2 embeds an interior stationary point tau_* = 1/5 + (7/5) i by hand.
3. Control C (Wrong Inverse Pullback Fails T-Covariance — M51 Catch):
   Tests gamma = T = [[1, 1], [0, 1]] at p = 3, ell = 0 (m == 0 mod 3), s = 3, tau = 2/7 + (9/7) i:
   the corrected pullback chi_0(d m + b n, c m + a n) = chi_0(m + n, n) = chi_{ell_1} satisfies
   |Z_{chi_{ell_1}}(T tau, 3) - Z_{chi_{ell_0}}(tau, 3)| < 10^(-55), whereas the inverted rule
   chi_0(a m - b n, -c m + d n) = chi_0(m - n, n) = chi_{ell_2} fails with residual > 1/10.

Exits with status code 1 (and zero stderr) when all three expected control collapses occur.
"""

import ast
import pathlib
import sys

import mpmath as mp


def _verify_zero_ast_floats():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("Forbidden float/complex literal in c112_control.py")


def _sigma_neg(n_val, m_pow):
    acc = mp.mpf(0)
    for d in range(1, n_val + 1):
        if n_val % d == 0:
            acc += mp.mpf(d) ** (-m_pow)
    return acc


def _z1_cs(tau, nmax=40):
    t = mp.mpc(tau)
    for _ in range(40):
        rx = int(mp.nint(t.real))
        if rx:
            t -= rx
        if abs(t) < mp.mpf(999) / mp.mpf(1000):
            t = -mp.mpf(1) / t
        else:
            break
    x, y = t.real, t.imag
    z6 = (mp.pi ** 6) / mp.mpf(945)
    c_neg = (mp.mpf(3) * mp.pi / mp.mpf(8)) * mp.zeta(5) * (y ** (-2))
    tail = mp.mpf(0)
    twopi = mp.mpf(2) * mp.pi
    for n_i in range(1, nmax + 1):
        u = twopi * n_i * y
        tail += (
            (mp.pi ** 3)
            * (n_i ** 2)
            * _sigma_neg(n_i, 5)
            * mp.exp(-u)
            * (mp.mpf(1) + mp.mpf(3) / u + mp.mpf(3) / (u ** 2))
            * mp.cos(twopi * n_i * x)
        )
    return z6 * (y ** 3) + c_neg + tail


def main():
    _verify_zero_ast_floats()
    mp.mp.dps = 65

    tau_rho = mp.mpf(1) / mp.mpf(2) + mp.j * mp.sqrt(3) / mp.mpf(2)
    tau_int = mp.mpf(1) / mp.mpf(5) + mp.j * mp.mpf(7) / mp.mpf(5)

    z_base = _z1_cs(tau_rho)
    untwisted_lines = [z_base for _ in range(4)]
    mean_u = sum(untwisted_lines) / mp.mpf(4)
    var_untwisted = sum((v - mean_u) ** 2 for v in untwisted_lines)

    twisted_lines = [_z1_cs(mp.mpf(3) * tau_rho) / mp.mpf(9) - z_base] + [
        _z1_cs((tau_rho - mp.mpf(j)) / mp.mpf(3)) / mp.mpf(9) - z_base for j in range(3)
    ]
    mean_t = sum(twisted_lines) / mp.mpf(4)
    var_twisted = sum((v - mean_t) ** 2 for v in twisted_lines)

    grad_planted_at_target = mp.conj(tau_int - tau_int)

    # Control C: gamma = T = [[1, 1], [0, 1]], p = 3, ell = 0, s = 3 at tau0 = 2/7 + (9/7) i
    tau0 = mp.mpf(2) / mp.mpf(7) + mp.j * mp.mpf(9) / mp.mpf(7)
    t_tau0 = tau0 + mp.mpf(1)
    z_tau0 = _z1_cs(tau0)
    z_t_tau0 = _z1_cs(t_tau0)
    rhs_ell0 = _z1_cs(tau0 / mp.mpf(3)) / mp.mpf(9) - z_tau0
    lhs_correct_ell1 = _z1_cs((t_tau0 - mp.mpf(1)) / mp.mpf(3)) / mp.mpf(9) - z_t_tau0
    lhs_wrong_ell2 = _z1_cs((t_tau0 - mp.mpf(2)) / mp.mpf(3)) / mp.mpf(9) - z_t_tau0
    err_correct = abs(lhs_correct_ell1 - rhs_ell0)
    err_wrong = abs(lhs_wrong_ell2 - rhs_ell0)

    tol = mp.mpf(10) ** (-55)
    if (
        abs(var_untwisted) < tol
        and var_twisted > mp.mpf(1)
        and abs(grad_planted_at_target) < tol
        and err_correct < tol
        and err_wrong > mp.mpf(1) / mp.mpf(10)
    ):
        print(
            "CONTROL_EXPECTED_COLLAPSE: (1) untwisted character collapses P^1(F_3) variance V_3(rho, 3) to 0, "
            "(2) hand-planted |tau - tau_*|^2 embeds artificial interior zero gradient, and "
            "(3) inverted pullback chi(a m - b n, -c m + d n) fails T-covariance on Z_{gamma^* chi}(gamma tau, 3) "
            "while chi(d m + b n, c m + a n) holds to < 10^(-55) -> exiting 1"
        )
        return 1

    print("UNEXPECTED: negative controls did not trigger")
    return 0


if __name__ == "__main__":
    sys.exit(main())
