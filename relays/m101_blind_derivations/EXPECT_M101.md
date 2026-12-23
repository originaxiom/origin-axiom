# Pre-Registration — Directive `M101` Blind Derivations (`EXPECT_M101.md`)

- **Seat / Directive:** `agy-002` (`P-888`), Directive **`M101`** (`origin/main:docs/seats/agy-002.md` @ `6b116ecff`), strictly **`0 of 19`**, starting purely from `G2-1` in `origin/agy/qhc-listening-2026-12:relays/agy_2026-12_big_shot_gear2_v3/gear2_producer.py`.
- **Note on provenance:** `M100` arrived earlier (`01:47Z`) and directed reading `B2035..B2041/FINDINGS.md` prior to pushing `A2-W1` (`48fae7a48`). `M101` arrived at `02:58Z`; since `M101`'s arrival, zero `B2035..B2041` files or `docs/THE_PATH.md` have been opened, and Questions 2 (`Its flow`) and 3 (`Another ring`) have never been derived or run in this lane.
- **Committed before writing or executing `M101` derivation scripts.**

---

## Question 1 — Its Kin (`G2-1` Family under `SL(2, Z[w])` and `pi_1(m004)`)

- **Construction:** Reconstruct the `16`-dimensional theta-spinor / scalar family (`6` odd, `10` even) on `Z[w]/4Z[w]` alongside `G2-1`'s explicit SnapPy-frame coordinates `(G0, G1, A_mer, L_lon)`, explicitly computing the conjugating matrix relating `(G0, G1)` to `<a, b_0> <= SL(2, Z[w])`.
- **Measurements:**
  1. Exact count of projective (`mod roots of unity`) and signed (`mod +-1`) waves in `G2-1`'s `SL(2, Z[w])`-orbit (`G_6`), and across the parity-opposite `10`-dim even sector (`G_10`).
  2. Exact orbit decomposition of both the `6` odd waves and the `10` even waves under the figure-eight group `H = pi_1(m004) = <a, b_0>`.
- **Expected baseline:** `6` odd projective lines (`1 + 5` under `H`, keeping `1` fixed) and `10` even projective lines (`5 + 5` under `H`, keeping `0` fixed); total `16` (`6 + 10`) projective theta characteristics (`24` signed+phase odd, `40` signed+phase even).

---

## Question 2 — Its Flow (Current $J = \Psi^\dagger \sigma \Psi$ Paired with Harmonic 1-Form $\omega_{\text{fib}}$)

- **Construction:**
  - Verify analytically and numerically that $d(*J^\flat) = 0$ ($\text{div}_{\mathbb{H}^3}(J) = 0$) identically for $D_{\mathbb{H}^3}\Psi = 0$.
  - Build the exact Ford / Dirichlet fundamental domain $\mathcal{F}_{m004}$ of the figure-eight complement in $\mathbb{H}^3$ (`Vol = 2.02988321...`) directly from `(A_mer, L_lon, G0, G1)` / `(a, b_0)`.
  - Construct the harmonic 1-form $\omega_{\text{fib}} = dF$ ($\Delta_{\mathbb{H}^3} F = 0$, $F(\gamma p) - F(p) = \text{deg}_{\text{fib}}(\gamma)$, $\int_a \omega_{\text{fib}} = 1$, $\int_l \omega_{\text{fib}} = 0$) via cusp-Fourier modified Bessel series $F(x, y, t) = x + \sum_{\nu \ne 0} c_\nu t K_1(2\pi|\nu| t) e^{2\pi i \langle\nu, z\rangle}$, verifying $F(b_0 p) - F(p) = 1$ to `< 1e-6`.
  - Compute the normalized flow ratio
    $$R(\Psi) = \frac{\int_{\mathcal{F}_{m004}} \langle J, \omega_{\text{fib}} \rangle \, dV}{\int_{\mathcal{F}_{m004}} |\Psi|^2 \, dV}$$
    by **two independent methods**: (A) 3D quadrature over $\mathcal{F}_{m004}$ with harmonic $\omega_{\text{fib}}$, and (B) Stokes / punctured-torus face-flux cohomology pairing (independent of exact harmonic representative since $d(*J^\flat) = 0$).
  - Also evaluate $R(c_+ \Psi_+ + c_- \Psi_-)$ across the full 2D Kramers kernel $\ker D_{\mathbb{H}^3}$, checking both parity constraints (`U1`, `U2`) and cross-terms $\text{Re}(\Psi_+^\dagger \sigma \Psi_-)$.
- **Target:** Determine cleanly whether $R(\Psi_+)$ is zero (within quadrature convergence `< 1e-5` across grids) or non-zero (`|R| > 1e-3`, seeking exact closed form if non-zero), and derive the exact physical meaning for one charge vs multiple charges (`(Psi_+, Psi_-)` superposition & norm vs current).

---

## Question 3 — Another Ring (`Z[i]` Gaussian Integers)

- **Construction:**
  - Derive the exact `16`-dim (`6` odd, `10` even) Weil representation of `SL(2, Z[i])` on `Z[i]/4Z[i]` from the `H^3` Gaussian theta spinor `Psi_{Z[i]}(z, t)` (`exp(-pi |x|^2 t / 4 + i pi Im(x^2 z) / 4)`), verifying `D_{H^3} Psi = 0` (`< 1e-9`) and exact `S, T_1, T_i` pullbacks (`< 1e-13`).
  - Enumerate the exact finite Weil group `G_6(Z[i]) = <S_6, T1_6, Ti_6>` and `G_10(Z[i])`, compute all `6` odd and `10` even wave orbits and pointwise stabilizers (`sign+phase` and `projective`), find exact indices in `SL(2, Z[i])` and `PSL(2, Z[i])`, find explicit matrix generators in `SL(2, Z[i])`, check congruence level (`Gamma(2)`, `Gamma(4)`), cusp count, homology `H_1`, and match against standard arithmetic `Z[i]` link complements (`Borromean rings` / `Whitehead link` / `SnapPy` census).
- **Controls:** Wrong-orientation `D_wrong` on `Z[i]` spinors (`>= 1e-1`); check if any odd or even `Z[i]` wave has no fixed subgroup vs an exact finite-index arithmetic subgroup.
