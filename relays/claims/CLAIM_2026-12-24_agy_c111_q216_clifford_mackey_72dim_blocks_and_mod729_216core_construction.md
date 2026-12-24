# CLAIM CARD — Explicit construction of the 216-point quotient Q_216 = O_243 / K_27, nine 72-dimensional Clifford-Mackey blocks B_{m, c_2} with canonical basis (K_p, L^12), active block B_{0, 1}^act with Y_a and C_sym, and the mod-729 [34992, 17280, 216] split and 216-dimensional C-fixed core (M51 shared construction for Q0077, Q0102, Q0127, Q0135) (0 of 19)

- card id: new
- seat code: fam3-v1-high-01
- seat, branch, commit: fam3-v1-high-01, agy/cusp-action-2026-11-20, 6b62e9de3237e92b826eef1995b0269353e6d6d8
- kind: theorem
- touches: P-630, P-882
- effect: conditions — P-630 and P-882 (constructs explicitly the shared M51 finite-group and Clifford-Mackey objects unblocking
  Q0077, Q0102, Q0127, and Q0135: proves on O_{3^k} = <L, R> . (3, 3, 3) mod 3^k (|O_9| = 8, |O_27| = 72, |O_243| = 5832, |G_3| =
  216, |G_5| = 52488) that H_5 = Stab_{G_5}(3, 3, 3) = <C> x <K_p> ~= Z_3 x Z_3 with K_p = K_cusp^(-3) o (L^4 o R^(-4))^9 fixing
  (3, 3, 3) and mapping (3, 3, 6) to (165, 84, 6) mod 243, A_243 = ker(G_5 -> G_3) has order 243 (abelian), and K_27 = [C, A_243]
  has order 27, is normal in G_5, contains A_243^3, and acts freely on O_243 to give Q_216 = O_243 / K_27 (216 points) with
  |G_5 / K_27| = 1944 and A_243 / K_27 = <K_p K_27> x <L^12 K_27> ~= Z_3 x Z_3 (where K_cusp^3 == (L R)^3 == K_p^(-1) mod K_27,
  R^12 == (L^4 R^(-4))^3 == L^(-12) mod K_27, L^12 is central in G_5 / K_27, and L K_p L^(-1) == R K_p R^(-1) == K_p^(-1) mod K_27);
  proves that the principal Z_3-bundle T_648 = (G_5 / K_27) / <C> -> Q_216 = (G_5 / K_27) / (<C> x <K_p>) (dim 648 = 3 * 216 =
  9 * 72, assembling the three 216-dim K_27-invariant line bundles B_{0, m}^{K_27} = Ind_{H_5 K_27 / K_27}^{G_5 / K_27}(psi_{0, m})
  over Q_216 for m in {0, 1, 2}) decomposes under the commuting right action of A_243 / K_27 = <K_p> x <L^12> into nine 72-dimensional
  unitary Clifford-Mackey blocks B_{m, c_2} = Ind_{(A_243 / K_27) x <C>}^{G_5 / K_27}(eta_{0, m, c_2}) indexed by (m, c_2) in (Z / 3 Z)^2
  (eta_{0, m, c_2}(K_p^b (L^12)^d C^a) = omega^(m b + c_2 d)), with explicit 72 x 72 Z[omega] unitary holonomy matrices for
  {L, R, L^(-1), R^(-1), X, X^(-1), C, K_cusp, K_cusp^(-1)} proved gauge-invariant under transversal shifts and splitting into C-sector
  dimensions [26, 23, 23] iff m + c_2 == 0 mod 3 (blocks (0, 0), (1, 2), (2, 1)) and [24, 24, 24] on the other 6 blocks; isolates the
  canonical active block B_{0, 1}^act := B_{1, 2} (unique [26, 23, 23] summand inside B_{0, 1}^{K_27}, selected coordinate-freely by
  eta(K_p) = omega and eta(K_p L^12) = 1), constructs C_sym(w) = sum_{r=0}^2 C^r w C^(-r), W_+^(C) = L + X + R^(-1), W_-^(C) = R +
  L^(-1) + X^(-1), K_cusp^(C) = C_sym(K_cusp), Y_1 = W_+^(C) + K_cusp^(C), Y_2 = W_-^(C) + K_cusp^(C), H_a = Y_a Y_a^dag, and K_skew =
  (2 omega + 1)[H_1, H_2], proving tr(H_1|_q) = tr(H_2|_q) = [165, 138, 129], tr(K_skew|_q^2) = [0, 55404, 43740], and tr(K_skew|_q^3)
  = [0, -839808, 308367] (net -531441 = -3^12 vs +3^12 on B_{0, 2}^act = B_{2, 1}, 0 on flat m = 0, and net 0 on inactive curved
  blocks); and proves at k = 6 (mod 729, |O_729| = 52488, |G_6| = 114791256, |H_6| = 2187, |[H_6, H_6]| = 27, H_6^{ab} ~= [3, 3, 9],
  [A_6, A_6] <= [C, Z(A_6)], A_6 / <[A_6, A_6], [C, A_6]> ~= [3, 3, 9] surjecting 3-to-1 onto 27 stabilizer restrictions) that every
  one of the 81 rank-1 native bundles Ind_{H_6}^{G_6}(chi) splits into [34992, 17280, 216] (Heisenberg C-free, abelian 1D C-free,
  216-dim C-fixed core of summed dims [74, 71, 71] at j = 0, with three 72-dim summands splitting [23, 24, 25] across all 54 ninth-root
  bundles vs [[23, 23, 26], [24, 24, 24], [24, 24, 24]] across all 27 order-<=3 bundles))
- scope: frame: no frame (3-adic Markoff congruence orbits O_{3^k} at k = 2, 3, 5, 6 and their finite Clifford-Mackey bundles); object:
  quotient Q_216 = O_243 / K_27, principal bundle T_648 = (G_5 / K_27) / <C>, nine 72-dim blocks B_{m, c_2}, active block B_{0, 1}^act
  with Y_1, Y_2, C_sym, H_a, K_skew, and mod-729 81-bundle split [34992, 17280, 216] with 216-dim C-fixed core; reach: class;
  hypotheses: 100% exact integer, Z[omega], permutation, and Smith-normal-form arithmetic in stdlib and sympy (0 AST float/complex/
  lambda literals, 0 JSON floats, strictly 0 of 19)
- identifications: none
- definitions: On (Z / 3^k Z)^3, O_{3^k} = <L, R> . (3, 3, 3) under L(x, y, z) = (x, z, x z - y), R(x, y, z) = (z, y, y z - x),
  L^(-1)(x, y, z) = (x, x y - z, y), R^(-1)(x, y, z) = (x y - z, y, x), C = R^(-1) o L : (x, y, z) -> (y, z, x), X = C o L o C^(-1),
  and K_cusp = R^(-1) o L^(-1) o R o L (with [a, b] = a o b o a^(-1) o b^(-1)); G_k = <L, R> <= Sym(O_{3^k}) and H_k =
  Stab_{G_k}(3, 3, 3). At k = 5 (mod 243), K_p = K_cusp^(-3) o (L^4 o R^(-4))^9 satisfies H_5 = <C> x <K_p> ~= Z_3 x Z_3 (order 9);
  A_243 = ker(G_5 -> G_3) has order 243 and K_27 = [C, A_243] (order 27, normal in G_5, acting freely on O_243) defines Q_216 =
  O_243 / K_27 (size 216, stabilizer H_5 K_27 / K_27 of order 9 in G_5 / K_27 of order 1944). Because [C, A_243] = K_27, the quotient
  A_243 / K_27 = <K_p K_27> x <L^12 K_27> ~= Z_3 x Z_3 commutes with C in G_5 / K_27 (with L^12 central in G_5 / K_27 and L K_p L^(-1)
  == R K_p R^(-1) == K_p^(-1) mod K_27). What (m, c_2) in {0, 1, 2}^2 index: the 9 characters eta_{m, c_2}(K_p^b (L^12)^d) =
  omega^(m b + c_2 d) of A_243 / K_27 (omega = exp(2 pi i / 3)), extended by omega^j on <C> (j = 0 for B_{m, c_2}, general j in
  {0, 1, 2} for B_{j, m}). How Q_216 carries nine 72-dim summands: T_648 = (G_5 / K_27) / <C> is a 3-sheeted principal <K_p>-bundle over
  Q_216 = (G_5 / K_27) / (<C> x <K_p>) whose l^2(T_648) = bigoplus_{m=0}^2 B_{0, m}^{K_27} (three 216-dim line bundles over Q_216 for
  K_p-charge m) splits under the commuting right action of <K_p> x <L^12> on T_648 into nine orthogonal 72-dim G_5-summands B_{m, c_2}
  = Ind_{(A_243 / K_27) x <C>}^{G_5 / K_27}(eta_{0, m, c_2}). Which holonomies act on B_{m, c_2}: fix any transversal {t_u : u in O_27}
  of (A_243 rtimes <C>) in G_5 (t_u(3, 3, 3) == u mod 27); for each g in {L, R, L^(-1), R^(-1), X, X^(-1), C, K_cusp, K_cusp^(-1)} and
  u in O_27, write g o t_u = t_{g(u)} o k o K_p^(b(g, u)) o (L^12)^(d(g, u)) o C^(a(g, u)) (k in K_27) and act on basis e_u by
  rho_{m, c_2}(g) e_u = omega^(m b(g, u) + c_2 d(g, u)) e_{g(u)} (transversal change acts by diagonal omega-gauge conjugation). On
  B_{m, c_2}, Pi_q = (1/3)(I + omega^(-q) C + omega^(-2 q) C^2) (q in {0, 1, 2}), C_sym(w) = sum_{r=0}^2 C^r w C^(-r), W_+^(C) = L + X
  + R^(-1), W_-^(C) = R + L^(-1) + X^(-1), K_cusp^(C) = C_sym(K_cusp), Y_1 = W_+^(C) + K_cusp^(C), Y_2 = W_-^(C) + K_cusp^(C), H_a =
  Y_a Y_a^dag, and K_skew = (2 omega + 1)[H_1, H_2]; the canonical active block is B_{0, 1}^act := B_{1, 2} (unique [26, 23, 23] block
  in B_{0, 1}^{K_27}, selected coordinate-freely by eta(K_p) = omega, eta(K_p L^12) = 1). At k = 6 (mod 729), L_6 = ker(G_6 -> G_5) ~=
  F_3^7, A_6 = ker(G_6 -> G_3) (order 531441), H_6 = Stab_{G_6}(3, 3, 3) (order 2187); for each chi in Hom(H_6^{ab}, C^x) (81 chars),
  [A_6, A_6] <= [C, Z(A_6)] forces all 34992 [A_6, A_6]-ramified Heisenberg dims to be C-free, 240 of 243 extending 1D A_6^{ab}-chars
  give 17280 C-free dims, and the 3 C-fixed extensions in Dual(A_6 / <[A_6, A_6], [C, A_6]>) induce three 72-dim summands forming the
  216-dim C-fixed core. The 4 decisive lines report E1 (|O243|, |A243|, |K27|, |Q216|, |G5/K27|, Kp_336), E2 (count 9, dim 72, active
  coords [[0, 0], [1, 2], [2, 1]], unit_rel_ok, gauge_ok), E3 (coord [1, 2], tr_H1, tr_Kskew2, tr_Kskew3, net_m1_m2), and E4 (H6,
  split [34992, 17280, 216], j0_core [74, 71, 71], bundles_le3_vs_9 [27, 54]).
- imports: none
- premises on main: B2004, B2006, B2007, B2008, B2009, B2010, B2011, B2014, P-630, P-882
- decisive script: relays/agy_2026-12-24_c111/c111_q216_clifford_mackey_and_mod729_core_producer.py,
  SHA-256 c0f2d1d421044a18, depends on the standard library and sympy, run as
  python3 relays/agy_2026-12-24_c111/c111_q216_clifford_mackey_and_mod729_core_producer.py,
  output SHA-256 47d432f4330b9a92
- decisive lines: 4 lines marked "DECISIVE:", SHA-256 47d432f4330b9a92
- failing control: python3 relays/agy_2026-12-24_c111/c111_control.py
- second computation: fam3-v1-high-01 disjoint cold-room countercheck relays/agy_2026-12-24_c111/c111_countercheck.py
  (SHA-256 76f7d107ffc17317, stdout SHA-256 1c31bb4dfc9b1ac6, JSON output SHA-256 050cc34bebf3b887, zero shared
  imports and zero echoed producer booleans, using scaled coordinates a_i = x_i / 3 mod 3^(k - 1) seeded from (1, 1, 2), constructing
  the ambient 648-point right-coset Stiefel torsor T_648 = G_5 / (K_27 * <C>) directly on O_243^2 without any Schreier transversal or
  holonomy table, verifying right-action commutation of K_p and L^12, L^12 centrality, and L/R inversion of K_p mod K_27, extracting
  all 9 blocks' C-sector dims and exact Z[omega] traces of H_1, H_2, K_skew, K_skew^2, K_skew^3 via ambient 648-dim Fourier traces
  (zero 72-dim matrices), and independently verifying O_729 via disjoint G_4 (order 1944) Schreier expansion + SymPy Smith normal form
  for H_6^{ab}, A_6^{ab}, [A_6, A_6] <= [C, Z(A_6)], and all 81 C-fixed core bundles giving [34992, 17280, 216], [74, 71, 71], and
  [27, 54] with 0 discrepancies and 4/4 RPF gates)
- already on main?: git grep sweep for "Q_216|B_\{0, 1\}\^act|34992|17280" on origin/main (c44f33ee8) returns 0 hits: filed per M51
  as the single standalone construction card defining (m, c_2), Q_216, the nine 72-dim Clifford-Mackey blocks and their holonomies,
  B_{0, 1}^act with Y_a and C_sym, and the mod-729 [34992, 17280, 216] split and 216-dim C-fixed core, on which Q0077, Q0102, Q0127,
  and Q0135 will be refiled once assigned a queue id
- what would make it fail: |Q_216| != 216, K_27 not normal in G_5 or not free on O_243, |A_243 / K_27| != 9, any generator failing
  unitarity or group relations or gauge invariance on B_{m, c_2}, active [26, 23, 23] coords != [[0, 0], [1, 2], [2, 1]], B_{1, 2}
  traces differing from tr(H_1|_q) = [165, 138, 129], tr(K_skew|_q^2) = [0, 55404, 43740], tr(K_skew|_q^3) = [0, -839808, 308367], or
  mod-729 split differing from [34992, 17280, 216] or j0_core differing from [74, 71, 71]; standalone pure-stdlib 3-fault
  c111_control.py confirms collinear <K_p, K_cusp^3> mod K_27 collapses order 9 -> 3, flat B_{0, 0} collapses K_skew -> 0, and inactive
  B_{1, 0} collapses net tr(K_skew^3) -> 0 != -3^12, exiting 1
