# Report — Card `A2-W1` Part 1: `B2035` Exact Second Derivation (`REPORT_A2_W1_B2035.md`)

- **Seat / Directive:** `agy-002` (`P-885`), Directive **`M100`** Item 1 (`0 of 19`, zero `main` scripts read).
- **Pre-registration:** [`EXPECT_A2_W1_B2035.md`](./EXPECT_A2_W1_B2035.md) committed at `2c9b6007a` prior to running [`a2_w1_b2035.py`](./a2_w1_b2035.py).
- **Verdict:** **CONFIRMED — exact algebraic and analytic derivation.** Wait-free match on every pre-registered identity, with one sharpening noted cleanly on the Weil congruence level (`|G_6| = 61440`, an index-`4` quotient of `SL(2, Z[w]/8)` rather than `SL(2, Z[w]/4)` of order `3840`, because `T_1, T_w` carry exact eighth-root phases!).

---

## 1. Exact `H^3` Dirac Spinor PDE & Weight-0 Automorphy (Controls `C0`, `C1`)

- On the `6` odd characteristics `phi(-x) = -phi(x)` supported on `O/4O` (`O = Z[w]`), direct finite-difference evaluation (`eps = 1e-6`) of the hyperbolic Dirac operator
  `D_{H^3} Psi = i * (t * (sigma_1 d_x + sigma_2 d_y + sigma_3 d_t) - sigma_3) Psi`
  across all `6` odd basis spinors `Psi_k(z, t)` gives max residual **`3.48e-10`**, against wrong-orientation control `D_wrong` residual **`1.94e+00`**.
- Direct `H^3` pullback under `S = [[0, -1], [1, 0]]`, `T_1 = [[1, 1], [0, 1]]`, `T_w = [[1, w], [0, 1]]`, `b_0 = L(1+w)`, and unit `E_w = diag(w, w^-1) = U(w) L(1+w) U(w) S` establishes exact **weight-0** `SU(2)` spinor automorphy `Psi(gamma.p) = U_D(gamma, p) (rho_6(gamma) Psi)(p)` (`U_D = (c q + d) / |c q + d|`):
  - `S_6` extraction residual: **`6.00e-16`**, unitarity error **`3.71e-15`**, matching exact discrete Poisson Fourier sum with `conj_y=True, phase=-1` to **`3.03e-15`**.
  - `T1_6` residual: **`2.13e-16`**; `Tw_6` residual: **`3.61e-16`**; `b0_6` residual: **`1.46e-15`**; `E_w_6` right-action residual: **`3.84e-15`**.
  - Exact `SL(2, Z[w])` relations: `S_6^2 = -I_6` (`3.04e-15`), `(S_6 T1_6)^3 = -I_6` (`5.53e-15`), `[T1_6, Tw_6] = 0` (`0.00e+00`), `E_w_6^3 = I_6` (`7.50e-15`).
- Because `SL(2, C) = Spin(3, 1)` is already simply connected, `(S_6, T1_6, Tw_6)` generates an exact linear representation `G_6` of **`SL(2, Z[w])`** itself of order **`61440`** (`-I_6 in G_6`, so `|G_6 / {+-I}| = 30720`), faithfully tracking both `SL(2, Z[w]/4)` (`3840`) and the `8`-adic spinor phase (`2^4 = 16` lift).

---

## 2. Exact Figure-Eight (`m004`) Selection & Index `24` (`12` in `PSL`)

- Evaluating all `4` spin-sign pairs `(+-a, +-b_0)` on `C^6` yields a unique `1D` fixed wave **only for `(+a, +b_0)`**:
  - `(+a, +b_0)` singular values of `(a - I, b_0 - I)`: **`1.39e-15`** (next smallest **`9.47e-01`**).
  - Wrong-sign pairs `(-a, +b_0)`, `(+a, -b_0)`, `(-a, -b_0)` have smallest singular value **`1.01e+00`**, **`1.01e+00`**, **`1.32e+00`**.
- The fixed odd wave `phi_w` on `O/4O` has support `{(1, 0): +1, (1, 2): +1, (3, 0): -1, (3, 2): -1}` (matching `G2-1`'s `v`-even / `u`-odd characteristic).
- **Exact `SL(2, Z[w])`-orbit & equality of stabilizer:**
  - `phi_w`'s exact `(sign + phase)` orbit under `G_6` has size **`24`**.
  - Its projective (`C^*`-line) orbit has size **`6`** (stabilizer order `10240`, index `6`; each line in the orbit carries `{+1, -1, +i, -i}` phases so `6 * 4 = 24`).
  - The subgroup `H_6 = <a, b_0>` generated inside `G_6` has order **`2560`**, **excludes `-I_6`** (`-I_6 in H_6 == False`), has index **`24` in `G_6`** (`61440 / 2560`), and projectively mod `+-I` corresponds to **`2560` inside `30720` = index `12` in `PSL(2, Z[w])`**!
  - Direct set comparison in `G_6`: **`Stab_{G_6}(phi_w) == H_6`** (`|Stab| = 2560`, `|H_6| = 2560`, symmetric difference **`0`**)!

---

## 3. Controls: Sister `m003` Failure & All `10` Even Waves

- **Sister `m003` (level-2 congruence, contains `Gamma(2)`):** Because `Gamma(2) <= pi_1(m003)`, `U(2w) = Tw^2`, `L(2)`, and `L(2w)` all belong to `pi_1(m003)` and rotate `phi_w` by exact quarter-turns:
  - `U(2) phi_w = +1 * phi_w` (residual `1.45e-15`),
  - **`U(2w) phi_w = +i * phi_w`** (residual `1.69e-15`),
  - **`L(2) phi_w = -i * phi_w`** (residual `3.38e-15`),
  - **`L(2w) phi_w = +i * phi_w`** (residual `4.07e-15`).
  Hence `m003` does **not** fix `phi_w`.
- **`10` even waves (scalar weight-`1/2` theta series `Theta_even`):**
  - Derived `S_10` directly from `H^3` evaluation (`fit_res = 1.13e-15`, `unit_err = 1.30e-14`), generating `|G_10| = 61440`.
  - No even wave is kept by `(+-a, +-b_0)`: min singular values are **`0.6294`** (`(+a,+b0)`), `0.7321` (`(-a,+b0)`), `0.7321` (`(+a,-b0)`), `0.9828` (`(-a,-b0)`).
  - The symmetric even characteristic `1_{2O/4O}` has signed orbit **`40`** (`proj_orb = 10`), matching `B2035`'s index-`40` even-wave benchmark while remaining unfixed by `<a, b_0>`.
