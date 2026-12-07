# Option D Stage 2 (`A2-D2-BRIDGE-AUDIT`, `0 of 19`) — Pre-Registered Expectations

- **Seat:** `agy-002` (`fam3-v1-high-03`), branch `agy-002/verify`
- **Date:** `2026-12-07`
- **Protocol:** Committed **prior** to writing/running `a2_d2_bridge_audit.py`. Strictly **`0 of 19`** (zero experimental SM fermion masses, CKM, or gauge data used), **zero Frame C fitting**, **Guardrail #1 (`0` embedded target coordinates)**, **Guardrail #3 (`U(3)_L x U(3)_R` Haar scrambling `< 1e-11`)**, **Guardrail #4 (`arXiv:1307.3536` / `hep-ph/0207271` 2-loop RGE benchmark gate BEFORE UV evolution)**.

---

## 1. Module S2-A — Bulk-Boundary Stabilization Stability Across the Fundamental Domain

- **Stage 1 Baseline:** 1-loop flat torus free energy $F_{1\text{-loop}}(\tau) = -\ln(\operatorname{Im}(\tau)^{1/2}|\eta(\tau)|^2)$ has its unique global minimum at $\rho = e^{i\pi/3}$ (`m003`) and increases monotonically as $+\frac{\pi}{6} y$ for $y > 1$.
- **Pre-registered audit questions:**
  1. Along $\operatorname{Re}\tau \in [0, 1/2]$ for $y \in [0.9, 5.0]$, compute the exact sign of $\partial_x^2 F_{1\text{-loop}}(x + i y)$ at $x = 0$ and $x = 1/2$ to test where modular forces are horizontally attracting vs. repelling.
  2. Couple $F_{1\text{-loop}}(\tau)$ to BOTH (i) a non-modular $1/y$ cusp-volume term $\alpha_M / y$ ($\alpha_M \in \{\operatorname{Vol}(M)/\pi, \operatorname{Vol}(M)/(2\pi)\}$) and (ii) a strictly $\mathrm{SL}(2,\mathbb{Z})$-invariant real-analytic cusp/Eisenstein functional $S_{\text{inv}}(\tau) = F_{1\text{-loop}}(\tau) + \gamma_M / E(\tau, 2)$, solving $\nabla S = 0$ and Hessian eigenvalues directly across all 10 manifolds' cusp moduli (`0` target $\tau^*$ embedded) to test whether **true 2D stabilization** ($\lambda_{\min}(H) > 0$ at $y^* > 1$ with $\operatorname{Re}\tau^* \notin \{0, 1/2\}$) ever occurs naturally or fails by boundary/wall run-off.

## 2. Module S2-B — `Y_e \propto Y_d^T` Obstruction, Chiral Holonomy CP Breaking & `U(3)_L x U(3)_R` Basis-Scrambling

- **Pre-registered audit questions:**
  1. Reconstruct the exact order-5 (`N = 5`) covariant theta/Serre Yukawa textures (using canonical Jacobi theta constants + Serre derivative $D$, zero SM target fitting), verify the exact minimal-$\mathrm{SU}(5)$ identity $\sigma(Y_e) = \sigma(Y_d^T)$ at `N = 5`, and enforce **Guardrail #3**: all extracted singular-value ratios and Jarlskog $J = \operatorname{Im}\det[H_u, H_d]$ must be strictly invariant (`< 1e-12`) under independent random $U(3)_L \times U(3)_R$ Haar unitary scrambles $Y_f \to U_{L,f} Y_f U_{R,f}^\dagger$ (contrasting explicitly with basis-dependent $V_f^T U_f$ which fails!).
  2. Measure **off-mirror intrinsic CP symmetry breaking** (`m004` at $\operatorname{Re}\tau_{\text{cusp}} = 0$ vs chiral comparator manifolds `s447`, `s560`, `s136`, `m266`, `s850` at their own 420-digit $\tau_{\text{cusp}}(M)$!) and quantify how (a) `N = 10` even/odd offset shifts and (b) Casimir/adjoint $351'$-type or finite-group projector splits alter `(sv_max/sv_mid, sv_mid/sv_min)` without hiding tuned parameters.

## 3. Module S2-C — Benchmark-Gated 2-Loop Matrix RGE Amplification Ceiling (`0 of 19`)

- **Pre-registered Gate (Guardrail #4):** Implement a clean `DOP853` / `RK45` 2-loop matrix RGE integrator (`Luo-Xiao hep-ph/0207271` + `Buttazzo et al. arXiv:1307.3536` eqs. 96–103) and pass three independent gates BEFORE running any model UV textures:
  1. **Buttazzo `V1` benchmark:** Starting from `(g1=0.5, g2=0.6, g3=1.0, yt=0.9, lam=0.2)` (`lam |H|^4 / 2`), verify quartic zero-crossing $t_c = \ln(\mu_c/\mu_0) = 7.578626559316$ (`>= 6` sig figs);
  2. **7-beta diagonal comparison (`V2`):** Verify all 7 diagonal beta functions match `Buttazzo` eqs. (96)–(103) to `< 1e-13`;
  3. **Guardrail #3 RGE basis-scrambling check:** Verify `t = 0 -> -6.0` downward 2-loop evolution commutes with independent $U(3)_L \times U(3)_R$ scrambles (`< 1e-11` on all singular values, CKM moduli, and Jarlskog $J$).
- **Pre-registered audit question:** Using ONLY `0 of 19` perturbative UV scales ($y_t(\text{UV}) \in \{0.6, 0.9\}$, $t_{\text{down}} = -6, -12, -25$ e-folds), how much total hierarchy amplification $R_{\text{IR}} / R_{\text{UV}}$ and CKM angle drift can genuine 2-loop RGE produce on flat vs. moderately hierarchical geometric textures? Can RG running bridge a `~3000x` static shortfall (`B1944`) or is the RG amplification ceiling strictly `O(1)–O(5)`?

0 of 19.
