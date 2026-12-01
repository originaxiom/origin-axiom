# CLAIM CARD — Locked Roadmap Step 5 scale-joint audit: refutation of the linear C01-measure-vs-B1945-depth conjecture, hyperbolic cusp-turnaround law, geometric-readout 1-for-1 joint conservation, PSD Gramian washout, and C09 scale orthogonality (0 of 19)

- card id: new
- seat code: fam3-v1-high-03
- seat, branch, commit: fam3-v1-high-03, agy-002/verify, 51e1b300a760cb723821201b9913c19e92376094
- kind: theorem
- touches: C01, C09, P-845, P-859, P-887
- effect: conditions — C01, C09, P-845, P-859, and P-887 (roadmap exit-gate bearing: Locked Roadmap Step 5 (P-887), scale
  joints C01, C09, and Frame C cusp depth B1945/P-859 under B1992; proves directly on live 25-digit branch-free mpmath
  Frame C 24-point averages with zero RNG and zero external files that the named Step 5 conjecture — that the measure C01
  on Frame C-on-the-whole plays the cusp depth B1945's part — is FALSE under Frame C's linear readout (B1928/B1932) and
  conserves the exact joint count (0 joints removed) under every rescue: (S1) verifies exact (-a,-b) <-> (a,b) 12-pair
  symmetry (< 1e-20), live 24-point B1945 cusp exponents up-S = (0.099993, 0.50001) = (1/10, 1/2) and down-S =
  (0.19998, 0.54999) = (1/5, 11/20) on y = 12..16, strict compact-interior positivity on K = {y <= 2}, and exact C09
  rescaling invariance Y -> (7/3) Y (< 1e-20), showing C09 (tree-level matching scale / no running) is strictly orthogonal
  to both B1945 depth and C01 measure; (S2a) exhaustively enumerates all 106 primitive length-10 Lyndon geodesics (1,022
  words, zero RNG), proving uniform C01 (p = 1/2) sits in the compact interior with mean height <y> = 1.5371 and 83.175%
  of arc-length below y = 2 (up-S linear ratio r1/r2 = 0.12431), and biasing p = 1/2 -> 1/8 raises <y> to 2.4228 while
  leaving linear r1/r2 frozen at 0.1279; (S2b) proves the exact hyperbolic cusp-turnaround law on periodic geodesics
  w_n = L R^n (n = 1..256), where Delta_s(y <= 2) -> 2 ln 2 = 1.3863 (1.3665 at n = 256) so linear averages of BOTH r2
  and r1 decay only as 1 / ln n and freeze linear r1/r2 at 0.1333 even when <y> = 36.31 (where point B1945 gives r1/r2
  smaller by 36.28 orders of magnitude!), whereas the geometric (log) readout differential slope between n = 64 and 256
  recovers B1945's exact k1/k2 = 4.9613 (~ 5) on up-S and 2.7438 (~ 11/4) on down-S; (S2c) proves on the hyperbolic area
  family dmu_alpha = Z(alpha)^{-1} y^{-alpha} dx dy on F (alpha > 1) via smooth sin(theta) bottom-arc quadrature that
  canonical Liouville (alpha = 2, Z = pi/3 to < 1e-15, 52.254% mass below y = 2) has <y> = +infinity (forcing geometric
  average exp<ln r_i> = 0 identically), that cusp-tilting alpha -> 1^+ scales BOTH linear averages identically as
  (alpha - 1)^1 (ratio 1.001/1.01 = 0.1003 for both r2 and r1) locking linear r1/r2 at 0.13071, and that the finite-mean
  limit alpha -> 2^+ (alpha = 2.01, <y> = 96.446) recovers exact B1945 differential log-slopes 4.9961 (up-S) and 2.7492
  (down-S) by trading 1 continuous depth joint y for 1 continuous measure joint alpha (0 joints removed); and (S3) proves
  that evacuating the compact core via horocycle cutoff dmu_Y = Y 1_{y >= Y} y^{-2} dx dy restores B1945 slopes
  (0.09813, 0.49952) and (0.19890, 0.54955) in the linear average strictly by re-importing depth Y inside the measure
  (0 joints removed), while scale-invariant unit-trace PSD Gramian averaging <G_hat>_mu freezes r2 at O(1) ~ 0.845 and
  limits r1 decay to sqrt(m_K) (0.01453 at alpha = 1.001, 0.1831 on L R^256), establishing 0 scale joints removed across
  B1945/B1992, C01, and C09)
- scope: frame: Frame C at one point (depth y, B1945 under B1992 algebraic type constraint) and Frame C on the whole
  (modular surface F = SL(2, Z) \ H with C01 Lyndon geodesics, L R^n periodic excursions, y^{-alpha} area measures,
  horocycle cutoffs y >= Y, and unit-trace PSD Gramians); object: scale-joint audit testing whether C01 plays B1945
  depth's part under linear, geometric (log), and PSD Gramian readouts, plus C09 rescaling orthogonality; reach: class;
  hypotheses: pre-registered in relays/SCOPE_A2_STEP5_SCALE_JOINT_C01_DEPTH_AUDIT.md, pure standard library and 25-digit
  branch-free mpmath only (zero numpy, zero scipy, zero sympy, zero RNG, zero external files, zero AST float literals,
  read-only, strictly 0 of 19)
- identifications: none
- definitions: Frame C 3x3 Yukawa matrices Y_sec(tau; a, b) at 24 order-5 points (a, b) in (Z/5Z)^2 \ {(0, 0)} (using
  verified (-a, -b) <-> (a, b) 12-pair symmetry) with charges up = (1, -4), down = (1, 2), Halphen-Serre triplet
  (c0, c1, c2) / (24 eta^3), exact channel weight arg = 2 pi L_2 + c_s - pi |a_0|^2 exp(-2 L_2) at L_2 = 11/5, and
  non-squaring 6x6 Jordan-Wielandt SVD giving 24-point averages r_2(y), r_1(y) and unit-trace PSD Gramian
  G_hat(y) = (1/24) sum (Y^H Y / ||Y||_F^2); closed geodesics of SL(2, Z) words w in {L = [[1,1],[0,1]], R = [[1,0],[1,1]]}
  with gamma = W^T, hyperbolic length ell(w) = 2 arccosh(tr(W)/2), reduced to F = {|Re tau| <= 1/2, |tau| >= 1}; length-10
  C01 Bernoulli weights p^{#L} (1-p)^{#R} ell(w) across all 106 primitive Lyndon classes (1,022 words); periodic excursion
  geodesics w_n = L R^n; area family dmu_alpha = Z(alpha)^{-1} y^{-alpha} dx dy on F with smooth bottom-arc substitution
  y = sin(theta) on [pi/3, pi/2]; horocycle cutoff dmu_Y = Y 1_{y >= Y} y^{-2} dx dy with 1/Y-stripped slope
  -d ln(Y <r_i>_Y) / (2 pi dY).
- imports: none
- premises on main: B1924, B1928, B1932, B1945, B1992, P-845, P-859, P-887
- decisive script: relays/a2_step5_scale_joint_audit/a2_step5_scale_joint_audit_decisive.py, SHA-256 572b6b532f3b2a40,
  depends on the standard library and mpmath, run as python3
  relays/a2_step5_scale_joint_audit/a2_step5_scale_joint_audit_decisive.py, output SHA-256 476ddccc575bac86
- decisive lines: 5 lines marked "DECISIVE:", SHA-256 476ddccc575bac86
- failing control: python3 relays/a2_step5_scale_joint_audit/a2_step5_scale_joint_audit_decisive.py --control
- second computation: none
- already on main?: git grep across origin/main (aee35ccb3) finds B1924/B1928/B1932 (computing linear C01 vs Liouville
  at fixed p = 1/2 and alpha = 2), B1945 (pointwise cusp exponents), B1992 (algebraic type constraint), and
  docs/THE_ROADMAP_2026-12-01.md Step 5 explicitly listing "the measure C01, which plays the depth's part there" as an
  open conjecture; no banked arc tests the linear-readout obstruction across biased Lyndon C01, L R^n cusp turnarounds,
  and y^{-alpha} area tilts, proves the exact 2 ln 2 turnaround law and Liouville log-average collapse to 0, proves
  1-for-1 joint conservation under log-averaging and horocycle cutoffs, or audits live unit-trace PSD Gramians and C09
- what would make it fail: any deviation from live Frame C B1945 slopes (1/10, 1/2) and (1/5, 11/20) beyond 5e-4, any
  12-pair symmetry or C09 rescaling residual > 1e-20, any failure of L R^256 Delta_s(y <= 2) -> 2 ln 2 or linear r1/r2
  freezing > 0.1 (gap > 35 decades from point B1945), any failure of alpha -> 1^+ uniform (alpha - 1)^1 scaling or
  alpha = 2 Liouville log divergence, any failure of differential log-slopes to match (5, 11/4) or horocycle-cutoff
  slopes to match (1/10, 1/2, 1/5, 11/20), any failure of PSD Gramian r2 > 0.8 and sqrt(m_K) r1 scaling, any AST float
  literal, or the --control interior-zeroing planted fault failing to exit 1
