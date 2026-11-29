# Pre-Committed Expectations — Card AGY-C77 (Superseding Unpushed AGY-C76, Strictly 0 of 19)

- **Date:** `2026-11-29`
- **Seat:** `fam3-v1-high-01` (`agy`, branch `agy/cusp-action-2026-11-20`)
- **Scope:** Forward-remediates `D1`–`D5` of unpushed `AGY-C76` (`6c7fe778e..bed548e07`, kept unrewritten).
- **Premises Cited:** Banked premises `<= B2010` (`B1986, B1997, B2004, B2006, B2007, B2008, B2009, B2010, P-630, P-882`).
- **Gates:** `stdlib + sympy` only, `0` AST float/complex literals, `0` JSON floats, `0` `BOTH-LITERAL` compares,
  `< 680` chars/line (`<= 120` here), `0` default file writes, `< 45s` runtime, strictly `0 of 19`.

## Pre-Committed Quantitative Predictions & Falsification Conditions (`E1`–`E4`)

1. **`E1` — Cusp-Commutator Origin of `K_p` & Universal Lichnerowicz–Weitzenböck Formula:**
   - Over `Z` on `X_kappa`, `R^(-1) o L = C`, `L^(-1) o R = C^(-1)`, and `K_cusp = R^(-1) o L^(-1) o R o L` obeys
     `tau o K_cusp o tau = K_cusp^(-1)` while pulling back `Omega_{X_omega} = (dx ^ dy) / (2 z - x y)` by `+1` vs `-1`
     under `tau`.
   - In `Z[G_k]` (`k >= 3`), `[C, W_+^(C)] = 0`, `[W_+^(C), W_-^(C)] = 0`, and `T_cusp` obeys
     `W_norm|_q^2 = 3 Pi_q + Pi_q T_cusp Pi_q` across `q = 0, 1, 2`. Directly computing `W_norm` and `T_cusp`
     characteristic polynomials on the active `72`-dim block of `B_{0, 1}` extracts `M_0(x) = x(x^2 - 3)(x^2 - 6)^2`
     and `T_cusp` quotient `(x + 3) x (x - 3)^2` with distinct eigenvalues `[-3, 0, 3]`.
   - At `k = 5` (`mod 243`), `ord_{G_2}(L) = 4`, `[L^4, R^4] = K_cusp^(-3)`, and `K_p = K_cusp^(-3) o (L^4 o R^(-4))^9`
     fixes `(3, 3, 3)` and maps `(3, 3, 6)` to `[165, 84, 6]`.
   - **Decisive tuple:** `E1_cusp_commutator_Kp_word_and_lichnerowicz = [[165, 84, 6], [4, 3, 9], [-3, 0, 3], True]`.

2. **`E2` — Sign-Asymmetric Cusp Current `J_hat_cusp` & Non-Commuting Curvature on `K_27 = [C, A_243]`:**
   - On `O_243`, `K_27 = [C, A_243]` (`order 27`, containing `A_243^3`) acts freely (`|Q_216| = 216`). Across all `6`
     curved bundles `B_{j, m}` (`j in {0, 1, 2}, m in {1, 2}, eps_1 = +1, eps_2 = -1`), decomposing `B_{j, m}^{K_27}`
     across the `3` characters of `A_243 / <K_27, K_p> ~= Z_3` yields `[1, 1, 1]` on both `[24, 24, 24]` summands and
     on the active `72`-dim chiral summand gives core degree `19` (`C_J(eps_m x)`), sign-asymmetric quotients
     `N_0(eps_m x), N_+(eps_m x), N_-(eps_m x)` of degrees `[7, 4, 4]` (`unquotiented 5832-dim linear trace diff -18`),
     and strictly distinct commutator ranks `[18, 14, 16]`.
   - **Decisive tuple:** `E2_Jcusp_core_chiral_degs_and_comm_ranks = [19, [7, 4, 4], [18, 14, 16], True]`.

3. **`E3` — Mod-729 Non-Abelian Stabilizer `H_6`, `[A_6, A_6] <= [C, Z(A_6)]`, & `C`-Coinvariant Freezing:**
   - On `O_729` (`52488` points, `|G_6| = 114791256`, `|L_6| = 2187`), `|H_6| = 2187`, `|[H_6, H_6]| = 27`, and
     `inv(H_6^{ab}) = [3, 3, 9]` (`order 81`). In `A_6 = ker(G_6 -> G_3)` (`order 531441`), `[A_6, L_6] = 1`,
     `|[A_6, A_6]| = 3` (`with [A_6, A_6] cap H_6 = {1}` and `[A_6, A_6] <= [C, Z(A_6)]` via `[C, g^3]` for `g in A_6`),
     `inv(A_6^{ab}) = [3, 3, 3, 3, 9, 9, 27]` (`order 177147`), and `inv(A_6 / <[A_6, A_6], [C, A_6]>) = [3, 3, 9]`
     (`177066` `C`-free vs `81` `C`-fixed `1D` `A_6`-characters, surjecting `3`-to-`1` onto the `27` restrictions).
   - **Decisive tuple:** `E3_mod729_H6_comm_ab_and_A6_cfixed = [[2187, 27, 81], [3, 3, 9], [177066, 81], True]`.

4. **`E4` — Exact `52272 = 34992 + 17280` `C`-Free Split, `216`-Dim Core, & `[23, 24, 25]` Staircase on All `54` Bundles:**
   - Across all `81` rank-`1` bundles `Ind_{H_6}^{G_6}(chi)` (`52488` dims), `[A_6, A_6] <= [C, Z(A_6)]` makes all
     `34992` non-abelian `[A_6, A_6]`-ramified Heisenberg dimensions `C`-free, while `240` of the `243` extending `1D`
     `A_6^{ab}`-characters (`240 * 72 = 17280` dims) are `C`-free, totaling `52272` `C`-free paired dims (`17424` per
     sector) and leaving `3 * 72 = 216` `C`-fixed core dims (`[74, 71, 71]` at `j = 0`, full bundle `[17498, 17495, 17495]`).
   - Across all `54` ninth-root bundles (`all 18 order-9 restrictions x all 3 C-charges j in {0, 1, 2}`), every `72`-dim
     Clifford–Mackey summand splits into strictly distinct sector dimensions `[23, 24, 25]`, plus `5/5` controls caught.
   - **Decisive tuple:** `E4_mod729_81bundles_216core_and_staircase = [[34992, 17280, 216], [74, 71, 71], [23, 24, 25], 5, 5, True]`.
