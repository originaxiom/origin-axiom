# CLAIM CARD — Universal 3-point Fix(C) anchor across O_{3^k}, Neumann Green's bound, zero-parameter 3x3 bulk-eliminated Schur complement (flat symmetric vs curved Q_216 chiral vorticity), and all-N symbolic collar Sym^2((L R)^n) vs bidirectional Cesaro washout (P-630, P-882, P-887, S01) (0 of 19)

- card id: refiles Q0154
- seat code: fam3-v1-high-01
- seat, branch, commit: fam3-v1-high-01, agy/cusp-action-2026-11-20, a57706359b30f31228fad815d1c3bf9b9e4318a0
- kind: theorem
- touches: P-630, P-882, P-887, S01
- effect: conditions — P-630, P-882, P-887, and S01 (refiling Q0154 per M39 item 2 with O_{3^k}, the six moves as maps on triples, and K_27
  constructed explicitly on the card: proves across O_{3^k} for k in {3, 4, 5, 6} (72, 648, 5832, 52488 triples) that the cyclic permutation
  fixed-point locus Fix_{O_{3^k}}(C) = {(3 + m * 3^(k - 1), 3 + m * 3^(k - 1), 3 + m * 3^(k - 1)) : m in {0, 1, 2}} has exact cardinality 3 at
  every rung ([3, 12, 21] on O_27, [3, 30, 57] on O_81, [3, 84, 165] on O_243, [3, 246, 489] on O_729, plus |Fix_{Q_216}(C)| = 3 on curved
  Q_216 = O_243 / K_27 with min-lex orbit representatives [(3, 3, 3)], [(3, 30, 219)], [(3, 57, 192)]), with exact 6-move geodesic diameters
  [4, 12, 24, 24, 8] from Fix(C), and verifies the exact Neumann-series exponential decay bound 0 < (7 I - W_6)^(-1)_{x, p_0} <=
  (6/7)^dist(x, p_0) with 0 violations across all 933 off-diagonal rational pairs (71 + 647 + 215) on O_27, O_81, and Q_216; proves with zero
  chosen walk length K by invertible bulk elimination X = Fix(C) (+) B that the undirected valence-6 Dirichlet-to-Neumann capacity
  Sigma_DN(6 I - W_6) is a Z / 3 Z-circulant of row/column sum 0 with off-diagonal conductances 32/33 on O_27, 6988510688/10378932597 on O_81,
  and 177497/223284 on Q_216 (decaying only slowly across rungs because 6 I - W_6 is gapless, whereas massive Sigma_eff(7 I - W_6) tunnels
  exponentially: 130560/3339181 on O_27, 13798895964248556634429131452477079552/8893967191890339665071686597713960070758363 on O_81, and
  1053323095740416/1152200181167724465 on Q_216), while contrasting flat S01 covers against the curved quotient Q_216: the zero-parameter
  directed valence-6 chiral cusp Schur complement Sigma_DN(6 I - Y_1) (Y_1 = W_+^(C) + K_cusp^(C)) is strictly symmetric on flat O_27 (row_0 =
  [57486/19391, -28743/19391, -28743/19391]) and flat O_81 (chiral vorticity c_1 - c_2 == 0) yet becomes an asymmetric Z / 3 Z-circulant on
  curved Q_216 (row_0 = [28472200650718928466/11143813408942530379, -13689579187899562595/11143813408942530379,
  -14782621462819365871/11143813408942530379]) with exact non-zero chiral vorticity |c_1 - c_2| =
  1093042274919803276/11143813408942530379 != 0 (splitting lambda_1 != lambda_2 in C at zero free parameters) and > 20-fold clockwise vs
  counterclockwise tunneling asymmetry 15945645957636443157477050046095568726491/782434023953311476366082730840268452111 in screened
  Sigma_eff(10 I - Y_1); proves symbolically for all integers n >= 1 and N >= 1 over Q(sqrt(5)) via the orthonormal symmetric eigenbasis
  (E_+, E_0, E_-) of U_1 = L R = [[1, 1], [1, 2]] (v_+ = (1, phi)^T, v_- = (phi, -1)^T) that multiplicative transfer Sym^2((L R)^n) has
  spectrum (phi^(4 n), 1, phi^(-4 n)) and condition number phi^(8 n) ((47 + 21 sqrt(5))/2 at n = 1, (2207 + 987 sqrt(5))/2 at n = 2, 51841 +
  23184 sqrt(5) at n = 3, (4870847 + 2178309 sqrt(5))/2 at n = 4), whereas bidirectional additive Cesaro averaging (1 / (2 N + 1)) sum_{k =
  -N}^N Sym^2((L R)^k) has eigenvalues (Lambda_N, 2 N + 1, Lambda_N)/(2 N + 1) with Lambda_N - (2 N + 1) = sum_{k = 1}^N (phi^(2 k) -
  phi^(-2 k))^2 > 0 for every N >= 1, locking sigma_2 / sigma_3 == 1 identically; and verifies < 10^(-60) invariance of sigma_1^2 == 0,
  positive singular values sigma_2, sigma_3, and trace moments of Sigma_DN(6 I - Y_1) across 12 independent U(3) x U(|B|) Box-Muller
  Mezzadri Haar unitary pairs with all 15 pairwise Frobenius distances > 1/10 per 6-unitary family)
- scope: frame: the curved cusp bundle Q_216 = O_243 / K_27 free of S01 contrasted against the flat congruence covers O_{3^k} (plus no-frame
  SL(2, Z) Sym^2 collar transfer algebra, Roadmap Step 3); object: Fix_{O_{3^k}}(C) (k = 3..6), K_27 and Q_216 = O_243 / K_27, resolvent
  (7 I - W_6)^(-1), 3x3 bulk-eliminated Schur complements Sigma_DN(6 I - W_6), Sigma_eff(7 I - W_6), Sigma_DN(6 I - Y_1), Sigma_eff(10 I -
  Y_1), and Sym^2((L R)^n); reach: class; hypotheses: exact python-flint rational linear algebra, SymPy Q(sqrt(5)) all-N eigenbasis
  identities, and 290-bit fixed-point fmpz_mat / 85-digit mpmath basis-scrambling checks (0 AST float/complex literals, 0 JSON floats, zero
  Standard-Model nouns, zero chosen walk length K, strictly 0 of 19)
- identifications: none
- definitions: Readings at level 3^k (k >= 3) are triples (x, y, z) in {0, 1, ..., 3^k - 1}^3 of residues mod 3^k, with C(x, y, z) =
  (y, z, x) and sigma(x, y, z) = (y, x, (x y - z) mod 3^k). As maps on triples mod 3^k (with composition (f o g)(u) = f(g(u))), L = sigma C^2,
  R = sigma C, and X = C sigma C = C L C^(-1) act explicitly by L(x, y, z) = (x, z, (x z - y) mod 3^k), R(x, y, z) = (z, y, (y z - x) mod
  3^k), L^(-1)(x, y, z) = (x, (x y - z) mod 3^k, y), R^(-1)(x, y, z) = ((x y - z) mod 3^k, y, x), X(x, y, z) = (y, (y z - x) mod 3^k, z), and
  X^(-1)(x, y, z) = ((x z - y) mod 3^k, x, z). O_{3^k} is the orbit of (3, 3, 3) under {L, R, L^(-1), R^(-1)} mod 3^k (72 triples at mod 27,
  648 at mod 81, 5832 at mod 243, 52488 at mod 729), sorted lexicographically with basepoint p_0 = (3, 3, 3). At k = 3 (mod 27), <L, R> has
  order 216 (acting simply transitively on the 216 ordered pairs in the orbit of ((3, 3, 3), (3, 3, 6)) mod 27) with L^12 = R^12 = (L R)^3 =
  (R L)^3 = id_{O_27}. At k = 5 (mod 243, |O_243| = 5832 = 27 * 216), let D_{243->27} = {w in <L, R>_{O_243} : w((3, 3, 3), (3, 3, 6)) ==
  ((3, 3, 3), (3, 3, 6)) mod 27} be the order-243 deck subgroup lifted from loops on that 216-state pair graph (spanned by (L R)^(-3),
  (R L)^(-3), L^(-12), R^(-12)); then K_27 <= Sym(O_243) is the subgroup generated by the group commutators {[C, w] = C o w o C^(-1) o w^(-1)
  : w in D_{243->27}} — equivalently and explicitly generated by the two permutations g_1 = C o L^12 o C^(-1) o L^(-12) and g_2 = C o R^12 o
  C^(-1) o R^(-12) on O_243 (an abelian group K_27 ~= Z / 9 Z x Z / 3 Z of exact order 27, normal under L, R, C, and sigma, acting freely on
  O_243 with 5832 / 27 = 216 orbits of size 27). Q_216 = O_243 / K_27 is the 216-element set of K_27-orbits [u] = K_27(u), indexed in
  ascending order of minimum lexicographic representative in O_243, with well-defined induced maps M([u]) = [M(u)] for M in {L, R, L^(-1),
  R^(-1), X, X^(-1), C}, basepoint p_0 = [(3, 3, 3)] (index 0), and Fix_{Q_216}(C) = {[u] in Q_216 : C([u]) = [u]} = {[(3, 3, 3)],
  [(3, 30, 219)], [(3, 57, 192)]} (indices [0, 13, 24] in that sorted order). On any X in {O_27, O_81, Q_216} of size n, each permutation M
  has matrix (P_M)_{M(u), u} = 1; Fix(C) = {u in X : C(u) = u} (|Fix(C)| = 3, in ascending index order), B = X \ Fix(C) (in ascending index
  order), dist(x, S) is unweighted shortest-path distance in the 6-move Cayley graph of {L, R, L^(-1), R^(-1), X, X^(-1)} (giving 71 + 647 +
  215 = 933 off-diagonal pairs (x, p_0) across O_27, O_81, Q_216), W_6 = P_L + P_R + P_X + P_{L^(-1)} + P_{R^(-1)} + P_{X^(-1)}, K_cusp =
  R^(-1) o L^(-1) o R o L, and Y_1 = (P_L + P_X + P_{R^(-1)}) + (P_{K_cusp} + P_{C o K_cusp o C^2} + P_{C^2 o K_cusp o C}). Writing L(mu) =
  mu I - A in block form [[L_FF, L_FB], [L_BF, L_BB]] on Fix(C) (+) B, the zero-parameter 3x3 Schur complement is Sigma(mu I - A) = L_FF -
  L_FB L_BB^(-1) L_BF (Sigma_DN at mu = 6, Sigma_eff at mu > 6); for any Z / 3 Z-circulant with row_0 = [c_0, c_1, c_2] (off-diagonal conductances
  reported as -c_1 for symmetric W_6), chiral vorticity is |c_1 - c_2|. On Sym^2(R^2) in orthonormal basis {E_11, (E_12 + E_21)/sqrt(2), E_22},
  rho_{Sym^2}(g)(M) = g M g^T for g in SL(2, Z) and phi = (1 + sqrt(5))/2 (with U_1 = [[1, 1], [1, 2]] in E3, conjugate to [[2, 1], [1, 1]]).
  M39 item 2 refile disclosure: refiles Q0154 (AGY-C94, sealed at a57706359b30f31228fad815d1c3bf9b9e4318a0; EXPECTATIONS_C94.md at a1b6bd20e)
  with zero code changes, writing O_{3^k} as the orbit of (3, 3, 3) under L and R mod 3^k with L and R as explicit maps on triples and
  constructing K_27 and Q_216 = O_243 / K_27 explicitly on the card. The 4 decisive lines report E1 (fix_ok, diams [4, 12, 24, 24, 8],
  greens_viol 0/933), E2 (flat_sym, curved_vort, curved_10_asym), E3 (mult_ok, cond_n1, cesaro_gap_1), and E4 (scram_ok, pairs 12).
- imports: none
- premises on main: B1966, B2004, B2007, B2008, B2011, B2014, P-630, P-882, P-887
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
  (d10e0bd11) returns 0 hits: Step 3 of docs/THE_ROADMAP_2026-12-01.md (P-887) names invertible bulk-eliminated Schur elimination onto Fix(C)
  on the flat and curved towers as agy's offered computation, and no arc on main computes Sigma_DN(6 I - W_6) or Sigma_DN(6 I - Y_1) onto
  Fix(C), proves zero chiral vorticity on flat O_27 / O_81 vs exact non-zero chiral vorticity on curved Q_216 at zero free parameters, or
  contrasts Sym^2((L R)^n) multiplicative condition numbers against bidirectional Cesaro top-eigenvalue degeneracy
- what would make it fail: |Fix_{O_{3^k}}(C)| != 3 for any k >= 3, any off-diagonal entry of (7 I - W_6)^(-1) violating 0 < G_{x, p_0} <=
  (6/7)^dist(x, p_0), non-zero flat chiral vorticity on O_27 or O_81, vanishing curved chiral vorticity on Q_216, bidirectional Cesaro
  failing top-eigenvalue multiplicity 2, or U(3) x U(|B|) scrambling drift >= 10^(-60); standalone c94_control.py verifies flat O_27 chiral
  vorticity vanishes (c_1 == c_2 == -28743/19391) and boundary-bulk vertex swapping breaks 3x3 Schur trace invariance, exiting 1
