# Option D Stage 3A (`A2-D3-CURVED-N10-CHECK`, `0 of 19`) — Curved `DR*` + `N = 10` Feasibility Check & Non-Cusp Spectral Spreads

- **Seat:** `agy-002` (`fam3-v1-high-03`), branch `agy-002/verify`
- **Date:** `2026-12-07`
- **Pre-registered expectations:** [`EXPECT_D3.md`](EXPECT_D3.md) (committed prior at `32e9abfa5`)
- **Script / Output / SHA-256:** [`a2_d3_curved_n10_check.py`](a2_d3_curved_n10_check.py) -> [`d3_curved_n10_out.json`](d3_curved_n10_out.json) (`sha256: fff711e68c7dcd08623b20d92bf6384ef9c2eb8a23b6d4d0eec96855ac12e111`, `3.09s`)
- **`plate-data/1` Figure (`0` problems in `plate.py:seat_data_problems`):** [`d3_wall_gap_vs_n10_curved_su31_plate.json`](d3_wall_gap_vs_n10_curved_su31_plate.json)
- **Guardrails enforced:** Strictly `0 of 19`, zero SM targets, Guardrail #1 (`0` fitted $\tau^*$ or $y^*$), Guardrail #3 (`U_Q x U_{Ru} x U_{Rd} x U_L x U_{Re}` relative scrambling error `1.93e-14 < 1e-12`).

---

## 1. Test 1 — `N = 10` + `S01`-Free Curved `DR*(tau)` at Zero-Parameter $\tau_{\text{cusp}}(M)$

### 1.1 Primary Cohort Sweep (`L in {1.0, 2.0, 4.0}`, `N5_flat` vs `N10_flat` vs `N10_curved`)

| Manifold | $L$ | Mode | `su_3 / su_1` | `sd_3 / sd_1` | `se_3 / se_1` | `e / d` split | $|V_{us}|$ | $|V_{cb}|$ | $J_{\text{CKM}}$ |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|
| **`m004`** | 1.0 | `N10_curved` | 40648.983 | 302408.281 | 1454.089 | 0.005 | 0.0282 | 0.1407 | `4.17e-05` |
| **`m004`** | 2.0 | `N5_flat` | 794.617 | 1984.540 | 1984.540 | 1.000 | 0.3726 | 0.1041 | `-2.24e-05` |
| **`m004`** | 2.0 | `N10_flat` | 26969.117 | 159970.834 | 793.344 | 0.005 | 0.0420 | 0.4147 | `2.47e-04` |
| **`m004`** | 2.0 | `N10_curved` | **46816.251** | **327980.185** | **1475.483** | **0.004** | 0.0346 | 0.2392 | `5.27e-05` |
| **`m004`** | 4.0 | `N10_curved` | 54695.859 | 335057.843 | 1491.976 | 0.004 | 0.0433 | 0.4355 | `7.04e-05` |
| **`s447`** | 1.0 | `N10_curved` | 30.796 | 98.490 | 9.216 | 0.094 | 0.2688 | 0.8575 | `1.20e-02` |
| **`s447`** | 2.0 | `N5_flat` | 3.872 | 18.111 | 18.111 | 1.000 | 0.2710 | 0.9192 | `1.20e-02` |
| **`s447`** | 2.0 | `N10_flat` | 43.008 | 98.353 | 12.180 | 0.124 | 0.1860 | 0.9436 | `6.00e-03` |
| **`s447`** | 2.0 | `N10_curved` | 49.505 | 128.689 | 12.101 | 0.094 | 0.1996 | 0.9319 | `5.92e-03` |
| **`s447`** | 4.0 | `N10_curved` | 95.410 | 231.796 | 21.445 | 0.092 | 0.1227 | 0.9695 | `1.85e-03` |
| **`s560`** | 1.0 | `N10_curved` | 11.491 | 163.620 | 20.784 | 0.127 | 0.2631 | 0.9163 | `-6.67e-03` |
| **`s560`** | 2.0 | `N5_flat` | 3.232 | 21.660 | 21.660 | 1.000 | 0.2509 | 0.9514 | `5.99e-04` |
| **`s560`** | 2.0 | `N10_flat` | 16.704 | 180.352 | 30.994 | 0.172 | 0.1731 | 0.9424 | `-1.70e-03` |
| **`s560`** | 2.0 | `N10_curved` | 18.270 | 232.360 | 30.157 | 0.130 | 0.1729 | 0.9523 | `-2.69e-03` |
| **`s560`** | 4.0 | `N10_curved` | 34.973 | 412.800 | 53.915 | 0.131 | 0.0937 | 0.9702 | `-7.46e-04` |
| **`s136`** | 1.0 | `N10_curved` | 20.851 | 219.333 | 16.321 | 0.074 | 0.2718 | 0.8634 | `-3.79e-03` |
| **`s136`** | 2.0 | `N5_flat` | 3.372 | 19.668 | 19.668 | 1.000 | 0.2754 | 0.9428 | `4.21e-03` |
| **`s136`** | 2.0 | `N10_flat` | 28.504 | 228.745 | 22.997 | 0.101 | 0.1828 | 0.9516 | `-3.43e-04` |
| **`s136`** | 2.0 | `N10_curved` | 32.884 | 316.773 | 22.716 | 0.072 | 0.1873 | 0.9384 | `-1.96e-03` |
| **`s136`** | 4.0 | `N10_curved` | 62.786 | 604.212 | 40.341 | 0.067 | 0.1049 | 0.9746 | `-6.85e-04` |

### 1.2 All 10 Comparator Manifolds at `L = 2.0`, `N10_curved`

| Manifold | `wall_gap` | `su_3 / su_1` | `sd_3 / sd_1` | `se_3 / se_1` | `e / d` | $|V_{us}|$ | $|V_{cb}|$ | $|V_{ub}|$ | $J_{\text{CKM}}$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **`m004`** | 0.000000 | 46816.2511 | 327980.1852 | 1475.4826 | 0.0045 | 0.03457 | 0.23918 | **0.97074** | `5.26526e-05` |
| **`m015`** | 0.009755 | 4938.8684 | 26812.3598 | 318.2091 | 0.0119 | 0.06046 | 0.37567 | **0.92626** | `-6.42898e-04` |
| **`m016`** | 0.215080 | 17.6493 | 65.2349 | 13.3072 | 0.2040 | 0.24179 | 0.92853 | 0.21308 | `2.40178e-03` |
| **`s447`** | 0.057940 | 49.5045 | 128.6888 | 12.1011 | 0.0940 | 0.19964 | 0.93192 | 0.31228 | `5.91746e-03` |
| **`m003`** | 0.000000 | 10.0338 | 42.9901 | 34.7893 | 0.8092 | 0.21599 | 0.53117 | 0.07407 | `-2.42102e-03` |
| **`m207`** | 0.000000 | 9.2356 | 15.6438 | 14.5224 | 0.9283 | 0.33496 | 0.43182 | 0.10780 | `3.98408e-03` |
| **`m266`** | 0.110261 | 16.9911 | 38.3841 | 10.4799 | 0.2730 | 0.25608 | 0.90919 | 0.20124 | `5.98902e-03` |
| **`s136`** | 0.118250 | 32.8837 | 316.7733 | 22.7157 | 0.0717 | 0.18728 | 0.93843 | 0.30456 | `-1.95601e-03` |
| **`s560`** | 0.020203 | 18.2697 | 232.3597 | 30.1572 | 0.1298 | 0.17290 | 0.95229 | 0.19813 | `-2.69492e-03` |
| **`s850`** | 0.188324 | 13.7287 | 39.9864 | 12.3058 | 0.3077 | 0.26390 | 0.89505 | 0.18163 | `3.50793e-03` |

---

## 2. Test 2 — Non-Cusp Operator Dynamic Ranges (`D1`, `D3`, `L3`)

- **`L3` `Markoff_Ma` (`n = 2, 3, 4`, dims `6, 18, 54`):** Exact transfer ratio $\lambda_{\text{PF}} / |\lambda_{\min \neq 0}| = \mathbf{3.0}$ at all three levels (`36/12`, `108/36`, `324/108`).
- **`L3` `Weave_Xgen_ext_69` (`dim = 69`):** $\lambda_{\text{PF}} = 7.145383$, $|\lambda_{\min \neq 0}| = 0.198627$, ratio **`35.9738`**.
- **`D3` Quotient Laplacians ($\lambda_{\max} / \lambda_1$):** `2T` spans `3.4574` (`m207`) to `4.8664` (`m004, s447, m003, m266, s136, s850`); `PSL(2, 7)` spans `19.2591` (`m016`) to `40.7990` (`s447`).
- **`D1` Twisted `2T` Alexander Polynomials $\Delta_{M, 2T}(t)$:** Exact root-modulus ratio $\max|r|/\min|r|$ sits tightly in **`1.0` (`m004, m003, m207`) to `1.2974` (`s850`)** (`s447: 1.1973`, `s560: 1.1819`, `s136: 1.1216`, `m266: 1.0856`); large unit-circle `cmax/cmin` values (`46,491.56` on `s447`, `260,284.07` on `s136`) reflect near-unit-circle polynomial zeros rather than an isolated eigenvalue hierarchy.

---

## 3. Clean Scientific Verdict (`S3-A` & Full Option D)

1. **Yes, `N = 10` + curved `DR*` breaks both the flat ceiling and `Y_e = Y_d^T` on `m004` at ZERO fitted $\tau^*$ (`su3/1 = 46,816`, `sd3/1 = 327,980`, `se3/1 = 1,475`), YET simultaneously exhibits structural misalignments:** on `m004` (`N10_curved`), down-sector spread exceeds up-sector (`sd > su`), `V_ub = 0.97074` dominates CKM (`|V_ub| > |V_cb| > |V_us|` — inverted off-diagonal ordering!), and `m004` still sits on the unstable `Re = 0` ridge.
2. **Every chiral low-$y$ peer (`s447, s560, s136`) remains capped well below $10^3$** even under `N = 10` + curved `DR*` + `L = 4.0` (`su3/1 <= 95.41`, `V_cb = 0.93..0.97`), and all non-cusp operators (`Ma`, `X_gen`, `D1` roots, `D3`) sit strictly inside `O(1–41)`.
3. **Final Option D Diagnosis (`0 of 19`):** Stopping before Stage 3 SM target comparison is strongly vindicated — the program's missing link is NOT fine-tuning `N = 5` vs `N = 10` or adding curved `DR*`, nor can 2-loop RGE bridge an `O(1)` gap (`<= 1.069x`). A genuine physical prediction requires Step 3/Step 7 dynamics fixing a stable high-hierarchy state with proper CKM alignment from first principles.
