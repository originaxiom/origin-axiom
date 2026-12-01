# CLAIM CARD — Locked Roadmap Step 5C Frame C horocycle-end (C05) and channel-weight (C06) audit: continuous analytic covariant family, exact 2D horoball quadrature, and Roadmap Rule 5 rank-2 non-mergeability (0 of 19)

- card id: new
- seat code: fam3-v1-high-03
- seat, branch, commit: fam3-v1-high-03, agy-002/verify, 453cf647c1f50c82dfb867ea6e35a6fa026346ff
- kind: theorem
- touches: C05, C06, A09, P-421, P-845, P-887
- effect: irreducible — C05, C06, A09, P-421, P-845, and P-887 (roadmap exit-gate bearing: Locked Roadmap Step 5 (P-887),
  auditing the final two unaudited Frame C scoreboard joints C05 (length-2 horocycle end, B1667 and B1927) and C06
  (channel weights at that end, B1656, B1838, and B1932) plus testing Roadmap Rule 5 non-mergeability on live 25-digit
  branch-free mpmath Frame C with zero RNG and zero external files, establishing joints_removed = 0 across both joints
  and completing the entire Frame C nine-joint audit alongside Q0158 and Step 5B: (U1, C05) implements pure
  mpmath 3-stage 6th-order Gauss-Legendre implicit Runge-Kutta Lame uniformization with log-graded puncture integration,
  reproducing exact symmetric cusp areas A_cusp(i) = 5.656854249 = 4 sqrt(2) and A_cusp(omega) = 5.999999996 = 6 with
  L_2(i) = 2.719257651 and exact identity L_2 - L_max = pi (1 - 2 / A_cusp) (< 1e-18), verifies generic end covariance
  L_ell(-1/tau) = L_ell(tau) + ln|tau| and mirror invariance at tau_a = 1/4 + (3/2) i (2.212e-8), and proves across
  |tau| = 1 (polar ray 80 deg) that L_max has a non-analytic corner (ratios d2/d1 = 1.9924, d4/d2 = 1.985) whereas EVERY
  constant-length horocycle L_ell(tau) = L_2(tau) + 2 pi (1/ell - 1/2) shares identical smooth quadratic behavior
  (d2/d1 = 3.9606, d4/d2 = 3.923), exact covariance, and Dirichlet-cell embeddedness across the continuous interval
  ell in (0, 4); live 25-digit Frame C preserves SL(2, Z) invariance (1.099e-25) across ell in {1/2, 1, 2, 3} while
  shifting the 7-vector continuously (sep_ell2_ell1 = 0.087965, sep_ell2_ell3 = 0.069484, sep_ell2_ellhalf = 0.13818),
  proving C05 irreducible inside the analytic covariant class; (U2, C06 Layer 1) verifies the twisted Szego kernel identity
  |P_s/R_s - K_s| = 7.708e-22 against B1656 bil() at tau = i, (1/5, 2/5), computes exact 2D polar Gauss-Legendre
  Dirichlet-cell-minus-horoball integrals N_exact at ell = 2 (L_2) and ell = 1 (L_1 = L_2 + pi), proving Theorem-90
  N_T90 hits N_exact to 2.2236e-6 at ell = 2 (256x sharper than truncated 5.6965e-4) and 3.941e-12 at ell = 1 while the
  truncation gap decays exponentially as exp(-2 pi) (4.4399e-7 at ell = 1) and shifts live Frame C by 0.0016642 at ell = 2;
  and (U3, C06 Layer 2 and Roadmap Rule 5) proves power-law channel weights w_s = N_s^gamma (gamma in {0, 1/2, 1})
  preserve exact SL(2, Z) invariance (1.213e-25) at fixed ell = 2 while shifting Frame C by 0.19609 (gamma = 0) and
  0.12105 (gamma = 1), computes the 2 x 7 Jacobian [dF/dL, dF/dgamma] exposing both leading O(c_s/L) near-collinearity
  (|cos| = 0.9989) and strict rank-2 separation (2.7302 deg), and confirms non-mergeability finitely along the exact
  first-order iso-slope pair (L = 5/2, gamma = 1/2) vs (L = 5, gamma = 1) (identical gamma/L = 1/5, both SL(2, Z)-invariant
  < 1e-24, exact second-order O((c_s/L)^2) separation 0.043361), proving C05 and C06 strictly non-mergeable under Roadmap
  Rule 5 and both irreducible)
- scope: frame: Frame C on the whole (modular surface F = SL(2, Z) \ H with 24-point order-5 average, canonical
  horocycle end family L_ell(tau), and exact/T90/truncated/power-law channel weights, B1667, B1838, B1927, B1928, and
  B1932); object: scoreboard joints C05 and C06 audited for irreducibility and Roadmap Rule 5 dependency/non-mergeability;
  reach: class; hypotheses: pre-registered in relays/SCOPE_A2_STEP5C_FRAME_C_END_AND_WEIGHT_C05_C06.md, pure standard
  library and mpmath only (zero numpy, zero scipy, zero sympy, zero RNG, zero external files, zero AST float literals,
  read-only, strictly 0 of 19)
- identifications: none
- definitions: For punctured torus E_tau \ {0}, the zero-node Lame ODE y''(z) + (wp(z|tau)/4 + c_*(tau)) y(z) = 0
  yields Fuchsian monodromy (A_a, A_b), puncture commutator P = A_b^{-1} A_a^{-1} A_b A_a normalized to translation
  length lam, maximal horoball height h_max = 1/min|c_gamma|, cusp area A_cusp = lam/h_max, Frobenius matching constant
  Im B via log-graded path z(s) = z_0 (z_s/z_0)^s, and covariant horocycle family L_ell(tau) = 2 pi / ell - (2 pi / lam)
  Im B = L_2(tau) + 2 pi (1/ell - 1/2) (with L_max = L_{A_cusp}) and modular-invariant form L_tilde = L + (1/2) ln Im tau
  - (gamma_E + ln pi); at tau = i on square Dirichlet cell [-1/2, 1/2]^2 minus horoball {ln(1/r) - Re g(z) > L_h},
  N_exact = int |K_s(z)|^2 dA against N_trunc = 2 pi L_h + c_s and N_T90 = N_trunc - pi |a_0|^2 exp(-2 L_h); live 25-digit
  Frame C at tau_0 = 23/100 + (137/100) i (L_0 = 5/2) forms 3x3 contractions on BLOCKS = [Q_j, Q_i, Q_k] for charges
  s1 = (1, -4) and s2 = (1, 2) with channel weights N_s^gamma (gamma in {0, 1/2, 1}) and non-squaring 6x6 Jordan-Wielandt
  SVD outputting the 12-pair average 7-vector (sv1_2/sv1_3, sv1_1/sv1_3, sv2_2/sv2_3, sv2_1/sv2_3, |V_12|, |V_23|, |V_13|).
- imports: none
- premises on main: B1656, B1667, B1838, B1927, B1928, B1932, B1937, P-421, P-845, P-887
- decisive script: relays/a2_step5c_frame_c_end_and_weight_audit/a2_step5c_frame_c_end_and_weight_audit_decisive.py,
  SHA-256 7882a242f369a37c, depends on the standard library and mpmath, run as python3
  relays/a2_step5c_frame_c_end_and_weight_audit/a2_step5c_frame_c_end_and_weight_audit_decisive.py, output SHA-256
  7c4c1056f8067b2b
- decisive lines: 4 lines marked "DECISIVE:", SHA-256 7c4c1056f8067b2b
- failing control: python3 relays/a2_step5c_frame_c_end_and_weight_audit/a2_step5c_frame_c_end_and_weight_audit_decisive.py --control
- second computation: recomputed independently from scratch (zero producer imports, expectations committed first) in
  relays/a2_step5c_frame_c_end_and_weight_audit/a2_step5c_frame_c_end_and_weight_audit_referee.py (SHA-256
  5b5d2bb75df3023e, 81.24s at 28 dps using classical RK4 with Richardson extrapolation, alternate j3/j1 Weierstrass wp,
  direct B1656 bil() 2D Clenshaw-Curtis horoball quadrature for both s = 'i' and out-of-sample s = 'k', 2D Ewald Mellin
  splitting for c_s, Euler pentagonal eta, Jacobi triple product, mp.svd_c, and deterministic Cayley unitary basis
  scrambling): VERDICT PASS, matching every decisive metric to 5-7 sig figs, verifying adversarial arc ray 70 deg
  (L_max corner 1.99175 vs L_ell smooth 3.96108), adversarial modulus tau_1 = -17/100 + (161/100) i (Jacobian separation
  5.66491 deg, iso-slope sep 0.035697, SL(2, Z) err 4.99e-28), Richardson infinitesimal Jacobian limit 2.73305 deg
  (confirming h = 1/100 slightly understates non-collinearity), log-scaled Jacobian sv ratio 0.021643, and unitary
  scrambling invariance to 2.52e-29
- already on main?: git grep across origin/main (fd007d55b) finds B1667 and B1927 (comparing only the two conventions
  L_max and L_2 and ruling out L_max by analyticity across |tau| = 1) and B1838/B1932 (comparing truncated vs Theorem-90
  vs exact horoball norms at fixed gamma = 1/2); no banked arc proves that analyticity leaves an entire continuous
  1-parameter covariant embedded family L_ell (ell in (0, 4)) with identical quadratic arc smoothness and SL(2, Z)
  invariance, computes pure-mpmath 2D exact horoball quadrature across ell = 2 -> 1 showing exp(-2 pi) truncation decay,
  or tests Roadmap Rule 5 mergeability of C05 and C06 via the 2 x 7 [dF/dL, dF/dgamma] Jacobian and exact first-order
  iso-slope pair (L, 1/2) vs (2 L, 1)
- what would make it fail: any deviation of A_cusp(i) from 4 sqrt(2) or A_cusp(omega) from 6 beyond 1e-6, end covariance
  residual > 1e-7, L_max arc corner ratio outside [1.97, 2.03] or L_ell smooth ratio outside [3.90, 4.06], Szego kernel
  residual > 1e-18, Theorem-90 failing to sharpen N_exact by > 100x over truncated at ell = 2, any SL(2, Z) invariance
  residual > 1e-20 across ell in {1/2, 1, 2, 3} or gamma in {0, 1/2, 1}, Jacobian separation <= 2 deg or iso-slope
  residual <= 0.005, any AST float literal, or --control failing to exit 1 with zero stderr
