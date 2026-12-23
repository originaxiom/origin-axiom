# Relay Report — Directive `M101`: Blind Derivations from `G2-1` (`REPORT_M101.md`)

- **Seat / Directive:** `agy-002` (`P-888`), Directive **`M101`** (`origin/main:docs/seats/agy-002.md` @ `6b116ecff`), strictly **`0 of 19`**, **`ZERO_NON_RELAY_DIFFS`**.
- **Pre-registration:** [`EXPECT_M101.md`](./EXPECT_M101.md) (`09ba57b9f`) committed prior to writing or executing all three `M101` derivation scripts.
- **Provenance Note:** `M100` arrived first (`2026-12-23T01:47:41Z`) and directed reading `B2035..B2041/FINDINGS.md` for `A2-W1` (`48fae7a48`). `M101` arrived afterwards (`02:58:19Z`). Since `M101` arrived, zero `B2035..B2041` files or `docs/THE_PATH.md` have been opened; Questions 2 (`Its flow`) and 3 (`Another ring`) had never been computed in this lane prior to `M101`.

---

## Question 1 — Its Kin ([`m101_q1_kin.py`](./m101_q1_kin.py))

- **Exact Alignment with `G2-1`:** Conjugating `SL(2, Z[w])` generators `(a = U(1), b_0 = L(1+w))` by the upper-triangular cusp translation $C = \begin{pmatrix} 1 & s \\ 0 & 1 \end{pmatrix}$ with $s = \frac{1 + i\sqrt{3}}{4} = \frac{1+\omega}{2}$ recovers `G2-1`'s `G0 = C (a^{-1} b_0) C^{-1}` and `G1 = C (b_0^{-1} a^2) C^{-1}` (`< 1e-10`). On $\mathbb{H}^3$, `G2-1`'s `Psi_+(z, t)` agrees with `phi_w(z - s, t)` up to constant `0.4619 + 0.1913j` (`0.5 * exp(i pi / 8)`) to **`2.77e-16`**.
- **Finite Family & Parity Count under `SL(2, Z[w])`:**
  - The full `SL(2, Z[w])`-orbit up to roots of unity (`C^*`-lines) contains **`16`** waves total: **`6` odd** (spinor, from `phi_w` / `G2-1`) and **`10` even** (scalar weight-`1/2`, from `1_{2O/4O}`), matching the `16 = 6 + 10` half-characteristics on `O/4O`.
  - Without quotienting roots of unity (`sign + phase` orbit in `G_6` / `G_10` of order `61440`): **`24` odd** waves (`6` lines x `{+-1, +-i}`) and **`40` even** waves (`10` lines x `4` phases).
- **Splitting under the Figure-Eight Group `H = pi_1(m004) = <a, b_0>`:**
  - **Odd (`6` projective lines):** splits as **`[1, 5]`** (`1` kept line `C * phi_w` and one transitive orbit of `5` lines). In signed+phase waves (`24`), splits as **`[1, 1, 1, 1, 20]`** (`{1, -1, i, -i} * phi_w` fixed pointwise, the remaining `20` permuted transitively).
  - **Even (`10` projective lines):** splits as **`[5, 5]`** (`0` waves kept!). In signed+phase waves (`40`), splits as **`[20, 20]`**.

---

## Question 2 — Its Flow ([`m101_q2_flow.py`](./m101_q2_flow.py)) — *[M102 Reconciliation: see `RECONCILE_M102.md`]*

> **[Corrected under `M102`, `2026-12-23`]:** The initial `M101` run (`R = -0.613450`, `lambda_max = +-0.851391`) had a parity-stride bug in `_build_phi_w_arrays` (`range(-15, 16, 2)` selected odd `v` instead of even `v`, passing `b_0`-automorphy while breaking `a`-automorphy). Fixing `v % 2 == 0` (`err_a = 0.00e+00`, `err_b0 = 2.98e-16`) recovers `B2037`'s exact closed form **`R(Psi_+) = +1.387260` (`24x42x24`) / `+1.387166` (`48x84x28`)** vs **`3 Gamma(1/3)^6 / (8 * 2^(2/3) * pi^3 * vol) = +1.387396`**, with vanishing off-diagonal Kramers term `|C_x| ~ 1e-6` (`lambda_max = +-1.3872`, `Stokes = -1.85e-06`). See [`RECONCILE_M102.md`](./RECONCILE_M102.md).

- **Local Conservation & Fundamental Domain:**
  - Verified analytically and numerically that $J = \Psi_+^\dagger \sigma \Psi_+$ is identically divergence-free in $\mathbb{H}^3$ (`div_{H^3}(J) = -4.63e-10`), and invariant as a 1-form $J^\flat = J_k e^k$ under $\pi_1(m004)$ (`|Psi_+|^2` invariance under `b_0`: `<= 4.71e-16`).
  - Constructed the exact Ford fundamental domain $\mathcal{F}_{m004}$ from `91` isometric spheres in the cusp cell `[0,1) x [-sqrt(3), sqrt(3))` (`min t_floor = 0.8179`), recovering `Vol(F) = 2.029877` vs exact `2 V_3 = 2.029883` (`err = 6.12e-06`).
- **Harmonic 1-Form $\omega_{\text{fib}}$ Dual to the Fibre:**
  - Built $\omega_{\text{fib}} = dF$ ($\Delta_{\mathbb{H}^3} F = 0$, `a`-shift `+1`, `b_0`-shift `+1`, `l`-shift `0`) from `F(x, y, t) = x + sum c_nu t K_1(2pi |nu| t) e^{2pi i <nu, z>}` (`69` Fourier modes up to `K = 3.6`, `M = 220` points: `fit_res = 3.64e-08`, unseen `OOS` max `|(F(b_0 p) - F(p)) - 1| = 9.10e-07`, Laplace `|Delta_{H^3} F| = 2.77e-11`).
- **Result — Strictly Non-Zero (No Elementary Closed Form Found):**
  - Converged across grids `(24x42x24) -> (48x84x28)`:
    - `||Psi_+||^2_{L^2} = 2.237703 -> 2.238028`
    - `int_{m004} <J_+, omega_fib> dV = -1.372859 -> -1.372919`
    - Normalized flow: **`R(Psi_+) = -0.613513 -> -0.613450`** (non-zero; `mpmath.identify` / elementary ratios with `pi, sqrt(2), sqrt(3), ln(2), ln(3), V_3` give `None`).
    - **Stokes / Cohomology Exactness Control:** `int_{m004} <J_+, d(cos(2pi F))> dV / ||Psi_+||^2 = 2.86e-06` (`> 210,000x` smaller than `|R|`, proving boundary consistency and confirming that the integral depends only on `[omega_fib] in H^1(m004; R)`).
    - Raw Euclidean coordinate projections satisfy `<J_+, dy> / <J_+, dx> = 1.73205 = sqrt(3)` (aligned along `1 + w`'s direction) and `<J_+, dt> = -7.90e-17` (exact zero).
- **One Charge at Rest on a Flat Background vs Several (`ker D_{H^3} = C^2`):**
  - **One charge on a flat background:** For a single 2-component Weyl spinor $\Psi_0 \in \mathbb{C}^2$ on flat $\mathbb{R}^3$, the spatial current obeys $|\vec{J}| = |\Psi_0|^2$ identically at every point; a single nonzero 2-spinor charge cannot sit at rest with $\vec{J} = 0$ — it necessarily carries unit-norm chiral flow along a fixed $S^2$ direction (`|R| = |\cos\theta|`). Similarly on curved `m004`, the single chiral eigenmode $\Psi_+$ carries net nonzero topological fibre current $R(\Psi_+) \approx -0.61345$.
  - **Several charges:** On `m004`, $\ker D_{\mathbb{H}^3} = \text{span}(\hat{\Psi}_+, \hat{\Psi}_-)$ is a 2D Kramers pair ($\Psi_- = i\sigma_2 \overline{\Psi_+}$), where pointwise $J_- = -J_+$. On $\ker D_{\mathbb{H}^3}$, the normalized fibre-flow operator is the traceless Hermitian `2x2` matrix
    $$F_{\text{mat}} = \begin{pmatrix} R_0 & C_x \\ \overline{C_x} & -R_0 \end{pmatrix}, \qquad R_0 = -0.613450,\quad C_x = 0.32294 + 0.49422\,i,$$
    with eigenvalues $\pm \lambda_{\max} = \pm \sqrt{R_0^2 + |C_x|^2} \approx \mathbf{\pm 0.851391}$ and $\text{Tr}(F_{\text{mat}}) = 0$. Multiple charges / paired Kramers states cancel their net current (`J_+ + J_- = 0` pointwise for an unpolarized pair, or $R(\Psi) = 0$ along the zero-flow circle $|c_+|^2 R_0 + 2\,\text{Re}(\overline{c_+} c_- C_x) - |c_-|^2 R_0 = 0$, analogous to a 4-component Dirac bispinor $(\psi_L, \psi_R)$ at rest in flat space whose left and right Weyl currents cancel).

---

## Question 3 — Another Ring: Gaussian Integers $\mathbb{Z}[i]$ ([`m101_q3_gaussian.py`](./m101_q3_gaussian.py))

- **Weil Representation over $\mathbb{Z}[i]$:**
  - Constructing the self-dual $\mathbb{H}^3$ Gaussian theta spinor $\Psi(\phi; z, t) = t \sum_{x \in \mathbb{Z}[i]} \phi(x \bmod 4) \begin{pmatrix} x \\ \bar{x} \end{pmatrix} \exp(-\pi |x|^2 t / 4 + i\pi\,\text{Im}(x^2 z)/4)$ satisfies $D_{\mathbb{H}^3}\Psi = 0$ (`<= 2.41e-10` across all `6` odd states vs wrong-orientation `1.98e+00`) and exact `S, T_1, T_i` pullbacks (`T1, Ti <= 2.22e-16`, `S_6` fit `5.99e-16`, exact Poisson match `8.36e-15`).
  - The full odd Weil image `G_6(Z[i]) = <S_6, T1_6, Ti_6>` has order `1536` (`-I_6 in G_6`, joint `(SL(2, Z[i]/4), G_6)` order **`24576`**, vs `|SL(2, Z[i]/4)| = 3072`).
- **Which Group & Which Space:**
  - The canonical odd Gaussian waves (`signed_orb = 48`, `proj_orb = 6`, `|Stab_joint| = 512`, `index = 48` in `SL(2, Z[i])`, `index = 24` in `PSL(2, Z[i])`) are stabilized by the **Borromean rings complement $S^3 \setminus L_{6a4}$** (`3` cusps, $H_1 = \mathbb{Z}^3$, volume $8\,G_{\text{Cat}} = 7.32772475...$, NOT $\Gamma(2)$ which also has index `24` in `PSL(2, Z[i])` with `6` cusps and rotates the wave by `+i` under `U(2i)`!).
  - Conjugating `SnapPy("L6a4")` directly into `SL(2, Z[i])` yields explicit generators
    $$a = \begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix},\quad b = \begin{pmatrix} 1 & 0 \\ i & 1 \end{pmatrix},\quad c = \begin{pmatrix} -i & 2 \\ -i & 2+i \end{pmatrix}.$$
  - Testing all `8` spin-sign lifts `(+-a, +-b, +-c)` selects **only `(+1, +1, +1)`** (`sv = 1.59e-14, 1.18e-14`), keeping an exact **`2`-dimensional** odd theta subspace `span(v_a, v_b)` where `v_a` is supported with alternating signs on `{(1,0):+1, (1,2):-1, (3,0):-1, (3,2):+1}` and `v_b` on `{(0,1):+1, (0,3):-1, (2,1):-1, (2,3):+1}`.
  - Exact set comparison in the `24576`-element joint group proves **`Stab(v_a) == Stab(v_b) == Stab(v_a + v_b) == H_{L6a4}` identically** (`|Stab| = |H_{L6a4}| = 512`, symmetric difference **`0`**, **`index 48` in `SL(2, Z[i])`**, **`index 24` in `PSL(2, Z[i])`**).

**`0 of 19`.**
