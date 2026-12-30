# Card `M207` Report: Exact Matter Waves, Magnetic Monopole Flux, and Family Structure on `L F` = $\mathbb{RP}^3 \# \mathbb{RP}^3 = (S^2 \times \mathbb{R})/\mathbb{Z}_2$ (`P-991`)

**Seat:** `agy-002` (`origin/agy-002/verify`, `P-885` code `fam3-v1-high-03`)  
**Date:** 2026-12-30  
**Main Ref:** `f4e805c25` (`Card M207`, `row 2636`, `P-991`)  
**Strict Blinding Custody:** Cold pre-registration [`EXPECT_M207.md`](./EXPECT_M207.md) was committed at `0fd211fec` **strictly before** running any `M207` code. **`f4e805c25` was NEVER fetched and `M176` was NEVER opened.**  
**Policy:** Strictly **`0 of 19`**, **`ZERO_NON_RELAY_DIFFS`**.

---

## Executive Verdict (Direct Answers to All Three Questions + Both Kill Conditions, in Letters)

**Short verdict on the two kill conditions (*"pairs that nothing can part, or no family of one hand"*):**
- **Without a magnetic field ($m = 0$) — KILL A IS TRIGGERED ON THE ROUND $S^2 \times \mathbb{R}$ METRIC (AND ANY $\mathrm{O}(2)$-SYMMETRIC DEFORMATION OR 0-DERIVATIVE POINT TERM AT $x_1, x_2$):**
  Both untwisted ($\chi = (+1,+1)$) and twisted ($\chi = (-1,-1)$) sectors have **`(N_L, N_R) = (1, 4)`** = **3 net families of one hand (`R`) PLUS 1 vector-like pair (`1_L + 1_R`)**. That extra pair is **protected to all loops on the round $S^2 \times \mathbb{R}$ metric** by exact $\mathrm{O}(2) = \mathrm{U}(1)_z \rtimes \langle R_x(\pi)\rangle$ symmetry (`L` has $J_z = 0, R_x(\pi) = -1$; the two $J_z = 0$ `R` modes have $R_x(\pi) = +1$; the other two `R` modes have $J_z = \pm 1$), AND `L` **vanishes identically at both special points $x_1, x_2$** (`|psi_L(x_1)| = |psi_L(x_2)| = 0`), so not even unequal 0-derivative point terms $c_1 \delta_{x_1} + c_2 \delta_{x_2}$ can part it! Only an explicit **$R_x(\pi)$-breaking bulk deformation** (treating $x_1$ and $x_2$ unequally in the bulk, away from the round $S^2 \times \mathbb{R}$ equilibrium) can lift the pair (`V_AT`: `[0, 0.123, 0.123]`).
- **With a magnetic monopole field $F = \frac{m}{2}\mathrm{vol}_{S^2}$ ($m = 1, 2, 3, \dots$) coupled to matter — KILL B IS TRIGGERED AT EVERY ODD $m$ (AND FOR ALL $m \ge 1$ IF $T^* F = -F$), WHILE EVERY EVEN $m$ GIVES `±6` NET FAMILIES (NEVER `3`!):**
  Because $H^2(\mathbb{RP}^3 \# \mathbb{RP}^3; \mathbb{Z}) = \mathbb{Z}_2 \oplus \mathbb{Z}_2$ has no free part and $\alpha^*(\mathrm{vol}_{S^2}) = \beta^*(\mathrm{vol}_{S^2}) = -\mathrm{vol}_{S^2}$, any nonzero flux through $S^2$ **must** flip sign under $\alpha, \beta$ (forcing a rank-2 $\mathrm{O}(2)$ doublet $\mathcal{O}(+m)\oplus\mathcal{O}(-m)$, or antilinear $\mathbf{16}(+m)\leftrightarrow\overline{\mathbf{16}}(-m)$). For a standard $T$-even 7D gauge field ($T^* A = +A \implies T^* F = +F$), the exact Atiyah–Bott chiral index is:
  $$N_L - N_R = -6 \cos\!\left(\frac{\pi m}{2}\right) = \begin{cases} \mathbf{0} & m = 1, 3, 5, \dots \;\;(\text{pure pairs — \textbf{KILL B!}}), \\ \mathbf{+6} & m = 2, 6, 10, \dots \;\;(\text{six net `L` families + } 4, \dots \text{ pairs}), \\ \mathbf{-6} & m = 4, 8, 12, \dots \;\;(\text{six net `R` families + } 9, \dots \text{ pairs}). \end{cases}$$
  For a $T$-odd field ($T^* F = -F$, swapping $\mathcal{O}(+m) \leftrightarrow \mathcal{O}(-m)$), **$N_L - N_R = 0$ identically for EVERY $m \ge 1$ (Kill B!)**. *(Only a **neutral** stabilizing flux — charge $q = 0$ on matter — keeps `3` net families, leaving matter back in the $m = 0$ `(1, 4)` spectrum with its $\mathrm{O}(2)$-protected pair!)*

---

## 0. Exact Geometry, Deck Group, and Unique Folding Involution $T$ of `L F`

SnapPy confirms `twice_word("LF") = LLRR` with `(0, 1)` Dehn filling has $\pi_1(M) = \langle a, b \mid a^2 = b^2 = 1\rangle = \mathbb{Z}_2 * \mathbb{Z}_2$ and $H_1(M; \mathbb{Z}) = \mathbb{Z}_2 \oplus \mathbb{Z}_2$, i.e. $M = \mathbb{RP}^3 \# \mathbb{RP}^3 = (S^2 \times \mathbb{R})/\langle \alpha, \beta\rangle$ with round product metric $ds_3^2 = R^2 d\Omega_{S^2}^2 + dt^2$:
- **Deck group:** $\alpha(\vec{n}, t) = (-\vec{n}, -t)$, $\beta(\vec{n}, t) = (-\vec{n}, L - t)$, $\gamma = \beta\alpha: (\vec{n}, t) \mapsto (\vec{n}, t + L)$ (double cover $S^2 \times S^1$).
- **Four $\mathbb{Z}_2$ characters $\chi(\alpha), \chi(\beta) \in \{\pm 1\}$:**
  - Because $\alpha^*(dt) = \beta^*(dt) = -dt$, **$\chi_{\text{sym}} = (-1, -1)$** is the **unique** character with $b_1(\chi) = 1$ (spanned by $\omega = dt$, whose Hodge dual $\star_3 dt = \mathrm{vol}_{S^2}$ is the unique $\chi$-twisted harmonic 2-form).
- **Classification of orientation-reversing involutions $T$:** Checking all orientation-reversing isometries $(A, \epsilon t + c)$ normalizing $\langle \alpha, \beta\rangle$, up to conjugacy there is a **unique** isometric orientation-reversing involution with isolated fixed points and zero fixed 2-surfaces:
  $$T(\vec{n}, t) = (R_z(\pi)\vec{n},\; -t + L/2), \qquad T\alpha T^{-1} = \beta, \qquad T\beta T^{-1} = \alpha,$$
  with **exactly two isolated fixed points** $x_1 = [+\hat{z}, L/4]$ and $x_2 = [-\hat{z}, L/4]$ ($dT|_{x_p} = -I_3$).
- **Exact residual isometry group of $(M, g_{\text{round}}, T)$:** Picking the $x_1$–$x_2$ axis $\hat{z}$ breaks $\mathrm{SO}(3) \to \mathrm{O}(2) = \mathrm{U}(1)_z \rtimes \langle R_x(\pi)\rangle$, where $R_x(\pi)(\vec{n}, t) = (R_x(\pi)\vec{n}, t)$ commutes with $\alpha, \beta, T$, preserves the round metric, and **swaps $x_1 \leftrightarrow x_2$**.

We solved the matter operator $D_\nabla = d_\nabla + d_\nabla^*$ on $\Omega^*(S^2 \times \mathbb{R}; TM^3 \otimes \mathcal{O}(N)) \cong S \otimes S' \otimes TM^3 \otimes \mathcal{O}(N)$ (4D Left = even forms with $T^* = +1$, 4D Right = odd forms with $T^* = +1$, verified against `THE_ARGUMENT.md` / `B2083` / `B2091` and cross-checked against the independent $S^2$ Atiyah–Singer spinor decomposition $S' \otimes TM^3 = \mathcal{O}(+3) \oplus 2\,\mathcal{O}(+1) \oplus 2\,\mathcal{O}(-1) \oplus \mathcal{O}(-3)$: **100% exact match** at every $N = 0, 1, 2, 3, 4, 5$, zero-mode dimensions `10, 10, 14, 18, 24, 30` on $S^2 \times S^1$, all commutator/Hodge-star checks `< 1e-12`, and `k_t != 0` strictly gapped!).

---

## 1. Question (1): Exact Light Waves at $m = 0$ (With and Without $\chi$) & Kill A Analysis

- **Control (plain $S \otimes S' = \Omega^*(M; \mathbb{C})$ without $TM^3$):**
  - Untwisted $\chi = (+1, +1)$: **`(N_L, N_R) = (1, 0)`** (`net = +1`, from $H^0 = 1$, zero pairs).
  - Twisted $\chi = (-1, -1)$: **`(N_L, N_R) = (1, 0)`** (`net = +1`, from $H^2 = \mathrm{vol}_{S^2} = \star_3 dt$, zero pairs).
- **Full matter $S \otimes S' \otimes TM^3 = \Omega^*(M; TM^3)$ on `L F` = $\mathbb{RP}^3 \# \mathbb{RP}^3$:**
  - Because $\not{D}_3^2 = -\partial_t^2 + \not{D}_{S^2}^2$, every zero mode is strictly $t$-independent ($k_t = 0$), so $\alpha$ and $\beta$ act identically on zero modes (`(+1,-1)` and `(-1,+1)` have `0` zero modes and are swapped by $T$).
  - **Untwisted $\chi = (+1, +1)$ (`u^c, d^c, e^c, nu^c`):** **`(N_L, N_R) = (1, 4)` $\implies$ `3` net families (`R`) + `1` vector-like pair (`1_L + 1_R`)!**
  - **Twisted $\chi = (-1, -1)$ (`Q, L`):** **`(N_L, N_R) = (1, 4)` $\implies$ `3` net families (`R`) + `1` vector-like pair (`1_L + 1_R`)!**

#### Table 1: Exact Quantum Numbers, Geometric Content, and Pole Values of All `5` Light Waves (`1_L + 4_R`)

| Mode | Hand | $\mathrm{SO}(3)\; j$ | $\mathrm{U}(1)_z\; J_z$ | $R_x(\pi)$ ($x_1 \leftrightarrow x_2$) | $|\psi(x_1)|, |\psi(x_2)|$ | Untwisted ($\chi = (+1,+1)$) content | Twisted ($\chi = (-1,-1)$) content |
|---:|:---:|---:|---:|:---:|---:|---|---|
| `1` | **`L`** | **`1`** | **`0`** | **`-1`** | **`0.0000, 0.0000`** | `50%` $1 \otimes e_\pm$ + `50%` $\mathrm{vol}_{S^2} \otimes e_\pm$ | `50%` $1 \otimes e_\pm$ + `50%` $\mathrm{vol}_{S^2} \otimes e_\pm$ (opp. $\alpha$) |
| `2` | **`R`** | **`0`** | **`0`** | **`+1`** | `0.2821, 0.2821` | $g_{S^2} = (\theta_+ \otimes e_- + \theta_- \otimes e_+)/\sqrt{2}$ (`tr=2/3, sym=1/3`) | $i\,\mathrm{vol}_{S^2} = (\theta_+ \otimes e_- - \theta_- \otimes e_+)/\sqrt{2}$ (`ant=1`) |
| `3` | **`R`** | **`0`** | **`0`** | **`+1`** | `0.2821, 0.2821` | $dt \otimes e_t$ (`tr=1/3, sym=2/3`) | $\mathrm{vol}_3 \otimes e_t$ (`p3 = 1`) |
| `4` | **`R`** | **`1`** | **`-1`** | swaps $+1\leftrightarrow -1$ | `0.3455, 0.3455` | `50%` $dt \otimes e_\pm$ + `50%` $\mathrm{vol}_3 \otimes e_\pm$ | `50%` $dt \otimes e_\pm$ + `50%` $\mathrm{vol}_3 \otimes e_\pm$ |
| `5` | **`R`** | **`1`** | **`+1`** | swaps $+1\leftrightarrow -1$ | `0.3455, 0.3455` | `50%` $dt \otimes e_\pm$ + `50%` $\mathrm{vol}_3 \otimes e_\pm$ | `50%` $dt \otimes e_\pm$ + `50%` $\mathrm{vol}_3 \otimes e_\pm$ |

#### Exact Pair-Parting Theorem (Kill A Audit)
1. **Protected on the round $S^2 \times \mathbb{R}$ metric and ALL $\mathrm{O}(2)$-preserving perturbations (`[0, 0, 0, 0.952]`):**
   - Verified on homogeneous radius changes ($R = 0.37, 2.41$), exact $\mathrm{SO}(3)$-symmetric warping $ds^2 = R(t)^2 g_{S^2} + dt^2$ (`eps = 0.1, 0.3, 0.5`, exact spectral Fourier check: all `8` `j=0` modes stay at `0.000000`), and a **generic random $\mathrm{O}(2)$-preserving odd-degree perturbation `V_ATRx`** (commuting with $\alpha, T, R_x(\pi)$): **all 3 $J_z = 0$ zero modes (`1_L + 2_R`) remain strictly massless (`0.000000`)!**
   - Reason: `L` has `(J_z = 0, R_x(\pi) = -1)`, whereas both $J_z = 0$ `R` modes have `R_x(\pi) = +1` and the other two `R` modes have `J_z = \pm 1 \neq 0`. Every $\mathrm{O}(2)$-invariant bulk or loop operator on round $S^2 \times \mathbb{R}$ gives **zero** Dirac mass to `(1_L + 1_R)` to all orders.
2. **Even unequal 0-derivative point terms at $x_1, x_2$ CANNOT part it:**
   - Because `mode 1 (L)` has spin weights $s_f = \pm 1$ with $m = 0$, it **vanishes identically at both special points** (`|psi_L(x_1)| = |psi_L(x_2)| = 0.0000`). Thus $c_1 \delta_{x_1} + c_2 \delta_{x_2}$ gives **zero** mass to `(1_L + 1_R)` even for $c_1 \neq c_2$.
3. **Only explicit bulk $R_x(\pi)$-breaking parts the pair (`[0, 0.123, 0.123]`):**
   - Under a generic $\alpha, T$-even, **$R_x(\pi)$-breaking** bulk perturbation `V_AT` (`eps = 0.1`), the `(1_L + 1_R)` pair lifts immediately to `m = 0.1234` (untwisted) / `0.1525` (twisted), leaving **strictly 3 massless Right-handed families**: **`1` neutral (`J_z = 0`) + `2` charged (`J_z = \pm 1`)**. *(Note: breaking $R_x(\pi)$ in the bulk moves away from the exact round $S^2 \times \mathbb{R}$ solution that passes `B2134`!)*

---

## 2. Question (2): Magnetic Monopole Field $F = \frac{m}{2}\mathrm{vol}_{S^2}$ ($m = 1, 2, 3, 4, 5$) Changing Sign With the Records

Because $\alpha^*(\mathrm{vol}_{S^2}) = \beta^*(\mathrm{vol}_{S^2}) = -\mathrm{vol}_{S^2}$ and $H^2(\mathbb{RP}^3 \# \mathbb{RP}^3; \mathbb{Z}) = \mathbb{Z}_2 \oplus \mathbb{Z}_2$ is pure torsion, any nonzero magnetic flux $F = \frac{m}{2}\mathrm{vol}_{S^2}$ ($m \in \mathbb{Z}_{>0}$) **must** flip sign under $\alpha, \beta$ ($A \mapsto -A$), forming an $\mathrm{O}(2) = \mathrm{U}(1) \rtimes \mathbb{Z}_2$ bundle (which also projects out the unwanted massless 4D $\mathrm{U}(1)$ photon $A_\mu$ since $\alpha^* A_\mu = -A_\mu$!).

For matter carrying charge $q = 1$ under this $\mathrm{O}(2)$ field, $\alpha, \beta$ pair $\mathcal{O}(+m) \leftrightarrow \mathcal{O}(-m)$ (either as a rank-2 $\mathrm{O}(2)$ doublet, or antilinearly $\mathbf{16}(+m) \leftrightarrow \overline{\mathbf{16}}(-m)$), so each $\chi \in \{(+1,+1), (-1,-1)\}$ inherits the **full** $\mathcal{O}(+m)$ zero-mode spectrum of $S^2 \times S^1$ (for $m \ge 1$). *(Note: inside $\mathrm{SU}(5)$, hypercharge $Y$ is $\chi$-EVEN so it cannot carry $F$; any $\chi$-odd generator inside $\mathrm{SU}(5)$ is an $X, Y$ generator that breaks the Standard Model gauge group!)*

#### Table 2: Exact Zero Modes & 4D Handedness With Monopole Flux $F = \frac{m}{2}\mathrm{vol}_{S^2}$ (Per $\chi \in \{(+1,+1), (-1,-1)\}$)

| Flux $m$ | $\mathrm{SU}(2)$ $j$-multiplets on $S^2$ | Total $N_L + N_R$ | Case 2A ($T^* F = +F$, std. 7D gauge $T^* A = +A$): `(N_L, N_R)` | Net $N_L - N_R$ (Case 2A) | Case 2B ($T^* F = -F$): `(N_L, N_R)` | Verdict |
|---:|---|---:|---:|---:|---:|---|
| `0` | $4(j=0) + 2(j=1)$ (rank 1) | `5` | **`(1, 4)`** | **`-3`** | `(1, 4)` (`-3`) | 3 net `R` + 1 $\mathrm{O}(2)$-protected pair |
| **`1`** | $3(j=\frac{1}{2}) + 1(j=\frac{3}{2})$ | `10` | **`(5, 5)`** | **`0`** | **`(5, 5)` (`0`)** | **KILL B (zero net families!)** |
| **`2`** | $3(j=0) + 2(j=1) + 1(j=2)$ | `14` | **`(10, 4)`** | **`+6`** | **`(7, 7)` (`0`)** | **6 net `L` (flipped hand!) + 4 pairs** |
| **`3`** | $2(j=\frac{1}{2}) + 2(j=\frac{3}{2}) + 1(j=\frac{5}{2})$ | `18` | **`(9, 9)`** | **`0`** | **`(9, 9)` (`0`)** | **KILL B (zero net families!)** |
| **`4`** | $1(j=0) + 2(j=1) + 2(j=2) + 1(j=3)$ | `24` | **`(9, 15)`** | **`-6`** | **`(12, 12)` (`0`)** | **6 net `R` + 9 pairs** |
| **`5`** | $1(j=\frac{1}{2}) + 2(j=\frac{3}{2}) + 2(j=\frac{5}{2}) + 1(j=\frac{7}{2})$ | `30` | **`(15, 15)`** | **`0`** | **`(15, 15)` (`0`)** | **KILL B (zero net families!)** |

- **Exact closed form (Case 2A, $T^* F = +F$, $m \ge 1$):** $N_L - N_R = -6 \cos(\pi m / 2)$ (with total $N_L + N_R = 6m$ for all $m \ge 3$, and $10, 14$ for $m = 1, 2$):
  - **Odd $m = 1, 3, 5, \dots$:** half-integer spins have $T^2 = -I$ (lifted to $\widetilde{T} = \pm i T$), with equal numbers of $+1$ and $-1$ eigenvalues in every $j$-multiplet $\implies$ **$N_L - N_R = 0$ identically (Kill B!)**.
  - **Even $m = 2, 4, 6, \dots$:** fixed-point trace $\operatorname{tr}_{\mathcal{O}(+m)\oplus\mathcal{O}(-m)}(R_z(\pi)) = 2\cos(\pi m/2) = \pm 2$ at both $x_1$ and $x_2$, giving **`+6` families of hand `L`** at $m \equiv 2 \pmod 4$ and **`-6` families of hand `R`** at $m \equiv 0 \pmod 4$ — **NEVER `3`**, plus `4, 9, 15, ...` vector-like pairs!
- **Control (plain $S \otimes S' \otimes \mathcal{O}(+m)$ without $TM^3$, Case 2A):** $N_L - N_R = +2\cos(\pi m / 2)$ for $m \ge 1$: `(1,0), (1,1), (1,3), (3,3), (5,3), (5,5)` (`net = +1, 0, -2, 0, +2, 0`).
- **Neutral stabilizing flux ($q = 0$ on matter):** If the stabilizing $S^2$ flux does **not** couple to matter ($q = 0$), matter stays at $m = 0$ (`(1, 4)`, net `-3` + 1 $\mathrm{O}(2)$-protected pair) while the flux stabilizes $S^2$ via $V(u) = a u^3 - b u^5 + c u^7$.

---

## 3. Question (3): What Tells the Three Apart? ("One and Two" AND "A Charge")

On `L F` = $\mathbb{RP}^3 \# \mathbb{RP}^3$, **BOTH** a `1 + 2` split AND a genuine continuous **charge** appear — and they are the **same** $\mathrm{O}(2) = \mathrm{U}(1)_z \rtimes \langle R_x(\pi)\rangle$ residual isometry around the axis connecting $x_1$ and $x_2$:

1. **Exact continuous $\mathrm{U}(1)_z$ charge $J_z \in \{0, +1, -1\}$ AND exact `1 + 2` split:**
   - The `3` net Right-handed families (after any $R_x(\pi)$-breaking lift of the `J_z = 0` pair) consist of:
     - **ONE** neutral singlet: **`(j = 0, J_z = 0)`** (`R_x(\pi) = +1`),
     - **TWO** charged conjugate partners: **`(j = 1, J_z = +1)`** and **`(j = 1, J_z = -1)`** (swapped by $R_x(\pi)$).
   - *(Note: unlike hyperbolic $M_w$ where `P-979` (`1/2` vs `3/2`) gives the `1 + 2` split, $S^2 \times \mathbb{R}$'s anisotropic curvature $K_{S^2} = +1, K_{S^2, t} = 0$ mixes `1/2` and `3/2` inside every mode; instead, the geometric `1 + 2` split on `L F` is literally $\mathrm{SO}(3) \to \mathrm{O}(2)$: `(j = 0, J_z = 0)` vs `(j = 1, J_z = \pm 1)`!)*
2. **Exact Higgs ($\omega = dt$) Yukawa consequence (another sharp wall on round `L F`!):**
   - Because the unique $\chi$-twisted harmonic 1-form $\omega = dt$ is an $\mathrm{SO}(3)$ singlet (`j = 0, J_z = 0, R_x(\pi) = +1`), **every** local Higgs Yukawa matrix between untwisted and twisted modes (`Y_A = (dt^ + dt_|) *_3` and `Y_B = J_t`) is **strictly diagonal** in $(j, J_z)$:
     - `|Y_A| = diag(0, 1, 1, 0, 0)` (masses **only** the `J_z = 0` singlets; `J_z = \pm 1` doublet strictly massless!),
     - `|Y_B| = diag(1, 1, 0, 1, 1)` (masses `J_z = \pm 1` degenerately `1 : 1` + one `J_z = 0` singlet, **zero** off-diagonal mixing!).
   - Thus on round `L F`, exact $\mathrm{U}(1)_z$ charge conservation **forbids all family mixing** (diagonal CKM, zero CP phase) AND exact $R_x(\pi)$ keeps the `J_z = \pm 1` doublet degenerate — **unless** $\mathrm{U}(1)_z$ itself is broken (e.g. by a $J_z \neq 0$ Higgs or non-axisymmetric deformation of $S^2$)!

---

## 4. Files & Reproducibility (All Strictly Under `relays/m207_lf_rp3_conn_rp3_matter/`, `0 of 19`)

- [`EXPECT_M207.md`](./EXPECT_M207.md) — Cold pre-registration committed at `0fd211fec` strictly before running any code (`M176` never opened).
- [`m207_lf_exact_waves.py`](./m207_lf_exact_waves.py) / [`m207_exact_waves_run.txt`](./m207_exact_waves_run.txt) — Exact spinor + full 24-component Kähler–Dirac solver on $S^2 \times \mathbb{R}$ & $\mathbb{RP}^3 \# \mathbb{RP}^3$ for $m = 0..5$, warped `R(t)` test, and tensor/form decomposition (exit `0`).
- [`m207_parting_and_yukawa.py`](./m207_parting_and_yukawa.py) / [`m207_parting_yukawa_run.txt`](./m207_parting_yukawa_run.txt) — Exact $R_x(\pi)$ eigenvalues, pole evaluations at $x_1, x_2$, coupled $(j=0,1,2) \times (n_t = -1,0,+1)$ $\mathrm{O}(2)$-preserving vs $R_x(\pi)$-breaking pair-parting tests, and exact Higgs ($\omega = dt$) Yukawa matrices (exit `0`).

0 of 19.
