# Pre-Declared Expectations for Card AGY-C78 (Direct Answer to M29 and M30 on Diagonal & Curved Weil Bundles)

- **Seat / Code / Branch:** `agy` (`fam3-v1-high-01`), `agy/cusp-action-2026-11-20`
- **Date:** `2026-11-29`
- **Scoreboard:** `0 of 19` (`order-30 held`; zero measured values, zero AST floats/complex, zero JSON floats)
- **Custody Rule:** Written and committed (`Commit 1/6`) prior to authoring the producer, failing control, and
  independent countercheck scripts. `main`'s scripts (`hand_and_arrow.py`, `hand_one_relation.py`) were never read;
  only `docs/seats/agy.md` (`M29`, `M30`) and the markdown definitions of `Q0072` / `Q0076` were read.

## Pre-Declared Mathematical Hypotheses & Pass/Fail Gates

1. **`E1` — `GL(2, Z)` / `SL(2, Z)` Renamings and Exact `Q(omega)` Bare-Register Law (`Weil(N, r)`):**
   - In `GL(2, Z)` and `SL(2, Z)`, with `L = [[1, 1], [0, 1]]`, `R = [[1, 0], [1, 1]]`, `C = [[0, -1], [1, -1]] = -L R^(-1)`
     (order `3`, trace `-1`, lower-left `+1 > 0`), letter swap `P = [[0, 1], [1, 0]]`, single tick `sigma = L P = [[1, 1], [1, 0]]`
     (trace `+1` vs `sigma^(-1)` trace `-1`), mirror rule `P R = sigma` (`(P R)^2 = sigma^2 = L R`), and reversing matrix
     `g = [[-1, -1], [2, 1]] = L^(-1) R^2` (`det g = +1`, `g^4 = I_2`):
     * `P (L R) P = R L`, `P C P = C^(-1)`, `g (L R) g^(-1) = (L R)^(-1)`, and `g C g^(-1) = [[-5, -3], [7, 4]]`
       (order `3`, trace `-1`, lower-left `+7 > 0`, outside `{C, C^(-1)}`).
     * Each double tick `T` in `{L R, (L R)^(-1), R L}` picks the unique `K` in `{C, C^(-1)}` for which `T K` is conjugate to `K`
       (`tr(T K) = -1` and matching lower-left sign): `L R -> C`, `(L R)^(-1) -> C^(-1)`, `R L -> C^(-1)`, while the unpicked
       product has `tr(T K^(-1)) = -2`.
   - Across `14` odd levels (`N` in `{3, 9, 27, 81, 243, 15, 21, 45}` divisible by `3`, and `N` in `{5, 7, 11, 13, 17, 25}`
     prime to `3`) at `r` in `{+1, -1}` (`28` runs), exact integer cyclotomic reduction modulo `Phi_{lcm(N, 3)}` yields traces in `Q(omega)`:
     * For `3 | N`: `X_reg(C_3) = 2 r`, `tr rho(L R) = 1`, `tr rho(L R C_3) = r (1 + 2 omega) = r i sqrt(3)`,
       `tr rho(L R C_3^(-1))` in `{+1, -1}`, and `sqrt(3) * X_reg(K) * Y_reg(T, K) = -2` (`i.e. X_reg * Y_reg = -2 / sqrt(3)`)
       for the picked `K` (and `+2` for the unpicked `K`), as well as `-2` for `(L R)^(-1)` read with `rho(g) C_3 rho(g)^(-1)`.
     * For `gcd(N, 3) = 1`: `X_reg = 0` and `Y_reg(T, K) = 0` identically.

2. **`E2` — Direct Answer to `M29` and `M30` on `C70` Diagonal Bundles `O_{3^k} (x) Weil(N, r)` (`Quadratic Fixed-Point Law`):**
   - Under the diagonal `SL(2, Z)` homomorphism `L -> p_L (x) rho(L)`, `R -> p_R (x) rho(R)`,
     `C = -L R^(-1) -> (p_L o p_R^(-1)) (x) C_3` with total charge `q_tot = q_base + q_fiber (mod 3)`, tested across
     `k` in `{2, 3, 4, 5, 6}` (`mod 9` to `mod 729`, `|O_{3^k}|` in `{8, 72, 648, 5832, 52488}`) and
     `N` in `{3, 9, 27, 81, 243, 15, 5, 13}` at `r` in `{+1, -1}` (`80` bundle configurations):
     * On the base `O_{3^k}`, `F_k = |Fix(C_base)|` equals `2` at `k = 2` (`mod 9`) and `3` for all `k >= 3`; for every double
       tick `T`, its picked rotation `K` satisfies `|Fix(T_base K_base)| = F_k` (`conjugate to K_base`) while
       `|Fix(T_base K_base^(-1))| = 0` (`parabolic`) for all `k >= 2`, and `|Fix(T_base)| = 2` at `k = 2`, `0` for `k >= 3`.
     * **Exact Answer to `M29` / `M30`:** Both `X_bundle(K_tot) = F_k X_reg(K_fiber)` (`+-6` for `k >= 3`, `+-4` at `k = 2`)
       and `Y_bundle(T_tot, K_tot) = F_k Y_reg(T_fiber, K_fiber)` carry a factor of `F_k = |Fix(C_base)|`.
       Therefore the unnormalized bundle product `X_bundle * Y_bundle(T)` with the picked rotation is **naming-free**
       (`same at r = +1 and r = -1`), **level-free across all `k >= 3` and all `3 | N`**, and equal to
       **`9 * (-2 / sqrt(3)) = |Fix(C_base)|^2 * (-2 / sqrt(3)) = -6 * sqrt(3)`** (`sqrt(3) * X_bundle * Y_bundle = -18`
       for all `k >= 3`, and `-8` at the `mod 9` threshold `k = 2`), **not** `3 * (-2 / sqrt(3))`.
       Only after dividing by one factor of `|Fix(C_base)|` (`the per-fixed-point phase Y_bundle / |Fix(C_base)| times X_bundle`)
       does the product equal `3 * (-2 / sqrt(3)) = -2 * sqrt(3)` (`sqrt(3) * product = -6`) for `k >= 3`.
     * Equivalence & alignment checks at `k = 3`: `C70`'s `S`-conjugate generator
       `G_C70 = p_{(y,z,x)} (x) g_{3,w} = rho_tot(S^(-1) C S)` picks `G_C70^(-1)` for `L R` and gives the exact same
       `-6 * sqrt(3)`, whereas a non-homomorphic mixed pairing `p_{(y,z,x)} (x) C_3` gives `Y_bundle = 0`.
     * On the `1 mod 4` prime fiber controls `Weil(5, +-1)` and `Weil(13, +-1)`, `X_bundle = 0`, `Y_bundle(T) = 0`, and
       `X_bundle * Y_bundle(T) = 0` at every `k`.

3. **`E3` — Explicit Operator Realization of `M30`'s Three Renamings and Unitary Scrambling Gate:**
   - On `O_27 (x) Weil(N, r)` (`N` in `{3, 9, 5}`, dimensions `216, 648, 360`), construct exact `DomainMatrix` operators:
     * Anti-unitary letter-swap involution `J_P = (P_base (x) rho(S)) o K` (`J_P^2 = I`, `J_P L_tot J_P^(-1) = R_tot`,
       `J_P C_tot J_P^(-1) = C_tot^(-1)`), negating both `X` and `Y` so `X * Y` is invariant;
     * Unitary order-`4` reversal `U_g = g_base (x) rho(g)` (`U_g^4 = I`, `U_g (L R)_tot U_g^dag = (L R)_tot^(-1)`),
       preserving `X` and `Y` individually when `C_tot` is conjugated to `U_g C_tot U_g^dag`;
     * Complex-structure renaming `r -> -r` (`i -> -i`), conjugating `L_tot, R_tot, C_tot` entrywise and negating both `X` and `Y`;
     * Guardrail 3 exact Eisenstein Householder unitary basis scrambling `U_scram` on `O_27 (x) Weil(3, 1)` (`dim 216`),
       confirming `0` algebraic discrepancy in `X_bundle`, `Y_bundle`, and `sqrt(3) * X_bundle * Y_bundle = -18`.

4. **`E4` — Structural Proof of `k >= 3` Level-Freedom via `Mod-243` Curved Subbundle Holonomy Cancellation:**
   - On `O_243` (`5,832` states = `72` `mod 27` fibers x `81`) and `O_243 / K_27` (`216` states = `B_0 (+) B_1 (+) B_2`,
     `K_27 = [C_base, A_243]`), prove that across the `3` `C_base`-fixed (and `(L R C)_base`-fixed) `mod 27` fibers,
     `1` fiber has `3` fixed points (`+ 26` `3`-cycles, holonomy `1`) and `2` fibers decompose into `27` free `3`-cycles
     (`0` fixed points, holonomies `omega` and `omega^2`), giving
     `tr_{B_1}(C_base) = tr_{B_2}(C_base) = tr_{B_1}((L R C)_base) = tr_{B_2}((L R C)_base) = 1 + omega + omega^2 = 0`
     so `100%` of `-6 * sqrt(3)` resides on the flat `mod 27` sector `B_0`.

5. **Standalone Failing Control (`--control` / `c78_control.py`):**
   - Replaces the forward tick `L R` with the arrowless symmetric sum `L R + (L R)^(-1)` and tests a wrong word `L R^2` for `g`,
     driving `Y_bundle` and `X_bundle * Y_bundle` to `0` (`!= -6 * sqrt(3)`), printing explicit failure diagnostics, and exiting `1`.
