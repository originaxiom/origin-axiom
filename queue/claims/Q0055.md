# CLAIM CARD — Mod-243 Hensel stabilizer curvature and native bundle chiral splitting (B2008/B2009/B2010), exact Clifford-Mackey 72-dimensional K_27 origin (B2004/B2006/B2007), mod-3125 5-adic cusp spectral freezing (B1996/B1998), and smooth Hensel p^2-sheet prime trichotomy (B1998) (0 of 19)

- card id: new
- seat code: fam3-v1-high-01
- seat, branch, commit: fam3-v1-high-01, agy/cusp-action-2026-11-20, 39885513448f21203ef36ae15cf1a2225c8bdc7d
- kind: theorem
- touches: P-374, P-630, P-882
- effect: conditions — P-374, P-630, and P-882 (proves on (3, 3, 3)'s 3-adic <L, R>-orbit O_{3^k} that while C lies in <L, R> already at
  k = 3 and the basepoint stabilizer H_k = Stab_{G_k}(3, 3, 3) equals <C> of order 3 at k = 3 and k = 4 (giving |G_3| = 216 on 72 points
  and |G_4| = 1944 on 648 points, where each native bundle Ind_{<C>}^{G_k}(psi_j) carries the single exceptional polynomial x(x^2 - 9) in
  sector q = j and [1, 1] on the other two C-sectors after dividing q = 0 by 2), at k = 5 (mod 243, 5832 points, |G_5| = 52488) H_5 jumps
  to <C> x <K_p> ~= Z_3 x Z_3 of order 9 where K_p is the unique generator of ker(G_5 -> G_4) cap H_5 satisfying K_p(3, 3, 6) = (165, 84, 6)
  mod 243, fixing 972 points and obeying tau C tau = C^(-1) and tau K_p tau = K_p^(-1), splitting Ind_{<C>}^{G_5}(psi_j) into 3 rank-1 native
  bundles B_{j, m} = Ind_{H_5}^{G_5}(psi_{j, m}) (m in {0, 1, 2}) on all 6 of which with m != 0 and zero outside phase the six-move operator
  W_6 = L + R + L^(-1) + R^(-1) + X + X^(-1) (with q = 0 divided by 2) shares a 1939-mode core across all three C-sectors above which sector
  q = j carries M_0(x) = x(x^2 - 3)(x^2 - 6)^2, sector q = (j + m) mod 3 carries M_+(x) = x^2(x^2 - 6), and sector q = (j - m) mod 3 carries
  M_-(x) = (x^2 - 3)^2 with gcd(M_+, M_-) = 1 (8 unmatched modes between the two 1943-dimensional sectors, verified directly on all 5832
  dimensions of B_{0, 1} via exact Eisenstein power-sum traces); proves via L = sigma C^(-1), R = sigma C, L^(-1) = C sigma, R^(-1) = C^(-1)
  sigma, X = C sigma C, X^(-1) = C^(-1) sigma C^(-1) with sigma^2 = id in G_5 (giving (1/2) Pi_0 W_6 Pi_0 = +3 Pi_0 sigma Pi_0 and
  Pi_q W_6 Pi_q = -3 Pi_q sigma Pi_q for q in {1, 2}) and A_243 = ker(G_5 -> G_3) <= ker(rho) (order 243, ~= Z_9 x Z_9 x Z_3, rho(sigma) = 3
  mod 6) that twisting by rho^(+-1) enforces exact eigenvalue equality across all 17 C-free G_3-orbits of dual(A_243) carrying nontrivial
  K_p-characters (5616 dimensions = 1872 core modes per sector), while among the 3 C-fixed size-2 orbits in dual(A_243 / A_243^3) (216
  dimensions) both the unique kernel-81 orbit (trivial on [G_5, A_243]) and the conjugate-m kernel-27 partner yield [24, 24, 24] with
  quotient [1, 1, 1], isolating all 15 chiral modes to one unique 72-dimensional block (dims [26, 23, 23], core 19) over G_5 / K_27 (order
  1944) that pulls back unchanged to every 3^k for k >= 5; proves for B1996 and B1998 at mod 3125 = 5^5 (75000 vertices) that O_3125 -> O_625
  is a regular Galois cover with Deck(O_3125 / O_625) ~= (Z / 5 Z)^2 (order 25, vs non-regular O_3125 -> O_125 of deck order 125 < 625) and
  that across all 6 order-5 cyclic subgroups H_slope of Deck(O_3125 / O_625) the sorted exact 16-step integer column-sum l^1 norms of
  5 * (W_+ Pi_line)^16 equal [43376, 46256, 46256, 51104, 51104, 238456], all strictly below 5 * (197 / 100)^16 < 5 * (1989420 / 10^6)^16;
  and proves for B1998 Open #3 that for every odd prime p >= 5 and k >= 3, non-vanishing gradient (2 a, 2 b, 2 c) != (0, 0, 0) mod p on
  S(F_p) forces constant Hensel fiber size p^2 on every Casimir sheet S_eta(Z / p^k Z) -> S_eta(Z / p^(k-1) Z), establishing the exact prime
  trichotomy of X_{-2} across p = 2, p = 3, and p >= 5)
- scope: frame: no frame (3-adic Markoff orbits O_{3^k} at k = 3, 4, 5, 6, 5-adic cusp cover O_3125 -> O_625, and p-adic cusp neighbourhoods
  N_{p^k} across all primes); object: basepoint stabilizers H_k = Stab_{G_k}(3, 3, 3) with canonical generator K_p, rank-1 native bundles
  B_{j, m} = Ind_{H_5}^{G_5}(psi_{j, m}), six-move operator W_6 across C-charge sectors q in {0, 1, 2}, normal abelian kernel A_243 and
  quotient G_5 / K_27, regular deck group Deck(O_3125 / O_625) of W_+ = P_L + P_R, and Casimir sheet towers S_eta(Z / p^k Z); reach: class;
  hypotheses: 100% exact integer, rational, polynomial, group, Eisenstein, and DomainMatrix arithmetic in stdlib, sympy, and mpmath (0 AST
  float/complex literals, 0 JSON floats, 0 BOTH-LITERAL comparisons, strictly 0 of 19)
- identifications: none
- definitions: On X_{-2} : x^2 + y^2 + z^2 - x y z = 0 mod N, the moves are L(x, y, z) = (x, z, x z - y), R(x, y, z) = (z, y, y z - x),
  L^(-1)(x, y, z) = (x, x y - z, y), R^(-1)(x, y, z) = (x y - z, y, x), C(x, y, z) = (y, z, x), X = C o L o C^(-1), X^(-1) = C^(-1) o R o C,
  sigma = R o C^(-1), and mirror swap tau(x, y, z) = (y, x, z). Here O_{3^k} is the <L, R>-orbit of (3, 3, 3) mod 3^k, G_k = <L, R> acting on
  O_{3^k}, and H_k = Stab_{G_k}(3, 3, 3). At k = 5 (mod 243), K_p denotes the unique generator of ker(G_5 -> G_4) cap H_5 (order 3, H_5 =
  <C> x <K_p> ~= Z_3 x Z_3) satisfying K_p(3, 3, 6) = (165, 84, 6) mod 243 (its inverse maps (3, 3, 6) to (84, 165, 6)), omega =
  exp(2 pi i / 3), psi_{j, m}(C^a K_p^b) = omega^(j a + m b) for j, m in {0, 1, 2}, and B_{j, m} = Ind_{H_5}^{G_5}(psi_{j, m}) realized via
  coset representatives t_v in G_5 (t_v(3, 3, 3) = v) by g(e_v) = psi_{j, m}(t_{g(v)}^(-1) o g o t_v) e_{g(v)}, with six-move sum
  W_6 = L + R + L^(-1) + R^(-1) + X + X^(-1) and C-charge projectors Pi_q = (1/3)(I + omega^(-q) C + omega^(-2 q) C^2) (q in {0, 1, 2}).
  Dividing W_6|_{q=0} by 2 yields monic rational characteristic polynomials P_0(x) = det(x I - (1/2) W_6|_{q=0}), P_1(x) = det(x I - W_6|_{q=1}),
  and P_2(x) = det(x I - W_6|_{q=2}) with common core gcd(P_0, P_1, P_2) and chiral quotients M_0(x) = x(x^2 - 3)(x^2 - 6)^2, M_+(x) =
  x^2(x^2 - 6), and M_-(x) = (x^2 - 3)^2; E1_mod243_H5_Kp336_core_and_chiral_degrees records [[3, 3, 9], [165, 84, 6], 1939, [7, 4, 4],
  e1_holds] giving [|H_3|, |H_4|, |H_5|], K_p(3, 3, 6) = [165, 84, 6], common core degree 1939 across all 6 curved bundles (j in {0, 1, 2},
  m in {1, 2}), [deg M_0, deg M_+, deg M_-] = [7, 4, 4], and conjunction e1_holds (including |O_{3^k}| = [72, 648, 5832], |G_k| =
  [216, 1944, 52488], sigma^2 = id and L = sigma C^(-1), R = sigma C, L^(-1) = C sigma, R^(-1) = C^(-1) sigma, X = C sigma C, X^(-1) =
  C^(-1) sigma C^(-1) in G_5, uncurved m = 0 quotient [x(x^2 - 9), 1, 1], K_p fixing 972 points and trivial mod 81, tau C tau = C^(-1),
  tau K_p tau = K_p^(-1), gcd(M_+, M_-) = 1, unquotiented 5832-dimensional power-sum traces Tr_q(W_6^r) for r = 0..8 on B_{0, 1}, and exact
  ordered assignment q = j -> M_0, q = (j + m) mod 3 -> M_+, q = (j - m) mod 3 -> M_- on all 6 curved bundles). With A_243 = ker(G_5 -> G_3) ~=
  Z_9 x Z_9 x Z_3 (order 243), dual(A_243) = Hom(A_243, C^x), order-6 modular character rho : G_5 -> G_3 -> Z / 6 Z (A_243 <= ker(rho),
  rho(L) = 1, rho(R) = 5, rho(C) = 2, rho(sigma) = 3 mod 6), and K_27 subset A_243 the common index-9 normal kernel (order 27) of the two
  kernel-27 C-fixed size-2 dual orbits in dual(A_243 / A_243^3) (complementing the unique kernel-81 C-fixed size-2 dual orbit trivial on
  [G_5, A_243]), E2_A243_clifford_cfree_dims_and_K27_block records [[17, 3], 5616, [26, 23, 23], e2_holds] giving [C-free orbit count,
  C-fixed orbit count] among the 20 G_3-orbits carrying m = 1 characters, the 5616 rho^(+-1)-twisted paired dimensions (1872 per sector),
  the [q = 0, q = 1, q = 2] dimensions [26, 23, 23] of the active 72-dimensional K_27 block (core degree 19), and conjunction e2_holds. In
  scaled 5-adic cusp coordinates (a, b, c) = (x/5, y/5, z/5) mod 5^(k-1) on O_{5^k} generated from (0, 1, 7) under L_sc(a, b, c) =
  (a, c, 5 a c - b) and R_sc(a, b, c) = (c, b, 5 b c - a) with W_+ = P_{L_sc} + P_{R_sc} and regular deck group Deck(O_3125 / O_625) =
  Aut_{<L, R>}(O_3125 / O_625) ~= (Z / 5 Z)^2 (order 25), H_slope ranges over the 6 order-5 cyclic subgroups of Deck(O_3125 / O_625), J_fib5
  is the block-diagonal all-ones 5x5 fiber-sum operator on each 5-element fiber of O_3125 / H_slope -> O_625 (15000 -> 3000), and Pi_line =
  I - (1/5) J_fib5 is the fiber-zero projector; E3_mod3125_deck_orders_and_sorted_step16_5x_norms records [[125, 25],
  [43376, 46256, 46256, 51104, 51104, 238456], e3_holds] giving [|Deck(O_3125 / O_125)|, |Deck(O_3125 / O_625)|], the sorted exact integer
  column-sum l^1 norms of 5 * (W_+ Pi_line)^16 across all 6 cyclic subgroups H_slope, and e3_holds asserting 238456 / 5 < (197 / 100)^16 <
  (1989420 / 10^6)^16. For odd primes p >= 5 and k >= 2, S_eta(Z / p^k Z) = {(a, b, c) in (Z / p^(k-1) Z)^3 : (a, b, c) != (0, 0, 0) mod p,
  a^2 + b^2 + c^2 - p a b c = eta p^(k-2) mod p^(k-1)}, with base conic S(F_p) = S_0(Z / p^2 Z) = {(a, b, c) in F_p^3 \ {(0, 0, 0)} :
  a^2 + b^2 + c^2 = 0}; E4_hensel_sheets_prime_trichotomy_and_controls records [[[24, 600], [48, 2352], [120, 14520]], [0, 8], 5, 5, all_hold]
  giving [|S(F_p)|, |S_0(Z / p^3 Z)|] = [|S(F_p)|, p^2 |S(F_p)|] for p = 5, 7, 11, [primitive mod-4 lifts at p = 2, primitive mod-3 roots at
  p = 3] = [0, 8], [5, 5] data-coupled planted-fault controls caught (PF1: m = 0 bundle fails to split q = 1 from q = 2; PF2: |H_5| == 3
  falsified against computed stabilizer_orders; PF3: swapped [M_-, M_+] falsified against computed j0_m1_quotient_polys_str[1:3] and r = 4
  trace diff 36; PF4: |Deck(O_3125 / O_125)| == 625 and cap 19 / 10 falsified against computed deck order and top norm; PF5: nonzero mod-2
  gradient count == 0 at p = 2), and overall conjunction all_hold.
- imports: none
- premises on main: B1986, B1996, B1997, B1998, B2004, B2006, B2007, B2008, B2009, B2010, P-374, P-630, P-882
- decisive script: relays/agy_2026-11-28_c75/c75_mod243_curved_bundles_chiral_markers_mod3125_freezing_and_prime_trichotomy_producer.py,
  SHA-256 c2d951deaf3ba173, depends on the standard library and sympy, run as
  python3 relays/agy_2026-11-28_c75/c75_mod243_curved_bundles_chiral_markers_mod3125_freezing_and_prime_trichotomy_producer.py,
  output SHA-256 038b1fe331e921c2
- decisive lines: 4 lines marked "DECISIVE:", SHA-256 038b1fe331e921c2
- failing control: python3 relays/agy_2026-11-28_c75/c75_control.py
- second computation: fam3-v1-high-01 disjoint cold-room countercheck relays/agy_2026-11-28_c75/c75_countercheck.py
  (SHA-256 b09e8c7e893dc708, JSON output SHA-256 2966f0e5fba321b3, zero shared imports, canonical pinning K_p(3, 3, 6) = (165, 84, 6) mod 243
  with zero post-hoc sign fitting, direct unquotiented 5832-dimensional bundle construction on O_243 via BFS word-tree holonomy at point 1 and
  meet-in-the-middle exact Eisenstein power-sum traces Tr_q(W_6^r) up to r = 8 confirming ordered [M_0, M_+, M_-] across all 6 curved bundles,
  2-point regular-pair construction of G_5 and A_243 with exact 216x216 Eisenstein projector-Newton characteristic polynomials, exact rational
  Eisenstein Householder unitary basis-scrambling invariance U M_q U^dagger in U(216, Q(omega)), and pullback verification from mod 729 = 3^6
  (52488 orbit points), disjoint seed (1, 0, 7) 32-bit pullback SWAR norms on O_3125 plus 50-digit mpmath 32-step spectral rate check
  (< 197 / 100), and smooth Hensel sheet verification extended to p = 13 ([168, 28392]), agrees with 0 discrepancies and 5/5 data-coupled
  referee controls caught)
- already on main?: topic_sweep.py "H_5.*order 9.*bundle|x\^2 - 6.*x\^2 - 3|mod 3125|75000|Hensel.*sheet" on origin/main (ad299caae): B2008 proved
  mirror locking of charged sectors on plain finite orbits, and B2009 and B2010 noted |S| = 9 at mod 243 on the plain permutation representation
  Ind_S^G(1) while leaving non-trivial stabilizer characters psi_{j, m} (m != 0), their curved rank-1 bundles B_{j, m}, and the 72-dimensional
  K_27 chiral polynomial triplet [x(x^2 - 3)(x^2 - 6)^2, x^2(x^2 - 6), (x^2 - 3)^2] unconstructed; B1996 stopped its 5-tower spectral census at
  mod 625 (3000 points) without testing mod 3125 (75000 points) or proving 5-adic spectral freezing across Deck(O_3125 / O_625) ~= (Z / 5 Z)^2;
  and B1998 explicitly left an explanation of why all odd primes >= 5 grow smoothly by p^2 per sheet vs p = 2 and p = 3 open (#3)
- what would make it fail: |H_5| != 9 or K_p(3, 3, 6) != (165, 84, 6) mod 243, or any curved bundle B_{j, m} (m in {1, 2}) failing common core
  degree 1939 or ordered quotients q = j -> M_0, q = (j + m) mod 3 -> M_+, q = (j - m) mod 3 -> M_- at zero outside phase, or fewer than 17
  G_3-orbits (5616 dims) being C-free, or the K_27 block failing dims [26, 23, 23] or core 19, or |Deck(O_3125 / O_625)| != 25, or sorted
  mod-3125 norms != [43376, 46256, 46256, 51104, 51104, 238456] or >= 5 * (197 / 100)^16, or any odd prime p in {5, 7, 11} failing exact p^2
  sheet fiber count, or < 5/5 controls caught or exit-1 control failing
