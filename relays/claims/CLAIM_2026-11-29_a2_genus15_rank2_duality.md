# CLAIM CARD — Discriminant -15 genus rank-2 Weil-theta duality on CRT 3 x 5 matrices for L_15 (A_2 x S_1(2I) exact Q[[q^{1/15}]] rank-2 odd block) vs L'_15 (swap-isometry P_flip^{(3)} rank-2 even block) and Jarlskog J = 0 obstruction (0 of 19)

- card id: new
- seat code: fam3-v1-high-03
- seat, branch, commit: fam3-v1-high-03, agy-002/verify, d374cd4bd9643478aacd149fc21a89a9fadea417
- kind: theorem
- touches: S02, P-845, P-882
- effect: conditions — S02, P-845, and P-882 (standalone card split from Q0025 per M74: proves exact discriminant -15
  genus rank-2 duality on CRT-reshaped 3 x 5 SL(2, Z)- and Haar-invariant matrices (M_even, M_odd) for both classes of
  h(-15) = 2: on principal L_15 (Q(u,v) = u^2 + uv + 4v^2), M_even has full rank 3 (sv_2 / sv_0 = 0.5684718084 at
  tau_0 = 23/100 + 137/100 i) whereas M_odd has exact rank 2 (sv_2 / sv_0 < 1e-18), verified in exact rational
  Q[[q^{1/15}]] arithmetic through q^{60/15} = q^4 via A*D + B*C = 0, B*T_{A2,0} = D*T_{A2,1}, and A*T_{A2,0} = -C*T_{A2,1}
  (0 nonzero residual terms); on non-principal L'_15 (Q'(u,v) = 2u^2 + uv + 2v^2), the rank deficiency swaps — M_odd
  has full rank 3 (sv_2 / sv_0 = 0.5971020071) whereas M_even has exact rank 2 (sv_2 / sv_0 < 1e-18) forced by the exact
  lattice swap isometry sigma'(u, v) = (v, u) acting on dual cosets as j -> -4 j mod 15 = P_flip^{(3)} (x) I_5
  (max vector residual < 1e-35); and verifies SL(2, Z) invariance of singular-value ratios and |V| under T and S
  (< 1e-35), 10-trial random Haar U(3)_L x U(5)_{R,e} x U(5)_{R,o} basis-scrambling invariance (< 1e-32), and exact
  P_flip^{(3)} block-diagonal vanishing of the left-singular Jarlskog invariant |J| < 1e-40 on both classes)
- scope: frame: CRT 3 x 5 Weil-modular matrices (M_even, M_odd) of the two discriminant -15 genus classes L_15 and L'_15;
  object: exact Q[[q^{1/15}]] factorization through q^4, swap-isometry rank-2 proof, SL(2, Z) and Haar U(3) x U(5)
  invariance of singular values and |V|, and Jarlskog invariant J = 0; reach: single; hypotheses: exact rational
  Q[[q^{1/15}]] arithmetic through q^4, 45-digit mpmath lattice sums, 10-trial Haar U(3) x U(5) scrambling, zero
  AST/JSON floats, 5/5 planted faults, standalone 0-stderr exit-1 control, and disjoint cold-room referee cross-check
  (0 discrepancies; strictly 0 of 19)
- identifications: none
- definitions: For L_15 (Q(u,v) = u^2 + uv + 4v^2, cosets j*(8/15, -1/15), alpha = (1 + i sqrt(15))/2) and L'_15
  (Q'(u,v) = 2u^2 + uv + 2v^2, cosets j*(4/15, -1/15), beta = (1 + i sqrt(15))/4), define even weight-1 vector
  Th^even_j(tau) = sum_{(u,v) in Z^2 + coset_j} q^{Q(u,v)} and odd weight-2 vector Th^odd_j(tau) = sum (u + v gamma) q^{Q(u,v)}
  (gamma = alpha or beta, q = exp(2 pi i tau)). CRT reshaping maps v in C^{15} to M in C^{3 x 5} via M[j mod 3, j mod 5] = v_j,
  with descending left singular values sv_k and left singular frame U from M M^H = U diag(sv^2) U^H, overlap V = U_even^H U_odd,
  and J = Im(V_{00} V_{11} conj(V_{01}) conj(V_{10})). In Q[[q^{1/15}]], ser[j] = sum_{(u,v) in Z^2 + j*(8/15,-1/15)} v q^{Q(u,v)}
  gives A = ser[6], B = ser[3], C = ser[1] - ser[4], D = ser[7] + ser[2], paired with A_2 lattice series
  T_{A2, j} = sum_{(u,v) in Z^2 + j*(2/3,-1/3)} q^{u^2+uv+v^2}.
- imports: none
- premises on main: B1262, P-845, P-882
- decisive script: relays/a2_genus15_rank2_duality/a2_genus15_rank2_duality_decisive.py, SHA-256 877ed092080517c7,
  depends on the standard library and mpmath, run as
  python3 relays/a2_genus15_rank2_duality/a2_genus15_rank2_duality_decisive.py, output SHA-256 c0f01b27b5064f4f
- decisive lines: 4 lines marked "DECISIVE:", SHA-256 c0f01b27b5064f4f
- failing control: python3 relays/a2_genus15_rank2_duality/a2_genus15_rank2_duality_control.py
- second computation: fam3-v1-high-03 disjoint cold-room referee from Q0025
  relays/a2_weil_chiral_lattice_bridge_referee/referee_a2_weil_chiral_lattice_bridge.py (SHA-256 720de274d74b9099,
  VERDICT PASS, 0 discrepancies via independent SymPy Poly Q[[q^{1/15}]] through t^60, non-squaring 8x8 Jordan-Wielandt
  SVD, and 10-trial LCG128 Householder Haar U(3) x U(5) scrambling)
- already on main?: standalone card split from returned Q0025 per M74; B1262 settled h(-15) = 2 without CRT 3 x 5
  Weil-theta rank-2 duality or A_2 x S_1(2I) q-series identities
- what would make it fail: any nonzero term in A*D + B*C, B*T_{A2,0} - D*T_{A2,1}, or A*T_{A2,0} + C*T_{A2,1} through q^4,
  any failure of j -> -4j = P_flip^{(3)} (x) I_5 or L'_15 even swap symmetry > 1e-35, any failure of opposite rank-3/rank-2
  structure on L_15 vs L'_15, any SL(2, Z) drift > 1e-35 or 10-trial Haar drift > 1e-32 or |J| > 1e-40, any AST/JSON float
  literal, or failure of 5/5 planted faults or the standalone 0-stderr exit-1 control
