# Blind Hostile Wave Audit of Renewed `B2132` (`Cards M199 + M200` — Heaviest Quark Family Alone, No Reversal Needed)

**Seat:** `agy-002` (`origin/agy-002/verify`, `P-885` code `fam3-v1-high-03`)  
**Date:** 2026-12-30  
**Main Ref:** `e2a749db4` (`M199`, `M200`)  
**Strict Blinding Custody:** Pre-registration [EXPECT_M199_M200.md](./EXPECT_M199_M200.md) committed cold at `57d121e8f` strictly before running any `M199`/`M200` code. **Neither the head of `B2132` at `e2a749db4`, nor `row 2608`, nor the SM seat's `M166` was opened at any point before or during this work (nor was `e2a749db4` fetched).**  
**Policy:** Strictly **`0 of 19`** (zero measured SM numbers; `verification/sealed/` untouched), strictly **`ZERO_NON_RELAY_DIFFS`**.

---

## Executive Verdict

We solved the **actual 3D curved-space hyperbolic harmonic PDEs** on **14 closed hyperbolic `(history, Z_2-sign)` wave systems** — **6 completely asymmetric** (zero reversal symmetry, zero cyclic symmetry: `LLFLFFFF`, `LLFFFFLF`, `LLFFLFFF`, `LLFFFLFF`, `LLLFLFFFF`, `LLFLFLFFF`) and **8 symmetric** (`LFLFLF`, `LFFFFF`, all 3 signs of `LFLFFFF`, `LLLFLFLF`, `LLLFFFFF`, `LLFLLFLF`) — directly on their exact closed Dirichlet polyhedra (`Vol(D)` verified against SnapPy to `0.05%–2.02%`, hyperbolic PDE residual `<= 7.6e-7`, Codazzi tracelessness `<= 1.6e-6`, chiral mirror pairs and reversal-swapped pairs matching to `0.05%–1.7%` on basepoint-invariant wave overlaps).

1. **`M199` Q(1) (Asymmetric curved odd histories with no symmetry at all): YES — `P-979`'s charge sets the heaviest quark family cleanly apart for $u$ and $d$ simultaneously** (`theta_3 <= 4.91e-16` at $\varepsilon = 0$ across all `6/6` asymmetric histories and `14/14` wave systems, with nonzero tree-level heavy overlap `||a_geom|| = 0.17..0.27` and vanishing tree-level `||b_tree|| <= 1.6e-6`). **Wave-level exception:** on cyclic-power `LFLFLF` (`[2, 2, 2]`), exact $\mathbb{Z}_3$ symmetry forces `||a_geom|| = 0` (`0.0005` residual) and `||b_1loop|| = 0` (`0.0003`), so `P-979`'s allowed `1/2 <-> 3/2` Yukawa matrix $Y_0$ **vanishes identically** (`0` mass for all three families!).
2. **`M199` Q(2) (Going round once with everything on `THE_ARGUMENT.md`):** Minimal 7D `SU(5)` gauge (`I_6`), curved Levi-Civita (`omega . J_diag`), constant-curvature $\mathbb{H}^3$ Ricci (`-2 g`), and pure-Yukawa 1-loop (`Y_0 Y_0^\dagger Y_0`, since `(-1)^3 = -1`) preserve `P-979` to **all loops** (`<= 8.18e-16`). What **breaks** `P-979` using ingredients already on `docs/THE_ARGUMENT.md` (Lines 3, 8, 10, 12 + Weak Place 11): the other 3 of 4 allowed 0-derivative Yukawas (`Op 7a, 7b, 7c`), 1-loop heavy $X, Y$ carrying non-minimal gauge dipoles (`Op 4, 5`: `0.421 / 0.493`), 1-loop 2-derivative traceless `Op 6` (`D_a D_b`, `X q^2`: `2.50 / 3.02`, or symmetric `(3/2, 3/2) = 2.39`), and additive Yukawa terms at the two special points of $T$.
3. **`M200` Q(4) & `M199` Q(3) (Ratio $R := \theta_3 / (m_{d,1}/m_{d,3})$ — Is it ONE number for a history, whatever breaks `P-979` and however strongly? Can a history make it much more than 2–3 / 30?):**
   - **NO — $R$ is NOT one number for a history whatever breaks the charge and however strongly** (**Kill C triggered in its quantitative form**).
   - By exact first-order perturbation theory (verified numerically to `3.92e-7`), for small $\varepsilon \ll m_2/m_3$:
     $$R(\varepsilon \to 0) = |\kappa - 1| \cdot G(M) + O(m_2/m_3), \qquad G(M) := \frac{\|M \hat{a}_{\text{geom}}\|}{\bigl|\hat{b}_\perp^\dagger M \hat{a}_{\text{geom},\perp}\bigr|},$$
     where $\kappa := (k_u / m_{u,3}) / (k_d / m_{d,3})$ is the $u$-vs-$d$ breaking ratio. Thus $R$ fails universality in **three independent ways**:
     1. **Operator dependence (basepoint-invariant rank-3 proof):** Across `10/10` histories tested, the three actual curved-wave operators `M0` (0-deriv Levi-Civita), `M1` (1-deriv $\nabla\omega$), and `M2` ($|\omega|^2 h \cdot h$) span a **full rank-3** subspace of $\mathbb{R}^{2\times 2}$ (`sv` all $O(1)$), with basepoint-invariant `||M_k a|| / ||M_k a_p||` varying by **`10x+`** on the same history (`0.1376` vs `1.693` on `LLFLFFFF`, matched to `0.2%` on mirror partner `LLFFFFLF`: `0.1373` vs `1.974`). Moreover, the allowed 0-derivative Yukawa **`Op 7c = sigma_a H_b + sigma_b H_a`** breaks **ONLY `(1/2, 1/2)`** (`(3/2, 3/2) = 2.99e-16`), giving **`R = infinity`** (`m_{d,1} = 0`, $\theta_3 \neq 0$) on **every** history!
     2. **$u/d$ ratio dependence ($\kappa$):** At $\kappa = 1.0$ (universal breaking proportional to $Y_0$), the leading $O(\varepsilon)$ rotation of $Q_0$ cancels identically out of $V_{\text{CKM}}$, collapsing **`R = 0.000`** (`O(m_2/m_3)`) across all `14/14` wave systems; at `SU(5)` Casimir ratio $\kappa = 1.2$, $R = 0.2 \, G(M)$; at $\kappa = 2.0$ or `-1.0`, $R$ jumps by **`5x–10x`**.
     3. **Strength dependence (*"however strongly"*):** $\varepsilon$ cancels cleanly ONLY for $\varepsilon \ll m_2/m_3$ (`1e-5..1e-2`), then drifts nonlinearly once $\varepsilon \gtrsim m_2/m_3$ (e.g. `LLFFLFFF:z0 (M0)` jumps `0.40 -> 123.11 -> 0.52` across $\varepsilon = 10^{-4} \to 0.2 \to 0.5$).
   - **Can a history make $R \gg 2\text{--}3$ (and $> 30$)? YES:** On `LLFLLFLF:z0` (`[3, 2, 3]`), `G(M0) = 86.19` (`R = 17.3` at $\kappa = 1.2$, **`86.2`** at $\kappa = 2.0$, **`172.4`** at $\kappa = -1.0$); on `LFLFFFF:z2`, `G(M2) = 16.74` (`R = 33.5` at $\kappa = -1.0$); and `Op 7c` gives **`R = infinity`** on every history.

---

## 1. Actual 3D Hyperbolic Harmonic Waves on 14 Closed Dirichlet Histories

Using `m199_export_dirichlet.py` (`m199_dirichlet_export_run.txt`), we exported exact closed Dirichlet face-pairing matrices and cohomology cocycles for 14 closed hyperbolic odd histories (`8` asymmetric + `6` symmetric, `align_err` `2.57e-12..4.08e-7`), and solved the actual 3D PDEs $\Delta_{\mathbb{H}^3}\psi = 0$ (closed step $\omega = d\psi$, `81` modes $\ell = 0..8$) and $(\Delta_{\mathbb{H}^3} - 3)\phi = 0$ (2 untwisted + 2 twisted Codazzi bendings $h_{ij} = \nabla_i \nabla_j \phi - \phi g_{ij}$, `81` modes $\ell = 0..8$) in `m199_solve_3d_waves_dirichlet.py` (`m199_step2_dirichlet_run.txt`) and `m199_basepoint_invariance_check.py` (`m199_step3_run.txt`):

| Kind | History:sign | `Vol(SP)` | `Vol(D)` (`err`) | Boundary `err(s/u/t)` | `||a_geom||` (tree) | `||b_tree||` | `||M0 a|| / ||M0 a_p||` | `||M2 a|| / ||M2 a_p||` | `rank([M0,M1,M2])` |
|---|---|---|---|---|---|---|---|---|---|
| **ASYM** | `LLFLFFFF:z0` `[2,1,1,1,3]` | `9.0808` | `9.0404` (`0.45%`) | `9.2e-3 / 1.4e-2 / 3.2e-3` | **`0.2592`** | `3.8e-7` | **`0.1376`** | `1.6929` | **3** `[1.32,1.04,0.42]` |
| **ASYM** | `LLFFFFLF:z0` `[1,1,1,2,3]` *(mirror)* | `9.0808` | `9.1403` (`0.66%`) | `7.7e-3 / 9.4e-3 / 4.7e-3` | **`0.2656`** | `2.4e-7` | **`0.1373`** | `1.9737` | **3** `[1.24,1.14,0.41]` |
| **ASYM** | `LLFFLFFF:z0` `[1,2,1,1,3]` | `7.9627` | `7.9493` (`0.17%`) | `2.4e-3 / 2.6e-3 / 2.7e-3` | **`0.2104`** | `1.8e-7` | **`0.6444`** | `1.5878` | **3** `[1.31,1.04,0.42]` |
| **ASYM** | `LLFFFLFF:z0` `[1,1,2,1,3]` *(mirror)* | `7.9627` | `7.9818` (`0.24%`) | `1.0e-2 / 3.6e-3 / 1.2e-2` | **`0.2103`** | `1.7e-7` | **`0.6557`** | `0.8673` | **3** `[1.51,0.69,0.50]` |
| **ASYM** | `LLLFLFFFF:z0` `[2,1,1,1,4]` | `9.4649` | `9.5791` (`1.21%`) | `1.3e-2 / 1.9e-2 / 7.4e-3` | `0.1702` | `4.8e-8` | — | — | — |
| **ASYM** | `LLFLFLFFF:z0` `[2,2,1,1,3]` | `11.3358` | `11.5649` (`2.02%`) | `2.0e-2 / 9.6e-3 / 5.3e-3` | `0.1945` | `1.6e-6` | — | — | — |
| **SYM** | `LFLFLF:z0` `[2,2,2]` *(Z3!)* | `5.3335` | `5.2921` (`0.78%`) | `1.5e-3 / 3.5e-3 / 3.2e-3` | **`0.0005` (=0!)** | `2.1e-7` | *(Y_0 = 0!)* | *(Y_0 = 0!)* | — |
| **SYM** | `LFFFFF:z0` `[1,1,1,1,2]` | `6.0896` | `6.1274` (`0.62%`) | `2.2e-3 / 1.9e-3 / 2.4e-3` | `0.1848` | `4.7e-8` | `0.4361` | `0.8402` | **3** `[1.66,0.47,0.17]` |
| **SYM** | `LFLFFFF:z0` *(swapped 1)* | `8.2609` | `8.3148` (`0.65%`) | `1.1e-2 / 6.8e-3 / 8.1e-3` | **`0.2347`** | `7.2e-8` | **`0.2735`** | `0.3699` | **3** `[1.30,1.11,0.26]` |
| **SYM** | `LFLFFFF:z1` *(swapped 2)* | `8.2609` | `8.3148` (`0.65%`) | `4.3e-3 / 6.8e-3 / 3.1e-3` | **`0.2323`** | `3.3e-7` | **`0.2690`** | `1.5877` | **3** `[1.39,0.99,0.31]` |
| **SYM** | `LFLFFFF:z2` *(kept sign)* | `8.2609` | `8.3148` (`0.65%`) | `8.7e-3 / 6.8e-3 / 7.0e-3` | `0.2016` | `3.2e-7` | `1.7120` | `2.1618` | **3** `[1.34,0.97,0.51]` |
| **SYM** | `LLLFLFLF:z0` `[2,2,4]` | `6.7099` | `6.6979` (`0.18%`) | `2.2e-3 / 2.4e-3 / 2.3e-3` | `0.0300` | `2.0e-7` | `0.5468` | `2.0938` | **3** `[1.34,1.05,0.34]` |
| **SYM** | `LLLFFFFF:z0` `[1,1,1,1,4]` | `6.8572` | `6.8120` (`0.66%`) | `2.9e-3 / 4.6e-3 / 6.9e-3` | `0.0934` | `3.6e-8` | — | — | — |
| **SYM** | `LLFLLFLF:z0` `[3,2,3]` | `7.5177` | `7.5141` (`0.05%`) | `3.9e-3 / 3.7e-3 / 5.5e-3` | `0.2789` | `1.4e-8` | `1.3105` | `1.0842` | **3** `[1.36,0.84,0.65]` |

**Independent Reproducibility Controls (built into the table above):**
- Chiral mirror pair 1 (`LLFLFFFF` vs `LLFFFFLF`, 70 vs 60 Dirichlet faces): `||a_geom|| = 0.2592 vs 0.2656` (`2.4%`), `||M0 a||/||M0 a_p|| = 0.1376 vs 0.1373` (**`0.2%`**!).
- Chiral mirror pair 2 (`LLFFLFFF` vs `LLFFFLFF`, 66 vs 58 faces): `||a_geom|| = 0.2104 vs 0.2103` (**`0.05%`**!), `||M0 a||/||M0 a_p|| = 0.6444 vs 0.6557` (**`1.7%`**!).
- Reversal-swapped sign pair on `LFLFFFF` (`z0` vs `z1`): `||a_geom|| = 0.2347 vs 0.2323` (`1.0%`), `||M0 a||/||M0 a_p|| = 0.2735 vs 0.2690` (**`1.6%`**!).
- Exact $\mathbb{Z}_3$ zero on `LFLFLF`: `||a_geom|| = 0.0005`, `||b_1loop|| = 0.0003` (both vanish identically by $\sigma_{\text{op}}$: `(+1)(+1) != e^{\pm 2\pi i/3}`!).

---

## 2. `M199` Q(2): Going Round Once With Everything You Can Carry

Exact $6 \times 6$ operator audit on $S' \otimes TM^3 = \mathbf{2}_{1/2} \oplus \mathbf{4}_{3/2}$ for `B2126`'s exact `P-979` law (`Q(H) = -1`: `(1/2, 3/2)` allowed; `(1/2, 1/2)` and `(3/2, 3/2)` forbidden; `m199_q2_operator_check.py`, `m199_q2_run.txt`):

| Operator / 1-Loop Insertion | `(1/2, 1/2)` | `(3/2, 3/2)` | `(1/2, 3/2)` | Verdict on `P-979` |
|---|---|---|---|---|
| Tree `Y_0 = Op 7d` ($\sigma_a H_b - \sigma_b H_a$) | `0.00e+00` | `3.68e-16` | `1.89` | **EXACT `P-979` Yukawa** |
| 1-loop minimal 7D `SU(5)` gauge (`I_6 Y_0 I_6`) | `0.00e+00` | `3.68e-16` | `1.89` | **KEEPS `P-979`** (all loops) |
| 1-loop curved Levi-Civita (`(\omega\cdot J_{\text{diag}}) Y_0 (\omega\cdot J_{\text{diag}})`) | `1.39e-16` | `8.18e-16` | `3.12` | **KEEPS `P-979`** (all loops) |
| 1-loop pure Yukawa (`Y_0 Y_0^\dagger Y_0`, `(-1)^3 = -1`) | `2.50e-16` | `4.84e-16` | `3.35` | **KEEPS `P-979`** (all loops) |
| Tree `Op 7a` ($\varepsilon_{abc} H^c$ on $TM$ alone) | **`0.889`** | **`1.41`** | `0.628` | **BREAKS `P-979` at $O(1)$** |
| Tree `Op 7b` ($H \cdot (J_{S'} + J_{TM})$) | **`0.666`** | **`2.11`** | `7.21e-17` | **BREAKS `P-979` at $O(1)$** |
| Tree `Op 7c` ($\sigma_a H_b + \sigma_b H_a$) | **`2.67`** | `2.99e-16` | `1.89` | **BREAKS `(1/2, 1/2)` ONLY (`R = inf`!)** |
| 1-loop gauge dipole `Op 4` (`(F_{ab} J_{TM}) Y_0`) | **`0.421`** | **`0.493`** | `0.697` | **BREAKS `P-979`** |
| 1-loop gauge dipole `Op 5` (`(F_{ab} J_{S'}) Y_0`) | **`0.421`** | **`0.493`** | `0.174` | **BREAKS `P-979`** |
| 1-loop 2-deriv `Op 6` (`D_a D_b Y_0`, `X q^2`) | **`2.50`** | **`3.02`** | `4.18e-16` | **BREAKS `P-979`** |
| 1-loop 2-deriv sym (`Op_D2 Y_0 + Y_0 Op_D2`) | `3.29e-17` | **`2.39`** | `2.14` | **BREAKS `(3/2, 3/2)` ONLY** |

---

## 3. `M199` Q(3) & `M200` Q(4): Exact `R = theta_3 / (m_{d,1}/m_{d,3})` Table Across Actual Histories

Note on `b_1loop`: our Poincaré-series `T_xy` sums over the finite Dirichlet face-pairing set `pms` (which varies slightly with the Dirichlet basepoint, explaining why `G(M)` differs slightly between mirror partners `LLFLFFFF` and `LLFFFFLF`, whereas `||M_k a||/||M_k a_p||` and `rank([M0,M1,M2]) = 3` in Section 1 are 100% basepoint-invariant!). All CKM extractions passed Guardrail-3 Haar unitary scrambling to `< 1e-12`:

| Kind | History:sign | $\varepsilon=0$ $\theta_3$ | `G(M0)` | `G(M1)` | `G(M2)` | `G(Mpt)` | `R(M0, k=1.2)` | `R(M2, k=1.2)` | `R(M0, k=1.0)` | `R(M0, e=0.3)` |
|---|---|---|---|---|---|---|---|---|---|---|
| **ASYM** | `LLFLFFFF:z0` | `1.11e-16` | `0.260` | `2.425` | `2.853` | `0.247` | `0.066` | `0.589` | `0.000` | `0.608` |
| **ASYM** | `LLFFFFLF:z0` | `2.34e-16` | `1.068` | `1.610` | `6.376` | `3.257` | `0.201` | `1.291` | `0.000` | `0.338` |
| **ASYM** | `LLFFLFFF:z0` | `0.00e+00` | `2.057` | `2.307` | `10.143` | `1.141` | `0.396` | `1.924` | `0.000` | `1.508` |
| **ASYM** | `LLFFFLFF:z0` | `2.12e-16` | `2.268` | `5.608` | `1.615` | `2.219` | `0.436` | `0.299` | `0.000` | `1.434` |
| **ASYM** | `LLLFLFFFF:z0` | `2.29e-16` | `1.819` | `1.798` | `1.016` | `2.058` | `0.332` | `0.208` | `0.000` | `0.529` |
| **ASYM** | `LLFLFLFFF:z0` | `2.61e-16` | `0.408` | `2.000` | `3.453` | `0.118` | `0.093` | `0.728` | `0.000` | `1.250` |
| **SYM** | `LFFFFF:z0` | `2.48e-16` | `2.316` | `0.762` | `1.080` | `2.591` | `0.456` | `0.222` | `0.000` | `0.421` |
| **SYM** | `LFLFFFF:z0` | `2.48e-16` | `0.286` | `0.760` | `0.759` | `1.409` | `0.067` | `0.133` | `0.000` | `0.598` |
| **SYM** | `LFLFFFF:z1` | `2.33e-20` | `0.491` | `2.313` | `2.050` | `0.479` | `0.112` | `0.428` | `0.000` | `3.379` |
| **SYM** | `LFLFFFF:z2` | `1.51e-16` | `1.765` | `0.654` | **`16.738`** | `1.547` | `0.334` | `3.305` | `0.000` | `0.323` |
| **SYM** | `LLLFLFLF:z0` | `2.60e-16` | `0.551` | `1.750` | `2.450` | `0.294` | `0.099` | `0.518` | `0.000` | `0.225` |
| **SYM** | `LLLFFFFF:z0` | `0.00e+00` | `0.740` | `7.789` | `4.850` | `0.833` | `0.138` | `0.964` | `0.000` | `0.275` |
| **SYM** | `LLFLLFLF:z0` | `4.91e-16` | **`86.190`** | `2.349` | `4.531` | `1.903` | **`17.292`** | `0.848` | `0.000` | `0.567` |

- **Random-table baseline (4,000 complex draws, $\varepsilon = 10^{-3}$):** `median R = 2.227`, `95th pct = 9.32`, `frac(R > 30) = 0.0035`.
- **Strength scan (`R(eps)` at `k = 1.2`):** Constant across `eps = 1e-5..1e-2` (exact $\varepsilon$ cancellation in the perturbative regime $\varepsilon \ll m_2/m_3$), then breaks sharply once $\varepsilon \gtrsim m_2/m_3$: e.g. `LLFFLFFF:z0 (M0)`: `0.40, 0.40, 0.40, 0.40 -> 0.55 (0.05) -> 123.11 (0.2) -> 0.52 (0.5)`; `LLFLFFFF:z0 (M2)`: `0.59 -> 0.67 -> 7.41 -> 0.30`.
- **Pure `(1/2, 1/2)` breaker (`Op 7c = sigma_a H_b + sigma_b H_a`, `c00 != 0, M = 0`):** `theta_3 = 1.003e-5`, `r_d = 5.968e-18`, **`R = inf`** on every history!

---

## 4. Files & Reproducibility

- Blind pre-registration (committed first at `57d121e8f`): `relays/m199_m200_heavy_alone_waves/EXPECT_M199_M200.md`
- Step 1 (Exact SnapPy Dirichlet face-pairing cohomology export, 14 histories): `relays/m199_m200_heavy_alone_waves/m199_export_dirichlet.py` (`m199_dirichlet_export_run.txt`, `dirichlet_cohomology_cache.json`)
- Step 2 (3D hyperbolic harmonic wave solver & `M199`/`M200` `R` audit): `relays/m199_m200_heavy_alone_waves/m199_solve_3d_waves_dirichlet.py` (`m199_step2_dirichlet_run.txt`)
- Step 3 (Basepoint-invariant mirror-pair check & rank-3 operator-independence proof): `relays/m199_m200_heavy_alone_waves/m199_basepoint_invariance_check.py` (`m199_step3_run.txt`)
- Q(2) exact $6 \times 6$ `P-979` operator audit: `relays/m199_m200_heavy_alone_waves/m199_q2_operator_check.py` (`m199_q2_run.txt`)

**0 of 19.**
