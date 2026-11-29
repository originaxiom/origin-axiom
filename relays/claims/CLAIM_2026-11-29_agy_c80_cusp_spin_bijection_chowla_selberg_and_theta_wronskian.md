# CLAIM CARD — Spin-structure 1 + 3 bijection and unconditional Z^3 mixed-sign Markoff orbit proof (B1993), Chowla-Selberg 432 spin-theta law and systole-vs-nome scale separation (B1992), C-symmetry vanishing E_2_hat(omega) = 0 vs P-631 y^1 obstruction, and level-3 theta Wronskian det J_Theta(tau) = 2 theta_00(0|tau) eta(tau)^8 (0 of 19)

- card id: new
- seat code: fam3-v1-high-01
- seat, branch, commit: fam3-v1-high-01, agy/cusp-action-2026-11-20, 945ece1bfc5ca240e1ebadffa951b22e1a3280f5
- kind: theorem
- touches: P-630, P-631, P-882
- effect: conditions — P-630, P-631, and P-882 (proves in SL(2, Z) for the commutator generators A_0 = L R = [[2, 1], [1, 1]] and
  B_0 = (R L)^(-1) = [[2, -1], [-1, 1]] with K_bdry = [A_0, B_0] = [[-1, -6], [0, -1]] of trace -2 that lifting across the 4 spin
  characters (eps_1, eps_2) in {+1, -1}^2 = Hom(F_2, {+-1}) preserves K_bdry and splits (tr A, tr B, tr(A B)) into 1 fixed lift
  (+3, +3, +3) plus 3 mixed lifts {(+3, -3, -3), (-3, +3, -3), (-3, -3, +3)} permuted as S_3 (order 6) in equivariant bijection
  with Jacobi's 1 odd [1, 1] and 3 even {[1, 0], [0, 1], [0, 0]} theta characteristics under L and R, and proves unconditionally
  over Z^3 via (a c - b) b = a^2 + c^2 > 0 on positive Markoff triples that Vieta moves factor equivariantly on M_+ x Sigma_4 so
  every mixed-sign integer solution of x^2 + y^2 + z^2 = x y z descends into {(3, -3, -3), (-3, 3, -3), (-3, -3, 3)} cycled by
  C = R^(-1) o L (resolving B1993's global mixed-orbit question across all Z^3, with exact box verification [70, 210, 280] for
  max |entry| <= 3000); proves symbolically over Q(omega) at j(omega) = 0 (Legendre ratio mu_L^2 - mu_L + 1 = 0) that
  |theta_00| = |theta_01| = |theta_10| and ((|theta_00|^4 + |theta_01|^4 + |theta_10|^4) / |eta|^4)^3 = 432, verifies Chowla-Selberg
  |eta(omega)| = 3^(1/8) Gamma(1/3)^(3/2) / (2 pi) to < 10^(-70), and certifies exact rational interval separation (scale 10^6)
  between B1992's algebraic systole decay exp(-l_sys) = (7 - 3 sqrt(5)) / 2 in [145898, 145899] / 10^6 and transcendental modular
  nome |q_mod(omega)| = exp(-pi sqrt(3)) in [4333, 4334] / 10^6 (ratio in [33, 34]); proves symbolically that P-631's bosonic E_2
  square carries y^1 cusp coefficient 2 pi zeta(3) / 45 != 0 whereas weight-2 C-covariance at tau = omega ((omega + 1)^2 = omega
  != 1) forces E_2_hat(omega, bar(omega)) = 0 (E_2(omega) = 2 sqrt(3) / pi, verified to < 10^(-70)) and fermionic spin cancellation
  theta_00^4 - theta_01^4 - theta_10^4 = 0 across all 61 integer p-series coefficients through u^180 (q_mod^30); and proves the
  exact polynomial q-series Wronskian identity det J_Theta(tau) = 2 theta_00(0|tau) eta(tau)^8 through u^180 (q_mod^30, giving
  (|det J_Theta(omega)| / |eta(omega)|^9)^3 = 16), invariant to < 10^(-70) under independent bi-unitary scrambling
  U_L J_Theta(omega) U_R^dag, with certified rational singular-value enclosures sigma_2 / sigma_1 in [481251, 481252] / 10^6 and
  sigma_3 / sigma_1 in [412668, 412669] / 10^6)
- scope: frame: no frame (SL(2, Z) commutator lifts Hom(F_2, {+-1}), global integer Markoff cusp X_{-2}(Z) subset Z^3, equianharmonic
  cusp torus tau = omega = (-1 + i sqrt(3)) / 2, and level-3 theta jet matrix J_Theta(tau)); object: 1 + 3 spin-theta bijection Phi,
  global mixed-sign Markoff orbit on Z^3, Chowla-Selberg eta-Gamma invariant and 432 spin-cube ratio, non-holomorphic E_2_hat(omega)
  vs P-631 bosonic y^1 term, and 3 x 3 Wronskian J_Theta(tau); reach: class; hypotheses: exact integer, rational, polynomial q-series,
  symbolic Q(omega), and 80-to-100-digit interval-certified mpmath arithmetic in stdlib, sympy, and mpmath (0 AST float/complex
  literals, 0 JSON floats, 0 BOTH-LITERAL comparisons, strictly 0 of 19)
- identifications: none
- definitions: In SL(2, Z), L = [[1, 1], [0, 1]], R = [[1, 0], [1, 1]], S = [[0, 1], [-1, 0]], A_0 = L R = [[2, 1], [1, 1]], B_0 =
  (R L)^(-1) = [[2, -1], [-1, 1]], and K_bdry = A_0 B_0 A_0^(-1) B_0^(-1) = [[-1, -6], [0, -1]] (tr K_bdry = -2). Nielsen moves
  n_L(A, B) = (A, B A) and n_R(A, B) = (B A, B) induce Vieta moves v_L(x, y, z) = (x, z, x z - y) and v_R(x, y, z) = (z, y, y z - x)
  on (x, y, z) = (tr A, tr B, tr(A B)) satisfying x^2 + y^2 + z^2 - x y z = tr K_bdry + 2 = 0. Across (eps_1, eps_2) in {+1, -1}^2,
  (A, B) = (eps_1 A_0, eps_2 B_0) gives sign triples s = (eps_1, eps_2, eps_1 eps_2) in Sigma_4 = {(1, 1, 1), (1, -1, -1),
  (-1, 1, -1), (-1, -1, 1)} mapped by Phi((1, 1, 1)) = (1, 1), Phi((1, -1, -1)) = (1, 0), Phi((-1, 1, -1)) = (0, 1), and
  Phi((-1, -1, 1)) = (0, 0) onto Jacobi theta characteristics theta_[a,b](z|tau) = sum_{n in Z} exp(pi i (n + a/2)^2 tau +
  2 pi i (n + a/2)(z + b/2)), with modular permutations theta_L(a, b) = (a, (b + a + 1) mod 2) and theta_R(a, b) =
  ((a + b + 1) mod 2, b). Writing x = 3 s_1 a, y = 3 s_2 b, z = 3 s_3 c with (a, b, c) in Z_{>0}^3 solving a^2 + b^2 + c^2 =
  3 a b c (equivalently scaled u = 3 a solving u^2 + v^2 + w^2 = u v w), positivity (u w - v) v = u^2 + w^2 > 0 keeps u w - v > 0
  under all Vieta moves while C = v_R^(-1) o v_L cycles {(3, -3, -3), (-3, -3, 3), (-3, 3, -3)}. At tau = omega = (-1 + i sqrt(3))/2
  (fixed by C(tau) = -1 / (tau + 1)), q_th = exp(pi i tau), q_mod = q_th^2, u = exp(pi i tau / 3), p = u^3 = q_th, eta(tau) =
  q_th^(1/12) prod_{n>=1}(1 - q_mod^n), mu_L = (theta_10 / theta_00)^4, j(mu_L) = 256 (mu_L^2 - mu_L + 1)^3 / (mu_L^2 (mu_L - 1)^2),
  l_sys = 2 arccosh(3/2) so exp(-l_sys) = (7 - 3 sqrt(5)) / 2, P-631's normalized Eisenstein constant mode at s = 2 is c_0(2; y) =
  2 zeta(4) (y / pi)^2 + (pi / 2)(zeta(3) / pi^2) y^(-1), E_2_hat(tau, bar(tau)) = E_2(tau) - 3 / (pi Im(tau)), and for m, r in
  {0, 1, 2}, Theta_m(z|tau) = sum_{k == m mod 3} u^(k^2) exp(2 pi i k z) has jet matrix J_Theta(tau)_{m, r} =
  (2 pi i)^(-r) d_z^r Theta_m(0|tau) = sum_{k == m mod 3} k^r u^(k^2) with ordered singular values sigma_1 >= sigma_2 >= sigma_3 > 0.
  The 4 decisive lines report E1 (spin bijection, S_3 order 6, Z^3 proof, box <= 3000 counts [70, 210, 280]), E2 (Chowla-Selberg,
  spin_eta_cube = 432, 10^6 brackets [145898, 145899], [4333, 4334], and ratio [33, 34]), E3 (P-631 y^1 = 2 pi zeta(3) / 45 != 0,
  E_2_hat(omega) = 0, and spin sum = 0 to u^180), and E4 (Wronskian to u^180, det_eta9_cube = 16, bi-unitary scrambling, and 10^6
  enclosures [481251, 481252] and [412668, 412669]).
- imports: none
- premises on main: B1607, B1992, B1993, B1998, B2008, P-630, P-631, P-882
- decisive script: relays/agy_2026-11-29_c80/c80_cusp_spin_bijection_chowla_selberg_and_theta_wronskian_producer.py,
  SHA-256 8de82b40cdf8d372, depends on the standard library, sympy, and mpmath, run as
  python3 relays/agy_2026-11-29_c80/c80_cusp_spin_bijection_chowla_selberg_and_theta_wronskian_producer.py,
  output SHA-256 a9229619fc187838
- decisive lines: 4 lines marked "DECISIVE:", SHA-256 cdb27605e45e1767
- failing control: python3 relays/agy_2026-11-29_c80/c80_control.py
- second computation: fam3-v1-high-01 disjoint cold-room countercheck relays/agy_2026-11-29_c80/c80_countercheck.py
  (SHA-256 178179059a7d5c2b, stdout SHA-256 211a08eacab33f75, JSON output SHA-256 431d2a15c51d6d7f, zero shared imports,
  independent mod-3 / sign-octant proof + greedy Vieta descent on all 280 solutions in [-3000, 3000]^3 + nonzero elliptic z_0 =
  1/7 + 2i/11 theta equivariance across all 4 characteristics including odd [1, 1] to < 10^(-70), Euler pentagonal-number series at
  tau_* = (1 + i sqrt(3))/2 + mixed-exponential Takahasi-Mori quadrature u = exp(t - exp(-t)) for Gamma(1/3) to < 10^(-70), pure
  Python integer-list Jacobi triple-product spin cancellation to u^180 + 1D Poisson integral derivation of P-631's 2 pi zeta(3)/45
  + Lambert series E_2_hat(tau_*) = 0, and pure Python integer-list Wronskian convolution to u^180 + skew-Hermitian Cayley and 5
  seeded Box-Muller Ginibre QR Haar unitary scramblings in U(3) with Aberth-Ehrlich singular values confirming det_eta9_cube = 16,
  [481251, 481252], and [412668, 412669] with 0 discrepancies and 5/5 RPF gates passed)
- already on main?: git grep sweep for "Chowla-Selberg|432|J_Theta|Wronskian|481251|412668" on origin/main (f8329dc97): B1993 found
  70 positive and 210 mixed-sign Markoff triples up to height 3000 empirically and left open whether all mixed-sign solutions in Z^3
  lie in one <L, R>-orbit and how 1 + 3 maps to spin structures; B1992 proved the punctured-torus uniformization of X_{-2}(C) and
  systole 2 arccosh(3/2) without computing Chowla-Selberg |eta(omega)|, the 432 spin-theta law, or the ~33x systole-vs-nome ratio;
  P-631 (Q0013) proved the bosonic E_2 square y^1 obstruction without C-symmetry vanishing E_2_hat(omega) = 0; and no arc on main
  proves the level-3 theta Wronskian det J_Theta(tau) = 2 theta_00(0|tau) eta(tau)^8 or its [481251, 481252] / [412668, 412669]
  singular-value hierarchy bounds
- what would make it fail: any spin lift (eps_1 A_0, eps_2 B_0) failing tr[A, B] = -2 or failing equivariant bijection Phi with
  theta_[a,b] under L or R, or any nonzero integer solution of x^2 + y^2 + z^2 = x y z escaping the two orbits (3, 3, 3) and
  (3, -3, -3); |eta(omega)| deviating from 3^(1/8) Gamma(1/3)^(3/2) / (2 pi), spin-eta cube != 432, or systole/nome 10^6 brackets
  deviating from [145898, 145899] and [4333, 4334]; E_2_hat(omega) != 0 or any coefficient of theta_00^4 - theta_01^4 - theta_10^4
  up to u^180 != 0; or det J_Theta(u) != 2 theta_00(u^3) eta(u^6)^8 up to u^180, det_eta9_cube != 16, bi-unitary scrambling drift
  >= 10^(-70), or singular-value ratios leaving [481251, 481252] or [412668, 412669]; standalone c80_control.py flips one spin sign
  and omits E_2_hat's -3/(pi y) connection, obtaining q^0 coeff 2 != 0 and bare_E2_zero = False and exiting 1
