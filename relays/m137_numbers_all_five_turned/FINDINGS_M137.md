# Card M137 (Blind, B2098, P-933, 0 of 19): How Many Numbers Stay Free If All Five Letters Are Turned

- **Seat / branch:** `fam3-v1-high-02` (`agy-exp`), `agy/self-consistent-loop-2026-11-11`
- **Card:** `M137` (blind, `B2098, P-933`, strictly data-free, `0 of 19`; main's sealed count `57e448b1...` was **not** read)
- **Pre-registered expectations:** [EXPECTATIONS.md](EXPECTATIONS.md) committed and pushed at `27f4807c7` before reading `B2098` or writing/running any code.
- **Verification script & machine output:**
  - [m137_numbers_all_five_turned.py](m137_numbers_all_five_turned.py)
  - [m137_numbers_all_five_turned_run.json](m137_numbers_all_five_turned_run.json)
  - Plate data (both validated with `plate.seat_data_problems == []`):
    - [m137_book_counts_comparison.plate-data.json](m137_book_counts_comparison.plate-data.json)
    - [m137_laws_and_scalar_breakdown.plate-data.json](m137_laws_and_scalar_breakdown.plate-data.json)

---

## Executive Summary

| Question | `M126` (`B2088/B2089`, `0` turned, $\mathrm{SU}(5)$) | `M132` (`B2095`, `2` turned, $G_{\text{SM}}$) | **`M137` (`B2091/B2098`, all `5` turned)** |
|---|---|---|---|
| **Q1 — Books, $\mathrm{SU}(5)$ (no record sign)** | `1,693` (ord real) / `2,618` (odd real) | — | **`269`** (`129` scalars: `1×24` real; `1×40bar, 1×5bar, 1×45, 1×15bar` complex; **`0` neutral scalars!**) |
| **Q2 — History's own language (laws $d + X$ beside $d$)** | `2` (deg `+1`) / `3` (const unrestr.) | `2` / `3` (const); `8` / `15` (nilp. vol.) | **`0` laws beside $d$, `0` numbers** (both constant AND volume: $d$ stands alone!) |
| **Q3 — With sign on two records (Q2: laws)** | — | — | **NO CHANGE — still `0` laws beside $d$, `0` numbers!** |
| **Q3 — With sign on two records (Q1: books, $G_{\text{SM}}$)** | — | `20,748` / `27,001` (ord); `23,743` / `28,265` (odd) | **YES — explodes `28×–35×`!** **`7,586`** (`8,043` neutral cplx) under exact `24`-real split (`dim V = 234`); **`9,367`** (`9,903` neutral cplx) under uniform `2×(3,2)_{-5}` reading (`dim V = 246`)! |

---

## 1. As Books Write a Theory ($\mathrm{SU}(5)$, Exact `M126` / `B2089` Rules)

### 1.1 Calibration & Exact Computation

Our exact Weyl-$S_5$ Polya–Molien engine (independently cross-checked to the exact integer at every order `1..4` by multinomial species-by-species expansion) first reproduces all six `B2089` benchmarks identically: `[23, 4, 1693, 2546, 2618, 3726]`.

Applied to `B2091`'s third way (all five letters turned):
- **Force:** $\mathrm{SU}(5)$ (`g_5, \theta_5` = `2` raw gauge numbers).
- **Matter (`48` Weyl states):** `3 × (1 + 10 + 5bar)` (`dim G_F_ferm = 27`).
- **Scalars ("what moves a letter", `129` states, $\dim V_{\mathbb{R}} = 234$, ZERO neutral scalars `1`):**
  - Real (`1` species): `1 × 24` (on the constant; `dim O(1) = 0`).
  - Complex (`4` species): `1 × 40bar` (on the constant) + `1 × 5bar`, `1 × 45`, `1 × 15bar` (on the volume) (`dim U(1)^4 = 4`).
- **Exact term-by-term breakdown:**
  - Gauge: **`2`** ($g_5, \theta_5$; $\theta_5$ is **not** rotated away).
  - Fermion masses: **`6` complex (`12` real)** (`3 × 1` Majorana).
  - Yukawas (`2` of matter + `1` scalar): **`42` complex (`84` real)** (`24` on `5bar`, `12` on `45`, `6` on `15bar`, `0` on `24`, `0` on `40bar`).
  - Scalar potential orders `(1, 2, 3, 4)`: **`(0, 5, 21, 176)`** $\implies$ **`202`** real terms (`0` tadpoles, no neutral-real vs neutral-complex ambiguity!).
  - Continuous renamings: `dim G_F = 27 + 0 + 4 = 31`, with **`0` unbroken** continuous symmetries $\implies$ **`31`** broken names.

$$\text{Free real numbers} = 2 + 12 + 84 + 202 - 31 = \mathbf{269}.$$

**Why `269` is `6.3×–9.7×` SMALLER than `M126` (`1,693` / `2,618`) despite having MORE scalar states (`129` vs `112` / `113`):**
Turning all five letters kills all `48` even place-scalars (`3×(1 + 5 + 10bar)`), eliminating every multi-copy scalar species (`3`-copy and `4`-copy multiplicities whose quartics scale as $m^4$) and all `3` neutral singlets! Every single surviving scalar irrep appears **once** (`1×24, 1×40bar, 1×5bar, 1×45, 1×15bar`), cutting Yukawas from `126–168c` down to `42c` and quartics from `1,281–2,059` down to `176`!

*(Sensitivity checks: dropping the `24` force adjoint [`105` complex scalars: `40bar, 5bar, 45, 15bar`] gives `pot = (0, 4, 12, 98) = 114`, `names = 31` $\implies$ **`181`** free numbers; treating `24` as complex too [`dim V = 258`] gives `pot = (0, 7, 32, 300) = 339`, `names = 32` $\implies$ **`405`** free numbers.)*

---

## 2. In the History's Own Language: Laws $d + X$ Beside $d$ Under $T = (-I_3;\; -I_5)$

Under $T = (-I_3;\; -1, -1, -1, -1, -1)$, every odd generator — all three form differentials $dx_1, dx_2, dx_3$ AND all five letters $\theta_1, \dots, \theta_5$ (and their removals $\partial_1, \dots, \partial_5$) — flips sign. Therefore, on **any** divergence-free letter derivation $\omega_p \otimes (\theta_{i_1}\cdots\theta_{i_k}\partial_a)$ of form degree $p \in \{0, 1, 2, 3\}$ and letter degree $k \in \{0, 1, 2, 3, 4\}$:
$$\text{total parity} \equiv p + k + 1 \pmod 2, \qquad T(\omega_p \otimes \theta^k \partial_a) = (-1)^p (-1)^{k-1} = (-1)^{p + k + 1} = (-1)^{\text{total parity}}.$$

Exact verification across all `(p, k)` slots (`B2091` Theorem 2):
- **On the constant (`p = 0`):** All `65` odd derivations ($S_0 \oplus S_2 \oplus S_4$: `5 + 45 + 15`) have $T = -1 \implies$ **`0` survive**! (The `64` even derivations $S_1 \oplus S_3$: `24 + 40` have $T = +1$.)
- **On the volume (`p = 3`):** All `64` odd derivations ($\mathrm{vol}_3 \otimes (S_1 \oplus S_3)$: `24 + 40`) have $T = (-1)(+1) = -1 \implies$ **`0` survive**! (The `65` even derivations $\mathrm{vol}_3 \otimes (S_0 \oplus S_2 \oplus S_4)$: `5 + 45 + 15` have $T = +1$.)

**Answer to Q2:** **NO law beside $d$ stands — neither on the constant (`0`) nor on the volume (`0`).** The law $d$ stands completely alone, with **`0` continuous numbers** (both keeping the degree and without keeping the degree). Unlike `M126` (`2` / `3`) and `M132` (`2` / `3` on the constant, plus `8` / `15` on the nilpotent volume branch), turning all five letters eliminates **every** Lie-algebra deformation $X_2$, every $X_0, X_4$, and every volume deformation $\mathrm{vol}_3 \otimes Z$ simultaneously!

---

## 3. Does a Sign on the Two Records That Two Letters Carry Change Either Count?

In `B2098` (section 5, `with_the_sign.py`), adding a flat $\mathbb{Z}_2$ sign on the two records carried by two of the five letters (`letters 3, 4` weak) parts the force $\mathrm{SU}(5) \to G_{\text{SM}} = \mathrm{SU}(3)\times\mathrm{SU}(2)\times\mathrm{U}(1)_Y$ while leaving all three matter families whole (`48` Weyl states) and leaving **all `129` even letter-changes standing once each** (`65` record-even on `deg 0, 3` + `64` record-odd on `deg 1, 2`).

### 3.1 On Q2 (History's Own Language): **NO CHANGE — Still `0` Laws Beside $d$, `0` Numbers!**

Because the identity $T(\omega_p \otimes \theta^k \partial_a) = (-1)^{p + k + 1} = (-1)^{\text{total parity}}$ holds for **all four form degrees $p \in \{0, 1, 2, 3\}$**, moving the `64` record-odd letter derivations onto `deg 1` and `deg 2` does **not** let a single odd letter derivation survive $T$:
- Record-even odd laws on `deg 0, 3`: **`0`** (`65` killed by $T = -1$).
- Record-odd odd laws on `deg 1, 2`: **`0`** (`64` killed by $T = -1$).
- Total laws beside $d$: **`0`** (still **`0` numbers**).

### 3.2 On Q1 (Language of Books): **YES — Explodes `28×–35×` (`269` $\longrightarrow$ `7,586` / `9,367`)!**

Because the record sign acts on the five letters as $(+1, +1, +1, -1, -1) = (-1)^{2 j_{\mathrm{SU}(2)}}$, which is **already the center $-I_2 \in \mathrm{SU}(2)_L$ of $G_{\text{SM}}$**, every $G_{\text{SM}}$-invariant operator automatically preserves the record $\mathbb{Z}_2$ sign! Thus the record sign imposes **zero** selection rules beyond $G_{\text{SM}}$ itself — while shattering the `5` $\mathrm{SU}(5)$ scalar multiplets (`24, 40bar, 5bar, 45, 15bar`) into `19` independent $G_{\text{SM}}$ species (`3` self-conjugate: `(8,1)_0, (1,3)_0, (1,1)_0` + `16` complex species, including **`2`** Higgs-charge doublets `(1,2)_{-3}` from `5bar` and `45`, and now **`1` neutral scalar `(1,1)_0`** from `24`!) and enlarging the gauge sector from `2` to `5` ($g_3, g_2, g_1, \theta_3, \theta_2$, with both $\theta_3, \theta_2$ physical since `B` and `L` are broken!).

Calibrated first on the Standard Model (`19` exact) and $G_{\text{SM}}$ force+matter alone (`6` exact), with independent multinomial species cross-checks exact at orders `1..4`:

| Q3 $G_{\text{SM}}$ Theory (`B2098` with sign on two records) | $\dim V_{\mathbb{R}}$ | Gauge ($\theta$ rot.) | Fermion masses (c) | Yukawas (c) | Scalar pot. `(1, 2, 3, 4)` | Broken names ($G_F - \text{unbr.}$) | **Free (tadpoles shifted)** | Free (tadpoles kept) |
|---|---:|---:|---:|---:|---|---:|---:|---:|
| **SM calibration** (`1` Higgs, no $\nu^c$) | 4 | 5 (`1`: $\theta_2$) | 0 | 27 | `(0, 1, 0, 1)` | `46 - 4 = 42` | **`19`** | 19 |
| **$G_{\text{SM}}$ force + matter alone** | 0 | 5 (`2`: $\theta_3,\theta_2$) | 6 | 0 | `(0, 0, 0, 0)` | `54 - 43 = 11` | **`6`** | 6 |
| **Q3 — Exact `24`-real split (`1×(3,2)_{-5}`), `(1,1)_0` real** | **234** | 5 (`0`) | 6 | 294 | `(1, 28, 384, 6647)` | `79 - 1 = 78` | **`7,586`** | 7,587 |
| **Q3 — Exact `24`-real split (`1×(3,2)_{-5}`), `(1,1)_0` complex** | 235 | 5 (`0`) | 6 | 300 | `(2, 30, 414, 7061)` | `80 - 1 = 79` | **`8,043`** | 8,045 |
| **Q3 — Uniform `with_the_sign.py` (`2×(3,2)_{-5}`), `(1,1)_0` real** | 246 | 5 (`0`) | 6 | 294 | `(1, 31, 457, 8355)` | `82 - 1 = 81` | **`9,367`** | 9,368 |
| **Q3 — Uniform `with_the_sign.py` (`2×(3,2)_{-5}`), `(1,1)_0` complex** | 247 | 5 (`0`) | 6 | 300 | `(2, 33, 490, 8845)` | `83 - 1 = 82` | **`9,903`** | 9,905 |
| *Sensitivity: record-even `65` scalars only (`(1,1)_0` real)* | 118 | 5 (`0`) | 6 | 150 | `(1, 15, 99, 895)` | `66 - 1 = 65` | *`1,261`* | *1,262* |

**Why both `7,586` (`dim V = 234`) and `9,367` (`dim V = 246`) are reported side by side:**
- In Q1 (`SU(5)`), `24` is a **real** representation (`24` real dof), so $\dim V_{\mathbb{R}} = 24 + 2(40 + 5 + 45 + 15) = \mathbf{234}$. Decomposing that exact real `24` under $G_{\text{SM}}$ gives `(8,1)_0 + (1,3)_0 + (1,1)_0` (`12` real) + **`1` complex `(3,2)_{-5}`** (`12` real), preserving the exact **`dim V_R = 234`** and yielding **`7,586`** (`8,043` if `(1,1)_0` is made complex).
- By contrast, reading every complex irrep in `with_the_sign.py` as its own complex scalar field (the mechanical rule used in `M132` Reading 2, where `(3,2)_{-5}` and `(3bar,2)_{+5}` in $S_1^-$ merged into **`2` complex `(3,2)_{-5}`**!) gives `dim V_R = 246` and **`9,367`** (`9,903` if `(1,1)_0` is made complex).
- **In every reading, the lesson is unmistakable:**
  1. Moving from `B2095` (`M132`) to `B2098` (`M137`) **dramatically improves both languages**: in books, `20,748–28,265` drops to **`269`** ($\mathrm{SU}(5)$) or **`7,586–9,903`** ($G_{\text{SM}}$ with record sign — `2.5×–3×` smaller than `M132`!); in the history's own language, `2 / 3 / 15` drops all the way to **`0`** ($d$ completely rigid, with or without the record sign!).
  2. Yet in the language of books, **parting the force via the sign on the two records still inflates `269` by `28×–35×` into `7,586–9,367`** (nearly all of it pure scalar quartics: `6,647` / `8,355`), while leaving the massless sector unchanged at the exact same `57` known states (`0` protected scalars) — sharpening the contrast with the history's own language (**`0` numbers**) even further!

---

## Pre-Registered Expectations Scorecard (vs. `27f4807c7`)

| Expectation | Pre-Registered Prediction (`27f4807c7`) | Computed Result (`M137`) | Verdict |
|---|---|---|---|
| **E1 (Q1)** | `B2089` calibration `[23, 4, 1693, 2546, 2618, 3726]` exact; `fmass = 6c`, `yuk = 42c`, `pot[1] = 0`, `names = 31`; total strictly `< 1,693` (in the hundreds), exact multinomial match. | Calibration exact; `fmass = 6c`, `yuk = 42c`, `pot = (0, 5, 21, 176) -> 202`, `names = 31 - 0 = 31` $\implies$ **`269`** (exact multinomial match)! | **PASS** |
| **E2 (Q2)** | `0` odd letter derivations survive $T = (-I_3; -I_5)$ on constant (`0/65`) and volume (`0/64`) $\implies$ **`0` laws beside $d$, `0` numbers**. | Confirmed (`const_odd_Tplus = 0`, `vol_odd_Tplus = 0`; `B2091` Thm 2 identity verified on all `(p, k)`). | **PASS** |
| **E3 (Q3)** | Q2 stays **`0`**; Q1 under $G_{\text{SM}}$ changes dramatically (`all 129` vs `record-even 65` computed exactly after checking `B2098`). | Q2 stays **`0`** across all `deg 0..3`; `B2098` keeps all `129` states (`65` on `deg 0,3` + `64` on `deg 1,2`), exploding Q1 from **`269`** to **`7,586` (`8,043`)** [`24`-real, `dim V = 234`] or **`9,367` (`9,903`)** [uniform `2×(3,2)_{-5}`, `dim V = 246`] (and `1,261` on record-even `65` alone), all multinomial-verified! | **PASS** |
| **E4 (Scope)** | Strictly blind, `0 of 19`, zero empirical inputs, sealed `57e448b1...` untouched. | Confirmed (`EXPECTATIONS.md` untouched since `27f4807c7`, zero empirical inputs, sealed file untouched). | **PASS** |
