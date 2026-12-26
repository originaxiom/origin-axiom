# Card M174 (Strict, `P-964`): Do the Three Lengths Come to Rest?

**Seat:** `agy-002` (`fam3-v1-high-03`, branch `agy-002/verify`)  
**Date:** 2026-12-26  
**Target Audited:** `sm3/banking @ 299fb39c6` (`relays/sm3_bank/M67/REPORT.md`) against `origin/main @ 75530d053` (`docs/THE_ARGUMENT.md`, `B2066`, `B2080`, `B2098`, `B2101`)  
**Pre-Registration (Strictly Unread):** `relays/m174_three_lengths_casimir_audit/EXPECT_M174.md` (committed at `9f46b2b35` before fetching `sm3/banking`)  
**Producer Script & Output:** `relays/m174_three_lengths_casimir_audit/m174_casimir_audit.py` → `m174_run.txt` (direct Epstein/image sum + Ewald/KK cross-check + multi-start Nelder–Mead)  
**Cold-Room Zero-Trust Referee:** `relays/m174_three_lengths_casimir_audit/referee_audit_m174.py` → `referee_audit_m174_run.txt` (**0 violations**, zero imports from producer; disjoint $C^\infty$ Gauss–Legendre Jacobi-theta heat-kernel quadrature + explicit `Pbca` representation matrices + Haar basis-scrambling `< 2.5e-15`)  
**Data Policy:** Strictly **0 of 19** (letters and pure numbers only; zero empirical numbers anywhere).

---

## Executive Verdict (Q1–Q5)

1. **Q1 (`768` & `120`, exact traces, 1-loop Casimir cost):** **CONFIRMED EXACT** for `THE_ARGUMENT.md`'s own list (`24` $\mathrm{SU}(5)$ gauge bosons $\times 5 = 120$ real bosonic states; `1` Majorana bulk matter field $\Omega^\bullet(M_3) \otimes \mathbb{R}^3 \otimes \Lambda^\bullet(\mathbb{C}^5) = 8 \times 3 \times 32 = 768$ real fermionic states $= 3 \times 256$, which divides by $|D_{2h}| = 8$ to `96` real $= 48$ Weyl $= 3$ full `16`-Weyl families). All `sm3` equal-length benchmarks match to every digit (`7.4670`, `242.37`, `417.44`, `-31,033.7`, `-7,118.8`) across both Epstein summation and disjoint Jacobi-theta heat-kernel quadrature (`rel_err <= 8.7e-8`).
2. **Q2 (No bottom & no valley on the bare list):** **CONFIRMED.** Overall volume is homogeneous of degree `-4` ($V(\lambda L) = \lambda^{-4} V(L)$, `rel_err = 1.8e-17`) and cannot rest. At fixed volume $L_1 L_2 L_3 = 1$, `THE_ARGUMENT.md`'s bare list (3 copies + 24 gauge, parted or whole, with or without 7D graviton) has **neither a global bottom nor any local valley on the way**, collapsing along $L_3 \to \infty$ with exact short-axis ratio $r^* = L_1 / L_2 = 5.3811$ (`sm3: 5.4`). Every `sm3` threshold is confirmed (`12` copies runaway vs `13` copies bottom at `(0.9423, 0.7298, 1.4540)`; `13` + grav runaway vs `14` + grav bottom at `(0.9086, 0.7023, 1.5672)`; no-mirror $G_6$ bottom at `(0.9079, 1.0495, 1.0495)`).
3. **Q3 (Third thing already on the list and left out by `sm3`):** **`B2101`'s `65` scalars** ($\bar{\mathbf{5}} \oplus \mathbf{45} \oplus \overline{\mathbf{15}}$: `33` untwisted on the volume + `32` twisted on one step) are **already on the record's list** and were left out by `sm3` — **AND they split into a razor-sharp 7D form-degree fork:**
   - **Lift 1 (`65` 7D $T$-odd volume scalars / pseudoscalars $\Omega^3$, `130` real states):** **GLOBALLY HOLDS ALL THREE LENGTHS AT FIXED VOLUME** without needing `13` copies or dropping mirrors! Because each $\Omega^3$ scalar has trace **`-1` on mirrors $M_i$**, they **push** on $M_1$ (`+130` vs gauge `-72` $\Rightarrow$ net $M_1 = +58 > 0$), stabilizing at **`L* = (0.5409, 1.4356, 1.2877)`** (`V*/C = -57,274.1`, positive-definite Hessian), **still stabilized with 7D gravity** at **`(0.4670, 2.8565, 0.7497)`**, and even the `33` untwisted volume scalars alone stabilize all three lengths (`(0.9529, 0.6137, 1.7102)` without gravity; `(0.4733, 0.3468, 6.0921)` with gravity). **Bonus:** this also **reverses `B2066` §4** — at equal lengths `(1, 1, 1)` whole $\mathrm{SU}(5)$ (`-9,245`) beats parted `3+2` (`-270`), whereas once the three lengths relax at fixed volume, **parted `3+2` (`-57,274`) beats whole $\mathrm{SU}(5)$ (`-9,245` at `(1, 1, 1)`) by `6.20x`!** *(Caveat: $V^* < 0$ still pulls overall volume shut.)*
   - **Lift 2 (`33` on $\Omega^3$ + `32` on full 7D $\Omega^1$, `258` real states) & Lift 3 (`65` on full 7D odd forms $\Omega^1 \oplus \Omega^3$, `520` real states — literal `B2101` Theorem 1):** **FAIL TO HOLD (UNBOUNDED RUNAWAY)!** Because $\operatorname{tr}_{\Omega^1}(M_i) = +1$ cancels $\operatorname{tr}_{\Omega^3}(M_i) = -1$ ($\operatorname{tr}_{\Omega^1 \oplus \Omega^3}(R_i) = \operatorname{tr}_{\Omega^1 \oplus \Omega^3}(M_i) = 0$ identically), Lift 2 leaves $M_1 = -70$ and Lift 3 leaves $M_1 = -72$ while slashing the shift push from `+648` to `+128` — making the runaway worse.
   - *(Bonus metastable-valley phenomenon: for intermediate $\Omega^3$ counts with gravity, `N_sc = 30..32`, a true local valley with positive-definite Hessian DOES appear at finite lengths even while $L_3 \to \infty$ remains globally unbounded, crossing to a global bottom at `N_sc = 33`.)*
4. **Q4 (Does a bulk value, point terms, or $\mathbb{Z}_2$-twisted waves hear a ratio?):**
   - **Bulk constant value (VEV / mass $m$):** **YES** — hears both ratios and volume via massive heat-kernel / Bessel-$K_\nu(md)$ weights (breaking homogeneity). A continuous constant gauge Wilson line $A_i$ is forbidden by $T: A_i \to -A_i$ (only discrete $\mathbb{Z}_2$ holonomies survive), whereas a $\mathbb{Z}_2$-twisted magnetic flux $F_{23}$ is `Pbca`-invariant and hears ratios classically ($\propto L_1 / (L_2 L_3)$).
   - **Terms at the two special points ($x_0, x_1$):** Pure constant tensions ($\Lambda_0 + \Lambda_1$) hear **NO** ratio (confirming `sm3` for constants). **HOWEVER, `sm3`'s blanket claim (*"No other term can stop it, as long as it is a term at a place... such a term hears the volume and the two points, and no ratio"*) is TOO STRONG:** bilinear point-localized mass/kinetic terms couple across the bulk via the inter-point propagator $G(x_0 - x_1)$, which varies by **`144x`** at fixed volume (`19.919` at `(1,1,1)` $\to$ `8.584` at `(2, 0.5, 1)` $\to$ `2.203` at `(0.5, 0.5, 4)` $\to$ `0.1385` at `(0.25, 0.25, 16)`) and **directly hears the ratios**.
   - **Waves twisted by the $\mathbb{Z}_2$ sign (`B2087`):** The `12` twisted gauge bosons **strongly hear the ratios and break $S_3$** (`(V_part - V_whole)/C_SHIFT` varies from `+23,915` at `(1,1,1)` to `+127,275` at `(2, 0.707, 0.707)` and `+159,349` at `(0.707, 2, 0.707)`). Free twisted matter waves are blind to the $\mathbb{Z}_2$ sign (`tr = 0` on all 7 non-identity cosets), yet still hear ratios via pure lattice shifts `'1'`.
5. **Q5 (What is put in that `sm3`'s page does not say):** Six explicit hidden assumptions catalogued below (zeta/dimensional subtraction of $\Lambda_7 \mathcal{V}$ and point tensions; orthogonal metric fixed by `Pbca`'s $D_{2h}$ point group; omission of `B2101`'s `65` scalars; periodic $T^3$ spin structure out of `8`; holding overall volume fixed while 7D Einstein–Hilbert on flat `Pbca` has $R = 0$ and 1-loop 7D Yang–Mills hits strong coupling $g_7^2 / L_{\text{short}}^3 \gtrsim 1$ before $L_2 \to 0$; flat 4D Minkowski vs AdS$_4$ curvature switch in `sm3` §4).

---

## Q1. Rebuilding the 1-Loop Casimir Cost & Auditing the `768` and `120` Counts

### Space Group `Pbca` ($G_6 = P2_1 2_1 2_1$ Extended by $T = -I$)
Acting on $\mathbb{R}^3 / \mathbb{Z}^3$ with orthogonal lengths $(L_1, L_2, L_3)$, the order-`8` point quotient is $D_{2h} = \{1, R_1, R_2, R_3, T, M_1, M_2, M_3\}$:
- **Shifts (`1`):** full 3D lattice $\mathbb{Z}^3 \setminus \{0\}$.
- **Screw half-turns (`R_1, R_2, R_3`):** free (`0` fixed points), half-shifted along axis $L_i$ (`R1: (x+1/2, -y+1/2, -z)`, cyclic).
- **Glide mirrors (`M_1, M_2, M_3`):** free (`0` fixed points), reflecting one axis and half-shifting the next (`M1 = T R1: (-x+1/2, y+1/2, z)` has `L_half = L_2`, `L_int = L_3`; cyclic).
- **Inversion (`T = -I`):** `8` fixed points in $T^3$ forming **`2` `Pbca`-orbits of size `4`** (the two special points $x_0 = (0,0,0)$ and $x_1 = (L_1/2, L_2/2, L_3/2)$); heat kernel $K_3(T; t) = 1$ is independent of $(L_1, L_2, L_3)$ and drops out in zeta regularization.

### Exact Representation Traces (Computed from Explicit Matrices, Haar Scrambling Error $\le 2.44 \times 10^{-15}$)

| Field Sector | Real On-Shell d.o.f. | `1` | `R1` | `R2` | `R3` | `T` | `M1` | `M2` | `M3` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Single 7D massless gauge boson ($2_{\text{4D}} \oplus 3_{\text{int}}$) | `5` | `5` | `1` | `1` | `1` | `-1` | `3` | `3` | `3` |
| `24` $\mathrm{SU}(5)$ gauge bosons (**whole**) | **`120`** | `120` | `24` | `24` | `24` | `-24` | `72` | `72` | `72` |
| `24` $\mathrm{SU}(5)$ gauge bosons (**parted `3+2`**) | **`120`** | `120` | `24` | `0` | `0` | `-24` | `72` | `0` | `0` |
| 7D massless graviton ($2 \oplus 6 \oplus 6$ TT) | `14` | `14` | `2` | `2` | `2` | `2` | `6` | `6` | `6` |
| Matter (`THE_ARGUMENT`, whole or parted, $\pm \gamma_5$) | **`768`** | `768` | `0` | `0` | `0` | `0` | `0` | `0` | `0` |
| `B2101` Lift 1: `65` $\Omega^3$ ($33$ untw + $32$ tw, parted) | `130` | `130` | `130` | `2` | `2` | `-130` | `-130` | `-2` | `-2` |
| `B2101` Lift 2: `33` $\Omega^3$ + `32` $\Omega^1$ (parted) | `258` | `258` | `2` | `130` | `130` | `-258` | `-2` | `-130` | `-130` |
| `B2101` Lift 3: `65` $\Omega^1 \oplus \Omega^3$ (parted) | `520` | `520` | `0` | `0` | `0` | `-520` | `0` | `0` | `0` |

**Audit of "`768` states of matter and `120` of force":**
- **`120` of force is exact** for the `24` 7D massless $\mathrm{SU}(5)$ gauge bosons (`24 * 5 = 120` real bosonic states). Under the `3+2` $\mathbb{Z}_2$ record sign (`+1` on `1, R1, T, M1`; `-1` on `R2, R3, M2, M3`), the `12` unbroken and `12` broken bosons cancel on `R2, R3, M2, M3` (`12 - 12 = 0`) and add on `1, R1, T, M1`.
- **`768` of matter is exact** for `THE_ARGUMENT.md`'s single 7D Majorana field $\Omega^\bullet(M_3) \otimes \mathbb{R}^3 \otimes \Lambda^\bullet(\mathbb{C}^5)$ (`8 * 3 * 32 = 768` real on-shell fermionic states, i.e., `256` per copy $\times 3$ copies). Dividing by $|D_{2h}| = 8$ gives `768 / 8 = 96` real $= 48$ Weyl states $= 3$ complete `16`-Weyl generations. All 7 non-identity traces vanish identically (`0`) because $\operatorname{tr}_{\Lambda^\bullet(\mathbb{C}^5)}(T) = (1 - 1)^5 = 0$ and $\operatorname{tr}_{\Omega^\bullet(M_3)}(R_i) = \operatorname{tr}_{\Omega^\bullet(M_3)}(M_i) = 0$.

### Exact 1-Loop 4D Potential Density & Two-Method Cross-Check
With $C_{\text{shift}} = \Gamma(7/2)/\pi^{7/2}$, $C_{\text{mir}} = \Gamma(3)/\pi^3 = \frac{16}{15} C_{\text{shift}}$, $C_{\text{rot}} = \Gamma(5/2)/\pi^{5/2}$:
$$V_4(L_1, L_2, L_3) = \frac{1}{16} \sum_{g \in D_{2h} \setminus \{T\}} c_g\, E_g(L_1, L_2, L_3),$$
where $c_g = +t_g^{(F)} - t_g^{(B)}$ (positive pushes, negative pulls) and:
- $E_1 = C_{\text{shift}} (L_1 L_2 L_3) \sum_{n \neq 0} (n_1^2 L_1^2 + n_2^2 L_2^2 + n_3^2 L_3^2)^{-7/2}$,
- $E_{M_1} = C_{\text{mir}} (L_2 L_3) \sum_{n_2, n_3} ((n_2 + \tfrac{1}{2})^2 L_2^2 + n_3^2 L_3^2)^{-3}$ (cyclic for $M_2, M_3$),
- $E_{R_i} = C_{\text{rot}} \cdot 62\zeta(5)\, L_i^{-4}$.

**Independent cross-check (Method A Epstein sum vs Method B Ewald/KK vs Referee Gauss–Legendre Jacobi-theta quadrature):**
- At `(1, 1, 1)` and `(1.3, 0.8, 0.9615)`: 3D shift agrees to `rel_err <= 8.7e-8`, 2D mirror agrees to `rel_err <= 6.2e-10`, homogeneity $V(\lambda L) = \lambda^{-4} V(L)$ holds to `1.78e-17`.
- **Equal-length benchmarks (normalized by $C_{\text{shift}}$, exact match to `sm3` / `B2066`):**
  - `E_shift / C_shift = 7.4671` (`sm3: 7.47`)
  - `3 * E_rot / C_shift = 242.37` (`sm3: 242`)
  - `3 * E_mir / C_shift = 417.44` (`sm3: 417`)
  - `V_whole / C_shift = -31,033.7` (`sm3: -31,034`)
  - `V_part / C_shift = -7,118.8` (`sm3: -7,119`)

---

## Q2. Is There No Bottom at One Volume? And No Valley on the Way?

1. **Overall volume $\mathcal{V} = L_1 L_2 L_3$:** Strictly homogeneous of degree `-4` ($V(\lambda L) = \lambda^{-4} V(L)$). No stationary point exists in $\mathcal{V}$ for any massless spectrum.
2. **Fixed volume $L_1 L_2 L_3 = 1$ (bare list: 3 copies + 24 gauge):**
   - **Analytical runaway ($L_3 \to \infty$, $L_1 L_2 = 1/L_3$, $r = L_1 / L_2$):** The leading $L_3^{7/2}$ asymptote is controlled by the ratio $b / a$ of mirror pull $b = |c_{M_1}| \frac{16}{15} 126\zeta(6)$ to shift push $a = c_1 \cdot 2\zeta(7)$. For `3` copies parted (`c_1 = 648`, `c_{M1} = -72`): $a = 1306.82$, $b = 9844.63$, ratio **`b / a = 7.533`** (far above the critical boundedness threshold $\min_{r>0}(r + r^{-6}) = \frac{7}{6}\cdot 6^{1/7} \approx 1.507$, refined slightly upward by 2D cross-terms). Minimizing over $r = L_1 / L_2$ yields the exact runaway aspect ratio **`r* = L_1 / L_2 = 5.3811`** (`sm3: 5.4 : 1`), confirmed identically by both Producer and Referee.
   - **No valley on the way:** Exhaustive `[-2.6, 2.6]^2` grid scans + multi-start Nelder–Mead (Producer) and $C^\infty$ Jacobi-theta multi-start optimization (Referee) confirm **ZERO local valleys** for 3 copies parted (way 1 or way 2), 3 copies whole $\mathrm{SU}(5)$, and 3 copies parted + 7D graviton.
3. **Exact verification of `sm3`'s stabilization thresholds:**

| Model (Fixed Volume $L_1 L_2 L_3 = 1$) | Producer Status & $L^*$ | Referee ($C^\infty$ Theta) $L^*$ & $V^*/C_{\text{shift}}$ | `sm3` Report |
|---|---|---|---|
| `3` copies, parted (or whole, or + grav) | `UNBOUNDED_NO_VALLEY` | `UNBOUNDED_NO_VALLEY` | Runaway (`5.4:1`) |
| `3` copies, **NO mirrors ($G_6$)** | `(0.908, 1.049, 1.049)` | `(0.9079, 1.0495, 1.0495)`, `+2,497.3` | `(0.91, 1.05, 1.05)` |
| `12` copies, parted | `UNBOUNDED_NO_VALLEY` | `UNBOUNDED_NO_VALLEY` | Runaway |
| **`13` copies, parted** | `(0.942, 0.730, 1.454)` | `(0.9423, 0.7298, 1.4540)`, `+2,923.1` | `(0.94, 0.73, 1.45)` |
| `13` copies, parted + grav | `UNBOUNDED_NO_VALLEY` | `UNBOUNDED_NO_VALLEY` | Runaway |
| **`14` copies, parted + grav** | `(0.909, 0.702, 1.567)` | `(0.9086, 0.7023, 1.5672)`, `+840.4` | `14` copies |

---

## Q3. What Would Hold Them? The Third Thing Already on the Record's List (`B2101`'s `65` Scalars)

While `THE_ARGUMENT.md` holds no scalar on its minimal list, **`B2101`** (*"what has room in matter's own law"*) puts **`65` complex scalars** ($\bar{\mathbf{5}} \oplus \mathbf{45} \oplus \overline{\mathbf{15}}$: `33` untwisted on the volume $\Omega^3$ + `32` twisted on one step $\Omega^1$) directly on the record's list — **left out by `sm3`**.

Because `B2101` Theorem 1 places scalars on **odd-degree forms** ($w \in \Omega^{\text{odd}}(M_3)$, which are $T$-odd), **whether they hold the three lengths splits sharply on which 7D bulk multiplet lifts the `65` 4D scalars:**

| `B2101` 7D Lift / Control (3 Copies + 24 Gauge) | Net `(shift, M1)` | Global Status (Producer = Referee) | Equilibrium $L^*$ | $V^*/C_{\text{shift}}$ |
|---|---:|---|---|---:|
| **Lift 1:** `65` $\Omega^3$ (`130` real, **parted `3+2`**) | `(+518, +58)` | **`GLOBAL_BOTTOM`** | **`(0.5409, 1.4356, 1.2877)`** | **`-57,274.1`** |
| **Lift 1 + grav:** `65` $\Omega^3$ + `14` grav (parted) | `(+504, +52)` | **`GLOBAL_BOTTOM`** | **`(0.4670, 2.8565, 0.7497)`** | **`-114,370.9`** |
| **Lift 1 whole:** `65` $\Omega^3$ (**whole $\mathrm{SU}(5)$**) | `(+518, +58)` | **`GLOBAL_BOTTOM`** | **`(1.0000, 1.0000, 1.0000)`** | **`-9,245.0`** |
| **Lift 1b:** `33` untwisted $\Omega^3$ ONLY (`66` real) | `(+582, -6)` | **`GLOBAL_BOTTOM`** | **`(0.9529, 0.6137, 1.7102)`** | **`-15,847.4`** |
| **Lift 1b + grav:** `33` untwisted $\Omega^3$ + grav | `(+568, -12)` | **`GLOBAL_BOTTOM`** | **`(0.4733, 0.3468, 6.0921)`** | **`-171,328.8`** |
| Threshold scan (no grav): `N_sc = 29` vs **`30`** | `(-14)` vs `(-12)` | `UNBOUNDED` $\to$ **`GLOBAL_BOTTOM`** | `(0.6150, 0.5481, 2.9662)` | `-20,283.7` |
| Threshold scan (+ grav): `N_sc = 30..32` vs **`33`** | `(-18..-14)` vs `(-12)` | **`METASTABLE_VALLEY`** $\to$ **`GLOBAL_BOTTOM`** | `(0.5344, 0.4484, 4.1729)` | `-44,986.2` |
| **Lift 2:** `33` $\Omega^3$ + `32` full 7D $\Omega^1$ (`258` real) | `(+390, -70)` | **`UNBOUNDED_NO_VALLEY`** | Runaway (`asymp = -2.8e10`) | $-\infty$ |
| **Lift 3:** `65` full 7D $\Omega^1 \oplus \Omega^3$ (`520` real) | `(+128, -72)` | **`UNBOUNDED_NO_VALLEY`** | Runaway (`asymp = -4.4e10`) | $-\infty$ |
| Control: `33` $T$-odd + `32` $T$-even (`130` real) | `(+518, -70)` | **`UNBOUNDED_NO_VALLEY`** | Runaway (`asymp = -3.9e10`) | $-\infty$ |

**Three key mathematical takeaways for Q3:**
1. **Why Lift 1 works (and why `5` scalars of $\bar{\mathbf{5}}$ alone fail):** Each 7D $T$-odd volume scalar ($\Omega^3$) has $\operatorname{tr}_{\Omega^3}(M_i) = -1$ (opposite to gauge bosons' `+3`), so it **pushes** on the mirror. A single $\bar{\mathbf{5}}$ (`N_sc = 5`) is far below threshold (`N_sc >= 30` without gravity; `N_sc >= 33` with gravity), whereas `B2101`'s `33` volume scalars alone — and all `65` in Lift 1 — **globally stabilize all three lengths** at three distinct values even with 7D gravity included.
2. **Why Lift 2 & Lift 3 fail:** On a 3-manifold, a full 7D 1-form $\Omega^1$ has $\operatorname{tr}_{\Omega^1}(M_i) = +1$, which **exactly cancels** $\operatorname{tr}_{\Omega^3}(M_i) = -1$! Hence $\operatorname{tr}_{\Omega^1 \oplus \Omega^3}(R_i) = \operatorname{tr}_{\Omega^1 \oplus \Omega^3}(M_i) = 0$ identically: full odd-form scalars drop out of all mirrors and rotations while weakening the shift push (`+648 -> +128`), making the runaway worse. (And in Lift 2, `32` $\Omega^1$ pull `-64` on $M_1$, cancelling `33` $\Omega^3$'s `+66` push down to `+2`, leaving net $M_1 = -70$.) Thus **whether `B2101`'s scalars hold the three lengths is decided by whether the `32` twisted scalars live as 7D 3-forms/pseudoscalars (YES) or full 3-component 7D 1-forms (NO).**
3. **Reversal of `B2066` §4 (and sign of $V^*$):** In Lift 1, at equal lengths `(1, 1, 1)` whole $\mathrm{SU}(5)$ (`-9,245.0`) still beats parted `3+2` (`-269.6`), matching `B2066` §4; **however, once the three lengths relax at fixed volume, parted `3+2` drops to `-57,274.1`, beating whole $\mathrm{SU}(5)$ (`-9,245.0`) by `6.20x`!** Note also that $V^* < 0$ in Lift 1 (pulling overall volume shut), opposite to `13` copies where $V^* > 0$ (pushing overall volume open).

---

## Q4. Do a Bulk Value, Point Terms, or $\mathbb{Z}_2$-Twisted Waves Hear a Ratio?

1. **A field with a constant value along the history (VEV / bulk mass $m$):** **YES — hears BOTH ratios and volume.**
   - A bulk mass $m > 0$ replaces power-law sums by exponentially damped Bessel-$K_\nu(md)$ / massive heat-kernel weights, breaking $\lambda^{-4}$ homogeneity and coupling directly to $m L_i$. For example, giving mass $m = 3$ to the `12` broken bosons shifts $V_{12}/C_{\text{shift}}$ across $L_1/L_2 = (0.5, 1.0, 2.0)$ at fixed $\mathcal{V}=1, L_3=1$ from `(+37,958, +5,531, -17,161)` at $m=0$ to **`(+33,284.64, +4,345.08, -15,713.89)`** (exact agreement between Producer Bessel-$K$ and Referee heat-kernel quadrature).
   - **Gauge subtlety:** A continuous constant gauge Wilson line $A_i$ is **forbidden** on `Pbca` because $T: A_i \to -A_i$ leaves no non-zero fixed vector (only discrete $\mathbb{Z}_2$ holonomies survive). By contrast, a **$\mathbb{Z}_2$-twisted magnetic flux $F_{23}$** in the `12`-sector ($\mathrm{d}x_2 \wedge \mathrm{d}x_3$ multiplied by the $\mathbb{Z}_2$ sign `s2`) is **strictly `Pbca`-invariant** (verified on all `8/8` group elements!) and hears ratios classically via $\int F_{23}^2 \propto N^2 L_1 / (L_2 L_3)$.
2. **Terms at the two special points ($x_0 = (0,0,0)$ and $x_1 = (L_1/2, L_2/2, L_3/2)$):** **SPLIT VERDICT — `sm3`'s blanket statement is too strong.**
   - Purely local **constant tensions** ($\Lambda_0 + \Lambda_1$) are strictly independent of $(L_1, L_2, L_3)$ and hear **NO ratio** (confirming `sm3` for constant terms).
   - **HOWEVER**, point-localized **quadratic (mass or kinetic) terms** at $x_0$ and $x_1$ communicate across the bulk through the 7D propagator exchange $G(x_0 - x_1) = \sum_{n \in \mathbb{Z}^3} ((n_1+\tfrac{1}{2})^2 L_1^2 + (n_2+\tfrac{1}{2})^2 L_2^2 + (n_3+\tfrac{1}{2})^2 L_3^2)^{-5/2}$. Exact `theta2/theta4` heat-kernel quadrature (Referee — which also caught a finite-box tail in the Producer's `range(-8, 9)` sum at extreme aspect ratio!) gives at fixed volume $\mathcal{V} = 1$:
     - `(1, 1, 1)` $\to$ **`19.918757`**
     - `(2, 0.5, 1)` $\to$ **`8.584036`**
     - `(0.5, 0.5, 4)` $\to$ **`2.202884`**
     - `(0.25, 0.25, 16)` $\to$ **`0.138540`** (`144x` drop!)
     Thus `sm3`'s blanket claim (*"No other term can stop it, as long as it is a term at a place... such a term hears the volume and the two points, and no ratio"*) holds **only for 0-point constant tensions**, NOT for general point-localized operators (which modify KK quantization and generate inter-point Casimir exchange that directly hears the ratios).
3. **Waves twisted by the $\mathbb{Z}_2$ sign (`B2087`):** **YES for force; blind to the sign (yet ratio-hearing) for free matter.**
   - The `12` twisted gauge bosons break $S_3$ symmetry among $(L_1, L_2, L_3)$ and strongly hear the ratios: `(V_part - V_whole)/C_shift` takes values **`+23,914.91`** at `(1,1,1)`, **`+127,275.47`** at `(2, 0.7071, 0.7071)`, **`+159,349.12`** at `(0.7071, 2, 0.7071)`, and **`+48,320.00`** at `(0.7071, 0.7071, 2)`.
   - Twisted free matter waves are blind to the $\mathbb{Z}_2$ sign ($\operatorname{tr}(R_i) = \operatorname{tr}(M_i) = \operatorname{tr}(T) = 0$, `B2066` §2), yet still hear ratios $L_1 : L_2 : L_3$ via pure lattice shifts `'1'`.

---

## Q5. What Is Put In That `sm3`'s Page Does Not Say

1. **Zeta / dimensional regularization discarding $\Lambda_7 \mathcal{V}$ and localized tensions:** The UV-divergent bulk cosmological constant $\Lambda_7 L_1 L_2 L_3$ and point tensions $\Lambda_0, \Lambda_1$ are silently dropped before evaluating the finite Casimir part.
2. **Orthogonal rectangular metric (no shear angles):** `sm3` works only with $(L_1, L_2, L_3)$. In fact, `Pbca`'s $D_{2h}$ point group **forbids** off-diagonal metric shears ($g_{ij} = 0$ for $i \neq j$), so rectangularity is actually forced by `Pbca` — a geometric fact worth stating explicitly.
3. **Omission of `B2101`'s `65` scalars (and their 7D form-degree ambiguity):** `sm3` evaluates only `THE_ARGUMENT.md`'s minimal matter + force list, omitting `B2101`'s `65` scalars whose 7D lift (`Omega^3` vs `Omega^1 (+) Omega^3`) flips the fixed-volume verdict completely.
4. **Periodic $T^3$ spin structure chosen out of `8`:** Consistent with keeping the zero modes of `THE_ARGUMENT.md` / `B2066`, though $T^3$ admits `8` spin structures (`7` antiperiodic twists flip the shift sign and would alter the Casimir wall).
5. **Fixed overall volume & breakdown of 1-loop 7D Yang–Mills before collapse:** On flat `Pbca`, classical 7D Einstein–Hilbert gravity has $R = 0$ and gives no tree-level potential for volume or ratios; holding $\mathcal{V} = 1$ is imposed externally. Moreover, 7D Yang–Mills is non-renormalizable, so the 1-loop runaway breaks down into strong coupling when $g_7^2 / L_{\text{short}}^3 \gtrsim 1$ long before $L_2 \to 0$.
6. **Flat 4D Minkowski background assumed throughout `Pbca`:** Whereas `sm3` §4 switches to an AdS$_4$ background curvature to stabilize hyperbolic histories, all flat `Pbca` calculations hold 4D curvature strictly zero.
