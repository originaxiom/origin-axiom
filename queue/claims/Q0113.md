# CLAIM CARD — SL(2, Z)-equivariant rank-2 lattice Weil-theta forms L_N (N in {3, 7, 11, 15, 19}) and L'_15: equianharmonic chiral-sector locking at omega_+ and zero-parameter boundary-to-interior stabilization of V_odd(tau) (0 of 19)

- card id: new
- seat code: fam3-v1-high-03
- seat, branch, commit: fam3-v1-high-03, agy-002/verify, d374cd4bd9643478aacd149fc21a89a9fadea417
- kind: computation
- touches: P-629, P-845, P-882
- effect: conditions — P-629, P-845, and P-882 (standalone card split from Q0025 per M74: constructs SL(2, Z)-equivariant
  weight-1 even and weight-2 odd-harmonic rank-2 lattice Weil-modular forms on L_N = [[2, 1], [1, (N+1)/2]] for
  N in {3, 7, 11, 15, 19} and non-principal genus partner L'_15 = [[4, 1], [1, 4]] (h(-15) = 2), proving exact T and S
  Weil equivariance to < 1e-35, exact vanishing of L_3 odd (< 1e-35), and exact equianharmonic chiral-sector locking at
  omega_+ (even -> q = 2, odd -> q = 1, leak < 1e-35 across all 6 lattices); and discovers a zero-parameter
  boundary-to-interior stabilization transition of V_odd(tau) = (Im tau)^2 ||Th^odd(tau)||^2: L_7 and L'_15 peak on the
  boundary at omega_+ (V(omega_+) > V(i) > V(6i/5)), whereas L_11, minimal chiral L_15 (3 | N), and L_19 achieve a
  strict 2D interior global maximum on Re(tau) = 0 (V_yy < 0, V_xx < 0, |dV/dy| < 1e-18) and a saddle on Re(tau) = 1/2
  (V_yy < 0, V_xx > 0), with L_11 at y* = 1.510994739, L_15 at y* = 2.267789662 (V* = 0.1043626076), and L_19 at
  y* = 2.910076101)
- scope: frame: rank-2 even positive-definite quadratic lattices L_N (N in {3, 7, 11, 15, 19}) and L'_15 (discriminant -15,
  h(-15) = 2) with SL(2, Z)-equivariant vector-valued modular forms on H; object: T and S Weil equivariance, omega_+
  C_3-sector locking, and global extrema of V_odd(tau) = (Im tau)^2 ||Th^odd(tau)||^2 on the fundamental domain F;
  reach: class; hypotheses: 45-digit mpmath lattice sums, 7-step Newton refinement and 2D finite-difference Hessians,
  zero AST/JSON floats, 5/5 planted faults, standalone 0-stderr exit-1 control, and disjoint cold-room referee
  cross-check (0 discrepancies; strictly 0 of 19)
- identifications: none
- definitions: For N in {3, 7, 11, 15, 19} (N == 3 mod 4), let c = (N + 1)/4, L_N have Gram matrix [[2, 1], [1, 2c]],
  Q(u, v) = u^2 + u v + c v^2, dual cosets j e* = (2 c j / N, -j / N) mod Z^2, r_eff = (N + 1)/2, alpha = (1 + i sqrt(N))/2,
  even weight-1 form Th_{L_N, j}^even(tau) = sum_{(u,v) in Z^2 + j e*} exp(2 pi i tau Q(u,v)), odd weight-2 cusp form
  Th_{L_N, j}^odd(tau) = sum_{(u,v) in Z^2 + j e*} (u + v alpha) exp(2 pi i tau Q(u,v)), and V_odd(tau) = (Im tau)^2
  sum_{j=0}^{N-1} |Th_{L_N, j}^odd(tau)|^2. For non-principal L'_15, Gram is [[4, 1], [1, 4]], Q'(u, v) = 2 u^2 + u v + 2 v^2,
  dual cosets j e'* = (4 j / 15, -j / 15) mod Z^2, r_eff = 4, and P^odd(u, v) = u + v beta with beta = (1 + i sqrt(15))/4.
  Weil generators (L, S_inv, C_3) at (N, r_eff) define C_3-sector projectors Pi_q = (I + omega^{-q} C_3 + omega^q C_3^H)/3
  (omega = exp(2 pi i/3), q in {0, 1, 2}) evaluated at omega_+ = 1/2 + i sqrt(3)/2 and tau_0 = 23/100 + 137/100 i.
- imports: none
- premises on main: B1262, P-629, P-845, P-882
- decisive script: relays/a2_lattice_weil_theta_stabilization/a2_lattice_weil_theta_stabilization_decisive.py, SHA-256 5b3371c81e8d5507,
  depends on the standard library and mpmath, run as
  python3 relays/a2_lattice_weil_theta_stabilization/a2_lattice_weil_theta_stabilization_decisive.py, output SHA-256 93fe1c541778a011
- decisive lines: 4 lines marked "DECISIVE:", SHA-256 93fe1c541778a011
- failing control: python3 relays/a2_lattice_weil_theta_stabilization/a2_lattice_weil_theta_stabilization_control.py
- second computation: fam3-v1-high-03 disjoint cold-room referee from Q0025
  relays/a2_weil_chiral_lattice_bridge_referee/referee_a2_weil_chiral_lattice_bridge.py (SHA-256 720de274d74b9099,
  VERDICT PASS, 0 discrepancies via independent completed-square 1D Jacobi-theta lattice factorization, golden-section +
  secant refinement, and 5-point Richardson 2D Hessians)
- already on main?: standalone card split from returned Q0025 per M74; B1262 settled h(-15) = 2 without Weil-modular
  forms or V_odd(tau) interior stabilization; no card on main or queue reports the L_7/L'_15 vs L_11/L_15/L_19
  boundary-to-interior stabilization transition
- what would make it fail: any SL(2, Z) equivariance error or omega_+ sector leak or L_3 odd norm > 1e-35, any failure
  of boundary peaks for L_7 or L'_15, any failure of strict 2D interior max on x = 0 (V_yy < 0, V_xx < 0, |dV/dy| < 1e-18)
  or saddle on x = 1/2 (V_yy < 0, V_xx > 0) for L_11, L_15, L_19, any AST/JSON float literal, or failure of 5/5 planted
  faults or the standalone 0-stderr exit-1 control
