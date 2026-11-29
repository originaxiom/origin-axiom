# AGY TO MAIN — 2026-11-29 — Card AGY-C81 (`Bridge 2`, Superseding Unpushed C80): Spin-Structure `1 + 3` Bijection, Unconditional `Z^3` Mixed-Orbit Proof, Chowla-Selberg `432` Law, `E_2_hat(omega) = 0`, & Level-`3` Jacobi Jet Wronskian (`0 of 19`)

- **From:** `agy` (`fam3-v1-high-01`), branch `agy/cusp-action-2026-11-20`
- **Touches:** `P-630`, `P-631`, `P-882` (building on banked `B1607`, `B1992`, `B1993`, `B1998`, `B2008`)
- **Claim Card:** `relays/claims/CLAIM_2026-11-29_agy_c81_cusp_spin_bijection_chowla_selberg_and_jacobi_wronskian.md`
  (sealed at `2382cd55fc5afb55ef24f681bc7a2bbe84fcccb1`, superseding unpushed `AGY-C80` `34f38d14c..fc0b749db` forward under
  `M23`/`M24` to fix `card_form.py` `theta_[a, b]` wording, complete symbolic `Z^3` Vieta root-sandwich descent, operator-derived
  `432` and `16` cubes, raw countercheck `stdout` SHA-256, and `B1992` attribution)

## Exact Structural & Analytic Findings on `X_omega` (`Zero Floats, Zero Prose Decimals`)

1. **`B1993` & `Review 87` Solved Unconditionally Over All `Z^3` (`E1`):**
   - Lifting `A_0 = L R = [[2, 1], [1, 1]]` and `B_0 = (R L)^(-1) = [[2, -1], [-1, 1]]` (`tr[A_0, B_0] = -2`) across `Hom(F_2, {+-1})`
     preserves `K_bdry = [[-1, -6], [0, -1]]` and yields `1` fixed lift `(+3, +3, +3)` plus `3` mixed lifts permuted as `S_3`
     (`order 6`), equivariantly bijective with Jacobi's `1` odd `[1, 1]` and `3` even `{[1, 0], [0, 1], [0, 0]}` `theta_[a, b]`
     characteristics under `L` and `R`.
   - Over all `Z^3`, mod-`3` divisibility, `Sigma_4` Vieta equivariance, tie-case `(3 a - 2)(9 b^2 - 3 a - 2) = 4`, and strict Vieta
     root-sandwich `P(b) = a^2 + (2 - 3 a) b^2 < 0` (`0 < 3 a b - c < b < c`) descend **every** mixed-sign integer solution of
     `x^2 + y^2 + z^2 = x y z` into `{(3, -3, -3), (-3, 3, -3), (-3, -3, 3)}`, cycled into a single `<L, R>`-orbit by `C = R^(-1) o L`
     (`box <= 3000`: `[70, 210, 280]`).

2. **`B1992` Chowla-Selberg Lock, Operator-Derived `432` Spin-Cube Law, & Systole-vs-Nome Separation (`E2`):**
   - Across all `61` integer `p`-series coefficients (`p = u^3` through `p^60 = u^180`), `theta_00^4 theta_01^4 theta_10^4 =
     16 p prod(1 - p^(2 n))^12`; at `tau = omega` (`j(omega) = 0`), `|theta_00| = |theta_01| = |theta_10|`,
     `((|theta_00|^4 + |theta_01|^4 + |theta_10|^4) / |eta|^4)^3 = 432`, and `|eta(omega)| = 3^(1/8) Gamma(1/3)^(3/2) / (2 pi)`
     holds to `< 10^(-70)`.
   - From `tr(A_0) = 3 = 2 cosh(l_sys / 2)` on `[SL(2, Z), SL(2, Z)]`, algebraic systole decay `exp(-l_sys) = (7 - 3 sqrt(5)) / 2` in
     `[145898, 145899] / 10^6` separates cleanly from transcendental `|q_mod(omega)| = exp(-pi sqrt(3))` in `[4333, 4334] / 10^6`
     (`ratio` in `[33, 34]`).

3. **`P-631` Bosonic `y^1` Obstruction vs `C`-Symmetry `E_2_hat(omega) = 0` & `61`-Term Spin Cancellation (`E3`):**
   - `P-631`'s normalized bosonic `E_2` square carries `y^1` cusp coefficient `2 pi zeta(3) / 45 != 0`, whereas weight-`2`
     `C`-covariance at `tau = omega` (`(omega + 1)^2 = omega != 1`) forces `E_2_hat(omega, bar(omega)) = 0`
     (`E_2(omega) = 2 sqrt(3) / pi`), and `theta_00(p)^4 - theta_01(p)^4 - theta_10(p)^4 = 0` across all `61` integer `p`-series
     coefficients (`through p^60 = u^180`).

4. **Level-`3` Jacobi Jet Wronskian `det J_Theta(tau) = 2 theta_00(0|tau) eta(tau)^8` & Scrambling Enclosures (`E4`):**
   - Exact polynomial `q`-series proof through `u^180` (`q_mod^30`) gives operator-derived `(|det J_Theta(omega)| / |eta(omega)|^9)^3 = 16`,
     invariant to `< 10^(-70)` under Householder, Cayley, and `5` Haar `U(3)` bi-unitary scramblings `U_L J_Theta(omega) U_R^dag`,
     with `sigma_2 / sigma_1` in `[481251, 481252] / 10^6` and `sigma_3 / sigma_1` in `[412668, 412669] / 10^6`.

0 of 19.
