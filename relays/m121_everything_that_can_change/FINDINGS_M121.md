# Card M121 (Blind, P-926, 0 of 19): Everything That Can Change

- **Seat / branch:** `fam3-v1-high-02` (`agy-exp`), `agy/self-consistent-loop-2026-11-11`
- **Pre-registered expectations commit:** `87d6dc4c6` ([EXPECTATIONS.md](EXPECTATIONS.md), committed & pushed before any code was written or run; untouched since)
- **Blind & scope discipline:** `0 of 19` (strictly data-free). Main's sealed answer (`ec3ce8dd...`), the SM seat's page, and `sm2`'s page were NOT read.
- **Verification script & outputs:**
  - [m121_everything_that_can_change.py](m121_everything_that_can_change.py)
  - [m121_everything_that_can_change_run.json](m121_everything_that_can_change_run.json)
  - [m121_standing_odd_dims_by_N.plate-data.json](m121_standing_odd_dims_by_N.plate-data.json) (`seat_data_problems == []`)
  - [m121_anomaly_free_ND_whole_sorts.plate-data.json](m121_anomaly_free_ND_whole_sorts.plate-data.json) (`seat_data_problems == []`)

---

## Executive Answers (All of It, Wanted or Not)

Let $X_1$ be a closed odd history (closed with no axis, so $b_0(X_1) = 1$ and $b_1 = b_2 = b_3 = 0$), and form the single graded-commutative algebra
$$\mathcal{A} \;=\; \Omega^\bullet(X_1) \otimes \Lambda^\bullet(\theta^1, \dots, \theta^N) \;=\; C^\infty\bigl(T[1]X_1 \times \mathbb{C}^{0|N}\bigr),$$
with odd law $d$ ($d(\theta^a) = 0$) and Berezin–de Rham measure $\mu = \int_{X_1}\int d^N\theta$. A *change* is a graded derivation $D \in \operatorname{Der}(\mathcal{A})$ of parity $|D| \in \mathbb{Z}_2$.

1. **Question 1 — Leaving the law $d$ standing, leaving the measure $\mu$ standing, bracket structure, and the ideal:**
   - **Leaving the law $d$ standing ($[D, d] = 0$):** Every derivation in $\operatorname{Der}_d(\mathcal{A})$ decomposes **uniquely** as
     $$D \;=\; \mathcal{L}_K \;+\; D_V,$$
     where:
     - $\mathcal{L}_K := [\iota_K, d]$ is the Frölicher–Nijenhuis Lie derivative along an **arbitrary** $K \in \Omega^\bullet(X_1; TX_1) \otimes \Lambda^\bullet(\theta)$ (a form-and-letter-valued vector field on $X_1$, acting by $\mathcal{L}_K(x^i) = K^i$, $\mathcal{L}_K(dx^i) = (-1)^{|K|} d K^i$, $\mathcal{L}_K(\theta^a) = 0$), and
     - $D_V := \sum_{a=1}^N V^a \frac{\partial}{\partial \theta^a}$ is a letter shift with **$d$-closed** form coefficients **$d V^a = 0$** ($V^a \in \Omega^\bullet_{\text{closed}}(X_1) \otimes \Lambda^\bullet(\theta)$).
   - **Leaving the measure $\mu$ standing as well ($\int D(\alpha) = 0$ for all $\alpha \in \mathcal{A}$):** By exact Berezin–de Rham integration by parts ($\int D(\alpha) = -\int \operatorname{sdiv}(D)\,\alpha$, verified to `1.99e-15`), a change $D = \mathcal{L}_K + D_V \in \operatorname{Der}_d(\mathcal{A})$ preserves the measure **if and only if** its Berezin superdivergence vanishes:
     $$\operatorname{sdiv}\bigl(\mathcal{L}_K + D_V\bigr) \;=\; d\bigl(\tau(K)\bigr) \;-\; (-1)^{|D|} \operatorname{div}_\theta(V) \;=\; 0, \qquad \tau(K) := \sum_{i=1}^3 \iota_{\partial_i} K^i, \quad \operatorname{div}_\theta(V) := \sum_{a=1}^N \frac{\partial V^a}{\partial \theta^a}.$$
     - At **$X$-degree `0`** (constant on $X_1$), $d(\tau(K))$ has degree $\ge 1$ and cannot cancel $\operatorname{div}_\theta(V_0)$, strictly forcing **$\operatorname{div}_\theta(V_0) = 0$**: this cuts the full letter superalgebra $W(0|N)$ ($\dim = N\cdot 2^N$) down to the **special Cartan superalgebra $S(0|N)$** ($\dim = (N-1)2^N + 1$), killing the Euler operator $\sum_a \theta^a \partial_a$ and all nonzero-divergence letter shifts.
     - On **$\mathcal{L}_K$ alone** ($V = 0$), measure preservation requires **$d(\tau(K)) = 0$**: automatic at $p = 0$ ($\tau = 0$), constant trace $\operatorname{tr}(K_1) \in \Lambda^\bullet(\theta)$ at $p = 1$, closed 1-form trace at $p = 2$, and $\operatorname{div}(K_3) = 0$ at $p = 3$.
     - *(In $X$-degrees $p \ge 1$, a nonzero $d(\tau(K))$ can also be compensated by a non-harmonic $d$-closed $V_p$ with $\operatorname{div}_\theta(V_p) = (-1)^{|D|} d(\tau(K))$.)*
   - **How two of them act on one another & the ideal ("a part that all the others take into itself"):**
     - Under the graded commutator $[D_1, D_2] = D_1 D_2 - (-1)^{|D_1||D_2|} D_2 D_1$, both $\operatorname{Der}_d(\mathcal{A})$ and $\operatorname{Der}_{d, \mu}(\mathcal{A})$ are **Lie superalgebras**.
     - **The two-sided ideal:** The $d$-exact derivations
       $$\mathcal{I} \;=\; \operatorname{im}(\operatorname{ad}_d) \;=\; \bigl\{\mathcal{L}_K + D_{dW}\bigr\} \qquad \bigl(\text{and } \mathcal{I}_\mu = \mathcal{I} \cap \operatorname{Der}_{d,\mu}(\mathcal{A})\bigr)$$
       form a **two-sided ideal** mapped into itself by every $D$ (since $[D, [B, d]] = [[D, B], d]$). Note that $\mathcal{L}$ alone is **not** an ideal of all of $\operatorname{Der}_d$ because $[\mathcal{L}_K, D_{V_p}]$ produces $(-1)^{|K|} D_{d(\iota_K V_p)} \neq 0$ for $p \ge 1$ (verified directly, `exits_L = True`); however, on the standing constant-$V_0$ subalgebra $\mathcal{L} \rtimes S(0|N)$, $\iota_K(V_0) = 0$, so **$\mathcal{L}$ itself is an ideal**!
     - **Quotients:** Because $H^0(X_1) = \mathbb{C}$ and $H^{1,2,3}(X_1) = 0$,
       $$\operatorname{Der}_d(\mathcal{A}) / \mathcal{I} \;\cong\; W(0|N) \quad (\dim N\cdot 2^N), \qquad \operatorname{Der}_{d,\mu}(\mathcal{A}) / \mathcal{I}_\mu \;\cong\; S(0|N) \quad (\dim (N-1)2^N + 1).$$
       Explicit matrix verification for $N = 1 \dots 5$ confirms $S(0|N)$ is **simple** for all $N \ge 3$ (while at $N = 2$, $S(0|2) = \mathfrak{sl}(2) \ltimes \overline{\mathbf{2}}$ has abelian ideal $\overline{\mathbf{2}}$; at $N = 1$, $S(0|1) = \mathbb{C}^{0|1}$).

2. **Question 2 — Which of them stand on the closed odd history $X_1$ (no axis), with the Levi-Civita rule for carrying a direction:**
   - **Sort B — Letter changes $D_V$ (scalar forms on $X_1$, no direction):** Since $b_0(X_1) = 1$ and $b_1 = b_2 = b_3 = 0$, **only degree `0` along the history** (even!) stands (`1` constant mode): **`1` copy of $S(0|N)$** (dim $(N-1)2^N + 1$) with measure preserved (or $W(0|N)$, dim $N\cdot 2^N$, without measure).
   - **Sort A — Space-direction changes $\mathcal{L}_K$ ($K \in \Omega^\bullet(X_1; TX_1) \otimes \Lambda^\bullet(\theta)$, carrying a direction $TX_1$ with the Levi-Civita connection):** By `B2076` (`M112`) and `B2080` (`M116`), on every closed odd history $X_1$ (no axis), the net standing count is **`3` net modes of odd degree along the history** (net index `-3`), each carrying all $2^N$ elements of $\Lambda^\bullet(\mathbb{C}^N)$ (net dim $3 \cdot 2^N$):
     - On **flat `(LP)^3`** ($\mathbb{E}^3$) and every **$\mathbb{H}^2 \times \mathbb{R}$** history `L^m P L P L P` ($m \ge 2$): exact **`0` even, `3` odd** — all `3` sit purely at **degree `1`**, and all `3` have constant/zero trace (`[1, 1, 1]` and `[1, 2, 0]`), so **all `3` preserve the measure $d(\tau(K)) = 0$ directly**.
     - On **every** Riemannian geometry, the parallel identity $I_{TX} = dx^i \otimes \partial_i$ stands purely at **degree `1`** with $\tau(I_{TX}) = 3 \implies d(\tau) = 0$ and acts as $\mathcal{L}_{\eta I_{TX}} = \eta \cdot d$ (`1` exact mode on every history!).
     - *(Unwanted / geometric caveat, `B2080`:)* On **spherical `LP` ($S^3$)**, there is an extra `(1 even, 1 odd)` conformal pair (`1` even + `4` odd = net `-3`), and our symbolic check shows that while $I_{TX}$ and $\Psi_4^{\text{even}}$ satisfy $d(\tau) = 0$, the `3` conformal odd modes $\Psi_{1,2,3}^{\text{odd}}$ have $d(\tau(K_3)) = -6 x_a\,\mathrm{vol} \neq 0$ (they do not preserve the measure without a non-harmonic $V_3$ compensation!). On hyperbolic $X_1$, the topological index is still `-3` (`3` net odd-degree modes, including $I_{TX}$ at $p = 1$).

3. **Question 3 — Complete sorting of all that stands by parity and as $\mathrm{SU}(N)$ sees it** (fixing $\theta^a \in \mathbf{N}$, $\partial/\partial\theta^a \in \overline{\mathbf{N}}$; conjugating $\theta \leftrightarrow \overline{\mathbf{N}}$ conjugates every rep uniformly):

   | Standing sort | $X_1$-degree & `B2083` hand | Parity | $\mathrm{SU}(N)$ decomposition (general $N$) | General dim | Explicit $N = 5$ decomposition (dim) |
   |---|---|---|---|---:|---|
   | **Quotient $S(0|N)$** (`1` mode) | **Even (`0`) $\implies$ Left** | **Even** | $\bigoplus_{k\text{ odd},\, 1 \le k \le N-1} S_k$ ($S_1 = \mathfrak{sl}(N) = \mathrm{Adj}$) | $(N-1)2^{N-1} + \delta_{\text{even}}(N)$ | $\mathbf{24} \oplus \overline{\mathbf{40}}$ (`64`) |
   | **Quotient $S(0|N)$** (`1` mode) | **Even (`0`) $\implies$ Left** | **Odd (matter)** | $\bigoplus_{k\text{ even},\, 0 \le k \le N-1} S_k$ ($S_0 = \overline{\mathbf{N}}$) | $(N-1)2^{N-1} + \delta_{\text{odd}}(N)$ | $\overline{\mathbf{5}} \oplus \mathbf{45} \oplus \overline{\mathbf{15}}$ (`65`) |
   | **Ideal $\mathcal{L}_K$** (`3` net modes) | **Odd (`1`/`3`) $\implies$ Right** | **Even** | $3 \times \Lambda^{\text{odd}}(\mathbf{N})$ | $3 \cdot 2^{N-1}$ | $3 \times (\mathbf{5} \oplus \overline{\mathbf{10}} \oplus \mathbf{1})$ (`48`) |
   | **Ideal $\mathcal{L}_K$** (`3` net modes) | **Odd (`1`/`3`) $\implies$ Right** | **Odd (matter)** | $3 \times \Lambda^{\text{even}}(\mathbf{N})$ | $3 \cdot 2^{N-1}$ | $3 \times (\mathbf{1} \oplus \mathbf{10} \oplus \overline{\mathbf{5}})$ (`48`) |

   *(Here $S_k := \ker(\Lambda^k(\mathbf{N}) \otimes \overline{\mathbf{N}} \to \Lambda^{k-1}(\mathbf{N}))$ is the irreducible $\mathrm{SU}(N)$ hook representation of highest weight $\omega_k + \omega_{N-1}$ and dimension $N\binom{N}{k} - \binom{N}{k-1}$. Notice also what the measure condition $\operatorname{div}_\theta = 0$ removes from $W(0|5)_{\text{odd}} = \Lambda^{\text{even}}(\mathbf{5}) \otimes \overline{\mathbf{5}}$: it kills $\mathbf{5}_L \oplus \overline{\mathbf{10}}_L$, which would otherwise be an anomaly-free **fourth** generation!)*

4. **Question 4 — Anomaly cancellation for every $N$ and every even $D$ (by whole sorts) and by parts for $N = 5$:**
   - **By whole sorts** (requiring $I_{D+2}(F, R) \equiv 0$, plus Witten's global $\mathrm{SU}(2)$ check at $N = 2$):
     1. **Ideal sort alone (`3 × Λ^even(N)` Right):**
        - $D \equiv 2 \pmod 4$: **NO $N \ge 1$** (pure gravitational anomaly $-3\cdot 2^{N-1}[\widehat{A}(R)]_{D+2} \neq 0$).
        - $D \equiv 0 \pmod 4$, $N$ even (or $N = 1$): **ALL $D = 4m$** (`4, 8, 12, ...`; self-conjugate; trivial at $N = 1, 2$).
        - $D \equiv 0 \pmod 4$, $N \ge 3$ odd: **$D \le 2N - 6$** ($N = 3 \implies \emptyset$; **$N = 5 \implies D = 4$ UNIQUE!**; $N = 7 \implies \{4, 8\}$; $N = 9 \implies \{4, 8, 12\}$).
     2. **Quotient sort alone ($S(0|N)_{\text{odd}}$ Left — and identically $W(0|N)_{\text{odd}}$ without measure):**
        - **$N \ge 3$: NO even $D \ge 2$!** (Perturbatively anomalous in **every** even $D$: pure gravitational anomaly in $D \equiv 2 \pmod 4$; strictly nonzero gauge anomaly $-O\cdot C_N$ in every $D \equiv 0 \pmod 4$, with $D = 4$ cubic anomaly $A_3 = -8$ at $N = 3$ and $A_3 = -2^{N-1}$ for all $N \ge 4$!)
        - **$N = 2$:** Perturbatively free in $D = 4m$, but $S(0|2)_{\text{odd}} = \overline{\mathbf{2}}$ is **`1` doublet (odd) $\implies$ killed by Witten's global $\mathrm{SU}(2)$ anomaly in $D = 4$** (and $D = 8$).
        - **$N = 1$:** Trivial neutral $\mathbf{1}_L$, anomaly-free in all $D = 4m$.
     3. **Both sorts together ($S(0|N)_{\text{odd}, L} \oplus 3\,\Lambda^{\text{even}}(\mathbf{N})_R$ — and in fact for ANY multiplicity $m \in \{1, 2, 3, 4\}$ of $\Lambda^{\text{even}}(\mathbf{N})_R$!):**
        - **$N \ge 3$: NO even $D \ge 2$!** (Even at $N = 4$ in $D \equiv 2 \pmod 4$, where the pure gravitational anomaly $\Delta\dim = 24 - 24 = 0$ uniquely cancels, the gauge anomaly $\Delta\operatorname{ch}_{4m}(t, -t, 0, 0) > 0$ fails!)
        - **$N = 2$:** Still `1` doublet (Witten-anomalous in $D = 4$).
        - **$N = 1$:** All $D = 4m$ (or all even $D$ at $m = 1$, vector-like $\mathbf{1}_L \oplus \mathbf{1}_R$).
     - **Bottom line by whole sorts:** For any nontrivial gauge group ($N \ge 2$), the quotient $S(0|N)_{\text{odd}}$ **never** stands (neither alone nor combined with the ideal) — **ONLY the ideal sort `3 × Λ^even(N)` Right stands**, and for $N = 5$ it picks **$D = 4$ uniquely**!
   - **By parts for $N = 5$** (exhaustive check of all `511` nonempty subsets of `{3×1_R, 3×10_R, 3×5bar_R, 1×5bar_L, 1×45_L, 1×15bar_L}`):
     - **$D \equiv 2 \pmod 4$ (`D = 2, 6, 10, ...`):** **`1` survivor** — **ONLY** the trivial vector-like pair $\overline{\mathbf{5}}_L \oplus \overline{\mathbf{5}}_R$ (`0` chiral matter, `0` all-or-nothing survivors).
     - **$D = 4$:** **`27` survivors** (`20` with chiral charged matter). Because $A_3(\overline{\mathbf{5}}_L, \mathbf{45}_L, \overline{\mathbf{15}}_L) = (-1, -6, -9)$ while the maximum positive anomaly from the ideal is $+3$ (from $3 \times \overline{\mathbf{5}}_R$), **$\mathbf{45}_L$ and $\overline{\mathbf{15}}_L$ are STRICTLY DEAD (`0` survivors contain either)**. The surviving subsets are **precisely**:
       $$n_{\bar 5 R} \;=\; n_{10} + m_{\bar 5 L}, \qquad n_1 \in \{0, 1, 2, 3\},\quad n_{10}, n_{\bar 5 R} \in \{0, 1, 2, 3\},\quad m_{\bar 5 L} \in \{0, 1\},$$
       i.e., either (i) **$m_{\bar 5 L} = 0$:** `0, 1, 2, or 3` purely chiral generations of $\mathbf{10}_R \oplus \overline{\mathbf{5}}_R$ (+ `0..3` neutral $\mathbf{1}_R$'s), or (ii) **$m_{\bar 5 L} = 1$:** `1` vector-like pair $\overline{\mathbf{5}}_L \oplus \overline{\mathbf{5}}_R$ + `0, 1, or 2` chiral generations (+ `0..3` $\mathbf{1}_R$'s). Taking each of the 6 irrep types all-or-nothing leaves **only `3` survivors**: `{3×1_R}`, `{3×10_R, 3×5bar_R}`, and `{3×1_R, 3×10_R, 3×5bar_R}` (strictly the ideal!).
     - **$D \equiv 0 \pmod 4,\; D \ge 8$ (`D = 8, 12, ...`):** **`7` survivors**, **`0` with chiral charged matter** — ONLY neutral singlets $n_1 \times \mathbf{1}_R$ and/or the trivial vector-like pair $\overline{\mathbf{5}}_L \oplus \overline{\mathbf{5}}_R$!

---

## 1. Question 1: Exact Derivations, Superdivergence, and Ideal Structure

Viewing $\mathcal{A} = \Omega^\bullet(X_1) \otimes \Lambda^\bullet(\theta^1, \dots, \theta^N)$ as $C^\infty(T[1]X_1 \times \mathbb{C}^{0|N})$ with even coordinates $x^i$ and odd coordinates $\psi^i := dx^i$ ($i = 1, 2, 3$) and $\theta^a$ ($a = 1, \dots, N$), the law is $d = \psi^i \frac{\partial}{\partial x^i}$ and any graded derivation is $D = K^i \frac{\partial}{\partial x^i} + M^i \frac{\partial}{\partial \psi^i} + V^a \frac{\partial}{\partial \theta^a}$.

1. **$[D, d] = 0$:** Evaluating on $x^i$, $\psi^i$, $\theta^a$ yields $M^i = (-1)^{|D|} d(K^i)$ and $d(V^a) = 0$ identically, so $D = \mathcal{L}_K + D_V$.
2. **Berezin superdivergence:** Substituting $M^i = (-1)^{|D|} \psi^j \partial_{x^j} K^i$ into $\operatorname{sdiv}(D) = \partial_{x^i} K^i - (-1)^{|D|} \partial_{\psi^i} M^i - (-1)^{|D|} \partial_{\theta^a} V^a$ cancels $\partial_{x^i} K^i$ identically and leaves
   $$\operatorname{sdiv}(D) \;=\; d\bigl(\tau(K)\bigr) \;-\; (-1)^{|D|} \operatorname{div}_\theta(V).$$
3. **Finite superalgebra verification** (exact Fourier mode pair $(k, -k)$ on $T^3$ with $N = 2$, `32`-dim exterior algebra, both parities $|D| \in \{0, 1\}$, both $k = 0$ and $k \neq 0$):
   - `[D, d] = 0` max error: **`2.94e-14`**.
   - Exact integration-by-parts identity $[D(\alpha)]_{\text{top}} = -[\operatorname{sdiv}(D)\,\alpha]_{\text{top}}$ across all 32 basis monomials: max error **`1.99e-15`**.
   - Non-ideal test for $\mathcal{L}$ alone: for $K = e^{i x_1} dx^1 \otimes \partial_{x^2}$ ($p = 1$) and $V^1 = d(e^{i x_2})$ ($p = 1$), $[\mathcal{L}_K, D_V](\theta^1) = -d(\iota_K V^1) = -e^{i(x_1+x_2)} dx^1 \wedge dx^2 \neq 0$ (exact match `0.00e+00`), proving $\mathcal{L}$ exits into $D_{dW}$ while $\mathcal{I} = \operatorname{im}(\operatorname{ad}_d) = \{\mathcal{L}_K + D_{dW}\}$ is the exact two-sided ideal!
4. **Explicit matrix verification of $W(0|N)$ and $S(0|N)$ ($N = 1 \dots 5$):**

| $N$ | $\dim W(0|N)$ | $\dim S(0|N) = (N-1)2^N + 1$ | $\dim S_{\text{even}}$ | $\dim S_{\text{odd}}$ | Closure err | $\dim [S, S]$ | Simple? |
|---:|---:|---:|---:|---:|---:|---:|---|
| `1` | `2` | `1` | `0` | `1` | `0.00e+00` | `0` | No (abelian $\mathbb{C}^{0|1}$) |
| `2` | `8` | `5` | `3` | `2` | `3.14e-16` | `5` | No (abelian ideal $S_0 = \overline{\mathbf{2}}$) |
| `3` | `24` | `17` | `8` | `9` | `7.62e-16` | `17` | **Yes** |
| `4` | `64` | `49` | `25` | `24` | `9.31e-16` | `49` | **Yes** |
| `5` | `160` | `129` | `64` | `65` | `2.07e-15` | `129` | **Yes** |

---

## 2. Questions 2 & 3: Standing Modes & $\mathrm{SU}(N)$ Sorting

- **Standing letter shifts $D_V$:** $b_0(X_1) = 1$, $b_1 = b_2 = b_3 = 0 \implies$ `1` mode at degree `0` (even $\implies$ Left-handed in $D$ dim), giving $S(0|N)$ with measure preserved (or $W(0|N)$ without measure).
- **Standing space-direction shifts $\mathcal{L}_K$:** By `B2076`/`B2080`, `3` net modes of odd $X_1$-degree (Right-handed in $D$ dim), carrying all of $\Lambda^\bullet(\mathbb{C}^N)$:
  - Because $K$ has odd $X_1$-degree, $|\mathcal{L}_{\eta K}| = (1 + |\eta|) \bmod 2$, so **odd** (matter) derivations carry **$\Lambda^{\text{even}}(\mathbf{N})$** (`3` Right-handed copies!) and **even** derivations carry **$\Lambda^{\text{odd}}(\mathbf{N})$** (`3` copies).
  - Direct $d(\tau(K))$ check: on flat `(LP)^3` (`traces = [1, 1, 1]`) and $\mathbb{H}^2 \times \mathbb{R}$ `L^m P L P L P` (`traces = [1, 2, 0]`), all `3` modes sit purely at $p = 1$ and satisfy $d(\tau(K)) = 0$ directly. On spherical `LP` ($S^3$), symbolic spherical-coordinate calculation gives $\operatorname{div}(\nabla x_a) = -3 x_a$ ($a = 1 \dots 4$), confirming $d(\tau) = 0$ on $I_{TX}$ and $\Psi_4^{\text{even}}$, whereas the `3` conformal odd modes $\Psi_{1,2,3}^{\text{odd}}$ have $d(\tau(K_3)) = -6 x_a\,\mathrm{vol} \neq 0$ (non-measure-preserving on their own).
- **Explicit $\mathrm{SU}(5)$ indices of every standing odd and even irrep** (normalized to $T_2(\mathbf{5}) = 1$, $A_3(\mathbf{5}) = 1$):

| Irrep | Origin | Hand (`B2083`) | Standing mult | $\dim$ | $T_2 / T_2(\mathbf{5})$ | $A_3 / A_3(\mathbf{5})$ |
|---|---|---|---:|---:|---:|---:|
| $\mathbf{1}$ | Ideal $\mathcal{L}_K$ ($k = 0$) | Right | `3` | `1` | `0` | `0` |
| $\mathbf{10}$ | Ideal $\mathcal{L}_K$ ($k = 2$) | Right | `3` | `10` | `3` | `+1` |
| $\overline{\mathbf{5}}$ | Ideal $\mathcal{L}_K$ ($k = 4$) | Right | `3` | `5` | `1` | `-1` |
| $\overline{\mathbf{5}} = S_0$ | Quotient $S(0|5)_{\text{odd}}$ ($k = 0$) | Left | `1` | `5` | `1` | `-1` |
| $\mathbf{45} = S_2$ | Quotient $S(0|5)_{\text{odd}}$ ($k = 2$) | Left | `1` | `45` | `24` | `-6` |
| $\overline{\mathbf{15}} = S_4$ | Quotient $S(0|5)_{\text{odd}}$ ($k = 4$) | Left | `1` | `15` | `7` | `-9` |
| *($\mathbf{24} = S_1$, $\overline{\mathbf{40}} = S_3$)* | *Quotient $S(0|5)_{\text{even}}$ (bosonic)* | *Left* | *`1`* | *`24, 40`* | *`10, 22`* | *`0, -16`* |
| *($\mathbf{5} \oplus \overline{\mathbf{10}}$)* | *Killed by measure ($W_{\text{odd}} \setminus S_{\text{odd}}$)* | *Left* | *`0` (killed)* | *`5 + 10`* | *`1 + 3`* | *`+1 - 1 = 0`* |

---

## 3. Question 4: Exact $(N, D)$ Whole-Sort Proof & Exhaustive $N = 5$ By-Parts Census

### 3.1 Exact Chern characters (verified by Method A weight sums vs Method B generating functions: `0` mismatches for all $N = 1 \dots 8$, $r = 0 \dots 9$)

With $C_N(x) = 2^{N-1}\prod \cosh(x_i/2)$, $S_N(x) = (-1)^N 2^{N-1}\prod \sinh(x_i/2)$, $E(x) = \sum \cosh(x_i)$, and $O(x) = \sum \sinh(x_i)$ ($\sum x_i = 0$):
$$\operatorname{ch}_{\Lambda^{\text{even}}}(x) = C_N + S_N, \qquad \operatorname{ch}_{S(0|N)_{\text{odd}}}(x) = \bigl[(E - 1) C_N + \delta_{\text{odd}}(N)\bigr] - O \cdot C_N + (E + 1) S_N - O \cdot S_N.$$
- **Why $S(0|N)_{\text{odd}}$ alone and $S(0|N)_{\text{odd}, L} \oplus m\,\Lambda^{\text{even}}(\mathbf{N})_R$ BOTH fail for every $N \ge 3$ and every even $D \ge 2$:**
  - In $D \equiv 2 \pmod 4$: $\dim S_{\text{odd}} = (N-1)2^{N-1} + \delta_{\text{odd}} > 0$ kills $S_{\text{odd}}$ alone. For Both with $m = 3$, $\Delta\dim = (N-4)2^{N-1} + \delta_{\text{odd}}$ vanishes **only** at $N = 4$ (`24 - 24 = 0`), where $\Delta\operatorname{ch}_{4k}(t, -t, 0, 0) = [2(\cosh t - 1) \cdot 8\cosh^2(t/2)]_{4k} > 0$ still fails pure gauge anomalies for every $D = 4k - 2$.
  - In $D \equiv 0 \pmod 4$: on $x = (t, t, -2t, 0, \dots, 0)$, $S_N(x) \equiv 0$ for all $N \ge 4$, leaving strictly positive $[-O(x) C_N(x)]_{4k+2} > 0$ for every $D = 4k \ge 4$ (independent of $m$!); at $N = 3$, $-O\cdot C_3$ and $(E + 1 - m) S_3$ are both strictly positive at every odd power of $t$ for $m \le 3$ (and direct check shows `[]` even for $m = 4$!).

### 3.2 Verified $(N, D)$ whole-sort table ($N = 1 \dots 8$, even $D = 2 \dots 16$; see [m121_anomaly_free_ND_whole_sorts.plate-data.json](m121_anomaly_free_ND_whole_sorts.plate-data.json))

| $N$ | $\dim(3\Lambda^{\text{even}})$ | $\dim S_{\text{odd}}$ | $A_3(\Lambda^{\text{even}}, S_{\text{odd}}, \text{Both})$ | AF $D \le 16$: **Ideal alone** | AF $D \le 16$: **Quotient $S_{\text{odd}}$ alone** | AF $D \le 16$: **Both together** |
|---:|---:|---:|---|---|---|---|
| `1` | `3` | `1` | `—` | `4, 8, 12, 16` (trivial) | `4, 8, 12, 16` (trivial) | `4, 8, 12, 16` (trivial) |
| `2` | `6` | `2` | `—` | `4, 8, 12, 16` (trivial) | `[]` *(Witten $\mathrm{SU}(2)$ kills `1` doublet)* | `[]` *(Witten $\mathrm{SU}(2)$ kills `1` doublet)* |
| `3` | `12` | `9` | `(-1, -8, -5)` | **`[]`** | **`[]`** | **`[]`** |
| `4` | `24` | `24` | `(0, -8, -8)` | `4, 8, 12, 16` | **`[]`** | **`[]`** |
| **`5`** | **`48`** | **`65`** | **`(0, -16, -16)`** | **`[4]` UNIQUE!** | **`[]`** | **`[]`** |
| `6` | `96` | `160` | `(0, -32, -32)` | `4, 8, 12, 16` | **`[]`** | **`[]`** |
| `7` | `192` | `385` | `(0, -64, -64)` | `4, 8` | **`[]`** | **`[]`** |
| `8` | `384` | `896` | `(0, -128, -128)` | `4, 8, 12, 16` | **`[]`** | **`[]`** |

### 3.3 Exhaustive $N = 5$ by-parts table (`511` nonempty subsets of `{3×1_R, 3×10_R, 3×5bar_R, 1×5bar_L, 1×45_L, 1×15bar_L}`)

| Even $D$ | Required $\operatorname{ch}_r = 0$ | Nonempty survivors (of `511`) | With chiral charged matter | With $\mathbf{45}_L$ or $\overline{\mathbf{15}}_L$ | All-or-nothing survivors (of `63`) | Exact characterization of survivors |
|---:|---|---:|---:|---:|---:|---|
| `2` | `r = 0, 2` | `1` | `0` | `0` | `0` | Only vector-like $\overline{\mathbf{5}}_L \oplus \overline{\mathbf{5}}_R$ |
| **`4`** | **`r = 3`** | **`27`** | **`20`** | **`0`** | **`3`** | $n_{\bar 5 R} = n_{10} + m_{\bar 5 L}$, $n_1 \in \{0..3\}$ (all-or-nothing: `3×1_R`, `3×(10_R+5bar_R)`, `3×(1_R+10_R+5bar_R)`) |
| `6` | `r = 0, 2, 4` | `1` | `0` | `0` | `0` | Only vector-like $\overline{\mathbf{5}}_L \oplus \overline{\mathbf{5}}_R$ |
| `8` | `r = 3, 5` | `7` | `0` | `0` | `1` | Only $n_1 \times \mathbf{1}_R$ and/or vector-like $\overline{\mathbf{5}}_L \oplus \overline{\mathbf{5}}_R$ |
| `10` | `r = 0, 2, 4, 6` | `1` | `0` | `0` | `0` | Only vector-like $\overline{\mathbf{5}}_L \oplus \overline{\mathbf{5}}_R$ |
| `12` | `r = 3, 5, 7` | `7` | `0` | `0` | `1` | Only $n_1 \times \mathbf{1}_R$ and/or vector-like $\overline{\mathbf{5}}_L \oplus \overline{\mathbf{5}}_R$ |

---

## 4. Pre-Registered Expectations Scorecard (`87d6dc4c6`)

| Expectation | Pre-registered prediction | Verified result | Verdict |
|---|---|---|---|
| **E1 (Q1)** | $[D,d]=0 \iff \mathcal{L}_K + D_V$ ($dV^a=0$); measure $\iff d(\tau(K)) - (-1)^{|D|}\operatorname{div}_\theta(V) = 0$; ideal $\mathcal{I} = \operatorname{im}(\operatorname{ad}_d) = \{\mathcal{L}_K + D_{dW}\}$, quotients $W(0|N)$ & simple $S(0|N)$ ($N \ge 3$) | Verified on finite superalgebra (`[D,d]=0` err `2.94e-14`, IBP sdiv `1.99e-15`, `exits_L=True`) and explicit $W, S$ matrices ($N = 1 \dots 5$, simple iff $N \ge 3$) | **PASS** |
| **E2 (Q2)** | $D_V$ stands only at degree `0` (`1` mode, $S(0|N)$); $\mathcal{L}_K$ has `3` net odd-degree modes carrying $\Lambda^\bullet(\mathbb{C}^N)$ (pure $p=1$, $d(\tau)=0$ on flat `(LP)^3` & $\mathbb{H}^2\times\mathbb{R}$; universal $I_{TX}$; $S^3$ conformal modes break $d(\tau)=0$) | Confirmed symbolically on flat `(LP)^3`, $\mathbb{H}^2\times\mathbb{R}$, universal $I_{TX}$, and curved $S^3$ (`div(grad x_a) = -3 x_a`) | **PASS** |
| **E3 (Q3)** | Complete parity & $\mathrm{SU}(N)$ sorting (`S(0|N)` Left vs `3×Λ(N)` Right; $N=5$: `24+40bar` even & `5bar+45+15bar` odd vs `3×(5+10bar+1)` even & `3×(1+10+5bar)` odd) | Confirmed with exact dimensions, indices, and measure killing the 4th generation `5_L + 10bar_L` | **PASS** |
| **E4 (Q4)** | Whole sorts: only Ideal stands (`N=5 -> D=4` unique; Quotient & Both fail for all $N \ge 3$ and Witten-fail at $N=2$); $N=5$ by parts: only $D=4$ has chiral charged matter (`45_L, 15bar_L` excluded; $n_{\bar 5 R} = n_{10} + m_{\bar 5 L}$) | Exact Method A vs B (`0` mismatches, $N=1\dots 8$, $D=2\dots 16$) and exhaustive `512`-subset census across $D = 2, 4, 6, 8, 10, 12$ | **PASS** |
| **E5 (Scope)** | Blind, `0 of 19`, zero data touched | Strictly data-free, blind maintained | **PASS** |
