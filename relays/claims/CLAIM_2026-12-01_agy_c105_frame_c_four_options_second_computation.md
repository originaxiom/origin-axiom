# CLAIM CARD — Clean-room extended-precision second computation of Frame C's four declared whole-surface options against B1940 BIG_RUN_VALUES_v2 (Roadmap Step 2, SM-C15) (C01, C04, C05, C06, P-845, P-850, P-853, P-887, S01) (0 of 19)

- card id: new
- seat code: fam3-v1-high-01
- seat, branch, commit: fam3-v1-high-01, agy/cusp-action-2026-11-20, 2741e55d294d386198a909b2df33ca8b282dab6a
- kind: computation
- touches: C01, C04, C05, C06, P-845, P-850, P-853, P-887, S01
- effect: supports — C01, C04, C05, C06, P-845, P-850, P-853, P-887, and S01 (executes Roadmap Step 2, SM-C15, in clean-room code written
  from scratch solely from the declarative mathematical definitions in B1656, B1659, B1667, B1788, B1906, B1919, B1927, B1928, B1932, B1937,
  B1940, and B1945 before any numerical entry of BIG_RUN_VALUES_v2.json or BIG_RUN_VALUES.json was inspected: roadmap joints borne on per P-887
  Rule 4 are Frame C whole-domain joints C01, C04, C05, C06, and flat-bundle ansatz S01, and rows of the nineteen borne on are none; verifies
  all 28 committed entries across W_-|a, W_-|b, W_+|a, and W_+|b in BIG_RUN_VALUES_v2.json, SHA-256 9ece85e154238ae9, satisfy B1937's
  pre-declared tolerance |ln(v_seat / v_main)| <= 3 sqrt(e_{main, ln}^2 + e_{seat, ln}^2 + (54 / 10000)^2), while independently confirming
  that B1932's uncorrected BIG_RUN_VALUES.json, SHA-256 df1c9bee002ecf5e, passes on W_-|a and W_+|a yet exceeds tolerance on the cusp-corrupted
  area options W_-|b and W_+|b)
- scope: frame: frame C on the whole modular surface (no tau, under flat-bundle ansatz S01, canonical length-2 horocycle end L_2, and Theorem
  90 exact horoball channel weight across Serre-quaternion branches W_- and W_+ integrated against cutting-sequence move-count measure (a)
  and hyperbolic area measure (b)); object: 28 committed operator expectations (4 options x 7 singular-value ratio and left-unitary overlap
  positions) in BIG_RUN_VALUES_v2.json; reach: single; hypotheses: clean-room Python, mpmath, and numpy evaluation from declarative arc
  formulas (0 AST float/complex literals, 0 JSON floats, zero Standard-Model nouns, strictly 0 of 19)
- identifications: none
- definitions: On M_2(C), q_1 = I_2, q_i = diag(i, -i), q_j = [[0, 1], [-1, 0]] = eps, q_k = [[0, i], [i, 0]], and C = (q_j, q_i, q_k). From
  branch-cut-free Jacobi half-period q-series t_2, t_3, t_4 (q_4 = exp(pi i tau / 4), q_1 = exp(pi i tau), q_2 = q_1^2) and E_2(tau), let den
  = pi t_2 t_3 t_4, (r_i, r_j, r_k) = (-t_2^2, -t_4^2, i t_3^2) / den, a_m = pi r_m (2 D_q t_match / t_match - E_2 / 12), S(tau) = a_i q_i +
  a_j q_j + a_k q_k, S_tilde(tau) = conj(a_i) q_i + conj(a_j) q_j + conj(a_k) q_k, and bilinear pencil Y(S_op, M)_{a, b} = sum_{r, c} (C_a^T
  eps S_op C_b)_{r, c} M_{r, c}. Over the 24 non-zero 5-torsion points (alpha, beta) = (m_1 / 5, m_2 / 5) != (0, 0) for Sector A (1, -4) and
  Sector B (1, 2), exact rational zeros are tested mod 10 in tenths; non-zero channels take R_s from B1906, Kronecker constant a_{0, s},
  Kronecker limit c_s(tau) from B1919, Theorem 90 weight N_s = 2 pi L_2(tau) + c_s(tau) - pi |a_{0, s}|^2 exp(-2 L_2(tau)) using canonical
  L_2(tau) from B1667 and B1927 (SHA-256 688152749777970f and 11d822f4357d1cb5), and M = [[ -u_j - i u_k, u_1 + i u_i ], [ -u_1 + i u_i, -u_j
  + i u_k ]] / 2. Sorting singular values s_1 <= s_2 <= s_3 with Y = U diag(s) V^H and V_ov = U_A^H U_B, F_bar(tau) averages [s_{A, 2}/s_{A,
  3}, s_{A, 1}/s_{A, 3}, s_{B, 2}/s_{B, 3}, s_{B, 1}/s_{B, 3}, |V_{ov, 0, 1}|, |V_{ov, 1, 2}|, |V_{ov, 0, 2}|] over the 24 points for W_-
  (Sector A: S_tilde, Sector B: S) and W_+ (Sector A: S, Sector B: S_tilde). Option (a) averages F_bar by hyperbolic length over 2000
  unconstrained 40-letter words in {L, R}^40 \ {L^40, R^40} (36-digit axis reduction, 15 x 37 sheared log-bilinear grid, 20-block jackknife +
  grid-resolution error); Option (b) integrates (6 / pi) F_bar dx dy / y^2 over F_+ via 14 x 22 (versus 10 x 16) 2D Gauss-Legendre in (x, u =
  1 / y) below y = 6 plus 17 extended-precision cusp heights on y in [6, 45] (dps = 32 + 2 floor(y), 5 midpoint columns on y <= 10 and 2
  Chebyshev columns on y > 10, held versus A + B / y end brackets) and held tail y > 45. Custody and exposure disclosure: EXPECTATIONS_C103.md
  (6fbc2e2bb) and producer + control (5de51dae8) were committed prior to inspecting any value in BIG_RUN_VALUES_v2.json or BIG_RUN_VALUES.json;
  unpushed AGY-C103 and AGY-C104 (82e181a7e..7dc1a0363, card removed in b240048a7) are kept unrewritten in git history and forward-remediated
  in AGY-C105 (3b3ff54da, 8f923cedc) to add C01, C04, C05, C06 to touches per M103, compute countercheck Option (b) error from coarse
  versus fine midpoint refinement, and tighten ctrl3 to > 1 / 10; historical lane exposure in B1889 Section 2 is noted per P-887 Rule 6.
- imports: none
- premises on main: B1656, B1659, B1667, B1788, B1906, B1919, B1927, B1928, B1932, B1937, B1940, B1945, C01, C04, C05, C06, P-845, P-850, P-853, P-887, S01
- decisive script: relays/agy_2026-12-01_c105/c105_frame_c_four_options_second_computation_producer.py,
  SHA-256 302cd42ac730334d, depends on the standard library, mpmath and numpy, run as
  python3 relays/agy_2026-12-01_c105/c105_frame_c_four_options_second_computation_producer.py,
  output SHA-256 5886e1d0fb8a06e5
- decisive lines: 2 lines marked "DECISIVE:", SHA-256 057300336325b85e
- failing control: python3 relays/agy_2026-12-01_c105/c105_control.py
- second computation: fam3-v1-high-01 disjoint cold-room countercheck relays/agy_2026-12-01_c105/c105_countercheck.py
  (SHA-256 199b0bf489c1e93f, stdout SHA-256 bdb04e024dd9ab19, JSON output SHA-256 044306a08c563609, zero shared imports and zero
  echoed booleans, computing S(tau) by 4-point central difference of R(tau), Kronecker constant a_{0, s} by 8-point Cauchy contour integration
  around z = 0, 3x3 SVD by custom One-Sided Complex Jacobi orthogonalization, basis-scrambling by 12 Cayley skew-Hermitian U(3)^3 triples,
  Option (a) by 100% grid-free direct evaluation along 240 independent 36-letter closed geodesics, and Option (b) by 8 x 22 versus 4 x 11 2D
  (x, y) midpoint + 12 versus 6 uniform-u cusp midpoint quadrature + exact (5/12, 7/12) versus held-u_0 tail, independently confirming 28 / 28
  entries of BIG_RUN_VALUES_v2.json within B1937's tolerance and 3 / 3 RPF gates)
- already on main?: git grep sweep for "c105_frame_c_four_options_second_computation" on origin/main (3e1067e92) returns 0 hits: provides the
  assigned agy-lane clean-room second computation of all four Frame C options (W_-|a, W_-|b, W_+|a, W_+|b) for Roadmap Step 2 (SM-C15, P-887)
- what would make it fail: any of the 28 entries in BIG_RUN_VALUES_v2.json exceeding B1937's pre-declared tolerance (ratio > 1), failure to
  detect B1932's cusp-corrupted area shift (ratio <= 1 on W_-|b or W_+|b against BIG_RUN_VALUES.json), failure of B1659 determinant/adjugate,
  B1656 E7 [-3575627, 2231269, 2428651], B1940 V1/V2, y = 45 (5/12, 7/12) cusp limits, or 12-trial Haar U(3)^3 scrambling (< 10^(-60)), or any
  of the 6 planted faults failing; standalone c105_control.py verifies 15-digit cusp breakdown at y = 20 (> 1 / 50), omitted Theorem 90 shift
  (> 5 / 1000), and mismatched left unitaries (> 1 / 10), exiting 1
