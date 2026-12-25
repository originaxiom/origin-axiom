# Pre-Registered Expectations — Card M121: Everything That Can Change (Blind, P-926, 0 of 19)

- **Seat / branch:** `fam3-v1-high-02` (`agy-exp`), `agy/self-consistent-loop-2026-11-11`
- **Card:** `M121` (blind, `P-926`, strictly data-free, `0 of 19`; main's sealed answer `ec3ce8dd...`, the SM seat's page, and `sm2`'s page NOT inspected)
- **Pre-registration rule:** Committed and pushed **before** writing or running any code for `M121`.

## Expectations (Testable Predictions + Explicit Pass / Fail Criteria)

- **E1 (Question 1 — Derivations leaving $d$ standing, leaving the measure standing, bracket & ideal):**
  - On the graded-commutative superalgebra $\mathcal{A} = \Omega^\bullet(X_1) \otimes \Lambda^\bullet(\theta^1, \dots, \theta^N)$ (functions on $T[1]X_1 \times \mathbb{C}^{0|N}$, with odd derivation $d$ satisfying $d(\theta^a) = 0$ and Berezin–de Rham measure $\mu = \int_{X_1}\int d^N\theta$), every graded derivation $D \in \operatorname{Der}(\mathcal{A})$ leaving $d$ standing ($[D, d] = 0$) decomposes uniquely as
    $$D \;=\; \mathcal{L}_K \;+\; D_V, \qquad \mathcal{L}_K = [\iota_K, d], \quad K \in \Omega^\bullet(X_1; TX_1) \otimes \Lambda^\bullet(\theta), \quad D_V = \sum_{a=1}^N V^a \frac{\partial}{\partial \theta^a}, \quad d V^a = 0.$$
  - Leaving the measure standing as well ($\int D(\alpha) = 0$ for all $\alpha \in \mathcal{A}$) is equivalent to the Berezin superdivergence vanishing:
    $$\operatorname{sdiv}(D) \;=\; d\bigl(\tau(K)\bigr) \;-\; (-1)^{|D|} \operatorname{div}_\theta(V) \;=\; 0, \qquad \tau(K) := \sum_{i=1}^3 \iota_{\partial_i} K^i, \quad \operatorname{div}_\theta(V) := \sum_{a=1}^N \frac{\partial V^a}{\partial \theta^a}.$$
    On $X$-degree `0` (constant on $X_1$), $d(\tau(K))$ cannot contribute, strictly forcing $\operatorname{div}_\theta(V_0) = 0$ — cutting $W(0|N)$ ($\dim = N \cdot 2^N$) down to the special Cartan superalgebra $S(0|N)$ ($\dim = (N-1)2^N + 1$, killing the Euler operator $\sum_a \theta^a \partial_a$ and all nonzero-divergence shifts). On $\mathcal{L}_K$ alone ($V = 0$), this requires $d(\tau(K)) = 0$ (automatic at $p=0$, constant trace at $p=1$, closed 1-form trace at $p=2$, divergence-free at $p=3$).
  - Under the graded commutator $[D_1, D_2]$, both $\operatorname{Der}_d(\mathcal{A})$ and $\operatorname{Der}_{d, \mu}(\mathcal{A})$ are Lie superalgebras. The **$d$-exact derivations** $\mathcal{I} = \operatorname{im}(\operatorname{ad}_d) = \{\mathcal{L}_K + D_{dW}\}$ (resp. $\mathcal{I}_\mu = \mathcal{I} \cap \operatorname{Der}_{d,\mu}(\mathcal{A})$) form a **two-sided ideal** that every derivation maps into itself (and on constant $V_0$, the space-direction part $\mathcal{L}_K$ alone is already an ideal of $\mathcal{L} \rtimes S(0|N)$), with quotients $\operatorname{Der}_d / \mathcal{I} \cong W(0|N)$ and $\operatorname{Der}_{d, \mu} / \mathcal{I}_\mu \cong S(0|N)$ (simple for all $N \ge 3$; at $N = 2$, $S(0|2) = \mathfrak{sl}(2) \ltimes \overline{\mathbf{2}}$ has abelian ideal $\overline{\mathbf{2}}$).
  - **Pass / Fail for E1:** PASS if explicit symbolic/matrix verification on a finite superalgebra model confirms the exact decomposition, superdivergence identity $\operatorname{sdiv}(\mathcal{L}_K + D_V) = d(\tau(K)) - (-1)^{|D|} \operatorname{div}_\theta(V)$, ideal closure $[D, \mathcal{I}] \subseteq \mathcal{I}$, and exact dimension & simplicity of $S(0|N)$ for $N = 1 \dots 5$.

- **E2 (Question 2 — What stands on a closed odd history $X_1$ with no axis, with the Levi-Civita rule for carrying a direction):**
  - **Letter shifts $D_V$ (scalar forms on $X_1$, no direction):** Since $b_0(X_1) = 1$ and $b_1 = b_2 = b_3 = 0$, **only $X$-degree `0` (even along the history)** stands (`1` constant mode), giving **`1` copy of $S(0|N)$** ($\dim = (N-1)2^N + 1$) with measure preserved (or $W(0|N)$, $\dim = N \cdot 2^N$, without measure).
  - **Space-direction changes $\mathcal{L}_K$ ($K \in \Omega^\bullet(X_1; TX_1) \otimes \Lambda^\bullet(\theta)$ with Levi-Civita connection):** By `B2076`/`B2080`, on every closed odd history $X_1$ (no axis), the net standing count is **`3` net modes of odd degree along the history** (net index `-3`), each carrying all $2^N$ elements of $\Lambda^\bullet(\mathbb{C}^N)$ (total $\dim = 3 \cdot 2^N$).
    - On flat `(LP)^3` and every $\mathbb{H}^2 \times \mathbb{R}$ history `L^m P L P L P` ($m \ge 2$), the count is exact (`0` even, `3` odd), all `3` sit purely at degree `1`, and all `3` satisfy $d(\tau(K)) = 0$ directly.
    - On every geometry, the parallel identity $I_{TX} = dx^i \otimes \partial_i$ stands purely at degree `1` with $\mathcal{L}_{\eta I_{TX}} = \eta \cdot d$ and $d(\tau) = 0$; on spherical `LP` ($S^3$), the extra `(1 even, 1 odd)` conformal pair (`1` even + `4` odd = net `-3`) has $d(\tau(K_3)) \neq 0$ on the `3` odd conformal modes unless compensated by non-harmonic $V_3$.
  - **Pass / Fail for E2:** PASS if explicit verification confirms `1` mode at degree `0` for $D_V$ and `3` net odd-degree modes for $\mathcal{L}_K$ (with exact $d(\tau(K))$ check on flat `(LP)^3`, $\mathbb{H}^2 \times \mathbb{R}$, and spherical `LP` = $S^3$).

- **E3 (Question 3 — Complete sorting of all that stands by parity and as $\mathrm{SU}(N)$ sees it):**
  - Fixing $\theta^a \in \mathbf{N}$ and $\partial/\partial\theta^a \in \overline{\mathbf{N}}$:
    - **Quotient sort ($X$-degree `0`, Left-handed in $D$ dim, $S(0|N)$):**
      - Even: $\bigoplus_{k\text{ odd},\; 1 \le k \le N-1} S_k$ ($\dim = (N-1)2^{N-1} + \delta_{\text{even}}(N)$), where $S_1 = \mathfrak{sl}(N) = \operatorname{Adj}(\mathrm{SU}(N))$ and $S_k = \ker(\Lambda^k(\mathbf{N}) \otimes \overline{\mathbf{N}} \to \Lambda^{k-1}(\mathbf{N}))$. At $N = 5$: $\mathbf{24} \oplus \overline{\mathbf{40}}$ ($\dim 64$).
      - Odd (matter, Left): $\bigoplus_{k\text{ even},\; 0 \le k \le N-1} S_k$ ($\dim = (N-1)2^{N-1} + \delta_{\text{odd}}(N)$), starting with $S_0 = \overline{\mathbf{N}}$. At $N = 5$: $\overline{\mathbf{5}} \oplus \mathbf{45} \oplus \overline{\mathbf{15}}$ ($\dim 65$).
    - **Ideal sort (`3` net modes of odd $X$-degree, Right-handed in $D$ dim, $\mathcal{L}_{\eta K}$):**
      - Even: **`3` copies of $\Lambda^{\text{odd}}(\mathbf{N})$** ($\dim = 3 \cdot 2^{N-1}$; at $N = 5$: `3 × (5 ⊕ 10bar ⊕ 1)`, $\dim 48$).
      - Odd (matter, Right): **`3` copies of $\Lambda^{\text{even}}(\mathbf{N})$** ($\dim = 3 \cdot 2^{N-1}$; at $N = 5$: `3 × (1 ⊕ 10 ⊕ 5bar)`, $\dim 48$).
  - **Pass / Fail for E3:** PASS if exact character / Weyl-dimension computation confirms every irrep decomposition and dimension across $N = 1 \dots 8$.

- **E4 (Question 4 — Anomaly cancellation for every $N$ and every even $D$ by whole sorts, and by parts for $N = 5$):**
  - **By whole sorts** (requiring $I_{D+2}(F, R) \equiv 0$, plus Witten global $\mathrm{SU}(2)$ check at $N = 2$):
    1. **Ideal sort alone (`3 × Λ^even(N)` Right):**
       - $D \equiv 2 \pmod 4$: **none** (pure gravitational anomaly $\neq 0$ for all $N \ge 1$).
       - $D \equiv 0 \pmod 4$, $N$ even (or $N = 1$): **all $D = 4m$** (self-conjugate; trivial at $N = 1, 2$).
       - $D \equiv 0 \pmod 4$, $N \ge 3$ odd: **$D \le 2N - 6$** ($N = 3 \implies \emptyset$; **$N = 5 \implies D = 4$ UNIQUE**; $N = 7 \implies \{4, 8\}$; $N = 9 \implies \{4, 8, 12\}$).
    2. **Quotient sort alone ($S(0|N)_{\text{odd}}$ Left, and likewise $W(0|N)_{\text{odd}}$):**
       - **NONE** for any $N \ge 3$ and any even $D \ge 2$ (perturbatively anomalous in EVERY even $D$!). At $N = 2$: perturbatively free in $D = 4m$, but `1` doublet $\implies$ **Witten-anomalous** in $D = 4$ (and $D = 8$). Only trivial $N = 1$ stands in $D = 4m$.
    3. **Both sorts together ($S(0|N)_{\text{odd}, L} \oplus 3\,\Lambda^{\text{even}}(\mathbf{N})_R$):**
       - **NONE** for any $N \ge 3$ and any even $D \ge 2$! (Even at $N = 4$ in $D \equiv 2 \pmod 4$, where the pure gravitational anomaly $\Delta\dim = 24 - 24 = 0$ uniquely cancels, the gauge anomaly $\Delta\operatorname{ch}_{4m} > 0$ fails.) At $N = 2$: still `1` doublet (Witten-anomalous in $D = 4$). Only trivial $N = 1$ stands in $D = 4m$.
  - **By parts for $N = 5$** (exhaustive search over all `512` subsets of `{3×1_R, 3×10_R, 3×5bar_R, 1×5bar_L, 1×45_L, 1×15bar_L}` across $D = 2, 4, 6, 8, 10, 12$):
    - **$D \equiv 2 \pmod 4$ ($D = 2, 6, 10, \dots$):** **ONLY** the trivial vector-like pair $\overline{\mathbf{5}}_L \oplus \overline{\mathbf{5}}_R$ (`0` chiral matter).
    - **$D = 4$:** $\mathbf{45}_L$ ($A = -6$) and $\overline{\mathbf{15}}_L$ ($A = -9$) are **strictly excluded**; surviving subsets are precisely $n_{\bar 5 R} = n_{10} + m_{\bar 5 L}$ (any $n_1 \in \{0, 1, 2, 3\}$) — i.e. `0, 1, 2, or 3` chiral generations of $\mathbf{10}_R \oplus \overline{\mathbf{5}}_R$ (for $m_{\bar 5 L} = 0$), OR `1` vector-like pair $\overline{\mathbf{5}}_L \oplus \overline{\mathbf{5}}_R$ plus `0, 1, or 2` chiral generations (for $m_{\bar 5 L} = 1$).
    - **$D \equiv 0 \pmod 4,\; D \ge 8$ ($D = 8, 12, \dots$):** **ONLY** neutral singlets $n_1 \times \mathbf{1}_R$ and/or the trivial vector-like pair $\overline{\mathbf{5}}_L \oplus \overline{\mathbf{5}}_R$ (`0` chiral charged matter).
  - **Pass / Fail for E4:** PASS if exact symbolic Chern-character polynomial verification across $N = 1 \dots 10$ and $D = 2 \dots 16$ (plus all `512` parts for $N = 5$) confirms every single entry with zero discrepancies.

- **E5 (Strict scope — `0 of 19`):** Blind, strictly data-free, no empirical numbers touched.
