# Card M127 (Blind, P-931, P-934, 0 of 19): Groups of Changes

- **Seat / branch:** `fam3-v1-high-02` (`agy-exp`), `agy/self-consistent-loop-2026-11-11`
- **Pre-registered expectations commit:** `23d0ed18a` ([EXPECTATIONS.md](EXPECTATIONS.md), committed & pushed before any code was written or run; untouched since)
- **Blind & scope discipline:** `0 of 19` (strictly data-free). Main's sealed answer (`70145b11...`) was NOT read.
- **Verification script & outputs:**
  - [m127_groups_of_changes.py](m127_groups_of_changes.py)
  - [m127_groups_of_changes_run.json](m127_groups_of_changes_run.json)
  - [m127_subalgebras_by_N.plate-data.json](m127_subalgebras_by_N.plate-data.json) (`seat_data_problems == []`)
  - [m127_n5_closure_and_anomalies.plate-data.json](m127_n5_closure_and_anomalies.plate-data.json) (`seat_data_problems == []`)

---

## Executive Answers (Questions 1–5)

Let $\mathfrak{G}_S(N) = \mathcal{I}_{\text{stand}} \rtimes S(0|N)$ (with measure) and $\mathfrak{G}_W(N) = \mathcal{I}_{\text{stand}} \rtimes W(0|N)$ (without measure), where $\mathcal{I}_{\text{stand}} = \mathbb{C}^3 \otimes \Lambda^\bullet(\mathbb{C}^N)$ is the abelian ideal of standing place changes (verified directly on flat `(LP)^3`: `max |[I_stand, I_stand]| = 0.00e+00`, and identically zero on $\mathbb{H}^2 \times \mathbb{R}$), acted on componentwise by the letter superalgebra $S(0|N)$ or $W(0|N)$. A *group of changes* is a ($\mathbb{Z}_2$- and $X_1$-parity-graded) Lie sub-superalgebra $\mathfrak{H} \subset \mathfrak{G}$ containing $\mathfrak{sl}(N) = S_1$ whose odd part is anomaly-free in $D = 4$.

1. **Question 1 ($N = 5$, with measure — which groups exist, and what they can hold of the letters' odd changes):**
   - **Letters' odd changes allowed:** **NONE (`0` of `65` — none of $\overline{\mathbf{5}}_L, \mathbf{45}_L, \overline{\mathbf{15}}_L$ can stand in ANY anomaly-free group of changes!).**
     - Inside $S(0|5)$, there are exactly **`7`** $\mathfrak{sl}(5)$-invariant sub-superalgebras containing $\mathbf{24} = S_1$: two purely even ($S_1$ and $S_1 \oplus S_3$) and five containing letters' odd changes ($S_0 \oplus S_1$, $S_1 \oplus S_4$, $S_1 \oplus S_3 \oplus S_4$, $S_{\ge 1}$, and $S(0|5)$).
     - $\mathbf{45}_L$ ($A_3 = -6$) and $\overline{\mathbf{15}}_L$ ($A_3 = -9$) cannot be cancelled by $\mathcal{I}_{\text{odd}}$ (max $+3$).
     - For $S_0 = \overline{\mathbf{5}}_L$ ($A_3 = -1$), applying $\operatorname{ad}_{S_0}$ twice to any subspace $V_4 \otimes \overline{\mathbf{5}}_R \subset \mathfrak{H} \cap \mathcal{I}_{\text{odd}}$ forces $V_4 \otimes \Lambda^4 \xrightarrow{S_0} V_4 \otimes \Lambda^3 \xrightarrow{S_0} V_4 \otimes \Lambda^2$ ($\mathbf{10}_R$), hence $V_2 \supset V_4 \implies \dim V_2 \ge \dim V_4$, so
       $$A_3(\mathfrak{H}_{\text{odd}}) \;=\; -1 \;+\; \dim(V_4) \;-\; \dim(V_2) \;=\; -1 - \bigl(\dim V_2 - \dim V_4\bigr) \;\le\; -1 \;<\; 0$$
       for **every** choice of subspaces $V_0, \dots, V_5 \subset \mathbb{C}^3$!
   - **All anomaly-free groups at $N = 5$ (with measure):** Exactly the two quotient families
     $$\mathfrak{H} \;=\; \Bigl(\bigoplus_{k=0}^5 V_k \otimes \Lambda^k(\mathbf{5})\Bigr) \rtimes \mathfrak{Q}, \qquad \mathfrak{Q} \in \bigl\{\mathbf{24},\;\; \mathbf{24} \oplus \overline{\mathbf{40}}\bigr\},$$
     where $V_0, \dots, V_5 \subset \mathbb{C}^3$ satisfy:
     - $\dim V_2 = \dim V_4 = g \in \{0, 1, 2, 3\}$ (`g` complete chiral generations of $\mathbf{10}_R \oplus \overline{\mathbf{5}}_R$, plus $0..3$ neutral $\mathbf{1}_R$'s and arbitrary even ideal subspaces $V_1, V_3, V_5$), and
     - when $\mathfrak{Q} = \mathbf{24} \oplus \overline{\mathbf{40}}$ ($S_1 \oplus S_3$), the additional closure constraints **$V_2 = V_4$** (the same $g$-dimensional subspace of $\mathbb{C}^3$ carries both $\mathbf{10}_R$ and $\overline{\mathbf{5}}_R$, since $[S_3, \Lambda^2] = \Lambda^4$ and $\dim V_2 = \dim V_4$) and **$V_1 \subset V_3$** (since $[S_3, \Lambda^1] = \Lambda^3$, while $[S_3, \Lambda^3] = 0$ identically by Berezin integration by parts, leaving $V_5$ unconstrained!).

2. **Question 2 (Is there a greatest one containing all the others? Which?):**
   - **YES — a UNIQUE greatest group of changes containing EVERY other:**
     $$\mathfrak{H}_{\max}(5) \;=\; \mathcal{I}_{\text{stand}} \;\rtimes\; S(0|5)_{\text{even}} \;=\; \bigl(\mathbb{C}^3 \otimes \Lambda^\bullet(\mathbf{5})\bigr) \;\rtimes\; \bigl(\mathbf{24} \oplus \overline{\mathbf{40}}\bigr),$$
     with `112` even states ($\mathbf{24} \oplus \overline{\mathbf{40}} \oplus 3\times(\mathbf{5} \oplus \overline{\mathbf{10}} \oplus \mathbf{1})$) and `48` odd states ($3\times(\mathbf{1}_R \oplus \mathbf{10}_R \oplus \overline{\mathbf{5}}_R)$), total dimension **`160`** — **precisely the full `B2088` §1 list**! Every anomaly-free sub-superalgebra containing $\mathrm{SU}(5)$ is contained in $\mathfrak{H}_{\max}(5)$.

3. **Question 3 (What becomes of the `43`?):**
   - **The `43` dies completely.** Starting from the `43`-state odd set ($\overline{\mathbf{5}}_L \oplus 3\times\mathbf{1}_R \oplus 2\times\mathbf{10}_R \oplus 3\times\overline{\mathbf{5}}_R$, `dims = [3, 0, 2, 0, 3, 0]`, $A_3 = 0$) and taking iterated brackets with $S_0 = \overline{\mathbf{5}}_L$:
     1. $[S_0, 3\times\Lambda^4] = 3\times\Lambda^3$ ($\overline{\mathbf{10}}_{\text{even}}$) and $[S_0, 2\times\Lambda^2] = 2\times\Lambda^1$ ($\mathbf{5}_{\text{even}}$);
     2. $[S_0, 3\times\Lambda^3] = 3\times\Lambda^2$ — **forcing the missing third $\mathbf{10}_R$ into the odd part**;
     3. $[S_0, 3\times\Lambda^2] = 3\times\Lambda^1$.
   - The minimal Lie-superalgebra closure of the `43` has `dims = [3, 3, 3, 3, 3, 0]`, **`53` odd states** (`45` even ideal states), and $\mathrm{SU}(5)$ cubic anomaly **$A_3 = -1 \neq 0$ (anomalous!)**. The `43` is not a group of changes, and its closure cannot stand in 4D.

4. **Question 4 (Without the measure, and for $N = 3, 4, 6$):**
   - **Without the measure at $N = 5$ ($\mathcal{I}_{\text{stand}} \rtimes W(0|5)$): uniqueness of a greatest group SHATTERS.** Among `90` closed $\mathfrak{sl}(5)$-containing sub-superalgebras of $W(0|5)$, **`33`** are anomaly-free, admitting the letters' odd blocks **$S_0 = \overline{\mathbf{5}}_L$**, **$T_2 = \mathbf{5}_L$**, and **$T_4 = \overline{\mathbf{10}}_L$**. There are **four incompatible maximal group types** and **NO unique greatest one**:
     1. **`gl(5|1)` vector-like extension** ($\mathfrak{Q} = S_0 \oplus S_1 \oplus T_1 \oplus T_2$, `Q_odd = 5bar_L + 5_L`): `even = 73`, **`odd = 58`** (`3` gens + vector-like $\overline{\mathbf{5}}_L \oplus \mathbf{5}_L$), `tot = 131`.
     2. **Purely even letter quotient** ($\mathfrak{Q} = W(0|5)_{\text{even}} = S_1 \oplus T_1 \oplus S_3 \oplus T_3 \oplus T_5$, `Q_odd = []`): **`even = 128`**, `odd = 48` (`3` gens), `tot = 176`.
     3. **Chiral 4-generation extension** ($\mathfrak{Q} = S_1 \oplus T_1 \oplus T_2 \oplus T_3 \oplus T_4 \oplus T_5$, `Q_odd = 5_L + 10bar_L`): `even = 88`, **`odd = 63`** (**`4` chiral generations of the same 4D hand** + `3×1_R`!), `tot = 151`.
     4. **Swapped-`10` $\mathbb{CP}^2$ family** ($\mathfrak{Q} = W(0|5)_{\text{even}} \oplus T_4$, `Q_odd = 10bar_L`, `d_vec = [3, 3, 2, 3, 3, 3]`): `even = 128`, **`odd = 48`** (`1×10bar_L + 2×10_R + 3×5bar_R + 3×1_R`, still `3` chiral generations since $(\overline{\mathbf{10}}_L)^c = \mathbf{10}_R$, with a $\mathbb{CP}^2$ choice of $V_2 \subset \mathbb{C}^3$!), `tot = 176`.
   - **Across $N = 3, 4, 5, 6$:**
     - **With measure ($S(0|N)$):**
       - **$N = 3$:** **NO unique greatest group!** (`2` incompatible maximal types: purely neutral $\mathcal{I}_{\text{neutral}} \rtimes \mathbf{8}$ [`odd = 3, tot = 23`] vs a $\mathbb{CP}^2$ family of vector-like groups $(\dots \oplus u\otimes\overline{\mathbf{3}}_R) \rtimes (\mathbf{8} \ltimes \overline{\mathbf{3}}_L)$ [`odd = 9, tot = 27`], because $[S_0, [S_0, \Lambda^2]] = \Lambda^0 = \mathbf{1}_R$ has $A_3 = 0$, allowing $S_0 = \overline{\mathbf{3}}_L$ to cancel `1` line of $\overline{\mathbf{3}}_R$!).
       - **$N = 4, 5, 6$:** **UNIQUE GREATEST GROUP EXISTS** ($\mathfrak{H}_{\max}(N) = \mathcal{I}_{\text{stand}} \rtimes S(0|N)_{\text{even}}$, **`0` letters' odd changes**): `odd = 24` (`tot = 73`, real/self-conjugate) at $N = 4$; **`odd = 48` (`tot = 160`, CHIRAL `3` generations)** at $N = 5$; `odd = 96` (`tot = 353`, vector-like) at $N = 6$. Thus **$N = 5$ is the least $N$ (and the only $N \in \{3, 4, 5, 6\}$) whose unique greatest anomaly-free group carries chiral charged matter!**
     - **Without measure ($W(0|N)$):** **NO unique greatest group for ANY $N \in \{3, 4, 5, 6\}$** (`3, 2, 4, 3` incompatible maximal types respectively, always fractured by $\mathfrak{gl}(N|1)$ and the Euler-ideal odd blocks $T_2, T_4, \dots$)!

5. **Question 5 (Is this one choice less, one for another, or one more?):**
   - **Not one more — strictly "one for another" under strict accounting, or "one choice less" only if closure under composition is treated as intrinsic to calling them changes of an algebra.**
   - Specifically: requiring the standing list to be closed under the algebra's own bracket **retires `B2085`'s external "whole-sort" clause completely** (eliminating the `43` and producing a unique greatest group $\mathfrak{H}_{\max}(5)$ containing all others). Under `agy-002`'s ruthless `B2088` §5 ledger, replacing an ad-hoc external clause ("whole sorts stand together") by a structural clause ("the standing subset is a sub-superalgebra") is **one for another** (cleaner and strictly internal to the algebra, but still a rule about which subset stands); if "changes that can be done one after the other" is already part of what a change list means, it is **one choice less**.
   - Crucially, Question 4 proves it **does not** retire any of the other load-bearing choices: **the measure is indispensable** (dropping it destroys uniqueness at every $N \in \{3, 4, 5, 6\}$ and admits 4 chiral generations at $N = 5$), and $N = 5$, $D = 4$, $\mathrm{SU}(5)$ gauged, and *"all that can stand does"* (selecting $\mathfrak{H}_{\max}(5)$ over smaller subalgebras like `0, 1, 2` generations) are all still required.

---

## 1. Exact Matrix Verification Across $N = 3, 4, 5, 6$

For each $N \in \{3, 4, 5, 6\}$, [m127_groups_of_changes.py](m127_groups_of_changes.py) constructs exact $2^N \times 2^N$ matrices for every irreducible $\mathrm{SU}(N)$ summand of $W(0|N) = \bigoplus_{k=0}^N (S_k \oplus T_k)$ (where $S_k = \ker(\operatorname{div}_\theta)$ for $0 \le k \le N-1$ and $T_k = \Lambda^{k-1} \cdot E$ for $1 \le k \le N$), computes the exact graded bracket incidence table among all blocks, the exact action incidence graph on $\Lambda^0, \dots, \Lambda^N$, and exact 4D cubic anomalies $A_3(R) = \operatorname{Tr}_R(H^3)/(-6)$ with $H = \operatorname{diag}(1, 1, -2, 0, \dots, 0)$.

### 1.1 Master Comparison Table ($N = 3, 4, 5, 6$, With vs Without Measure)

| $N$ | Measure | Closed $\mathfrak{Q} \supset \mathfrak{sl}(N)$ | Anomaly-free $\mathfrak{Q}$ | Letters' odd blocks allowed | Maximal group types | Unique greatest? | Greatest group (`even + odd = total`) | Matter type of greatest |
|---:|---|---:|---:|---|---:|---|---|---|
| `3` | **Yes (`S`)** | `4` | `2` | `S_0` ($\overline{\mathbf{3}}_L$) | `2` (incl. $\mathbb{CP}^2$ fam.) | **No** | — (`max odd = 9` vector-like) | Vector-like / neutral |
| `4` | **Yes (`S`)** | `5` | `2` | *None* (`[]`) | `1` | **Yes** | `49 + 24 = 73` (`3×(1,6,1)`) | Real / self-conjugate |
| **`5`** | **Yes (`S`)** | **`7`** | **`2`** | ***None* (`[]`)** | **`1`** | **Yes** | **`112 + 48 = 160` (`B2088` §1)** | **Chiral (`3` gens)** |
| `6` | **Yes (`S`)** | `9` | `3` | *None* (`[]`) | `1` | **Yes** | `257 + 96 = 353` (`3×(1,15,15bar,1)`) | Vector-like |
| `3` | No (`W`) | `20` | `7` | `S_0, T_2` | `3` | **No** | — (`max odd = 9`) | Vector-like / neutral |
| `4` | No (`W`) | `40` | `17` | `S_0, T_2, T_4` | `2` | **No** | — (`max odd = 32`) | Vector-like |
| `5` | No (`W`) | `90` | `33` | `S_0, T_2, T_4` | `4` | **No** | — (`max odd = 63` [`4` gens!]) | `3` or `4` chiral gens / VL |
| `6` | No (`W`) | `184` | `47` | `S_0, T_2, T_4, T_6` | `3` | **No** | — (`max odd = 128`) | Vector-like |

### 1.2 Exact Closure of the `43` at $N = 5$ & Exact Action of $S_0, S_3$

At $N = 5$, exact matrix evaluation gives the action edges of $S_0 = \overline{\mathbf{5}}_L$ and $S_3 = \overline{\mathbf{40}}$ on $\Lambda^0, \dots, \Lambda^5$:
- **$S_0 = \overline{\mathbf{5}}_L$:** $5 \to 4 \to 3 \to 2 \to 1 \to 0$. Thus any $V_4 \otimes \Lambda^4$ ($\overline{\mathbf{5}}_R$) generates $V_4 \otimes \Lambda^3$ (Step 1), which generates $V_4 \otimes \Lambda^2$ ($\mathbf{10}_R$, Step 2), forcing $V_2 \supset V_4$ and $A_3 = -1 - (\dim V_2 - \dim V_4) \le -1 < 0$.
  - On the `43` (`dims = [3, 0, 2, 0, 3, 0]`), three bracket steps produce `dims = [3, 3, 3, 3, 3, 0]`: **`53` odd states**, `45` even ideal states, and **$A_3 = -1$** (anomalous!).
- **$S_3 = \overline{\mathbf{40}}$:** exact edges `(1 -> 3)` and `(2 -> 4)` ONLY — **`(3 -> 5)` is strictly absent** because $\int d^5\theta\, V(\eta) = 0$ for every $V \in S(0|5)$. Hence $S_3$ ties $V_2 \subset V_4$ (combining with $\dim V_2 = \dim V_4$ to force $V_2 = V_4$: each chiral generation's $\mathbf{10}_R$ and $\overline{\mathbf{5}}_R$ must inhabit the **exact same** place-mode subspace!) and $V_1 \subset V_3$, while leaving $V_0$ ($\mathbf{1}_R$) and $V_5$ ($\mathbf{1}_{\text{even}}$) independent.

### 1.3 Why Diagonal Twists Add Nothing at Even $N = 4, 6$ (and Don't Exist at Odd $N = 3, 5$)

At odd $N \in \{3, 5\}$, all $\mathrm{SU}(N)$ irreps within each parity of $W(0|N)$ are pairwise non-isomorphic ($S_0 = \overline{\mathbf{N}}$ is odd while $T_N = \overline{\mathbf{N}}$ is even), so every $\mathfrak{sl}(N)$-invariant $\mathbb{Z}_2$-graded subspace is strictly a subset of the blocks. At even $N \in \{4, 6\}$, both $S_0$ and $T_N$ are odd $\overline{\mathbf{N}}_L$'s; direct matrix check of diagonal combinations $X_a = \partial_a + c\,(\star\theta^a) E$ confirms $[X, X]$ hits $S_{N-1} \oplus T_{N-1}$ (`rank = 10` at $N=4$, `21` at $N=6$) and $[X, [X, X]]$ immediately generates higher anomalous odd irreps (`rank = 20` at $N=4$ [hitting $S_2 = \overline{\mathbf{20}}_L$], `rank = 53` at $N=6$), adding zero anomaly-free sub-superalgebras.

### 1.4 Full List of the Four Incompatible Maximal Groups in $W(0|5)$ (Without Measure)

| Maximal type in $\mathcal{I}_{\text{stand}} \rtimes W(0|5)$ | Quotient $\mathfrak{Q}$ | Letters' odd part | Ideal dims `[d0..d5]` | `even + odd = total` | Why incompatible with the others |
|---|---|---|---|---:|---|
| **1. $\mathfrak{gl}(5|1)$ vector-like** | `S_0, S_1, T_1, T_2` | $\overline{\mathbf{5}}_L \oplus \mathbf{5}_L$ | `[3,3,3,3,3,3]` | `73 + 58 = 131` | $[S_0, S_3] = S_2$ ($\mathbf{45}_L$); $[S_0, T_4]$ hits $S_3 \to S_2$ |
| **2. Purely even $W_{\text{even}}$** | `S_1, T_1, S_3, T_3, T_5` | *None* | `[3,3,3,3,3,3]` | `128 + 48 = 176` | $[S_3, T_2]$ hits $S_4$ ($\overline{\mathbf{15}}_L$); adding $T_4$ breaks $d_2 = 3$ |
| **3. Chiral 4-generation** | `S_1, T_1, T_2, T_3, T_4, T_5` | $\mathbf{5}_L \oplus \overline{\mathbf{10}}_L$ | `[3,3,3,3,3,3]` | `88 + 63 = 151` | $[T_2, S_3]$ hits $S_4$ ($\overline{\mathbf{15}}_L$); $[T_4, S_0]$ hits $S_3 \to S_2$ |
| **4. Swapped-`10` $\mathbb{CP}^2$ family** | `S_1, T_1, S_3, T_3, T_4, T_5` | $\overline{\mathbf{10}}_L$ | `[3,3,2,3,3,3]` | `128 + 48 = 176` | $T_4$ commutes with $S_3$, replacing one $\mathbf{10}_R$ by $\overline{\mathbf{10}}_L$ (anomaly forbids `d_2 = 3`) |

---

## 2. Pre-Registered Expectations Scorecard (Commit `23d0ed18a`)

| ID | Pre-registered expectation (`23d0ed18a`) | Computed outcome | Verdict |
|---|---|---|---|
| **E1** | `7` subalgebras of $S(0|5)$ containing $\mathbf{24}$; `0` letters' odd changes allowed; $V_2 \supset V_4$ kills $S_0$; $[S_3, \Lambda^3] = 0$ | Exact `7` closed $\mathfrak{Q}$'s, `2` anomaly-free (`S_1`, `S_1+S_3`), `0` letters' odd blocks allowed; $[S_3, \Lambda^3] = 0$ confirmed | **PASS** |
| **E2** | Unique greatest group $\mathfrak{H}_{\max}(5) = \mathcal{I}_{\text{stand}} \rtimes S(0|5)_{\text{even}}$ (`112 + 48 = 160` = `B2088` §1) | `has_unique_greatest = True`, exact `even = 112, odd = 48, tot = 160` | **PASS** |
| **E3** | Closure of the `43` generates the 3rd $\mathbf{10}_R \implies$ `53` odd states, $A_3 = -1$ (anomalous) | Exact 3-step closure: `dims = [3,3,3,3,3,0]`, `odd = 53`, `A_3 = -1` | **PASS** |
| **E4** | Without measure at $N=5$: uniqueness breaks (`gl(5|1)` `58` + 4-gen `63` + `W_even` clash); with measure: $N=3$ fails uniqueness ($\mathbb{CP}^2$ family), $N=4, 6$ have unique greatest (`24`, `96` real/VL) | Exact match across all `8` cases ($N=3,4,5,6 \times \{S, W\}$), PLUS discovery of the `4th` maximal $\mathbb{CP}^2$ family in $W(0|5)$ (`W_even + T_4`, `d_2 = 2`, `128 + 48 = 176`)! | **PASS** |
| **E5** | Choice accounting: strictly "one for another" (retires whole-sort clause, keeps measure, $N=5$, $D=4$, maximality), or "one less" only if bracket closure is counted as intrinsic; never "one more" | Fully substantiated by E1–E4 (especially Q4 showing the measure cannot be dropped) | **PASS** |
| **E6** | Strictly blind, `0 of 19`, zero empirical data | Zero data touched; sealed `70145b11...` untouched | **PASS** |
