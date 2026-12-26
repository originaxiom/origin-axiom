# Pre-Registered Expectations — Card M127: Groups of Changes (Blind, P-931, P-934, 0 of 19)

- **Seat / branch:** `fam3-v1-high-02` (`agy-exp`), `agy/self-consistent-loop-2026-11-11`
- **Card:** `M127` (blind, `P-931, P-934`, strictly data-free, `0 of 19`; main's sealed answer `70145b11...` was NOT read)
- **Pre-registration rule:** Committed and pushed **before** writing or running any code for `M127`.

## Expectations (Testable Predictions + Explicit Pass / Fail Criteria)

Let $\mathfrak{G} = \mathcal{I}_{\text{stand}} \rtimes S(0|N)$ (with measure) and $\mathfrak{G}_W = \mathcal{I}_{\text{stand}} \rtimes W(0|N)$ (without measure), where $\mathcal{I}_{\text{stand}} = \mathbb{C}^3 \otimes \Lambda^\bullet(\mathbb{C}^N)$ is the abelian ideal of standing place changes ($[\mathcal{I}_{\text{stand}}, \mathcal{I}_{\text{stand}}] = 0$, with $S(0|N)$ or $W(0|N)$ acting on $\Lambda^\bullet(\mathbb{C}^N)$ componentwise across the `3` place modes). A *group of changes* is a Lie sub-superalgebra $\mathfrak{H} \subset \mathfrak{G}$ (respecting $X_1$-parity / 4D Lorentz chirality) containing $\mathfrak{sl}(N) = S_1$ whose odd part is anomaly-free in $D = 4$.

- **E1 (Question 1 — $N = 5$ with measure: which sub-superalgebras exist, and what they can hold of the letters' odd changes):**
  - Inside $S(0|5)$, there are exactly **`7`** $\mathfrak{sl}(5)$-invariant sub-superalgebras containing $S_1 = \mathbf{24}$: two purely even ($S_1$ and $S_1 \oplus S_3$) and five with letters' odd changes ($S_0 \oplus S_1$, $S_1 \oplus S_4$, $S_1 \oplus S_3 \oplus S_4$, $S_{\ge 1}$, and all of $S(0|5)$).
  - **NONE of the letters' odd changes (`0` states of $\overline{\mathbf{5}}_L, \mathbf{45}_L, \overline{\mathbf{15}}_L$) can stand in any anomaly-free group of changes!**
    - $\overline{\mathbf{15}}_L$ ($A_3 = -9$) and $\mathbf{45}_L$ ($A_3 = -6$) exceed the maximum positive anomaly $+3$ of $\mathcal{I}_{\text{odd}}$.
    - For $S_0 = \overline{\mathbf{5}}_L$ ($A_3 = -1$), applying $\operatorname{ad}_{S_0}$ twice to any $V_4 \otimes \overline{\mathbf{5}}_R \subset \mathcal{I}_{\text{odd}}$ forces $V_4 \otimes \Lambda^4 \to V_4 \otimes \Lambda^3 \to V_4 \otimes \Lambda^2$ ($\mathbf{10}_R$), hence $V_2 \supset V_4 \implies \dim V_2 \ge \dim V_4 \implies A_3(\mathfrak{H}_{\text{odd}}) = -1 - (\dim V_2 - \dim V_4) \le -1 < 0$!
  - Therefore EVERY anomaly-free group of changes at $N = 5$ has $\mathfrak{Q} \in \{S_1,\; S_1 \oplus S_3\}$ (purely even letter part!) and $\mathfrak{H} \cap \mathcal{I}_{\text{stand}} = \bigoplus_{k=0}^5 V_k \otimes \Lambda^k(\mathbf{5})$ with $\dim V_2 = \dim V_4 = g \in \{0, 1, 2, 3\}$ (and when $S_3 = \overline{\mathbf{40}}$ is included, $V_2 = V_4$ and $V_1 \subset V_3$, while $[S_3, \Lambda^3] = 0$ by Berezin integration by parts so $V_5$ stays free!).
  - **Pass / Fail for E1:** PASS if exact matrix bracket enumeration confirms all `7` subalgebras of $S(0|5)$, exact $[S_3, \Lambda^3] = 0$, and `0` anomaly-free sub-superalgebras containing any of $\{S_0, S_2, S_4\}$.

- **E2 (Question 2 — Unique greatest group of changes at $N = 5$ with measure):**
  - **YES — there is a UNIQUE greatest group of changes containing all the others:**
    $$\mathfrak{H}_{\max} \;=\; \mathcal{I}_{\text{stand}} \;\rtimes\; S(0|5)_{\text{even}} \;=\; \bigl(\mathbb{C}^3 \otimes \Lambda^\bullet(\mathbf{5})\bigr) \;\rtimes\; \bigl(\mathbf{24} \oplus \overline{\mathbf{40}}\bigr)$$
    (dim `160` = `112` even + `48` odd, i.e., **the exact full list of `B2088` §1**!).
  - **Pass / Fail for E2:** PASS if every valid anomaly-free group of changes at $N = 5$ (with measure) is contained in $\mathfrak{H}_{\max}$.

- **E3 (Question 3 — What becomes of the `43`):**
  - The `43`-state odd set ($\overline{\mathbf{5}}_L \oplus 3\times\overline{\mathbf{5}}_R \oplus 2\times\mathbf{10}_R \oplus 3\times\mathbf{1}_R$) is **not closed under the bracket**: its minimal superalgebra closure applies $[S_0, [S_0, 3\times\overline{\mathbf{5}}_R]] = 3\times\mathbf{10}_R$, forcing the third $\mathbf{10}_R$ (plus $3\times\overline{\mathbf{10}}_{\text{even}}$ and $3\times\mathbf{5}_{\text{even}}$) into the list, raising the odd sector to **`53`** states with anomaly **$A_3 = -1 \neq 0$** (anomalous!). Thus the `43` is killed completely by bracket closure + anomaly cancellation without any "whole-sort" clause.
  - **Pass / Fail for E3:** PASS if explicit closure of the `43` yields `53` odd states with $A_3 = -1$.

- **E4 (Question 4 — Without the measure, and for $N = 3, 4, 6$):**
  - **Without the measure at $N = 5$ ($\mathcal{I}_{\text{stand}} \rtimes W(0|5)$):** The uniqueness of a greatest group **BREAKS!** Extra odd irreps $\mathbf{5}_L \subset W_2$ ($A_3 = +1$) and $\overline{\mathbf{10}}_L \subset W_4$ ($A_3 = -1$) become available and close into anomaly-free sub-superalgebras of $W(0|5)$ itself — specifically:
    1. **Vector-like $\mathfrak{gl}(5|1)$** ($\overline{\mathbf{5}}_L \oplus \mathbf{5}_L$, $A_3 = 0$), giving `58` odd states (`3` gens + vector-like pair);
    2. **Chiral 4th generation $\mathbf{5}_L \oplus \overline{\mathbf{10}}_L$** ($A_3 = 0$, closing with $W_5 = \overline{\mathbf{5}}_{\text{even}}$), giving **`63`** odd states (`4` chiral generations + `3×1_R`!);
    3. Plus $\overline{\mathbf{10}}_L$ (`A_3 = -1`, which annihilates $\Lambda^4$!) can pair with $\overline{\mathbf{5}}_R$! And we expect $\overline{\mathbf{40}} \subset W_3$ to clash with $\mathbf{5}_L$ (generating $\overline{\mathbf{15}}_L$), producing multiple incompatible maximal groups and **NO unique greatest one**! (We will compute the exact full list in Python!)
  - **$N = 3$ with measure:** $S_0 = \overline{\mathbf{3}}_L$ ($A_3 = -1$) CAN pair with any `1`-dimensional line $u \otimes \overline{\mathbf{3}}_R \subset \mathbb{C}^3 \otimes \Lambda^2(\mathbf{3})$ (since $[S_0, [S_0, \Lambda^2]] = \Lambda^0 = \mathbf{1}_R$ has $A_3 = 0$!), producing a $\mathbb{CP}^2$ family of incompatible maximal vector-like groups (`1` pair $\overline{\mathbf{3}}_L \oplus \overline{\mathbf{3}}_R$ + `3×1_R`, `9` odd states) — **NO unique greatest group**!
  - **$N = 4$ and $N = 6$ with measure:** We predict $\mathfrak{Q}_{\text{odd}} = 0$ (at $N = 4$, $\mathcal{I}_{\text{odd}}$ is all real/self-conjugate with $A_3 = 0$, unable to cancel $S_0$ or $S_2$; at $N = 6$, $\mathcal{I}_{\text{odd}}$ has even anomalies $\pm 2$ and $[S_0, [S_0, \Lambda^4]] = \Lambda^2$ again forces $V_2 \supset V_4 \implies A_3 \le -1$), leaving a **unique greatest group** $\mathcal{I}_{\text{stand}} \rtimes S(0|N)_{\text{even}}$ with purely vector-like/real odd matter (`24` states at $N=4$, `96` states at $N=6$)! (We will verify all $S_k$ anomalies and brackets at $N=3,4,5,6$, both with and without measure, in exact matrix code!)
  - **Pass / Fail for E4:** PASS if exact matrix enumeration at $N = 3, 4, 5, 6$ (with and without measure) confirms the exact maximal groups and unique-greatest yes/no table.

- **E5 (Question 5 — Choice accounting):**
  - Strictly **"one for another"** under `agy-002`'s ruthless accounting (replaces `B2085`'s external "whole-sort" clause with the structural "closed under the bracket" requirement; definitely **not** one more, since the whole-sort clause disappears completely) — or **"one choice less"** only if closure under composition of changes is counted as already intrinsic to calling them changes of the one algebra. Either way, all other choices (the measure — proved indispensable by Question 4! — $N = 5$, $D = 4$, and "all that can stand does") remain needed.
  - **Pass / Fail for E5:** PASS if the ledger explicitly separates what is retired ("whole-sort" clause) from what remains (measure, $N=5$, $D=4$, maximality principle).

- **E6 (Strict scope — `0 of 19`):** Blind, strictly data-free, no empirical numbers touched.
