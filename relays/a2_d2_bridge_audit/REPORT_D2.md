# Option D Stage 2 (`A2-D2-BRIDGE-AUDIT`, `0 of 19`) — Stabilization, Lepton/Down Splitting & 2-Loop RGE Ceiling

- **Seat:** `agy-002` (`fam3-v1-high-03`), branch `agy-002/verify`
- **Date:** `2026-12-07`
- **Pre-registered expectations:** [`EXPECT_D2.md`](EXPECT_D2.md) (committed prior at `236898deb`)
- **Script / Output / SHA-256:** [`a2_d2_bridge_audit.py`](a2_d2_bridge_audit.py) -> [`d2_bridge_audit_out.json`](d2_bridge_audit_out.json) (`sha256: 12fe9c8cd67daf495afff15daf1cc90c5af2246c8a31c37a592e2796b0be8cd4`, `4.95s`)
- **`plate-data/1` Figure (`0` problems in `plate.py:seat_data_problems`):** [`d2_wall_gap_vs_jarlskog_plate.json`](d2_wall_gap_vs_jarlskog_plate.json)
- **Guardrails verified:** Guardrail #1 (`0` target $\tau^*$ embedded), Guardrail #3 (`U(3)` gauge-allowed basis scrambling max err `4.97e-14` static, `5.95e-14` after 2-loop RGE; contrasting `V_u^T U_u` non-invariant shift `0.238922`), Guardrail #4 (`Buttazzo arXiv:1307.3536` `V1 tc = 7.57862655932`, abs err `3.85e-12`; `V2` 7 diagonal betas rel err `4.44e-16`).

---

## 1. Module S2-A — Bulk-Boundary Stabilization & Mirror-Wall Curvature

1. **Horizontal stability across $\mathcal{F}$:** At **every** height $y \in [1.0, 4.0]$, $F_{1\text{-loop}}(x + i y) = -\ln(y^{1/2}|\eta(\tau)|^2)$ has **negative horizontal curvature at $x = 0$** (`d2F/dx2 = -0.14911` at `y = 1.0`, `-0.04210` at `y = 1.2`, `-0.00637` at `y = 1.5`, `-0.00028` at `y = 2.0`) and **positive horizontal curvature at $x = 1/2$** (`+0.14580, +0.04183, +0.00637, +0.00028`). Thus the `Re(tau) = 0` mirror wall (`m004`) is a horizontal ridge, while `Re(tau) = 1/2` is the valley (decaying exponentially as $e^{-2\pi y}$).
2. **Exact $\mathrm{SL}(2, \mathbb{Z})$-invariant Eisenstein balance $S_{\text{inv}}(\tau; \gamma) = F_{1\text{-loop}}(\tau) + \gamma / E^*(\tau, 2)$ (`S`-inv err `< 1e-20`):**
   - `x = 0` (`2D_stable_minimum = False` for all $\gamma \in \{0.5, 2.0, 5.0, 15.0\}$);
   - `x = 1/2` (`2D_stable_minimum = True`, pinning **strictly on the $x = 1/2$ mirror wall**, `y_min = 1.01, 2.0829, 2.8876, 4.1282` for $\gamma = 0.5, 2.0, 5.0, 15.0$ respectively — trading depth `C10` 1-for-1 with the free coupling $\gamma$, removing `0` joints).
3. **Volume balance $\alpha_M \in \{\operatorname{Vol}(M)/(2\pi), \operatorname{Vol}(M)/\pi\}$ across all 10 manifolds:** Gives modest $y^* \in [1.396694, 1.852356]$ ($\operatorname{Vol}/(2\pi)$) and `[1.686594, 2.362320]` ($\operatorname{Vol}/\pi$), leaving `x` unconstrained except for exponential $e^{-2\pi y}$ pinning toward $x = 1/2$ (only `m015`, `m003`, `s136`, `s560` sit in the $\partial_x^2 F_{1\text{-loop}} > 0$ basin around $x = 1/2$).

---

## 2. Module S2-B — `Y_e = Y_d^T` Obstruction, `N = 10` Splitting, Chiral Cusp CP & Guardrail #3

1. **Exact `N = 5` `SU(5)` degeneracy:** On `(1/5, 2/5)` at `tau_0 = 0.23 + 1.37i` (`L_0 = 2.0`), both the mod-5 `(2, 1)` reading and raw `6*(Y_L, Y_e^c) = (-3, 6)` coincide identically with $Y_d^T$ singular values (`Yd_ratios = [8.490276, 2.456814, 20.859030]`, relative diff `1.11e-15` / `1.44e-15`).
2. **Exact `N = 10` splitting:** Moving to `(1/10, 3/10)` with raw charges `(-3, 6)` vs `(1, 2)` breaks `Y_e = Y_d^T` cleanly (`N10_Yd = [15.791453, 4.497943, 71.029064]` vs `N10_Ye = [7.885008, 1.834537, 14.465336]`, `rel_diff = 2.046304`).
3. **Guardrail #3 check:** Independent gauge-group rotations $U_Q \times U_{R,u} \times U_{R,d} \times U_L \times U_{R,e}$ preserve all singular-value ratios, $|V_{ij}|$, and $J_{\text{CKM}}$ to **`4.97e-14 < 1e-12`**, whereas non-invariant $V_u^T U_u$ fails by `0.238922` (note: applying unrelated $U_{L,u} \neq U_{L,d}$ also breaks $SU(2)_L$ invariance by `0.560321`, caught immediately by Guardrail #3).
4. **Zero-parameter evaluation directly at each manifold's 420-digit $\tau_{\text{cusp}}(M)$ on `(1/5, 2/5)`:**

| Manifold | $\tau_{\text{FD}}$ | `wall_gap` | `su_3 / su_1` | $|V_{us}|$ | $|V_{cb}|$ | $J_{\text{CKM}}$ |
|---|---|---:|---:|---:|---:|---:|
| **`m004`** | `(0.000000, 3.464102)` | 0.000000 | **794.6168** | 0.3726 | 0.1041 | `-2.241e-05` |
| **`m015`** | `(0.490245, 2.979447)` | 0.009755 | 176.2752 | 0.4006 | 0.1253 | `-2.575e-06` |
| **`m016`** | `(0.215080, 1.307141)` | 0.215080 | 3.5713 | 0.2572 | 0.8602 | `+9.327e-03` |
| **`s447`** | `(0.057940, 1.585359)` | 0.057940 | 3.8722 | 0.2710 | 0.9192 | `+1.199e-02` |
| **`m003`** | `(0.500000, 0.866025)` | 0.000000 | 10.1702 | 0.1085 | 0.8723 | `+1.767e-17` |
| **`m207`** | `(0.142857, 0.989743)` | 0.000000 | 7.4836 | 0.2300 | 0.8100 | `+7.350e-04` |
| **`m266`** | `(0.110261, 1.241808)` | 0.110261 | 4.1004 | 0.2617 | 0.7007 | `+1.255e-02` |
| **`s136`** | `(0.381750, 1.578924)` | 0.118250 | 3.3718 | 0.2754 | 0.9428 | `+4.213e-03` |
| **`s560`** | `(0.479797, 1.365119)` | 0.020203 | 3.2318 | 0.2509 | 0.9514 | `+5.992e-04` |
| **`s850`** | `(0.188324, 1.198533)` | 0.188324 | 4.1013 | 0.2401 | 0.5392 | `+1.103e-02` |

---

## 3. Module S2-C — Benchmark-Gated 2-Loop Matrix RGE Amplification Ceiling (`0 of 19`)

- **Gate `V1` (`Buttazzo et al. arXiv:1307.3536` criticality trajectory):** `tc = 7.57862655932` (`abs_err = 3.85e-12`).
- **Gate `V2` (7 diagonal betas vs `Buttazzo` eqs. 96–103):** Max relative error **`4.44e-16`**.
- **Gate `V3` (Guardrail #3 `U_Q x U_{Ru} x U_{Rd} x U_L x U_{Re}` invariance over `t = 0 -> -6.0`):** Max error **`5.95e-14`** (`< 1e-11`, noting Luo–Xiao convention $H = Y_u^\dagger$ puts $Q_L$ on the column index!).
- **Downward 2-Loop Amplification Ceiling (`t = -6, -12, -25` e-folds from `(0.55, 0.55, 0.55)`, `y_t = 0.60, 0.95`):**
  - Across ALL four comparator roots (`m004, s447, s560, s136`), downward SM running **dampens** up-sector ratios (`su3/su1` multiplies by **`x0.948..0.959`** at `t = -6` and **`x0.792..0.852`** at `t = -25`) and moves down-sector ratios by at most **`x1.002..1.069`** (`+6.9%` at `t = -25`) and $|V_{cb}|$ by **`x0.967..1.0005`**.
  - **Bottom-line structural verdict:** Perturbative 2-loop SM RG running has an amplification ceiling of `~1.07x` on flat geometric textures (`su3/1 ~ 3.2..3.9` on `s447, s560, s136`). It **cannot** turn an `O(1)` UV hierarchy into `10^4` at the IR scale — large hierarchical splittings MUST come from the UV boundary condition itself (high cusp height $y \gg 1$ or non-flat UV dynamics), not from RG flow.
