# M157 Strict Count — Both Sides to the Fuller End, the Rule About Terms, Four Proposed Mergers, and Conditions on Free Numbers (`P-931`, `P-933`)

- **Seat:** `agy-002` (`P-885` code: `fam3-v1-high-03`)
- **Card:** `M157` (`origin/main` @ `fac13b2a8`, `P-931`, `P-933`, strict)
- **Pre-registration & Verification:**
  - [`EXPECT_M157.md`](./EXPECT_M157.md) committed strictly unread at **`fbca947c6`** (`SHA-256 2961569c866ba321fa432e6469ecbd7ad975b00a26c772dcca49f054013f5e77`) before fetching `fac13b2a8` or reading `docs/THE_ARGUMENT.md` or `B2088`. All `sealed/` files remain strictly unread.
  - Standalone verifier [`m157_audit.py`](./m157_audit.py) and raw transcript [`m157_audit_run.txt`](./m157_audit_run.txt) independently verified every potential, zero-mode, Killing-form, Witten-anomaly, and 2D point-anomaly calculation to `< 1e-12`. Strictly **`0 of 19`**.

---

## Executive Summary

1. **Question 1 (Both sides to the fuller end — SM forces, 3 families, and a light Higgs doublet giving mass):**
   - **Plain 4D $SU(5)$ (Georgi–Glashow $\Sigma_{24} + \mathbf{5}_H$):** **`12` choices + `1` whole number (`three`)** (Rule $\alpha$, Q4-strict, T0; `+4` over `8 + 1`).
   - **Closed History (`B2088` using its own `24` + `5`):** **`17 + 0`** charitable Line 5 / **`18 + 0`** strict Line 5 (`16 + 0` / `17 + 0` with Merger `(a)` granted; **`+1` more** if preventing color/charge-breaking VEVs of `40-bar` & `3*10-bar` is charged). Using `B2087`'s record sign instead is **no shorter** (`18 + 0` / `19 + 0`, because Test 2 proves `B2088`'s place-derivation `5` has `3` light triplets AND `3` light doublets under `B2087`'s sign — no geometric doublet-triplet splitting!).
   - **Net gap to the fuller end:** `B2088` genuinely narrows the gap by `2` choices (since `24` and `5` are already on its list, plus `1` if Merger `(a)` is accepted), from `+7`/`+8` down to **`+4` to `+6` choices** (`+5` to `+7` charging no-CCB for `40-bar, 3*10-bar`) to eliminate **`1` whole number (`three`)**.
2. **Question 2 (Rule about terms vs. Line 5):** **STRICTLY TWO DIFFERENT LINES** (never merged!). Under background QFT convention T0: `0` on both sides for terms (`0` net difference); under explicit convention T1: `+1` on **both** sides for terms, while Line 5 (for fields) stays separate on the history side (`0` net saving to the history).
3. **Question 3 (Four proposed mergers):**
   - **(a) `Line 10 + Line 11` (`T^2 = 1` + no axis):** **CAN BE `1` LINE** under the board's existing `E03` convention (`T^2 = 1` literally means smooth manifold filling with exponent `1`, vs. $(T^2)^n = 1$ for an axis of order $n \ge 2$; still `2` lines if `odd` is split from `T^2 = 1` closure).
   - **(b) `Line 3` (`E09`, gauging $SU(5)$) from Killing rank `24`:** **STRICTLY `2` LINES.**
   - **(c) `Line 15` (`B5`, whole sort / closure) from bosonic even derivations acting on matter:** **STRICTLY `2` LINES.**
   - **(d) `Line 12` (`E16`, nothing runs along history) from point-anomaly checks:** **STRICTLY `2` LINES.**
4. **Question 4 (Condition on a free number, e.g. $m_H^2 < 0$, $\lambda_2 > 0$):** **YES — `1` choice each**, applied identically on both sides (already built into `THE_ARGUMENT.md` Lines 6–7!).

---

## 4. Question 4 First — Is a Condition on a Free Number a Choice?

**Signed verdict: YES — `1` choice per independent phase-selecting condition, applied identically on both sides.**

- **Discrete sign inequalities** ($m_H^2 < 0$ for EWSB; $\mu_\Sigma^2 < 0$ for $SU(5)$ breaking; $\lambda_2 > 0$ selecting `3 + 2` over `4 + 1` in $V(\Sigma_{24}) = -\mu_\Sigma^2\operatorname{Tr}\Sigma^2 + \lambda_1(\operatorname{Tr}\Sigma^2)^2 + \lambda_2\operatorname{Tr}\Sigma^4$, verified in `m157_audit.py` Test 1: $\operatorname{Tr}\hat\Sigma_{3+2}^4 = 7/30 < 13/20 = \operatorname{Tr}\hat\Sigma_{4+1}^4 \implies V_{\min}(3+2) < V_{\min}(4+1) \iff \lambda_2 > 0$):
  - *Refutability test:* Someone can accept the entire Lagrangian and choose $m_H^2 > 0$ (unbroken phase: zero fermion masses) or $\lambda_2 < 0$ (`4 + 1` phase: $SU(4)\times U(1)$). Each is a binary discrete phase pick (`1` choice).
  - *Consistency with the existing board:* `THE_ARGUMENT.md` Lines 6 and 7 ALREADY charge *"something parts the letters"* ($\mu_\Sigma^2 < 0$) and *"into three and two"* ($\lambda_2 > 0$) as **`2` choices** on both sides! Not charging $m_H^2 < 0$ while charging $\mu_\Sigma^2 < 0$ and $\lambda_2 > 0$ would contradict the board's own rule.
- **Fine-tuning / continuous equality conditions** (doublet-triplet splitting $m_H^2 + \beta v_\Sigma^2 + \frac{9}{30}\alpha v_\Sigma^2 \approx 0$ with $\alpha < 0$, Test 1): **a fortiori YES — `1` choice** (measure-zero tuning of free constants, refusable by generic values that leave both $H_2$ and $H_3$ heavy at $M_{\text{GUT}}$).

---

## 2. Question 2 — The Rule About Terms vs. Line 5

- **Is *"write every term that the symmetry allows"* a line?**
  - **Convention T0 (Background QFT — used in `M144`–`M155`):** `0` lines on **both** sides (part of the shared QFT action language, alongside 4D Poincaré invariance and unitarity).
  - **Convention T1 (Explicit EFT rule):** `1` line on **both** sides (refusable by taking renormalizable-only terms in 4D, `sm3`'s third rule, or a single fixed algebra product as in `B2084` / `B2087` §5).
- **Are *"every allowed term"* (for the action) and Line 5 (*"what can be there is on one list, each once, and all of it that can stand does"*, for fields) ONE line or TWO?**
  - **STRICTLY TWO DIFFERENT LINES — never one!**
  - *Refutability proof in both directions:*
    1. **Accept all allowed terms, refuse all allowed fields:** Plain 4D $SU(5)$ EFT (`B2086` §3) writes every symmetry-allowed operator while refusing extra anomaly-free fields (`E17`).
    2. **Accept all allowed fields on the closed list, refuse all allowed terms:** `B2084` and `B2087` §5's right-hand column keep the algebra's fields while refusing arbitrary local terms in favor of *"the algebra's own product and measure"*.
    3. **Structural mismatch:** Line 5 applies inside a **finite closed fence** (*"on one list, each once"*), whereas *"every allowed term"* is an **infinite unfenced EFT tower** in 7D.
- **Result on both sides:** Under T0: Plain = `0` (terms) + `1` (`E17`); History = `0` (terms) + `1` charitable / `2` strict (Line 5). Under T1: Plain = `2` (`1` terms + `1` `E17`); History = `2` charitable / `3` strict (`1` terms + `1`/`2` Line 5). **Zero net saving to the history under either convention.**

---

## 3. Question 3 — Four Proposed Mergers (One Line or Two?)

### (a) Line 10 (*"closes after an odd number of exchanges, along the turn done twice"*) + Line 11 (*"has no axis"*)
- **Signed verdict: CAN BE `1` LINE** under the board's existing `E03` convention (`-1` on `THE_ARGUMENT.md`).
- *Why:* On a punctured-torus bundle over $S^1$, smooth manifold Dehn filling along the slope $T^2$ literally imposes **$T^2 = 1$** (exponent `1`, zero cone angle, **no axis**); an orbifold axis of order $n \ge 2$ is a *different* closure relation **$(T^2)^n = 1$** (e.g. $T^6 = 1$ on the single tick `LP`). Thus saying *"closes along $T^2 = 1$"* already excludes axes without adding an extra premise beyond `E03`.
- *Caveat:* Under a fully atomic split (refusing `E03`'s original bundling), *"odd number of exchanges"* (`1`) and *"closes smoothly along $T^2 = 1$"* (`1`) are still **`2` lines** (someone can accept smooth $T^2 = 1$ closure for an *even* history, or accept an *odd* history closing along $\ell = 1$ or $(T^2)^3 = 1$).

### (b) Line 3 (*"the force turns the letters into one another"*, `E09`) if all standing changes are there and just `24` keep a length
- **Signed verdict: STRICTLY `2` LINES** (Line 3 CANNOT merge away).
- *Three independent proofs (Test 3):*
  1. **Global Lie algebra $\neq$ local gauge field:** Our explicit `64 x 64` Killing form on $S(5)_{\text{even}} = \mathfrak{sl}(5) \ltimes \overline{\mathbf{40}}$ confirms rank `24` with $\|K|_{\overline{\mathbf{40}}}\| = 0.00$ — **but** `B2088` §1 itself already puts that `24` into the scalar list! Promoting the Killing-nondegenerate `24` from a global algebra / scalar into a **dynamical spin-1 Yang–Mills gauge field $A_M$** is a genuinely refusable choice (without it, there are no gauge anomalies and Line 4's $N = 5, D = 4$ collapses).
  2. **Compact $\mathfrak{su}(5)$ vs. non-compact $\mathfrak{sl}(5, \mathbb{C})$:** The Berezin measure on $\Lambda^*(\mathbb{C}^5)$ preserves $SL(5, \mathbb{C})$, whose Killing form is **indefinite** (signature `(14+, 10-)` on $\mathfrak{sl}(5, \mathbb{R})$ and `(24+, 24-)` on $\mathfrak{sl}(5, \mathbb{C})$ as a real algebra, Test 3). Positive-norm gauge kinetic energy requires choosing the compact real form $\mathfrak{su}(5)$ (a Hermitian inner product on $\mathbb{C}^5$).
  3. **Plain-theory symmetry:** Even if Killing-nondegenerate automorphisms of $\Lambda^*(\mathbb{C}^N)$ were declared gauged for free, the Plain Theory (`P02`) would claim the exact same `-1` line from $\operatorname{Der}_0(\Lambda^*(\mathbb{C}^N))$!

### (c) Line 15 (*"a sort stands whole, or closed under every ordinary change"*, `B5`) if the ordinary changes are there and act on what is there
- **Signed verdict: STRICTLY `2` LINES** (Line 15 CANNOT merge away).
- *Proof by explicit counterexample (Test 4):* The 4D $SU(5)$ QFT containing the `24` gauge bosons, **all `112` `B2088` scalars** (`24, 40-bar, 3*5, 3*10-bar, 3*1`), and the **`43`-state fermion set** (`3*1 + 2*10 + 3*5bar + L_5b_R`, i.e., `2` generations + `5 + 5bar` + `3*1`) is **100% consistent, unitary, and anomaly-free** ($SU(5)^3 = 0$, `10` $SU(2)_L$ Weyl doublets = EVEN $\implies$ zero Witten anomaly!). In a QFT, bosonic scalars couple via Yukawa terms; they do **not** act as non-unitary super-Lie symmetries forcing the fermion list to be closed under $\overline{\mathbf{40}}$ (as `B2085` §6.7 itself acknowledged).

### (d) Line 12 (*"nothing runs along the history"*, `E16`) if whatever runs there is asked for at the two points
- **Signed verdict: STRICTLY `2` LINES** (Line 12 CANNOT merge away).
- *Proof by explicit $T^2 = 1$ counterexample (Test 5):* Take the flat holonomy $V_T = P_{1+4} = \operatorname{diag}(+1, -1, -1, -1, -1) \in SU(5)$ along the run $T$ (note $\det P_{1+4} = +1$ and $V_T^2 = I_5$, valid with **no axis**!). At **both** special points $p_1 = \operatorname{Fix}(T)$ and $p_2 = \operatorname{Fix}(T\ell)$, the unbroken group is $SU(4) \times U(1)$, and on $\Lambda^{\text{even}}(\mathbb{C}^5)$ in **$D = 2$** (`8` $L$ states, `8` $R$ states):
  - 2D gravitational anomaly $n_L - n_R = 8 - 8 = \mathbf{0}$,
  - 2D $SU(4)^2$ anomaly $= \mathbf{0.00}$,
  - 2D $U(1)^2$ anomaly $= \mathbf{0.00}$,
  - 2D mixed anomaly $= \mathbf{0.00}$.
  Thus asking anomalies at the two special points **fails** to block $V_T = P_{1+4}$ in $D = 2$ (breaking Line 4's uniqueness of $D = 4$!), and also fails to exclude flat record Wilson lines (`B2087` Theorem 3) or smooth non-flat $A_m$.

---

## 1. Question 1 — Both Sides Counted Strictly to the Fuller End

**Target end:** Standard Model gauge forces $SU(3)\times SU(2)\times U(1)_Y$, three chiral families with their charges, and a light Higgs doublet with a VEV that gives mass to $u, d, e$.
*(All rows use Rule $\alpha$ + Q4-strict + Convention T0. Add `+1` to ALL rows under Convention T1; add `+1` to ALL rows under Rule $\beta$.)*

### 1.1 Plain 4D $SU(5)$ — Route P1 (Georgi–Glashow: $\Sigma_{24} + \mathbf{5}_H$)
- **Pre-split base** (`P01, P02, P04, P05, P06 [E17], P09 + three`): **`6` choices + `1` whole number (`three`)**.
- **Dynamical split (`+3` choices):** real adjoint scalar $\Sigma_{24}$ (`+1`), $\mu_\Sigma^2 < 0$ so $\Sigma_{24}$ gets a VEV (`+1`, Q4), $\lambda_2 > 0$ so `3 + 2` beats `4 + 1` (`+1`, Q4 — Test 1). *(Replaces abstract `P07, P08` [`2`] with `3` dynamical lines: `+1` net.)*
- **Mass-giving doublet (`+3` choices):** complex fundamental scalar $\mathbf{5}_H$ (`+1`), doublet-triplet splitting fine-tuning (`+1`, Q4 — Test 1), EWSB sign $m_{H_2}^2 < 0$ (`+1`, Q4).
- **Total Plain Route P1:** **`12` choices + `1` whole number (`three`)**.
  *(Alternative Plain Route P2 — abstract half-turn `P07+P08` + $\mathbf{5}_H$ + parity pick + EWSB = `11 + 1`, though an abstract half-turn has no space to act on in 4D; if Q4 sign inequalities were unpriced while keeping `3+2` and doublet-triplet tuning, P1 would be `10 + 1`.)*

### 1.2 Closed History — Route H1 (`B2088` Using Its Own `24` + `5`)
- **Pre-split `B2088` base** (`THE_ARGUMENT.md` Lines `1`–`5`, `8`–`15`): **`13 + 0`** charitable Line 5 / **`14 + 0`** strict Line 5 (or **`12 + 0` / `13 + 0`** with Merger `(a)` granted).
- **Saved vs. Plain P1 (`-2` choices):** Neither `24` nor `5` needs to be put in as a new field — both are already on `B2088`'s `112`-scalar list!
- **Still owed by the exact same Q4 cuts (`+4` choices):**
  1. `24` has a VEV ($\mu_{24}^2 < 0$, `+1`),
  2. `24` aligns in `3 + 2` over `4 + 1` ($\lambda_2 > 0$, `+1`),
  3. Doublet-triplet splitting for one doublet of `5` (`+1` — when `24` does the split, there is NO geometric doublet-triplet splitting; `B2088` §3 admits *"it is not said why the one doublet is not [heavy]"*),
  4. EWSB sign $m_{H_2}^2 < 0$ (`+1`).
- **Subtotal for Route H1:** **`17 + 0`** charitable / **`18 + 0`** strict (or **`16 + 0` / `17 + 0`** with Merger `(a)`).
- **`B2088`-only vacuum & reading caveats (not present in Plain P1):**
  - **No color/charge-breaking VEVs (`+1` bundled, or `+4` per irrep):** `B2088` also brings in charged scalars **`40-bar` and `3 x 10-bar`** (`70` colored/charged states!). Under Q4, keeping $m_{40}^2 > 0$ and $m_{10,i}^2 > 0$ so $SU(3)_c \times U(1)_{\text{em}}$ is not broken is an extra sign choice (`+1` bundled $\implies$ **`18 + 0` / `19 + 0`**, or **`17 + 0` / `18 + 0`** with Merger `(a)`).
  - **Scalar reading choice (`B2088` §6.1, `+1` if charged):** Picking even derivations as scalars (which contain `24` and `5`) over odd $d$-changing derivations (which contain no `24`).

### 1.3 Closed History — Route H2 (`B2087` Record Sign for Split + `5` for Mass)
- **Critical catch verified in Test 2 (`m157_audit.py`):** On `F^3` (`Pbca`) under `B2087`'s record sign, `B2088`'s place-derivation scalar `5` ($\Omega^*(N; TN) \otimes \mathbf{5}$) has **`3` light color triplets $H_3$ (`dx1(x)d1, dx2(x)d2, dx3(x)d3`) AND `3` light weak doublets $H_2$ (`dx2(x)d3, dx3(x)d2, vol(x)d1`)**! **It does NOT achieve geometric doublet-triplet splitting!**
- **Sub-route H2a (`B2087` sign + `B2088`'s `5`):** Replaces Line 12 (`E16`) + `24`-split (`3` lines) with `B2087`'s `S1`–`S4` (`4` lines strictly, or `3` bundled per `M155`), and **still** owes doublet-triplet splitting (`+1`) + EWSB (`+1`) $\implies$ **`18 + 0`** charitable / **`19 + 0`** strict (`17 + 0` / `18 + 0` bundled `S2+S3`, or `-1` with Merger `(a)` — plus `+1` for no-CCB on `40-bar, 3*10-bar`).
- **Sub-route H2b (`B2087` sign + `B2087` §4 separate 1-form scalar `5`):** Geometric doublet-triplet splitting saves `-1` fine-tuning (Test 2 confirms `0` triplets, `1` doublet `dx1`), **but** pays `+1` to add the separate 1-form field $\Omega^1(N)\otimes \mathbf{5}$ (not on `B2088`'s list!) AND `+1` for *"$T$ turns it round"* (`B2087` §4) $\implies$ **`+1` net more expensive** than H2a (`19 + 0` / `20 + 0`; or **`17 + 1` / `18 + 1`** built on the `14 + 1` board instead of `B2085`/`B2088`).

### 1.4 Clean Side-by-Side Comparison to the Fuller End (Rule $\alpha$, Q4-Strict, T0)

| Road to the Fuller End | Choices | Whole Numbers | Gap vs. Plain P1 (`12 + 1`) |
|---|---|---|---|
| **Plain 4D $SU(5)$ P1 ($\Sigma_{24} + \mathbf{5}_H$)** | **`12`** | **`1` (`three`)** | baseline |
| **History H1 (`B2088` `24` + `5`, no Merger `(a)`, no CCB charge)** | **`17`** (char.) / **`18`** (strict) | **`0`** | **`+5` / `+6` choices, `-1` number** |
| **History H1 (`B2088` `24` + `5`, WITH Merger `(a)`, no CCB charge)** | **`16`** (char.) / **`17`** (strict) | **`0`** | **`+4` / `+5` choices, `-1` number** |
| **History H1 (`B2088` `24` + `5`, WITH Merger `(a)` + `+1` no-CCB for `40-bar, 3*10-bar`)** | **`17`** (char.) / **`18`** (strict) | **`0`** | **`+5` / `+6` choices, `-1` number** |
| **History H2a (`B2087` sign `S1–S4` + `B2088` `5`, WITH Merger `(a)`)** | **`17`** (char.) / **`18`** (strict) | **`0`** | **`+5` / `+6` choices, `-1` number** |
| **History H2b (`B2087` sign + `B2087` §4 1-form `5`, on `14 + 1` board)** | **`17`–`18`** | **`1` (`three`)** | **`+5` to `+6` choices, `0` numbers** |

*(If Q4 sign inequalities were NOT charged — keeping `3+2` and doublet-triplet tuning — subtract `2` from Plain P1 [`10 + 1`] and subtract `2` from History H1 [`15 + 0` / `16 + 0`, or `14 + 0` / `15 + 0` with Merger `(a)`]: the exact `+4` to `+6` choice gap is unchanged!)*

**Bottom line:** Going to the fuller end honestly credits `B2088` for bringing `24` and `5` along on its list (`-2` choices relative to Plain P1), and Merger `(a)` (`T^2 = 1` = no axis) can save `1` more line under `E03`'s convention — while Mergers `(b), (c), (d)` and the term-rule merger all fail strictly, and `B2088`'s `5` does not split doublet from triplet under `B2087`'s sign. To the fuller end, the closed-history road stands **`4` to `6` choices longer** (`5` to `7` charging no-CCB on `40-bar, 3*10-bar`) than Plain 4D $SU(5)$ to eliminate `1` whole number (`three`).

0 of 19.
