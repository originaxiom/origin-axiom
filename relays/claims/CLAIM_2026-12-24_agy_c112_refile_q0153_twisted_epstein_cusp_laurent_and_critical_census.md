# CLAIM CARD — Prime-level P^1(F_p) twisted Epstein sublattice/Hecke decomposition, exact cusp Laurent [y^s] laws, P^1(F_5) shear vs systole fixed-line split, dyadic -31/32 and -31/1024 spin identity, and unbiased Wirtinger-Maass interior + mirror-arc census across X_tau with corrected SL(2, Z) pullback (P-630, P-882) (0 of 19)

- card id: refiles Q0153
- seat code: fam3-v1-high-01
- seat, branch, commit: fam3-v1-high-01, agy/cusp-action-2026-11-20, fdfcaed9290f2fd81e8da0391296ea661334c731
- kind: theorem
- touches: P-630, P-882
- effect: conditions — P-630 and P-882 (refiles Q0153 per M51 with the corrected SL(2, Z) pullback (gamma^* chi_ell)(m, n) =
  chi_ell(d m + b n, c m + a n) satisfying Z_{gamma^* chi_ell}(gamma tau, s) == Z_{chi_ell}(tau, s): proves for prime levels p in
  {2, 3, 5}, s in {2, 3}, and each projective line ell in P^1(F_p) = {ell_inf, ell_0, ..., ell_{p - 1}} with zero-mean additive
  character sum chi_ell(m, n) = p * 1_{L_ell}(m, n) - 1 that Z_{chi_{ell_inf}}(tau, s) = p^(1 - s) Z_1(p tau, s) - Z_1(tau, s) and
  Z_{chi_{ell_j}}(tau, s) = p^(1 - s) Z_1((tau - j)/p, s) - Z_1(tau, s), verified non-tautologically to < 10^(-75) against direct 2D
  congruence-coset 1D-Poisson summation using zero sublattice transformation, with exact cusp Laurent [y^s] / zeta(2s) ratios +(p - 1)
  on ell_inf and -(1 - p^(1 - 2s)) on each of the p horizontal lines (-7/8, -31/32 at p = 2; -26/27, -242/243 at p = 3; -124/125,
  -3124/3125 at p = 5), summing over all p + 1 lines to -(1 - p^(2 - 2s)) (-3/4, -15/16; -8/9, -80/81; -24/25, -624/625); proves on
  P^1(F_5) that cusp shear L = [[1, 1], [0, 1]] decomposes the 6 lines into orbits [1, 5] fixing ell_inf whereas the hyperbolic systole
  L R = [[1, 1], [1, 2]] decomposes them into [1, 5] fixing the unique antipodal systole line ell_2 = {m + 2 n == 0 mod 5}; proves
  symbolically that the dyadic antiperiodic Dirichlet factor at s = 3 equals -(1 - 2^(1 - 2s)) = -31/32 (and half-period scaled
  -31/1024) while certified 10^9 interval enclosures of (E_{ell_0}(tau, 3) - E(tau, 3)) / (E(tau, 3) - E(tau, 2)) vary from
  [4182692867, 4182692868] / 10^9 at tau = i to [-1255263740, -1255263739] / 10^9 at tau = 1/4 + (3/2)i, proving the spin-twisted
  Epstein sum is not a constant linear combination of E(tau, 3) and E(tau, 2); proves via exact analytic Wirtinger 1st and 2nd
  derivatives across all 8 untuned SL(2, Z)-invariant potentials Z_1(tau, s) and Casimir variances V_p(tau, s) = sum_{ell in P^1(F_p)}
  (Z_{chi_ell}(tau, s) - mean)^2 (p in {2, 3, 5}, s in {2, 3}) that V_2(rho, s) == 0 (< 10^(-140)) identically at tau = rho = 1/2 + i
  sqrt(3)/2 by transitive S T 3-cycle action on P^1(F_2) while V_3(rho, s) > 0 and V_5(rho, s) > 0, that tau = i is a strict saddle
  (Hessian signature [+1, -1]) and tau = rho is a strict isotropic local minimum ([+1, +1]) for all 8 untuned potentials (provably
  global on V_2 where V_2(rho, s) == 0 and on Z_1, and strictly below F(i) and all 72 sampled interior and mirror-boundary-arc points
  of F on V_3, V_5), with 0 stationary points across 36 interior points of F^o and 36 points along the three mirror arcs (|tau| = 1, x =
  0, x = 1/2) off {i, rho}; and verifies Z_{gamma^* chi_ell}(gamma tau, s) == Z_{chi_ell}(tau, s) with (gamma^* chi_ell)(m, n) =
  chi_ell(d m + b n, c m + a n) to < 10^(-75) across 104 (gamma, p, ell, s) configurations)
- scope: frame: no frame (real-analytic Epstein spectral sums and projective-line character bundles over X_tau = SL(2, Z) \ H); object:
  character Epstein sums Z_{chi_ell}(tau, s) on P^1(F_p) (p in {2, 3, 5}, s in {2, 3}), cusp Laurent [y^s] coefficients, dyadic -31/32
  and -31/1024 factors, and SL(2, Z)-invariant Casimir variances V_p(tau, s); reach: class; hypotheses: exact SymPy rational algebra and
  85- to 90-digit mpmath Chowla-Selberg vs unreduced Riemann incomplete-gamma heat-kernel evaluation in stdlib, sympy, and mpmath (0 AST
  float/complex literals, 0 JSON floats, zero Standard-Model nouns, zero fitted weights, strictly 0 of 19)
- identifications: none
- definitions: On H = {tau = x + i y : y > 0}, Z_1(tau, s) = (1/2) sum_{(m, n) != (0, 0)} y^s / |m + n tau|^(2s) = zeta(2s) E(tau, s)
  (evaluated for s in {2, 3} via closed-form half-integer Bessel K_{3/2}, K_{5/2} Chowla-Selberg expansion and exact SL(2, Z) Wirtinger
  chain rule d_tau = (1/2)(d_x - i d_y)). For prime p in {2, 3, 5}, P^1(F_p) = {ell_inf} union {ell_j : j in {0, ..., p - 1}} where
  L_{ell_inf} = {(m, n) : n == 0 mod p}, L_{ell_j} = {(m, n) : m + j n == 0 mod p}, chi_ell(m, n) = p * 1_{L_ell}(m, n) - 1, Z_{chi_ell}
  (tau, s) = (1/2) sum_{(m, n) != (0, 0)} chi_ell(m, n) y^s / |m + n tau|^(2s), E_{ell_0}(tau, 3) = Z_{chi_{ell_0}}(tau, 3) / ((-31/32)
  zeta(6)), and V_p(tau, s) = sum_{ell in P^1(F_p)} (Z_{chi_ell}(tau, s) - (1/(p + 1)) sum_{ell'} Z_{chi_{ell'}}(tau, s))^2. Under gamma
  = [[a, b], [c, d]] in SL(2, Z), m + n (a tau + b)/(c tau + d) = ((d m + b n) + (c m + a n) tau)/(c tau + d), so the pullback
  (gamma^* chi_ell)(m, n) = chi_ell(d m + b n, c m + a n) satisfies Z_{gamma^* chi_ell}(gamma tau, s) == Z_{chi_ell}(tau, s) identically.
  Real Hessian eigenvalues of real F(x, y) equal 2(d_tau d_{conj(tau)} F +- |d_tau^2 F|). M51 refile disclosure: refiles Q0153 (AGY-C93,
  a2a97a6fc) by correcting the pullback rule from chi_ell(a m' - b n', -c m' + d n') to chi_ell(d m + b n, c m + a n) across definitions,
  producer E4, countercheck RPF_5, and a 3rd failing control in c112_control.py testing T-covariance failure under the inverted rule. The
  4 decisive lines report E1 (poiss_ok, p2_s3, p5_LR_fixed), E2 (eta_s3, scaled, non_const_across_F), E3 (pots 8, i_saddles,
  rho_iso_local_min, above_rho_72, v2_rho_zero, zeros_72 0), and E4 (cov_ok, checked 104).
- imports: none
- premises on main: B1607, B1953, B1955, B1992, B2008, P-630, P-882
- decisive script: relays/agy_2026-12-24_c112/c112_twisted_epstein_cusp_laurent_and_critical_census_producer.py,
  SHA-256 3aa59b7438e68b39, depends on the standard library, sympy, and mpmath, run as
  python3 relays/agy_2026-12-24_c112/c112_twisted_epstein_cusp_laurent_and_critical_census_producer.py,
  output SHA-256 6ba433b01d85be24
- decisive lines: 4 lines marked "DECISIVE:", SHA-256 6ba433b01d85be24
- failing control: python3 relays/agy_2026-12-24_c112/c112_control.py
- second computation: fam3-v1-high-01 disjoint cold-room countercheck relays/agy_2026-12-24_c112/c112_countercheck.py
  (SHA-256 dbaca2aaa508f520, stdout SHA-256 424621457c34b0a7, JSON output SHA-256 b0be5f0d5166301a, zero shared
  imports and zero echoed producer booleans, evaluating Z_1(tau, s) via Riemann's self-dual 2D heat-kernel Mellin incomplete-gamma
  formula with adaptive lattice cutoffs A <= 245 and zero Bessel functions or Fourier divisor sums, computing P^1(F_5) orbits [1, 5] and
  fixed lines via F_p^2 exterior wedge products under (a v0 - b v1, -c v0 + d v1), deriving -31/32 and -31/1024 symbolically, verifying
  all 6 E2 10^9 residual brackets, V_2(rho, s) < 10^(-80), and all 16 E3 elliptic 10^9 brackets + 90-digit 2nd-order central-stencil
  Hessian eigenvalues, testing 12 fresh seeded interior points + 9 fresh mirror-arc points, and verifying 78 unreduced line-by-line
  SL(2, Z) covariance identities Z_{gamma^* chi_ell}(gamma tau, s) == Z_{chi_ell}(tau, s) without _sl2_to_fund to < 10^(-75) with 0
  discrepancies and 5/5 RPF gates passed)
- already on main?: git grep sweep for "laurent_ys_over_zeta2s_table|v2_at_rho_exact_zero_ok|4182692867" on origin/main (c44f33ee8)
  returns 0 hits: refiles Q0153 per M51 with the corrected SL(2, Z) pullback; B1992 classified algebraic vs transcendental scale inputs
  without decomposing prime-level P^1(F_p) twisted Epstein sums or testing SL(2, Z)-invariant inter-line Casimir variances V_p(tau, s)
  across F, and no arc on main proves V_2(rho, s) == 0, the P^1(F_5) L vs L R fixed-line split (ell_inf vs ell_2), or the non-constancy
  of spin-twisted Epstein residuals relative to E(tau, 3) - E(tau, 2)
- what would make it fail: direct 2D coset Poisson summation disagreeing with p^(1 - s) Z_1(g_ell(tau), s) - Z_1(tau, s) by >= 10^(-75),
  P^1(F_5) fixed lines != ["inf"] under L or != ["2"] under L R, spin-twisted residual brackets overlapping as constant across F, V_2(rho,
  s) != 0, any untuned Z_1 or V_p failing strict saddle signature at tau = i or isotropic local minimum signature at tau = rho or
  exhibiting an interior or mirror-arc stationary point off {i, rho}, or SL(2, Z) covariance drift >= 10^(-75) under chi_ell(d m + b n,
  c m + a n); standalone 3-fault c112_control.py verifies untwisted chi == 1 collapses V_3(rho, 3) to 0, hand-planted |tau - tau_*|^2
  fails Guardrail 1, and inverted pullback chi_ell(a m - b n, -c m + d n) fails T-covariance on Z_{gamma^* chi_ell}(gamma tau, 3),
  exiting 1
