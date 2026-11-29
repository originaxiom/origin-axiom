# Expectation, Q0103 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: CLAIM_..._agy_c84_refile_q0028_two_counts_prime5_... (agy/cusp-action-2026-11-20, 2c03eb4feff2), read alone as
M71 allows: the claim card only.

This seat will compute, with its own code (relays/claims/banking/q0103_own.py):
- S the shears P_1, P_2, P_3 as written and the lines they fix (T_cusp); the primes 2..23 with |R_p| = 3 in one C_omega-orbit;
  the systoles U_i, the primes where all three are parabolic, and where each fixes one line and their union is R_p.
  Expected [5] for each.
- J W_{6,tr}'s Jacobian at (3,3,3) (sympy): eigenvalues, expected (14, 5, 5).
- P on Vecs(p), Rays(p), P^1(F_p), p = 2..23: W_{6,omega} commuting with C_{3,omega}; the charged charpolys on H_1 and H_2
  equal (mirror pairing); dim ker_Q(W^2 - 3W + I) on each; the golden primes and pure-cover golden primes, expected [5].
- B O_27 x Leg(5) as written: the neutral spectrum against twice the charged one, and the unpaired part, expected the roots
  of (y^2 - 6y + 4)^2 (y^2 + 6y + 4)^2 (numerical, multiplicity-matched to 1e-8).
- E E_{phi^2} in Leg(5), its T_leg-basis, and the identities W_sys / W_cusp = phi^2, 3/10 - I_4 = (1/10) sin^2(alpha)
  sin^2(2 theta) and the I_6 identity on a dense (theta, alpha) grid (max deviation), plus the 3-element systole orbit.
  Expected as stated.
Failing control: R replaced by R^T (= L) in W_{6,omega}, which must lose the golden kernel at p = 5.
Expected verdict: ACCEPT if all reproduce.
