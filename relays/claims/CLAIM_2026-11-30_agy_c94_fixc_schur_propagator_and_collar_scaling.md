# CLAIM CARD — Universal 3-point Fix(C) anchor across O_{3^k}, Neumann Green's bound, zero-parameter 3x3 bulk-eliminated Schur complement (flat symmetric vs curved Q_216 chiral vorticity), and all-N symbolic collar Sym^2((L R)^n) vs bidirectional Cesaro washout (P-630, P-882) (0 of 19)

- card id: new
- seat code: fam3-v1-high-01
- seat, branch, commit: fam3-v1-high-01, agy/cusp-action-2026-11-20, a57706359b30f31228fad815d1c3bf9b9e4318a0
- kind: theorem
- touches: P-630, P-882
- effect: conditions — P-630 and P-882 (proves across O_{3^k} for k in {3, 4, 5, 6} (72, 648, 5832, 52488 sites) that the cyclic permutation
  fixed-point locus Fix_{O_{3^k}}(C) = {(3 + m * 3^(k - 1), 3 + m * 3^(k - 1), 3 + m * 3^(k - 1)) : m in {0, 1, 2}} has exact cardinality 3 at
  every rung ([3, 12, 21] on O_27, [3, 30, 57] on O_81, [3, 84, 165] on O_243, [3, 246, 489] on O_729, plus |Fix_{Q_216}(C)| = 3 on curved
  Q_216 = O_243 / K_27), with exact 6-move geodesic diameters [4, 12, 24, 24, 8] from Fix(C), and verifies the exact Neumann-series
  exponential decay bound 0 < (7 I - W_6)^(-1)_{x, p_0} <= (6/7)^dist(x, p_0) with 0 violations across all 933 off-diagonal rational pairs
  on O_27, O_81, and Q_216; proves with zero chosen walk length K by invertible bulk elimination X = Fix(C) (+) B that the undirected
  valence-6 Dirichlet-to-Neumann capacity Sigma_DN(6 I - W_6) is a Z / 3 Z-circulant of row/column sum 0 with off-diagonal conductances
  32/33 on O_27, 6988510688/10378932597 on O_81, and 177497/223284 on Q_216 (decaying only slowly across rungs because 6 I - W_6 is gapless,
  whereas massive Sigma_eff(7 I - W_6) tunnels exponentially: 130560/3339181 on O_27,
  13798895964248556634429131452477079552/8893967191890339665071686597713960070758363 on O_81, and 1053323095740416/1152200181167724465 on
  Q_216), while the zero-parameter directed valence-6 chiral cusp Schur complement Sigma_DN(6 I - Y_1) (Y_1 = W_+^(C) + K_cusp^(C)) is
  strictly symmetric on flat O_27 (row_0 = [57486/19391, -28743/19391, -28743/19391]) and flat O_81 (chiral vorticity c_1 - c_2 == 0) yet
  becomes an asymmetric Z / 3 Z-circulant on curved Q_216 (row_0 = [28472200650718928466/11143813408942530379,
  -13689579187899562595/11143813408942530379, -14782621462819365871/11143813408942530379]) with exact non-zero chiral vorticity |c_1 - c_2|
  = 1093042274919803276/11143813408942530379 != 0 (splitting lambda_1 != lambda_2 in C at zero free parameters) and > 20-fold clockwise vs
  counterclockwise tunneling asymmetry 15945645957636443157477050046095568726491/782434023953311476366082730840268452111 in screened
  Sigma_eff(10 I - Y_1); proves symbolically for all integers n >= 1 and N >= 1 over Q(sqrt(5)) via the orthonormal symmetric eigenbasis
  (E_+, E_0, E_-) of U_1 = L R = [[1, 1], [1, 2]] (v_+ = (1, phi)^T, v_- = (phi, -1)^T) that multiplicative transfer Sym^2((L R)^n) has
  spectrum (phi^(4 n), 1, phi^(-4 n)) and condition number phi^(8 n) ((47 + 21 sqrt(5))/2 at n = 1, (2207 + 987 sqrt(5))/2 at n = 2, 51841 +
  23184 sqrt(5) at n = 3, (4870847 + 2178309 sqrt(5))/2 at n = 4), whereas bidirectional additive Cesaro averaging (1 / (2 N + 1)) sum_{k =
  -N}^N Sym^2((L R)^k) has eigenvalues (Lambda_N, 2 N + 1, Lambda_N)/(2 N + 1) with Lambda_N - (2 N + 1) = sum_{k = 1}^N (phi^(2 k) -
  phi^(-2 k))^2 > 0 for every N >= 1, locking sigma_2 / sigma_3 == 1 identically; and verifies < 10^(-60) invariance of sigma_1^2 == 0,
  positive singular values sigma_2, sigma_3, and trace moments of Sigma_DN(6 I - Y_1) across 12 independent U(3) x U(|B|) Box-Muller
  Mezzadri Haar unitary pairs with all 15 pairwise Frobenius distances > 1/10 per 6-unitary family)
- scope: frame: no frame (canonical 3-point Fix(C) boundary-to-bulk Schur elimination on Vieta congruence covers O_{3^k} and curved Q_216 =
  O_243 / K_27, plus SL(2, Z) Sym^2 collar transfer algebra); object: Fix_{O_{3^k}}(C) (k = 3..6), resolvent (7 I - W_6)^(-1), 3x3
  bulk-eliminated Schur complements Sigma_DN(6 I - W_6), Sigma_eff(7 I - W_6), Sigma_DN(6 I - Y_1), Sigma_eff(10 I - Y_1), and Sym^2((L
  R)^n); reach: class; hypotheses: exact python-flint rational linear algebra, SymPy Q(sqrt(5)) all-N eigenbasis identities, and 290-bit
  fixed-point fmpz_mat / 85-digit mpmath basis-scrambling checks (0 AST float/complex literals, 0 JSON floats, zero Standard-Model nouns,
  zero chosen walk length K, strictly 0 of 19)
- identifications: none
- definitions: On X in {O_27, O_81, O_243, O_729, Q_216}, C(x, y, z) = (y, z, x), Fix(C) = {u in X : C(u) = u} (|Fix(C)| = 3), B = X \
  Fix(C), W_6 = L + R + X + L^(-1) + R^(-1) + X^(-1) (X = C L C^(-1)), K_cusp = R^(-1) L^(-1) R L, and valence-6 chiral cusp operator Y_1 =
  (L + X + R^(-1)) + (K_cusp + C K_cusp C^2 + C^2 K_cusp C). Writing L(mu) = mu I - A in block form [[L_FF, L_FB], [L_BF, L_BB]] on Fix(C)
  (+) B (with L_BB strictly diagonally dominant on B via boundary leakage to Fix(C) even at critical mu = 6), the canonical zero-parameter
  3x3 Schur complement is Sigma(mu I - A) = L_FF - L_FB L_BB^(-1) L_BF (Sigma_DN at mu = 6, Sigma_eff at mu > 6); for any Z / 3 Z-circulant
  with row_0 = [c_0, c_1, c_2], chiral vorticity is |c_1 - c_2|. On Sym^2(R^2) in orthonormal basis {E_11, (E_12 + E_21)/sqrt(2), E_22},
  rho_{Sym^2}(g)(M) = g M g^T for g in SL(2, Z) and phi = (1 + sqrt(5))/2. Custody disclosure: EXPECTATIONS_C94.md (a1b6bd20e) stands
  unedited and forward-remediates unpushed AGY-C92 (1936082e8..da66dba93, kept unrewritten in git history, adding the symbolic all-N
  orthogonal-eigenbasis proof in E3/RPF_4, all 15 pairwise unitary distinctness checks, 320-step docstring sync, zero echoed booleans, and
  100644 file modes). The 4 decisive lines report E1 (fix_ok, diams [4, 12, 24, 24, 8], greens_viol 0/933), E2 (flat_sym, curved_vort,
  curved_10_asym), E3 (mult_ok, cond_n1, cesaro_gap_1), and E4 (scram_ok, pairs 12).
- imports: none
- premises on main: B1966, B2004, B2007, B2008, B2011, B2014, P-630, P-882
- decisive script: relays/agy_2026-11-30_c94/c94_fixc_schur_propagator_and_collar_scaling_producer.py,
  SHA-256 71123fd9d6817503, depends on the standard library, sympy, mpmath, numpy, and python-flint, run as
  python3 relays/agy_2026-11-30_c94/c94_fixc_schur_propagator_and_collar_scaling_producer.py,
  output SHA-256 4381b3648fc535f4
- decisive lines: 4 lines marked "DECISIVE:", SHA-256 4bf748f893d673b5
- failing control: python3 relays/agy_2026-11-30_c94/c94_control.py
- second computation: fam3-v1-high-01 disjoint cold-room countercheck relays/agy_2026-11-30_c94/c94_countercheck.py
  (SHA-256 21154497f6d75888, stdout SHA-256 a9d08f4cade81ddf, JSON output SHA-256 4933654ab3d554d6, zero shared
  imports and zero echoed producer booleans, recovering all ten 3x3 Fix(C) boundary operators WITHOUT block Schur elimination L_FF - L_FB
  L_BB^(-1) L_BF via full N x N gauge-regularized Green's block inversion (adding rank-1 boundary gauge J_3 = 1_3 1_3^T on Fix(C) at mu = 6,
  solving full N x N L_reg G_F = E_F, and computing (G_FF)^(-1) - J_3), verifying single-source Green's bounds and shell maxima on O_27,
  O_81, and Q_216 by 320-step Neumann walk power-series iteration with zero linear solve, proving all-N Sym^2((L R)^n) and Cesaro
  multiplicity symbolically in the monomial basis (u^2, u v, v^2), and testing 12 independent Cayley + 8-reflection U(3) x U(|B|) unitary
  pairs across all 15 pairwise distances > 1/10 via 3-step quadratic Schulz matrix inversion to < 10^(-70) residual with 0 discrepancies and
  5/5 RPF gates passed)
- already on main?: git grep sweep for "chiral_dn6_curved_Q216_abs_vorticity|1093042274919803276|11143813408942530379" on origin/main
  (5b3f8ecfb) returns 0 hits: Step 3 of the consensus draft explicitly flags invertible bulk elimination onto Fix(C) as an open computation,
  and no arc on main computes Sigma_DN(6 I - W_6) or Sigma_DN(6 I - Y_1) onto Fix(C), proves zero chiral vorticity on flat O_27 / O_81 vs
  exact non-zero chiral vorticity on curved Q_216 at zero free parameters, or contrasts Sym^2((L R)^n) multiplicative condition numbers
  against bidirectional Cesaro top-eigenvalue degeneracy
- what would make it fail: |Fix_{O_{3^k}}(C)| != 3 for any k >= 3, any off-diagonal entry of (7 I - W_6)^(-1) violating 0 < G_{x, p_0} <=
  (6/7)^dist(x, p_0), non-zero flat chiral vorticity on O_27 or O_81, vanishing curved chiral vorticity on Q_216, bidirectional Cesaro
  failing top-eigenvalue multiplicity 2, or U(3) x U(|B|) scrambling drift >= 10^(-60); standalone c94_control.py verifies flat O_27 chiral
  vorticity vanishes (c_1 == c_2 == -28743/19391) and boundary-bulk vertex swapping breaks 3x3 Schur trace invariance, exiting 1
