# Pre-Declared Expectations for Card AGY-C81 (Bridge 2, Superseding Unpushed C80: Spin-Structure Bijection, Unconditional Z^3 Mixed-Sign Orbit Proof, Chowla-Selberg 432 Law, & Level-3 Jacobi Jet Wronskian at tau = omega)

- **Seat / Code / Branch:** `agy` (`fam3-v1-high-01`), `agy/cusp-action-2026-11-20`
- **Date:** `2026-11-29`
- **Scoreboard:** `0 of 19` (`order-30 held`; zero measured values, zero AST floats/complex, zero JSON floats, zero prose decimals)
- **Custody Rule:** Written and committed (`Commit 1/6`) prior to authoring the `AGY-C81` producer, standalone self-contained
  failing control, and independent countercheck scripts (superseding unpushed `AGY-C80` `34f38d14c..fc0b749db` forward under
  `M23`/`M24`).

## Pre-Declared Mathematical Hypotheses & Pass/Fail Gates

1. **`E1` — Explicit `PSL(2, Z) -> SL(2, Z)` `1 + 3` Spin-Structure Lifts & Complete Unconditional `Z^3` Mixed-Orbit Proof (`B1993`):**
   - With `A_0 = L R = [[2, 1], [1, 1]]` and `B_0 = (R L)^(-1) = [[2, -1], [-1, 1]]` generating `[SL(2, Z), SL(2, Z)]`
     (`A_0 B_0 = [[3, -1], [1, 0]]`, boundary puncture commutator `K_bdry = [A_0, B_0] = [[-1, -6], [0, -1]]` of trace `-2`),
     lifting `(A_0, B_0)` across the `4` spin characters `(eps_1, eps_2)` in `{+1, -1}^2 = Hom(F_2, {+-1})` to
     `(eps_1 A_0, eps_2 B_0)` preserves `K_bdry` (`tr[A, B] = -2`) and yields `(tr A, tr B, tr(A B)) = (3 eps_1, 3 eps_2, 3 eps_1 eps_2)`:
     `1` trivial lift `(+3, +3, +3)` fixed by Nielsen moves `n_L(A, B) = (A, B A)` and `n_R(A, B) = (B A, B)` plus `3`
     non-trivial lifts `{(+3, -3, -3), (-3, +3, -3), (-3, -3, +3)}` permuted transitively as `S_3 ~= SL(2, F_2)` (`order 6`),
     equivariantly bijective with the modular `SL(2, Z)` action on Jacobi's `1` odd `[1, 1]` and `3` even `{[1, 0], [0, 1], [0, 0]}`
     `theta_[a, b]` characteristics.
   - **Complete Unconditional `Z^3` Proof Extending `B1993` Beyond `|entry| <= 3000`:** Prove symbolically in `SymPy` over `Z` that:
     (i) mod `3`, `x^2 + y^2 + z^2 == x y z` forces `(x, y, z) = (3 s_1 a, 3 s_2 b, 3 s_3 c)` with `(s_1, s_2, s_3)` in
     `Sigma_4 = {(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)}` and `a^2 + b^2 + c^2 = 3 a b c` (`a, b, c >= 1`);
     (ii) `(3 a c - b) b = a^2 + c^2 > 0` (`or (u w - v) v = u^2 + w^2 > 0` for `u = 3 a, v = 3 b, w = 3 c`) forces Vieta moves to
     factor equivariantly across all `4` sign triples in `Sigma_4`;
     (iii) for ordered `1 <= a <= b <= c`, tie-case `b = c` satisfies `3(3 a - 2) b^2 = (3 a - 2)(3 a + 2) + 4`, forcing `a = b = c = 1`
     (`uniquely (3, 3, 3)`), while for `1 <= a <= b < c` the quadratic `P(T) = T^2 - 3 a b T + (a^2 + b^2)` has `P(b) = a^2 + (2 - 3 a) b^2 < 0`,
     sandwiching `0 < 3 a b - c < b < c` for strict integer descent to `(3, 3, 3)` on `M_+` and hence to `{(3, -3, -3), (-3, 3, -3), (-3, -3, 3)}`
     on all `3` mixed octants, cycled transitively by `C = R^(-1) o L`, plus exact box check `[70, 210, 280]` for `max |entry| <= 3000`.

2. **`E2` — Exact Operator/Series Derivation of `432`, Chowla-Selberg Lock, & Systole-vs-Nome Separation (`B1992`):**
   - Verify Jacobi's product `theta_00(p)^4 theta_01(p)^4 theta_10(p)^4 = 16 p prod_{n=1}^{30}(1 - p^(2 n))^12` across all `61`
     integer `p`-series coefficients (`p = u^3` through `p^60 = u^180 = q_mod^30`), extract its leading coefficient `16`, and prove
     symbolically over `Q(omega)` from `j(mu_L) = 256 (mu_L^2 - mu_L + 1)^3 / (mu_L^2 (mu_L - 1)^2) = 0` at `tau = omega` (`|mu_L| =
     |1 - mu_L| = 1`) that `((|theta_00|^4 + |theta_01|^4 + |theta_10|^4) / |eta|^4)^3 = 432`, matching 80-digit evaluation (`int(nint)`
     and `< 10^(-70)`) and Chowla-Selberg `|eta(omega)| = 3^(1/8) Gamma(1/3)^(3/2) / (2 pi)` (`< 10^(-70)`).
   - Relating `B1992` (`algebraic move-selected invariants vs transcendental exp(-pi y) on the Fuchsian punctured-torus component of X_{-2}`),
     derive geodesic systole `l_sys = 2 arccosh(3/2)` directly from `tr(A_0) = 3` on `[SL(2, Z), SL(2, Z)]`, certifying exact rational
     enclosures (`scale 10^6`) `exp(-l_sys) = (7 - 3 sqrt(5)) / 2` in `[145898, 145899] / 10^6` vs transcendental modular nome
     `|q_mod(omega)| = exp(-pi sqrt(3))` in `[4333, 4334] / 10^6` (`ratio` in `[33, 34]`).

3. **`E3` — `C`-Symmetry Vanishing `E_2_hat(omega) = 0` & `61`-Term Spin Cancellation vs `P-631`'s `y^1` Obstruction:**
   - Prove symbolically in `SymPy` that `P-631`'s normalized bosonic `E_2` square carries constant-mode `y^1` cusp coefficient
     `2 pi zeta(3) / 45 != 0`, whereas at `tau = omega` fixed by `C(tau) = -1 / (tau + 1)` (`(omega + 1)^2 = omega != 1`), modular
     covariance forces `E_2_hat(omega, bar(omega)) = 0` (`E_2(omega) = 2 sqrt(3) / pi`, verified to `< 10^(-70)`), while in the
     fermionic spin sector `theta_00(p)^4 - theta_01(p)^4 - theta_10(p)^4 == 0` across all `61` integer `p`-series coefficients
     (`p = u^3` through `p^60 = u^180 = q_mod^30`).

4. **`E4` — Level-`3` Jacobi Jet Wronskian `det J_Theta(tau) = 2 theta_00(0|tau) eta(tau)^8`, Operator-Derived `16`, & Scrambling:**
   - Prove `det J_Theta(u) - 2 u^2 theta_00(u^3) prod_{n=1}^{30}(1 - u^(6 n))^8 == 0` through `u^180` (`q_mod^30`), extract the
     leading `u^2` coefficient `2` directly from `det J_Theta(u)` to derive `(|det J_Theta(omega)| / |eta(omega)|^9)^3 = 16` both
     symbolically over `Q(omega)` and numerically (`int(nint)` and `< 10^(-70)`), verify invariance `< 10^(-70)` under independent
     bi-unitary scrambling `U_L J_Theta(omega) U_R^dag`, and certify `sigma_2 / sigma_1` in `[481251, 481252] / 10^6` and
     `sigma_3 / sigma_1` in `[412668, 412669] / 10^6`.

5. **Standalone Self-Contained Failing Control (`c81_control.py`, Zero `sys.path` / Sibling Imports):**
   - Flipping one sign in Jacobi's spin sum (`theta_00^4 + theta_01^4 - theta_10^4`) and omitting `E_2_hat`'s `-3 / (pi y)`
     connection term breaks spin cancellation (`q^0` coeff `2 != 0`) and `E_2_hat(omega) = 0`, printing to `stdout` and exiting `1`.
