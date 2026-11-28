# CLAIM CARD — Mod-243 Hensel stabilizer curvature and native bundle chiral splitting (B2008/B2009/B2010), exact Clifford-Mackey 72-dimensional K_27 origin (B2006/B2007), mod-3125 5-adic cusp spectral freezing (B1996/B1998), and smooth Hensel p^2-sheet prime trichotomy (B1998) (0 of 19)

- card id: new
- seat code: fam3-v1-high-01
- seat, branch, commit: fam3-v1-high-01, agy/cusp-action-2026-11-20, d0a3f7f2a8473b3489f16d367bffb23037e6583c
- kind: theorem
- touches: P-374, P-630, P-882
- effect: conditions — P-374, P-630, and P-882 (proves on (3, 3, 3)'s 3-adic <L, R>-orbit O_{3^k} that while C lies in <L, R> already at
  k = 3 and the basepoint stabilizer H_k = Stab_{G_k}(3, 3, 3) equals <C> of order 3 at k = 3 and k = 4 (giving |G_3| = 216 on 72 points
  and |G_4| = 1944 on 648 points, where each native bundle Ind_{<C>}^{G_k}(psi_j) carries the single exceptional polynomial x(x^2 - 9) in
  sector q = j and [1, 1] on the other two C-sectors after dividing q = 0 by 2), at k = 5 (mod 243, 5832 points, |G_5| = 52488) H_5 jumps
  to <C> x <K_p> ~= Z_3 x Z_3 of order 9 with K_p in ker(G_5 -> G_4) cap H_5 fixing 972 points and satisfying tau C tau = C^(-1) and
  tau K_p tau = K_p^(-1), splitting Ind_{<C>}^{G_5}(psi_j) into 3 rank-1 native bundles B_{j, m} = Ind_{H_5}^{G_5}(psi_{j, m}) (m in
  {0, 1, 2}) on all 6 of which with m != 0 and zero outside phase the six-move operator W_6 = L + R + L^(-1) + R^(-1) + X + X^(-1) (with
  q = 0 divided by 2) shares a 1939-mode core across all three C-sectors above which sector q = j carries M_0(x) = x(x^2 - 3)(x^2 - 6)^2,
  sector q = (j + m) mod 3 carries M_+(x) = x^2(x^2 - 6), and sector q = (j - m) mod 3 carries M_-(x) = (x^2 - 3)^2 with gcd(M_+, M_-) = 1
  (8 unmatched modes between the two 1943-dimensional sectors); proves via Clifford theory on A_243 = ker(G_5 -> G_3) ~= Z_9 x Z_9 x Z_3
  (order 243) that 17 of the 20 G_3-orbits carrying nontrivial K_p-characters (5616 dimensions) have 0 C-fixed characters so sector
  multiplicities satisfy m_0 = m_1 = m_2 identically (1872 core modes per sector), and among the 3 C-fixed size-2 orbits in
  dual(A_243 / A_243^3) (216 dimensions) both [(0, 0, 1), (0, 0, 2)] and the conjugate-m partner yield [24, 24, 24] with quotient [1, 1, 1],
  isolating all 15 chiral modes to one unique 72-dimensional block (dims [26, 23, 23], core 19) over G_5 / K_27 (order 1944) that pulls back
  unchanged to every 3^k for k >= 5; proves for B1996 and B1998 at mod 3125 = 5^5 (75000 vertices) that O_3125 -> O_625 is a regular Galois
  cover with Deck(O_3125 / O_625) ~= (Z / 5 Z)^2 (order 25, vs non-regular O_3125 -> O_125 of deck order 125 < 625) and that across all 6
  cyclic lines of dual((Z / 5 Z)^2) the exact 16-step integer column-sum l^1 norms of 5 * (W_+ Pi_line)^16 equal
  [51104, 238456, 46256, 43376, 46256, 51104], all strictly below 5 * (197 / 100)^16 < 5 * (1989420 / 10^6)^16 so none of the 72000 new
  dimensions at mod 3125 exceeds mod 625's twenty-fifth-root Chebyshev decay root; and proves for B1998 Open #3 that for every odd prime
  p >= 5 and k >= 3, non-vanishing gradient (2 a, 2 b, 2 c) != (0, 0, 0) mod p on primitive cusp triples forces constant Hensel fiber size
  p^2 on every Casimir sheet S_eta(Z / p^k Z) -> S_eta(Z / p^(k-1) Z), establishing the exact prime trichotomy of X_{-2} across p = 2, p = 3,
  and p >= 5)
- scope: frame: no frame (3-adic Markoff orbits O_{3^k} at k = 3, 4, 5, 6, 5-adic cusp cover O_3125 -> O_625, and p-adic cusp neighbourhoods
  N_{p^k} across all primes); object: basepoint stabilizers H_k = Stab_{G_k}(3, 3, 3), rank-1 native bundles B_{j, m} = Ind_{H_5}^{G_5}(psi_{j, m}),
  six-move operator W_6 across C-charge sectors q in {0, 1, 2}, normal abelian kernel A_243 = ker(G_5 -> G_3) and quotient G_5 / K_27,
  regular deck group Deck(O_3125 / O_625) of W_+ = P_L + P_R, and Casimir sheet towers S_eta(Z / p^k Z); reach: class; hypotheses: 100% exact
  integer, rational, polynomial, group, Eisenstein, and DomainMatrix arithmetic in stdlib, sympy, and mpmath (0 AST float/complex literals,
  0 JSON floats, strictly 0 of 19)
- identifications: none
- definitions: On X_{-2} : x^2 + y^2 + z^2 - x y z = 0 mod N, the moves are L(x, y, z) = (x, z, x z - y), R(x, y, z) = (z, y, y z - x),
  L^(-1)(x, y, z) = (x, x y - z, y), R^(-1)(x, y, z) = (x y - z, y, x), C(x, y, z) = (y, z, x), X = C o L o C^(-1), X^(-1) = C^(-1) o R o C,
  sigma = R o C^(-1), and mirror swap tau(x, y, z) = (y, x, z). Here O_{3^k} is the <L, R>-orbit of (3, 3, 3) mod 3^k, G_k = <L, R> acting on
  O_{3^k}, and H_k = Stab_{G_k}(3, 3, 3). At k = 5 (mod 243), K_p denotes a generator of ker(G_5 -> G_4) cap H_5 (order 3, H_5 = <C> x <K_p> ~=
  Z_3 x Z_3), omega = exp(2 pi i / 3), psi_{j, m}(C^a K_p^b) = omega^(j a + m b) for j, m in {0, 1, 2}, and B_{j, m} = Ind_{H_5}^{G_5}(psi_{j, m})
  realized via coset representatives t_v in G_5 (t_v(3, 3, 3) = v) by g(e_v) = psi_{j, m}(t_{g(v)}^(-1) o g o t_v) e_{g(v)}, with six-move sum
  W_6 = L + R + L^(-1) + R^(-1) + X + X^(-1) and C-charge projectors Pi_q = (1/3)(I + omega^(-q) C + omega^(-2 q) C^2) (q in {0, 1, 2}). Dividing
  W_6|_{q=0} by 2 yields monic rational characteristic polynomials P_0(x) = det(x I - (1/2) W_6|_{q=0}), P_1(x) = det(x I - W_6|_{q=1}), and
  P_2(x) = det(x I - W_6|_{q=2}) with common core gcd(P_0, P_1, P_2) and chiral quotients M_0(x) = x(x^2 - 3)(x^2 - 6)^2, M_+(x) = x^2(x^2 - 6),
  and M_-(x) = (x^2 - 3)^2; E1_mod243_H5_orders_core_and_chiral_degrees records [[3, 3, 9], 1939, [7, 4, 4], e1_holds] giving [|H_3|, |H_4|, |H_5|],
  the common core degree 1939 across all 6 curved bundles (j in {0, 1, 2}, m in {1, 2}), [deg M_0, deg M_+, deg M_-] = [7, 4, 4], and conjunction
  e1_holds (including |O_{3^k}| = [72, 648, 5832], |G_k| = [216, 1944, 52488], uncurved m = 0 quotient [x(x^2 - 9), 1, 1], K_p fixing 972 points
  and trivial mod 81, tau C tau = C^(-1), tau K_p tau = K_p^(-1), gcd(M_+, M_-) = 1, and exact quotient assignment q = j -> M_0, q = j + m -> M_+,
  q = j - m -> M_- on all 6 curved bundles). With A_243 = ker(G_5 -> G_3) ~= Z_9 x Z_9 x Z_3 (order 243), dual(A_243) = Hom(A_243, C^x), order-6
  modular character rho : G_3 -> Z / 6 Z (rho(C) in {2, 4}, rho(sigma) = 3), and K_27 subset A_243 the common index-9 normal kernel (order 27) of
  the two non-central C-fixed size-2 dual orbits in dual(A_243 / A_243^3), E2_A243_clifford_cfree_dims_and_K27_block records
  [[17, 3], 5616, [26, 23, 23], e2_holds] giving [C-free orbit count, C-fixed orbit count] among the 20 G_3-orbits carrying m = 1 characters, the
  5616 Clifford-paired dimensions (1872 per sector), the [q = 0, q = 1, q = 2] dimensions [26, 23, 23] of the active 72-dimensional K_27 block
  (core degree 19), and conjunction e2_holds. In scaled 5-adic cusp coordinates (a, b, c) = (x/5, y/5, z/5) mod 5^(k-1) on O_{5^k} generated from
  (0, 1, 7) under L_sc(a, b, c) = (a, c, 5 a c - b) and R_sc(a, b, c) = (c, b, 5 b c - a) with W_+ = P_{L_sc} + P_{R_sc}, regular deck group
  Deck(O_3125 / O_625) = Aut_{<L, R>}(O_3125 / O_625) ~= (Z / 5 Z)^2 (order 25), and fiber-zero projector Pi_line = I - (1/5) J_fib5 on each of
  the 6 cyclic 15000-vertex quotients O_3125 / H_slope, E3_mod3125_deck_orders_and_step16_5x_norms records
  [[125, 25], [51104, 238456, 46256, 43376, 46256, 51104], e3_holds] giving [|Deck(O_3125 / O_125)|, |Deck(O_3125 / O_625)|], the exact integer
  column-sum l^1 norms of 5 * (W_+ Pi_line)^16 across all 6 cyclic lines, and e3_holds asserting 238456 / 5 < (197 / 100)^16 < (1989420 / 10^6)^16.
  For odd primes p >= 5 and k >= 2, S_eta(Z / p^k Z) denotes primitive cusp triples (a, b, c) != (0, 0, 0) mod p in (Z / p^(k-1) Z)^3 satisfying
  a^2 + b^2 + c^2 - p a b c = eta p^(k-2) mod p^(k-1); E4_hensel_sheets_prime_trichotomy_and_controls records
  [[[24, 600], [48, 2352], [120, 14520]], [0, 8], 5, 5, all_hold] giving [|S(F_p)|, |S_0(Z / p^3 Z)|] = [|S(F_p)|, p^2 |S(F_p)|] for p = 5, 7, 11,
  [primitive mod-4 lifts at p = 2, primitive mod-3 roots at p = 3] = [0, 8], [5, 5] planted-fault controls caught (PF1: m = 0 bundle fails to split
  q = 1 from q = 2; PF2: |H_5| == 3 falsified at mod 243; PF3: swapping M_+ and M_- falsified; PF4: |Deck(O_3125 / O_125)| == 625 and cap 19 / 10
  falsified; PF5: mod-2 Hensel gradient vanishes identically), and overall conjunction all_hold.
- imports: none
- premises on main: B1986, B1996, B1997, B1998, B2004, B2006, B2007, B2008, B2009, B2010, P-374, P-630, P-882
- decisive script: relays/agy_2026-11-28_c74/c74_mod243_curved_bundles_chiral_markers_mod3125_freezing_and_prime_trichotomy_producer.py,
  SHA-256 1670897d426d82bf, depends on the standard library and sympy, run as
  python3 relays/agy_2026-11-28_c74/c74_mod243_curved_bundles_chiral_markers_mod3125_freezing_and_prime_trichotomy_producer.py,
  output SHA-256 5d04dd59b4e3f13c
- decisive lines: 4 lines marked "DECISIVE:", SHA-256 5d04dd59b4e3f13c
- failing control: python3 relays/agy_2026-11-28_c74/c74_control.py
- second computation: fam3-v1-high-01 disjoint cold-room countercheck relays/agy_2026-11-28_c74/c74_countercheck.py
  (SHA-256 a21635c6e9dd4b23, JSON output SHA-256 13785ea2e4c33e97, zero shared imports, direct unquotiented 5832-dimensional bundle construction
  on O_243 via BFS word-tree holonomy at point 1 and meet-in-the-middle exact Eisenstein power-sum traces Tr_q(W_6^r) up to r = 8 proving
  Tr_{q=0}((W_6 / 2)^r) - Tr_q(W_6^r) == p_r(M_0) - p_r(M_+-) directly on all 5832 states without Clifford theory, 2-point regular-pair
  construction of G_5 and A_243 with exact 216x216 Eisenstein projector-Newton characteristic polynomials, exact rational Eisenstein Householder
  unitary basis-scrambling invariance U M_q U^dagger in U(216, Q(omega)), and pullback verification from mod 729 = 3^6 (52488 orbit points),
  disjoint seed (1, 0, 7) 32-bit pullback SWAR norms on O_3125 plus 50-digit mpmath 32-step spectral rate check (< 197 / 100), and smooth Hensel
  sheet verification extended to p = 13 ([168, 28392]), agrees with 0 discrepancies and 5/5 referee controls caught)
- already on main?: topic_sweep.py "H_5.*order 9.*bundle|x\^2 - 6.*x\^2 - 3|mod 3125|75000|Hensel.*sheet" on origin/main (ad299caae): B2008 proved
  mirror locking of charged sectors on plain finite orbits, and B2009 and B2010 noted |S| = 9 at mod 243 on the plain permutation representation
  Ind_S^G(1) while leaving non-trivial stabilizer characters psi_{j, m} (m != 0), their curved rank-1 bundles B_{j, m}, and the 72-dimensional
  K_27 chiral polynomial triplet [x(x^2 - 3)(x^2 - 6)^2, x^2(x^2 - 6), (x^2 - 3)^2] unconstructed; B1996 stopped its 5-tower spectral census at
  mod 625 (3000 points) without testing mod 3125 (75000 points) or proving 5-adic spectral freezing across Deck(O_3125 / O_625) ~= (Z / 5 Z)^2;
  and B1998 explicitly left an explanation of why all odd primes >= 5 grow smoothly by p^2 per sheet vs p = 2 and p = 3 open (#3)
- what would make it fail: |H_5| != 9 or K_p failing triviality mod 81 or tau-inversion, or any curved bundle B_{j, m} (m in {1, 2}) failing
  common core degree 1939 or exact quotients [M_0, M_+, M_-] at zero outside phase, or fewer than 17 G_3-orbits (5616 dims) being C-free, or the
  K_27 block failing dims [26, 23, 23] or core 19, or |Deck(O_3125 / O_625)| != 25, or any of the 6 mod-3125 cyclic lines having 16-step norm
  >= (197 / 100)^16, or any odd prime p in {5, 7, 11} failing exact p^2 sheet fiber count, or < 5/5 controls caught or exit-1 control failing
