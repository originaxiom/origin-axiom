# Pre-Committed Blind Expectations — `AGY-C108` (`M39` Item 3: Roadmap Step 3 Stationary Boundary Response & `Fix(C)` Schur Complement, `0 of 19`)

- **Seat / Branch:** `agy` (`fam3-v1-high-01`), `agy/cusp-action-2026-11-20`
- **Roadmap Assignment (`M39` Items 1 & 3, `P-887` Step 3):** Put both of `Q0008`'s `248`-dimensional `e_8` peripheral registers (`R_geom` at `r = 0` vs `R_joint` with commuting dihedral sheet lift at `r = 1`) into one core-and-end action with one source law and one variational prescription, derive the admitted domain from boundary flux, test stationarity and the second variation, and combine it with the bulk-eliminated Schur complement onto `Fix(C)` on flat `O_27`, `O_81` (`S01`) and curved `Q_216 = O_243 / K_27`.
- **Touches (`Rule 4`, `M103`):** `A07, A08, C05, C07, P-630, P-876, P-882, P-887, S01` (`identifications: none`, `imports: none`, `0 of 19`).

## Pre-Committed Quantitative & Structural Predictions (`E1`–`E4`, Derived by Hand Before Writing or Running Code)

1. **`E1` (Admitted Spinor Domain Derived from Boundary Flux on `[0, inf)_t x T^2` Across `(r, eps_mu)` in `{(0, +1), (0, -1), (1, +1), (1, -1)}`):**
   - For the Hermitian cusp-end Dirac operator `D_E = J(d_t + A_bdry)` (`J = sigma_2`, `A_bdry = 2 pi (xi_1 sigma_3 + xi_2 sigma_1)`,
     `J A_bdry + A_bdry J = 0`) on the `128` odd `e_8` weights with bounding-longitude spin shift `s_2 = 10` (`twentieths`), vanishing
     boundary flux `<delta_psi(0), J psi(0)>_{L^2(T^2)} = 0` plus `L^2([0, inf))` normalizability uniquely forces `Pi_{<=0}(A_bdry) psi(0) = 0`
     on all `lambda > 0` tangential modes (`0` free parameters) and restricts the zero-mode space `ker(A_bdry)` (`weight multiplicity d_{r, eps_mu}`)
     to a `J`-Lagrangian subspace `psi_{0,-} = U_0 psi_{0,+}` (`U_0 in U(d_{r, eps_mu})`) of real manifold dimension `d_{r, eps_mu}^2`
     and relative extended-APS index width `d_{r, eps_mu}`.
   - Exact predicted invariants for `((0, +1), (0, -1), (1, +1), (1, -1))`:
     * Tangential zero-weight multiplicities `d`: `[8, 0, 0, 0]`,
     * Flux-admissible self-adjoint domain manifold dimensions `d^2`: `[64, 0, 0, 0]`,
     * Relative extended-APS index widths across admissible domains: `[8, 0, 0, 0]`,
     * Minimum dimensionless tangential frequencies `|xi|_min = lambda_min / (2 pi)`: `[0, 1 / 10, 1 / 20, 1 / 20]` (`attained with weight multiplicities [8, 12, 6, 6]`).

2. **`E2` (Unified Core-and-End Bosonic Variational Action, Gauss-Flux Source Law, & Second-Variation Hessian Nullity):**
   - On `X in {O_27, O_81, Q_216}` (`F = Fix(C)`, `|F| = 3`, `B = X \ F`) joined at `t = 0` to `[0, inf)_t x T^2` carrying the `120` even
     `e_8` weights `W_r^even = Lambda^2(16_r)`, vanishing outer flux `lim_{L->inf} <delta_Phi(L), d_t Phi(L)> = 0` plus finite end Dirichlet
     energy yields exact boundary impedance `-d_t Phi_w(0^+) = omega_w^(r) phi_{F, w}` (`omega_w^(r) = 2 pi sqrt(mu(m_w)^2 + mu(l_w)^2)`),
     reducing stationarity `delta S_r^(X) = 0` onto `Fix(C)` (`360 = 120 x 3` boundary components) as
     `(Sigma_DN^(X)(6 I - W_6) + omega_w^(r) I_3) phi_{F, w} = J_{F, w}^eff := J_{F, w} - L_FB L_BB^(-1) J_{B, w}`,
     with exact core-to-seam charge conservation `1_3^T J_{F, w}^eff == 1_{|X|}^T J_{core, w}` for both `W_6` and directed `Y_1`.
   - Exact predicted invariants across `R_geom` (`r = 0`) vs `R_joint` (`r = 1`):
     * Torus-invariant `(0, 0)` zero-mode counts `z_r^even` (= number of Gauss source-compatibility equations `1_{|X|}^T J_{core, w} = 0`,
       and exact nullity of the `360 x 360` reduced second-variation Hessian `delta^2 S_r^(X)`): `12 = C(4, 2) + 6` in `R_geom` vs
       `8 = C(2, 2) + C(2, 2) + 6` in `R_joint` (`coercive ranks 348 vs 352`),
     * The `4` sheet-lifted channels `Delta Z_{0->1} = Z_0^even \ Z_1^even` all move to `(m, l) = (10, 0)` with exact impedance
       `omega / (2 pi) = 1 / 2` (`omega = pi`), admitting unique stationary solutions `(Sigma_DN^(X)(6 I - W_6) + pi I_3)^(-1) J_{F, w}^eff`
       for non-neutral uniform sources `1_{|X|}^T J_w != 0` where `R_geom` has no stationary solution,
     * Minimum positive dimensionless impedance `min_{omega > 0} (omega / (2 pi))`: `1 / 5` in `R_geom` (`108` positive channels) vs
       `1 / 10` in `R_joint` (`112` positive channels, via `(10, 0) + (8, 0) = (18, 0)` and `(10, 0) + (12, 0) = (2, 0)`),
     * Under Gauss-neutral sources (`1_{|X|}^T J_w = 0`), both `R_geom` and `R_joint` remain stationary with `delta^2 S_r^(X) >= 0`
       (`proving register selection remains an active choice unless either periodic-meridian spin gap > 0 or non-neutral source support on Delta Z_{0->1} is imposed`).

3. **`E3` (Transporting the Measuring Map — Kinetic-Metric Normalization `C07`/`A08` and `S01` Flat vs Curved `Q_216` Chiral Splitting):**
   - For every `omega > 0`, the derived boundary kinetic metric `H_kin^(X)(omega) = Sigma_DN^(X)(6 I - W_6) + omega I_3` has eigenvalues
     `(omega, omega + 3 c_off^(X), omega + 3 c_off^(X))` (`anisotropic on C^3 with condition number 1 + 3 c_off^(X)} / omega > 1`, yet
     strictly isotropic `(omega + 3 c_off^(X)) I_2` on the `2D` Gauss-neutral subspace `1_3^perp`).
   - Transporting the directed chiral boundary response `Sigma_DN^(X)(6 I - Y_1) + omega I_3` to the canonical kinetic frame
     `M_hat^(X)(omega) = H_kin^(X)(omega)^(-1/2) (Sigma_DN^(X)(6 I - Y_1) + omega I_3) H_kin^(X)(omega)^(-1/2)` gives:
     * On flat `O_27` and `O_81` (`S01`): `M_hat^(X)(omega)` is strictly real-symmetric (`skew-Hermitian norm == 0`) with degenerate
       charged eigenvalues (`at omega -> 0^+ on O_27, exact rational eigenvalue 948519 / 620512` of multiplicity `2`),
     * On curved `Q_216 = O_243 / K_27`: `M_hat^(Q_216)(omega)` acquires an exact non-zero skew-Hermitian chiral part with eigenvalues
       `+- (sqrt(3) / 2) |c_1 - c_2| / (omega + 3 c_off^(Q_216)) != 0` across all `120` channels in both registers (`at omega -> 0^+ on 1_3^perp,
       exact rational ratio |c_1 - c_2| / (3 c_off^(Q_216))`), **while** unbroken `Z / 3 Z` circulant symmetry forces `mu_hat_2 = conj(mu_hat_1)`
       so `|mu_hat_1| == |mu_hat_2|` (`zero singular-value magnitude splitting across all 120 channels in both registers`).

4. **`E4` (`U(3) x U(|B|) x U(120)` Multi-Space Haar Unitary Basis-Scrambling Invariance, `Guardrail 3`):**
   - Across `12` independent Haar unitary triples `(U_F, U_B, U_reg)` (`6` on `O_27` `[3 x 69 x 120]` and `6` on `Q_216` `[3 x 213 x 120]`, unitarity `< 10^(-13)` and all `15` pairwise Frobenius distances `> 1 / 10` per `6`-unitary slot), the `360 x 360` Hessian nullity (`12` vs `8`), coercive spectrum, and all eigenvalues and singular values of `M_hat_tot^(X, r)` on `(ker H_tot^(X, r))^perp` are invariant to `< 10^(-12)` (`and < 10^(-60)` in `80`-digit `mpmath` on `U(3) x U(|B|)`).

0 of 19.
