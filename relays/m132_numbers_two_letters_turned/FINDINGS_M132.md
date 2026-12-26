# Card M132 (Blind, B2095, P-933, 0 of 19): How Many Numbers Stay Free Where the Turn Takes Two Letters Over

- **Seat / branch:** `fam3-v1-high-02` (`agy-exp`), `agy/self-consistent-loop-2026-11-11`
- **Card:** `M132` (blind, `B2095, P-933`, strictly data-free, `0 of 19`; main's sealed answer `803955b8...` was **not** read)
- **Pre-registered expectations:** [EXPECTATIONS.md](EXPECTATIONS.md) committed and pushed at `cb933ac26` before writing or running any code.
- **Verification script & machine output:**
  - [m132_numbers_two_letters_turned.py](m132_numbers_two_letters_turned.py)
  - [m132_numbers_two_letters_turned_run.json](m132_numbers_two_letters_turned_run.json)
  - Plate data (both validated with `plate.seat_data_problems == []`):
    - [m132_book_counts_vs_m126.plate-data.json](m132_book_counts_vs_m126.plate-data.json)
    - [m132_laws_and_massless_states.plate-data.json](m132_laws_and_massless_states.plate-data.json)

---

## Executive Summary

| Question | `M126` (`B2088 / B2089`, $T$ leaves letters, $\mathrm{SU}(5)$) | **`M132` (`B2095`, $T$ turns 2 of 5 letters, $G_{\text{SM}}$)** |
|---|---|---|
| **Calibration** | Plain $\mathrm{SU}(5)$ (`24 + 5`): **`23`** | **Standard Model (`3` strengths + `2` angles, `1` Higgs): `19`** |
| **Force + matter alone** | **`4`** (`1` strength + `3` $\nu^c$ masses; $\theta_5$ rotated away) | **`6`** (`3` strengths + `3` $\nu^c$ masses; both $\theta_3, \theta_2$ rotated away) |
| **Q1 — Books: ordinary changes (`112`) as scalars** | **`1,693`** (neutral real) / **`2,546`** (neutral complex) | **`20,748`** (neutral real) / **`27,001`** (neutral complex) |
| **Q1 — Books: odd changes (`113`, laws) as scalars** | **`2,618`** (neutral real) / **`3,726`** (neutral complex) | **`23,743`** (neutral real) / **`28,265`** (neutral complex) |
| **Q2 — Laws $d + X$ beside $d$ (degree `+1`)** | **`0`** at $d$; **`2`** max ($A_{5,7}$) | **`0`** at $d$; **`2`** max ($A_{5,7}^{\text{sym}}$; all 5 generic families survive) |
| **Q2 — Laws $d + X$ (constant on $X_1$, no degree)** | **`3`** max ($A_{5,7}, A_{5,33}$) | **`3`** max ($A_{5,7}^{\text{sym}}, A_{5,33}^{\text{sym}}$; $H^1_{\text{vol}} = 0$ on all generic laws) |
| **Q2 — Laws $d + X$ (with twisted volume $\mathrm{vol}_3 \otimes S_{\text{even}}^-$)** | Killed by $T(\mathrm{vol}_3) = -1$ (**`0`**) | **Stands ($T = (-1)(-1) = +1$)!** Generic $Z_1 \neq 0$: **`2`** (pure vol) / **`3`** (mixed); nilpotent $X_0 = X_2 = Z_1 = 0$: **`8`** ($\mathrm{vol}_3 \otimes Z_3$) / **`15`** ($X_4 + \mathrm{vol}_3 \otimes Z_3$)! |
| **Q3 — States that can have no mass** | **`57`** (`12 + 45 + 0`), all **`57`** known | **`57`** (`12 + 45 + 0`), all **`57`** known |

---

## 1. In the Language of Books ($G_{\text{SM}} = \mathrm{SU}(3)\times\mathrm{SU}(2)\times\mathrm{U}(1)_Y$)

### 1.1 Exact Rules & Calibration on the Standard Model

Using the exact same rules as `M126` / `B2089` with $G_{\text{SM}}$ in place of $\mathrm{SU}(5)$:
- **Gauge sector:** `3` strengths ($g_3, g_2, g_1$) + `2` angles ($\theta_3, \theta_2$) = **`5`** raw real numbers.
- **Matter (`48` Weyl states in `B2095`):** `3 × (Q, u^c, d^c, L, e^c, nu^c)` = `3` copies each of $(\mathbf{3},\mathbf{2})_{+1}$, $(\overline{\mathbf{3}},\mathbf{1})_{-4}$, $(\overline{\mathbf{3}},\mathbf{1})_{+2}$, $(\mathbf{1},\mathbf{2})_{-3}$, $(\mathbf{1},\mathbf{1})_{+6}$, $(\mathbf{1},\mathbf{1})_0$ (written in $6Y$ convention, matching `B2095/verification/whole_list_two.py`).
- **Scalar lists extracted directly from the `B2095` Section 2 algebra ($T = (-I_3;\; +1,+1,+1,-1,-1)$), merging conjugate complex irreps $R, \bar{R}$ as like complex scalar fields:**
  - **Reading 1 — Ordinary changes as scalars (`112` states = `64` letters + `48` places):**
    - Self-conjugate ($Y = 0$, `15` states): `1×(8,1)_0`, `1×(1,3)_0`, **`4×(1,1)_0`** (`1` from `S_1^+` + `3` from places).
    - Complex (`97` states, `9` species): `5×(1,2)_{-3}`, `4×(3,2)_{+1}`, `4×(3,1)_{+4}`, `3×(3,1)_{-2}`, `3×(1,1)_{-6}`, `1×(3bar,3)_{-4}`, `1×(8,1)_{+6}`, `1×(8,2)_{+3}`, `1×(3bar,2)_{-7}`.
  - **Reading 2 — Odd changes as scalars ("changes of the law", `113` states = `65` letters + `48` places):**
    - Self-conjugate ($Y = 0$, `3` states): **`3×(1,1)_0`** (`3` from places).
    - Complex (`110` states, `13` species): `5×(3bar,1)_{+2}`, `4×(3bar,2)_{-1}`, `3×(1,2)_{+3}`, `3×(3bar,1)_{-4}`, `3×(1,1)_{+6}`, `2×(3,2)_{-5}`, `1×(3,3)_{-2}`, `1×(3bar,1)_{+8}`, `1×(6bar,1)_{-2}`, `1×(1,3)_{-6}`, `1×(6bar,1)_{+4}`, `1×(1,2)_{-9}`, `1×(6bar,2)_{+1}`.
- **Renaming group $G_F$ and neutral shifts (exact `B2089` convention):**
  - `m` copies of a Weyl fermion or genuinely complex scalar ($R \not\cong \bar{R}$): $\mathrm{U}(m)$ (`dim = m^2`).
  - `m` real copies of a self-conjugate scalar: $\mathrm{O}(m)$ (`dim = m(m-1)/2`).
  - `m` complex copies of a neutral scalar `(1,1)_0` (= `2m` real neutral scalars): **$\mathrm{O}(2m)$ (`dim = m(2m - 1)`)**, matching `B2089/verification/numbers_in_books.py` identically.
  - Neutral scalars (`(1,1)_0`) can be shifted, eliminating the order-`1` tadpoles (`pot[1]`).
  - Unbroken continuous symmetries in $G_F$ are computed algorithmically from the exact anomaly-free rank of fermion masses, Yukawas, scalar potential terms (orders `1..4`), and BOTH $\mathrm{SU}(3)^2$ ($\theta_3$) and $\mathrm{SU}(2)^2$ ($\theta_2$) chiral anomaly vectors.
- **Independent cross-check:** Every single scalar potential count at orders `1, 2, 3, 4` is computed by exact Weyl-$(S_3 \times S_2 \times \mathrm{U}(1)_Y)$ Polya–Molien integration AND independently verified to the exact integer by multinomial species-by-species expansion.

### 1.2 Exact Parameter Table

| Theory | $\dim V_{\mathbb{R}}$ | Gauge ($\theta$ rot.) | Fermion masses (c) | Yukawas (c) | Scalar pot. `(1, 2, 3, 4)` | Broken names ($G_F - \text{unbr.}$) | **Free (tadpoles shifted)** | Free (tadpoles kept) |
|---|---:|---:|---:|---:|---|---:|---:|---:|
| **Standard Model calibration** (`1` Higgs, no $\nu^c$) | 4 | 5 (`1`: $\theta_2$) | 0 | 27 | `(0, 1, 0, 1)` | `46 - 4 = 42` | **`19`** | 19 |
| **B2095 force + matter alone** (no scalars) | 0 | 5 (`2`: $\theta_3,\theta_2$) | 6 | 0 | `(0, 0, 0, 0)` | `54 - 43 = 11` | **`6`** | 6 |
| **B2095 ordinary changes (`112`), neutral real** | 209 | 5 (`0`) | 6 | 522 | `(4, 91, 1188, 18546)` | `139 - 1 = 138` | **`20,748`** | 20,752 |
| **B2095 ordinary changes (`112`), neutral complex** | 213 | 5 (`0`) | 6 | 546 | `(8, 117, 1612, 24323)` | `161 - 1 = 160` | **`27,001`** | 27,009 |
| **B2095 odd changes / laws (`113`), neutral real** | 223 | 5 (`0`) | 6 | 528 | `(3, 85, 1215, 21505)` | `136 - 1 = 135` | **`23,743`** | 23,746 |
| **B2095 odd changes / laws (`113`), neutral complex** | 226 | 5 (`0`) | 6 | 546 | `(6, 100, 1498, 25705)` | `148 - 1 = 147` | **`28,265`** | 28,271 |

**Key structural checks on Part 1:**
1. **Standard Model calibration hits `19` exactly:** Raw = `5` (`g_3, g_2, g_1, \theta_3, \theta_2`) + `54` (`27` complex Yukawas) + `2` (`\mu^2, \lambda`) = `61`. Out of `dim G_F = 46` ($\mathrm{U}(3)^5 \times \mathrm{U}(1)_H$), the classical unbroken symmetries are `5` ($\mathrm{U}(1)_Y, B, L_e, L_\mu, L_\tau$), of which $B + L$ has nonzero $\mathrm{SU}(2)^2$ anomaly and rotates **$\theta_2$ away** (`n_thetas_rotated_away = 1`), leaving `4` unbroken anomaly-free symmetries and `42` broken renamings $\implies 61 - 42 = \mathbf{19}$.
2. **Both $\theta_3$ and $\theta_2$ stay physical in every `B2095` scalar theory:** Unlike the Standard Model (where $B + L$ rotates $\theta_2 \to 0$) and unlike force+matter alone (where two anomalous $\mathrm{U}(1)$'s rotate both $\theta_3, \theta_2 \to 0$, leaving `3 + 3 = 6`), in BOTH `B2095` scalar readings color-triplet leptoquarks and $\nu^c$ Majorana masses completely break both $B$ and $L$, leaving ONLY gauged $\mathrm{U}(1)_Y$ (`1` unbroken generator). Hence **`n_thetas_rotated_away = 0`** and all `5` gauge numbers (`g_3, g_2, g_1, \theta_3, \theta_2`) remain free!
3. **Over `95%` of the numbers are pure scalar self-couplings (mostly quartics):** In ordinary neutral-real (`20,748`), **`18,546`** (`89.4%`) are quartic scalar terms alone and `19,825` (`95.6%`) are scalar potential terms; in odd neutral-real (`23,743`), **`21,505`** (`90.6%`) are quartic scalar terms and `22,805` (`96.0%`) are scalar potential terms.
4. **Transparent sensitivity checks (for completeness in case of alternate scalar-reading conventions):**
   - Ordinary `112` with **all** self-conjugate reps (`(8,1)_0`, `(1,3)_0`, `(1,1)_0`) complex (`dim V = 224`, `pot = (8, 121, 1762, 27857)`, `broken = 162`): **`30,687`** (`30,695` with tadpoles).
   - Ordinary **`100`** (dropping the `12` force adjoints `(8,1)_0, (1,3)_0, (1,1)_0` from the scalar list): **`16,961`** (neutral real) / **`20,763`** (neutral complex).
   - Odd-change reading if $S_1^- = (\mathbf{3},\mathbf{2})_{-5} \oplus (\overline{\mathbf{3}},\mathbf{2})_{+5}$ (the off-diagonal half of the real `24`) is counted as `1` complex $(\mathbf{3},\mathbf{2})_{-5}$ (`12` real dof) instead of `2` complex $(\mathbf{3},\mathbf{2})_{-5}$ (`24` real dof): **`20,255`** (neutral real) / **`24,369`** (neutral complex).

---

## 2. In the History's Own Language: Laws $d + X$ Left Invariant by $T = (-I_3;\; +1,+1,+1,-1,-1)$

All cohomology ranks below were computed in **exact arithmetic modulo the prime $P = 2^{31} - 1$** (zero floating-point error).

### 2.1 Decomposition of $S(0|5)$ Under $T$ and the Return of the Twisted Volume Sector

Under $T = (-I_3;\; +1,+1,+1,-1,-1)$:
- Letters `0, 1, 2` (colour) have $T = +1$; letters `3, 4` (weak) have $T = -1$.
- On $X_1$, the constant `1` (degree `0`) has $T = +1$, while the volume form $\mathrm{vol}_3$ (degree `3`) has $T = -1$.
- Therefore $S(0|5)$ splits into $T_\theta = +1$ ($S^+$) and $T_\theta = -1$ ($S^-$):
  - **$S^+$ (`65` dim):** $S_0^+ = 3$, $S_1^+ = 12$, $S_2^+ = 21$, $S_3^+ = 20$, $S_4^+ = 9$ $\implies$ **`33` odd** ($S_0^+ \oplus S_2^+ \oplus S_4^+$, standing on the constant `1`) and **`32` even** ($S_1^+ \oplus S_3^+$, constant gauge renamings).
  - **$S^-$ (`64` dim):** $S_0^- = 2$, $S_1^- = 12$, $S_2^- = 24$, $S_3^- = 20$, $S_4^- = 6$ $\implies$ **`32` even** ($S_1^- \oplus S_3^-$, which pair with $\mathrm{vol}_3$ to give **`32` odd $T$-invariant derivations $\mathrm{vol}_3 \otimes S_{\text{even}}^-$!**) and **`32` odd** ($S_0^- \oplus S_2^- \oplus S_4^-$, giving **`32` even $T$-invariant gauge renamings $\mathrm{vol}_3 \otimes S_{\text{odd}}^-$**).

Thus the full space of $T$-invariant odd measure-preserving derivations on $H^0 \oplus H^3$ has dimension **`33 + 32 = 65`**, acted on by the **`32 + 32 = 64`**-dimensional even $T$-invariant gauge superalgebra! A law $X = X_{\text{const}} + \mathrm{vol}_3 \otimes Z$ ($X_{\text{const}} \in S_{\text{odd}}^+$, $Z \in S_{\text{even}}^-$) satisfies $(d + X)^2 = 0$ if and only if:
$$[X_{\text{const}}, X_{\text{const}}] = 0 \qquad \text{and} \qquad [X_{\text{const}}, Z] = 0.$$

### 2.2 Constant-on-$X_1$ Laws ($X_{\text{const}} \in S_{\text{odd}}^+$) — Exact Classification & Moduli

Keeping the degree (`+1`, i.e., $X_2 \in S_2^+$ [`21`] mod $S_1^+ = S(\mathrm{GL}(3)\times\mathrm{GL}(2))$ [`12`]), the laws are **5D unimodular Lie algebras $\mathfrak{g} = \mathfrak{g}_+ \oplus \mathfrak{g}_-$ carrying a `(3, 2)` symmetric involution**. Every such algebra is classified by a 3D Bianchi Lie algebra $\mathfrak{g}_+$, a 2D representation $\rho: \mathfrak{g}_+ \to \mathfrak{gl}(2)$ with $\operatorname{tr}\rho = -\operatorname{tr}\operatorname{ad}_{\mathfrak{g}_+}$, and $v = [e_3, e_4] \in \mathfrak{g}_+$ satisfying $[x, v] = (\operatorname{tr}\rho(x))v$.

**Crucial result:** **ALL FIVE generic 5D unimodular Lie-algebra families of `M126` / `B2089` survive the `(3, 2)` turn!** Two of them ($A_{5,19}^\alpha$ and $\mathfrak{sl}(2)\oplus\mathbb{C}^2$) even admit **two** inequivalent `(3, 2)` involutions each:

| Law $d + X$ (constant on $X_1$, $T$-invariant) | Keeping degree (`+1`: $S_2^+$ mod $S_1^+$) | Without degree, $X_4 = 0$ (const / vol) | Without degree, generic $X_4 \neq 0$ (const / vol) |
|---|---:|---:|---:|
| **`A_{5,7}^{\text{sym}}`** (`e_0 \in \mathfrak{g}_+` turns `e_1,e_2 \in \mathfrak{g}_+` & `e_3,e_4 \in \mathfrak{g}_-`) | **`2`** | `3` / `0` | **`3`** / **`0`** |
| **`A_{5,19}^{\text{sym}}` type A** (Heisenberg `[e_3,e_4]=e_2` in $\mathfrak{g}_-$, `e_0` turns all 4) | **`1`** | `2` / `0` | **`2`** / **`0`** |
| **`A_{5,19}^{\text{sym}}` type B** (Heisenberg `[e_1,e_4]=e_3` split across $\mathfrak{g}_+, \mathfrak{g}_-$) | **`1`** | `2` / `0` | **`2`** / **`0`** |
| **`A_{5,33}^{\text{sym}}`** (`e_0, e_1 \in \mathfrak{g}_+` turn `e_2 \in \mathfrak{g}_+` & `e_3, e_4 \in \mathfrak{g}_-`) | **`0`** | `3` / `0` | **`3`** / **`0`** |
| **`\mathfrak{sl}(2) \ltimes V_2`** ($\mathfrak{sl}(2) = \mathfrak{g}_+$, $V_2 = \mathfrak{g}_-$) | **`0`** | `1` / `0` | **`1`** / **`0`** |
| **`\mathfrak{sl}(2) \oplus \mathbb{C}^2` type A** ($\mathfrak{sl}(2) = \mathfrak{g}_+$, $\mathbb{C}^2 = \mathfrak{g}_-$) | **`0`** | `4` / `2` | **`2`** / **`0`** |
| **`\mathfrak{sl}(2) \oplus \mathbb{C}^2` type B** ($h \in \mathfrak{g}_+$, $e,f \in \mathfrak{g}_-$, $\mathbb{C}^2 \subset \mathfrak{g}_+$) | **`0`** | `6` / `0` | **`2`** / **`0`** |
| Acyclic **$X_0 + X_4$** ($\partial_0 + b\,\theta_1\theta_2\theta_3\theta_4\partial_0$) | — | — | **`1`** / **`0`** |
| Pure **$X_4 \in S_4^+$** (`9` mod `12`; invariant $\det_3 \cdot \det_2$) | — | — | **`1`** (in $S_4^+$) |
| *Boundary / degenerate loci* ($A_{4,5}\oplus\mathbb{C}$; `(1,1,1,-3)`; $d$ itself) | `3`; `4`; `21` | `7/0`; `5/4`; `33/32` | `4/0`; `5/4`; `22/24` |

**Takeaway on the constant sector:**
- Keeping the degree (`+1`): **`0`** at $d$ itself, and **`2` at the most** beside $d$ (on $A_{5,7}^{\text{sym}}$) — **identical to `M126`!**
- Without keeping the degree (constant on $X_1$): **`3` at the most** (on $A_{5,7}^{\text{sym}} + X_4$ and $A_{5,33}^{\text{sym}} + X_4$) — **identical to `M126`!**
- **And on EVERY ONE of these generic constant laws, the twisted volume cohomology $H^1_{\text{vol}}(X) = \ker(\operatorname{ad}_X|_{S_{\text{even}}^-}) / \operatorname{im}(\operatorname{ad}_X|_{S_{\text{odd}}^-})$ vanishes identically (`0`)!** Thus turning two letters does **not** add `2` volume numbers on top of `3` (it does NOT turn `3` into `5`).

### 2.3 Brand-New `B2095` Phenomenon: Pure-Volume, Mixed-Volume, and Nilpotent Volume Laws ($\mathrm{vol}_3 \otimes S_{\text{even}}^-$)

Because $T(\mathrm{vol}_3) = -1$ and $T(S_{\text{even}}^-) = -1$, laws with a non-trivial twisted volume component $\mathrm{vol}_3 \otimes Z$ ($Z = Z_1 + Z_3 \in S_1^- \oplus S_3^-$) **now stand on the history** (unlike `B2089`, where $T$ killed the entire volume sector!):

| Twisted-volume law branch ($X = X_{\text{const}} + \mathrm{vol}_3 \otimes Z$) | Subspace dim | Exact gauge orbit dim | **Exact unobstructed family moduli** | Full 65-dim $H^1_{\text{total}}$ |
|---|---:|---:|---:|---:|
| **Pure volume $\mathrm{vol}_3 \otimes Z_1$** ($Z_1 = (A, B) \in S_1^-$ mod $S_1^+$) | `12` | `10` | **`2`** (two eigenvalues of $AB$) | `9` (`ker=37, orb=28`) |
| **Generic pure volume $\mathrm{vol}_3 \otimes (Z_1 + Z_3)$** ($S_{\text{even}}^-$ mod $S_{\text{even}}^+$) | `32` | `30` | **`2`** (same two eigenvalues of $AB$) | `6` (`ker=36, orb=30`) |
| **Generic mixed $X_{\text{mix}} + \mathrm{vol}_3 \otimes (Z_1 + Z_3)$** ($X_{\text{mix}} \in \ker\operatorname{ad}_Z \subset S_{\text{odd}}^+$) | — | `33` | **`3`** (smooth generic mixed branch!) | **`3`** (`ker=36, orb=33`) |
| **Nilpotent pure volume $\mathrm{vol}_3 \otimes Z_3$** ($X_{\text{const}} = Z_1 = 0$, $Z_3 \in S_3^-$) | `20` | `12` | **`8`** (`20 - 12`, unobstructed!) | `44` (`ker=56, orb=12`) |
| **Nilpotent combined $X_4 + \mathrm{vol}_3 \otimes Z_3$** ($X_0 = X_2 = Z_1 = 0$) | `29` | `14` | **`15`** (`29 - 14`, unobstructed!) | `42` (`ker=56, orb=14`) |

**Exact proof of the new `8`- and `15`-parameter unobstructed families (unique to `B2095`):**
1. For any $X_4 \in S_4^+$ (`9` dim) and $Z_3 \in S_3^-$ (`20` dim), $X = X_4 + \mathrm{vol}_3 \otimes Z_3$ satisfies $[X, X] = 0$ **identically** because $[S_4, S_4] \subset S_7 = 0$, $[S_4, S_3] \subset S_6 = 0$, and $\mathrm{vol}_3^2 = 0$ (all three verified by exact mod-$P$ bracket check).
2. Under the full `64`-dim even $T$-invariant gauge group $\exp(S_1^+ \oplus S_3^+ \oplus \mathrm{vol}_3 \otimes S_{\text{odd}}^-)$, $S_3^+$ (`20`), $\mathrm{vol}_3 \otimes S_2^-$ (`24`), and $\mathrm{vol}_3 \otimes S_4^-$ (`6`) act **identically trivially** on $S_4^+ \oplus (\mathrm{vol}_3 \otimes S_3^-)$. Only $S_1^+$ (`12` dim) and $\mathrm{vol}_3 \otimes S_0^-$ (`2` dim, via $[X_4, S_0^-] \subset S_3^-$) act non-trivially, with exact generic orbit dimension **`12`** (on $Z_3$ alone) and **`12 + 2 = 14`** (on $X_4 + \mathrm{vol}_3 \otimes Z_3$).
3. Therefore:
   - Keeping the degree (`+1`): **`2` at the most** (unchanged from `M126`!).
   - Without keeping the degree, on constant laws ($X \in S_{\text{odd}}^+$) OR on generic volume-bearing laws ($Z_1 \neq 0$): **`3` at the most** (`2` on pure volume $\mathrm{vol}_3 \otimes (Z_1 + Z_3)$, `3` on mixed $X_{\text{mix}} + \mathrm{vol}_3 \otimes (Z_1 + Z_3)$)!
   - Without keeping the degree, **including the high-degree nilpotent volume sector** ($X_0 = X_2 = Z_1 = 0$): **`8`** exact continuous moduli on $\mathrm{vol}_3 \otimes S_3^-$ alone and **`15`** exact continuous moduli on $S_4^+ \oplus (\mathrm{vol}_3 \otimes S_3^-)$! (In `M126`, $T$ killed $\mathrm{vol}_3 \otimes S_3$ completely, leaving only $S_4$ [`15` mod `24`], which had only `1` modulus $\det$; turning two letters lets the `20`-dim $S_3^-$ survive on the volume while cutting $S_1$ from `24` down to `12`!)

---

## 3. Which States Can Have No Mass

Under *"whatever can have a mass has one"* with unbroken $G_{\text{SM}} = \mathrm{SU}(3) \times \mathrm{SU}(2) \times \mathrm{U}(1)_Y$:
- **Force (`12` states):** All **`12`** ($(\mathbf{8},\mathbf{1})_0 \oplus (\mathbf{1},\mathbf{3})_0 \oplus (\mathbf{1},\mathbf{1})_0$) are protected by unbroken $G_{\text{SM}}$ $\implies$ **`12` massless**.
- **Matter (`48` Weyl states):** Algorithmic weight-pairing checks whether every weight $w \in \Psi$ has its opposite $-w \in \Psi$. Only the `3` neutral states $3 \times (\mathbf{1},\mathbf{1})_0$ ($\nu^c$) pair with themselves (Majorana mass); all **`45`** charged chiral SM fermions (`3 × (Q, u^c, d^c, L, e^c)`) have NO opposite-weight partner $\implies$ **`45` massless**, `3` massive.
- **Scalars (`112` ordinary or `113` odd-change):** Every real scalar admits $\phi^2$ and every complex scalar admits $\Phi^\dagger \Phi$ $\implies$ **`0` massless**.

**Total: exact `12 + 45 + 0 = 57` states can have no mass — and all `57` are known.** This is **identical** to `M126` (`B2089`) and to the plain Standard Model without a Higgs: the `5` doublets in Reading 1 (or `3` in Reading 2) can all be heavy, and `16` of the Standard Model's `19` numbers still ride on the single light doublet that is not protected here.

---

## 4. What to Make of It, Beside `M126`

Putting `M132` (`B2095`, two letters turned) side by side with `M126` (`B2088 / B2089`, no letters turned):

1. **Turning two letters makes the `M126` chasm in the language of books an order of magnitude WORSE — by a factor of `8×` to `12×`:**
   - Moving the `3 + 2` split into the turn $T$ saved input choices in `B2095` (it uniquely selects `4` further dimensions and gives $G_{\text{SM}}$ directly without breaking $\mathrm{SU}(5)$ by hand).
   - **Yet in the language of books, the free numbers explode from `1,693–3,726` up to `20,748–28,265`!**
     - Ordinary changes (`112`), neutral real: `1,693` $\longrightarrow$ **`20,748`** (`12.26×` larger!).
     - Ordinary changes (`112`), neutral complex: `2,546` $\longrightarrow$ **`27,001`** (`10.60×` larger!).
     - Odd changes (`113`), neutral real: `2,618` $\longrightarrow$ **`23,743`** (`9.07×` larger!).
     - Odd changes (`113`), neutral complex: `3,726` $\longrightarrow$ **`28,265`** (`7.59×` larger!).
   - **Why:** Turning two letters keeps the **exact same total number of scalar states** (`112` ordinary / `113` odd, because the `5`-letter superalgebra has fixed total dimension and $T$ simply swaps which $\mathrm{SU}(2)$-odd pieces sit on the constant vs. on the volume), while shrinking the symmetry from $\mathrm{SU}(5)$ (`24` generators) down to $G_{\text{SM}}$ (`12` generators). Every $\mathrm{SU}(5)$ multiplet shatters into `2–4` independent SM multiplets (`3–5` species in `M126` $\to$ `12–14` species in `M132`), multiplying the number of independent quartic invariants by **`10×–15×`**, while broken field renamings only grow from `49–69` to `135–160`.
   - Furthermore, the gauge sector itself grows from `2` ($g_5, \theta_5$) to `5` ($g_3, g_2, g_1, \theta_3, \theta_2$), and because $B$ and $L$ are both broken by the scalar list, **even $\theta_2$ is no longer rotated away** (unlike the Standard Model!).

2. **In the history's own language, the contrast with books actually SHARPENS — with one genuinely new `B2095` twist:**
   - **Keeping the degree (`+1`):** Still **`0`** at $d$ itself and **`2` at the most** beside $d$! Every single one of `M126`'s five generic 5D unimodular Lie-algebra families survives the `(3, 2)` turn (two of them in two distinct ways).
   - **Without keeping the degree (constant on $X_1$, or generic with $Z_1 \neq 0$):** Still **`3` at the most** — and remarkably, $H^1_{\text{vol}} = 0$ on every generic constant law, so the newly-surviving volume sector does NOT add `2` on top of `3`.
   - **The genuinely new `B2095` twist:** Because $T(\mathrm{vol}_3) = -1$ now pairs with $T(S_{\text{even}}^-) = -1$ to stand on the history, the volume sector opens up **two new pure/nilpotent branches that did not exist in `M126`**:
     - Generic pure volume $\mathrm{vol}_3 \otimes (Z_1 + Z_3)$ (`2` moduli: the eigenvalues of $AB$), extending to the smooth mixed branch $X_{\text{mix}} + \mathrm{vol}_3 \otimes (Z_1 + Z_3)$ (`3` moduli).
     - The high-degree nilpotent branch $X_4 + \mathrm{vol}_3 \otimes Z_3$ (`8` moduli on $\mathrm{vol}_3 \otimes Z_3$ alone; **`15`** unobstructed moduli on $X_4 + \mathrm{vol}_3 \otimes Z_3$!). Even `15` is still **three orders of magnitude smaller** than `20,748–28,265` — and vanishes completely the moment the degree (`+1`) is kept (`2`)!

3. **The massless sector (`57`, all known) and the core diagnostic of `M126` / `B2096` are completely unchanged — and reinforced:**
   - Exactly the same **`57`** states (`12` force + `45` chiral fermions + `0` scalars) stay massless; `0` of the `5` (or `3`) Higgs-charge doublets are protected; `16` of the SM's `19` numbers still sit on the unprotected doublet.
   - Beside `M126` (and our `B2096` spectral-action note), `M132` drives home the decisive lesson even more forcefully: **treating every surviving state of the superalgebra as an independent 4D field with every $G_{\text{SM}}$-allowed order-$\le 4$ coupling explodes the free parameters to `20,748–28,265` (`>1,000×` the Standard Model's `19`!)**, while keeping the history's own algebraic law keeps the continuous parameters at **`0`** (at $d$), **`2`** (degree `+1`), **`3`** (generic unrestricted), or at most **`15`** (high-degree nilpotent volume). The two languages are now separated by **four orders of magnitude** (`2` vs. `20,748–28,265`).

---

## Pre-Registered Expectations Scorecard (vs. `cb933ac26`)

| Expectation | Pre-Registered Prediction (`cb933ac26`) | Computed Result (`M132`) | Verdict |
|---|---|---|---|
| **E1** | SM calibration = **`19`** (`n_thetas_rotated_away = 1`); both $\theta_3, \theta_2$ stay physical in `B2095` (`1` unbroken $\mathrm{U}(1)_Y$); multinomial cross-check exact; all four `B2095` counts explode into tens of thousands far above `1,693` / `2,618`. | SM = **`19`** (`thetas_rot = 1`); force+matter = **`6`** (`thetas_rot = 2`); `B2095` ordinary = **`20,748`** (real) / **`27,001`** (complex), odd = **`23,743`** (real) / **`28,265`** (complex), all with `thetas_rot = 0` and exact multinomial cross-check! | **PASS** |
| **E2** | Constant sector $S(0|5)^+$ (`33` odd mod `32` even): `max = 2` (deg `+1` on $A_{5,7}^{\text{sym}}$), `max = 3` (unrestricted on $S(0|5)^+$); explicitly check twisted volume sector $\mathrm{vol}_3 \otimes S_{\text{even}}^-$. | Exact mod-$P$ confirms `max = 2` (deg `+1`) and `max = 3` (const unrestricted), with `H^1_vol = 0` on all generic constant laws — **PLUS** discovers the exact twisted-volume branches: **`2`** (pure vol $Z_1+Z_3$), **`3`** (mixed), **`8`** (nilpotent $\mathrm{vol}_3 \otimes Z_3$), and **`15`** (nilpotent $X_4 + \mathrm{vol}_3 \otimes Z_3$)! | **PASS (+ sharp volume discovery)** |
| **E3** | Exact **`57`** massless states (`12` force + `45` chiral fermions + `0` scalars), all `57` known. | Exact algorithmic weight pairing: `12 + 45 + 0 = 57`, all `57` known. | **PASS** |
| **E4** | Turning two letters makes the `M126` book-vs-history chasm much worse (`1,693–3,726` $\to$ tens of thousands vs `2`/`3`), with identical `57` massless states. | Confirmed (`20,748–28,265` vs `2` / `3` [or `15` nilpotent vol], `8×–12×` worse than `M126`), same `57` massless states. | **PASS** |
| **E5** | Strictly blind, `0 of 19`, zero empirical inputs, sealed `803955b8...` untouched. | Confirmed (`EXPECTATIONS.md` untouched since `cb933ac26`, zero empirical inputs, sealed file untouched). | **PASS** |
