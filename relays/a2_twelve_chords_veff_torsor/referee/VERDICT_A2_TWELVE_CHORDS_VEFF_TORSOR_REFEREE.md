# Cold-Room Zero-Trust Referee Verdict — Phase 3 (`Card A2-TWELVE-CHORDS-VEFF-TORSOR`)

- **VERDICT:** `FAIL`
- **`discrepancies_count`:** `5`
- **Audited Producer Commit:** `f6cb47fa9` (script commit `89d6d8a67`, branch `agy-002/verify`)
- **Blindness & Hygiene:** Strictly Blind (`0 of 19`), pure stdlib + `mpmath`, `ast_floats = 0`, `json_floats = 0`, **Zero Shared Code** (`Guardrail 6`).
- **Referee Script:** `relays/a2_twelve_chords_veff_torsor/referee/referee_a2_twelve_chords_veff_torsor.py`
  - SHA-256 (`SCRIPT_SHA256.txt`): `7efc56ad765850bf86fe00e748c3b6caa4db2bfa0e2dc82feba7584108b8a973`
- **Referee Sealed Outputs (`OUTPUT_SHA256.txt`):**
  - `referee_a2_twelve_chords_veff_torsor_out.json`: `1278d9f9fc33eea218edb5029d2e30d208063a8329b3317faa3d3d83272214a9`
  - `referee_a2_twelve_chords_veff_torsor_stdout.txt`: `ab6cbde98f93b515709a3c438f4fa1f159f0d90b577f5091eeeeed572cacb0af`

---

## Executive Summary

An independent, zero-shared-code Cold-Room Referee implementation was built from scratch using distinct numerical and algebraic algorithms:
1. **Additive-order enumeration** of all `576` primitive order-30 points / `288` sign pairs / `16` `|a|`-fibers / `16` `T`-orbits, plus explicit element-order computation of $\mathrm{Gal}(\mathbb{Q}(\zeta_{30})^+ / \mathbb{Q}) = (\mathbb{Z}/30\mathbb{Z})^\times / \{\pm 1\}$.
2. **`mp.qp` + `mp.jtheta` modular engine** for $\eta(\tau)$, $E_2(\tau) = -\vartheta_1'''(0, q_h) / \vartheta_1'(0, q_h)$, $E_4$, $E_6$, and $V_{\mathrm{FILQ}, n}(\tau)$.
3. **Weierstrass–Taylor ODE continuation** ($\wp'' = 6\wp^2 - g_2/2$, $\wp$ and $\wp'$ from `mp.jtheta`, independent basepoint $z_0 = 4/9 + \tau/2$, geometric dyadic puncture approach) for Fuchsian $L_2(\tau)$, cross-certified at $\tau = i$ against a second completely independent **Gragg–Bulirsch–Stoer (GBS)** modified-midpoint + Neville-extrapolation ODE solver (`rel_diff = 1.17e-18`).
4. **Independent Frame C engine** built from Pauli-matrix quaternions ($\sigma_1, \sigma_2, \sigma_3$), linear-solve dual basis, branch-cut-free `mp.jtheta(3, ...)` theta characteristics, non-recurrent direct `mp.exp` Fourier sums, and **non-squaring `mp.svd_c(..., compute_uv=False)`** everywhere, plus **10-trial Mezzadri Householder QR Haar $U(3)^5$** scrambling.

### Separation of Verdict: Confirmed Core Physics vs. 5 Genuine Producer Defects

**Core qualitative and structural physics is 100% CONFIRMED:**
- **Manifest, Hygiene & Control Gate (`PASS`):** All 4 SHA-256 hashes in `SCRIPT_SHA256.txt` and `OUTPUT_SHA256.txt` match disk; `ast_floats = 0` on all scripts; `json_floats = 0` on producer and referee JSON; `a2_twelve_chords_veff_torsor_control.py` exits `1` with `0` stderr bytes (`240/240` $b$-fiber $T$-violations).
- **Module `V1` arithmetic, `1/60`-grid & $T$/$S$ symmetry (`PASS` except group-name label `D5`):** Exact `576` points, `288` pairs, `12` 5-part fibers `[30,30,30,30,20,20,15,15,15,15,10,10]` + `4` non-5-part fibers `[4,24,12,8]`, `16` $T$-orbits matching producer counts, `4` cyclotomic orbits `{1,7,11,13}`, `{2,4,8,14}`, `{3,9}`, `{6,12}`, `0/28` mismatches on the `1/60`-grid at $y = 28 \to 36$ (`dps = 96`, `max_res = 0.0014368162`), direct $L_2$ $T$-invariance (`8.05e-32`) and $S$-covariance (`6.25e-29`) without fundamental-domain reduction, single-chord $T$-invariance (`1.28e-31`), single-chord $S$-breaking (`0.71177535`), and all-288 $S$-invariance (`8.72e-29`).
- **Module `V2` Frame C structure, tiering, inversion & Haar invariance (`PASS` at matched $L_2$; fails `< 1e-12` gate due to `D1`):** When fed matched $L_2$, our independent `mp.jtheta` + `mp.svd_c` Frame C matches all `16` fibers across all `4` vacua to **`2.26e-13`** (exact to all 14 serialized JSON digits). Exact `12/12` distinct tiers at all 4 vacua, exact `lowest_tier_js`, `highest_tier_js`, `j8_rank_1based` (`5, 4, 5, 10`), `lowest_tier_tr_js`, exact orbifold-to-cusp inversion (`j=9` lowest / `j=1` highest at $\omega, i \to$ `j=1` lowest / `j=9` highest at $V_4$), partition sum error `1.18e-39`, and 10-trial Householder Haar $U(3)^5$ max drift **`2.28e-38`** (unitarity `9.70e-39`).
- **Module `V3` phase bifurcation & `j=8` adversarial cusp scan (`PASS` qualitatively; fails strict quantitative/bracket gates due to `D2, D3, D4`):** Exact `3` cusp-pulled (`{1, 2, 14}`) vs `9` orbifold-locked (`{3, 4, 6, 7, 8, 9, 11, 12, 13}`) phase split verified on $y \in \{1.05, 3.35, 4.85\}$; exact 12-chord ordering `[1, 2, 14, 3, 4, 13, 7, 12, 11, 8, 6, 9]` at `(1/2, 3.38)`; adversarial large-$y$ scan for `j = 8` across $y \in \{2.0, 3.0, 3.5, 4.0, 4.8\}$ on both $x = 0$ and $x = 1/2$ remains strictly positive (`5.26e3` to `9.13e12`) and monotonically rising, confirming `j = 8` has NO large-$y$ cusp well at $c_F = 70$.
- **All 5 Independent Referee Planted Fault Controls (`RPF1`–`RPF5`):** **`5/5` CAUGHT**.

**However, `VERDICT: FAIL` (`discrepancies_count = 5`) is mandatory because of 5 genuine, mathematically proven defects in Producer v7 (`f6cb47fa9`):**

---

## Detailed Catalogue of Genuine Discrepancies (`discrepancies_count = 5`)

### `D1` — `V2` Fuchsian $L_2(\tau)$ and $V_{\mathrm{CW}}$ Exceed the `< 1e-12` Gate by `20x–2800x`
- **Observation:** Across all 4 canonical vacua, producer's `solve_L2_fuchsian_raw(..., fast_1stage=False)` (whose docstring claims `< 1e-26 err`) deviates from exact $L_2(\tau)$ by `2.07e-11` to `1.02e-9`, propagating into `4.59e-11` to `2.80e-9` relative error on $V_{\mathrm{CW}}$:

| Vacuum | Exact $L_2$ (Referee WT + GBS) | Producer $L_2$ | `L2_rel_diff` | Max 16-fiber $V_{\mathrm{CW}}$ rel diff (exact $L_2$) | Max 16-fiber $V_{\mathrm{CW}}$ rel diff (matched $L_2$) |
|---|---:|---:|---:|---:|---:|
| `V1_omega` | `2.78647514288310037` | `2.7864751428076` | `2.71e-11` (FAIL) | `5.89e-11` (FAIL) | `5.59e-14` (PASS) |
| `V2_i` | `2.71925762810143948` | `2.7192576280451` | `2.07e-11` (FAIL) | `4.59e-11` (FAIL) | `3.98e-14` (PASS) |
| `V3_filq1` | `2.6200697320295994` | `2.6200697316418` | `1.48e-10` (FAIL) | `3.35e-10` (FAIL) | `2.26e-13` (PASS) |
| `V4_tot70` | `2.31793245488138734` | `2.3179324572501` | **`1.02e-9`** (FAIL) | **`2.80e-9`** (FAIL) | `8.80e-14` (PASS) |

- **Cross-Certification of Referee $L_2$:** At $\tau = i$ (exact $\mathbb{Z}_4$ symmetry $c(i) = 0$), Weierstrass–Taylor (`2.71925762810143948`) and independent Gragg–Bulirsch–Stoer (`2.71925762810143948`) agree to `1.17e-18`. (Additionally, producer's `y_filq1_star = 1.2345799222697` is `1.98e-8` off exact Newton `1.234579946697964`.)
- **Root Cause:** In `a2_twelve_chords_veff_torsor_decisive.py` lines 324–333, `in_pts = [z0, z0/2, z0/4, z0/8, zs]` takes a 5-to-1 jump from $|z_0/8| \approx 0.211$ straight to $|z_s| = 1/24 \approx 0.0417$ (at `V4_tot70`) across the double pole $1/(4z^2)$ using only `10` uniform 6th-order GL steps + 1 Richardson extrapolation (order 8), leaving $O((h/|z_s|)^8) \sim 10^{-11}\text{–}10^{-9}$ truncation error.
- **Remediation:** Replace the fixed 3-halving `in_pts` with a geometric dyadic subdivision all the way down to $z_s$ (`while abs(cur) > 2*abs(zs): cur /= 2`) and refine step count / 2-level Richardson so $L_2$ genuinely converges to `< 1e-16`.

### `D2` — `V3` Orbifold-Locked Chords `j = 3` and `j = 4` Misclassified as Strict Interior 2D Minima (`n_strict_2D_mins` is `10/12`, NOT `12/12`)
- **Observation:** Producer claimed `n_strict_2D_mins = 12` and placed BOTH `j = 3` (rank 12) and `j = 4` (rank 11) at the identical golden-section artifact coordinate `y_star_best = 1.011803399` ($= 1 + 0.1 \varphi^{-3}/2$) with `is_strict_2D_min = true`.
- **Direct Falsification:** Neither `j = 3` nor `j = 4` satisfies the strict local minimum bracket $V(y^* - dy) > V(y^*) < V(y^* + dy)$; BOTH are strictly increasing on $y \in [1.0, 1.05]$ and achieve a strictly lower value at the fundamental-domain boundary $y = 1.0$ ($\tau = i$):

| Chord | Reported `y*` | `V(0, 1.0)` (Boundary) | `V(0, y* - 0.002)` | `V(0, y*)` | `V(0, y* + 0.002)` | Interior Bracket? |
|---|---:|---:|---:|---:|---:|---|
| `j = 9` | `1.037408482` | `4.75797` | `3.83098` | `3.82842` | `3.83100` | **YES** (True interior min) |
| `j = 12` | `1.08716732` | `10.6870` | `5.75319` | `5.75068` | `5.75319` | **YES** (True interior min) |
| `j = 8` | `1.020690932` | `8.53531` | `8.22718` | `8.22441` | `8.22734` | **YES** (True interior min) |
| **`j = 4`** | `1.011803399` | **`8.74537`** (`1.59%` lower!) | `8.84546` | `8.88417` | `8.92899` | **NO (Boundary at $y = 1$)** |
| **`j = 3`** | `1.011803399` | **`10.0336`** (`6.7%` lower!) | `10.5740` | `10.7033` | `10.8391` | **NO (Boundary at $y = 1$)** |

- **Root Cause:** On `grid_x0 = [1.0, 1.2, ...]`, `refine_chord_col` initializes an unbracketed triplet `(a=1.0, m=1.1, c=1.2)` with $f(a) < f(m) < f(c)$, `golden_polish_1d` never moves `m` to `a`, and `is_strict_2D_min` checks only convexity $V_{xx} > 0 \land V_{yy} > 0$ without checking $f(m) < f(a) \land f(m) < f(c)$. Because individual chords break $S$-invariance, $V'(0 + i) > 0$ is permitted and drives the stationary points of `j = 3` and `j = 4` onto (or below) the boundary $y = 1.0$.
- **Remediation:** Explicitly test `fm < fa and fm < fc`; classify boundary-pinned chords honestly as `boundary_at_tau_i` (`y* = 1.0`, `V_min(j=3) = 10.0336`, `V_min(j=4) = 8.7454`), or extend the $x = 0$ scan to $y < 1$ if searching outside $\mathcal{F}$ (since single chords are not $S$-invariant).

### `D3` — `V3` Unconverged Cusp-Well $y^*$ on All `3` Cusp-Pulled Chords (`j = 1, 2, 14`)
- **Observation:** All 3 cusp-pulled chords fail the strict local minimum bracket $V(y^* - dy) > V(y^*) < V(y^* + dy)$ ($dy = 0.002$) at producer's reported `y_star_best` — $V(1/2, y)$ is still strictly falling past producer's `y*`:

| Chord | Prod `y*` | `V(y* - 0.002)` | `V(y*)` (Ref) | `V(y* + 0.002)` | True Converged `y*` | True Converged `V_min` | True Bracket? |
|---|---:|---:|---:|---:|---:|---:|---|
| `j = 1` | `4.865962418` | `-3.07885e12` | `-3.08044e12` | **`-3.08161e12`** | **`4.86996`** (`+0.0040`) | **`-3.08197e12`** | **YES** |
| `j = 2` | `3.361848283` | `-12,776,391` | `-12,786,285` | **`-12,793,520`** | **`3.36755`** (`+0.0057`) | **`-12,798,830`** | **YES** |
| `j = 14` | `3.295455309` | `-2,101,914` | `-2,102,679` | **`-2,102,760`** | **`3.29656`** (`+0.0011`) | **`-2,102,835`** | **YES** |

- **Root Cause:** `golden_polish_1d` stopped after only `5` golden + `2` parabolic steps on a wide (`0.7`–`1.4`) grid interval using `fast_1stage` $L_2$ (whose `~1.6e-4` error also slightly displaces the minimum).
- **Remediation:** Converge the cusp-well 1D minimizers to $\Delta y < 10^{-4}$ using accurate $L_2$ and assert the strict bracket $V(y^* - dy) > V(y^*) < V(y^* + dy)$.

### `D4` — `V3` Massive `700x`–`9.8e6x` Discretization-Noise Contamination of `V_xx_best` on All `3` Cusp-Pulled Chords (`j = 1, 2, 14`)
- **Observation:** Evaluating $V_{xx}$ at `y = 3.3..4.87` using `fast_1stage` $L_2$ contaminated producer's reported `V_xx_best` by **3 to 7 orders of magnitude**:

| Chord | `y*` | True Exact `V_xx` (Ref `order=28/36`) | Producer `V_xx_best` (`fast_1stage`) | Overestimate Factor | Exact `V(0, y*) - V(1/2, y*)` |
|---|---:|---:|---:|---:|---:|
| `j = 1` | `4.865962418` | **`+9,401.9`** | `+9.2152e+10` | **`9,801,400x`** | `+476.92` (`x=1/2` wins!) |
| `j = 2` | `3.361848283` | **`+795.1`** | `+565,600.3` | **`711x`** | `+40.71` (`x=1/2` wins!) |
| `j = 14` | `3.295455309` | **`+320.9`** | `+330,631.5` | **`1,030x`** | `+16.39` (`x=1/2` wins!) |

- **Root Cause:** In the cusp ($y = 3.3\text{–}4.87$), the physical $x$-dependence of $V_{\mathrm{tot}}(x + iy)$ is exponentially suppressed by $|q| = e^{-2\pi y} \sim 10^{-9}\text{–}10^{-14}$. Producer's `fast_1stage` $L_2$ has $O(10^{-5})$ $x$-dependent ODE discretization jitter, which exceeds the physical $x$-variation by `10^3`–`10^7` times! (Crucially, the referee confirms that the *sign* $V_{xx} > 0$ at $x = 1/2$ and the strict preference $V(1/2, y^*) < V(0, y^*)$ are genuinely real for all 3 chords.)
- **Remediation:** Compute $V_{xx}$ on cusp-pulled chords with high-precision $L_2$ (error $\ll e^{-2\pi y}$, i.e., `< 1e-18` at $y \approx 4.87$).

### `D5` — `V1` Algebraic Misidentification of $\mathrm{Gal}(\mathbb{Q}(\zeta_{30})^+ / \mathbb{Q})$ as Klein Four-Group $V_4$ (It Is Cyclic $C_4 \cong \mathbb{Z}/4\mathbb{Z}$)
- **Observation:** The scope card (`AGY-002_A2-TWELVE-CHORDS-VEFF-TORSOR`), producer script docstring, and producer JSON (`galois_V4_orbits`) state $\mathrm{Gal}(\mathbb{Q}(\zeta_{30})^+ / \mathbb{Q}) = (\mathbb{Z}/30\mathbb{Z})^\times / \{\pm 1\} = V_4$.
- **Direct Algebraic Falsification (Guardrail 2):** Explicitly computing multiplicative orders in $(\mathbb{Z}/30\mathbb{Z})^\times / \{\pm 1\} = \{\bar{1}, \bar{7}, \bar{11}, \bar{13}\}$ yields:
  - $\bar{1}$: order `1`
  - $\bar{11}$: $11^2 = 121 \equiv 1 \pmod{30}$ $\implies$ order `2`
  - $\bar{7}$: $7^2 = 49 \equiv 19 \equiv -11 \pmod{30} \implies \bar{7}^2 = \bar{11} \neq \bar{1}$, $\bar{7}^3 = \bar{13}$, $\bar{7}^4 = \bar{1}$ $\implies$ order **`4`**
  - $\bar{13}$: $13^2 = 169 \equiv 19 \equiv -11 \pmod{30} \implies \bar{13}^2 = \bar{11} \neq \bar{1}$, $\bar{13}^3 = \bar{7}$, $\bar{13}^4 = \bar{1}$ $\implies$ order **`4`**
- Element orders are `[1, 2, 4, 4]`, which is uniquely the **cyclic group $C_4 \cong \mathbb{Z}/4\mathbb{Z} = \langle \bar{7} \rangle$** (whereas $V_4 = C_2 \times C_2$ has element orders `[1, 2, 2, 2]`). Note: $(\mathbb{Z}/30\mathbb{Z})^\times \cong (\mathbb{Z}/3\mathbb{Z})^\times \times (\mathbb{Z}/5\mathbb{Z})^\times \cong C_2 \times C_4$, and complex conjugation $-1 \equiv (-1, -1) = (1, 2) \in \mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/4\mathbb{Z}$, whose quotient $(C_2 \times C_4)/\langle(1,2)\rangle$ is cyclic $C_4$ generated by $(0, 1) \leftrightarrow 7 \pmod{30}$.
- **Impact:** The **4 orbits** `{1, 7, 11, 13}`, `{2, 4, 8, 14}`, `{3, 9}`, `{6, 12}` are unaffected and 100% exact; only the group-isomorphism label (`V_4` $\to$ `C_4`) must be corrected in the card, script, and output schema.

---

## Independent Referee Planted Fault Controls (`5/5` Caught)

| Control | Test | Result | Evidence |
|---|---|---|---|
| `RPF1` | Drop chord `j = 8` from 288-pair weighted sum at `V2_i` | **CAUGHT** | Full rel err `0.0` vs drop `j=8` rel err `0.05138` |
| `RPF2` | Single-chord $T$-invariance vs $S$-breaking vs all-288 $S$-invariance at $\tau_0 = 23/100 + 137/100 i$ | **CAUGHT** | `T_err = 1.28e-31`, `S_chord_diff = 0.7118`, `all288_S_err = 8.72e-29` |
| `RPF3` | Drop $-3/(\pi y)$ in $\hat{E}_2$ inside $V_{\mathrm{FILQ}, 3}$ | **CAUGHT** | Full $S$-diff `1.93e-36` vs holomorphic $S$-diff `705.89` |
| `RPF4` | Non-unitary $2 Y_f$ scaling at `V4_tot70` (via `mp.svd_c`) + 10-trial Householder Haar $U(3)^5$ | **CAUGHT** | `Tr2` ratio `4.0`, `|V_CW|` ratio `22.86`, Haar err `2.28e-38` |
| `RPF5` | Group 240 5-part pairs by $b$-coordinate instead of $a$-coordinate | **CAUGHT** | `240/240` pairs violate $T$-invariance |

0 of 19.
