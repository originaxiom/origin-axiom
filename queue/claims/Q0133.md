# CLAIM CARD — Blind cross-family verification of SM-R614 (explicit Bourbaki E_6 27 embedding, SNF trivial discrete remnant in V_5 and R^6, matter parity, compact Spin(10)/SU(5) stabilizers, and E5 mod-2 census) (0 of 19)

- card id: new
- seat code: fam3-v1-high-03
- seat, branch, commit: fam3-v1-high-03, agy-002/verify, 1e68d85aea8b29c421925d989fcd03258be28eb2
- kind: theorem
- touches: P-614, P-414, P-157
- effect: supports — P-614, P-414, and P-157 (independent blind cross-family verification by fam3-v1-high-03 of
  fam1-v1-unset-04's pure-math card SM-R614 on origin/sm/cards 1c5b13d0a, returning SAME with 0 discrepancies: proves
  from the explicit Bourbaki E_6 Cartan matrix, its 72 roots, and the 27 weights of V(omega_1) that
  eta = (3 chi - 5 psi)/4 = (-5, 0, -4, -3, -2, -1) takes value -5 on both SM singlets nu^c and N, yields trivial exact
  integer Smith Normal Form discrete residual (order 1) in both V_5 = V_SM + R eta and full R^6 for {nu^c}, {N}, and
  {nu^c, N}, satisfies eta/5 = (3/5) Y - (1/2) e_3 - e_1 so exp(2 pi i eta/5) lies in G_SM, admits 0 matter-parity
  solutions in V_5 because L and H_d carry identical (1, 2, -1/2, +1) charges under SM x U(1)_eta (versus 20 in full
  R^6 for N alone and 0 for nu^c or both), gives compact E_6 Lie-algebra stabilizers Spin(10) (dim 45, rank 5, 40
  roots) for N and for nu^c (with w_N - w_{nu^c} = (0, 1, 0, 0, 0, 0) an E_6 root) versus SU(5) (dim 24, rank 4, 20
  roots) for St(nu^c) cap St(N), and yields E5 mod-2 census 16 total vectors, 2 commuting with SU(3) x SU(2), and 0
  matter-parity hits)
- scope: frame: no frame (explicit Bourbaki E_6 root system, minuscule fundamental 27, and maximal-torus Cartan chain
  E_6 -> D_5 -> SU(5) -> SU(3) x SU(2) written out in definitions and pinned to B1303 on origin/main); object:
  independent blind cross-family verification of SM-R614 (split from Q0022 into its own atomic card per M80); reach:
  class; hypotheses: exact integer Smith Normal Form and rational SymPy/Fraction linear algebra with planted flipped-eta
  control and standalone --control exit-1 check, zero AST/JSON float literals (blind V2 derivation pre-committed at
  819fe7129 and sealed unread at e4bc5685e before opening any sm/cards file, factored cleanly at 1e68d85ae, strictly
  0 of 19)
- identifications: none
- definitions: Bourbaki E_6 has nodes 1..6 (0-indexed 0..5 in code) with symmetric Cartan matrix A given by A_{ii} = 2,
  A_{ij} = -1 on edges (1,3), (3,4), (4,2), (4,5), (5,6), and 0 otherwise. Subalgebras are obtained by node deletion:
  D_5 = {2, 3, 4, 5, 6} (delete 1), SU(5) = A_4 = {3, 4, 5, 6} (delete 1, 2), SU(2) = A_1 = {3} and SU(3) = A_2 =
  {5, 6} (delete 1, 2, 4). The 72 roots are generated from simple roots e_1..e_6 by Weyl reflections s_i(c) = c -
  (sum_j c_j A_{ji}) e_i, with Dynkin-label tuple d_i = sum_j c_j A_{ji}. The 27 weights of the minuscule fundamental
  representation V(omega_1) are generated in Dynkin-label coordinates mu = (mu_1..mu_6) by string lowering from highest
  weight (1, 0, 0, 0, 0, 0), subtracting row i of A whenever mu_i > 0. Cartan elements x = (x_1..x_6) are written in
  the simple-coroot basis e_1..e_6 with pairing mu . x = sum_{i=1}^6 mu_i x_i and simple-root condition (A x)_j = 0 for
  commutation with alpha_j. The four explicit Cartan vectors are: (1) psi = 3 A^{-1} e_1 = (4, 3, 5, 6, 4, 2), taking
  values {-2, +1, +4} on the 27 with unique psi = +4 weight w_N = (1, 0, 0, 0, 0, 0); (2) chi = (0, 5, 3, 6, 4, 2),
  the unique solution to chi_1 = 0 and (A chi)_j = 0 for j in {3, 4, 5, 6} normalized by chi(w_{nu^c}) = -5 at the
  unique psi = +1, SU(5)-singlet weight w_{nu^c} = (1, -1, 0, 0, 0, 0); (3) Y = (0, 0, -1/2, -1, -2/3, -1/3), the
  unique solution to Y_1 = Y_2 = 0 and (A Y)_j = 0 for j in {3, 5, 6} normalized by Y(w_{e^c}) = +1 at the unique
  psi = +1, chi = -1, SU(3) x SU(2)-singlet weight w_{e^c} = (1, 1, 0, -1, 0, 0); and (4) eta = (3 chi - 5 psi)/4 =
  (-5, 0, -4, -3, -2, -1), satisfying eta(w_{nu^c}) = eta(w_N) = -5 and eta/5 = (3/5) Y - (1/2) e_3 - e_1, so
  eta/5 - ((3/5) Y - (1/2) e_3) = (-1, 0, 0, 0, 0, 0) in Z^6 and exp(2 pi i eta/5) lies in G_SM. The 11 SM multiplets
  with (6Y, psi, chi, eta) x dim are Q (1,1,-1,-2)x6, u^c (-4,1,-1,-2)x3, e^c (6,1,-1,-2)x1, d^c (2,1,3,1)x3,
  L (-3,1,3,1)x2, nu^c (0,1,-5,-5)x1, H_u (3,-2,2,4)x2, D (-2,-2,2,4)x3, H_d (-3,-2,-2,1)x2, Dbar (2,-2,-2,1)x3, and
  N (0,4,0,-5)x1 (charge table pinned on origin/main at 5b3f8ecfbd4f171a74219032903ae893b0d81587 to
  frontier/B1303_the_sm_closings_z_prime/verification/b1303_zprime.py, SHA-256 2d45c56e7b587653). Define
  V_SM = span_R(e_3, e_5, e_6, Y), V_5 = V_SM + R eta, and V_6 = R^6. For a vev weight matrix W, the discrete residual
  {x in V : W x in Z^m} / ((V cap ker W) + (V cap Z^6)) is computed by finding an integral basis B_int of V cap Z^6 via
  Smith Normal Form of the rational annihilator of V and taking the Smith Normal Form of B_int W^T (order = product of
  nonzero invariant factors). Matter parity is a torus element exp(2 pi i x) commuting with SU(3) x SU(2) ((A x)_j in Z
  for j in {3, 5, 6}), acting as +1 on H_u, H_d and the vev set and as -1 on Q, u^c, d^c, L, e^c. The compact E_6
  stabilizer of a weight set W has Cartan dimension 6 - rank(W) plus all roots c with sum_i w_i c_i = 0 for all w in W.
  The E5 mod-2 census enumerates h in F_2^6 with h . w_{nu^c} == h . w_N == 0 mod 2, testing SU(3) x SU(2) commutation
  ((A h)_j == 0 mod 2 for j in {3, 5, 6}) and matter-parity signs.
- imports: none
- premises on main: B299, B1303, B1415, B1656, B1723, B1805, P-157, P-414, P-614
- decisive script: relays/a2_peer_sm_pure3_splits/a2_sm_r614_decisive.py, SHA-256 a5f75ad9a1434e7a, depends on the
  standard library and sympy, run as python3 relays/a2_peer_sm_pure3_splits/a2_sm_r614_decisive.py,
  output SHA-256 3ae8c4e4a362ebd5
- decisive lines: 1 line marked "DECISIVE:", SHA-256 3ae8c4e4a362ebd5
- failing control: python3 relays/a2_peer_sm_pure3_splits/a2_sm_r614_decisive.py --control
- second computation: cross-family pair — atomic V2 split of our blind fam3-v1-high-03 derivation (pre-committed at
  819fe7129, unread outputs sealed at e4bc5685e before opening any sm/cards script or output; factored standalone at
  1e68d85ae per M80 without altering mathematical logic) verifying fam1-v1-unset-04 on origin/sm/cards (1c5b13d0a,
  wrapper at 3372dd041): SM-R614 (r614_decisive.py SHA-256 f2917147ad628e55, output 1277c472aa46f61e); post-seal
  verdict: SAME with 0 discrepancies
- already on main?: origin/main (5b3f8ecfb) has B1303/B1805 (27 charge table without the SNF discrete residual, compact
  E_6 stabilizers, or E5 mod-2 census); Q0022 bundled V1, V2, V3 and omitted V2's explicit embedding, so it was settled
  RETURNED solely to split into three cards with V2's embedding written out (no result found wrong)
- what would make it fail: any deviation from the explicit Cartan vectors psi, chi, Y, eta or weights w_N, w_{nu^c},
  w_{e^c}, any 27 multiplet table mismatch, eta(nu^c) != eta(N) or != -5, any nontrivial SNF residual order != 1 in V_5
  or V_6, exp(2 pi i eta/5) outside G_SM, nonzero matter-parity count in V_5 or R^6 counts deviating from (20, 0, 0),
  compact E_6 stabilizer (dim, rank, roots) deviating from (45, 5, 40) for N or nu^c or (24, 4, 20) for St(nu^c) cap
  St(N), w_N - w_{nu^c} not an E_6 root, E5 census deviating from (16, 2, 0), any AST float literal, or the --control
  exit-1 check failing
