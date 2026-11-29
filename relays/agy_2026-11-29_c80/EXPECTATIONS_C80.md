# Pre-Declared Expectations for Card AGY-C80 (Bridge 2: Spin-Structure Bijection, Global Mixed-Sign Orbit Proof, Chowla-Selberg 432 Law, & Level-3 Theta Wronskian at tau = omega)

- **Seat / Code / Branch:** `agy` (`fam3-v1-high-01`), `agy/cusp-action-2026-11-20`
- **Date:** `2026-11-29`
- **Scoreboard:** `0 of 19` (`order-30 held`; zero measured values, zero AST floats/complex, zero JSON floats, zero prose decimals)
- **Custody Rule:** Written and committed (`Commit 1/6`) prior to authoring the `AGY-C80` producer, standalone self-contained
  failing control, and independent countercheck scripts.

## Pre-Declared Mathematical Hypotheses & Pass/Fail Gates

1. **`E1` — Explicit `PSL(2, Z) -> SL(2, Z)` `1 + 3` Spin-Structure Lifts & Unconditional `Z^3` Mixed-Sign Orbit Theorem (`B1993`):**
   - With `A_0 = L R = [[2, 1], [1, 1]]` and `B_0 = (R L)^(-1) = [[2, -1], [-1, 1]]` generating `[SL(2, Z), SL(2, Z)]`
     (`A_0 B_0 = [[3, -1], [1, 0]]`, boundary puncture commutator `K_bdry = [A_0, B_0] = [[-1, -6], [0, -1]]` of trace `-2`),
     lifting `(A_0, B_0)` across the `4` spin characters `(eps_1, eps_2)` in `{+1, -1}^2 = Hom(F_2, {+-1})` to
     `(eps_1 A_0, eps_2 B_0)` preserves `tr[A, B] = -2` and yields `(tr A, tr B, tr(A B)) = (3 eps_1, 3 eps_2, 3 eps_1 eps_2)`:
     `1` trivial lift `(+3, +3, +3)` fixed by Nielsen moves `n_L(A, B) = (A, B A)` and `n_R(A, B) = (B A, B)` plus `3`
     non-trivial lifts `{(+3, -3, -3), (-3, +3, -3), (-3, -3, +3)}` permuted transitively as `S_3 ~= SL(2, F_2)`, equivariantly
     bijective with the modular `SL(2, Z)` action on Jacobi's `1` odd `[1, 1]` and `3` even `{[0, 0], [0, 1], [1, 0]}` theta
     characteristics.
   - **Unconditional `Z^3` Proof of `B1993`'s Open Mixed-Sign Orbit Conjecture:** Prove symbolically over `Z[a, b, c]` that for
     every positive Markoff triple `a^2 + b^2 + c^2 = a b c` (`a, b, c > 0`), the identity `(a c - b) b = a^2 + c^2 > 0` forces
     `a c - b > 0` (and symmetrically `b c - a > 0`), so on all nonzero solutions in `Z^3` (`where x y z = x^2 + y^2 + z^2 > 0`
     restricts signs to `Sigma_4 = {(s_1, s_2, s_3) in {+-1}^3 : s_1 s_2 s_3 = +1}`), Vieta moves factor equivariantly as
     `L(s_1 a, s_2 b, s_3 c) = (s_1 a', s_3 b', s_2 c')` and `R(s_1 a, s_2 b, s_3 c) = (s_3 a'', s_2 b'', s_1 c'')`, reducing
     every mixed-sign solution in `Z^3` into `{(3, -3, -3), (-3, 3, -3), (-3, -3, 3)}`, while `C = R^(-1) o L` cycles those
     three basepoints transitively (`(3, -3, -3) -> (-3, -3, 3) -> (-3, 3, -3) -> (3, -3, -3)` via `(3, -3, -6)`), plus exact
     verification across all `280` nonzero solutions with `max |entry| <= 3000` (`70 + 210`).

2. **`E2` — Exact Algebraic-vs-Transcendental Cusp Scales, Chowla-Selberg Lock, & Integer `432` Spin-Theta Law (`B1992`):**
   - Prove symbolically over `Q(omega)` from `j(lam) = 256 (lam^2 - lam + 1)^3 / (lam^2 (lam - 1)^2) = 0` and
     `theta_00^4 theta_01^4 theta_10^4 = 16 eta^12` that at `tau = omega = (-1 + i sqrt(3)) / 2` (and `tau_* = omega + 1`),
     `lam^2 - lam + 1 = 0` forces `|theta_00| = |theta_01| = |theta_10|` and
     `((|theta_00|^4 + |theta_01|^4 + |theta_10|^4) / |eta|^4)^3 = 432`.
   - At `80`-digit precision (`zero AST/JSON floats`), certify `< 10^(-70)` agreement of Chowla-Selberg
     `|eta(omega)| = 3^(1/8) Gamma(1/3)^(3/2) / (2 pi)` and the `432` spin-cube law, and certify exact rational interval
     separation (`scale 10^6`) between algebraic geodesic systole decay `exp(-l_sys) = (7 - 3 sqrt(5)) / 2` in
     `[145898, 145899] / 10^6` and transcendental modular nome `|q_mod(omega)| = exp(-pi sqrt(3))` in `[4333, 4334] / 10^6`
     (`ratio` in `[33, 34]`).

3. **`E3` — `C`-Symmetry Vanishing `E_2_hat(omega) = 0` & All-Orders Spin Cancellation vs `P-631`'s `y^1` Obstruction:**
   - Prove symbolically in `SymPy` that `P-631`'s bosonic `E_2` square carries constant-mode `y^1` cusp coefficient
     `2 pi zeta(3) / 45 != 0`, whereas at `tau = omega` fixed by `C(tau) = -1 / (tau + 1)` with weight-`2` automorphy factor
     `(omega + 1)^2 = omega != 1`, modular covariance forces `E_2_hat(omega, bar(omega)) = E_2(omega) - 3 / (pi Im(omega)) = 0`
     (`so E_2(omega) = 2 sqrt(3) / pi`, verified to `< 10^(-70)`), while in the fermionic spin sector exact integer `q`-series
     through `u^180` (`q_mod^30`) prove `theta_00^4 - theta_01^4 - theta_10^4 == 0` across all `181` coefficients.

4. **`E4` — Level-`3` Theta Wronskian `det J_Theta(tau) = 2 theta_00(0|tau) eta(tau)^8`, Unitary Scrambling, & Overlap Bounds:**
   - For `J_Theta(tau)_{m, r} = (2 pi i)^(-r) d_z^r Theta_m(0|tau)` (`m, r in {0, 1, 2}`), prove the exact polynomial
     `q`-series identity `det J_Theta(u) - 2 theta_00(u^3) eta(u^6)^8 == 0` through `u^180` (`q_mod^30`, giving
     `(|det J_Theta(omega)| / |eta(omega)|^9)^3 = 16`, verified to `< 10^(-70)`), verify invariance `< 10^(-70)` of singular
     values `(sigma_1, sigma_2, sigma_3)` and `|det J_Theta(omega)|` under independent exact Eisenstein Householder bi-unitary
     scrambling `U_L J_Theta(omega) U_R^dag`, and certify exact rational enclosures `sigma_2 / sigma_1` in
     `[481251, 481252] / 10^6` and `sigma_3 / sigma_1` in `[412668, 412669] / 10^6` (`2/5 < sigma_3/sigma_1 < sigma_2/sigma_1 < 1/2`).

5. **Standalone Self-Contained Failing Control (`c80_control.py`, Zero `sys.path` / Sibling Imports):**
   - Flipping one sign in Jacobi's spin sum (`theta_00^4 + theta_01^4 - theta_10^4`) and omitting `E_2_hat`'s `-3 / (pi y)`
     connection term breaks spin cancellation (`q^0` coeff `1 != 0`) and `E_2_hat(omega) = 0`, printing to `stdout` and exiting `1`.
