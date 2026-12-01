# CLAIM CARD — Locked Roadmap Step 5B Frame C joint audit: irreducibility of C02, C03, C04, C07, and C08 under PGL(2, Z) and GL(2, F_5) symmetries via 25-digit countermodels (0 of 19)

- card id: new
- seat code: fam3-v1-high-03
- seat, branch, commit: fam3-v1-high-03, agy-002/verify, 9146d5ebc04caa7539f47c6d8be67b71550730e4
- kind: theorem
- touches: C02, C03, C04, C07, C08, P-531, P-555, P-705, P-721, P-847, P-887
- effect: irreducible — C02, C03, C04, C07, C08, P-531, P-555, P-705, P-721, P-847, and P-887 (roadmap exit-gate bearing:
  Locked Roadmap Step 5 (P-887), auditing the five non-scale, non-end Frame C scoreboard joints C02, C03, C04, C07, and
  C08 on live 25-digit branch-free mpmath Frame C with zero RNG and zero external files, establishing joints_removed = 0
  across all five joints via explicit symmetry-preserving countermodels: (T0) verifies exact (-a, -b) <-> (a, b) pair
  invariance (1.351e-24) and deterministic Cayley unitary basis-scrambling invariance (3.877e-26) across all 7 outputs;
  (T1, C02) independently verifies B1943's arithmetic lock Smith(A - I) = (1, 1) and Smith(A + I) = (1, 5) with unique
  up-to-sign fixed torsion order N = 5 across N = 2..60 for all distinct unimodular forms of LR (LR fixing {k(1,2)/5},
  RL fixing {k(1,3)/5}, trace-4 control LRR fixing orders {2, 3, 6}), and proves on live Frame C that all six levels
  N in {2, 3, 4, 5, 6, 7} yield finite, strictly SL(2, Z)-invariant (N^2 - 1)-point 7-vectors (max modular residual
  3.651e-25) with pairwise distinct values (sep_N5_N3 = 0.16686, sep_N5_N7 = 0.056902), proving C02 irreducible within
  Frame C (resting strictly on SE3); (T2, C03) proves the exact Serre-derivative chain R (wt -1/2) -> DR (wt 3/2) ->
  closed-form D^2 R = (-j2^10, -j4^10, i j3^10) / (96 eta^3) (wt 7/2, Serre residual 3.309e-20, non-vanishing Wronskian
  0.00990727, Jacobi null R . R = 0 forcing rank-2 collapse r1 = 0 for R, shared 3D representation rho_R to 1.099e-25),
  verifies non-covariant constant (1, 2, 3) breaks SL(2, Z) by 0.024716, and exhibits full-rank SL(2, Z)-invariant
  covariant countermodels D^2 R and continuous homogeneous weight-7/2 E_4 R + 3 D^2 R (modular residual 5.299e-25,
  separations 0.096202 and 0.53784 from DR), proving C03 irreducible; (T3, C04) proves exact quaternion identity
  eps Q_a^* eps^T = +Q_a (err 0.0), proves W_- is strictly invariant under PGL(2, Z) and GL(2, F_5) (residual 8.401e-26),
  and proves W_- and W_+ remain strictly separated both at generic tau_0 (0.06007) and on the mirror axis tau = (3/2) i
  (0.095633), proving C04 irreducible modulo PGL(2, Z) x GL(2, F_5); (T4, C07) proves the exact Schur dichotomy on the
  generation basis BLOCKS = [Q_j, Q_i, Q_k] — the lifted representation generates O_h of order 48 (pure SU(2) conjugation
  generating chiral O of order 24), both having exact Q-RREF commutant dimension 1 (forcing constant invariant metrics to
  H = c I_3, confirmed by constant diag(1, 2, 5) breaking SL(2, Z) by 0.051857) — while explicit modular-covariant
  non-minimal Kahler metrics H_cov(R) = I_3 + u_R u_R^H / ||u_R||^2 and H_cov(DR) satisfy exact covariance (5.17e-26) and
  preserve SL(2, Z) invariance of all 7 outputs (1.034e-25) while shifting Frame C by 0.093586 and 0.039558, proving C07
  irreducible under modular covariance alone; and (T5, C08) verifies pointwise arbitrary sector/line complex scalar
  rescaling invariance (2.585e-26) while exhibiting two zero-parameter SL(2, Z)-invariant countermodels — central F_5^*
  same-line partner k_2 = 2 and decoupled 12 x 12 pair averaging — both preserving SL(2, Z) invariance (6.462e-26) and all
  four singular-value ratios (< 1e-22) while shifting the 3x3 left-overlap matrix |U_1^H U_2| by 0.46466 and 0.39013,
  proving C08 irreducible)
- scope: frame: Frame C on the whole (modular surface F = SL(2, Z) \ H with 24-point order-5 average and covariant end
  L(-1/tau) = L(tau) + ln|tau|, B1928 and B1932); object: five scoreboard joints C02, C03, C04, C07, and C08 tested
  against exact PGL(2, Z) and GL(2, F_5) invariance via explicit countermodels; reach: class; hypotheses: pre-registered
  in relays/SCOPE_A2_STEP5B_FRAME_C_JOINTS_C02_C03_C04_C07_C08.md, pure standard library and 25-digit branch-free mpmath
  only (zero numpy, zero scipy, zero sympy, zero RNG, zero external files, zero AST float literals, read-only, strictly
  0 of 19)
- identifications: none
- definitions: At generic tau_0 = 23/100 + (137/100) i (L_0 = 5/2), T(tau_0) = tau_0 + 1 (L = L_0), S(tau_0) = -1/tau_0
  (L = L_0 + ln|tau_0|), mirror M(tau_0) = -conj(tau_0) (L = L_0), swap Sw(tau_0) = 1/conj(tau_0) (L = L_0 + ln|tau_0|),
  and mirror-axis tau_mir = (3/2) i (L = 5/2), Frame C forms 3x3 matrices Y_sec = [sum_{m,n} (C_a^T eps S_sec C_b)_{m,n}
  Mw_sec_{m,n}] on BLOCKS = [Q_j, Q_i, Q_k] for charges s1 = (1, -4) and s2 = (1, 2) with Theorem-90 channel weights
  sqrt(2 pi L + c_s - pi |a_0|^2 exp(-2 L)), outputting the level-N average of the 7-vector (sv1_2/sv1_3, sv1_1/sv1_3,
  sv2_2/sv2_3, sv2_1/sv2_3, |V_12|, |V_23|, |V_13|) where V = U_1^H U_2 is extracted by non-squaring 6x6 Jordan-Wielandt
  SVD; covariant triplet sections R = (-j2^2, -j4^2, i j3^2)/eta^3, DR = (-j2^2(j3^4+j4^4), j4^2(j2^4+j3^4),
  i j3^2(j2^4-j4^4))/(24 eta^3), D^2 R = (-j2^10, -j4^10, i j3^10)/(96 eta^3), and E_4 = (j2^8 + j3^8 + j4^8)/2;
  conjugate reading W_- uses (S_tilde, S) and W_+ uses (S, S_tilde) with S_tilde = eps S^* eps^T; generation metric H > 0
  acts by Y -> H^{-1/2} Y H^{-1/2} with covariant u = (c_j, c_i, c_k) aligned to BLOCKS; central partner k_2 = 2 pairs
  s1 at (a, b) with s2 at (2 a, 2 b) mod 1.
- imports: none
- premises on main: B1691, B1924, B1927, B1928, B1932, B1943, P-531, P-555, P-705, P-721, P-847, P-887
- decisive script: relays/a2_step5b_frame_c_joints_audit/a2_step5b_frame_c_joints_audit_decisive.py, SHA-256 5a9c23939647883f,
  depends on the standard library and mpmath, run as python3
  relays/a2_step5b_frame_c_joints_audit/a2_step5b_frame_c_joints_audit_decisive.py, output SHA-256 6bf5852f40f66edd
- decisive lines: 5 lines marked "DECISIVE:", SHA-256 6bf5852f40f66edd
- failing control: python3 relays/a2_step5b_frame_c_joints_audit/a2_step5b_frame_c_joints_audit_decisive.py --control
- second computation: recomputed independently from scratch (zero producer imports, expectations committed first) in
  relays/a2_step5b_frame_c_joints_audit/a2_step5b_frame_c_joints_audit_referee.py (SHA-256 525abcfc210b384f, 41.82s at 30
  dps using Jacobi triple product, Euler pentagonal eta, Cauchy circle integrals plus exact rational q-series
  differentiation, mp.svd_c, Denman-Beavers H^{-1/2}, Householder unitary scrambling, and full unimodular Euclidean Smith
  reduction across both tau_0 and adversarial tau_1 = -17/100 + (161/100) i): VERDICT PASS, matching all 10 published
  5-sig-fig decisive metrics to < 4.25e-6 (pure rounding; < 5e-7 against 6-sig-fig diagnostics), verifying all 480
  GL(2, F_5) bijections (9.861e-32), W_+ PGL(2, Z) invariance (2.021e-30), alpha = 1 beside alpha = 3, the 5th companion
  conjugate of LR, and confirming exact Q-commutant dim 1 for both chiral O (order 24) and O_h (order 48)
- already on main?: git grep across origin/main (fd007d55b) finds B1691 (covariant triplet menu on Frame A), B1928 and
  B1932 (Frame C at N = 5, DR, H = I, paired address), B1943 (Smith forms of LR), P-531/P-705 (Schur vs non-minimal
  Kahler on Frame A), P-555 (Frame A single-address test), and P-847 (W_- vs W_+); no banked arc proves irreducibility
  of all five Frame C joints C02, C03, C04, C07, and C08 simultaneously on live 25-digit Frame C-on-the-whole via
  SL(2, Z)-invariant countermodels including multi-level N = 2..7 averages, closed-form D^2 R = (-j2^10, -j4^10, i j3^10)
  /(96 eta^3) and E_4 R + alpha D^2 R families, explicit covariant non-minimal Kahler metrics H_cov(R) and H_cov(DR), and
  the zero-parameter central F_5^* same-line partner k_2 = 2 and decoupled 12 x 12 countermodels for C08
- what would make it fail: any 12-pair inversion or unitary scramble residual > 1e-22, any B1943 Smith-form or N <= 60
  torsion mismatch, any level N in {2..7} modular residual > 1e-20, any Serre-chain residual > 1e-19 or covariant-section
  modular residual > 1e-20, non-covariant constant failing to break SL(2, Z) by > 0.02, any W_-/W_+ PGL(2, Z) x GL(2, F_5)
  residual > 1e-20 or separation < 0.05, any Q-RREF commutant dimension != 1 or H_cov modular residual > 1e-20, any
  scalar-rescaling or k_2 = 2 / decoupled SV residual > 1e-22 or overlap shift < 0.30, any AST float literal, or --control
  failing to exit 1 with zero stderr
