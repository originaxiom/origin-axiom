# CLAIM CARD — Explicit PSL(2, F_5) central-sum K_5 unitary intertwiner Leg(5) ~= H_{5,2}^even (+) H_{5,1}^even and exact SL(2, Z)-invariant Weierstrass/Siegel Weil-triplet ratios R_5^wp(omega_+) = 1/4 and R_5^wp(i) = 7/23 (0 of 19)

- card id: new
- seat code: fam3-v1-high-03
- seat, branch, commit: fam3-v1-high-03, agy-002/verify, d374cd4bd9643478aacd149fc21a89a9fadea417
- kind: theorem
- touches: P-630, P-845, P-882
- effect: conditions — P-630, P-845, and P-882 (standalone card split from Q0025 per M74: constructs the exact
  PSL(2, F_5) conjugacy-class sum K_5 of the 12 conjugates of L on the 6D signed-line representation Leg(5) (eigenvalues
  2 +- 2 sqrt(5), rank-3 orthogonal projectors P_a, P_b commuting with L, S, tau_mir, W_L, W_R to < 1e-38); builds the
  explicit 6 x 6 unitary intertwiner U: H_{5,2}^even (+) H_{5,1}^even -> Leg(5) simultaneously intertwining L, S, R, W_6,
  and -W_ch to < 1e-38 with exact golden spectra Spec(W_6|_{3_a}) = {phi^2, phi^2, 2 sqrt(5)}, Spec(W_6|_{3_b}) =
  {-2 sqrt(5), phi^{-2}, phi^{-2}}, and Spec(W_ch) = {0, +-sqrt(3) phi^{+-2}}; and proves exact SL(2, Z)-invariant
  Weierstrass/Siegel Weil-triplet norm ratios R_5^wp(omega_+) = 1/4 (fractions 4/5 : 1/5), R_5^wp(i) = 7/23
  (fractions 23/30 : 7/30), R_5^wp(23/100 + 137/100 i) = 0.4075421721, and R_5^Siegel = 0.003423299617 (omega_+),
  0.01428482187 (i), 0.04911944341 (tau_gen), verifying T and S invariance to < 1e-35)
- scope: frame: 6D signed-line representation Leg(5) of PSL(2, F_5) on P^1(F_5) and 3D even Weil blocks H_{5,2}^even,
  H_{5,1}^even paired with level-5 Weierstrass wp and Siegel units on H; object: central class sum K_5, unitary
  intertwiner U, W_6 and W_ch golden spectra, and SL(2, Z)-invariant Weil-triplet ratios R_5^wp(tau) and R_5^Siegel(tau);
  reach: single; hypotheses: exact 45-digit mpmath arithmetic, zero AST/JSON floats, 5/5 planted faults, standalone
  0-stderr exit-1 control, and disjoint cold-room referee cross-check (0 discrepancies; strictly 0 of 19)
- identifications: none
- definitions: On P^1(F_5) ordered as l_1..l_6 = ((1,0),(0,1),(1,1),(1,2),(1,3),(1,4)), Leg(5) acts by M e_j = (s/5) e_i
  when M l_j = s l_i mod 5; K_5 = sum_{g in [L]_{PSL(2,F_5)}} rho_{Leg(5)}(g) (|PSL(2,F_5)| = 60, |[L]| = 12) defines
  orthogonal projectors P_a = (K_5 - (2 - 2 sqrt(5)) I)/(4 sqrt(5)) and P_b = ((2 + 2 sqrt(5)) I - K_5)/(4 sqrt(5))
  with phi = (1 + sqrt(5))/2. On H_{5,r}^even (r in {1, 2}) with orthonormal basis {e_0, (e_1 + e_4)/sqrt(2),
  (e_2 + e_3)/sqrt(2)}, L_j = zeta_5^{3 r j^2}, (S_inv)_{a,c} = G_r^{-1} zeta_5^{r a c} (G_r = sum_b zeta_5^{-3 r b^2}),
  R = S_inv L^H S_inv^H, C_3 = S_inv^H L^H, W_+ = sum_{k=0}^2 C_3^k L C_3^{-k}, W_6 = W_+ + W_+^H, W_ch = -i(W_+ - W_+^H);
  on Leg(5), Com = L R^T, W_L = sum_{k=0}^2 Com^k L Com^{-k}, W_R = sum_{k=0}^2 Com^k R Com^{-k}, W_6 = W_L + W_R,
  W_ch = i(W_L - W_R). For F_Siegel(a,b;tau) = -ln|g_{a,b}(tau)| and F_wp(a,b;tau) = wp(a tau + b; tau), define
  v_i(tau) = (F(l_i/5; tau) - F(2 l_i/5; tau))/sqrt(2), Phi(tau) = rho_{Leg(5)}(S) v(tau), and
  R_5(tau) = ||P_b Phi(tau)||^2 / ||P_a Phi(tau)||^2.
- imports: none
- premises on main: B377, B1934, P-630, P-845, P-882
- decisive script: relays/a2_leg5_weil_intertwiner/a2_leg5_weil_intertwiner_decisive.py, SHA-256 3a5f3be4cb862e32,
  depends on the standard library and mpmath, run as
  python3 relays/a2_leg5_weil_intertwiner/a2_leg5_weil_intertwiner_decisive.py, output SHA-256 2962079b10ead7c4
- decisive lines: 4 lines marked "DECISIVE:", SHA-256 2962079b10ead7c4
- failing control: python3 relays/a2_leg5_weil_intertwiner/a2_leg5_weil_intertwiner_control.py
- second computation: fam3-v1-high-03 disjoint cold-room referee from Q0025
  relays/a2_weil_chiral_lattice_bridge_referee/referee_a2_weil_chiral_lattice_bridge.py (SHA-256 720de274d74b9099,
  VERDICT PASS, 0 discrepancies via independent 12-ray involution Leg(5) and -d^2/dz^2 ln jtheta(1) / pentagonal-eta units)
- already on main?: standalone card split from returned Q0025 per M74; no card on main or queue states the explicit K_5
  unitary intertwiner Leg(5) ~= H_{5,2}^even (+) H_{5,1}^even or the exact SL(2, Z)-invariant ratios R_5^wp(omega_+) = 1/4
  and R_5^wp(i) = 7/23
- what would make it fail: any projector, commutation, intertwiner, or golden spectrum error > 1e-38, any deviation > 1e-38
  from R_5^wp(omega_+) = 1/4 or R_5^wp(i) = 7/23, any T or S ratio drift > 1e-35 at tau_gen, any AST/JSON float literal,
  or failure of 5/5 planted faults or the standalone 0-stderr exit-1 control
