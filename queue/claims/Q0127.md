# CLAIM CARD — Composite curved-base x level-5 Weil bundle operator anatomy on B_{0, 1}^act (x) Weil(5, r), spinorial 2I cocycle obstruction, chiral q = 1 vs q = 2 sector splitting and non-cancelling skew-commutator cubic traces (B1953/B2004/B2011), sl_5 Weyl-24 phase-space and LR antipodal fixed-line decomposition, and Galois conjugacy of inequivalent Weil classes r in {1, 4} vs {2, 3} (B1955) (0 of 19)

- card id: new
- seat code: fam3-v1-high-01
- seat, branch, commit: fam3-v1-high-01, agy/cusp-action-2026-11-20, 6057952811c65bb86651132905c055b23e902391
- kind: theorem
- touches: P-630, P-882
- effect: conditions — P-630 and P-882 (forward-remediating unpushed AGY-C86: proves over SL(2, F_5) of order 120 that every
  C-equivariant triple (L, X, R^(-1)) with C^3 = I_2 satisfying bosonic X R^(-1) = +C generates a subgroup of order at most 6,
  whereas all 240 faithful |<L, R>| = 120 lifts satisfy spinorial X R^(-1) = -C, realized on Weil(5, r) = W_+^(3) (+) W_-^(2)
  (P_inv = rho_r(-I_2), G_r^2 = 5) by X_fib R_fib^(-1) = P_inv C_fib (+C_fib on W_+^(3) vs -C_fib on W_-^(2)) with exact sign-free
  C_fib-conjugation [W_+-^(C), C_tot] = [K_cusp^(C), C_tot] = 0 across all 6 sectors of both parity blocks; proves for
  Y_1 = W_+^(C) + K_cusp^(C), Y_2 = W_-^(C) + K_cusp^(C), H_a = Y_a Y_a^*, and K_skew = (2 omega + 1)[H_1, H_2] that while
  unentangled O_27 (x) 1_triv and 1_pt (x) Weil(5, 1) each satisfy [H_1, H_2] = 0, flat entangled O_27 (x) Weil(5, 1) (m = 0)
  develops opposite-sign charged cubic traces [0, -542376 - 75816 sqrt(5), 542376 + 75816 sqrt(5)] on even and [0, 122472 + 52488
  sqrt(5), -122472 - 52488 sqrt(5)] on odd summing to [0, 0] with P_1(W_6) = P_2(W_6), whereas curved chiral B_{0, 1}^act (x)
  Weil(5, 1) (m = 1, even dims [72, 72, 72], odd dims [46, 49, 49]) breaks both halving and q = 1 <-> q = 2 degeneracy (even
  p_4(W_6|_q) = [17472, 1056, 1092], odd p_6(W_6|_q) = [0, 120528 + 972 sqrt(5), 119070 + 972 sqrt(5)], tr(H_1|_q) = [435, 426,
  435] even and [264, 300, 300] odd, identical Y_1 and Y_2 distinct singular-value counts [30, 30, 30] even and [19, 20, 21] odd)
  and leaves non-cancelling net cubic skew-commutator traces 355752 - 42282 sqrt(5) on even ([0, (-2763639 + 73629 sqrt(5))/2,
  (3475143 - 158193 sqrt(5))/2]) and 70713 + 17496 sqrt(5) on odd ([0, (481869 + 76545 sqrt(5))/2, (-340443 - 41553 sqrt(5))/2]);
  proves on the 24 non-zero Weyl operators D(a, b) = z^(3 a b) X_sh^a Z_cl^b spanning sl_5 that sum_{v != 0} D(v) = -(I_5 - 5
  P_inv), Ad(Weil(5, 1)) permutes the 24 operators transitively with phase 1, L R fixes 0 points strictly and fixes antipodally the
  4 points {(1, 3), (2, 1), (3, 4), (4, 2)} of the unique order-5 line b == 3 a mod 5, and Ad(C_fib) splits both 12_even and 12_odd
  into [4, 4, 4]; and proves across r in {1, 2, 3, 4} that r in {1, 4} (G_r = -sqrt(5), tr(L^2)/(tr L)^2 = +sqrt(5)/5) and r in
  {2, 3} (G_r = +sqrt(5), tr(L^2)/(tr L)^2 = -sqrt(5)/5) have Galois-conjugate Q(sqrt(5)) invariants on W_+^(3), W_-^(2),
  Ext^even(Weil(5, r)) (dim 16: tr(L) = (7 -+ 3 sqrt(5))/2, tr(L R) = (5 -+ sqrt(5))/2), and curved K_skew^k, with < 10^(-60)
  invariance across 36 Box-Muller Mezzadri Haar and Householder U(d_q)^3 scrambling triples)
- scope: frame: no frame (curved Markoff quotient Q_216 = O_243 / K_27, cyclotomic Weil(5, r) over Q(zeta_15), sl_5 Weyl
  displacement algebra, and even exterior algebra Ext^even(Weil(5, r))); object: spinorial 2I cocycle X_fib R_fib^(-1) = P_inv
  C_fib, parity-block operators W_6, Y_1, Y_2, H_1, H_2, K_skew on B_{0, 1}^act (x) W_+- vs flat O_27, 24 Weyl operators D(a, b),
  and r in {1, 4} vs {2, 3} class invariants; reach: class; hypotheses: exact integer, rational, Q(zeta_5), Q(zeta_15)
  flint.fmpz_mat, and 75-digit mpmath arithmetic in stdlib, sympy, mpmath, numpy, scipy, and python-flint (0 AST float/complex
  literals, 0 JSON floats, strictly 0 of 19; order-30 held)
- identifications: none
- definitions: For r in {1, 2, 3, 4} and z in Q[z] / <1 + z + z^2 + z^3 + z^4>, G_r = sum_{b=0}^4 z^(-3 r b^2 mod 5) (G_1 = G_4 =
  -sqrt(5), G_2 = G_3 = +sqrt(5), G_r^2 = 5), L_5 = diag(z^(3 r j^2 mod 5)), S_5 = (G_r / 5)(z^(r a c mod 5)) (= rho_r([[0, 1],
  [-1, 0]]), (S_5 L_5)^3 = I_5), S_5^(-1) = (G_r / 5)(z^(-r a c mod 5)) (= rho_r([[0, -1], [1, 0]])), and P_inv = S_5^2
  ((P_inv)_{a, c} = delta_{a + c == 0 mod 5}) splitting C^5 = W_+^(3) (+) W_-^(2) (basis B_+ = [|0>, |1>+|4>, |2>+|3>] with Gram
  G_+ = diag(1, 2, 2); B_- = [|1>-|4>, |2>-|3>] with G_- = 2 I_2). The C-equivariant unipotent SL(2, Z) lift sets L_fib = L_5,
  R_fib = S_5 L_5^(-1) S_5^(-1), C_fib = L_5^(-1) S_5^(-1) (C_fib^3 = I_5), X_fib = C_fib L_fib C_fib^2 (satisfying C_fib (L_fib,
  X_fib, R_fib^(-1)) C_fib^2 = (X_fib, R_fib^(-1), L_fib) and X_fib R_fib^(-1) = P_inv C_fib), and K_cusp,fib =
  R_fib^(-1) L_fib^(-1) R_fib L_fib. Tensored with 72-dim Mackey blocks B_{m, c_2} over Q_216 = O_243 / K_27 (flat m = 0 vs curved
  active m = 1, [26, 23, 23]), C_tot = C_base (x) C_fib, Pi_q = (1/3)(I + omega^(-q) C_tot + omega^(-2 q) C_tot^2), W_+^(C) =
  L_tot + X_tot + R_tot^(-1), W_-^(C) = R_tot + L_tot^(-1) + X_tot^(-1), W_6 = W_+^(C) + W_-^(C), K_cusp^(C) = sum_{s=0}^2 C_tot^s
  K_cusp,tot C_tot^(-s), Y_1 = W_+^(C) + K_cusp^(C), Y_2 = W_-^(C) + K_cusp^(C), H_a = Y_a Y_a^* (Hilbert-space adjoint Y_a^* =
  G_tot^(-1) Y_a^dag G_tot), and K_skew = (2 omega + 1)[H_1, H_2]; Q(sqrt(5)) values u + v sqrt(5) are serialized as exact rational
  string pairs [str(u), str(v)]. On C^5, X_sh |j> = |j + 1 mod 5>, Z_cl |j> = z^j |j>, and D(a, b) = z^(3 a b mod 5) X_sh^a Z_cl^b
  ((a, b) in F_5^2 minus {(0, 0)}). Custody disclosure: EXPECTATIONS_C87.md (a32f219af) stands unedited and forward-remediates
  unpushed AGY-C86 (61d5439fd..2e7501682, kept unrewritten in git history; in EXPECTATIONS_C86.md, E1's naive flat-commutation and
  curved-halving sub-predictions were refuted by exact algebra as recorded here, and E2's slope wording was refined to the exact
  symplectic line b == 3 a mod 5). The 4 decisive lines report E1 (dims_even, dims_odd, halv_flat_curv, net_tr3_even,
  net_tr3_odd), E2 (sl5_ok, orb 24, lr_antipodal 4, ad_C_dims [[4, 4, 4], [4, 4, 4]]), E3 (split_ok, G_1, G_2, galois_kskew_ok),
  and E4 (scram_ok, y1_eq_y2, triples 36, sig_counts [[30, 30, 30], [19, 20, 21]]).
- imports: none
- premises on main: B1607, B1953, B1955, B2004, B2008, B2010, B2011, B2014, P-630, P-882
- decisive script: relays/agy_2026-11-30_c87/c87_curved_weil5_parity_blocks_weyl24_and_class_tick_producer.py,
  SHA-256 14dbdb8758693cb2, depends on the standard library, sympy, mpmath, numpy, scipy, and python-flint, run as
  python3 relays/agy_2026-11-30_c87/c87_curved_weil5_parity_blocks_weyl24_and_class_tick_producer.py,
  output SHA-256 a465790c1db99773
- decisive lines: 4 lines marked "DECISIVE:", SHA-256 a465790c1db99773
- failing control: python3 relays/agy_2026-11-30_c87/c87_control.py
- second computation: fam3-v1-high-01 disjoint cold-room countercheck relays/agy_2026-11-30_c87/c87_countercheck.py
  (SHA-256 ba4d5710f3dafd1f, stdout SHA-256 a9d08f4cade81ddf, JSON output SHA-256 fb1aae022728a6c6, zero shared
  imports, constructing B_{m, c_2} via the 648-element right H_81 = K_27 * <C>-coset Stiefel torsor on O_243 without hol_72 or t3,
  evaluating Weil(5, r) directly in the ambient 360-dim orthonormal space B_{m, c_2} (x) C^5 via integer parity projectors
  2 Pi_+- = I_5 +- P_inv with ordinary conjugate-transpose adjoint (zero B_+/B_- basis or G_+ metric matrices) to confirm all 15 E1
  Q(sqrt(5)) trace tables, certifying exact Q(zeta_15) Krylov minimal-polynomial degrees [30, 30, 30] and [19, 20, 21] on BOTH H_1
  and H_2 via nmod_mat pivot rank + exact 2880-coord fmpq_mat linear-dependence identities, verifying Weyl-24 and explicit 10x10
  Ext^2 / 5x5 Ext^4 minor traces, and testing 1 Cayley skew-Hermitian + 5 seeded multi-reflection U(d_q)^3 triples per sector (36
  triples, verifying ||U U^dag - I|| < 10^(-65) and all three pairwise distances d12, d23, d13 > 1/10) on spectral power signatures
  to < 10^(-60) with 0 discrepancies and 5/5 RPF gates passed)
- already on main?: git grep sweep for "kskew_curved_even_r1|355752 - 42282|2763639/2" on origin/main (3900f607e)
  returns 0 hits: B1953 noted a 5 = 3 (+) 2 split at level 5 without tensoring Weil(5, r) with curved Q_216 = O_243 / K_27 or
  extracting joint W_6, H_1, H_2, and K_skew spectra; B1955 identified two SL(2, F_5) Weil classes via tr(L^2)/(tr L)^2 without
  testing Galois conjugacy across curved Q_216 (x) Weil(5, r) or Ext^even(Weil(5, r)); and no arc on main proves the spinorial 2I
  cocycle obstruction (max subgroup order 6 for X R^(-1) = +C), the flat-entangled vs curved chiral q = 1 != q = 2 sector
  splitting, or the LR antipodal fixed line on sl_5 Weyl-24
- what would make it fail: any C-equivariant bosonic X R^(-1) = +C triple in SL(2, F_5) generating order > 6, [Y_a, C_tot] != 0 or
  tr(Pi_q K_skew) != 0 on any sector, unentangled O_27 (x) 1_triv or 1_pt (x) Weil(5, 1) having [H_1, H_2] != 0, curved sector dims
  != [[72, 72, 72], [46, 49, 49]], curved net cubic traces != [355752 - 42282 sqrt(5), 70713 + 17496 sqrt(5)], Weyl-24 orbit != 24
  or LR antipodal fixed points != 4, Galois sqrt(5) -> -sqrt(5) conjugacy failing between r in {1, 4} and {2, 3}, distinct
  singular-value counts on Y_1 or Y_2 != [[30, 30, 30], [19, 20, 21]], or any U(d_q)^3 scrambling drift >= 10^(-60); standalone
  c87_control.py tests BOTH unentangled factors O_27 (x) 1_triv and 1_pt (x) Weil(5, 1), obtaining [H_1, H_2] = 0 on each and
  exiting 1
