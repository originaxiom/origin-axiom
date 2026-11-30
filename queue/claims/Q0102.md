# CLAIM CARD — Universal group-ring halving identity and finite-adelic {2, 3, 5} prime-role trichotomy (B1953/B2004/B2006/B2011), directed walk-holonomy skew-commutator -3^12 cubic trace law and j-multiplet anomaly cancellation (B2001/B2008/B2010/B2014), and Sturm-certified algebraic-vs-analytic hierarchy ceiling theorem (B1992) (0 of 19)

- card id: new
- seat code: fam3-v1-high-01
- seat, branch, commit: fam3-v1-high-01, agy/cusp-action-2026-11-20, 48b23339a201801bc573e712fb93b36ed8ae7b55
- kind: theorem
- touches: P-630, P-882
- effect: conditions — P-630 and P-882 (proves in the non-commutative group ring Z[<C, sigma>] with C^3 = 1, sigma^2 = 1, R = sigma C,
  L = sigma C^2, and X = C sigma C that W_6 = 9 Pi_0 sigma Pi_0 - sum_{r=0}^2 C^r sigma C^(-r) (giving Pi_0 W_norm Pi_0 =
  +3 Pi_0 sigma Pi_0 and Pi_q W_norm Pi_q = -3 Pi_q sigma Pi_q for q in {1, 2}) and Pi_0 W_+^(C) Pi_0 = 3 Pi_0 sigma Pi_0 =
  Pi_0 W_-^(C) Pi_0 universally, and establishes the three prime roles across p in {2, 3, 5} (order-30 held): at p = 2, cusp orbits
  O_2, O_4, O_8, O_16 have sizes [4, 4, 16, 64] with |Fix(C)| = 1 and transitive tetrahedral group A_4 of order 12 on O_2 and O_4; at
  p = 5, O_5 has 40 points ([14, 13, 13]) where simple A_5 gives gcd(p_0, p_1) = 1 so all 13 of 13 charged roots escape halving, while
  on Weil(5, 1) over Q(z_5) / <Phi_5> central S_5^2 = P_inv (tr = +1, C_5^3 = I_5) splits 5 = 3_[1,1,1] (+) 2_[0,1,1] (B1953) so
  tensoring with active 72-dim curved block B_{0, 1}^act ([26, 23, 23]) equalizes B_{0, 1}^act (x) 3 to [72, 72, 72] and flips
  B_{0, 1}^act (x) 2 to [46, 49, 49]; proves on B_{0, 1}^act over G_5-normal Q_216 = O_243 / K_27 for the directed walk-holonomy pair
  Y_1 = W_+^(C) + K_cusp^(C), Y_2 = W_-^(C) + K_cusp^(C) with Hermitian grammians H_a = Y_a Y_a^dag and Hermitian skew-commutator
  K_skew = (2 omega + 1)[H_1, H_2] that H_1|_q, H_2|_q have full ranks [26, 23, 23] (det != 0), P_{H_1, 0} = P_{H_2, 0} and
  K_skew|_0 = 0 (rk = 0) in q = 0 whereas P_{H_1, q} != P_{H_2, q} in q in {1, 2} with rk(K_skew|_q) = [0, 21, 22], reflected
  irreducible degree-6 cores Q_K(+-x)^3 (coeffs [1, 0, -6318, 34263, 3700404, -30114990, -167935356]), and asymmetric degree-5
  quotients R_{K, 1}(x) = x^2 (x - 81)(x^2 + 81 x - 2187) ([1, 0, -8748, 177147, 0, 0]) vs R_{K, 2}(x) = x (x^2 - 1458)^2 ([1, 0,
  -2916, 0, 2125764, 0]) whose Newton cubic root sum equals 81^3 + ((-81)^3 - 3(-81)(-2187)) = -531441 = -3^12; proves across all 9
  (m, c_2) 72-dim summands over Q_216 that flat stabilizer m = 0 has K_skew = 0 ([0, 0, 0]), curved [24, 24, 24] blocks have sector
  cubic traces [[0, -839808, 839808], [0, 104976, -104976]] with net cubic trace 0, active [26, 23, 23] blocks have tr(K_skew|_q^2) =
  [0, 55404, 43740] (m = 1) / [0, 43740, 55404] (m = 2) and tr(K_skew|_q^3) = [0, -839808, 308367] (m = 1) / [0, -308367, 839808]
  (m = 2) giving total 72-dim and 216-dim cubic trace [-531441, +531441] = [-3^12, +3^12], while across j in {0, 1, 2} at m = 1 the
  active net cubic traces are [-531441, -531441, +1062882] = [-3^12, -3^12, +2 * 3^12] summing to 0, with all distinct singular values,
  condition numbers, and traces invariant to < 10^(-60) across 1 Householder and 5 seeded Haar pairwise-distinct scramblings
  Y_a|_q -> U_{L, q} Y_a|_q U_{R, a, q}^dag in U(d_q)^3; and certifies via exact rational Sturm intervals (scale 10^6) that every
  condition number kappa(Y_a|_q) across q in {0, 1, 2} ([11299499, 11299500], [4612826, 4612827], [5031022, 5031023], [3535262, 3535263])
  lies below 12 and kappa(J_Theta(omega)) in [2423250, 2423251] / 10^6 lies below 3, whereas analytic cusp modular-nome inverse powers
  |q_mod(omega)|^(-n) = exp(n pi sqrt(3)) span [230, 231], [53252, 53253], and [12288743, 12288744] for n = 1, 2, 3)
- scope: frame: no frame (non-commutative group ring Z[<C, sigma>], finite Markoff cusp orbits at p = 2, 3, 5, cyclotomic Weil(5, 1),
  curved quotient Q_216 = O_243 / K_27, and equianharmonic cusp torus tau = omega); object: universal halving identity, {2, 3, 5}
  prime-role trichotomy, directed walk-holonomy operators Y_1, Y_2, Hermitian skew-commutator K_skew = (2 omega + 1)[H_1, H_2], and
  condition-number ceiling vs |q_mod(omega)|^(-n); reach: class; hypotheses: exact integer, rational, cyclotomic polynomial, FLINT
  DomainMatrix(ZZ), rational Sturm isolating intervals, and 80-to-90-digit mpmath arithmetic in stdlib, sympy, and mpmath (0 AST
  float/complex literals, 0 JSON floats, 0 BOTH-LITERAL comparisons, strictly 0 of 19; order-30 held)
- identifications: none
- definitions: In Z[<C, sigma | C^3 = 1, sigma^2 = 1>], R = sigma C, L = sigma C^2, X = C sigma C, R^(-1) = C^2 sigma, L^(-1) =
  C sigma, X^(-1) = C^2 sigma C^2, W_+^(C) = L + X + R^(-1), W_-^(C) = R + L^(-1) + X^(-1), W_6 = W_+^(C) + W_-^(C), Pi_q =
  (1/3)(1 + omega^(-q) C + omega^(-2 q) C^2) (q in {0, 1, 2}, omega = exp(2 pi i / 3)), W_norm|_0 = (1/2) Pi_0 W_6 Pi_0, and
  W_norm|_q = Pi_q W_6 Pi_q (q in {1, 2}). For modulus M >= 2, O_M is the <L, R>-orbit of (3 mod M, 3 mod M, 3 mod M) under Vieta
  moves v_L(x, y, z) = (x, z, x z - y mod M) and v_R(x, y, z) = (z, y, y z - x mod M). On Weil(5, 1) over Q[z] / <1 + z + z^2 +
  z^3 + z^4> with G_5 = sum_{b=0}^4 z^(-3 b^2) (G_5^2 = 5), L_5 = diag(z^(3 j^2)), S_5 = (z^(a c)) / G_5 (S_5^2 = P_inv permuting
  j <-> -j mod 5, tr S_5^2 = +1), and C_5 = S_5^dag L_5^dag (C_5^3 = I_5), Pi_+- = (I_5 +- S_5^2) / 2 project onto 3_[1,1,1] and
  2_[0,1,1]. Over O_243 (5832 states) with G_5-normal K_27 = [C, A_243] (order 27), Q_216 = O_243 / K_27, K_cusp = R^(-1) L^(-1) R L,
  and K_p = K_cusp^(-3)(L^4 R^(-4))^9 in H_5 = <C> x <K_p>, the 9 72-dim Clifford-Mackey summands over Q_216 are indexed by (m, c_2)
  in {0, 1, 2}^2 (and C-charge j in {0, 1, 2}). With K_cusp^(C) = sum_{r=0}^2 C^r K_cusp C^(-r), Y_1 = W_+^(C) + K_cusp^(C), Y_2 =
  W_-^(C) + K_cusp^(C), H_a = Y_a Y_a^dag (a in {1, 2}), and Hermitian K_skew = (2 omega + 1)[H_1, H_2] = i sqrt(3)[H_1, H_2],
  P_{H_a, q}(x) = det(x I - H_a|_q) and P_{K, q}(x) = det(x I - K_skew|_q) are extracted via Faddeev-Newton power sums on FLINT
  DomainMatrix(ZZ) Eisenstein pairs; on active B_{0, 1}^act ([26, 23, 23]), Q_K(x) = x^6 - 6318 x^4 + 34263 x^3 + 3700404 x^2 -
  30114990 x - 167935356, R_{K, 1}(x) = P_{K, 1}(x) / Q_K(x)^3, R_{K, 2}(x) = P_{K, 2}(x) / Q_K(-x)^3, kappa(M) = sigma_max(M) /
  sigma_min(M), and J_Theta(omega)_{m, r} = sum_{k == m mod 3} k^r exp(pi i omega k^2 / 3) at tau = omega = (-1 + i sqrt(3)) / 2.
  Custody disclosure: unpushed AGY-C82 (e0fe4e6d4..c1a6564fa) remains intact in git history; EXPECTATIONS_C83.md (6d3e1b8a2) stands
  unedited (where line 31 stated the exact factored form x^2 (x - 81)(x^2 + 81 x - 2187) whose expanded x^3 coefficient is
  -81^2 - 2187 = -8748 rather than the parenthetical -81^2 = -6561); pre-output commits 2b/6 (a9d4a84fd) and 2c/6 (d5f6f8f9c,
  minimal-polynomial Hermitian Lanczos for all distinct singular values) preceded sealing c83_out.json (41223e70b). The 4 decisive
  lines report E1 (ring_ok, p2_orbits [4, 4, 16, 64], A4_ords [12, 12], O5_unhalved 13, tensor_dims [[72, 72, 72], [46, 49, 49]]), E2
  (polys_ok, h_ranks [26, 23, 23], k_ranks [0, 21, 22], r_lin 81, newton_tr3 -531441), E3 (m0_zero, tr3_m1 [0, -839808, 308367],
  j_mult [-531441, -531441, 1062882], tot216 [-531441, 531441], scram_ok), and E4 (ceil_ok, cond_Y1, cond_jet [2423250, 2423251],
  nome_inv [[230, 231], [53252, 53253], [12288743, 12288744]]).
- imports: none
- premises on main: B1607, B1953, B1992, B2001, B2004, B2006, B2007, B2008, B2010, B2011, B2014, P-630, P-882
- decisive script: relays/agy_2026-11-29_c83/c83_adelic_synthesis_skew_commutator_and_ceiling_producer.py,
  SHA-256 417acb817c3c17e3, depends on the standard library, sympy, and mpmath, run as
  python3 relays/agy_2026-11-29_c83/c83_adelic_synthesis_skew_commutator_and_ceiling_producer.py,
  output SHA-256 c40f86d5f0038128
- decisive lines: 4 lines marked "DECISIVE:", SHA-256 c40f86d5f0038128
- failing control: python3 relays/agy_2026-11-29_c83/c83_control.py
- second computation: fam3-v1-high-01 disjoint cold-room countercheck relays/agy_2026-11-29_c83/c83_countercheck.py
  (SHA-256 f283927de374e0cc, stdout SHA-256 ebfa1e8c40ca7866, JSON output SHA-256 86e751179175958e, zero shared imports,
  generic 3 x 3 Householder involution verification of W_6 = 9 Pi_0 sigma Pi_0 - sum C^r sigma C^(-r), scaled u = 3^(-1) x mod 2^k
  and mod 5 orbits + 90-digit numerical Weil(5, 1) confirming [4, 4, 16, 64], A_4 order 12, O_5 un-halved degree 13, and
  [[72, 72, 72], [46, 49, 49]], direct 216 x 216 K_27-coinvariant monomial bundle B_{0, m}^{K_27} from scaled mod-81 coordinates
  (without hol_72 lookup) confirming tot216 = [0, -531441, 531441], curved [24, 24, 24] sector traces [[0, -839808, 839808],
  [0, 104976, -104976]], active Q_K, R_{K, 1}, R_{K, 2}, and j-multiplet sums [-531441, -531441, +1062882], 1 skew-Hermitian Cayley +
  3 fresh Haar U(d_q)^3 scramblings over all distinct singular values, and 90-digit minimal-polynomial Krylov tridiagonalization +
  Aberth SVD confirming all condition-number brackets with 0 discrepancies and 5/5 RPF gates passed)
- already on main?: git grep sweep for "531441.*K_skew|-839808|308367|11299499|2423250" on origin/main (5e33d547f): B2004 proved
  W|_0 = 6 Pi_0 P_sigma Pi_0 and W|_q = -3 Pi_q P_sigma Pi_q empirically on orbits run without the group-ring identity W_6 =
  9 Pi_0 sigma Pi_0 - sum C^r sigma C^(-r) or Pi_0 W_+^(C) Pi_0 = Pi_0 W_-^(C) Pi_0; B1953 noted a level-5 3 (+) 2 split without
  tensoring Weil(5, 1) with the mod-243 curved K_27 chiral block; B2008, B2010, and B2014 studied single symmetric or bare directed
  walks without pairing W_+-^(C) with K_cusp^(C) on curved bundles, where [H_1, H_2] != 0 produces the exact -3^12 = -531441 cubic
  trace anomaly and [-3^12, -3^12, +2 * 3^12] j-multiplet cancellation; and no arc on main proves the Sturm-certified < 12 condition
  ceiling on Y_1, Y_2, and J_Theta(omega) against |q_mod(omega)|^(-n)
- what would make it fail: W_6 != 9 Pi_0 sigma Pi_0 - sum C^r sigma C^(-r) in Z[<C, sigma>], p=2 orbit sizes != [4, 4, 16, 64],
  A_4 orders != [12, 12], gcd(p_0, p_1) != 1 on O_5, or Weil(5, 1) tensor dims != [[72, 72, 72], [46, 49, 49]]; any sector of H_1 or
  H_2 on B_{0, 1}^act losing full rank [26, 23, 23], K_skew|_0 != 0, rk(K_skew|_q) != [0, 21, 22], Q_K / R_{K, 1} / R_{K, 2} mismatching
  their serialized integer lists, or Newton quotient cubic sum != -531441; any m = 0 block having K_skew != 0, curved [24, 24, 24]
  sector traces != [[0, -839808, 839808], [0, 104976, -104976]], active tr(K_skew^3) != [0, -839808, 308367] (-3^12), j-multiplet sums
  != [-3^12, -3^12, +2 * 3^12], or U(d_q)^3 full-spectrum scrambling drift >= 10^(-60); or any kappa(Y_a|_q) >= 12 or
  kappa(J_Theta(omega)) >= 3; standalone c83_control.py tests flat O_27 (m = 0), obtaining [H_1, H_2] = 0 (cubic_trace = 0 != -531441)
  and exiting 1
