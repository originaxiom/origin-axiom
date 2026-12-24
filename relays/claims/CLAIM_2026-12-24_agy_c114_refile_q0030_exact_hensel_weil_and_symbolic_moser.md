# CLAIM CARD — Klein-four Hensel section, Legendre divided-power gap law, and mod-2187 plateau for B2007, diagonal Weil quantum bundles (+6 chiral index), and exact symbolic Golden/Silver curved-Moser secular cancellation (Q0030 theorem split) (0 of 19)

- card id: refiles Q0030
- seat code: fam3-v1-high-01
- seat, branch, commit: fam3-v1-high-01, agy/cusp-action-2026-11-20, 31ee95b2d91b35ea23064772460e85988d0f08b8
- kind: theorem
- touches: P-775, P-845, P-882
- effect: conditions — P-775, P-845, and P-882 (refiles the exact algebraic theorems of Q0030 per M51 on their own single-kind theorem
  card, separated from the 52-digit computation card AGY-C115: proves on O_{3^k} that the normal Klein-four sign gauge V_4 has order 4
  coprime to 3 so K_k = ker(G_k -> S_4) embeds faithfully into Sym(O_{3^k} / V_4), whose global section S_k = {a_1 = 1, a_2 = 1 mod 3}
  is bijective with {1, 2} x (Z / 3^(k-2) Z)^2 via a 3-adic Hensel height Phi_eps(b_1, b_2) obeying v_3(coeff b^alpha) >= |alpha| - 1;
  derives the Legendre divided-power wake-up levels k_wake(d) = 2 d + 1 - v_3(d!) = [3, 5, 6, 8, 10, 11] with gaps at k = 4 and k = 7,
  and proves in pure stdlib without GAP or Sage that dim_{F_3}(L_k) = [2, 2, 3, 7, 7] for k = 3 to 7 (|G_7| = 24 * 3^21 = 251048476872)
  with bijective Lazard cubing maps L_4 = (L_3)^3 and L_7 = (L_6)^3; proves over exact cyclotomic rings on O_{3^k} (x) Weil(N, 1) that
  both monoid and Hermitian chiral walks commute ([W_+, W_-] = 0) and satisfy d_1^tot - d_2^tot = (d_0^base - d_1^base)(d_1^fiber -
  d_2^fiber), locking universal chiral index +6 = 3 * 2 across all O_{3^k} (x) Weil(3^m, 1) vs 0 on O_27 (x) Weil(5, 1) with exact
  sector trace moments; and proves symbolically in SymPy for P-775 that curved holomorphic Moser normal form Phi_{1,1} = (I_2 - J)^(-1)
  D^2 F(p_*)[e_+, e_-] cancels Silver's non-zero naive linear Wirtinger mixed derivative LN2*(276 - 52*I) and Golden's mixed derivatives
  identically to 0)
- scope: frame: no frame (3-adic Markoff congruence groups G_k on O_{3^k}, diagonal non-commutative Weil quantum bundles l^2(O_{3^k})
  (x) C^N, and symplectic parabolic punctured-torus surface S_{kappa=-2}); object: polycyclic F_3-layers L_3 to L_7 through mod 2187 =
  3^7, diagonal chiral walks on O_{3^k} (x) Weil(3^m, 1) (k in {3, 4, 5}, m in {1, 2, 3}) and O_27 (x) Weil(5, 1) plus r in {0, 2}
  counterfactuals, and exact symbolic Golden RL and Silver RRLL curved-Moser Wirtinger mixed derivatives; reach: class; hypotheses:
  100% exact integer, polynomial over ZZ, and cyclotomic DomainMatrix arithmetic over QQ(zeta_{lcm(N,3)}) in stdlib and sympy with
  zero mpmath and zero floating-point approximations (0 AST float/complex literals, 0 JSON floats, strictly 0 of 19)
- identifications: none
- definitions: In scaled Markoff coordinates a_i = x_i / 3 mod 3^(k-1) on a_1^2 + a_2^2 + a_3^2 = 3 a_1 a_2 a_3 mod 3^(k-1) (k >= 2),
  O_{3^k} is the orbit of (1, 1, 1) under L_s(a_1, a_2, a_3) = (a_1, a_3, 3 a_1 a_3 - a_2) and R_s(a_1, a_2, a_3) = (a_3, a_2, 3 a_2
  a_3 - a_1), G_k = <L_s, R_s> <= Sym(O_{3^k}) (G_2 ~= S_4 of order 24 on O_9), K_k = ker(G_k -> G_2), and L_k = ker(G_k -> G_{k-1})
  ~= F_3^(d_k) for k >= 3. With V_4 = {(1,1,1), (1,-1,-1), (-1,1,-1), (-1,-1,1)}, S_k = {(a_1, a_2, a_3) in O_{3^k} : a_1 = 1 mod 3,
  a_2 = 1 mod 3} ~= {1, 2} x (Z / 3^(k-2) Z)^2 via a = (1 + 3 b_1, 1 + 3 b_2, eps + 3 Phi_eps(b_1, b_2)). Here wake = [2 d + 1 - v_3(d!)
  for d = 1..6], naive_wake = [2 d + 1 for d = 1..6], gaps = [k in {3..9} : k not in wake], dims_k3_k7 = [d_3..d_7], log3K =
  [log_3|K_3|..log_3|K_7|], G7 = 24 * 3^(log_3|K_7|), and cubing_ranks = (rk_34, rk_67). On unscaled O_{3^k} (orbit of (3, 3, 3) mod
  3^k under L_tr(x, y, z) = (x, z, x z - y) and R_tr(x, y, z) = (z, y, y z - x)), C_tr(x, y, z) = (y, z, x) = R_tr^(-1) o L_tr. For odd
  N >= 3, inv2 = (N + 1)/2, zeta_N = exp(2 pi i / N), and r in Z / N Z, Weil(N, r) on C^N has L_w = diag_{0 <= j < N}(zeta_N^(r * inv2
  * j^2)), (S_inv)_{a,c} = G_{N,r}^(-1) zeta_N^(r a c) (G_{N,r} = sum_{b=0}^{N-1} zeta_N^(-r * inv2 * b^2) for r != 0 mod N; L_w = R_w
  = g_{3,w} = I_N for r = 0), R_w = S_inv L_w^dagger S_inv^dagger, and g_{3,w} = S_inv^2 R_w^dagger L_w. On l^2(O_{3^k}) (x) C^N,
  G = C_tr (x) g_{3,w}, L_tot = L_tr (x) L_w, R_tot = R_tr (x) R_w, W_+(L) = sum_{j=0}^2 G^j L_tot G^(-j), W_-(R) = sum_{j=0}^2 G^j
  R_tot G^(-j), W_-(L^(-1)) = sum_{j=0}^2 G^j L_tot^dagger G^(-j), W_{6,H} = W_+(L) + W_-(L^(-1)), and H_q = ker(G - omega^q I);
  grid_3k_3m_idx6, O27xWN_dims, O27xWN_m1_m4 (n = 1..4), and r in {0, 2} counterfactuals record the exact dimensions and moments. On
  S_{kappa=-2} in (u, v) = (x/z, y/z) with F_L(u, v) = (u/(v^2 + 1), u v/(v^2 + 1)), w_L(v) = v^2/(v^2 + 1), F_R(u, v) = (u v/(u^2 + 1),
  v/(u^2 + 1)), w_R(u) = 1/(u^2 + 1), for Golden RL at p_* = ((1 - i sqrt(3))/2, 1) and Silver RRLL at p_* = (x_2/z_2, y_2/z_2) (z_2 =
  sqrt(2)(1 + i), y_2 = sqrt(2 + 2 i), x_2 = -y_2 z_2^3 / 8), V_per(u, v) = sum D_{BW}(w_r), J = dF/d(u, v)|_{p_*}, unnormalized
  eigenvectors e_+- = (J_{0,1}, lambda_+- - J_{0,0})^T, Phi_lin(xi, eta) = p_* + xi e_+ + eta e_-, Phi(xi, eta) = Phi_lin + Phi_{1,1}
  xi eta with Phi_{1,1} = (I_2 - J)^(-1) D^2 F(p_*)[e_+, e_-], LN2 = ln 2: gold_sym_zero asserts tr J = 5 and exact symbolic
  d^2(V_per o Phi)/(d xi d conj(eta)) = d^2(V_per o Phi)/(d xi d eta) = 0 on RL; sil_lin records exact symbolic d^2(V_per o Phi_lin)/
  (d xi d eta) = LN2*(276 - 52*I) on RRLL; sil_moser_zero asserts tr J = 18 and exact symbolic vanishing of both mixed derivatives for
  Phi on RRLL; planted_faults_caught counts 4/4 exact controls (PF1..PF4). M51 split disclosure: refiles the exact algebraic theorems
  of Q0030 (AGY-C70) separately from the numerical 52-digit computation card (AGY-C115, kind: computation) so each card holds one kind
  of statement.
- imports: none
- premises on main: B1876, B1993, B2004, B2006, B2007, B2008, B2009, B2010, P-775, P-845, P-882
- decisive script: relays/agy_2026-12-24_c114/c114_exact_hensel_weil_and_symbolic_moser_producer.py,
  SHA-256 62cee4e3a7e85320, depends on the standard library and sympy, run as
  python3 relays/agy_2026-12-24_c114/c114_exact_hensel_weil_and_symbolic_moser_producer.py,
  output SHA-256 404bd890e29f1353
- decisive lines: 4 lines marked "DECISIVE:", SHA-256 404bd890e29f1353
- failing control: python3 relays/agy_2026-12-24_c114/c114_control.py
- second computation: fam3-v1-high-01 disjoint cold-room countercheck relays/agy_2026-12-24_c114/c114_countercheck.py
  (SHA-256 a644cec760871ffa, stdout SHA-256 2ce27591edab543b, JSON output SHA-256 4e71447237c14bec, zero shared imports and zero
  mpmath, disjoint V_4 section a_2 = 1, a_3 = 1 mod 3 solving b_1 = Psi_delta(b_2, b_3) with base-3 digit-sum Legendre valuations and
  zero-squaring SLP filtration through mod 2187, explicit C_tr-orbit compressed H_q subspace DomainMatrix operators over
  QQ(zeta_{lcm(N,3)}), and reciprocal cluster chart (alpha, beta) = (z/x, z/y) exact symbolic Moser secular cancellation on Golden and
  Silver, agrees with 0 discrepancies and 5/5 RPF controls caught)
- already on main?: git grep sweep for "B2007_3ADIC_LAYER_LAW|251048476872|LN2\*\(276" on origin/main (c44f33ee8) returns 0 hits:
  refiles Q0030's exact algebraic theorems per M51 on their own single-kind theorem card; B2007 stopped at k = 6 leaving k = 7 and the
  layer-dimension law open, B2006/B2009 tested permutation fibers rather than non-commutative Weil bundles with index +6, and B1876/
  P-775 did not prove exact symbolic curved-Moser secular cancellation
- what would make it fail: wake != [3, 5, 6, 8, 10, 11], dims_k3_k7 != [2, 2, 3, 7, 7], cubing_ranks != (2, 7), grid_3k_3m_idx6=False,
  O27xW3_dims != [72, 75, 69], O27xW5_dims != [118, 121, 121], gold_sym_zero=False, sil_lin != LN2*(276 - 52*I), sil_moser_zero=False,
  or planted_faults_caught != 4/4; standalone pure-stdlib c114_control.py verifies undivided valuation 2 d + 1 misses k = 6 and r = 0
  collapses O_27 (x) Weil(3) chiral index to 0 != 6, exiting 1
