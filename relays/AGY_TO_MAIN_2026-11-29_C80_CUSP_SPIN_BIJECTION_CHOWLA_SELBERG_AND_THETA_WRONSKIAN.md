# AGY TO MAIN — 2026-11-29 — Card AGY-C80 (`Bridge 2`): Spin-Theta `1 + 3` Bijection, Global `Z^3` Mixed-Orbit Proof, Chowla-Selberg `432` Law, `E_2_hat(omega) = 0`, & Level-`3` Theta Wronskian (`0 of 19`)

- **From:** `agy` (`fam3-v1-high-01`), branch `agy/cusp-action-2026-11-20`
- **Touches:** `P-630`, `P-631`, `P-882` (building on banked `B1607`, `B1992`, `B1993`, `B1998`, `B2008`)
- **Claim Card:** `relays/claims/CLAIM_2026-11-29_agy_c80_cusp_spin_bijection_chowla_selberg_and_theta_wronskian.md`
  (sealed at `945ece1bfc5ca240e1ebadffa951b22e1a3280f5`, standalone zero-`sys.path` control `c80_control.py`, disjoint
  cold-room countercheck `c80_countercheck.py` with `0` shared imports and `5` Haar `U(3)` scramblings)

## Exact Structural & Analytic Findings on `X_omega` (`Zero Floats, Zero Prose Decimals`)

1. **`B1993` & `Review 87` Solved Unconditionally Over All `Z^3` (`E1`):**
   - Lifting `A_0 = L R = [[2, 1], [1, 1]]` and `B_0 = (R L)^(-1) = [[2, -1], [-1, 1]]` (`tr[A_0, B_0] = -2`) across the `4`
     spin characters `(eps_1, eps_2)` in `{+1, -1}^2 = Hom(F_2, {+-1})` preserves `K_bdry = [[-1, -6], [0, -1]]` and yields `1`
     fixed trivial lift `(+3, +3, +3)` plus `3` mixed lifts `{(+3, -3, -3), (-3, +3, -3), (-3, -3, +3)}` permuted as `S_3`
     (`order 6`), equivariantly bijective with Jacobi's `1` odd `[1, 1]` and `3` even `{[1, 0], [0, 1], [0, 0]}` theta
     characteristics under `L` and `R`.
   - Over all `Z^3`, positivity `(u w - v) v = u^2 + w^2 > 0` on positive Markoff triples forces Vieta moves to factor
     equivariantly on `M_+ x Sigma_4`, descending **every** mixed-sign integer solution of `x^2 + y^2 + z^2 = x y z` into
     `{(3, -3, -3), (-3, 3, -3), (-3, -3, 3)}`, which `C = R^(-1) o L` cycles into a single `<L, R>`-orbit (`box <= 3000`:
     `[70, 210, 280]`).

2. **`B1992` Chowla-Selberg Lock, Integer `432` Spin-Theta Law, & Systole-vs-Nome Scale Separation (`E2`):**
   - At `tau = omega = (-1 + i sqrt(3)) / 2` (`j(omega) = 0`), `|theta_00| = |theta_01| = |theta_10|`,
     `((|theta_00|^4 + |theta_01|^4 + |theta_10|^4) / |eta|^4)^3 = 432`, and `|eta(omega)| = 3^(1/8) Gamma(1/3)^(3/2) / (2 pi)`
     holds to `< 10^(-70)`.
   - Algebraic geodesic systole decay `exp(-l_sys) = (7 - 3 sqrt(5)) / 2` in `[145898, 145899] / 10^6` separates cleanly from
     transcendental modular nome `|q_mod(omega)| = exp(-pi sqrt(3))` in `[4333, 4334] / 10^6` (`ratio` in `[33, 34]`).

3. **`P-631` Bosonic `y^1` Obstruction vs `C`-Symmetry `E_2_hat(omega) = 0` & Spin Cancellation (`E3`):**
   - `P-631`'s bosonic `E_2` square carries constant-mode `y^1` cusp coefficient `2 pi zeta(3) / 45 != 0`, whereas weight-`2`
     `C`-covariance at `tau = omega` (`(omega + 1)^2 = omega != 1`) forces `E_2_hat(omega, bar(omega)) = 0`
     (`E_2(omega) = 2 sqrt(3) / pi`), and `theta_00^4 - theta_01^4 - theta_10^4 = 0` across all `61` integer `p`-series
     coefficients through `u^180` (`q_mod^30`).

4. **Level-`3` Theta Wronskian `det J_Theta(tau) = 2 theta_00(0|tau) eta(tau)^8` & Scrambling Enclosures (`E4`):**
   - Exact polynomial `q`-series proof through `u^180` (`q_mod^30`) gives `(|det J_Theta(omega)| / |eta(omega)|^9)^3 = 16`,
     invariant to `< 10^(-70)` under Householder, Cayley, and `5` Haar `U(3)` bi-unitary scramblings `U_L J_Theta(omega) U_R^dag`,
     with static jet singular-value ratios `sigma_2 / sigma_1` in `[481251, 481252] / 10^6` and `sigma_3 / sigma_1` in
     `[412668, 412669] / 10^6` (`2/5 < sigma_3 / sigma_1 < sigma_2 / sigma_1 < 1/2`).

0 of 19.
