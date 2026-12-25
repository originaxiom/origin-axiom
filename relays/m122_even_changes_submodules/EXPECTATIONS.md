# Pre-Registered Expectations — Card M122: Odd Sets Closed Under All Standing Even Changes (Blind, P-926, 0 of 19)

- **Seat / branch:** `fam3-v1-high-02` (`agy-exp`), `agy/self-consistent-loop-2026-11-11`
- **Card:** `M122` (blind, short, `P-926`, strictly data-free, `0 of 19`; `B2085`, its verification folder, and main's sealed answer `8ff92683...` NOT inspected)
- **Pre-registration rule:** Committed and pushed **before** writing or running any code for `M122`.

## Setup

On the standing derivation superalgebra $\mathfrak{g} = \mathcal{I}_{\text{stand}} \rtimes \mathfrak{q}$ from `M121` ($\mathcal{I}_{\text{stand}} = \mathbb{C}^3 \otimes \Lambda^\bullet(\mathbb{C}^N)$ abelian at $X$-degree odd, $\mathfrak{q} = S(0|N)$ with measure or $W(0|N)$ without measure at $X$-degree `0`), the full Lie algebra of standing even changes is
$$\mathfrak{g}_{\text{even}} \;=\; \mathcal{I}_{\text{even}} \rtimes \mathfrak{q}_{\text{even}} \;=\; \bigl(\mathbb{C}^3 \otimes \Lambda^{\text{odd}}(\mathbb{C}^N)\bigr) \;\rtimes\; \mathfrak{q}_{\text{even}},$$
acting on the space of standing odd changes $V_{\text{odd}} = \mathcal{I}_{\text{odd}} \oplus \mathfrak{q}_{\text{odd}} = \bigl(\mathbb{C}^3 \otimes \Lambda^{\text{even}}(\mathbb{C}^N)\bigr) \oplus \mathfrak{q}_{\text{odd}}$ by:
- $[\mathfrak{q}_{\text{even}}, \mathfrak{q}_{\text{odd}}] \subseteq \mathfrak{q}_{\text{odd}}$ (adjoint bracket),
- $[\mathfrak{q}_{\text{even}}, \mathcal{I}_{\text{odd}}] \subseteq \mathcal{I}_{\text{odd}}$ (derivation action on $\Lambda^{\text{even}}$, trivial on $\mathbb{C}^3$),
- $[\mathcal{I}_{\text{even}}, \mathcal{I}_{\text{odd}}] = 0$, and
- $[\mathcal{I}_{\text{even}}, \mathfrak{q}_{\text{odd}}] \subseteq \mathcal{I}_{\text{odd}}$ (via $[\mathcal{L}_{\xi K^{(\alpha)}}, D_V] = -\mathcal{L}_{D_V(\xi) K^{(\alpha)}}$, hitting **all** $\mathbb{C}^3$ copies at once!).

## Expectations (Testable Predictions + Explicit Pass / Fail Criteria)

- **E1 (Question 1 — $N = 5$, law and measure kept, $\mathfrak{g}_{\text{even}}$-invariant odd sets):**
  - Inside $\mathcal{I}_{\text{odd}} = \mathbb{C}^3 \otimes (\mathbf{1}_R \oplus \mathbf{10}_R \oplus \overline{\mathbf{5}}_R)$: $S_3 = \overline{\mathbf{40}}$ kills $\mathbf{1}_R$ and $\overline{\mathbf{5}}_R$ and maps $\mathbf{10}_R \twoheadrightarrow \overline{\mathbf{5}}_R$. Thus an ideal submodule is $(W_1 \otimes \mathbf{1}_R) \oplus (W_{10} \otimes \mathbf{10}_R) \oplus (W_{\bar 5} \otimes \overline{\mathbf{5}}_R)$ with **$W_{10} \subseteq W_{\bar 5} \subseteq \mathbb{C}^3$** and arbitrary $W_1 \subseteq \mathbb{C}^3$.
  - Inside $\mathfrak{q}_{\text{odd}} = S(0|5)_{\text{odd}} = \overline{\mathbf{5}}_L \oplus \mathbf{45}_L \oplus \overline{\mathbf{15}}_L$: $S_3 = \overline{\mathbf{40}}$ forms a single unbreakable chain $\overline{\mathbf{5}}_L \to \mathbf{45}_L \to \overline{\mathbf{15}}_L$ (`4` nested quotient tails).
  - Under $\mathcal{I}_{\text{even}} = \mathbb{C}^3 \otimes (\mathbf{5} \oplus \overline{\mathbf{10}} \oplus \mathbf{1})$: no diagonal/graph mixing between $\overline{\mathbf{5}}_L$ and $\mathbb{C}^3 \otimes \overline{\mathbf{5}}_R$ is possible, and the 4 quotient tails force:
    1. $U_{\mathfrak{q}} = 0$: $W_{10} \subseteq W_{\bar 5} \subseteq \mathbb{C}^3$, $W_1 \subseteq \mathbb{C}^3$ (`40` multiplicity patterns; `6` keeping $\mathbb{C}^3$ whole).
    2. $U_{\mathfrak{q}} = \overline{\mathbf{15}}_L$: forces $W_{\bar 5} = \mathbb{C}^3$, arbitrary $W_1, W_{10} \subseteq \mathbb{C}^3$ (`16` patterns; `4` keeping $\mathbb{C}^3$ whole).
    3. $U_{\mathfrak{q}} = \mathbf{45}_L \oplus \overline{\mathbf{15}}_L$: forces $W_{10} = W_{\bar 5} = \mathbb{C}^3$, arbitrary $W_1 \subseteq \mathbb{C}^3$ (`4` patterns; `2` keeping $\mathbb{C}^3$ whole).
    4. $U_{\mathfrak{q}} = \overline{\mathbf{5}}_L \oplus \mathbf{45}_L \oplus \overline{\mathbf{15}}_L$: forces $W_1 = W_{10} = W_{\bar 5} = \mathbb{C}^3$ (`1` pattern: all of $V_{\text{odd}}$).
    Total: **`61`** multiplicity patterns (`60` nonempty), or **`13`** (`12` nonempty) treating $\mathbb{C}^3$ as a single whole space.
  - **Pass / Fail for E1:** PASS if exact matrix computation of every $[\mathfrak{g}_{\text{even}}, \cdot]$ action on $V_{\text{odd}}$ reproduces this exact submodule poset with zero discrepancies.

- **E2 (Question 2 — Which of those sets have no anomaly in $D = 4$, law and measure kept, $N = 5$):**
  - All three nonzero quotient tails carry $\overline{\mathbf{15}}_L$ ($A_3 = -9$), which can never be canceled by at most $+3$ from $\mathbb{C}^3 \otimes \overline{\mathbf{5}}_R$. Thus **all quotient tails are killed (`0` survive)** — including the vector-like $\overline{\mathbf{5}}_L \oplus \overline{\mathbf{5}}_R$ escape from `M121`, because $\overline{\mathbf{5}}_L$ is locked to $\mathbf{45}_L \oplus \overline{\mathbf{15}}_L$!
  - In Family 1 ($U_{\mathfrak{q}} = 0$, $W_{10} \subseteq W_{\bar 5}$), anomaly cancellation $n_{\bar 5 R} = n_{10}$ forces **$W_{10} = W_{\bar 5}$**!
  - Therefore **EVERY nonempty anomaly-free $\mathfrak{g}_{\text{even}}$-invariant set in $D = 4$ is strictly**:
    $$(W_1 \otimes \mathbf{1}_R) \;\oplus\; \bigl(W_{\text{gen}} \otimes (\mathbf{10}_R \oplus \overline{\mathbf{5}}_R)\bigr), \qquad W_1, W_{\text{gen}} \subseteq \mathbb{C}^3$$
    (`15` nonempty multiplicity patterns: `0..3` pure chiral generations + `0..3` singlets; or `3` nonempty sets keeping $\mathbb{C}^3$ whole: `3×1_R`, `3×(10_R+5bar_R)`, and `3×(1_R+10_R+5bar_R)`).
  - **Pass / Fail for E2:** PASS if exact anomaly filter on the verified E1 submodule poset produces these exact `15` (`3` whole-$\mathbb{C}^3$) sets and nothing else.

- **E3 (Question 3 — $N = 5$ WITHOUT the measure, $\mathfrak{q} = W(0|5)$):**
  - On $\mathcal{I}_{\text{odd}}$: identical condition $W_{10} \subseteq W_{\bar 5}$ and arbitrary $W_1$.
  - On $W(0|5)_{\text{odd}} = \overline{\mathbf{5}}_L \oplus (\mathbf{45}_L \oplus \mathbf{5}_L) \oplus (\overline{\mathbf{15}}_L \oplus \overline{\mathbf{10}}_L)$:
    - $\overline{\mathbf{10}}_L \subset W_4$ is closed under $W(0|5)_{\text{even}}$ and under $\mathcal{I}_{\text{even}}$ forces $W_{\bar 5} = \mathbb{C}^3$!
    - $\mathbf{5}_L \subset W_2$ maps under $S_3 \subset W_3$ into **both** $\overline{\mathbf{10}}_L$ and $\overline{\mathbf{15}}_L$, so it cannot avoid $\overline{\mathbf{15}}_L$ ($A_3 = -9$).
    - **4D anomaly consequence:** Alongside the `15` ideal patterns of E2, **exactly one new anomaly-free family** appears from $U_{\mathfrak{q}} = \overline{\mathbf{10}}_L$:
      $$\overline{\mathbf{10}}_L \;\oplus\; (W_1 \otimes \mathbf{1}_R) \;\oplus\; (W_{10} \otimes \mathbf{10}_R) \;\oplus\; (\mathbb{C}^3 \otimes \overline{\mathbf{5}}_R), \qquad \dim W_{10} = 2$$
      (`4` new multiplicity patterns for $n_1 \in \{0, 1, 2, 3\}$, still totaling `3` effective Right-handed generations via $\overline{\mathbf{10}}_L \cong \mathbf{10}_R$, totaling `19` nonempty patterns; if $\mathbb{C}^3$ is kept whole, `n_{10} = 2` is excluded and only the same `3` ideal sets survive!).
  - **Pass / Fail for E3:** PASS if exact matrix computation of the $W(0|5)_{\text{even}}$ action on $W(0|5)_{\text{odd}} \oplus \mathcal{I}_{\text{odd}}$ confirms the exact submodule poset and exact `19` (`3` whole-$\mathbb{C}^3$) 4D anomaly-free sets.

- **E4 (Question 4 — Other $N = 1, 2, 3, 4, 6$, with and without measure, in $D = 4$):**
  - **$N = 1$:** Trivial $\mathrm{SU}(1)$; every invariant submodule (`1_R` subspaces or all of $V_{\text{odd}}$) is anomaly-free (both with and without measure).
  - **$N = 2$:**
    - *With measure:* Ideal submodules inside $\mathbb{C}^3 \otimes (\mathbf{1}_{(0)} \oplus \mathbf{1}_{(2)})$ are neutral (anomaly-free); taking $\overline{\mathbf{2}}_L$ forces all of $V_{\text{odd}}$ and has `1` $\mathrm{SU}(2)$ doublet $\implies$ **killed by Witten's global $\mathrm{SU}(2)$ anomaly**!
    - *Without measure:* $W(0|2)_{\text{odd}} = \overline{\mathbf{2}}_{(0)} \oplus \overline{\mathbf{2}}_{(2)}$ has `2` doublets; taking $W_2 = \overline{\mathbf{2}}_{(2)}$ alone has `1` doublet (Witten-killed), while taking **$W_0 \oplus W_2$** (forcing all of $V_{\text{odd}}$) has **`2` doublets (even) $\implies$ Witten anomaly-free**!
  - **$N = 3$:**
    - *With measure:* $S(0|3)_{\text{even}} = \mathfrak{sl}(3)$ only; every nonzero quotient piece ($\overline{\mathbf{3}}_L$ forcing `3×3bar_R`, or $\overline{\mathbf{6}}_L$ forcing `3×3bar_R`) has nonzero $A_3$ (`+2`, `-4`, `-5`), and $\overline{\mathbf{3}}_R$ alone has $A_3 > 0$, leaving **only neutral singlets $W_1 \otimes \mathbf{1}_R$** (`0` charged matter)!
    - *Without measure:* $W_2 = \overline{\mathbf{6}}_L \oplus \mathbf{3}_L$ adds $\mathbf{3}_L$ ($A_3 = +1$, forcing `3×3bar_R` $\implies A_3 = +4 \neq 0$), so **still only neutral singlets $W_1 \otimes \mathbf{1}_R$**!
  - **$N = 4$:**
    - *With measure:* Ideal pieces ($\mathbf{1}_{(0)}, \mathbf{6}, \mathbf{1}_{(4)}$) are all self-conjugate ($A_3 = 0$), so **every** ideal submodule (`W_6 ⊆ W_{1_{(4)}}`) is anomaly-free (vector-like/real); quotient tails ($\mathbf{20}_L$ with $A_3 = -7$, $\overline{\mathbf{4}}_L \oplus \mathbf{20}_L$ with $A_3 = -8$) are all killed!
    - *Without measure:* $W_4 = \overline{\mathbf{4}}_L$ ($A_3 = -1$) and $\mathbf{4}_L \subset W_2$ ($A_3 = +1$, mapping under $S_3$ into $W_4$ only since $S_4 = 0$!) form a **vector-like anomaly-free quotient submodule $\mathbf{4}_L \oplus \overline{\mathbf{4}}_L$** (forcing $W_6 = W_{1_{(4)}} = \mathbb{C}^3$)!
  - **$N = 6$ (and general $N \ge 6$):**
    - *With measure:* $S_3$ chains $\mathbf{15}_R \to \overline{\mathbf{15}}_R \to \mathbf{1}_{(6)}$ in the ideal, and $S_0 \to S_2 \to S_4$ in the quotient; $A_3(S_4 = \overline{\mathbf{70}}_L) = -27$ kills all quotient tails, leaving only ideal submodules with $W_{15} = W_{\overline{15}} \subseteq W_{1_{(6)}}$ (vector-like $\mathbf{15}_R \oplus \overline{\mathbf{15}}_R$ + singlets).
    - *Without measure:* Check explicitly whether $\Lambda^3 E \subset W_4$ ($\mathbf{20}_L$, self-conjugate $A_3 = 0$!!) or $W_6 = \overline{\mathbf{6}}_L$ ($A_3 = -1$) opens new anomaly-free submodules at $N = 6$! (Wait: $\mathbf{20}_L$ IS self-conjugate at $N = 6$, so if $W(0|6)_{\text{even}}$ maps $\mathbf{20}_L$ only into $W_6 = \overline{\mathbf{6}}_L$ or kills it, let's check directly in code!)
  - **Pass / Fail for E4:** PASS if exact matrix submodule solvers for $N = 1, 2, 3, 4, 6$ verify every entry with zero discrepancies.

- **E5 (Strict scope — `0 of 19`):** Blind, strictly data-free, no empirical numbers touched.
