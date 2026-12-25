# Pre-Registered Expectations — Card M109: Is the Number Four Put In? (Blind, P-917, 0 of 19)

- **Seat / branch:** `fam3-v1-high-02`, `agy/self-consistent-loop-2026-11-11`
- **Card:** `M109` (blind, `P-917`, data-free, `0 of 19`; main's sealed answer `83ab4c4a...` NOT inspected)
- **Pre-registration rule:** Committed and pushed **before** writing or running any code for `M109`.

## Expectations (Testable Predictions + Explicit Pass / Fail Criteria)

- **E1 (Question 1 — Anomaly-free $(N, D)$ for $\Lambda^{\text{even}}(\mathbb{C}^N)$ of one hand in even $D \ge 2$ with gauged $\mathrm{SU}(N)$):**
  - From the exact Chern character identity on $\mathfrak{su}(N)$ ($\sum_{i=1}^N x_i = 0$),
    $$\operatorname{ch}_{\Lambda^{\text{even}}(\mathbb{C}^N)}(X) = 2^{N-1}\prod_{i=1}^N \cosh\frac{x_i}{2} + (-1)^N 2^{N-1}\prod_{i=1}^N \sinh\frac{x_i}{2},$$
    the degree-$(D+2)$ anomaly polynomial $I_{D+2}(F, R) = [\widehat{A}(R)\,\operatorname{ch}_{\Lambda^{\text{even}}}(F)]_{D+2}$ satisfies:
    1. **For $N = 5$ (the five):** **$D = 4$ is the STRICTLY UNIQUE anomaly-free even dimension $D \ge 2$!**
       - $D \equiv 2 \pmod 4$ ($D = 2, 6, 10, \dots$): fails BOTH pure gauge ($\operatorname{tr}(F^2)$, $\operatorname{tr}(F^4)$, ...) AND pure gravitational anomalies ($16\,[\widehat{A}(R)]_{D+2} \neq 0$).
       - $D = 4$: $I_6(F, R) \equiv 0$ identically (and $\pi_4(\mathrm{SU}(5)) = 0$, no global anomaly).
       - $D = 8$: $I_{10}(F, R) = -\frac{1}{2} c_5(F) = -\frac{1}{2} x_1 x_2 x_3 x_4 x_5 \neq 0$ (pure $\mathrm{SU}(5)^5$ anomaly).
       - $D = 12, 16, \dots$ ($D \equiv 0 \pmod 4$, $D \ge 12$): fails BOTH pure gauge and mixed gauge-gravitational anomalies ($I_{D+2} = -\frac{1}{2} c_5(F) \cdot [\widehat{A}(R)\prod \frac{\sinh(x_i/2)}{x_i/2}]_{D-8} \neq 0$).
    2. **For all $N \ge 1$ and all even $D \ge 2$ (perturbative $I_{D+2}(F, R) \equiv 0$):**
       - **$D \equiv 2 \pmod 4$ ($D = 2, 6, 10, \dots$):** **NO $N \ge 1$ is anomaly-free** (pure gravitational anomaly $2^{N-1}[\widehat{A}(R)]_{D+2} \neq 0$ for every $N \ge 1$; pure gauge anomaly also nonzero for every $N \ge 3$, vanishing only for trivial gauge reps $N = 1, 2$).
       - **$D \equiv 0 \pmod 4$ ($D = 4, 8, 12, \dots$) and EVEN $N \ge 2$:** **ALL $D \equiv 0 \pmod 4$** have $I_{D+2}(F, R) \equiv 0$ identically (because $\Lambda^{\text{even}}(\mathbb{C}^N)$ is self-conjugate for even $N$). (We will also note global $\pi_D(\mathrm{SU}(N))$ considerations, e.g. $N=4$ in $D=8$.)
       - **$D \equiv 0 \pmod 4$ and $N = 1$:** **ALL $D \equiv 0 \pmod 4$** have $I_{D+2}(0, R) \equiv 0$ (trivial gauge group).
       - **$D \equiv 0 \pmod 4$ and ODD $N \ge 3$:** $I_{D+2}(F, R) \equiv 0$ **if and only if $D \le 2N - 6$** (equivalently $D + 2 < 2N$, i.e. $D \in \{4, 8, \dots, 2N - 6\}$, giving $(N - 3)/2$ allowed dimensions):
         - $N = 3$: **none** (0 dimensions; even $D = 4$ has $I_6 = -\frac{1}{2} c_3(F) \neq 0$).
         - $N = 5$: **$D = 4$ only** (`1` dimension).
         - $N = 7$: **$D \in \{4, 8\}$** (`2` dimensions).
         - $N = 9$: **$D \in \{4, 8, 12\}$** (`3` dimensions).
  - **Pass / Fail for E1:** PASS if exact symbolic computation of $I_{D+2}(F, R)$ across $N = 1 \dots 10$ and $D = 2, 4, 6, 8, 10, 12, 14, 16$ matches this classification with zero exceptions. FAIL otherwise.

- **E2 (Question 2 — Restriction to the half-turn unbroken group $G_{S_h} = S(\mathrm{U}(3) \times \mathrm{U}(2)) \cong (\mathrm{SU}(3) \times \mathrm{SU}(2) \times \mathrm{U}(1)_Y)/\mathbb{Z}_6$):**
  - **NO — the answer for $N = 5$ does NOT change at all; $D = 4$ remains the strictly unique anomaly-free even dimension!**
  - Proof: $G_{S_h}$ contains the entire rank-4 Cartan torus $T_{\mathrm{SU}(5)}$, so an $\mathrm{Ad}$-invariant polynomial vanishes on $\operatorname{Lie}(G_{S_h})$ if and only if it vanishes on $\mathfrak{t}$, hence iff it vanishes on $\mathfrak{su}(5)$. (Even if $\mathrm{U}(1)_Y$ is dropped, in $D = 8$ the mixed $\mathrm{SU}(3)^3 \mathrm{SU}(2)^2$ term $+\frac{1}{2} c_1 c_2 c_3 w^2$ still fails!)
  - **Pass / Fail for E2:** PASS if explicit symbolic evaluation of $I_{D+2}(F, R)$ on $\mathrm{SU}(3) \times \mathrm{SU}(2) \times \mathrm{U}(1)_Y$ confirms $D = 4$ is uniquely anomaly-free for $D = 2 \dots 16$ and exhibits the explicit nonzero anomaly terms at every $D \neq 4$. FAIL otherwise.

- **E3 (Question 3 — Could a further field save a dimension that falls?):**
  - **Green–Schwarz antisymmetric tensor ($p$-form) field $B_p$ (requires $I_{D+2}(F, R)$ to factorize without irreducible top-degree terms):**
    - **For full $\mathrm{SU}(5)$:**
      - **$D = 2, 6, 10, \dots$ ($D \equiv 2 \pmod 4$):** **NO** (irreducible $\operatorname{tr}(R^{D/2+1})$ AND irreducible $\operatorname{tr}(F_{\mathrm{SU}(5)}^{D/2+1})$).
      - **$D = 8$:** **NO for full $\mathrm{SU}(5)$** ($I_{10} = -\frac{1}{2} c_5(F)$ contains the irreducible single-trace $-\frac{1}{10} \operatorname{tr}(F_{\mathrm{SU}(5)}^5)$!).
      - **$D = 12, 16, 20, \dots$ ($D \equiv 0 \pmod 4$, $D \ge 12$):** **YES!!** Because $I_{D+2}(F, R) = -\frac{1}{2} c_5(F) \wedge Y_{D-8}(F, R)$ factorizes into a **SINGLE product** ($10 + (D - 8) = D + 2$) for every $D = 4m \ge 12$ (e.g. in $D = 12$, $I_{14} = \frac{1}{48} c_5(F) \wedge (2 c_2(F) + p_1(R))$!), a **single** Green–Schwarz $(D-10)$-form $B_{D-10}$ (or dual 8-form $B_8$ with $dH_9 = c_5(F)$) cancels the entire perturbative anomaly!
    - **For $G_{S_h} = \mathrm{SU}(3) \times \mathrm{SU}(2) \times \mathrm{U}(1)_Y$ (`B2074`):**
      - **YES — EVEN $D = 8$ IS SAVED** by a **single** Green–Schwarz 2-form $B_2$ (or dual 4-form $B_4$), because $I_{10}|_{G_{S_h}} = -\frac{1}{2} c_3(F_{\mathrm{U}(3)}) \wedge c_2(F_{\mathrm{U}(2)})$ factorizes cleanly into degree `6` $\times$ degree `4`! (We will also check $D = 6$ for $G_{S_h}$ explicitly in SymPy to see its exact factorization rank and pure-gravitational $p_2$ obstruction!)
  - **Other further fields (brief completeness check):** Neutral chiral fields cannot cancel any gauge anomaly; adding opposite-hand charged matter (or $\Lambda^{\text{odd}}$) cancels anomalies only by making matter vector-like (destroying chirality / Row 5). We will also test if any small non-conjugate chiral $\mathrm{SU}(5)$ irrep cancels $I_{10} = -\frac{1}{2} c_5(F)$ in $D = 8$.
  - **Pass / Fail for E3:** PASS if exact symbolic factorization confirms irreducible $\operatorname{tr}(F^5)$ in $D = 8$ for $\mathrm{SU}(5)$, exact single-product factorization $c_3(\mathrm{U}(3)) \wedge c_2(\mathrm{U}(2))$ in $D = 8$ for $G_{S_h}$, exact single-product factorization $c_5(F) \wedge Y_{D-8}$ in $D = 12, 16$ for full $\mathrm{SU}(5)$, and non-factorizable $\operatorname{tr}(R^{D/2+1})$ in all $D \equiv 2 \pmod 4$. FAIL otherwise.

- **E4 (Question 4 — Strict count against `B2071`'s list of `14` yes/no choices + two whole numbers `{4, 3}`):**
  - **Takes OFF:** the **whole number `4`** in Row 4 (leaving only one whole number, `3`, on the list).
  - **Puts ON:** **`+1` yes/no choice** — **"no further (Green–Schwarz / anomaly-cancelling) field"** (needed to rule out $D = 12, 16, 20, \dots$ for full $\mathrm{SU}(5)$, and also $D = 8$ for $G_{S_h}$!), while Row 4's existing `1` yes/no choice (that further dimensions with a hand exist, forcing $D > 0$ even) stays. Strictly counted: `14` yes/no + `{4, 3}` becomes **`15` yes/no + `{3}`** (or `14` yes/no + `{3}` only if "no fields beyond the forms and the gauge field" is treated as already stated in `B2071`'s premise *"nothing else"*).
  - **Pass / Fail for E4:** PASS if Q1–Q3 confirm this exact trade with zero hidden premises.

- **E5 (Strict scope — `0 of 19`):** Blind, strictly data-free, no empirical numbers touched.
