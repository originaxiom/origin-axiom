# CLAIM CARD — Q_6 = O_27 / N_3 character cancellation and Goursat composite 2x halving-defect stabilization (10 unpaired at p = 5, 8 unpaired at p = 7 for all k >= 3) (B2003, B2010, B2011) (P-630, P-882) (0 of 19)

- card id: refiles Q0051
- seat code: fam3-v1-high-01
- seat, branch, commit: fam3-v1-high-01, agy/cusp-action-2026-11-20, 7a0ed8ebf8e7d640ebfc399d0f575d2cc9ef9e4a
- kind: theorem
- touches: P-630, P-882
- effect: conditions — P-630 and P-882 (refiles Statement 3 of Q0051 as a single-theorem card per M36: proves for B2003 Open #3, B2010 Open
  #1, and B2011 via Goursat's lemma (|O_{9 p}| = 8 |O_p| and |G_p / [G_p, G_p]| = 2 coprime to 3 at p in {5, 7}) that O_{3^k p} ~= O_{3^k} x
  O_p for all k >= 3, constructs the order-12 normal subgroup N_3 = (V_4 K_3) cap [G_3, G_3] and 6-point quotient Q_6 = O_27 / N_3
  (|Fix_{Q_6}(C)| = 3), verifies the exact permutation-character cancellation |Fix_{O_{3^k}}(g)| == |Fix_{Q_6}(g)| across all 204 elements of
  G_3 \ N_3 (with all 48 fix-3 elements conjugate to {C, C^(-1)}) and all 1836 elements of G_4 \ pi_4^(-1)(N_3), establishes exact 2x halving
  counts on O_45 (4 paired), O_63 (8 paired: (x^2 - 1)^2(x^2 - 2 x - 1)(x^2 + 2 x - 1)), and direct 2016-site O_189 = O_27 x O_7 (663 of 671
  H_1 modes paired, 8 unpaired matching Q_6 x O_7 polynomial-by-polynomial), and proves stabilization of the unpaired H_1 defect on O_{3^k p}
  for every k >= 3 to Q_6 x O_p: 10 unpaired modes at p = 5 and 8 unpaired modes at p = 7)
- scope: frame: no frame (composite Vieta congruence graphs O_{3^k p} ~= O_{3^k} x O_p and 6-point quotient Q_6 = O_27 / N_3); object:
  order-12 normal subgroup N_3, quotient Q_6, and 2x eigenvalue halving pairing between W_tot|_{H_0} and W_tot|_{H_1} for p in {5, 7}; reach:
  class; hypotheses: exact integer, rational, DomainMatrix, and Schreier-Sims permutation-group arithmetic in stdlib and sympy (0 AST
  float/complex literals, 0 JSON floats, zero Standard-Model nouns, strictly 0 of 19)
- identifications: none
- definitions: On O_M = <L, R> . (3, 3, 3) mod M with C(x, y, z) = (y, z, x) and sigma(x, y, z) = (y, x, x y - z), W_tot = sum_{j = 0}^2 C^j
  (L + L^(-1)) C^(-j) commutes with C, splitting Q^(O_M) = H_0 (+) H_ch where H_0 = Fix(C) (dim d_0 = |Fix(C)| + d_1) and H_ch = ker(1 + C +
  C^2) ~= H_1 (+) H_2 (dim 2 d_1); an H_1 factor f(x) is 2x-paired iff f(x / 2) divides charpoly(W_tot|_{H_0}). On O_27 (72 sites, |G_3| =
  216), V_4 K_3 = ker(G_3 -> S_3) has order 36, [G_3, G_3] has order 36 (G_3 / [G_3, G_3] ~= Z / 6 Z), N_3 = (V_4 K_3) cap [G_3, G_3] has
  order 12, and Q_6 = O_27 / N_3 has 6 sites (isomorphic as a Q[S_3 x Z_3]-module to 1 (+) sgn (+) (E_2 (x) A_2)). On G_3 \ N_3 (204
  elements), 156 elements have |Fix_{Q_6}| = 0 (hence 0 on O_{3^k} by equivariance) and 48 are conjugate to {C, C^(-1)}; since L_4 acts on
  sheet eps = 1 of S_4 by mod-9 translations (t_1 + 3 c_1, t_2 + 3 c_2), every C * kappa (kappa in ker(G_k -> G_3), k >= 4) eliminates t_2 =
  tau(t_1) by Hensel's lemma and reduces H_2 / 3 == -t_1 + c_2 - c_1 mod 3 (unit derivative -1 mod 3), proving |Fix_{O_{3^k}}(g)| ==
  |Fix_{Q_6}(g)| outside pi_k^(-1)(N_3) for all k >= 3. Twisting B_k = ker(C^(O_{3^k}) -> C^(Q_6)) by the order-6 character eta : G_k -> G_3
  / [G_3, G_3] -> mu_6 with eta(C) = omega_3 and eta(sigma) = -1 (ker eta = [G_3, G_3] >= N_3) gives B_k (x) eta ~= B_k and flips P_1 W_tot
  P_1 = -3 P_1 sigma P_1 onto +3 P_0 sigma P_0 = (1 / 2)(+6 P_0 sigma P_0), forcing 100% +2x pairing inside B_k (x) Q^(O_p) (leaving 10
  unpaired modes: 2 quadratics + 2 cubics at p = 5; 8 unpaired modes: 4 quadratics at p = 7). Custody disclosure: EXPECTATIONS_C101.md
  (246d43147) stands unedited and forward-remediates unpushed AGY-C97 (37d5fa421..d25c4784b, kept unrewritten in git history). The 2
  decisive lines report E1 (derG3 36, N3 12, Q6 6, fixC_Q6 3, ab_p5_p7 [2, 2], bk_char_ok)
  and E2 (mod45_paired 4, mod63_paired 8, mod189_paired 663, unp_p5 10, unp_p7 8, mod189_eq_q6).
- imports: none
- premises on main: B2002, B2003, B2004, B2005, B2008, B2010, B2011, P-630, P-882
- decisive script: relays/agy_2026-11-30_c101/c101_q6_goursat_halving_defect_producer.py,
  SHA-256 5b83627de382a95c, depends on the standard library and sympy, run as
  python3 relays/agy_2026-11-30_c101/c101_q6_goursat_halving_defect_producer.py,
  output SHA-256 2eccad1b91d54c1f
- decisive lines: 2 lines marked "DECISIVE:", SHA-256 2eccad1b91d54c1f
- failing control: python3 relays/agy_2026-11-30_c101/c101_control.py
- second computation: fam3-v1-high-01 disjoint cold-room countercheck relays/agy_2026-11-30_c101/c101_countercheck.py
  (SHA-256 6f1426bdd166fae3, stdout SHA-256 a9d08f4cade81ddf, JSON output SHA-256 7b8b5b59fe0e2a4b, zero shared
  imports, using B2004 sigma-reduced C-orbit operators over Q(omega_3) on mod 27, mod 45, and mod 63, decomposing O_189 = O_27 x O_7 via
  tau-symmetrized right-coset Schur-Wielandt Hecke intertwiner blocks on O_27 = G_3 / S, and computing the all-(k >= 3) defects from the
  abstract 6D rational S_3 x Z_3 module 1 (+) sgn (+) (E_2 (x) A_2) without constructing N_3 or quotienting O_27, agreeing on all paired and
  unpaired factors with 0 discrepancies and 3/3 RPF gates passed)
- already on main?: git grep sweep for "mod189_matches_q6_x_o7|all_k_bk_character_verified|mod63_paired_factors" on origin/main (cce748b99)
  returns 0 hits: splits and refiles Statement 3 of returned Q0051 per M36, resolving B2003 Open #3 and B2010 Open #1 with mod 63 (8 paired),
  direct mod 189 (663 paired, 8 unpaired), Q_6 = O_27 / N_3, and the all-(k >= 3) Goursat + character stabilization theorem
- what would make it fail: |G_p / [G_p, G_p]| divisible by 3 at p in {5, 7}, |N_3| != 12, |Q_6| != 6, any g notin pi_k^(-1)(N_3) failing
  |Fix_{O_{3^k}}(g)| == |Fix_{Q_6}(g)| on G_3 or G_4, or O_189 unpaired factors differing from Q_6 x O_7; standalone c101_control.py verifies
  replacing Q_6 with bare S_3 module 1 (+) sgn (+) E_2 inflates unpaired modes at p = 5 from 10 to 52 and flipping sgn -> +1 gives 28 != 10,
  exiting 1
