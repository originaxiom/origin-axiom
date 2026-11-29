# Pre-Declared Expectations for Card AGY-C79 (Forward Remediation of Unpushed AGY-C78 Answering M29 & M30)

- **Seat / Code / Branch:** `agy` (`fam3-v1-high-01`), `agy/cusp-action-2026-11-20`
- **Date:** `2026-11-29`
- **Scoreboard:** `0 of 19` (`order-30 held`; zero measured values, zero AST floats/complex, zero JSON floats)
- **Custody & Remediation Note:** Written and committed (`Commit 1/6`) prior to authoring the `AGY-C79` producer,
  standalone self-contained failing control, and independent countercheck scripts. Unpushed `AGY-C78`
  (`5dbf20837..1ac022426`) remains unrewritten in git history and is superseded forward to remediate pre-push
  audit items `D1`–`D4` (`standalone zero-sys.path control passing rerun.py`, `G_5-normality & full-generator
  verification on O_243 / K_27`, `explicit N <= 27 matrix + O(N) 1D completed-square Gauss-sum countercheck`, and
  `explicit 216 x 216 DomainMatrix(ZZ) bundle operators J_P, U_g, and r -> -r`). `main`'s scripts
  (`hand_and_arrow.py`, `hand_one_relation.py`) were never read; only `M29`, `M30`, and `Q0072` / `Q0076`
  markdown definitions were read.

## Pre-Declared Mathematical Hypotheses & Pass/Fail Gates

1. **`E1` — `GL(2, Z)` / `SL(2, Z)` Renamings and Exact `Q(omega)` Bare-Register Law (`Weil(N, r)`):**
   - In `GL(2, Z)` and `SL(2, Z)`, with `L = [[1, 1], [0, 1]]`, `R = [[1, 0], [1, 1]]`,
     `C = [[0, -1], [1, -1]] = -L R^(-1)` (order `3`, trace `-1`, lower-left `+1 > 0`), letter swap `P = [[0, 1], [1, 0]]`,
     single tick `sigma = L P = P R = [[1, 1], [1, 0]]` (`tr(sigma) = +1`, `tr(sigma^(-1)) = -1`, `sigma^2 = L R`),
     and reversing element `g = [[-1, -1], [2, 1]] = L^(-1) R^2` (`det g = +1`, `g^4 = I_2`):
     * `P (L R) P = R L`, `P C P = C^(-1)`, `g (L R) g^(-1) = (L R)^(-1)`, and `g C g^(-1) = [[-5, -3], [7, 4]]`
       (order `3`, trace `-1`, lower-left `+7 > 0`, outside `{C, C^(-1)}`).
     * Each double tick `T` in `{L R, (L R)^(-1), R L}` picks the unique `K` in `{C, C^(-1)}` with `tr(T K) = -1` and
       matching lower-left sign (`L R -> C`, `(L R)^(-1) -> C^(-1)`, `R L -> C^(-1)`), while `tr(T K^(-1)) = -2`.
   - Across `14` odd levels (`N` in `{3, 9, 27, 81, 243, 15, 21, 45}` divisible by `3`, and `N` in `{5, 7, 11, 13, 17, 25}`
     prime to `3`) at `r` in `{+1, -1}` (`28` runs), exact integer cyclotomic reduction modulo `Phi_{lcm(N, 3)}` yields
     traces in `Q(omega)`: `X_reg(C_3) = 2 r`, `tr rho(L R) = 1`, `tr rho(L R C_3) = r (1 + 2 omega)`,
     `tr rho(L R C_3^(-1))` in `{+1, -1}`, `sqrt(3) * X_reg(K) * Y_reg(T, K) = -2` (`+2` unpicked) for `3 | N`, and
     `X_reg = Y_reg = 0` for `gcd(N, 3) = 1`.

2. **`E2` — Direct Answer to `M29` and `M30` on `C70` Diagonal Bundles `O_{3^k} (x) Weil(N, r)` (`Quadratic Fixed-Point Law`):**
   - Under `L -> p_L (x) rho(L)`, `R -> p_R (x) rho(R)`, `C = -L R^(-1) -> (p_L o p_R^(-1)) (x) C_3` (`q_tot = q_base + q_fiber`),
     tested across `k` in `{2, 3, 4, 5, 6}` (`mod 9` to `mod 729`, `|O_{3^k}|` in `{8, 72, 648, 5832, 52488}`) and
     `N` in `{3, 9, 27, 81, 243, 15, 5, 13}` at `r` in `{+1, -1}` (`80` bundle configurations):
     * `F_k = |Fix(p_C)|` equals `2` at `k = 2` and `3` for all `k >= 3`; for every double tick `T`, its picked `K` satisfies
       `|Fix(p_T o p_K)| = F_k` (`conjugate to p_K`) while `|Fix(p_T o p_K^(-1))| = 0` (`parabolic`) for all `k >= 2`.
     * Both `X_bundle = F_k X_reg` (`+-6` for `k >= 3`, `+-4` at `k = 2`) and `Y_bundle(T) = F_k Y_reg(T)` carry `F_k`.
       Thus `X_bundle * Y_bundle(T)` with the picked rotation is **naming-free**, **level-free for all `k >= 3` and all `3 | N`**,
       and equal to **`F_k^2 * (-2 / sqrt(3)) = 9 * (-2 / sqrt(3)) = -6 * sqrt(3)`** (`sqrt(3) * X_bundle * Y_bundle = -18`
       for `k >= 3`, `-8` at `k = 2`), **not** `3 * (-2 / sqrt(3))`. Dividing by `F_k` (`per-fixed-point phase`) gives
       `3 * (-2 / sqrt(3)) = -2 * sqrt(3)` (`-6` after multiplying by `sqrt(3)`) for `k >= 3`.
     * `C70`'s `S`-conjugate generator `G_C70 = p_{(y,z,x)} (x) g_{3,w}` picks `G_C70^(-1)` for `L R` and gives `-6 * sqrt(3)`,
       whereas non-homomorphic `p_{(y,z,x)} (x) C_3` gives `Y_bundle = 0`. On `Weil(5, +-1)` and `Weil(13, +-1)`,
       `X_bundle = Y_bundle = 0` at every `k`.

3. **`E3` — Explicit Fiber & `216 x 216` Bundle Renaming Operators (`J_P`, `U_g`, `r -> -r`) and Unitary Scrambling:**
   - Exact cyclotomic `N x N` fiber matrices across `N` in `{3, 9, 5}`, `r` in `{+1, -1}` verify `J_P = rho(S) o K`,
     `U_g = rho(L)^dag rho(R)^2` (`U_g^4 = I_N`), and `r -> -r` entrywise conjugation.
   - Explicit `216 x 216` `DomainMatrix(ZZ)` Eisenstein-pair bundle operators on `O_27 (x) Weil(3, +-1)` verify
     `J_P_216^2 = I_216`, `J_P_216 L_216 J_P_216^(-1) = R_216`, `J_P_216 C_216 J_P_216^(-1) = C_216^dag`, `U_g_216^4 = I_216`,
     `U_g_216 T_216 U_g_216^dag = T_216^(-1)`, individual sign flips `[X, sqrt(3) Y, sqrt(3) X Y]` transforming as
     `[6, -3, -18] -> [-6, 3, -18]` under `J_P_216` (`(R L)_216, C_216^(-1)`) and under `r = -1`, invariance `[6, -3, -18]`
     under `(T_216^(-1), U_g_216 C_216 U_g_216^dag)`, and invariance `[6, -3, -18]` under non-factorizable `216 x 216`
     Eisenstein Householder unitary basis scrambling `U_scram`.

4. **`E4` — `G_5`-Normal `Mod-243` Quotient `O_243 / K_27` and Curved Subbundle Holonomy Cancellation:**
   - On `O_243` (`5832` states), `A_243 = ker(G_5 -> G_3)` (`order 243`) and `K_27 = [p_C, A_243]` (`order 27`) satisfy:
     `K_27` is `G_5`-normal (`orbit-congruence verified across all 5832 states`), `[p_{L R} o p_C, A_243] = K_27`, all
     generators of `A_243` map onto `{id, z_3, z_3^2}` (size `3`, central) on `O_243 / K_27` (`216` states), and deck-shift
     fixed counts `[3, 3, 3]` yield `tr_{B_0} = 3` and `tr_{B_1} = tr_{B_2} = [0, 0]` for both `p_C` and `p_{L R} o p_C`.

5. **Standalone Self-Contained Failing Control (`c79_control.py`, Zero `sys.path` / Sibling Imports):**
   - Directly constructs `g_bad = L R^2` in `SL(2, Z)` and arrowless `L R + (L R)^(-1)` on `O_27 (x) Weil(3, 1)`, verifies
     failure (`g_bad^4 != I_2` and `sqrt(3) X_bundle Y_bundle = 0 != -18`), prints to `stdout` (`0` `stderr`), and exits `1`.
