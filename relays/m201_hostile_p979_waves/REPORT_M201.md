# Blind Hostile Wave Audit of `B2132` by `P-979`'s Own Rule (`Card M201` — `LFLFLFFF` `01` First, Exact Corner-Free Floor, & Gauge Dipoles `Op 4`/`Op 5`)

**Seat:** `agy-002` (`origin/agy-002/verify`, `P-885` code `fam3-v1-high-03`)  
**Date:** 2026-12-30  
**Main Ref:** `b29b95ac2` (`Card M201`, `row 2616`)  
**Strict Blinding Custody:**
- Pre-registration [EXPECT_M201.md](./EXPECT_M201.md) committed strictly cold at `f060761f2` **before** fetching `b29b95ac2`, opening `which_pairs_may_join.py`, or running any `M201` code.
- **We opened ONLY `which_pairs_may_join.py` (as explicitly requested by `M201`) and did NOT open the head of `B2132` (`FINDINGS.md`), `B2132`'s table of four, `row 2608`, or the SM seat's `M166` before computing and committing all numbers in this report.**
- *(Note: our earlier blind `M199+M200` push at `c440fde6a` had already independently caught `P-979`'s exact `Op 7d` rule `y(3/2,1/2) = -y(1/2,3/2)` and solved 14 closed Dirichlet histories blind; `M201` now delivers `LFLFLFFF` `01` first at `ell <= 8` & `ell <= 9`, the exact corner-free floor across all 12 wave systems with linear-in-$\omega$ 2-derivative `X q^2` and `Op 4/5` wave overlaps, the `which_pairs_may_join.py` check, and the full `Op 4`/`Op 5` calculation.)*  
**Policy:** Strictly **`0 of 19`**, **`ZERO_NON_RELAY_DIFFS`**.

---

## Executive Verdict (Against Pre-Registered Kill Criteria in [EXPECT_M201.md](./EXPECT_M201.md))

| `M201` Item | Question | Direct Verdict on Actual 3D Curved-History Waves |
| :--- | :--- | :--- |
| **Item (0)** | Did `main`'s `which_pairs_may_join.py` get `P-979`'s rule (`Op 7d`) right? | **YES on `7a..7d`** (`7d` joins only unlike labels `1/2 <-> 3/2`, `T/L = O(1)` at small $\varepsilon$); **too optimistic in 3 ways** vs actual waves (`Cu` drawn independent of `C` instead of `Cu = C`, hardcoded `c_00 = 0` missing `Op 7c -> T/L = inf`, and `main`'s own seed `2` already hits `T/L = 3,706.8`). |
| **Item (1)** | On **`LFLFLFFF` (`01`) FIRST** and comparison histories: what is `T / L` and its exact corner-free floor? Is it one number for a history whatever breaks the charge and however strongly? | **SHARP TWO-PART ANSWER — NO overall, WITH an unexpected exact local-bulk collapse theorem!**<br>1. **Exact Local Collapse (New):** By Codazzi + harmonicity ($M_1 \equiv 0$) and Codazzi + Bochner on $K=-1$ ($M_{6,\text{sym}} = M_{6,\text{cross}} = M_{6,\text{new}} \propto M_0$), **every local 0-deriv and 2-deriv $\varepsilon$-odd bulk operator collapses onto ONE single matrix `M0`!** On **`LFLFLFFF` (`01`)**, `M0` has exact self-reverse floor **`(T/L)_floor(rho = 0) = 0.504`** (`0.512` at $\ell\le 8$, `0.504` at $\ell\le 9$).<br>2. **Yet `T / L` is STILL NOT one number for `LFLFLFFF` (`01`) or any history (Kills 1 & 3 triggered):** Going round once is **non-local** on the history! The exact global 1-loop heavy $(X,Y)$ geodesic-wrapping operators break constant-curvature collapse and span **both** dimensions of `LFLFLFFF`'s 2D reversal-allowed `(3/2,3/2)` space (`sv = [1.676, 1.080]`, `cos(M0, XY_an) = 0.235`), shifting the exact floor on `LFLFLFFF` (`01`) across **`0.504` (`M0`), `0.658` (`SM_an`), `1.177` (`XY_an`, `Op 4/5` & 1-loop `Op 6`), `1.570` (`XY_sc`), `5.537` (`Mpt`), and `inf` (`Op 7c`)**; multiplying by `|rho - 1|` collapses `T/L -> 0` at `rho = 1` (and shifts `3x` between `rho = 4/3` and `2.0`); and nonlinear drift breaks strength-independence for $\varepsilon \gtrsim m_2/m_3$ (`0.505 -> 1.812 -> 4.624`). |
| **Item (2)** | `Op 4` ($F_{ab} J_{TM}$) and `Op 5` ($F_{ab} J_{S'}$): same table or another? How large beside `X q^2`? | **ANOTHER table (strictly orthogonal, `cos = 0.0000`, to both `7a/7b` and `{Op 6, Y_0}`; exact opposite signs between `Op 4` and `Op 5` since `Op 4 + Op 5` keeps `P-979` to `1.96e-16`), AND `O((c_4 - c_5) X q^1)` — ONE FULL POWER OF `1/q` LARGER than `X q^2` (Kill 2 triggered!)** unless 7D Lorentz isotropy (`B2126` line 140) is explicitly added, which pushes them to `O((c_4 - c_5) X q^2)`. |

---

## 0. Verification of `main`'s `which_pairs_may_join.py`

We ran `which_pairs_may_join.py` (`b29b95ac2`) and checked it line by line against our independent $6 \times 6$ projector proof (`m199_q2_operator_check.py`, `m201_op4_op5_exact_audit.py`):
- **What `main` got right:**
  1. The `7a..7d` table (`7d antisymmetric: 0.00, 0.00, 3.14` — joining **only** unlike labels `1/2 <-> 3/2`) matches our `m199_q2_run.txt` identically.
  2. Under `7d` ("ours") at small $\varepsilon$, `T / L` is $O(1)$ ($\varepsilon$ cancels), whereas under the like-labels rule (`7b`) `T / L ~ O(\varepsilon)`.
- **Three places where `which_pairs_may_join.py` is too optimistic relative to actual waves:**
  1. **Independent `Cu` vs identical geometric wave space (`Cu = C`):** `which_pairs_may_join.py` draws `Cu` independently of `C`, finding a `53%` median shift in `T / L` at `rho = 1.0`. On **actual curved-history waves**, $u^c$ and $d^c$ inhabit the **same** untwisted cohomology space $H^1(M_w; \mathbb{R}^{3,1})$ and $Q$ is the same twisted space, so any single geometric `(3/2, 3/2)` operator gives `Cu = C` (proportional!), which shifts `T / L` by **`|rho - 1|`** — collapsing **`T / L -> 0`** (`O(m_2/m_3)`, a `100%` drop) at `rho = 1.0`!
  2. **Hardcoded `d[0, 0] = u[0, 0] = 0` (`c_00 = 0`):** `which_pairs_may_join.py` puts breaking **only** in the `(3/2, 3/2)` block. Yet `Op 7c` (`sigma_a H_b + sigma_b H_a`) populates **only** `(1/2, 1/2)` (`(3/2, 3/2) = 0`, giving **`T / L = inf`** on every history!), and `Op 4`/`Op 5` populate **both** `(1/2, 1/2)` and `(3/2, 3/2)`.
  3. **Pole tail even in `main`'s own 3 seeds:** Seed `2` of `which_pairs_may_join.py` itself hits **`T / L = 3,706.8`** (from the exact $1/|\hat{b}_\perp^\dagger M \hat{a}_\perp|$ pole).

---

## 1. Item (1): Actual 3D Waves & Exact Corner-Free Floor `(T / L)_floor` on `LFLFLFFF` (`01`) First + 11 Comparison Histories/Signs

All numbers below come **solely from actual 3D hyperbolic harmonic waves** solved on exact closed Dirichlet fundamental polyhedra (`m201_export_lflflfff.py`, `m201_exact_global_floors.py`, `m201_lflflfff_3d_waves.py` — **no random tables, no sizes put in**, Guardrail-3 Haar unitary scrambling verified to `< 1e-12`).

### 1A. Three Exact Mathematical Theorems Proved & Verified on Closed Curved Waves

1. **Exact Self-Reverse Floor Theorem (Why the Corner Drops Out Completely on `LFLFLFFF` `01`):**
   On any self-reverse closed hyperbolic odd history with a reversal-kept $\mathbb{Z}_2$ sign (`LFLFLFFF` `01`, `LFLFFLFF`, `LFFFFF`, `LFLFFFF:z2`, `LLLFLFLF`, `LLFLLFLF`), exact linear reversal $\tilde{\tau} = U_0 T$ ($\det = +1$) forces $Q = (-1;\, +1, -1)$, $R = (+1;\, +1, -1)$, and $H = -1$, so:
   $$Y(\varepsilon) \;=\; \begin{pmatrix} \varepsilon c_{00} & a_+ & 0 \\ 0 & 0 & \varepsilon m_{+-} \\ b_- & \varepsilon m_{-+} & 0 \end{pmatrix}.$$
   Hence $Q_+$ is strictly lone ($m_1 = \varepsilon |m_{+-}|$), $Q_-$ is strictly middle ($m_2 = |b_-|$), $\hat{b}_\perp$ is **automatically parallel** to $M \hat{a}_\perp$, and at small $\varepsilon \ll m_2/m_3$ (for $M_u = \rho M_d$ with identical geometric wave spaces $u^c, d^c \in H^1(M_w; \mathbb{R}^{3,1})$):
   $$\frac{T}{L} \;=\; \left(\frac{T}{L}\right)_{\text{floor}} \;=\; |\rho - 1| \cdot \frac{\|M \hat{a}\|}{\|M \hat{a}_\perp\|} \;=\; |\rho - 1| \cdot \left|\frac{m_{-+}}{m_{+-}}\right| + O\!\left(\frac{m_2}{m_3}\right).$$
   Thus on `LFLFLFFF` (`01`), the corner-free floor is **EXACT** (zero dependence on the 1-loop corner $\vec{b}$), and every $\tilde{\tau}$-preserving $(3/2, 3/2)$ operator lives inside an **exact 2-dimensional** space $\mathbb{R}^2 \ni (m_{+-}, m_{-+})$.

2. **Exact Vanishing of the 1-Derivative $\nabla\omega$ Bulk Operator ($M_1 \equiv 0$):**
   For any harmonic 1-form $\omega$ ($\nabla_i \omega_j = \nabla_j \omega_i$, $\operatorname{div}\omega = 0$) and symmetric traceless Codazzi bendings $h^{(t)}, h^{(u)}$ ($\nabla_i h_{jk} = \nabla_j h_{ik}$, $\operatorname{div} h = 0$) on a closed manifold $M_w$:
   $$M_1(a, b) \;=\; \int_{M_w} h^{(t)}_{a,il} h^{(u)l}_{b,j} \nabla^i \omega^j \, d\mathrm{vol} \;=\; -\frac{1}{2} \int_{M_w} \nabla_j\bigl(h^{(t)}_a \cdot h^{(u)}_b\bigr)\omega^j \, d\mathrm{vol} \;=\; +\frac{1}{2} \int_{M_w} \bigl(h^{(t)}_a \cdot h^{(u)}_b\bigr)(\operatorname{div}\omega)\, d\mathrm{vol} \;\equiv\; \mathbf{0}.$$
   Verified across all 12 histories: $\|M_1\| = 0.0013\text{--}0.0091$ (`O(err_boundary)`, shrinking from `0.0099` at $\ell\le 8$ to `0.0065` at $\ell\le 9$ on `LFLFLFFF`).

3. **Exact Collapse of ALL Local 0-Derivative and 2-Derivative $\varepsilon$-Odd Bulk Operators onto ONE Matrix `M0`:**
   On any closed constant-curvature hyperbolic 3-manifold ($K = -1$), Codazzi symmetry ($\nabla_l h_{im} = \nabla_m h_{il}$), Bochner's identity ($\Delta_{\text{rough}}\omega = -2\omega$, $\Delta_{\text{rough}} h = c\,h$ with identical $c$ for $h^{(t)}, h^{(u)}$), and $d\omega = 0$ force **all three** local 2-derivative $\varepsilon$-odd bulk integrals to collapse identically onto $M_0(a, b) = \int \varepsilon^{ijk} h^{(t)}_{a,il} h^{(u)l}_{b,j} \omega_k\, d\mathrm{vol}$:
   $$\int \varepsilon^{ijk}(\nabla_p h^{(t)}_{il})(\nabla^p h^{(u)l}_j)\omega_k \;=\; \int \varepsilon^{ijk}(\nabla_l h^{(t)}_{im})(\nabla^m h^{(u)l}_j)\omega_k \;\propto\; M_0, \qquad \int \varepsilon^{ijk}(\nabla_i h^{(t)}_{pq})(\nabla_j h^{(u)pq})\omega_k \;\propto\; M_0.$$
   Verified numerically on full 1,280-point quadrature (`LFLFFFF:z0`: `cos(M0, M6_sym) = 0.9937`, `M6_cross == M6_sym` identically). **Crucial physical consequence:** What genuinely breaks local constant-curvature collapse on actual curved waves is **going round once** — the **non-local** 1-loop Green's function wrapping nontrivial geodesics $\gamma \in \pi_1(M_w) \setminus \{1\}$ (`K_XY(x)`, `T_XY(x)` for twisted heavy $X,Y$ bosons; `K_SM(x)`, `T_SM(x)` for untwisted SM bosons, summed over all `606–1,192` nontrivial group elements in the geodesic ball $d(0, \gamma\cdot 0) \le 4.2$ with basepoint-independent cutoff $d(x, \gamma x) < 3.2$ and exponential kernel $e^{-2.5 d}/\sinh d$), plus additive point Yukawas (`Mpt`) and `(1/2, 1/2)` breaking (`Op 7c`).

### 1B. `LFLFLFFF` (`01`) FIRST — Spectral Convergence, Exact Floor, $u/d$ Ratio $\rho$, and Strength $\varepsilon$

`LFLFLFFF` (`places = [2, 2, 1, 1, 2]`, `Vol = 10.4547`, `68` Dirichlet faces, `OutR = 2.13`, `align_err = 1.04e-8`) has a **unique** `(dS = 1, dB = 2)` $\mathbb{Z}_2$ character out of all 3 (`[(0,0), (1,2), (0,0)]` — uniquely identifying `01`!):

- **Spectral Convergence (`ell <= 8` [81 modes] vs `ell <= 9` [100 modes]):**
  - `ell <= 8`: `Vol = 10.3905 (0.61%)`, `err(s/u/t) = 2.7e-2 / 6.3e-3 / 3.2e-3`, `||a_g|| = 0.1803`, `||M0|| = 0.1904`, `||M1|| = 0.0099`; floors at `rho = 0`: `M0 = 0.5116`, `SM_sc = 0.4963`, `SM_an = 0.6336`, `XY_sc = 1.3077`, `XY_an = 1.3947 (cos0 = 0.168)`, `Mpt = 4.9623`.
  - `ell <= 9`: `Vol = 10.4175 (0.36%)`, `err(s/u/t) = 1.5e-2 / 3.6e-3 / 2.0e-3`, `||a_g|| = 0.1812`, `||M0|| = 0.1889`, `||M1|| = 0.0065`; floors at `rho = 0`: **`M0 = 0.5039`, `SM_sc = 0.4958`, `SM_an = 0.6580`, `XY_an = 1.1774 (cos0 = 0.235)`, `XY_sc = 1.5704`, `Mpt = 5.5366`**, and `Op 7c = inf`.
  - Operator-span singular values `[M0, XY_sc, XY_an, SM_an]` on `LFLFLFFF` (`01`): **`[1.676, 1.080, 0.153, 0.004]`** — `M0` and `XY_an` (`cos = 0.235`) span **both** dimensions of `LFLFLFFF`'s exact 2D reversal-allowed `(3/2, 3/2)` space (`sv[3] = 0.004`), so linear combinations cover $(0, \infty)$!

- **Exact `T / L` on `LFLFLFFF` (`01`) (`ell <= 9`, Guardrail-3 Haar check `< 1e-12`) across `rho = k_u / k_d` (`eps = 1e-4`):**

| Wave Operator on `LFLFLFFF` (`01`) | `rho = 0.00` | `rho = 0.04` | `rho = 1.00` | `rho = 4/3` (`SU(5)` vtx) | `rho = 3/2` (`SU(5)` leg) | `rho = 2.00` (heavy `XY`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **`M0`** (all local 0d + 2d $\varepsilon$-odd bulk) | **0.505** | 0.485 | **0.000** | 0.168 | 0.253 | 0.505 |
| **`SM_an`** (1-loop untwisted SM geodesic) | **0.660** | 0.633 | **0.000** | 0.220 | 0.330 | 0.660 |
| **`XY_an`** (1-loop heavy `XY` `Op 4/5` & `Op 6`) | **1.180** | 1.133 | **0.000** | 0.393 | 0.590 | 1.180 |
| **`XY_sc`** (1-loop heavy `XY` scalar geodesic) | **1.574** | 1.511 | **0.000** | 0.525 | 0.787 | 1.574 |
| **`Mpt`** (point Yukawa at Dirichlet center) | **5.537** | 5.315 | **0.000** | 1.846 | 2.768 | 5.537 |
| **`Op 7c`** (`(1/2, 1/2)` breaking only) | **`inf`** | **`inf`** | **`inf`** | **`inf`** | **`inf`** | **`inf`** |

- **Strength Scan `T / L(eps)` on `LFLFLFFF` (`01`) (`rho = 0`, `m_2/m_3 = 0.05`):**
  - `M0`: `eps = 1e-5..0.05` -> `0.505` (flat), then **`eps = 0.2` -> `1.812`**, **`eps = 0.5` -> `4.624`**.
  - `XY_an`: `eps = 1e-5..0.05` -> `1.180` (flat), then **`eps = 0.2` -> `3.092`**, **`eps = 0.5` -> `8.175`**.
  - `XY_sc`: `eps = 1e-5..0.05` -> `1.574` (flat), then **`eps = 0.2` -> `3.427`**, **`eps = 0.5` -> `9.148`**.
  - Hence `T / L` is strength-independent **only** for $\varepsilon \ll m_2/m_3$ — it fails *"however strongly"*.

### 1C. Full 12-History/Sign Table — Exact Corner-Free Floors at `rho = 0` + Mirror-Pair Invariance Audit

| Kind | History:sign | Vol | `#g` (ball) | `||a_g||` | `||M1||` (Thm 1: `0`) | `fl(M0)` | `fl(XY_sc)` | `fl(XY_an)` | `fl(SM_sc)` | `fl(SM_an)` | `|cos(M0, XY_an)|` | `rk` |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **SYM** | **`LFLFLFFF:z0` (`01`)** | **10.45** | **606** | **0.1812** | **0.0065** | **0.504** | **1.570** | **1.177** | **0.496** | **0.658** | **0.235** | **3** |
| SYM | `LFLFFLFF:z0` | 9.37 | 698 | 0.2617 | 0.0029 | 1.570 | 0.369 | 0.692 | 1.041 | 1.619 | 0.919 | 3 |
| SYM | `LFFFFF:z0` | 6.09 | 1192 | 0.1864 | 0.0036 | 0.441 | 0.505 | 0.577 | 0.519 | 0.566 | 0.994 | 2 |
| SYM | `LFLFFFF:z0` (swapped) | 8.26 | 782 | 0.2359 | 0.0091 | 0.271 | 0.406 | 0.598 | 0.260 | 0.309 | 0.962 | 3 |
| SYM | `LFLFFFF:z1` (swapped) | 8.26 | 782 | 0.2319 | 0.0025 | 0.272 | 0.442 | 0.703 | 0.263 | 0.308 | 0.937 | 3 |
| SYM | `LFLFFFF:z2` (kept) | 8.26 | 782 | 0.2023 | 0.0055 | 1.734 | 0.776 | 1.098 | 1.245 | 1.412 | 0.976 | 2 |
| SYM | `LLLFLFLF:z0` | 6.71 | 1026 | 0.0304 | 0.0013 | 0.556 | 0.735 | 0.405 | 0.866 | 0.684 | 0.992 | 2 |
| SYM | `LLFLLFLF:z0` | 7.52 | 908 | 0.2782 | 0.0015 | 1.317 | 0.977 | 0.665 | 1.159 | 0.876 | 0.944 | 2 |
| ASYM | `LLFLFFFF:z0` | 9.08 | 758 | 0.2593 | 0.0041 | 0.141 | 1.082 | 0.664 | 0.167 | 0.175 | 0.898 | 3 |
| ASYM | `LLFFFFLF:z0` (mirror) | 9.08 | 760 | 0.2659 | 0.0033 | 0.135 | 0.311 | 0.411 | 0.116 | 0.238 | 0.797 | 4 |
| ASYM | `LLFFLFFF:z0` | 7.96 | 870 | 0.2102 | 0.0015 | 0.644 | 0.467 | 1.557 | 0.480 | 0.703 | 0.839 | 3 |
| ASYM | `LLFFFLFF:z0` (mirror) | 7.96 | 856 | 0.2109 | 0.0090 | 0.649 | 0.442 | 1.480 | 0.502 | 0.737 | 0.843 | 3 |

- **Mirror-Pair Invariance Check:**
  - `LFLFFFF:z0` vs `LFLFFFF:z1`: **`M0 = 0.271 / 0.272 (0.5%)`**, **`SM_an = 0.309 / 0.308 (0.4%)`**, `XY_sc = 0.406 / 0.442 (8.5%)`, `XY_an = 0.598 / 0.703 (16.2%)`.
  - `LLFFLFFF:z0` vs `LLFFFLFF:z0`: **`M0 = 0.644 / 0.649 (0.7%)`**, **`XY_sc = 0.467 / 0.442 (5.5%)`**, **`XY_an = 1.557 / 1.480 (5.1%)`**, **`SM_an = 0.703 / 0.737 (4.6%)`** — confirming on both mirrors that non-local 1-loop `XY_an` (`~1.52`) is **`2.35x` larger** than local `M0` (`~0.65`)!
  - `LLFLFFFF:z0` vs `LLFFFFLF:z0`: **`M0 = 0.141 / 0.135 (4.5%)`**; the larger `OutR = 2.18` corner shows finite `r_max = 4.2` group-ball truncation sensitivity on `XY_sc`/`XY_an` (noted explicitly for numerical honesty).
- **Bottom Line on Item (1):** Across all 12 histories, `fl(M0)` spans **`0.135 .. 1.734`** (a `13x` spread across histories, with `LFLFLFFF` `01` sitting at **`0.504`** — NOT `2–3`!), while on a **single** history (`LFLFLFFF` `01` or `LLFFLFFF`) switching from local bulk `M0` to 1-loop geodesic wrapping (`XY_an`, `XY_sc`), point Yukawas (`Mpt`), or `Op 7c`, or varying $\rho$ or $\varepsilon$, moves `T / L` across **`0 .. 0.504 .. 1.18 .. 1.57 .. 5.54 .. inf`**. **Kills 1 and 3 are both triggered.**

---

## 2. Item (2): The Force's Own Field on the Label (`Op 4`: $F_{ab} J_{TM}$) and on the Own Spin (`Op 5`: $F_{ab} J_{S'}$)

Computed directly from explicit $6 \times 6$ projectors, 24 explicit $5 \times 5$ `SU(5)` generators (zero hand-coded Casimirs), and explicit $8 \times 8$ `Cl(1,6)` gamma matrices (`m201_op4_op5_exact_audit.py`, `m201_op4_op5_run.txt`):

### 2A. Do `Op 4` and `Op 5` Make the Same Table as the Rest, or Another?
**ANOTHER — genuinely orthogonal in $\mathrm{End}(\mathbf{4}_{3/2})$ AND carrying exact opposite signs between `Op 4` and `Op 5`:**
1. **Exact `Op 4 + Op 5` Cancellation Theorem:** `(Op 4 + Op 5) = B . J_diag` commutes identically with `P-979`:
   $$\|P_{1/2} (\text{Op}_4 + \text{Op}_5) Y_0 P_{1/2}\| = 6.33 \times 10^{-17}, \qquad \|P_{3/2} (\text{Op}_4 + \text{Op}_5) Y_0 P_{3/2}\| = 1.96 \times 10^{-16}.$$
   Hence **`Op 4` ($F_{ab} J_{TM}$) and `Op 5` ($F_{ab} J_{S'}$) produce the exact same `P-979`-breaking Yukawa table with exact opposite signs** — only their difference $(c_4 - c_5)$ breaks `P-979`!
2. **Exact Orthogonality in $\mathrm{End}(\mathbf{4}_{3/2})$ (`cos = 0.0000`):**
   - While `7a` ($\varepsilon_{abc} H^c$) and `7b` ($H \cdot J_{\text{diag}}$) produce the **same** `(3/2, 3/2)` block (`|cos(7a, 7b)| = 1.0000`), BOTH `{Op 4, Y_0}` and `[Op 4, Y_0]` are **strictly orthogonal (`|cos| = 0.0000`)** to BOTH `7a/7b` AND `{Op 6, Y_0}` (`singular values = [1.4142, 1.0058, 1.0000, 0.9941, 0.0000]`, exact rank `4` of `5`)!
   - Furthermore, BOTH `{Op 4, Y_0}` (`(1/2,1/2)=0.512, (3/2,3/2)=0.809`) and `[Op 4, Y_0]` (`0.907, 1.102`) populate **both** `(1/2, 1/2)` and `(3/2, 3/2)` (whereas symmetric 2-derivative `{Op 6, Y_0}` has `(1/2,1/2) = 0.000`!).
3. **Exact `SU(5)` 1-Loop $u/d/e$ Weights for `Op 4` / `Op 5` (from 24 explicit $5 \times 5$ generators, verified to `< 1e-12`):**
   - Leg Casimirs: $C_2(\mathbf{10}) = 18/5 = 3.60$ (`Q: 2.10 SM + 1.50 XY`; `u^c: 1.60 SM + 2.00 XY`; `e^c: 0.60 SM + 3.00 XY`), $C_2(\overline{\mathbf{5}}) = 12/5 = 2.40$ (`d^c: 1.40 SM + 1.00 XY`; `L: 0.90 SM + 1.50 XY`).
   - 1-loop vertex exchange $\langle V \mid \sum_A T^A_L \otimes T^A_R \mid V \rangle$:
     - $u$: `SM = -1.4000`, **`heavy XY = -1.0000`**, `total SU(5) = -2.4000`,
     - $d$: `SM = -1.3000`, **`heavy XY = -0.5000`**, `total SU(5) = -1.8000`,
     - $e$: `SM = -0.3000`, **`heavy XY = -1.5000`**, `total SU(5) = -1.8000`.
   - Resulting exact $u/d$ breaking ratios $\rho = k_u / k_d$ (assuming comparable tree $y_u, y_d$; or multiplied by $y_u/y_d$ if unnormalized):
     - Heavy $(X, Y)$ vertex exchange or right-leg $(X, Y)$ self-energy: **`\rho = 2.000`** (`|\rho - 1| = 1.000`),
     - Right-leg full `SU(5)` self-energy ($u^c$ vs $d^c$): **`\rho = 3/2 = 1.500`** (`|\rho - 1| = 0.500`),
     - Full `SU(5)` vertex exchange: **`\rho = 4/3 = 1.333`** (`|\rho - 1| = 0.333`),
     - Light SM vertex exchange only: **`\rho = 14/13 = 1.077`** (`|\rho - 1| = 0.077`).

### 2B. How Large Are `Op 4` and `Op 5`, Beside the Little Count (`X q^2`)?
Verified numerically in explicit $8 \times 8$ `Cl(1,6)` gamma matrices (`P_T = \gamma_5 \otimes I_2`):
1. **Bare $\bar{\Psi}_a (g_7 F^{ab}) \Psi_b$:** $T$-parity = **`-1`** (same as bulk mass $m \bar{\Psi}\Psi$) $\implies$ **FORBIDDEN by folding $T$.**
2. **Internal-$\Gamma^c$ Pauli-label dipole $\frac{c_4}{M_*} \bar{\Psi}_a \Gamma^c_S (g_7 F_{cd} \varepsilon^{dab}) \Psi_b$ (and $S'$ twin $c_5$):**
   - $T$-parity = `(-1)[\bar{\Psi}\Gamma^c\Psi] * (+1)[F_{cd}] * (-1)[\varepsilon^{dab}] = +1` $\implies$ **ALLOWED by folding $T$, 4D Lorentz, 3D $\mathrm{SO}(3)_{\text{diag}}$, and 7D `SU(5)`!**
   - Mass dimension in 7D: $[\bar{\Psi}] + [g_7 F] + [\Psi] = 3 + 2 + 3 = \mathbf{8} = 7 + 1 \implies$ suppressed by **only one power** $1/M_*$ ($q^1$)!
   - Going round once at 1-loop (1 minimal $g_7$ + 1 dipole $(c_{4,5}/M_*)g_7$ + 1 tree $Y_0$):
     $$\frac{\delta Y_{4,5}^{\text{round}}}{Y_0} \;\sim\; \frac{(c_4 - c_5) g_7^2}{M_*} \cdot \frac{1}{16\pi^2 L^4} \;=\; (c_4 - c_5) \, \frac{g_7^2 / L^3}{16\pi^2} \cdot \frac{1}{M_* L} \;=\; \mathbf{(c_4 - c_5) \, X \, q^1},$$
     which is **ONE FULL POWER OF $1/q$ LARGER THAN THE LITTLE COUNT $X q^2$!**
3. **WITH 7D Lorentz isotropy imposed (`B2126` line 140 — forbidding direct contraction of 7D $F_{MN}$ with the internal 3D label at dimension 8):**
   - The dimension-8 internal dipole is **banned**; the first allowed operator enters at dimension `9` ($1/M_*^2 = q^2$), giving **$O((c_4 - c_5) X q^2)$ — the SAME size as the little count!**
   - **Sharp conclusion for `B2132`:** Without `B2126` line 140's 7D Lorentz isotropy (which is NOT on `docs/THE_ARGUMENT.md` as written), `Op 4` and `Op 5` beat the little count `X q^2` by `1/q` (**Kill 2 triggered**). With 7D Lorentz isotropy imposed, they sit at the same `O(X q^2)` order as the little count and add a **genuinely new, orthogonal** `(3/2, 3/2)` + `(1/2, 1/2)` breaking table!

---

## 3. Files & Reproducibility

All code and outputs live strictly under `relays/m201_hostile_p979_waves/` (`ZERO_NON_RELAY_DIFFS`, strictly `0 of 19`):
- Pre-registration (committed cold at `f060761f2` before fetching `b29b95ac2`): [`EXPECT_M201.md`](./EXPECT_M201.md)
- Step 1 (pure SnapPy exact Dirichlet export for `LFLFLFFF` `01` + 9 comparison histories): [`m201_export_lflflfff.py`](./m201_export_lflflfff.py) -> [`m201_step1_export_run.txt`](./m201_step1_export_run.txt)
- Step 2 (actual 3D curved-history waves, convergence `ell <= 8` vs `ell <= 9`, `Mpt` & strength scan, and exact mirror-verified global 1-loop geodesic floor audit across all 12 histories/signs): [`m201_lflflfff_3d_waves.py`](./m201_lflflfff_3d_waves.py) -> [`m201_step2_lflflfff_run.txt`](./m201_step2_lflflfff_run.txt); [`m201_exact_global_floors.py`](./m201_exact_global_floors.py) -> [`m201_step2c_global_run.txt`](./m201_step2c_global_run.txt)
- Step 3 (exact `6x6` `Op 4`/`Op 5` algebra, 24-generator `SU(5)` Casimirs & 1-loop vertex weights, `8x8` `Cl(1,6)` $T$-parity & 7D power counting): [`m201_op4_op5_exact_audit.py`](./m201_op4_op5_exact_audit.py) -> [`m201_op4_op5_run.txt`](./m201_op4_op5_run.txt)

---

**0 of 19.**
