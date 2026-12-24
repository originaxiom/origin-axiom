# AGY-L6 — Blind Common-Point `2O x U(1)` Dirac Zero-Mode & Meridian-Turn Census on Odd-Swap Double Covers (Card M54 / P-893)

- **Date:** 2026-12-24
- **Lane / Branch:** `agy` (`agy/cusp-action-2026-11-20`)
- **Card / Register Row:** `M54` (`P-893`), blind frontier pure listening (**0 of 19**, no measured values, no claim card).
- **Blindness & Custody Record:** `B2053`–`B2059` (including `main`'s sealed `M54` answer `SHA-256 ea45a92547ab0536cde554fa2db94f525698b8de26a07d73620972a6d78bfa17`) remained **unread** throughout the design, execution, countercheck, and drafting of this report. The blind protocol [`EXPECTATIONS_AGY_L6.md`](agy_2026-12-24_l6/EXPECTATIONS_AGY_L6.md) (`SHA-256 c650c5afc64b5d12`) was committed **alone** and pushed at commit `8821ab5f9` before any `M54` solver code was written or executed, and remains unmodified.
- **Verification Methods (`§ 12`):** `expectations committed first` (`8821ab5f9`); `recomputed independently` (disjoint cold-room countercheck `l6_countercheck.py` with zero shared imports, disjoint heights $Y = 0.58, 0.63$, disjoint horosphere origin shift & grid offsets, direct `scipy.linalg.svd`, finer Bessel quadrature, and Mezzadri Haar `U(2)` unitary basis-scrambling); `reproduced` (calibration controls `CTRL-1`–`CTRL-4` on `m004` and `(L R)^3 -> L R`); `tested against planted errors, with the count` (`3` of `3` planted faults caught in standalone pure-stdlib `l6_control.py`).

---

## 1. Direct Answers to Card M54 (All Four Double Covers up to Size 3)

Every closed word $H$ in the moves $L, R$ and orientation-reversing swap $P$ ($P L P = R$, $P^2 = \mathrm{id}$) with an odd number of swaps defines a non-orientable cusped hyperbolic 3-manifold $M_H$ whose oriented double cover is the once-punctured torus bundle $M_{H^2}$ with fundamental group $\pi_1(M_{H^2}) = \langle A, B, t \mid t A t^{-1} = \phi_{H^2}(A),\; t B t^{-1} = \phi_{H^2}(B) \rangle$ and cusp torus $\langle t, \lambda \rangle$ ($\lambda = [A, B]$).

At the common fixed point $\rho_0(A) = \mathbf{i}$, $\rho_0(B) = \mathbf{j}$ in $Q_8 \subset \mathrm{SU}(2)$ ($\rho_0(\lambda) = -I_2$), the image generates $Q_8$, whose centralizer in $\mathrm{SU}(2)$ is $\{\pm I_2\}$ and whose normalizer in $\mathrm{SU}(2)$ is the binary octahedral group $2O$. Consequently, any $\mathrm{SU}(2)$ extension over the meridian $t$ inducing the monodromy conjugation on $(\mathbf{i}, \mathbf{j})$ automatically lies in $2O$ and is **unique up to overall sign $\pm 1$** (hence unique up to overall sign $\pm 1$ and $\mathrm{SU}(2)$ conjugation across the full common-point class). Turning the meridian round the whole circle by a free $\mathrm{U}(1)$ phase $e^{i\theta} = e^{2\pi i \alpha}$ ($\alpha \in [0, 1)$) therefore sweeps the unique common-point $2O \times \mathrm{U}(1)$ bundle circle:

$$\widetilde{\rho}_\alpha(g) = s(g)\, e^{2\pi i \alpha \deg_t(g)} \rho_0(g), \qquad s_\lambda \rho_\alpha(\lambda) = (-1)(-I_2) = +I_2.$$

### Summary Answer to Both Questions of M54

| Half Word $H$ (Size) | Double Cover $H^2$ (SnapPy) | Volume | Canonical $\rho_0(t)$ (`tr`, evals) | Exact Cusp Walls $\alpha_{\text{wall}}$ | Q1: Turns Holding $L^2$ Zero Modes & Count $m$ | Q2: Pinned Arc (Length) & Where They Leave | Isolated Extra Crossings? |
|---|---|---:|---|---|---|---|---|
| `L P` (Size 1, control) | `L R` (`b++LR` / `m004`) | `2.029883212819` | `tr = +1`, $\{e^{\pm i\pi/3}\}$ | $\{1/6,\; 5/6\}$ (two single walls) | **`m = 1`** on $(-1/6, 1/6)$; **`m = 0`** on $(1/6, 5/6)$ | Stays at `0` on `(-1/6, 1/6)` (len `1/3`); leaves at walls **`1/6`** and **`5/6`** | **None (`0`)** |
| **`L L P` (Size 2, primary)** | **`L L R R` (`b++LLRR` / `m136`)** | **`3.663862376709`** (`4 G`) | **`+k` in $Q_8$ (`tr = 0`, $\{\pm i\}$)** | **`{1/4, 3/4}` (two single walls)** | **`m = 1` on `(-1/4, 1/4)`; `m = 0` on `(1/4, 3/4)`** | **Stays at `0` on `(-1/4, 1/4)` (len `1/2`); leaves at walls `1/4` and `3/4`** | **None (`0`)** |
| `L L L P` (Size 3a) | `L^3 R^3` (`b++LLLRRR`) | `4.813819186104` | `tr = +1`, $\{e^{\pm i\pi/3}\}$ | $\{1/6,\; 5/6\}$ (two single walls) | **`m = 1`** on $(-1/6, 1/6)$; **`m = 0`** on $(1/6, 5/6)$ | Stays at `0` on `(-1/6, 1/6)` (len `1/3`); leaves at walls **`1/6`** and **`5/6`** | **None (`0`)** |
| `L P L P L P` (Size 3b) | `(L R)^3` (`b++LRLRLR`) | `6.089649638458` | `+I_2` (`tr = +2`, $\{+1, +1\}$) | $\{0\}$ (one double wall) | **`m = 1`** across the entire open circle $(0, 1)$ | Stays at `0` on `(0, 1)` (len `1`); leaves at double wall **`0`** | **None (`0`)** |

**Four Headline Pure-Mathematical Findings:**
1. **No unprotected or isolated crossings anywhere on the circle:** Across all four double covers (`72` uniform angles $\alpha_k = k/72$ plus `6` near-wall probes $\alpha_{\text{wall}} \pm \{0.005, 0.015, 0.030\}$ per wall), every $L^2$ zero mode is a **single pinned mode ($m = 1$)** with a clean interior spectral gap `sv_{m+1} >= 0.667` everywhere ($\operatorname{dist}(\alpha, \alpha_{\text{wall}}) \ge 0.02$). Zero isolated crossings ($m \ge 2$ or isolated dips) exist on any of the four manifolds.
2. **Exact convention-independent arc law on `L L P -> L L R R` (`m136`) across all 8 spin structures:** Although the two open half-circles $(-1/4, 1/4)$ and $(1/4, 3/4)$ on `m136` have equal length `1/2`, they are **genuinely inequivalent at fixed spin structure** because the two representations `(a, b, c) -> (i, +k, j)` and `(i, -k, j)` are **not** conjugate in $\mathrm{SU}(2)$: they are separated by the exact trace invariant
   $$\operatorname{tr}\!\left(\widetilde{\rho}_0(A)\,\widetilde{\rho}_0(B)\,\widetilde{\rho}_0(t)\right) = s_a s_c s_t \operatorname{tr}(\mathbf{i}\mathbf{j}\mathbf{k}) = -2\, s_a s_c s_t.$$
   For our canonical mirror-invariant spin lift `(+1, +1, +1)` (with $\operatorname{tr}(\mathrm{SL}_2(a)) = \overline{\operatorname{tr}(\mathrm{SL}_2(c))} = -(1.553774 + 0.643594 i)$) and its $\mathbf{k}$-conjugate mirror-invariant twin `(-1, +1, -1)` (with $\operatorname{tr}(\mathrm{SL}_2(a)) = \overline{\operatorname{tr}(\mathrm{SL}_2(c))} = +(1.553774 + 0.643594 i)$) — both fixed by the orientation-reversing deck involution $\tau$ of `L L P` and sharing $\operatorname{tr}(\mathrm{SL}_2(a)\,\mathrm{SL}_2(c)) = \sqrt{2}(1 - i)$ — $s_a s_c s_t = +1$ and **`m = 1` sits on `(-1/4, 1/4)` centered at $\widetilde{\rho}_0(t) = +k = u_L^2 u_R^2$**, while `(1/4, 3/4)` centered at `-k = (u_L^2 u_P)^2` holds `m = 0`. Flipping the spin lift to a non-mirror-invariant lift `(+1, +1, -1)` or `(-1, +1, +1)` (or flipping $s_t \to -s_t$) negates $s_a s_c s_t$ and shifts the spectrum identically by $\alpha \mapsto \alpha + 1/2$ (verified numerically to `9.99e-16` in `CTRL-3` and `7.77e-16` in the independent countercheck).
3. **Exact universal center point across all four double covers:** Measuring the meridian phase relative to the canonical $2O$ product $u_{H^2}$ along the double-cover word (`u_L u_R` on `L R`, `u_L^2 u_R^2 = +k` on `L L R R`, `u_L^3 u_R^3` on `L^3 R^3`, and `(u_L u_R)^3 = -I_2` on `(L R)^3` — which sits at $\alpha = 1/2$ in our `rho_0(t) = +I_2` coordinates), **`u_{H^2}` lies at the exact midpoint of the pinned `m = 1` arc on all four double covers!**
4. **How the pinned mode leaves zero at the cusp walls (logarithmic cusp-channel delocalization & half-integer interlacing):** At every cusp wall $\alpha_{\text{wall}}$, one eigenvalue of $\widetilde{\rho}_\alpha(t)$ crosses $+1$, driving the lowest cusp Fourier wavevector $k_0 = 2\pi |\alpha - \alpha_{\text{wall}}| / L_t \to 0$ and dropping the continuous-spectrum edge to $\lambda = 0$. Inside the pinned arc, the `m = 1` mode stays pinned at $\lambda = 0$ down to `dist = 0.005` (`sv_1 <= 5.2e-5`) while delocalizing exponentially into the cusp as $e^{-k_0 t}$; at $\alpha = \alpha_{\text{wall}}$ it becomes non-$L^2$ (`n_cusp_periodic = 1` on `L R`, `L L R R`, `L^3 R^3`; `n_cusp_periodic = 2` on `(L R)^3`). Across a **single** wall, the cusp scattering reflection phase shifts by $\pi$: on the empty side ($\alpha = \alpha_{\text{wall}} + \delta$), the discrete spectrum lifts cleanly out of zero as a $\pm \lambda$ pair governed by logarithmic cusp quantization (producer Bessel scans: on `m136` at $\alpha = 0.275$, $\lambda = \pm 0.71731$; on `L^3 R^3` at $\alpha = 0.191667$, $\lambda = \pm 0.60430$; on `(L R)^3` at $\alpha = 0.025$, $\lambda = \pm 0.62519$ alongside the pinned $\lambda = 0$ mode, independently confirmed at $\lambda = +0.62519$ on both `(L R)^3` at $\alpha = 0.025$ and its 3-fold cover preimage `L R` at $\alpha = 0.175$ by `l6_countercheck.py`, `sv_1 = 3.731e-4` vs `3.732e-4`). At the **double** wall $\alpha = 0$ of `(L R)^3`, the two single-wall parity jumps cancel mod 2, so `m = 1` leaves into the continuous spectrum at $\alpha = 0$ and immediately re-emerges as `m = 1` on the opposite side.

---

## 2. Explicit Reconciliation Against Pre-Committed Blind Expectations (`8821ab5f9`)

Because `EXPECTATIONS_AGY_L6.md` was committed and pushed before any solver run and is left unmodified, we explicitly record two pre-run expectation discrepancies surfaced by the calibration controls before interpreting any targets:

1. **Control `L R` (`m004`) attribution (`CTRL-1` & `CTRL-2`):** `EXPECTATIONS_AGY_L6.md` § 2.2 had misattributed `B2035`'s unprotected pair ($m = 2$, `B2037` flow $\pm 1.3873960$) to the common-point `2T` bundle at $\alpha = 0$ and had listed `B2040`'s pinned $m = 1$ mode on the long arc $(1/6, 5/6)$. Running `b++LR` alongside our `AGY-L5` `m004` solver confirmed to 5 significant digits that:
   - `B2035` / `B2037` ($m = 2$, flow $\pm 1.3873960$) lives on the **rank-1 trivial bundle `1 x 1`** (`s_t = +1, s_\lambda = -1`), which our `b++LR` solver reproduces directly as **`CTRL-1`**: `sv_1 = sv_2 = 3.24e-6`, `sv_3 = 0.9410` at $\alpha = 0$ (`cut = 14`), and Bessel flow slopes `[-1.387387, +1.387387]` vs exact $\pm 1.387396$ (max error **`9.41e-6`**).
   - On the **common-point `2T` bundle**, `B2040` (`tr(tilde rho_0(t)) = +1`, `evals = e^{+-i pi/3}`) holds **`m = 1` pinned on the short arc `(-1/6, 1/6)`** (len `1/3`, `sv_1 = 2.51e-6`, `sv_2 = 0.7858` at $\alpha = 0$) and **`m = 0` on the long arc `(1/6, 5/6)`** (len `2/3`, `sv_1 = 0.8757` at $\alpha = 1/2$), verified as **`CTRL-2`**.
2. **Consequence for `(L R)^3` (`b++LRLRLR`, Size 3b):** With `L R`'s pinned `m = 1` arc having exact length `1/3` (`(-1/6, 1/6)`), the exact 3-fold cover preimage map $\alpha_j = (\beta + 1/2 + j)/3 \pmod 1$ ($j = 0, 1, 2$) places **exactly one** of the three `1/3`-spaced preimages strictly inside `(-1/6, 1/6)` and the other two inside `(1/6, 5/6)` for **every** $\beta \in (0, 1)$. Consequently, `(L R)^3` holds **`m = 1` pinned on all of `(0, 1)`** (not `m = 2` with `m = 4` at $\beta = 1/2$), and every tested turn matches the 3-fold cover sum `0 + 0 + 1 = 1` (`CTRL-4`).
3. **Target predictions (`L L R R` and `L^3 R^3`):** Both matched the pre-committed parity-jump expectation cleanly (`m = 1` pinned on one open arc and `m = 0` on the complementary open arc, leaving at the exact cusp walls `{1/4, 3/4}` and `{1/6, 5/6}` respectively, with zero isolated crossings).

---

## 3. Complete Quantitative Tables

### 3.1 Calibration Controls (`CTRL-1` – `CTRL-4`)

| Control | Quantity Checked | Producer Result (`l6_m54_dirac_results.json`) | Independent Countercheck (`l6_countercheck.py`) |
|---|---|---|---|
| `CTRL-1` (`m004` `1x1` `B2035`/`B2037`) | $m$ at $\alpha = 0$ & Bessel flow $\mathrm{d}\lambda/\mathrm{d}\theta$ | `sv = [3.24e-6, 3.24e-6, 0.9410]`; slopes `[-1.387387, +1.387387]` (err `9.41e-6`) | Direct SVD at $Y = 0.58$, `cut = 12`: `sv0 = [1.49e-5, 1.49e-5, 0.9442]`; flow `sv = 1.49e-5` |
| `CTRL-2` (`m004` `2T` `B2040`) | Short arc `(-1/6, 1/6)` vs long arc `(1/6, 5/6)` | `m = 1` (`sv_1 = 2.51e-6`, `sv_2 = 0.7858`) vs `m = 0` (`sv_1 = 0.8757`) | Confirmed at $Y = 0.58, 0.63$: `m = 1` (`sv_1 <= 4.4e-5`) vs `m = 0` (`sv_1 >= 0.7327`) |
| `CTRL-3` ($Q_8$ spin-structure gauge) | `m136` `(-1,+1,-1)` same, `(+1,+1,-1)` shifted `+1/2`; `(L R)^3` `(-1,+1,+1)` | `diff = 7.77e-16`, `9.99e-16`, `1.55e-15` | `diff = 1.11e-16` (`m136` same), `7.77e-16` (`m136` shift) |
| `CTRL-4` (3-fold cover `(L R)^3 -> L R`) | $\beta \in \{0.125, 0.25, 0.50\}$ zero modes; countercheck $\lambda = 0.62519$ at $\beta = 0.025$ vs $\alpha = 0.175$ | `m_LRLRLR = 1 == 0 + 0 + 1` at all 3 turns (`lam_tracks` finds $\lambda = \pm 0.62519$ on `(L R)^3` at `0.025`) | Direct SVD at $\lambda = +0.62519$: `LR(0.175) sv_1 = 3.732e-4`, `LRLRLR(0.025) sv_1 = 3.731e-4` |

### 3.2 Stage-3 Dual-Height Convergence, Out-of-Sample Automorphy, and Exact 3D Dirac PDE Residuals

All Stage-3 checks evaluate the producer solver at `cut = 10, 12, 14` on $Y_1 = 0.60$, independent height $Y_2 = 0.65$ (`cut = 14`), disjoint out-of-sample Ford points ($Y_{\text{oos}} = 0.62$, `ox = 0.71, oy = 0.67`), and analytic 3D hyperbolic Dirac PDE residual $D\psi = t(\sigma_x \partial_x + \sigma_y \partial_y + \sigma_z \partial_t)\psi - \sigma_z \psi$:

| Manifold | Arc / Point ($\alpha$) | $m$ | `sv_1` (`cut=10`, $Y_1$) | `sv_1` (`cut=14`, $Y_1$) | `sv_1` (`cut=14`, $Y_2$) | `sv_2` (`cut=14`, $Y_1$) | OOS Automorphy | 3D Dirac PDE |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `L R` (`m004`) | `arc_1` mid (`0.0000`) | **1** | `1.24e-4` | `2.51e-6` | `3.03e-6` | `0.7858` | `1.56e-6` | `3.96e-16` |
| `L R` (`m004`) | `arc_1` q1/q3 (`0.9167`, `0.0833`) | **1** | `7.56e-5` | `1.94e-6` | `3.45e-6` | `0.7922` | `1.20e-6` | `<= 4.25e-16` |
| `L R` (`m004`) | `arc_0` mid (`0.5000`) | **0** | `0.8803` | `0.8757` | `0.8588` | `0.8762` | — | — |
| **`L L R R` (`m136`)** | **`arc_1` mid (`0.0000`)** | **1** | **`1.50e-4`** | **`5.15e-6`** | **`3.79e-6`** | **`0.7685`** | **`3.14e-6`** | **`3.59e-16`** |
| **`L L R R` (`m136`)** | **`arc_1` q1/q3 (`0.8750`, `0.1250`)** | **1** | **`1.99e-4`** | **`5.26e-6`** | **`3.76e-6`** | **`0.7701`** | **`3.25e-6`** | **`<= 4.39e-16`** |
| **`L L R R` (`m136`)** | **`arc_0` mid (`0.5000`)** | **0** | **`0.7815`** | **`0.7763`** | **`0.7750`** | **`0.7768`** | — | — |
| `L^3 R^3` | `arc_1` mid (`0.0000`) | **1** | `1.63e-4` | `3.97e-6` | `2.95e-6` | `0.7435` | `2.58e-6` | `5.08e-16` |
| `L^3 R^3` | `arc_1` q1/q3 (`0.9167`, `0.0833`) | **1** | `1.97e-4` | `4.29e-6` | `3.36e-6` | `0.7422` | `2.77e-6` | `<= 5.25e-16` |
| `L^3 R^3` | `arc_0` mid (`0.5000`) | **0** | `0.7150` | `0.7090` | `0.7236` | `0.7113` | — | — |
| `(L R)^3` | `arc_0` mid (`0.5000`) | **1** | `1.24e-4` | `2.49e-6` | `3.02e-6` | `0.7841` | `1.57e-6` | `3.39e-16` |
| `(L R)^3` | `arc_0` q1/q3 (`0.2500`, `0.7500`) | **1** | `7.56e-5` | `1.94e-6` | `3.45e-6` | `0.7904` | `1.20e-6` | `<= 4.02e-16` |

### 3.3 Independent Cold-Room Countercheck & Mezzadri Haar `U(2)` Basis-Scrambling (`l6_countercheck.py`)

With zero shared imports from the producer, an independent cusp origin shift ($z_0 = 0.13 + 0.29 i$), disjoint collocation heights ($Y = 0.58$ and $Y = 0.63$), disjoint odd horosphere grids & offsets (`ox = 0.61, oy = 0.73` and `ox = 0.47, oy = 0.83`), direct `scipy.linalg.svd(X)`, and finer Bessel quadrature ($h = 0.04$ on $[0, 10]$):

- **19 of 19** cross-manifold turn points across all four double covers (`LR`, `LLRR`, `LLLRRR`, `LRLRLR`, including near-wall probes `w +- 0.01`) reproduced the exact zero-mode multiplicity `m` with **`0` discrepancies**.
- **Mezzadri Haar `U(2)` unitary basis-scrambling invariance** ($\rho_0(g) \mapsto U \rho_0(g) U^\dagger$, seed `20261224`):
  - `L R` ($\alpha = 0.05$): `max |sv_orig - sv_scr| = 9.99e-16`
  - `L L R R` / `m136` ($\alpha = 0.10$): `max |sv_orig - sv_scr| = 4.44e-16`
  - `L^3 R^3` ($\alpha = 0.05$): `max |sv_orig - sv_scr| = 1.11e-15`
  - `(L R)^3` ($\alpha = 0.30$): `max |sv_orig - sv_scr| = 1.22e-15`
- **Planted-error control (`l6_control.py`):** Standalone pure-stdlib integer-quaternion script (`0` third-party imports, `0` stderr under `-B` and `-I -B`, exit `1`) caught **`3` of `3`** planted faults (invalid `LLRR` $2O$ relator assignment, wrong cusp-wall cyclotomic denominator `6` vs `4`, and wrong 3-fold cover multiplicity `2` vs `1`).

---

## 4. Delivered Files (`relays/agy_2026-12-24_l6/`)

- Pre-committed blind protocol (committed alone at `8821ab5f9`, untouched): [`EXPECTATIONS_AGY_L6.md`](agy_2026-12-24_l6/EXPECTATIONS_AGY_L6.md)
- Producer & complete numerical output: [`l6_m54_common_point_dirac_producer.py`](agy_2026-12-24_l6/l6_m54_common_point_dirac_producer.py), [`l6_m54_dirac_results.json`](agy_2026-12-24_l6/l6_m54_dirac_results.json)
- Disjoint cold-room countercheck & output: [`l6_countercheck.py`](agy_2026-12-24_l6/l6_countercheck.py), [`l6_countercheck_results.json`](agy_2026-12-24_l6/l6_countercheck_results.json)
- Standalone pure-stdlib 3-fault negative control: [`l6_control.py`](agy_2026-12-24_l6/l6_control.py)
- Validated `M45` `plate-data/1` chart data (`seat_data_problems == []`): [`make_l6_plate_data.py`](agy_2026-12-24_l6/make_l6_plate_data.py), [`l6_m54_zero_modes_by_turn.plate_data.json`](agy_2026-12-24_l6/l6_m54_zero_modes_by_turn.plate_data.json)
