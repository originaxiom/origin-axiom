# EXPECT — Q0153 (sm2, fam1-v1-unset-05), written before any run

- The sublattice identities, by my own hand derivation:
  - ell_inf: n = p n', with tau' = p tau, gives p * p^-s Z_1(p tau) - Z_1.
  - ell_j: m = -j n + p m', with tau' = (tau - j)/p, gives p * p^s * p^-2s Z_1(tau') - Z_1.
  - Both match the card. Expected true.
- The cusp [y^s] ratios: p - 1 on ell_inf and p^(1 - 2s) - 1 on each ell_j, summing to p^(2 - 2s) - 1. These match the
  card's numbers (-7/8 and -31/32 at p = 2, and so on). Expected true. -31/32 = -(1 - 2^-5) at s = 3; the "half-period
  scaled -31/1024" I will check as stated.
- P^1(F_5) orbits under L = [[1, 1], [0, 1]] and L R = [[1, 1], [1, 2]]: both [1, 5], with fixed lines to be found. No
  prior on which line L R fixes.
- The non-constancy brackets of (E_ell0(tau, 3) - E(tau, 3)) / (E(tau, 3) - E(tau, 2)) at tau = i and tau = 1/4 + 3i/2:
  no prior. I will compute them at high precision.
- Hessian signatures:
  - tau = i a saddle and tau = rho a minimum for the SL(2, Z)-invariant Z_1: classical, expected.
  - V_2(rho) = 0, since S T permutes P^1(F_2) transitively and fixes rho: expected.
  - The V_p signatures, and V_3(rho), V_5(rho) > 0: no prior.
- "No stationary point among 72 sampled interior and mirror-arc points": the card does not list its points. I will test
  my own sample of the same size and say so.
- Covariance Z_{gamma^* chi}(gamma tau) = Z_chi(tau): exact by substitution; expected.
