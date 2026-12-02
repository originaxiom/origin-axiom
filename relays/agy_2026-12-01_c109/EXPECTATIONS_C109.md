# Pre-Committed Expectations — `AGY-C109` (`M39` Items 1 & 3: Forward-Remediation of Unpushed `AGY-C108` on Roadmap Step 3, `0 of 19`)

- **Seat / Branch:** `agy` (`fam3-v1-high-01`), `agy/cusp-action-2026-11-20`
- **Custody & Forward-Remediation Note (`P-885`):** Supersedes unpushed `AGY-C108` (`8cd9136ab..54efcf154`, kept unrewritten in git history) prior to push:
  1. Explicitly writes one unified total action `S_tot = S_bos + S_spin` with formally Hermitian cusp-end Dirac operator `H_E = i D_E = i J(d_t + A_bdry)` (`D_E = J(d_t + A_bdry)` formally skew-Hermitian).
  2. States and proves the exact Calderon / generalized-APS Cauchy-subspace theorem on bounded (`extended-L^2`) stationary end solutions `(d_t + A_bdry) Psi = 0` plus maximal self-adjoint vanishing boundary flux `<delta_psi(0), J psi(0)> = 0`, using strict negative spectral projection `Pi_{<0}(A_bdry) psi(0) = 0` (`0` parameters on non-zero tangential modes) together with `J`-Lagrangian `W_0 = {psi_{0, -} = U_0 psi_{0, +}}` (`U_0 in U(d)`, real dimension `d^2`, relative extended-APS index width `d`) on `ker(A_bdry)`, verified symbolically in `SymPy` and across Haar `U(8)` matrices.
  3. Binds every list identifier (`reps_13`, `spin_64`, index pairs `0 <= i < j < 16`) explicitly in `- definitions:` for cold-reader rebuilds.
- **Touches (`Rule 4`, `M103`):** `A07, A08, C05, C07, P-630, P-876, P-882, P-887, S01` (`identifications: none`, `imports: none`, `0 of 19`).

## Pre-Committed Quantitative & Structural Predictions (`E1`–`E4`)

1. **`E1` (Spinor Sector of `S_tot` — Bounded Stationary End + Maximal `J`-Lagrangian Boundary Flux Across `(r, eps_mu)` in `{(0, +1), (0, -1), (1, +1), (1, -1)}`):**
   - For `H_E = i D_E = i J(d_t + A_bdry)` (`J = sigma_2`, `A_bdry = 2 pi (xi_1 sigma_3 + xi_2 sigma_1)`, `H_E^dag = H_E`,
     `D_E^dag = -D_E`) in `S_spin[Psi] = (1 / 2) Re int_0^inf <Psi, H_E Psi> dt` on the `128` odd `e_8` weights (`bounding longitude
     spin s_2 = 10`), bounded stationary end solutions `Psi(t) = exp(-t A_bdry) psi(0)` (`eliminating exponentially growing
     E_{<0}(A_bdry) modes`) plus maximal self-adjoint vanishing boundary flux `<delta_psi(0), J psi(0)> = 0` uniquely select
     `E_{>0}(A_bdry) (+) W_0` (`strict Pi_{<0}(A_bdry) psi(0) = 0` on non-zero tangential modes; `W_0` parameterized by
     `U_0 in U(d_{r, eps_mu})` of real dimension `d^2` and relative extended-APS index width `d` on `ker(A_bdry)`).
   - Invariants across `((0, +1), (0, -1), (1, +1), (1, -1))`:
     * Zero-weight multiplicities `d`: `[8, 0, 0, 0]`,
     * Flux-admissible `J`-Lagrangian manifold dimensions `d^2`: `[64, 0, 0, 0]`,
     * Relative extended-APS index widths: `[8, 0, 0, 0]`,
     * Minimum dimensionless tangential frequencies `|xi|_min`: `[0, 1 / 10, 1 / 20, 1 / 20]` (`attained with weight multiplicities [8, 12, 6, 6]`).

2. **`E2` (Bosonic Sector of `S_tot` — Gauss-Flux Source Law, Stationarity, & Second-Variation Hessian Nullity):**
   - Vanishing outer flux plus finite end Dirichlet energy induces `-d_t Phi_w(0^+) = omega_w^(r) phi_{F, w}`, reducing stationarity
     onto `Fix(C)` as `(Sigma_DN^(X)(6 I - W_6) + omega_w^(r) I_3) phi_{F, w} = J_{F, w}^eff := J_{F, w} - L_FB L_BB^(-1) J_{B, w}`
     with exact core-to-seam Gauss conservation `1_3^T J_{F, w}^eff == 1_{|X|}^T J_{core, w}` (`both W_6 and Y_1`), even zero-mode
     counts `[12, 8]`, `360 x 360` Hessian nullities `[12, 8]`, coercive ranks `[348, 352]`, minimum positive dimensionless impedances
     `[1 / 5, 1 / 10]` across `[108, 112]` channels, Gauss-neutral stationarity in both registers, and non-neutral uniform source
     exclusion of `R_geom` vs unique positive-Hessian solvability in `R_joint` on the `4` lifted channels `Delta Z_{0->1}` (`(0, 0) -> (10, 0), omega = pi`).

3. **`E3` (Transporting the Measuring Map — `C07`/`A08` Kinetic Metric & `S01` Flat vs Curved `Q_216` Chiral Splitting):**
   - `H_kin^(X)(omega) = Sigma_DN^(X)(6 I - W_6) + omega I_3` is anisotropic on `C^3` (`1 + 3 c_off^(X) / omega > 1`) yet strictly
     isotropic on `1_3^perp`; `M_hat^(X)(omega) = H_kin^(X)(omega)^(-1/2) (Sigma_DN^(X)(6 I - Y_1) + omega I_3) H_kin^(X)(omega)^(-1/2)`
     has zero skew-Hermitian part on flat `O_27`, `O_81` (`zero-frequency eigenvalue 948519 / 620512` on `O_27`) vs exact non-zero
     skew-Hermitian eigenvalues `+- (sqrt(3) / 2) |c_1 - c_2| / (omega + 3 c_off^(Q_216)) != 0` on curved `Q_216` (`zero-frequency
     ratio 81352950437731118226128 / 1977993448647072314681363`), while unbroken `Z / 3 Z` symmetry locks `|mu_hat_1| == |mu_hat_2|`
     across all `120` channels in both registers.

4. **`E4` (`U(3) x U(|B|) x U(120)` Multi-Space Haar Unitary Basis-Scrambling Invariance, `Guardrail 3`):**
   - Across `12` Haar triples (`6` on `O_27`, `6` on `Q_216`, unitarity `< 10^(-13)`, all `90` pairwise distances `> 1 / 10`), Hessian nullities `[12, 8]` and all `348 / 352` positive Hessian eigenvalues, singular values, and Hermitian/skew-Hermitian eigenvalues of `M_hat_tot` are invariant to `< 10^(-12)` (`and < 10^(-60)` in `80`-digit `mpmath` on `U(3) x U(69)`).

0 of 19.
