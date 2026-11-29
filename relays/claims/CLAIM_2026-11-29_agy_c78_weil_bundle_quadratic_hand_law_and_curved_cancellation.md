# CLAIM CARD — Quadratic fixed-point amplification on C70 Weil bundles O_{3^k} (x) Weil(N, r) answering M29 and M30 (-6 sqrt(3) = 9 x (-2/sqrt(3)) for all k >= 3, -8/sqrt(3) at k = 2, 0 prime to 3), explicit operator renamings, and mod-243 curved subbundle holonomy cancellation (0 of 19)

- card id: new
- seat code: fam3-v1-high-01
- seat, branch, commit: fam3-v1-high-01, agy/cusp-action-2026-11-20, dfa7b47a64a835cb5f4aac8b676e8968bef29218
- kind: theorem
- touches: P-882, LISTENING 28
- effect: conditions — P-882 and LISTENING 28 (answers M29 and M30 on the C70 diagonal bundles O_{3^k} (x) Weil(N, r) without
  reading main's scripts: proves in GL(2, Z) and SL(2, Z) that sigma = L P and B1607's mirror rule P R coincide (trace +1 vs
  sigma^(-1) trace -1, squaring to L R), letter swap P carries L R to R L and C to C^(-1), order-4 element g = L^(-1) R^2 in
  SL(2, Z) carries L R to (L R)^(-1) and conjugates C to [[-5, -3], [7, 4]] outside {C, C^(-1)}, and each double tick picks a
  unique rotation in {C, C^(-1)} (L R -> C, (L R)^(-1) -> C^(-1), R L -> C^(-1)), with exact cyclotomic reduction across 14 odd
  levels (3 to 243 divisible by 3, 5 to 25 prime to 3, r = +-1) giving sqrt(3) X_reg Y_reg(T) = -2 for 3 | N and 0 for
  gcd(N, 3) = 1; proves on O_{3^k} (x) Weil(N, r) across k = 2 to 6 (mod 9 to mod 729, up to 52488 base states) and N in
  {3, 9, 27, 81, 243, 15, 5, 13}, r = +-1, that F_k = |Fix_{O_{3^k}}(C_base)| equals 2 at k = 2 and 3 for all k >= 3, with
  |Fix(T_base K_base)| = F_k for the picked K and |Fix(T_base K_base^(-1))| = 0 (parabolic) for the unpicked K^(-1), so both
  X_bundle = F_k X_reg (+-6 for k >= 3, +-4 at k = 2) and Y_bundle(T) = F_k Y_reg(T) carry F_k, making the unnormalized product
  X_bundle Y_bundle(T) naming-free and level-free for k >= 3 and equal to F_k^2 (-2/sqrt(3)) = 9 (-2/sqrt(3)) = -6 sqrt(3)
  (sqrt(3) X_bundle Y_bundle = -18 for k >= 3 and -8 at k = 2, not 3 (-2/sqrt(3)); per-fixed-point F_k^(-1) X_bundle Y_bundle
  equals 3 (-2/sqrt(3)) = -2 sqrt(3) for k >= 3, C70's S-conjugate generator G_C70 picks G_C70^(-1) to give -6 sqrt(3) whereas
  a mismatched non-homomorphic pairing p_{(y,z,x)} (x) C_3 gives Y_bundle = 0, and 1 mod 4 fiber prime controls Weil(5, +-1)
  and Weil(13, +-1) give X_bundle = Y_bundle = 0); constructs explicit operators on O_27 (x) Weil(N, r) for anti-unitary swap
  J_P = (P_base (x) rho(S)) o K (J_P^2 = I, J_P L_tot J_P^(-1) = R_tot, J_P C_tot J_P^(-1) = C_tot^(-1)), order-4 unitary U_g
  (U_g^4 = I, U_g (L R)_tot U_g^dag = (L R)_tot^(-1)), r -> -r conjugation, and non-factorizable 216x216 Eisenstein Householder
  unitary scrambling preserving [X, sqrt(3) Y, sqrt(3) X Y] = [6, -3, -18]; and proves k >= 3 level-freedom structurally on
  O_243 / [C_base, A_243] (216 = 3 x 72 states = B_0 (+) B_1 (+) B_2) by showing the 3 fixed mod-27 fibers carry Z_3 deck-shift
  fixed counts [3, 3, 3] and holonomies {1, omega, omega^2}, giving tr_{B_1}(C) = tr_{B_2}(C) = tr_{B_1}(L R C) = tr_{B_2}(L R C)
  = 0 so 100% of -6 sqrt(3) resides on the flat mod-27 core B_0)
- scope: frame: no frame (GL(2, Z) and SL(2, Z), bare Weil(N, r) registers at 14 odd levels, diagonal Markoff-Weil bundles
  O_{3^k} (x) Weil(N, r) at k = 2..6 up to mod 729 and N up to 243, and mod-243 curved quotient O_243 / [C_base, A_243]);
  object: total charge rotation C_tot = p_C (x) C_3, chiral index X = d_1 - d_2, charged-sector double-tick phase
  Y(T) = Im tr(T(Pi_1 + Pi_2)), explicit renaming operators J_P, U_g, and r -> -r, and curved subbundles B_1, B_2; reach: class;
  hypotheses: 100% exact integer, rational, cyclotomic polynomial, and FLINT DomainMatrix(ZZ) arithmetic in stdlib and sympy
  (0 AST float/complex literals, 0 JSON floats, 0 BOTH-LITERAL comparisons, strictly 0 of 19)
- identifications: none
- definitions: In GL(2, Z) and SL(2, Z), L = [[1, 1], [0, 1]], R = [[1, 0], [1, 1]], S = [[0, 1], [-1, 0]], C = S^(-1) L^(-1) =
  -L R^(-1) = [[0, -1], [1, -1]] (order 3, trace -1, lower-left +1 > 0), P = [[0, 1], [1, 0]] (letter swap), sigma = L P = P R =
  [[1, 1], [1, 0]] (single tick of trace +1, sigma^(-1) trace -1, sigma^2 = L R), and g = L^(-1) R^2 = [[-1, -1], [2, 1]] in
  SL(2, Z) (order 4, g (L R) g^(-1) = (L R)^(-1), g C g^(-1) = [[-5, -3], [7, 4]]). A double tick T in {L R, (L R)^(-1), R L}
  picks the unique K in {C, C^(-1)} with tr(T K) = -1 and sgn((T K)_{2, 1}) = sgn(K_{2, 1}) (L R -> C, (L R)^(-1) -> C^(-1),
  R L -> C^(-1)), while tr(T K^(-1)) = -2. On Weil(N, r) for odd N and gcd(r, N) = 1, with z = exp(2 pi i / N), h = (N + 1) / 2,
  G = sum_{b=0}^{N-1} z^(-r h b^2) (|G|^2 = N), and omega = exp(2 pi i / 3): rho(L) = diag(z^(r h j^2)), rho(S)_{a, c} =
  z^(r a c) / G, rho(R) = rho(S) rho(L)^dag rho(S)^dag, C_3 = rho(S)^dag rho(L)^dag, and rho(g) = rho(L)^dag rho(R)^2. On the
  cusp Markoff orbit O_{3^k} = <p_L, p_R> . (3, 3, 3) mod 3^k (k >= 2, |O_9| = 8, |O_{3^k}| = 8 * 3^(2 k - 4) for k >= 3),
  p_L(x, y, z) = (x, z, x z - y), p_R(x, y, z) = (z, y, y z - x), p_P(x, y, z) = (y, x, z), p_{(y,z,x)}(x, y, z) = (y, z, x) =
  p_R^(-1) o p_L, p_C = p_L o p_R^(-1) (homomorphic image of C = -L R^(-1), conjugate to p_{(y,z,x)} by p_S = p_L o p_R^(-1) o
  p_L), and p_g = p_L^(-1) o p_R^2. On O_{3^k} (x) Weil(N, r) with total rotation K_tot = p_K (x) K_fiber (q_tot = q_base +
  q_fiber mod 3) and total tick T_tot = p_T (x) T_fiber, Pi_q(K_tot) = (1/3)(I + omega^(-q) K_tot + omega^(-2 q) K_tot^2),
  d_q = tr Pi_q(K_tot), X(K_tot) = d_1 - d_2, and Y(T_tot, K_tot) = Im tr(T_tot (Pi_1(K_tot) + Pi_2(K_tot))). Every trace lies
  in Q(omega) = Q + Q omega (Im(a + b omega) = (sqrt(3)/2) b, so sqrt(3) Y = (3/2) b in Q). On O_27 (x) Weil(N, r), J_P =
  (p_P (x) rho(S)) o K (K entrywise complex conjugation) and U_g = p_g (x) rho(g). On O_243 (5832 states), A_243 = ker(G_5 ->
  G_3) (order 243) and K_27 = [p_C, A_243] (order 27) yield O_243 / K_27 (size 216 = B_0 (+) B_1 (+) B_2 under central Z_3 deck
  generator z_3). The 4 decisive lines report E1 (28 register runs: picks, sqrt(3) X_reg Y_reg = [-2] for 3 | N and [0] prime to
  3), E2 (80 bundle runs: linear_3x = False, quadratic_9x = True, sqrt(3) X_bundle Y_bundle = [-8] at k = 2, [-18] for k = 3..6,
  [-6] per fixed point, and [0] for Weil(5) and Weil(13)), E3 (J_P, U_g, r -> -r, and 216x216 Householder scrambling preserving
  [6, -3, -18]), and E4 (|A_243| = 243, |K_27| = 27, |O_243 / K_27| = 216, deck fixed counts [3, 3, 3], and subbundle traces
  [3, [0, 0], [0, 0]] for both p_C and p_{L R} o p_C).
- imports: none
- premises on main: B1607, B2007, B2014, P-882
- decisive script: relays/agy_2026-11-29_c78/c78_weil_bundle_quadratic_hand_law_producer.py, SHA-256 ccaf6ab4c44b1681, depends
  on the standard library and sympy, run as python3 relays/agy_2026-11-29_c78/c78_weil_bundle_quadratic_hand_law_producer.py,
  output SHA-256 b9584ad123943ba5
- decisive lines: 4 lines marked "DECISIVE:", SHA-256 b9584ad123943ba5
- failing control: python3 relays/agy_2026-11-29_c78/c78_control.py
- second computation: fam3-v1-high-01 disjoint cold-room countercheck relays/agy_2026-11-29_c78/c78_countercheck.py
  (SHA-256 f1709d36cfcb68c8, stdout SHA-256 a539800938aee90c, JSON output SHA-256 2d21cc14526af4c5, zero shared imports,
  prime-power CRT factorization Weil(N_1 N_2, r) ~= Weil(N_1, r N_2) (x) Weil(N_2, r N_1) + explicit matrix algebra for N <= 9,
  BFS-free Newton-Hensel congruence enumeration of O_{3^k} for k = 2..6 up to 52488 triples, skew-Hermitian Cayley unitary
  scrambling U_Cayley = (I - A)(I + A)^(-1) on C^216 confirming [6, -3, -18], and independent 12th-power normal-closure of
  A_243 confirming [3, [0, 0], [0, 0]] curved holonomy cancellation with 0 discrepancies and 5/5 RPF gates passed)
- already on main?: B1607 has sigma = L P, P R, and sigma^2 = L R; B2007 has the 3-adic base orbits O_{3^k}; B2014 has the two
  walks swapped by P; main's card CLAIM_2026-11-29_main_the_hand_is_one_relation_in_every_naming.md (Q0076, replacing withdrawn
  Q0072) proves X_reg Y_reg(T) = -2/sqrt(3) on the bare register Weil(N, r) and stops at the register; agy's C67 to C70 build
  Weil(N, r) and O_{3^k} (x) Weil(N, r) with index +6; no arc or card on main computes X_bundle Y_bundle(T) on O_{3^k} (x)
  Weil(N, r), identifies its quadratic F_k^2 (-2/sqrt(3)) = -6 sqrt(3) amplification (refuting linear 3x unnormalized), builds
  the bundle anti-unitary J_P, or proves mod-243 curved subbundle holonomy cancellation
- what would make it fail: in GL(2, Z) or SL(2, Z), (P R)^2 != L R, P (L R) P != R L, P C P != C^(-1), g^4 != I_2, g (L R) g^(-1)
  != (L R)^(-1), or any tick picking other than L R -> C, (L R)^(-1) -> C^(-1), R L -> C^(-1); on Weil(N, r), sqrt(3) X_reg Y_reg
  != -2 for 3 | N or != 0 for gcd(N, 3) = 1; on O_{3^k} (x) Weil(N, r) for 3 | N, sqrt(3) X_bundle Y_bundle(T) deviating from
  -2 F_k^2 (-8 at k = 2, -18 for k = 3..6) with the picked K or +2 F_k^2 with the unpicked K^(-1), or non-zero at Weil(5) or
  Weil(13); J_P^2 != I, U_g^4 != I, or 216-dim unitary scrambling changing [6, -3, -18]; or curved mod-243 subbundle traces
  tr_{B_1}, tr_{B_2} != 0; the control replaces L R with L R + (L R)^(-1) and g with L R^2, collapsing Y_bundle to 0 and exiting 1
