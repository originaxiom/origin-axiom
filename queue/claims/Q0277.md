# CLAIM CARD — High-precision 52-digit Bronze curved-Moser secular cancellation and explicitly seeded 5-term neck-spliced volume asymptotics across Golden, Silver, and Bronze (P-775, Q0030 computation split) (0 of 19)

- card id: refiles Q0271
- seat code: fam3-v1-high-01
- seat, branch, commit: fam3-v1-high-01, agy/cusp-action-2026-11-20, 8de669ac3ae7bb4e62033502683c43256e4b365d
- kind: computation
- touches: P-775, P-882
- effect: conditions — P-775 and P-882 (refiles the high-precision numerical computation part of Q0030 per M51 on its own single-kind
  computation card with all three explicit 10^12-scaled initial orbit seeds at k_0 in {6, 2, 2} stated verbatim: computes at 52 digits
  via analytic 2-jet propagation on Bronze RRRLLL in unit-norm eigenbasis (e_+/||e_+||, e_-/||e_-||) that max(|d^2/(d xi d eta)|,
  |d^2/(d xi d conj(eta))|) at (0, 0) exceeds 1 for naive linear Phi_lin and drops below 10^(-45) for curved Moser Phi = p_* + xi e_+ +
  eta e_- + Phi_{1,1} xi eta; and computes from explicit k_0 in {6, 2, 2} seed coordinates z_0 for LLR (LR)^k (k = 6..14), LLLR
  (LLRR)^k (k = 2..11), and LLLLRR (LLLRRR)^k (k = 2..9) that fitting Delta V_k = V(W_k) - k V(P) = C_0 + C_1 lambda_+^(-k) +
  D_1 k lambda_+^(-k) + C_2 lambda_+^(-2k) + D_2 k lambda_+^(-2k) on the penultimate 5 values of k yields |D_1| < 10^(-15),
  |D_2| > 10^(-5) (floor(D_2 * 10^12) = [390147065, 3840331693, 557577467]), and final-k residual < 10^(-22) across all 3 families,
  whereas omitting the second-order Birkhoff-Moser twist D_2 k lambda_+^(-2k) degrades the final-k residual by a factor > 10^3 across
  all 3 families)
- scope: frame: no frame (symplectic parabolic punctured-torus character surface S_{kappa=-2} in birational coordinates (u, v) =
  (x/z, y/z)); object: 52-digit Bronze RRRLLL curved-Moser 2-jet Wirtinger Hessian and explicitly seeded geometric neck-spliced closed
  orbits LLR (LR)^k (k = 6..14), LLLR (LLRR)^k (k = 2..11), and LLLLRR (LLLRRR)^k (k = 2..9); reach: class; hypotheses: 52-digit
  mpmath analytic 2-jet propagation and periodic Newton continuation from explicit 10^12-scaled seeds plus exact SymPy Groebner
  characterization of Bronze fac_8(z) (0 AST float/complex/lambda literals, 0 JSON floats, strictly 0 of 19)
- identifications: none
- definitions: On S_{kappa=-2} : x^2 + y^2 + z^2 = x y z in (u, v) = (x/z, y/z), F_L(u, v) = (u/(v^2 + 1), u v/(v^2 + 1)) with shape
  w_L(v) = v^2/(v^2 + 1) and F_R(u, v) = (u v/(u^2 + 1), v/(u^2 + 1)) with shape w_R(u) = 1/(u^2 + 1), with Bloch-Wigner volume
  D_{BW}(w) = Im Li_2(w) + arg(1 - w) ln|w|. For Bronze saddle word S_word = RRRLLL applied sequentially left-to-right (F = F_L^3 o
  F_R^3) at its Im w_r > 0 fixed point p_* determined by fac_8(z) = z^8 - z^7 + 6 z^6 - 5 z^5 + 21 z^4 + 15 z^3 + 7 z^2 - 3 z + 3 = 0
  of T_1^3 T_2^3(x, y, z) = (x, y, z) on S_{kappa=-2} (T_1(x, y, z) = (z, y, y z - x), T_2(x, y, z) = (x, z, x z - y)), V_per(u, v) =
  sum_{r=0}^5 D_{BW}(w_r(u, v)), J = dF/d(u, v)|_{p_*}, lambda_+- = (tr J +- sqrt((tr J)^2 - 4))/2, unit eigenvectors e_+/||e_+|| and
  e_-/||e_-||, Phi_lin(xi, eta) = p_* + xi e_+ + eta e_-, and Phi(xi, eta) = Phi_lin(xi, eta) + Phi_{1,1} xi eta with Phi_{1,1} =
  (I_2 - J)^(-1) D^2 F(p_*)[e_+, e_-]; brz_moser_ok asserts max(|d^2/(d xi d eta)|, |d^2/(d xi d conj(eta))|) > 1 for V_per o Phi_lin
  and < 10^(-45) for V_per o Phi via 52-digit analytic 2-jet propagation. A closed word W = c_1 ... c_n acts right-to-left via
  L(W) = (c_n, ..., c_1) with (z_{j+1}, w_j) = (F_{L(W)_j}(z_j), w_{L(W)_j}(z_j)), z_n = z_0, and V(W) = sum_{j=0}^{n-1} D_{BW}(w_j).
  For ground P in {LR, LLRR, LLLRRR} (base_cycle with Im w_j > 0: ((1 - i sqrt(3))/2, 1) -> (1, (1 + i sqrt(3))/2) for LR, lambda_+ =
  (5 + sqrt(21))/2; (x_2/z_2, y_2/z_2) with z_2 = sqrt(2)(1 + i), y_2 = sqrt(2 + 2 i), x_2 = -y_2 z_2^3 / 8 for LLRR, lambda_+ =
  9 + 4 sqrt(5); Bronze p_* above for LLLRRR, lambda_+ = (u_max + sqrt(u_max^2 - 4))/2 with u_max in (54, 55) solving u^4 - 114 u^3 +
  4264 u^2 - 58910 u + 192359 = 0), explicit seed coordinates z_0 = ((ur + i*ui)/10^12, (vr + i*vi)/10^12) at k_0 in {6, 2, 2} for
  W_k = H P^k (iterating L(W_{k_0}) = rev(P)^{k_0} + rev(H) once from z_0, polishing via periodic Newton in <= 4 steps to residual <
  10^(-38), and continuing k -> k + 1 by splicing one base_cycle at index floor((k - 1)/2)|P|): (1) Golden LLR (LR)^k at k_0 = 6 (for
  k = 6..14): z_0 = ((490534293383 - 939999756981 i)/10^12, (952985224324 - 174745960605 i)/10^12); (2) Silver LLLR (LLRR)^k at
  k_0 = 2 (for k = 2..11): z_0 = ((356251674185 - 805532277159 i)/10^12, (745889731504 - 443392924755 i)/10^12); (3) Bronze LLLLRR
  (LLLRRR)^k at k_0 = 2 (for k = 2..9): z_0 = ((349975519057 - 695930555716 i)/10^12, (614137267646 - 504843837449 i)/10^12). With
  Delta V_k = V(W_k) - k V(P), D1_zero_D2_nonzero asserts that fitting C_0 + C_1 lambda_+^(-k) + D_1 k lambda_+^(-k) + C_2
  lambda_+^(-2k) + D_2 k lambda_+^(-2k) on the penultimate 5 values of k gives |D_1| < 10^(-15), |D_2| > 10^(-5), and final-k residual
  < 10^(-22) across all 3 families; no_twist_degrades_gt_1e3 asserts omitting D_2 k lambda_+^(-2k) on the penultimate 3 values of k
  degrades the final-k residual by > 10^3 across all 3 families; D2_floor_1e12 reports [floor(D_2 * 10^12)] for Golden, Silver, Bronze.
  M51 split disclosure: refiles the numerical computation statements of Q0030 (AGY-C70) separately from the exact algebraic theorems
  (AGY-C114, kind: theorem) so each card holds one kind of statement.
- imports: none
- premises on main: B1876, B1993, P-775, P-882
- decisive script: relays/agy_2026-12-24_c115/c115_bronze_moser_and_seeded_neck_asymptotics_producer.py,
  SHA-256 2466d04105ef4c5c, depends on the standard library, sympy, and mpmath, run as
  python3 relays/agy_2026-12-24_c115/c115_bronze_moser_and_seeded_neck_asymptotics_producer.py,
  output SHA-256 86c3489d6fa56e8c
- decisive lines: 2 lines marked "DECISIVE:", SHA-256 99c39bbd4a34ddf6
- failing control: python3 relays/agy_2026-12-24_c115/c115_control.py
- second computation: fam3-v1-high-01 disjoint cold-room countercheck relays/agy_2026-12-24_c115/c115_countercheck.py
  (SHA-256 faf7295e766f7096, stdout SHA-256 a9d08f4cade81ddf, JSON output SHA-256 4f7fa191ed12111c, zero shared imports,
  evaluating Bronze 2-jet Wirtinger cancellation and all three 5-term neck fits in the disjoint reciprocal cluster X-chart
  (alpha, beta) = (1/u, 1/v) via symmetric half-step T_1^(-3) = T_2^3 Groebner reduction, seeded directly from the 3 explicit z_0
  seeds via (1/u_0, 1/v_0), confirming brz_moser_ok=True, D1_zero_D2_nonzero=True, no_twist_degrades_gt_1e3=True, and exact
  D2_floor_1e12 = [390147065, 3840331693, 557577467] with 0 discrepancies)
- already on main?: git grep sweep for "490534293383|390147065|D1_zero_D2_nonzero" on origin/main (c44f33ee8) returns 0 hits:
  refiles Q0030's numerical computation claims per M51 as a single-kind computation card with all 3 explicit k_0 in {6, 2, 2} seeds;
  B1876 and P-775 observed step-ratio settling without testing Bronze curved-Moser cancellation or isolating the second-order twist D_2
- what would make it fail: Bronze linear mixed Hessian <= 1 or curved Moser mixed Hessian >= 10^(-45), any of the 3 explicit z_0 seeds
  failing Newton convergence to < 10^(-34), |D_1| >= 10^(-15), |D_2| <= 10^(-5), final-k residual >= 10^(-22), D2_floor_1e12 differing
  from [390147065, 3840331693, 557577467], or omitting D_2 degrading residual by <= 10^3; standalone c115_control.py confirms
  omitting D_2 degrades Golden residual by > 10^3 and unperturbed neck orbit collapses excess volume to 0, exiting 1
