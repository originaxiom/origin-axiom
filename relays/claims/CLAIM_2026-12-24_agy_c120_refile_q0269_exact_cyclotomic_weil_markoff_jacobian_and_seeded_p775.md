# CLAIM CARD — Exact cyclotomic non-commutative two-counts Weil unfolding (mod-4 mirror dichotomy and all-3^k chiral index +2), universal Markoff tree Jacobian cubic, and resultant/Ptolemy proof of P-775 across metallic grounds with explicit orbit seeds (0 of 19)

- card id: refiles Q0269
- seat code: fam3-v1-high-01
- seat, branch, commit: fam3-v1-high-01, agy/cusp-action-2026-11-20, 4bf89707e57e317dfceb9b84d9660efcbb97f87d
- kind: theorem
- touches: S02, P-374, P-630, P-775, P-882
- effect: conditions — S02, P-374, P-630, P-775, and P-882 (refiles Q0029 per M51 with explicit 10^12-scaled initial seed coordinates
  for all five neck-spliced closed orbits at k_0 = 2: proves on the non-commutative two-counts Weil register C^N for odd N >= 3 that
  [W_hat_+, W_hat_-] = 0 and [W_hat_6, rho_{N,r}(C_{3,omega})] = 0, with q = 1 and q = 2 pairing iso-spectrally on W_hat_6 across odd
  primes p in {3..23} iff p == 1 mod 4 (p in {5, 13, 17}) while splitting 2 -> 1 + 1 natively under fixed symplectic orientation r = 1
  (S02) for all p == 3 mod 4 (p in {3, 7, 11, 19, 23}) and preserving constant chiral index d_1 - d_2 = +2 across all N = 3^k; proves
  all 18 closed-form W_hat_6 sector polynomials P_q(x) at N in {3, 5, 7, 9, 15, 27} with zero error in QQ(zeta_{lcm(N,3)}); proves the
  universal Markoff Jacobian cubic (t - 2)(t - 2 - (x + y + z))^2 - 4 x y z and AM-GM uniqueness of (3, 3, 3) on the tree with outward
  fixed-x ray limit lambda_3 -> (6 x + 4)/(x + 2); and blows up (0, 0, 0) on S_{kappa=-2} via (u, v) = (x / z, y / z) preserving Omega
  = -du ^ dv / (u v) to prove Silver V_2 = 4 * Catalan via exact anharmonic shapes [1 + i, (1 + i)/2, i, (1 + i)/2], Bronze trace
  quartic u^4 - 114 u^3 + 4264 u^2 - 58910 u + 192359 = 0 via exact Z-resultant, and P-775 step-ratio settling across Golden, Silver,
  and Bronze from explicit k_0 = 2 orbit seeds with zero SnapPy)
- scope: frame: no frame (foundational non-commutative two-counts Weil register on C^N, 6-move trace walk W_{6,tr} on the
  positive Markoff tree, and parabolic punctured-torus character surface S_{kappa=-2} across metallic grounds L^m R^m); object:
  finite Weil representations rho_{N,r} for odd primes p in {3, 5, 7, 11, 13, 17, 19, 23}, 3^k for k >= 1 (explicitly k <= 5),
  and N in {3, 5, 7, 9, 15, 27}, the 3 x 3 Jacobian J_{W_6}(x, y, z) on all positive Markoff triples (explicitly all 65 sorted
  triples to depth 7), and excess Bloch-Wigner volume step ratios for explicitly seeded departures on L^m R^m (m in {1, 2, 3}); reach:
  class; hypotheses: exact integer, rational, cyclotomic number-field QQ(zeta_{lcm(N,3)}), polynomial resultant over ZZ, and 45-digit
  residual-certified Newton continuation from explicit k_0 = 2 seeds scoped to the stated sets where not all-N or all-tree
- identifications: none
- definitions: For odd integer N >= 3, inv2 = (N + 1) / 2, zeta_N = exp(2 pi i / N), and Heisenberg multiplier r in (Z/NZ)^x,
  define shift (X_+ psi)_j = psi_{(j + 1) mod N} and clock (Z_r psi)_j = zeta_N^{r j} psi_j on C^N (so X_+ Z_r = zeta_N^r Z_r
  X_+). Define Gauss sum G_{N,r} = sum_{b=0}^{N-1} zeta_N^{-r * inv2 * b^2}, clock shear rho_{N,r}(L) = diag_{0 <= j < N}(
  zeta_N^{r * inv2 * j^2}), symplectic transform (rho_{N,r}(S_{inv}))_{a,c} = G_{N,r}^{-1} zeta_N^{r a c} representing S^-1 =
  [[0, 1], [-1, 0]] in SL(2, Z), rho_{N,r}(R) = rho_{N,r}(S_{inv}) rho_{N,r}(L)^dagger rho_{N,r}(S_{inv})^dagger representing
  R = [[1, 0], [1, 1]], rho_{N,r}(C_omega) = rho_{N,r}(L) rho_{N,r}(R)^dagger, and order-3 charge operator rho_{N,r}(C_{3,omega})
  = rho_{N,r}(S_{inv})^2 rho_{N,r}(C_omega) = rho_{N,r}(S_{inv})^dagger rho_{N,r}(L)^dagger. Define stereo walks W_hat_+ =
  sum_{j=0}^2 C_omega^j L C_omega^{-j} (in rho_{N,r}), W_hat_- = sum_{j=0}^2 C_omega^j R C_omega^{-j} = W_hat_+^dagger, W_hat_6 =
  W_hat_+ + W_hat_-, and W_hat_{ch} = -i (W_hat_+ - W_hat_-). At r = 1, hom_comm_ok asserts exact algebraic equality over
  QQ(zeta_{lcm(N,3)}) for all N in {3, 5, 7, 9, 15, 27} of X_+ Z_1 = zeta_N Z_1 X_+, S_{inv} S_{inv}^dagger = I_N, L S_{inv} L =
  S_{inv} L^dagger S_{inv}, C_{3,omega}^3 = I_N, [W_hat_+, W_hat_-] = 0, and [W_hat_6, C_{3,omega}] = 0, together with
  infinity-norm residuals <= 10^-30 across all 8 odd primes p in {3, 5, 7, 11, 13, 17, 19, 23}. For omega = exp(2 pi i / 3) and
  q in {0, 1, 2}, H_q = ker(rho_{N,1}(C_{3,omega}) - omega^q I_N) has dimension d_q = dim H_q and monic characteristic polynomial
  P_{N,q}(x) = det(x I_{d_q} - W_hat_6|_{H_q}). Across p in {3..23} at r = 1, paired_mod4_eq1 lists primes with d_1 = d_2 and
  P_{p,1} = P_{p,2} (within 10^-30), chiral_split_mod4_eq3 is its complement in {3..23}, and all_3k_index_plus2 asserts
  tr rho_{3^k,1}(C_{3,omega}) = +i sqrt(3) (exact in QQ(zeta_{3^k}) for k in {1, 2, 3} and within 10^-30 for k in {1..5}) and
  (d_0, d_1, d_2) = (3^{k-1}, 3^{k-1} + 1, 3^{k-1} - 1) (d_1 - d_2 = +2, with dims_3_9_27 = [[1, 2, 0], [3, 4, 2], [9, 10, 8]]).
  Here exact_spectra_ok asserts exact zero-error equality det(x I_N - P_q W_hat_6) = x^{N - d_q} P_{N,q}(x) in
  QQ(zeta_{lcm(N,3)})[x] against all 18 closed-form polynomials: at N = 3, P_{3,0} = x, P_{3,1} = x^2 - 9, P_{3,2} = 1; at N = 5,
  P_{5,0} = x + 2 sqrt(5), P_{5,1} = P_{5,2} = (x - (3 - sqrt(5))/2)(x + (3 + 3 sqrt(5))/2); at N = 7, P_{7,0} = x^2 (x + 4),
  P_{7,1} = x^2 - 2 x + (-9 + sqrt(21))/2, P_{7,2} = x^2 - 2 x + (-9 - sqrt(21))/2; at N = 9, P_{9,0} = x (x - 4)(x - 6), P_{9,1}
  = (x^2 - x - 3)(x^2 - 3 x - 9) (weil9_q1), P_{9,2} = (x - 1)(x - 3); at N = 15 (dims weil15_dims), P_{15,0} = x^3 (x - sqrt(5) +
  1)(x + sqrt(5) + 3), P_{15,1} = (x - (3 + sqrt(5))/2)(x - (3 - 3 sqrt(5))/2)(x^2 - (21 - 3 sqrt(5))/2)(x^2 + (1 - sqrt(5)) x -
  (3 + 3 sqrt(5))/2), P_{15,2} = (x + sqrt(5))(x - (1 - sqrt(5))/2)(x^2 - ((3 + 3 sqrt(5))/2) x - (3 - 3 sqrt(5))/2); and at N =
  27, P_{27,0} = x^5 (x^4 - 24 x^2 - 16 x + 48), P_{27,1} = x^2 (x^8 - 30 x^6 - 10 x^5 + 300 x^4 + 126 x^3 - 1179 x^2 - 324 x +
  1620), P_{27,2} = x^8 - 27 x^6 + 14 x^5 + 174 x^4 - 180 x^3 - 171 x^2 + 270 x - 81. On C^3, L_{tr}(x, y, z) = (x, z, x z - y),
  R_{tr}(x, y, z) = (z, y, y z - x), C_{tr}(x, y, z) = (y, z, x), W_{6,tr} = sum_{j=0}^2 C_{tr}^j (L_{tr} + R_{tr}) C_{tr}^{-j}, and
  J_{W_6}(x, y, z) = d W_{6,tr} / d(x, y, z), with D = diag(sqrt(x), sqrt(y), sqrt(z)), cubic_sos_amgm_ok, 65 sorted Markoff triples
  to depth 7, degenerate_on_tree, cp_336, and cp_3615. On S_{kappa=-2} = {(x, y, z) : x^2 + y^2 + z^2 = x y z}, (u, v) = (x / z, y /
  z) gives F_L(u, v) = (u / (v^2 + 1), u v / (v^2 + 1)) with shape w_L(v) = v^2 / (v^2 + 1) and F_R(u, v) = (u v / (u^2 + 1), v /
  (u^2 + 1)) with shape w_R(u) = 1 / (u^2 + 1); blowup_ok asserts exact conjugacy, invariance of Omega = -du ^ dv / (u v), and
  metallic amphichirality S^{-1}(L^m R^m) S = (L^m R^m)^{-1} for 1 <= m <= 5. A word W = c_1 ... c_n in {L, R}^n acts right-to-left as
  F_W = F_{c_1} o ... o F_{c_n} via letter sequence L(W) = (c_n, c_{n-1}, ..., c_1), so a closed orbit satisfies (z_{j+1}, w_j) =
  (F_{L(W)_j}(z_j), w_{L(W)_j}(z_j)) with z_n = z_0 and V(W) = sum_{j=0}^{n-1} D_{BW}(w_j). For ground P in {LR, LLRR, LLLRRR},
  base_cycle is the Im w_j > 0 cycle of P: ((1 - i sqrt(3))/2, 1) -> (1, (1 + i sqrt(3))/2) for LR; (x_2/z_2, y_2/z_2) with z_2 =
  sqrt(2)(1 + i), y_2 = sqrt(2 + 2 i), x_2 = -y_2 z_2^3 / 8 for LLRR (sil_4catalan); and the Im w_j > 0 root of fac_8(z) = z^8 - z^7
  + 6 z^6 - 5 z^5 + 21 z^4 + 15 z^3 + 7 z^2 - 3 z + 3 = 0 for LLLRRR (bronze_tr_minpoly = [1, -114, 4264, -58910, 192359], u_{max}
  in (54, 55)). Explicit k_0 = 2 seed coordinates z_0 = ((ur + i*ui)/10^12, (vr + i*vi)/10^12) for W_k = H P^k (iterating L(W_2) =
  rev(P)^2 + rev(H) once from z_0, polishing via periodic Newton in <= 4 steps to residual < 10^-32, and continuing k -> k + 1 by
  splicing one base_cycle at index floor((k - 1)/2)|P| and polishing): (1) H = LLLLLLR on P = LR (b_0 = 1): z_0 = ((536237053723 -
  1028232355082 i)/10^12, (989819304517 - 381265330043 i)/10^12); (2) H = LLRRLLR on P = LR (b_0 = 2): z_0 = ((496500834804 -
  928067324323 i)/10^12, (962423276032 - 136550055502 i)/10^12); (3) H = LLLRRRRLLLR on P = LR (b_0 = 2): z_0 = ((503876607600 -
  966117214907 i)/10^12, (957619481326 - 224392822176 i)/10^12); (4) H = LLLR on P = LLRR (b_0 = 0): z_0 = ((356251674185 -
  805532277159 i)/10^12, (745889731504 - 443392924755 i)/10^12); (5) H = LLLLRR on P = LLLRRR (b_0 = 0): z_0 = ((349975519057 -
  695930555716 i)/10^12, (614137267646 - 504843837449 i)/10^12). With Delta V_k = V(H P^k) - (k + b_0) V(P), gold_sil_brz_settled
  asserts |(Delta V_{k-1} - Delta V_{k-2})/(Delta V_k - Delta V_{k-1}) - lambda_+| < 10^-7 at k = 12 (lambda_+ = (5 + sqrt(21))/2),
  k = 9 (lambda_+ = 9 + 4 sqrt(5)), and k = 8 (lambda_+ = (u_{max} + sqrt(u_{max}^2 - 4))/2). M51 refile disclosure: refiles Q0029
  (AGY-C68, c636884fa) by printing all five explicit k_0 = 2 orbit seeds verbatim and replacing the heuristic angle search in both
  producer and countercheck with direct Newton polishing from z_0.
- imports: none
- premises on main: B98, B371, B377, B381, B1876, B1881, B1983, B1985, B1993, B1994, B2000, B2001, B2004, B2008, P-374, P-630,
  P-775, P-882
- decisive script: relays/agy_2026-12-24_c113/c113_exact_cyclotomic_weil_markoff_jacobian_and_p775_producer.py,
  SHA-256 3842bf8c08aa8aab, depends on the standard library, sympy, and mpmath, run as
  python3 relays/agy_2026-12-24_c113/c113_exact_cyclotomic_weil_markoff_jacobian_and_p775_producer.py,
  output SHA-256 41679863f6056a8d
- decisive lines: 4 lines marked "DECISIVE:", SHA-256 41679863f6056a8d
- failing control: python3 relays/agy_2026-12-24_c113/c113_control_standalone.py
- second computation: fam3-v1-high-01 disjoint cold-room countercheck relays/agy_2026-12-24_c113/c113_countercheck.py
  (SHA-256 ccbc62c7adc1ba44, stdout SHA-256 0d76bdcf48296e73, JSON output SHA-256 13f23be5d0b02320, zero shared imports,
  Fourier-dual momentum-basis exact cyclotomic DomainMatrix over QQ(zeta_{lcm(N,3)}) for N in {3, 5, 7, 9, 15} and 48-digit mpmath
  eigh for N = 27 and p in {3..23}, dual-number dW_{6,tr} Jacobian and Sturm root count, and reciprocal cluster X-chart (alpha, beta)
  = (1/u, 1/v) seeded directly from the 5 explicit z_0 seeds via (1/u_0, 1/v_0) plus symmetric half-step T_1^-3 = T_2^3 Groebner
  resultant over ZZ[u], agrees with 0 discrepancies and 5/5 RPF controls caught)
- already on main?: git grep sweep for "536237053723|gold_sil_brz_settled|192359" on origin/main (c44f33ee8) returns 0 hits:
  refiles Q0029 per M51 with all five explicit k_0 = 2 orbit seed coordinates printed verbatim on the card; closest arcs B371, B377,
  B381, B1876 (SnapPy Golden settling to 4 digits, leaving higher precision and non-Golden grounds open in P-775), B2000, and B2008
- what would make it fail: hom_comm_ok=False, paired_mod4_eq1 != [5, 13, 17], chiral_split_mod4_eq3 != [3, 7, 11, 19, 23],
  all_3k_index_plus2=False, exact_spectra_ok=False, degenerate_on_tree != [[3, 3, 3]], any of the 5 explicit z_0 seeds failing Newton
  convergence or settling to lambda_+ within 10^-7, sil_4catalan=False, or bronze_tr_minpoly != [1, -114, 4264, -58910, 192359]
