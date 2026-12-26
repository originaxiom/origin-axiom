# Card M138 (Blind, P-931, 0 of 19): What Moves a Letter, As a Field

- **Seat / branch:** `fam3-v1-high-02` (`agy-exp`), `agy/self-consistent-loop-2026-11-11`
- **Card:** `M138` (blind, `P-931`, strictly data-free, `0 of 19`; main's sealed answer `9d6d3a78...` to Q1, Q2, Q3, Q5 was **not** read; Q4 is new work not yet done by main)
- **Pre-registered expectations:** [EXPECTATIONS.md](EXPECTATIONS.md) committed and pushed at `8de0c8820` before writing or running any code.
- **Verification script & machine output:**
  - [m138_letter_changes_as_field.py](m138_letter_changes_as_field.py)
  - [m138_letter_changes_as_field_run.json](m138_letter_changes_as_field_run.json)
  - Plate data (both validated with `plate.seat_data_problems == []`):
    - [m138_book_counts_progression.plate-data.json](m138_book_counts_progression.plate-data.json)
    - [m138_three_ticks_scalar_touching.plate-data.json](m138_three_ticks_scalar_touching.plate-data.json)

---

## Executive Summary

| Question | Exact Result (Zero-Trust Matrix & Polya–Molien Verification) |
|---|---|
| **Q1 & Q2 — Room in matter's own law $\mathcal{D}_0 = i\Gamma^\mu\partial_\mu + (d + d^*)$ (no history derivative, self-opposite)** | - **With a direction of the four (`c_4 = c_3 = c_5 = +1`):** The **length-keeping half of `24`** ($\mathfrak{su}(5)$, `24` real, `t_5 = -1`) is the **vector force** ($\Gamma^\mu A_\mu$). The **other half of `24`** (keeping NO length, $i\,\mathfrak{su}(5)$) has **no room on `deg 0`** (anti-Hermitian in `Vec`, vanishes identically on Majorana in `AxVec`, wrong chirality for a scalar). **`40bar`** (`S_3` paired with `40 = S_3^\dagger \notin S(0|5)`, `80` real, `t_5 = +1`) sits **with a direction of the four** as an **axial vector** ($i\Gamma^\mu\Gamma_5 B_\mu = i\Gamma^\mu\chi_3 B_\mu$, connecting $\mathbf{10}\leftrightarrow\overline{\mathbf{5}}$) — **never a scalar**.<br>- **Without a direction of the four (`c_4 = c_3 = c_5 = -1`, scalars):** **ONLY `5bar` (`S_0`, `t_5=+1`), `45` (`S_2`, `t_5=-1`), and `15bar` (`S_4`, `t_5=+1`)** (`65` complex states, `0` neutral!). Without a record sign (on `deg 3` volume, `t_3 = +1`), only **`5bar` and `15bar`** (`20` complex, `t_5 = +1`) have a non-vanishing Majorana mass pairing with $\delta_{ab}$ on $T X_1$. |
| **Q3 — With the sign on the records: any $G_{\text{SM}}$-neutral scalar `(1,1)_0`?** | **NO — `0` copies of `(1,1)_0`!** (`5bar: 0`, `45: 0`, `15bar: 0`; even `40bar: 0`). The **only** `(1,1)_0` in all `129` lived in `24` (the force). No scalar on the list can break $\mathrm{SU}(5) \to G_{\text{SM}}$ by a VEV. |
| **Q4 — Three-ticks Majorana Yukawa test (exact `48 × 48` matrix, new!)** | Under canonical form-Clifford pairing (`star3` on `deg 3` [`t_3=+1`], `c_hat[0]` / `c_pls[0]` on `deg 1` [`t_3=-1`], $\delta_{ab}$ on $T X_1$), **exact `6` of the `12` SM scalar species (`36` of `65` complex states) touch matter**, and **every one joins each family strictly to itself `[(1,1), (2,2), (3,3)]`** (`CKM = I`!):<br>• **Touches matter:** `5bar`: $(\overline{\mathbf{3}},\mathbf{1})_{+2}$ (`deg 3`); **`45`:** **$(\mathbf{1},\mathbf{2})_{+3}$ (`deg 1` — the ONLY active Higgs doublet, giving diagonal `Q u^c, Q d^c, L e^c` on all 3 families!)**, $(\mathbf{8},\mathbf{2})_{+3}$, $(\overline{\mathbf{3}},\mathbf{2})_{-7}$ (`deg 1`); `15bar`: $(\mathbf{1},\mathbf{3})_{-6}$, $(\overline{\mathbf{6}},\mathbf{1})_{+4}$ (`deg 3`).<br>• **Decouples completely (`{}`):** **`5bar`'s Higgs doublet $(\mathbf{1},\mathbf{2})_{-3}$ (`deg 1`)**, all four `deg 3` pieces of `45` (including its coloured triplet $(\mathbf{3},\mathbf{1})_{-2}$!), and `15bar`'s $(\overline{\mathbf{3}},\mathbf{2})_{-1}$ (`deg 1`)! |
| **Q5 — Book parameter counts with those scalars alone** | - **$\mathrm{SU}(5)$ (`0` neutral):** **`105`** (`5bar + 45 + 15bar`, `65c`); **`54`** (`5bar + 15bar` only, `20c`); (`36` for `5bar` alone).<br>- **$G_{\text{SM}}$ (with record sign, `0` neutral):** **`1,420`** (`5bar + 45 + 15bar`, `65c`); **`299`** (`Q4`-touching `36c` alone); **`220`** (`5bar + 15bar`, `20c`). |

---

## 1. Room in Matter's Own Law $\mathcal{D}_0 = i\Gamma^\mu \partial_\mu + (d + d^*)$

On matter's field space $\mathcal{H} = S_4 \otimes \Omega^\bullet(X_1) \otimes T X_1 \otimes \Lambda^\bullet(\mathbb{C}^5)$:
- **4D Lorentzian Majorana ($\operatorname{Cl}(3,1)$):** $\beta = i\Gamma^0$ ($\beta^\dagger = \beta, \beta^T = -\beta$), $\Gamma_5 = i\Gamma^0\Gamma^1\Gamma^2\Gamma^3$ ($\Gamma_5^\dagger = \Gamma_5, \Gamma_5^* = -\Gamma_5$).
- **3D forms ($\Omega^\bullet(X_1)$):** $d + d^* = \sum_a \hat c_a \partial_a$ with $\hat c_a = dx_a\wedge - \iota_{dx_a}$, hand-by-degree $\chi_3 = (-1)^{p+1}$, Hodge star $\star_3 = \hat c_1 \hat c_2 \hat c_3$ ($\star_3^2 = +I, \star_3^T = +\star_3$, commuting with $\hat c_a$, anticommuting with $\chi_3$).
- **5D letters ($\Lambda^\bullet(\mathbb{C}^5)$):** $C_{10} = e_0 e_1 e_2 e_3 e_4$ ($C_{10}^2 = +I, C_{10}^T = +C_{10}$, $C_{10}\theta_j^* C_{10}^{-1} = +\partial_j$), letter parity $(-1)^{\hat{N}}$.
- **Physical constraints:** Hand-by-degree $P_{\text{hand}}$ ($\Gamma_5 = \chi_3$), turn $T = (-I_3; -I_5)$ ($\chi_3 \otimes (-1)^{\hat{N}} = +1$), and Majorana reality $J = K_4 \otimes \star_3 \otimes I_3 \otimes C_{10} K$.

A zeroth-order Hermitian operator $\mathcal{O} = M_4 \otimes M_3 \otimes I_3 \otimes M_5$ in the Majorana action $\frac{1}{2}\Psi^\dagger \beta \mathcal{D} \Psi = \frac{1}{2}\Psi^T (C_{\text{tot}}^\dagger \beta \mathcal{D}) \Psi$ has room in matter's own law if and only if:
1. **Hand-by-degree:** $c_4 \cdot c_3 = +1$ (commutes with $\Gamma_5 \otimes \chi_3$).
2. **Turn $T$-invariance:** $c_3 \cdot c_5 = +1$ (commutes with $\chi_3 \otimes (-1)^{\hat{N}}$).
3. **Self-opposite (Hermitian action):** $h_4 \cdot h_3 \cdot h_5 = +1$ (up to overall $i$ when flipping $h$).
4. **Non-vanishing Grassmann Majorana pairing:** $t_4 \cdot t_3 \cdot t_5 = -1$ (total matrix $B_0 \mathcal{O}$ antisymmetric!).

Explicit matrix evaluation of all three factors (`< 1e-12`):

| Factor | Operator | Hermiticity $h$ | Majorana symmetry $t$ | Chirality $c$ |
|---|---|---:|---:|---:|
| **4D** | `Sc(1)` / `PsSc(i \Gamma_5)` (without a direction of the four) | `+1` | **`-1`** | **`-1`** |
| **4D** | `Vec(i \Gamma^\mu)` (with a direction of the four, vector) | `+1` | **`+1`** | **`+1`** |
| **4D** | `AxVec(i \Gamma^\mu \Gamma_5)` (with a direction of the four, axial) | `+1` | **`-1`** | **`+1`** |
| **3D** | `deg 0`: $I_8$ (constant) / $\chi_3$ | `+1` / `+1` | **`+1`** / **`-1`** | **`+1`** |
| **3D** | `deg 3`: $\star_3$ (volume; *all `4` $\mathrm{SO}(3)$-inv `c_3=-1` ops have `t_3=+1`, `0` have `t_3=-1`!*) | `+1` | **`+1`** | **`-1`** |
| **3D** | `deg 1`: $\hat c_1$ / $c_1^+$ (one step $dx_1$) | `-1` / `+1` | **`-1`** | **`-1`** |
| **3D** | `deg 2`: $\hat c_2 \hat c_3$ | `-1` | **`-1`** | **`+1`** |
| **5D (`\operatorname{Cl}_{10}`)** | $q$-form sectors ($q = 0..10$): $q \in \{0, 4, 8\}$ (`t_5=+1`), $q \in \{2, 6, 10\}$ (`t_5=-1`), $q \in \{1, 5, 9\}$ (`t_5=+1`), $q \in \{3, 7\}$ (`t_5=-1`) | `+1` | $(-1)^{q(q-1)/2}$ | $(-1)^q$ |

Evaluating EVERY basis element of $S_0, S_1, S_2, S_3, S_4$ (`X + X^\dagger` and `i(X - X^\dagger)`):

| Multiplet in `129` | Complex dim | Chirality $c_5$ | Hermitian real dim with $t_5 = +1$ | Hermitian real dim with $t_5 = -1$ | Adjoint overlap in $S_k$ |
|---|---:|---:|---:|---:|---:|
| **`5bar` (`S_0`, `q=1`)** | `5` | **`-1`** | **`10`** | `0` | `0` |
| **`24` (`S_1`, `q=2`)** | `24` | **`+1`** | `0` | **`24`** | **`24`** |
| **`45` (`S_2`, `q=3`)** | `45` | **`-1`** | `0` | **`90`** | `0` |
| **`40bar` (`S_3`, `q=4`)** | `40` | **`+1`** | **`80`** | `0` | `0` |
| **`15bar` (`S_4`, `q=5`)** | `15` | **`-1`** | **`30`** | `0` | `0` |

**Answer to Q1 (in full $\operatorname{Cl}_{10}$):**
- **With a direction of the four** (`c_4 = c_3 = c_5 = +1`, even `deg 0` constant):
  - Vector (`\Gamma^\mu`, `t_5 = -1`): $q \in \{2, 6, 10\}$ (at $q = 2$, the `45`-dim Lie algebra $\mathfrak{so}(10) = \mathbf{24} \oplus \mathbf{1} \oplus \mathbf{10} \oplus \overline{\mathbf{10}}$).
  - Axial vector (`\Gamma^\mu \Gamma_5 = \Gamma^\mu \chi_3`, `t_5 = +1`): $q \in \{0, 4, 8\}$ (at $q = 0$: $\mathbf{1}$; at $q = 4$: $\mathbf{210}$ of $\mathrm{SO}(10)$, containing $\mathbf{40} \oplus \overline{\mathbf{40}}$!).
- **Without a direction of the four** (`c_4 = c_3 = c_5 = -1`, odd form degree):
  - On `deg 3` volume (`t_3 = +1`, `t_5 = +1`): $q \in \{1, 5, 9\}$ ($\mathbf{10}_S = \mathbf{5}\oplus\overline{\mathbf{5}}$ and $\mathbf{126}_S \oplus \overline{\mathbf{126}}_S \supset \mathbf{15}\oplus\overline{\mathbf{15}}$!).
  - On `deg 1` one-form (`t_3 = -1`, `t_5 = -1`): $q \in \{3, 7\}$ ($\mathbf{120}_A \supset \mathbf{45}\oplus\overline{\mathbf{45}}$!).

---

## 2. Which of the `129` Can Be a Force, Which a Scalar — And Where Are the Other Half of `24` and `40bar`?

1. **Force (with a direction of the four, `deg 0`):**
   - **The length-keeping half of `24`** ($\mathfrak{su}(5)$, `24` real anti-Hermitian $A_\mu$ so $i\Gamma^\mu A_\mu$ is Hermitian, `t_5 = -1`, closed under $(\cdot)^\dagger$!) sits in `Vec` ($\Gamma^\mu A_\mu$) — **this is the $\mathrm{SU}(5)$ gauge force.**
2. **Where is the other half of `24` (that keeps NO length, $i\,\mathfrak{su}(5)$, `24` real)?**
   - **Nowhere on `deg 0` — it has NO room in matter's own law!**
   - In `Vec` ($i\Gamma^\mu B_\mu$): Hermitian $B_\mu \in i\,\mathfrak{su}(5)$ makes $i\Gamma^\mu B_\mu$ **anti-Hermitian** (violating *"the law has to be its own opposite"*); multiplying by $i$ just turns it back into $\mathfrak{su}(5)$.
   - In `AxVec` ($i\Gamma^\mu\Gamma_5 B_\mu$): requires `t_5 = +1`, whereas `S_1` has **`0` real dimension in `t_5 = +1`** (`t_tot = (-1)(+1)(-1) = +1`, vanishing identically on Majorana!).
   - As a scalar (`Sc`/`PsSc`): forbidden by chirality (`c_5 = +1 \neq -1`).
3. **Where is `40bar` (`S_3` on `deg 0`, `40` complex = `80` real)?**
   - **NOT a scalar** (even chirality `c_5 = +1`, `deg 0`!), and **NOT a vector gauge boson** on `deg 0` (`t_4(+1) t_3(+1) t_5(+1) = +1`, vanishes on Majorana!), and **NOT closed in $S(0|5)$** (`adj_overlap = 0`: $S_3^\dagger = \mathbf{40} \notin S(0|5)$, `B2096` Adjoint-Exit Theorem!).
   - Once paired with its adjoint `40 = S_3^\dagger` so the law is its own opposite (`X + X^\dagger` and `i(X - X^\dagger)`, `80` real, `t_5 = +1`), **`40bar` sits WITH a direction of the four as an AXIAL VECTOR** (`i\Gamma^\mu\Gamma_5 B_\mu = i\Gamma^\mu\chi_3 B_\mu` — opposite signs on the two hands, connecting $\mathbf{10} \leftrightarrow \overline{\mathbf{5}}$!). *(With the record sign on three ticks, its record-odd piece $S_3^-$ moves to `deg 2` [`t_3 = -1`], where it switches from `AxVec` to `Vec`!)*
4. **Scalars (without a direction of the four, `c_5 = -1`):**
   - **ONLY the `65` complex volume letter-changes: `5bar` (`S_0`, `5c`), `45` (`S_2`, `45c`), and `15bar` (`S_4`, `15c`)!**
   - *(And WITHOUT a record sign, where all three sit on `deg 3` volume [`t_3 = +1` ONLY, since `SO(3)-inv (c_3=-1, t_3=-1)` has dim `0`!], Majorana symmetry further restricts `deg 3` mass terms with $\delta_{ab}$ on $T X_1$ to **`5bar` and `15bar`** [`20` complex, `t_5 = +1`], while `45` [`t_5 = -1`] vanishes on `deg 3`!)*

---

## 3. With the Sign on the Records: Can Any Scalar Part the Force?

**NO.** Exact $G_{\text{SM}}$ weight decomposition of every scalar multiplet on the list:
- `5bar` (`5`): **`0`** copies of $(\mathbf{1}, \mathbf{1})_0$
- `45` (`45`): **`0`** copies of $(\mathbf{1}, \mathbf{1})_0$
- `15bar` (`15`): **`0`** copies of $(\mathbf{1}, \mathbf{1})_0$
- *(Even `40bar` [`40`]: **`0`** copies of $(\mathbf{1}, \mathbf{1})_0$!)*

The **only** $(\mathbf{1}, \mathbf{1})_0$ among all `129` states lived inside `24`, which is the force (with a direction of the four), **not** a scalar. Therefore **no scalar on the list has a part left alone by $G_{\text{SM}}$, and no scalar VEV can break $\mathrm{SU}(5) \to G_{\text{SM}}$** — confirming that parting the force must come from the sign on the two records (`B2098`), not a Higgs-24!

---

## 4. Does Each Scalar Really Touch Matter on Three Ticks? (Exact `48 × 48` Majorana Yukawa Pairing)

Constructing all `48` physical right-handed matter zero-modes on three ticks (`even_R = [(dx_1, e_1), (dx_2, e_2), (dx_3, e_3)]` for $u^c, d^c, e^c, \nu^c$; `odd_R = [(vol_3, e_1), (dx_3, e_2), (dx_2, e_3)]` for $Q, L$), separating every individual $G_{\text{SM}}$ irrep of `5bar, 45, 15bar` by simultaneous $\mathrm{SU}(3) \times \mathrm{SU}(2)$ Casimir diagonalization, and evaluating the exact Grassmann-symmetrized Majorana mass matrix $Y_{\text{sym}} = \frac{1}{2}(Y + Y^T)$ with canonical form-Clifford multiplication (`\star_3` on `deg 3` [`t_3 = +1`]; `\hat c_1` or `c_1^+` on `deg 1` [`t_3 = -1`], with $\delta_{ab}$ on $T X_1$ — the exact companion of $d + d^*$):

| $\mathrm{SU}(5)$ parent | $G_{\text{SM}}$ scalar | Dim ($\mathbb{C}$) | Three-ticks form | $t_3 \cdot t_5$ | **Touches matter?** | Fermion channels & families joined |
|---|---|---:|---|---:|---|---|
| **`5bar`** ($t_5 = +1$) | $(\overline{\mathbf{3}}, \mathbf{1})_{+2}$ | `3` | `deg 3` ($\star_3$) | **`+1`** | **YES** | `L Q`, `Q Q`, `d^c nu^c`, `d^c u^c`, `e^c u^c` — **diagonal `[(1,1), (2,2), (3,3)]`** |
| **`5bar`** ($t_5 = +1$) | **$(\mathbf{1}, \mathbf{2})_{-3}$** *(Higgs 1)* | `2` | `deg 1` ($dx_1$) | `-1` | **NO (`{}`)** | **Decouples completely!** *(Majorana antisymmetric on `deg 1`!)* |
| **`45`** ($t_5 = -1$) | **$(\mathbf{1}, \mathbf{2})_{+3}$** *(Higgs 2)* | `2` | `deg 1` ($dx_1$) | **`+1`** | **YES** | **`L e^c`, `Q d^c`, `Q u^c`** (`L nu^c` absent!) — **diagonal `[(1,1), (2,2), (3,3)]`** |
| **`45`** ($t_5 = -1$) | $(\mathbf{8}, \mathbf{2})_{+3}$ | `16` | `deg 1` ($dx_1$) | **`+1`** | **YES** | `Q d^c`, `Q u^c` — **diagonal `[(1,1), (2,2), (3,3)]`** |
| **`45`** ($t_5 = -1$) | $(\overline{\mathbf{3}}, \mathbf{2})_{-7}$ | `6` | `deg 1` ($dx_1$) | **`+1`** | **YES** | `L u^c`, `Q e^c` — **diagonal `[(1,1), (2,2), (3,3)]`** |
| **`45`** ($t_5 = -1$) | $(\mathbf{3}, \mathbf{3})_{-2}$ | `9` | `deg 3` ($\star_3$) | `-1` | **NO (`{}`)** | **Decouples canonically** *(off-diag `(1,2),(1,3)` only if form-dir mixing added)* |
| **`45`** ($t_5 = -1$) | $(\overline{\mathbf{6}}, \mathbf{1})_{-2}$ | `6` | `deg 3` ($\star_3$) | `-1` | **NO (`{}`)** | **Decouples canonically** *(off-diag `(1,2),(1,3)` only if form-dir mixing added)* |
| **`45`** ($t_5 = -1$) | $(\mathbf{3}, \mathbf{1})_{-2}$ *(45's triplet)* | `3` | `deg 3` ($\star_3$) | `-1` | **NO (`{}`)** | **Decouples canonically** *(off-diag `(1,2),(1,3)` only if form-dir mixing added)* |
| **`45`** ($t_5 = -1$) | $(\overline{\mathbf{3}}, \mathbf{1})_{+8}$ | `3` | `deg 3` ($\star_3$) | `-1` | **NO (`{}`)** | **Decouples completely** *(even with form-dir mixing: no gauge-inv bilinear!)* |
| **`15bar`** ($t_5 = +1$) | $(\mathbf{1}, \mathbf{3})_{-6}$ | `3` | `deg 3` ($\star_3$) | **`+1`** | **YES** | `L L` — **diagonal `[(1,1), (2,2), (3,3)]`** |
| **`15bar`** ($t_5 = +1$) | $(\overline{\mathbf{6}}, \mathbf{1})_{+4}$ | `6` | `deg 3` ($\star_3$) | **`+1`** | **YES** | `d^c d^c` — **diagonal `[(1,1), (2,2), (3,3)]`** |
| **`15bar`** ($t_5 = +1$) | $(\overline{\mathbf{3}}, \mathbf{2})_{-1}$ | `6` | `deg 1` ($dx_1$) | `-1` | **NO (`{}`)** | **Decouples completely!** *(Majorana antisymmetric on `deg 1`!)* |

**Four striking physics consequences of Q4 on three ticks:**
1. **Exact `6`-of-`12` (`36`-of-`65`) survival rule ($t_3 \cdot t_5 = +1$):** On `deg 3` volume (`t_3 = +1`), only symmetric letter irreps (`5bar`, `15bar`) survive; on `deg 1` step `dx_1` (`t_3 = -1`), ONLY the antisymmetric letter irrep (`45`) survives!
2. **Higgs reversal & automatic diagonal up-quark masses:** **`5bar`'s Higgs doublet $(\mathbf{1},\mathbf{2})_{-3}$ decouples completely from matter**, while **`45`'s Higgs doublet $(\mathbf{1},\mathbf{2})_{+3}$ is the UNIQUE active Higgs doublet**! Even better: whereas in ordinary 4D $\mathrm{SU}(5)$ a `45` gives strictly antisymmetric off-diagonal up-quark Yukawas ($\mathbf{10}_i \mathbf{10}_j \overline{\mathbf{45}}$), here on three ticks the antisymmetry of `deg 1` ($dx_1$) between record-odd $Q$ and record-even $u^c$ cancels the antisymmetry of `45` (`(-1)(-1) = +1`), so **$H_{45}$ gives diagonal masses to ALL THREE families (`Q_i u^c_i, Q_i d^c_i, L_i e^c_i`), while leaving `L nu^c` untouched (neutrinos get Majorana masses from `15bar`'s $(\mathbf{1},\mathbf{3})_{-6}$ on `deg 3` and bare $\nu^c \nu^c$)!**
3. **Wedge vs contraction split of the three families on `deg 1`:** For every active `deg 1` scalar (`45`), `dx_1 \wedge` alone joins ONLY Families `2` and `3` (`[(2,2), (3,3)]`), `\iota_{dx_1}` alone joins ONLY Family `1` (`[(1,1)]`), and their self-opposite Clifford combination $\hat c_1 = dx_1\wedge - \iota_{dx_1}$ (or $c_1^+ = dx_1\wedge + \iota_{dx_1}$) joins all three families `[(1,1), (2,2), (3,3)]`!
4. **Strict family-diagonality (`CKM = I`):** Because canonical form-Clifford operators act as $\delta_{ab}$ on $T X_1$, **zero cross-family (`i != j`) mixing** occurs for any active scalar! *(Off-diagonal `(1,2), (1,3)` couplings for `45`'s `deg 3` pieces — or for `5bar`'s `deg 1` doublet — can only appear if one abandons $\delta_{ab}$ and adds non-canonical $\mathrm{SO}(3)$-covariant form-direction mixing on $\Omega^\bullet(X_1)\otimes T X_1$.)*

---

## 5. Exact Book Parameter Counts With Those Scalars Alone

Calibrated on `B2089` (`23`, `269`), the Standard Model (`19`), and verified at every order `1..4` by independent multinomial species expansion (`0` neutral scalars and `0` tadpoles in every single theory below!):

| Theory ("with those scalars alone", `0` neutral scalars!) | $\dim V_{\mathbb{R}}$ | Gauge | Fermion masses (c) | Yukawas (c) | Scalar pot. `(1, 2, 3, 4)` | Broken names ($G_F - \text{unbr.}$) | **Free numbers** |
|---|---:|---:|---:|---:|---|---:|---:|
| **$\mathrm{SU}(5)$: `5bar + 45 + 15bar` (`65c`, all chirality-flipping scalars)** | `130` | `2` | `6` | `42` | `(0, 3, 4, 30)` $\to$ `37` | `30 - 0 = 30` | **`105`** |
| **$\mathrm{SU}(5)$: `5bar + 15bar` only (`20c`, `deg 3` symmetric $t_5 = +1$)** | `40` | `2` | `6` | `30` | `(0, 2, 2, 5)` $\to$ `9` | `29 - 0 = 29` | **`54`** |
| *$\mathrm{SU}(5)$ ref: `5bar` only (`5c`)* | *`10`* | *`2`* | *`6`* | *`24`* | *`(0, 1, 0, 1)` $\to$ `2`* | *`28 - 0 = 28`* | *`36`* |
| **$G_{\text{SM}}$ (with record sign): `5bar + 45 + 15bar` (`65c`, `12` SM species)** | `130` | `5` | `6` | `258` | `(0, 16, 52, 888)` $\to$ `956` | `70 - 1 = 69` | **`1,420`** |
| **$G_{\text{SM}}$ (with record sign): Q4 canonical matter-touching `6` species (`36c`)** | `72` | `5` | `6` | `126` | `(0, 6, 8, 75)` $\to$ `89` | `60 - 1 = 59` | **`299`** |
| **$G_{\text{SM}}$ (with record sign): `5bar + 15bar` only (`20c`, `4` SM species)** | `40` | `5` | `6` | `108` | `(0, 5, 8, 32)` $\to$ `45` | `59 - 1 = 58` | **`220`** |

**Big-picture compression from `M132` $\to$ `M137` $\to$ `M138`:**
Dropping `24` (force) and `40bar` (axial vector) from the scalar list cuts the $\mathrm{SU}(5)$ book count from `269` (`M137`) down to **`105`** (`5bar+45+15bar`) or **`54`** (`5bar+15bar`), and cuts the $G_{\text{SM}}$ record-sign book count from `7,586` (`M137`, down from `20,748` in `M132`) all the way down to **`1,420`** (`65c`) or **`299`** (the `36c` that canonically touch matter on three ticks)!

---

## Pre-Registered Expectations Scorecard (vs. `8de0c8820`)

| Expectation | Pre-Registered Prediction (`8de0c8820`) | Computed Result (`M138`) | Verdict |
|---|---|---|---|
| **E1 (Q1 & Q2)** | Length-keeping `24` = vector force; `40bar` sits with a direction of the four (not a scalar, exits $S(0|5)$); ONLY `5bar, 45, 15bar` (`65c`) fit without a direction of the four. | Confirmed on exact $1024$-dim / factored matrices (`< 1e-12`): `24` (`\mathfrak{su}(5)`) = `Vec`; `40bar` (`80r`, `t_5=+1`) = `AxVec` (`\Gamma^\mu\Gamma_5`); ONLY `5bar, 45, 15bar` (`65c`) are scalars — **AND sharper correction vs `E1`:** the non-length-keeping half of `24` has **zero** room even in `AxVec` on `deg 0` (`t_tot = +1` vanishes on Majorana!), AND on `deg 3` volume alone `45` (`t_5=-1`) vanishes with $\delta_{ab}$! | **PASS (with sharper Majorana exclusions)** |
| **E2 (Q3)** | `0` copies of `(1,1)_0` in `5bar, 45, 15bar` (and `40bar`); only `24` had `(1,1)_0`, so no scalar VEV can break $\mathrm{SU}(5) \to G_{\text{SM}}$. | Confirmed exactly (`5bar: 0`, `45: 0`, `15bar: 0`, `40bar: 0`, `24: 1`). | **PASS** |
| **E3 (Q4)** | Canonical three-ticks pairing is strictly family-diagonal `[(1,1), (2,2), (3,3)]`; exact `48 × 48` evaluation separates which scalars touch matter vs vanish. | Confirmed — AND uncovered the stunning `t_3 \cdot t_5 = +1` selection rule: **`5bar`'s Higgs doublet `(1,2)_{-3}` decouples completely (`{}`)**, **`45`'s Higgs doublet `(1,2)_{+3}` is the unique active Higgs doublet giving diagonal `Q u^c, Q d^c, L e^c` on all `3` families**, and exact `6/12` (`36c/65c`) species touch matter diagonally (`CKM = I`)! | **PASS (+ major three-ticks Higgs reversal discovery)** |
| **E4 (Q5)** | `SU(5)` `5bar+45+15bar` around `100–160` (`yuk=42c, names=30`); `G_SM` around `1,000–3,000`, all multinomial-verified. | Exact **`105`** (`SU(5)` `65c`; `54` for `5bar+15bar`) and **`1,420`** (`G_SM` `65c`; `299` for Q4-touching `36c`; `220` for `5bar+15bar`), all multinomial-verified! | **PASS** |
| **E5 (Scope)** | Strictly blind, `0 of 19`, zero empirical inputs, sealed `9d6d3a78...` untouched. | Confirmed. | **PASS** |
