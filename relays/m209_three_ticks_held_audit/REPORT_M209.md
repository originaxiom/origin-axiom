# Card `M209` Report: Hostile Audit of `sm3`'s Stabilized Three Flat Ticks (`BEFORE_THE_WALL.md` & `held.py`)

**Seat:** `agy-002` (`origin/agy-002/verify`, `P-885` code `fam3-v1-high-03`)  
**Date:** 2026-12-30  
**Main Ref:** `0978e65ac` (`Card M209`, `row 2651`)  
**Strict Blinding Custody:** Cold pre-registration [`EXPECT_M209.md`](./EXPECT_M209.md) was committed at `81961aa14` **strictly before** fetching `0978e65ac`, reading `relays/sm3_bank/thoughts/BEFORE_THE_WALL.md`, reading `held.py`, or running any `M209` code. All recomputations are 100% independent (zero imports from `sm3`).  
**Policy:** Strictly **`0 of 19`**, **`ZERO_NON_RELAY_DIFFS`**.

---

## Executive Verdict (Direct Answers to All Three Questions + Hidden Costs)

**Verdict: `sm3`'s `held.py` arithmetic for the 3-length toy potential is numerically sound (with one omitted 1-loop term that shifts its threshold from `50.88 P` to `60.65 P`), BUT the physical claim (*"one field that carries a direction as matter does; one line, two numbers; nothing light left"*) BREAKS on three independent fronts:**

1. **Question (1) — Is something light left of that field? (Exact $T$-Parity Catch-22 & Non-Abelian Instability):**
   - **If the field genuinely carries Line 10's vector direction ($TM^3$, where *"the turn takes it over like one"*, $T_{\text{label}} = -1$):** the folding $T$ **KILLS ALL THREE FLUXES** (`runs_T = [[], [], []]`) AND leaves **THREE MASSLESS 4D SCALARS** (`A^1_1, A^2_2, A^3_3`)!
   - `sm3`'s `held.py` silently assigned **$T_{\text{label}} = +1$** (an **axial / pseudovector** $\Lambda^2 TM^3$ or adjoint $\mathfrak{so}(3)$, opposite to Line 10's vector direction!). Only with $T_{\text{label}} = +1$ do all 3 fluxes survive with `0` massless 4D vectors and `0` massless 4D scalars.
   - **If that $T_{\text{label}} = +1$ field is genuinely ONE field (an $\mathrm{SO}(3)$ gauge field):** three simultaneous constant fluxes $F^{(1)}, F^{(2)}, F^{(3)}$ **do NOT solve classical Yang–Mills** (`||[A_i, F_ab^{ij}]|| = 1.000 != 0`), and even a **single** flux at the smallest $G_6$-allowed quantum $n = 2$ triggers a **Nielsen–Olesen tachyon** in $W^\pm$ ($M^2 = -2\pi n / (L_2 L_3) < 0$ at $k_x = 0$)!
   - The **only** tachyon-free, flux-keeping realization is **three decoupled Abelian dark $\mathrm{U}(1)$ gauge fields** with axial $T$-parity ($T_{\text{label}} = +1$) — which is NOT one gauge group, NOT Line 10's vector direction, cannot exist on a curved manifold ($\delta F^a = d_\nabla^2 \lambda^a = R^a{}_b \lambda^b \neq 0$), and **costs 2 new lines and 3 numbers** (3-component dark field + negative point tension at $x_1, x_2$, plus fitted $\Lambda_7$ counted as a number — the same price as `B2134` §3 on a curved history!).
   - **Missing 1-loop self-energy in `held.py`:** `sm3` omitted the 1-loop Casimir energy of its **own** 3 new 7D gauge bosons (`+15` to shift, `-1` to half-turn, `-3` to mirror on every axis). Including them drops $P$ from `7,118.8` to `5,736.1` and **raises the valley threshold from `50.88 P` to `60.65 P` — destroying `sm3`'s `F = 60 P` valley (`min_eig = -39,627 < 0`)** (with gravity: `38.76 P -> 43.24 P`).

2. **Question (2) — Does any of the lengths still fall, and how high is the rim of the valley?**
   - **YES — the valley is strictly metastable against BOTH inward anisotropic collapse ($L_2 \to 0$, where Casimir $L_2^{-8}$ beats flux $L_2^{-3}$ by 5 powers!) AND outward decompactification ($L \to \infty$, where $V \to 0^+$ degenerate with Minkowski!).**
   - **Exact 3D mountain-pass saddle rims ($\nabla V = 0$, index `1`):**
     - At `F = 56 P`: lowest rim is **anisotropic $L_2$ collapse** (`13%` squeeze of $L_2$!), height **`V_rim = 0.00151 F = 0.086 P`** (less than one tenth of one loop!).
     - At `F = 60 P` (`sm3`'s onset): lowest rim is **anisotropic $L_2$ collapse** (`18%` squeeze!), height **`V_rim = 0.00483 F = 0.292 P`** (under 0.5% of $F$!).
     - At `F = 100 P`: **outward decompactification** (`49%` stretch, $L \approx 1.49 L_*$) becomes the lowest rim at **`V_rim = 0.0374 F = 3.74 P`** (permanently capped at **`0.0403 F`** even as $F \to \infty$!), while the **anisotropic $L_2$ collapse rim** sits at $L_2 = 0.626 L_{2*}$ with height **`V_rim = 0.0726 F = 7.27 P`** — **`7,167x` LOWER** than the naive 1D uniform-collapse rim (`520.2 F = 52,129 P`)!

3. **Question (3) — Does matter feel it if it carries a direction too, and what is left of the three families then?**
   - **If the field carries the same geometric direction as matter (gauged $\mathrm{SO}(3)$ on $TM^3$), matter MUST feel it** (exempting matter turns the field into an arbitrary decoupled dark sector).
   - **Exact Jacobi-theta / Landau-level diagonalization on $G_6$** for matter feeling even a **single** flux $F^{(1)} = (2\pi n / (L_2 L_3))\, dy \wedge dz$ along $J_1 \in \mathfrak{so}(3)$ (Family 1 [$\chi_1, J_1 = 0$] neutral; Families 2 & 3 [$\chi_2 \oplus \chi_3, J_1 = \pm 1$] forming a charged $\mathrm{O}(2)$ doublet):
     1. **Odd flux $n = 1, 3, 5, \dots$ on the covering torus $T^2_{23}$ is TOPOLOGICALLY OBSTRUCTED** by the half-turn $g_1$ (`R1` non-unitary: `err = 1.00, 0.39`). Quantization on $G_6$ forces **EVEN** flux $n = 2m$ ($m \ge 1$).
     2. Including **both** exact Landau zero-mode branches of $D_A = d_A + d_A^*$ on $\Omega^*(T^2_{23}; L_{+n})$ ($\Omega^0 \oplus \Omega^2$ from $d_A^2 + (d_A^*)^2 = \pm B$ canceling $+B$, AND $\Omega^{1,0}$), the Atiyah–Bott net chiral index remains **`net = -3`**, **AND** the exact zero-mode count is:
        $$(N_L, N_R) = (m - 1,\;\; m + 2) \qquad (n = 2m,\; m \ge 1)$$
        — i.e. **`3` net families PLUS `(m - 1) = (n/2 - 1)` EXTRA VECTOR-LIKE PAIRS** (`(0, 3)` at $n = 2$, `(1, 4)` at $n = 4$, `(2, 5)` at $n = 6$, `(3, 6)` at $n = 8$)!
     3. Even at $n = 2$ (0 extra pairs on ONE face), a single face cannot hold three ticks (`sm3`'s own control), $W^\pm$ is tachyonic ($M^2 = -4\pi / (L_2 L_3) < 0$), all three $\mathrm{SO}(3)$ fluxes together violate $D_i F^{ij} = 0$, and Landau quantization alters the charged families' 1-loop Casimir energy away from `B2080`!

---

## 1. Question (1): Exact $T$-Parity Catch-22, Non-Abelian Instability, & Omitted 1-Loop Self-Energy

On three flat ticks (Hantzsche–Wendt $G_6 = \mathbb{R}^3 / \langle g_1, g_2, g_3\rangle$), the three half-turns act as $\mathrm{diag}(+,-,-), \mathrm{diag}(-,+,-), \mathrm{diag}(-,-,+)$ and the folding $T(x, y, z) = (-x, -y, -z)$ acts as $dT = -I_3$ on coordinates ($T^*(dx^a) = -dx^a$, $T^*(dx^b \wedge dx^c) = +dx^b \wedge dx^c$).

| Field Identity for $A^i_M$ ($i = 1, 2, 3$) | $T_{\text{label}}$ | Fluxes kept by $G_6$ & $T$ | Massless 4D vectors | Massless 4D scalars | Fatal Obstruction |
|---|---:|---|---:|---:|---|
| **True vector direction (Line 10, $TM^3$)** | **`-1`** | **`[[], [], []]` (NONE!)** | `0` | **`3` (`A^1_1, A^2_2, A^3_3`)** | **$T$ kills all 3 fluxes AND leaves 3 light scalars!** |
| **Non-Abelian $\mathrm{SO}(3)$ (`one field`, $\mathfrak{so}(3)$)** | `+1` | `[[0], [1], [2]]` | `0` | `0` | **3 fluxes violate YM (`||[A,F]|| = 1.00`); 1 flux ($n \ge 2$) has $W^\pm$ tachyon!** |
| **3 decoupled Abelian dark $\mathrm{U}(1)$'s** | `+1` | `[[0], [1], [2]]` | `0` | `0` | **NOT Line 10's vector, NOT one gauge group, fails on any curved space, costs 2 lines + 3 numbers!** |

#### Exact Valley Thresholds $F_{\text{crit}} / P$ (Independent Re-Computation + Omitted 1-Loop Contribution of `sm3`'s Own Field)
Independent Poisson-resummed theta sums on $G_6$ match `main`/`sm3` at $(1,1,1)$ (`shifts = 7.4671`, `3 half-turns = 242.37`, `3 mirrors = 417.44`):

| Model on Three Flat Ticks ($G_6$) | $P(1,1,1)$ | Exact $F_{\text{crit}} / P$ | Lengths at $F_{\text{crit}}$ | $w_{\text{pt}} / F$ at $F_{\text{crit}}$ | Valley at $F = 60 P$? |
|---|---:|---:|---|---:|:---:|
| Standard (`3` copies + $\mathbb{Z}_2$ sign, `sm3` baseline) | `7,118.8` | **`50.881`** | `(1.055, 0.856, 1.108)` | `-1.2133` | YES (`min_eig = +215,911`) |
| **`+ sm3`'s OWN 3 new 7D gauge bosons (1-loop!)** | **`5,736.1`** | **`60.646`** | `(1.056, 0.853, 1.110)` | `-1.2172` | **NO (`min_eig = -39,627`!)** |
| `+ graviton` (`sm3` baseline w/ gravity) | `10,212.7` | `38.763` | `(1.053, 0.862, 1.102)` | `-1.2062` | YES |
| **`+ graviton + sm3`'s OWN 3 new 7D gauge bosons!** | `8,830.0` | **`43.239`** | `(1.054, 0.859, 1.104)` | `-1.2096` | YES |
| Force whole (no $\mathbb{Z}_2$ sign) | `31,033.7` | `7.003` | `(1.000, 1.000, 1.000)` | `-1.0001` | YES |

*(Why did `sm3`'s own 3 new 7D gauge bosons hurt stability? Each has `5` physical d.o.f. (`+15` to shift), half-turn trace `+1`, mirror trace `+3`. Summing over the 3 signs $\chi_1, \chi_2, \chi_3$ on each axis $j$ gives $\sum_i \chi_i(g_j) = 1 - 1 - 1 = -1$, subtracting `-1` from `h_j` and `-3` from `m_j` on every axis — lowering $P$ by `19.4%` while leaving the asymmetric `SU(5)` mirror term unchanged, so $F_{\text{crit}} / P$ jumps from `50.88` to **`60.65`**!)*

---

## 2. Question (2): Exact 3D Mountain-Pass Rims & Metastability (Anisotropic Collapse & Decompactification)

Solving $\nabla V(x_{\text{rim}}) = 0$ in full 3D $(\ln L_1, \ln L_2, \ln L_3)$-space (filtering strictly for index-1 mountain-pass saddles) reveals **two** low escape rims around the valley:

| $F / P$ | Valley $L_* = (L_1, L_2, L_3)$ | Lowest Inward Rim ($L_2 \to 0$ saddle): $L_{\text{rim}} / L_*$ | Inward $V_{\text{rim}} / F$ ($V_{\text{rim}} / P$) | Outward Decompact. Rim ($L \to \infty$): $L_{\text{rim}} / L_*$ | Outward $V_{\text{rim}} / F$ ($V_{\text{rim}} / P$) | Lowest Escape Channel |
|---:|---|---|---:|---|---:|---|
| **`56`** | `(1.037, 0.895, 1.078)` | `(1.01, 0.87, 1.03)` (`13%` squeeze!) | **`0.00151`** (`0.086 P`) | `(1.47, 1.66, 1.42)` | `0.0322` (`1.83 P`) | **Anisotropic $L_2 \to 0$** |
| **`60`** | `(1.031, 0.909, 1.067)` | `(1.02, 0.82, 1.05)` (`18%` squeeze!) | **`0.00483`** (`0.292 P`) | `(1.47, 1.63, 1.43)` | `0.0335` (`2.03 P`) | **Anisotropic $L_2 \to 0$** |
| **`70`** | `(1.023, 0.930, 1.052)` | `(1.05, 0.74, 1.10)` (`26%` squeeze!) | **`0.01870`** (`1.316 P`) | `(1.47, 1.59, 1.44)` | `0.0352` (`2.48 P`) | **Anisotropic $L_2 \to 0$** |
| **`100`** | `(1.013, 0.957, 1.032)` | `(1.23, 0.63, 1.35)` (`37%` squeeze!) | `0.07259` (`7.274 P`) | `(1.48, 1.54, 1.46)` | **`0.0374`** (`3.74 P`) | **Decompact. $L \to \infty$** |
| **`200`** | `(1.005, 0.981, 1.014)` | *(higher)* | *(higher)* | `(1.48, 1.51, 1.48)` | **`0.0390`** (`7.81 P`) | **Decompact. $L \to \infty$** |
| **`1000`** | `(1.001, 0.996, 1.003)` | *(higher)* | *(higher)* | `(1.49, 1.49, 1.49)` | **`0.0400`** (`40.04 P`) | **Decompact. $L \to \infty$** |

- **Direct barrier comparison at `F = 100 P`:**
  - Naive 1D uniform inward collapse ($L_i \to 0$): $L_{\text{rim}} = 0.309\, L_*$, $V_{\text{rim}} = 520.2\, F$ (`52,129 P`).
  - **True 3D anisotropic $L_2 \to 0$ collapse saddle:** $L_2 = 0.626\, L_{2*}$, **$V_{\text{rim}} = 0.0726\, F$ (`7.27 P`)** — **`7,167x` LOWER** than uniform collapse!
  - **Outward decompactification ($L \to \infty$) saddle:** $L_{\text{rim}} = 1.49\, L_*$, **$V_{\text{rim}} = 0.0374\, F$ (`3.74 P`)**, permanently capped at **`0.0403 F`** ($u = 0.6725$ of $\frac{1}{3} u^3 - \frac{4}{3} u^6 + u^7$) for arbitrarily large $F$!

---

## 3. Question (3): Exact Matter Spectrum on $G_6$ When Matter Feels the Flux

If matter carries $TM^3 = \mathbb{R}_{\chi_1} \oplus \mathbb{R}_{\chi_2} \oplus \mathbb{R}_{\chi_3}$ and feels a single flux $F^{(1)} = (2\pi n / (L_2 L_3))\, dy \wedge dz$ along $J_1 \in \mathfrak{so}(3)$, Family 1 ($\chi_1, J_1 = 0$) stays neutral (`(0, 1)`, net `-1`), while Families 2 & 3 ($\chi_2 \oplus \chi_3, J_1 = \pm 1$) form a charged $\mathrm{O}(2)$ doublet swapped by $g_2, g_3$.

Constructing the exact orthonormal Jacobi theta-function LLL basis $\psi_k(y, z)$ ($k = 0, \dots, n-1$, orthonormality `< 1e-10`) and the exact unitary matrices $M_{R_0}$ ($T$) and $M_{R_1}$ ($g_1$, including the magnetic gauge phase $e^{+i\pi n z}$, `[M_R0, M_R1] < 1e-10`), and including **both** exact zero-mode branches of $D_A = d_A + d_A^*$ on $\Omega^*(T^2_{23}; L_{+n})$ — Branch 1 ($\Omega^0 \oplus \Omega^2$: $\psi_k (1 + i\,\mathrm{vol}_2)$ from $d_A^2 + (d_A^*)^2 = \pm B$ canceling $+B$, $g_1 = -M_{R_1}$) and Branch 2 ($\Omega^{1,0}$: $\psi_k (dy + i\,dz)$, $g_1 = +M_{R_1}$):

| Flux $n$ on $T^2_{23}$ | Valid on $G_6$? | Branch 1 `(L, R)` | Branch 2 `(L, R)` | Doublet `(L, R)` | Total w/ Fam 1: `(N_L, N_R)` | Net & Extra Pairs |
|---:|:---|---:|---:|---:|---:|---|
| `0` | YES (flat) | `--` | `--` | `(0, 2)` | **`(0, 3)`** | `3` net, `0` pairs |
| **`1`** | **NO (OBSTRUCTED)** | `R1_err = 1.00` | — | — | — | **Forbidden by half-turn $g_1$!** |
| `2` ($m=1$) | YES ($n = 2m$) | `(0, 1)` | `(0, 1)` | `(0, 2)` | **`(0, 3)`** | `3` net, `0` pairs *(1 face only; $W^\pm$ tachyonic!)* |
| **`3`** | **NO (OBSTRUCTED)** | `R1_err = 0.39` | — | — | — | **Forbidden by half-turn $g_1$!** |
| **`4`** ($m=2$) | YES ($n = 2m$) | `(0, 1)` | `(1, 2)` | `(1, 3)` | **`(1, 4)`** | **`3` net + `1` vector-like pair!** |
| **`6`** ($m=3$) | YES ($n = 2m$) | `(1, 2)` | `(1, 2)` | `(2, 4)` | **`(2, 5)`** | **`3` net + `2` vector-like pairs!** |
| **`8`** ($m=4$) | YES ($n = 2m$) | `(1, 2)` | `(2, 3)` | `(3, 5)` | **`(3, 6)`** | **`3` net + `3` vector-like pairs!** |

- **Closed-form theorem:** For every $G_6$-allowed even flux $n = 2m$ ($m \ge 1$) on one face, $(N_L, N_R) = (m - 1, m + 2)$: the net chiral index stays `-3`, while **$(m - 1) = (n/2 - 1)$ extra vector-like pairs** appear for every $n \ge 4$! And turning on all three $\mathrm{SO}(3)$ fluxes simultaneously violates classical Yang–Mills ($[A_i, F^{ij}] \neq 0$), while even $n = 2$ on one face cannot hold three ticks and has a $W^\pm$ Nielsen–Olesen tachyon.

---

## 4. Files & Reproducibility (All Strictly Under `relays/m209_three_ticks_held_audit/`, `0 of 19`)

- [`EXPECT_M209.md`](./EXPECT_M209.md) — Cold pre-registration committed at `81961aa14` before fetching `0978e65ac` or reading `sm3`.
- [`m209_audit_potential_and_rim.py`](./m209_audit_potential_and_rim.py) / [`m209_potential_rim_run.txt`](./m209_potential_rim_run.txt) — Independent 1-loop $G_6$ Casimir recomputation, omitted 3-gauge-field 1-loop threshold (`50.88 P -> 60.65 P`), and exact 3D mountain-pass saddle-point rim heights (exit `0`).
- [`m209_audit_field_and_matter.py`](./m209_audit_field_and_matter.py) / [`m209_field_matter_run.txt`](./m209_field_matter_run.txt) — Exact $T$-parity catch-22, non-Abelian $\mathrm{SO}(3)$ Yang–Mills & Nielsen–Olesen tachyon check, and exact Jacobi-theta Landau zero-mode spectrum on $G_6$ (exit `0`).

0 of 19.
