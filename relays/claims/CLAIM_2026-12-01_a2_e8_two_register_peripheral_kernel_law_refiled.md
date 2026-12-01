# CLAIM CARD — Universal E_8 (Ss(16)) two-register peripheral kernel-collapse theorem across all 480 F_5-bases of F_25 and all 160 commuting BD_5 pairs (0 of 19)

- card id: refiles Q0026
- seat code: fam3-v1-high-03
- seat, branch, commit: fam3-v1-high-03, agy-002/verify, 087131d2f2cdf5b915d255685ae59da4320d1433
- kind: theorem
- touches: P-876
- effect: supports — P-876 (proves the universal finite-group peripheral kernel-collapse law for one flat compact E_8
  adjoint via Spin(13) x Spin(3) -> Spin(16) -> Ss(16) subset E_8: across all 480 ordered F_5-bases of F_25 =
  F_5[d]/(d^2 - 2), the 64-weight Spin(13) lift has exact multiplicity histogram {2: 12, 3: 12, 4: 1}; across all 160
  commuting pairs (h_1, h_2) in BD_5 and all 3 non-trivial central signs alpha_Z in H^1(T^2; F_2) \ {0}, verified 100%
  invariant under 12 explicit SL(2, Z) peripheral basis-scrambling matrices, the 128-dim spinor peripheral adjoint
  kernel collapses 8 -> 0 across all 4 torus spin structures if and only if H_per = <h_1, h_2> is cyclic of order 4
  (C_4 = <r^a j>), whereas C_1 and C_2 leave 8 and C_5 and C_10 leave 4 or 6; and for H_per = C_4, letting v_0 be the
  unique nonzero kernel vector of beta_j in H_1(T^2, F_2) ~= F_2^2, the full 248 = 120 (exterior square of the 16) + 128 peripheral
  adjoint kernel collapses (8, 0) -> (0, 0) on alpha_Z and on both v_0-antiperiodic spin structures
  {sigma in H^1(T^2, F_2) : sigma(v_0) = 1} if and only if alpha_Z != beta_j in H^1(T^2, F_2), while alpha_Z == beta_j
  silences the 128 (0 across all 4 spin structures) and yields k_120 = (8, 4, 0, 0) on (0, beta_j, sigma_1, sigma_2);
  degenerate 1D F_5 cusp lattices yield 24 geometric spinor modes vs 0 under C_4)
- scope: frame: one flat compact E_8 adjoint via Spin(13) x Spin(3) -> Spin(16) -> Ss(16) subset E_8 (pure algebra,
  split from Q0026 into its own atomic card); object: exhaustive Z/20Z weight enumeration across all 480 ordered
  F_5-bases of F_25 and all 160 commuting pairs in BD_5 x 3 nontrivial alpha_Z in H^1(T^2, F_2) \ {0}; reach: general;
  hypotheses: exact integer F_25, BD_5, and Z/20Z phase arithmetic in the Python standard library only, 12-matrix
  SL(2, Z) peripheral basis-scrambling check, 2 planted controls plus standalone --control exit-1 check, zero AST
  float literals, strictly 0 of 19
- identifications: none
- definitions: Let F_25 = F_5[d]/(d^2 - 2) with Tr_{F_25/F_5}(a + b d) = 2 a mod 5. On the 13-dim even Weil module
  {0} union the 12 pairs {+-x} in F_25^*, a full-2D parabolic cusp lattice spanned by an ordered F_5-basis (v_1, v_2)
  of F_25 assigns weights (Tr(2 v_1 x^2), Tr(2 v_2 x^2)) mod 5 to {+-x} (0 on {0}); grouping opposite nonzero pairs
  into 6 real 2-planes of SO(13) gives the unique order-5 Spin(13) half-weights +-4*(3 w mod 5) mod 20 (64 weights
  w_64 in (Z/20Z)^2). Let BD_5 = <r, j | r^5 = 1, j^2 = -1, j r j^{-1} = r^{-1}> (order 20) act via 2 of Spin(3) and
  3 of SO(3): a commuting pair (h_1, h_2) in C_10 = <r, -1> with h_t = r^{a_t} j^{2 e_t} has Spin(3) weights
  (+-4 a_t + 10 e_t) mod 20 and SO(3) weights (0, +-8 a_t) mod 20; a commuting pair in C_4 = <r^a j> with h_t =
  (r^a j)^{p_t} has Spin(3) weights (5 p_t, 15 p_t) mod 20 and SO(3) weights (0, 10 p_t, 10 p_t) mod 20. Central
  geometric signs (s_1, s_2) in {+1, -1}^2 \ {(+1, +1)} define alpha_Z in H^1(T^2; F_2) \ {0} (adding 0 or 10 mod 20
  to the Spin(3) weights, 0 to the 16 = 13 + 3). In Ss(16) subset E_8, the 248 adjoint splits as 120 = Lambda^2(16)
  (pairwise sums of the 16 weights mod 20) plus 128 = 64 (x) 2 (sums w_64 + w_2 mod 20); a torus spin structure
  sigma in {(0, 0), (0, 10), (10, 0), (10, 10)} selects weights matching sigma mod 20. For H_per = C_4, beta_j in
  H^1(T^2; F_2) \ {0} maps curve c to 1 iff ord(rho_sh(c)) = 4; as a sublattice of Z^2, ker(beta_j) has index 2,
  while in H_1(T^2; F_2) ~= F_2^2 it has a unique nonzero kernel vector v_0, and the two v_0-antiperiodic spin
  structures are {sigma in H^1(T^2; F_2) : sigma(v_0) = 1}. Under SL(2, Z) peripheral basis change [[a,b],[c,d]],
  (v_1, v_2) transforms F_5-linearly, (s_1, s_2) multiplicatively mod 2, and (h_1, h_2) by (h_1^a h_2^b, h_1^c h_2^d).
- imports: none
- premises on main: Q0019, P-876
- decisive script: relays/a2_m81_frozen_census_refiles/a2_q0026_e8_kernel_law.py, SHA-256 6b7a8f27fc6e1981, depends
  on the standard library, run as python3 relays/a2_m81_frozen_census_refiles/a2_q0026_e8_kernel_law.py,
  output SHA-256 380c8cda7b7dfc96
- decisive lines: 1 line marked "DECISIVE:", SHA-256 380c8cda7b7dfc96
- failing control: python3 relays/a2_m81_frozen_census_refiles/a2_q0026_e8_kernel_law.py --control
- second computation: none
- already on main?: origin/main (cce748b99) has Q0019 (VERIFIED, m004-only two-register construction); Q0026 bundled
  this pure-algebra theorem with a non-frozen SnapPy census and misnamed the unique F_2 kernel vector v_0 of beta_j as
  a primitive integral slope (caught by peer PEER_Q0026); this atomic refile isolates the pure-algebra law and repairs
  that definition cleanly
- what would make it fail: any of the 480 F_5-bases deviating from {2: 12, 3: 12, 4: 1} on w_64, any of the 160
  commuting BD_5 pairs violating C_4 <-> k_128 == 0 or alpha_Z != beta_j <-> k_248(alpha_Z) == 0, any alpha_Z == beta_j
  pair deviating from k_120 = (8, 4, 0, 0), any of the 12 SL(2, Z) peripheral basis changes altering the invariants,
  degenerate 1D F_5 deviating from (24, 0), any AST float literal, or the --control exit-1 check failing
