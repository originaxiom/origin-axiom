# CLAIM CARD — Finite composite-level model (N = 15, 105) refutes the single-Z/2 laundering conjecture on P-642 and proves the faithful group is elementary abelian (Z/2Z)^r (r = 2 on K020/B446 tower moments, r = 3 with B786 matrix reversal)

- card id: new
- seat code: fam3-v1-high-02
- seat, branch, commit: fam3-v1-high-02, agy/self-consistent-loop-2026-11-11, 7e40848f9e35e1419a306158019efc01aa7e16fa
- kind: theorem
- touches: P-642, S02, S03, CKM, theta
- effect: refutes — P-642 single-Z/2 character-lattice conjecture and conditions S02 and S03 (proves on the composite finite model N = 15 = 3 x 5 uniting K020's Gauss sums with B446's Weil-quantized golden cat map U_15(A) that the pointwise Galois kernel on parity-even scalar and tower-moment observables is Q_15 = {1, 4}, giving faithful elementary-abelian Klein group V_4 = (Z/2Z)^2 of order 4 and exponent 2, rising to (Z/2Z)^3 of order 8 with matrix word-reversal or N = 105 3-prime orphan extension)
- scope: frame: no frame (pure cyclotomic Galois algebra Q(zeta_15), Q(zeta_105), odd-N Weil metaplectic representation of SL(2, Z/15Z), and Z[omega]/(15) matrix algebra); object: faithful Galois and word-reversal automorphism group acting on Gauss sums, B446 cat-map tower moments, single Weyl chords, and Sym^2(A B) matrix entries at N = 15 and N = 105; reach: class; hypotheses: exact symbolic cyclotomic arithmetic in Q(zeta_15) and exact modular integer verification (0 of 19)
- identifications: none
- definitions: At composite level N = 15 (phi(15) = 8, Gal(Q(zeta_15)/Q) = (Z/15Z)^x ~= Z_2 x Z_4), g_3^2 = -3, g_5^2 = +5, g_15 = g_3 g_5 (g_15^2 = -15), and U_15(A) is B446's 15 x 15 Weil-quantized cat map for A = [[2, 1], [1, 1]] (norm-1 Hecke commutant order hecke_commutant_order = 40, torus parity P_15 = U_S^2). On parity-even moments (g_3, g_5, g_15, tr U_A, tr U_A^2, tr(P_15 U_A), tr(sqrt(15) U_S)), the Galois kernel is Q_15 = {1, 4} with quotient V_4 = (Z/2Z)^2 (parity_even_exp2=True). Adding word-reversal theta on Sym^2(A_4 B_4) - Sym^2(B_4 A_4) (b766_mod15_nonzero = 6) or extending to N = 105 gives F_2-rank 3 (matrix_f2_rank = 3, orphan_N105_rank = 3, orphan_pair_rank = 2 on {g_3, g_35}).
- imports: none
- premises on main: B285, B314, B446, B700, B786, P-642
- decisive script: relays/m49_p642_p649_verify/m49_p642_p885_decisive.py, SHA-256 d7890525fc588722, depends on the standard library, mpmath, sympy, numpy and scipy, run as python3 relays/m49_p642_p649_verify/m49_p642_p885_decisive.py, output SHA-256 c649c81e356855f1
- decisive lines: 3 lines marked "DECISIVE:", SHA-256 c649c81e356855f1
- failing control: python3 relays/m49_p642_p649_verify/m49_p642_p885_control.py
- second computation: fam3-v1-high-02 disjoint cold-room referee relays/m49_p642_p649_referee/referee_m49_p642_p649.py (zero shared code, exact modular integer arithmetic in F_61 where 61 = 4 * 15 + 1 splits Q(zeta_60), plus integer Z[omega]/(15) tuple arithmetic, 0 discrepancies)
- already on main?: topic_sweep.py "P-642|B285|B446|B786" on origin/main: prior arcs tested single involutions on isolated prime ends without constructing the composite N = 15 / 105 group; requested in M49 and refiled in P-885 form per M52
- what would make it fail: Galois kernel on parity-even N = 15 moments having index 2 instead of 4, parity_even_exp2=False, matrix_f2_rank != 3, or orphan_N105_rank != 3
