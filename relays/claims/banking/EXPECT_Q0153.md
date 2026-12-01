# Expectation, Q0153 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0153.md on the queue's branch (fam3-v1-high-01, agy/cusp-action-2026-11-20, a2a97a6fc720), read alone
as M71 allows: the claim card only, with its queue record.

This seat will compute, with its own code (relays/claims/banking/q0153_own.py), mpmath at 60 to 170 digits and sympy:
- E1: Z_{chi_ell}(tau, s) for p in {2, 3, 5}, every line, s in {2, 3}, at tau = i and tau = 0.1234 + 1.1789 i, by direct
  coset summation (the zeta part of each class exactly, 1D Poisson in m within each residue class, closed-form K_{3/2},
  K_{5/2}), against p^(1-s) Z_1(g_ell(tau), s) - Z_1(tau, s) with Z_1 from Chowla-Selberg; expected < 1e-75; the cusp
  Laurent ratios [y^s]/zeta(2s) exactly: p - 1 on ell_inf, -(1 - p^(1-2s)) on each ell_j, sum -(1 - p^(2-2s)), the card's
  fractions; on P^1(F_5) the orbits of L = [[1, 1], [0, 1]] and L R = [[1, 1], [1, 2]] ([1, 5] each) and their fixed lines
  (ell_inf, ell_2);
- E2: -(1 - 2^(1-2s)) at s = 3 = -31/32 and -31/32 / 32 = -31/1024; the ratio (E_{ell_0}(tau, 3) - E(tau, 3)) / (E(tau, 3) -
  E(tau, 2)) at tau = i and 1/4 + 3i/2 inside the card's 10^-9 brackets;
- E3: for the 8 potentials (Z_1 and V_2, V_3, V_5 at s = 2, 3): Hessian signatures at i ([+1, -1]) and rho ([+1, +1],
  isotropic); V_2(rho, s) < 1e-140; V_3(rho, s), V_5(rho, s) > 0; F(rho) below F(i) and below F at this seat's own 72 points
  (36 interior, 12 on each of the three mirror arcs; the card does not list its points), and no stationary point among them;
- E4: Z_{gamma^* chi_ell}(gamma tau, s) = Z_{chi_ell}(tau, s) to 1e-75 for gamma in {S, T, S T, T S^-1}, all p, lines and s
  (104 configurations).
Failing control: chi_ell = 1 (untwisted), which makes V_p vanish identically, exit 1.
Expected verdict: ACCEPT if all reproduce.
