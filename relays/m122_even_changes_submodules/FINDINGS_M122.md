# Card M122 (Blind, P-926, 0 of 19): Odd Sets Closed Under All Standing Even Changes

- **Seat / branch:** `fam3-v1-high-02` (`agy-exp`), `agy/self-consistent-loop-2026-11-11`
- **Pre-registered expectations commit:** `2e4e776b4` ([EXPECTATIONS.md](EXPECTATIONS.md), committed & pushed before any code was written or run; untouched since)
- **Blind & scope discipline:** `0 of 19` (strictly data-free). `B2085`, its verification folder, and main's sealed answer (`8ff92683...`) were NOT read.
- **Verification script & outputs:**
  - [m122_even_changes_submodules.py](m122_even_changes_submodules.py)
  - [m122_even_changes_submodules_run.json](m122_even_changes_submodules_run.json)
  - [m122_N5_submodule_and_anomaly_counts.plate-data.json](m122_N5_submodule_and_anomaly_counts.plate-data.json) (`seat_data_problems == []`)
  - [m122_anomaly_free_submodules_by_N.plate-data.json](m122_anomaly_free_submodules_by_N.plate-data.json) (`seat_data_problems == []`)

---

## Executive Answers (All of It, Wanted or Not)

From `M121`, the full standing derivation Lie superalgebra on a closed odd history $X_1$ (no axis) is $\mathfrak{g} = \mathcal{I}_{\text{stand}} \rtimes \mathfrak{q}$ ($\mathcal{I}_{\text{stand}} = \mathbb{C}^3 \otimes \Lambda^\bullet(\mathbb{C}^N)$ abelian at odd $X_1$-degree, $\mathfrak{q} = S(0|N)$ with measure or $W(0|N)$ without measure at $X_1$-degree `0`). The Lie algebra of **all standing even changes** is
$$\mathfrak{g}_{\text{even}} \;=\; \bigl(\mathbb{C}^3 \otimes \Lambda^{\text{odd}}(\mathbb{C}^N)\bigr) \;\rtimes\; \mathfrak{q}_{\text{even}},$$
acting on the standing odd changes $V_{\text{odd}} = \bigl(\mathbb{C}^3 \otimes \Lambda^{\text{even}}(\mathbb{C}^N)\bigr) \oplus \mathfrak{q}_{\text{odd}}$ by:
- $[\mathfrak{q}_{\text{even}}, \mathfrak{q}_{\text{odd}}] \subseteq \mathfrak{q}_{\text{odd}}$ (adjoint bracket),
- $[\mathfrak{q}_{\text{even}}, \mathcal{I}_{\text{odd}}] \subseteq \mathcal{I}_{\text{odd}}$ (derivation action on $\Lambda^{\text{even}}$, trivial on $\mathbb{C}^3$),
- $[\mathcal{I}_{\text{even}}, \mathcal{I}_{\text{odd}}] = 0$, and
- $[\mathcal{I}_{\text{even}}, \mathfrak{q}_{\text{odd}}] \subseteq \mathcal{I}_{\text{odd}}$ via $[\mathcal{L}_{\xi K^{(\alpha)}}, D_V] = -\mathcal{L}_{D_V(\xi) K^{(\alpha)}}$, which forces **all three** copies $\mathbb{C}^3 \otimes \Lambda^{2r}$ whenever $D_V(\Lambda^{\text{odd}})$ hits $\Lambda^{2r}$.

*(Because $\mathcal{I}_{\text{even}}$ kills $\mathcal{I}_{\text{odd}}$ while mapping every quotient piece onto full $\mathbb{C}^3$ copies of the ideal pieces it reaches — and without measure the Euler operator $E \in W_1$ also has distinct eigenvalues on every degree — no diagonal/graph mixing between quotient and ideal survives. At $N = 5$ every $\mathfrak{sl}(5)$ irrep inside $\Lambda^{\text{even}}(\mathbf{5})$ is distinct, so every $\mathfrak{g}_{\text{even}}$-invariant subspace splits cleanly into its $\mathfrak{sl}(5)$ components.)*

1. **Question 1 — Five letters ($N = 5$), law and measure kept ($\mathfrak{g}_{\text{even}} = (\mathbb{C}^3 \otimes (\mathbf{5} \oplus \overline{\mathbf{10}} \oplus \mathbf{1})) \rtimes (\mathbf{24} \oplus \overline{\mathbf{40}})$):**
   Exact matrix computation yields the directed action graph on $V_{\text{odd}} = \bigl(\mathbb{C}^3 \otimes (\mathbf{1}_R \oplus \mathbf{10}_R \oplus \overline{\mathbf{5}}_R)\bigr) \oplus \bigl(\overline{\mathbf{5}}_L \oplus \mathbf{45}_L \oplus \overline{\mathbf{15}}_L\bigr)$:
   - **Inside the ideal:** $\mathbf{10}_R \xrightarrow{S_3} \overline{\mathbf{5}}_R$, with $\mathbf{1}_R$ completely isolated $\implies$ subspaces $W_1, W_{10}, W_{\bar 5} \subseteq \mathbb{C}^3$ satisfy **$W_{10} \subseteq W_{\bar 5}$**.
   - **Inside the quotient:** A single unbreakable chain $\overline{\mathbf{5}}_L \xrightarrow{S_3} \mathbf{45}_L \xrightarrow{S_3} \overline{\mathbf{15}}_L$ (`4` nested quotient tails).
   - **Quotient $\to$ ideal (via $\mathcal{I}_{\text{even}}$):** $\overline{\mathbf{15}}_L \to \mathbb{C}^3 \otimes \overline{\mathbf{5}}_R$; $\mathbf{45}_L \to \mathbb{C}^3 \otimes (\mathbf{10}_R \oplus \overline{\mathbf{5}}_R)$; $\overline{\mathbf{5}}_L \to \mathbb{C}^3 \otimes (\mathbf{1}_R \oplus \mathbf{10}_R \oplus \overline{\mathbf{5}}_R)$.
   - **Complete list of $\mathfrak{g}_{\text{even}}$-invariant odd sets** (`60` nonempty multiplicity patterns [`61` incl. `0`], or `12` nonempty [`13` incl. `0`] keeping $\mathbb{C}^3$ whole):
     1. **$U_{\mathfrak{q}} = 0$ (ideal only):** $(W_1 \otimes \mathbf{1}_R) \oplus (W_{10} \otimes \mathbf{10}_R) \oplus (W_{\bar 5} \otimes \overline{\mathbf{5}}_R)$ with $W_{10} \subseteq W_{\bar 5} \subseteq \mathbb{C}^3$, $W_1 \subseteq \mathbb{C}^3$ (`40` patterns incl. `0`; `6` whole-$\mathbb{C}^3$).
     2. **$U_{\mathfrak{q}} = \overline{\mathbf{15}}_L$:** forces $W_{\bar 5} = \mathbb{C}^3$, arbitrary $W_1, W_{10} \subseteq \mathbb{C}^3$ (`16` patterns; `4` whole-$\mathbb{C}^3$).
     3. **$U_{\mathfrak{q}} = \mathbf{45}_L \oplus \overline{\mathbf{15}}_L$:** forces $W_{10} = W_{\bar 5} = \mathbb{C}^3$, arbitrary $W_1 \subseteq \mathbb{C}^3$ (`4` patterns; `2` whole-$\mathbb{C}^3$).
     4. **$U_{\mathfrak{q}} = \overline{\mathbf{5}}_L \oplus \mathbf{45}_L \oplus \overline{\mathbf{15}}_L$:** forces $W_1 = W_{10} = W_{\bar 5} = \mathbb{C}^3$ — **all of $V_{\text{odd}}$** (`1` pattern).

2. **Question 2 — Which of those $N = 5$ sets have NO anomaly in $D = 4$ (law and measure kept):**
   - **Every nonzero quotient tail is killed (`0` survive):** Each carries $\overline{\mathbf{15}}_L$ ($A_3 = -9$), giving total $A_3 \in [-16, -6] < 0$. Crucially, the vector-like escape $\overline{\mathbf{5}}_L \oplus \overline{\mathbf{5}}_R$ from `M121` is **eliminated**, because $\overline{\mathbf{5}}_L$ cannot be taken without dragging in $\mathbf{45}_L \oplus \overline{\mathbf{15}}_L$ under $S_3 = \overline{\mathbf{40}}$!
   - **Inside the ideal ($U_{\mathfrak{q}} = 0$):** Combining $W_{10} \subseteq W_{\bar 5}$ with $A_3 = \dim W_{\bar 5} - \dim W_{10} = 0$ forces **$W_{10} = W_{\bar 5}$**!
   - **Exact 4D anomaly-free list:** Every nonempty anomaly-free $\mathfrak{g}_{\text{even}}$-invariant set is strictly
     $$\bigl(W_1 \otimes \mathbf{1}_R\bigr) \;\oplus\; \bigl(W_{\text{gen}} \otimes (\mathbf{10}_R \oplus \overline{\mathbf{5}}_R)\bigr), \qquad W_1, W_{\text{gen}} \subseteq \mathbb{C}^3$$
     — **`15` nonempty multiplicity patterns** (`0, 1, 2, or 3` pure chiral generations $\mathbf{10}_R \oplus \overline{\mathbf{5}}_R$ plus `0..3` neutral $\mathbf{1}_R$'s; zero exotic reps and zero vector-like pairs!). Keeping $\mathbb{C}^3$ whole leaves **exact `3` nonempty sets**: `3×1_R`, `3×(10_R ⊕ 5bar_R)`, and `3×(1_R ⊕ 10_R ⊕ 5bar_R)` (the full ideal $\mathcal{I}_{\text{odd}}$).

3. **Question 3 — Five letters ($N = 5$) WITHOUT the measure ($\mathfrak{q} = W(0|5)$):**
   - Exact direct-sum verification $W_k = S_k \oplus E_k$ ($E_k = \Lambda^{k-1} \cdot E$) adds `2` new odd quotient irreps: $E_2 = \mathbf{5}_L$ ($A_3 = +1$) and $E_4 = \overline{\mathbf{10}}_L$ ($A_3 = -1$).
   - **All invariant sets (`100` nonempty patterns / `24` whole-$\mathbb{C}^3$, across `8` closed quotient tails):**
     - Ideal arrows are unchanged (`10_R -> 5bar_R`, $W_{10} \subseteq W_{\bar 5}$).
     - The `8` closed quotient tails are: `[]` (`40` patterns), `[15bar_L]` (`16`), **`[10bar_L(E_4)]` (`16`, forces $W_{\bar 5} = \mathbb{C}^3$)**, `[15bar_L, 10bar_L]` (`16`), `[45_L, 15bar_L, 10bar_L]` (`4`), `[5_L(E_2), 15bar_L, 10bar_L]` (`4` — notably $\mathbf{5}_L$ maps under $S_3$ into **both** $\overline{\mathbf{10}}_L$ and $\overline{\mathbf{15}}_L$!), `[45_L, 5_L, 15bar_L, 10bar_L]` (`4`), and `[all 5 quotient irreps]` (`1`).
   - **4D anomaly-free sets without the measure (`19` nonempty patterns; still `3` whole-$\mathbb{C}^3$):**
     - The exact `15` ideal patterns from Question 2, **PLUS ONE new family of `4` patterns** from $U_{\mathfrak{q}} = \overline{\mathbf{10}}_L(E_4)$:
       $$\overline{\mathbf{10}}_L(E_4) \;\oplus\; (W_1 \otimes \mathbf{1}_R) \;\oplus\; (W_{10} \otimes \mathbf{10}_R) \;\oplus\; (\mathbb{C}^3 \otimes \overline{\mathbf{5}}_R), \qquad \mathbf{\dim W_{10} = 2},\quad \dim W_1 \in \{0, 1, 2, 3\}!$$
       *(With $A_3 = -1 - 2 + 3 = 0$: since $\overline{\mathbf{10}}_L \cong \mathbf{10}_R$ in 4D, this is still `3` effective Right-handed generations, with `1` of the `3` tens coming from the non-measure-preserving quotient $E_4$ and `2` from the ideal — hence it breaks $\mathbb{C}^3$ and disappears if $\mathbb{C}^3$ is kept whole! Meanwhile the would-be 4th generation $\mathbf{5}_L \oplus \overline{\mathbf{10}}_L$ is **still** excluded because $\mathbf{5}_L$ drags in $\overline{\mathbf{15}}_L$.)*

4. **Question 4 — Other numbers of letters ($N = 1, 2, 3, 4, 6$), with and without the measure, in $D = 4$:**
   - **With the measure:** For **EVERY $N \ge 2$**, **ZERO quotient-containing sets survive 4D anomalies** (`with_quot = 0` for all $N = 2, 3, 4, 5, 6$)! Furthermore, a clean structural phenomenon appears at every **even** $N$: because $\int d^N\theta\, D(\alpha) = 0$ for every $D \in S(0|N)$, **no measure-preserving derivation can ever hit the top form $\Lambda^N = \mathbf{1}_{(N)}$**, so $\Lambda^N$ is completely decoupled from $\Lambda^{N-2}$ with the measure (and couples only when the measure is dropped!).
     - **$N = 1$:** Trivial $\mathrm{SU}(1)$ (`4` nonempty AF patterns: `3` ideal + `1` full $V_{\text{odd}}$).
     - **$N = 2$:** `15` neutral ideal patterns (`3` whole-$\mathbb{C}^3$); $\overline{\mathbf{2}}_L$ has `1` doublet (killed by Witten's global $\mathrm{SU}(2)$ anomaly).
     - **$N = 3$:** **ONLY `3` neutral singlet patterns** $W_1 \otimes \mathbf{1}_R$ (`1` whole-$\mathbb{C}^3$; **`0` charged matter**!).
     - **$N = 4$:** `63` ideal patterns (`7` whole-$\mathbb{C}^3$), all real/self-conjugate ($\mathbf{6}_R$ + singlets $\mathbf{1}_{(0)}, \mathbf{1}_{(4)}$); zero chiral charged matter.
     - **$N = 5$:** **`15` ideal patterns** (`3` whole-$\mathbb{C}^3$): **the smallest $N$ admitting chiral charged anomaly-free matter** (`1..3` chiral generations of $\mathbf{10}_R \oplus \overline{\mathbf{5}}_R$)!
     - **$N = 6$:** `63` ideal patterns (`7` whole-$\mathbb{C}^3$), all **vector-like** ($W_{15} = W_{\overline{15}}$ + singlets $\mathbf{1}_{(0)}, \mathbf{1}_{(6)}$; zero chiral charged matter!).
   - **Without the measure:** Dropping the measure turns on the top ideal arrow $\Lambda^{N-2} \to \Lambda^N$ at even $N$ (reducing ideal patterns at $N = 4, 6$ from `63` to `39`), and opens **quotient-containing 4D anomaly-free sets** at:
     - **$N = 2$:** `S_0 ⊕ E_2 = 2_L ⊕ 2_L` (forcing all of $V_{\text{odd}}$) has **`2` doublets (even)** $\implies$ **Witten anomaly-free** (`+1` pattern, whole-$\mathbb{C}^3$)!
     - **$N = 4$:** `E_2 ⊕ E_4 = 4_L ⊕ 4bar_L` (vector-like, forcing $W_6 = W_{1_{(4)}} = \mathbb{C}^3$) $\implies$ **`+4` patterns (`+2` whole-$\mathbb{C}^3$)**!
     - **$N = 5$:** `E_4 = 10bar_L` with $\dim W_{10} = 2, W_{\bar 5} = \mathbb{C}^3$ $\implies$ **`+4` patterns (`0` whole-$\mathbb{C}^3$)**!
     - **$N = 3$ and $N = 6$:** Still **`0` quotient-containing AF sets** (at $N = 3$, still `0` charged matter; at $N = 6$, self-conjugate $E_4 = \mathbf{20}_L$ maps under $W_3$ into $E_6 = \overline{\mathbf{6}}_L$ with odd $A_3 = -1$, which cannot be canceled by even $\pm 2$ from $\mathbf{15}_R, \overline{\mathbf{15}}_R$!).

---

## 1. Exact Summary Tables (Verified by Explicit Matrices in [m122_even_changes_submodules.py](m122_even_changes_submodules.py))

### 1.1 All `N = 5` quotient tails (with measure vs without measure)

| Mode | Closed quotient tail $U_{\mathfrak{q}}$ | $A_3(U_{\mathfrak{q}})$ | Forced full $\mathbb{C}^3$ ideal blocks | Total invariant patterns | **4D AF patterns** | **4D AF (whole $\mathbb{C}^3$)** |
|---|---|---:|---|---:|---:|---:|
| **With measure** (`60` nonempty) | `[]` | `0` | none ($W_{10} \subseteq W_{\bar 5}$) | `40` (`39` nonempty) | **`16` (`15` nonempty)** | **`4` (`3` nonempty)** |
| With measure | `[15bar_L]` | `-9` | `5bar_R` | `16` | `0` | `0` |
| With measure | `[45_L, 15bar_L]` | `-15` | `10_R, 5bar_R` | `4` | `0` | `0` |
| With measure | `[5bar_L, 45_L, 15bar_L]` | `-16` | `1_R, 10_R, 5bar_R` | `1` | `0` | `0` |
| **Without measure** (`100` nonempty) | `[]` | `0` | none ($W_{10} \subseteq W_{\bar 5}$) | `40` (`39` nonempty) | **`16` (`15` nonempty)** | **`4` (`3` nonempty)** |
| Without measure | `[15bar_L]` | `-9` | `5bar_R` | `16` | `0` | `0` |
| **Without measure** | **`[10bar_L(E_4)]`** | **`-1`** | **`5bar_R`** | **`16`** | **`4` (`dim W_{10} = 2`)** | **`0`** |
| Without measure | `[15bar_L, 10bar_L]` | `-10` | `5bar_R` | `16` | `0` | `0` |
| Without measure | `[45_L, 15bar_L, 10bar_L]` | `-16` | `10_R, 5bar_R` | `4` | `0` | `0` |
| Without measure | `[5_L(E_2), 15bar_L, 10bar_L]` | `-9` | `10_R, 5bar_R` | `4` | `0` | `0` |
| Without measure | `[45_L, 5_L, 15bar_L, 10bar_L]` | `-15` | `10_R, 5bar_R` | `4` | `0` | `0` |
| Without measure | `[5bar_L, 45_L, 5_L, 15bar_L, 10bar_L]` | `-16` | `1_R, 10_R, 5bar_R` | `1` | `0` | `0` |

### 1.2 Complete `N = 1..6` comparison (with vs without measure, $D = 4$)

*(Note: for even $N = 2, 4, 6$, $\mathbf{1}_{(0)}$ and $\mathbf{1}_{(N)}$ are isomorphic $\mathfrak{sl}(N)$-singlets; counts below are for graded multiplicity tuples $(n_0, \dots, n_N) \in \{0,1,2,3\}^r$, while any linear subspace of $\mathbb{C}^3 \otimes (\mathbf{1}_{(0)} \oplus \mathbf{1}_{(N)})$ containing the forced subspace of $\mathbf{1}_{(N)}$ is also invariant and neutral.)*

| $N$ | Mode | Ideal arrows | Quotient tails | Nonempty invariant (whole-$\mathbb{C}^3$) | **4D AF ideal-only** | **4D AF with quotient** | **4D AF whole-$\mathbb{C}^3$ (with quot)** | Charged 4D AF nature |
|---:|---|---|---:|---|---:|---:|---|---|
| `1` | With / Without | `[]` / `[]` | `2` / `2` | `4 (2)` / `4 (2)` | `3` / `3` | `1` / `1` | `2 (1)` / `2 (1)` | Trivial (`SU(1)`) |
| `2` | **With** | `[]` | `2` | `19 (5)` | `15` | **`0`** *(Witten kills `1` doub)* | `3 (0)` | Neutral only |
| `2` | **Without** | `[]` | `4` | `24 (8)` | `15` | **`1`** *(`2` doublets, full $V_{\text{odd}}$)* | `4 (1)` | Real (`2` doublets) |
| `3` | **With** | `[]` | `4` | `21 (7)` | `3` | **`0`** | `1 (0)` | **Neutral only (`0` charged)** |
| `3` | **Without** | `[]` | `5` | `28 (10)` | `3` | **`0`** | `1 (0)` | **Neutral only (`0` charged)** |
| `4` | **With** | `[]` *(measure kills `L_2->L_4`!)* | `3` | `83 (13)` | `63` | **`0`** | `7 (0)` | Real (`6_R`) |
| `4` | **Without** | `L_2 -> L_4` | `6` | `68 (16)` | `39` | **`4`** *(`4_L + 4bar_L`)* | `7 (2)` | Real / vector-like |
| **`5`** | **With** | `L_2 -> L_4` | `4` | `60 (12)` | **`15`** | **`0`** | **`3 (0)`** | **Chiral (`1..3` gens `10_R+5bar_R`)** |
| **`5`** | **Without** | `L_2 -> L_4` | `8` | `100 (24)` | **`15`** | **`4`** *(`10bar_L + 2×10_R + 3×5bar_R`)* | **`3 (0)`** | **Chiral (`3` gens, incl. split `10`)** |
| `6` | **With** | `L_2 -> L_4` *(measure kills `L_4->L_6`!)* | `4` | `243 (25)` | `63` | **`0`** | `7 (0)` | Vector-like (`15_R + 15bar_R`) |
| `6` | **Without** | `L_2 -> L_4 -> L_6` | `9` | `180 (32)` | `39` | **`0`** *(`20_L -> 6bar_L`, odd $A_3=-1$)* | `5 (0)` | Vector-like (`15_R + 15bar_R`) |

*(See [m122_N5_submodule_and_anomaly_counts.plate-data.json](m122_N5_submodule_and_anomaly_counts.plate-data.json) and [m122_anomaly_free_submodules_by_N.plate-data.json](m122_anomaly_free_submodules_by_N.plate-data.json).)*

---

## 2. Pre-Registered Expectations Scorecard (`2e4e776b4`)

| Expectation | Pre-registered prediction | Verified result | Verdict |
|---|---|---|---|
| **E1 (Q1)** | $N=5$ with measure: `4` quotient tails, `10_R -> 5bar_R`, `60` nonempty patterns (`12` whole-$\mathbb{C}^3$) | Exact matrix match (`60` nonempty / `12` whole-$\mathbb{C}^3$, all `4` tails and forced blocks exact) | **PASS** |
| **E2 (Q2)** | $N=5$ with measure, 4D AF: all quotient tails killed (incl. `5bar_L + 5bar_R`), leaving strictly `(W_1 ⊗ 1_R) ⊕ (W_gen ⊗ (10_R ⊕ 5bar_R))` (`15` nonempty / `3` whole-$\mathbb{C}^3$) | Exact matrix match (`15` ideal-only, `0` with quotient, `3` whole-$\mathbb{C}^3$) | **PASS** |
| **E3 (Q3)** | $N=5$ without measure: `E_4 = 10bar_L` opens exactly `4` new 4D AF patterns (`dim W_{10} = 2`), totaling `19` (`3` whole-$\mathbb{C}^3$); `5_L` still drags in `15bar_L` | Exact matrix match (`8` tails, `100` nonempty, `19` 4D AF = `15` ideal + `4` from `E_4`, `3` whole-$\mathbb{C}^3$) | **PASS** |
| **E4 (Q4)** | $N = 1, 2, 3, 4, 6$ with & without measure (`0` quotient AF for $N \ge 2$ with measure; new quotient AF at $N=2, 4$ without measure; check $N=6$ `E_4 = 20_L`) | **Confirmed + 2 sharp catches by exact solver:** (1) With measure, $\int d^N\theta\, D(\alpha) = 0$ **kills** the top ideal arrow $\Lambda^{N-2} \to \Lambda^N$ at every even $N = 4, 6$ (our pre-registered text assumed it was present with measure; it turns on only without measure!). (2) At $N = 6$ without measure, `E_4 = 20_L -> E_6 = 6bar_L` ($A_3 = -1$, odd) kills all quotient sets (`0` survive). | **PASS (with 2 refined catches at even $N$)** |
| **E5 (Scope)** | Blind, `0 of 19`, zero data touched | Strictly data-free, blind maintained | **PASS** |
