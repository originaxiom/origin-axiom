# Pre-Registered Expectations — Card M94: Second Computation of B2059 ("No" for All Simple Groups to Rank 8), All-Ranks Proof, and Disconnected Components (P-897, 0 of 19)

- **Seat / branch:** `fam3-v1-high-02`, `agy/self-consistent-loop-2026-11-11`
- **Card:** `M94` (`P-897, B2059`, data-free, `0 of 19`)
- **Strict isolation rule upheld:** Only section `"The statement"` of `B2059/FINDINGS.md` was read; no other section of `B2059` and no script in `B2059` was read.
- **Pre-registration rule:** Committed and pushed **before** writing or running any code for `M94`.

## Expectations (Testable Predictions + Explicit Pass / Fail Criteria)

- **E1 (All-Ranks Proof Replacing Any Finite List — Identity Component $T = \exp(2\pi i t) \in G^0$):**
  For **every** compact connected Lie group $G$ of **any** rank (including all `29` simple groups to rank `8`: $A_1..A_8$, $B_2..B_8$, $C_3..C_8$, $D_4..D_8$, $G_2, F_4, E_6, E_7, E_8$):
  - Shifting $t$ by the affine Weyl group $W \ltimes Q^\vee$ leaves $S(t) = \{\alpha \in \Phi : 0 < \alpha(t) < 1/2 \pmod 1\}$ unchanged and brings $t$ into the closed fundamental alcove $\mathcal{A}$, where $x_\alpha := \alpha(t) \in [0, 1]$ for every positive root $\alpha \in \Phi^+$.
  - Every $\beta \in S(t)$ is either $+\alpha$ with $x_\alpha \in (0, 1/2)$ or $-\alpha$ with $x_\alpha \in (1/2, 1)$ (so $\beta(t) \in (-1, -1/2)$).
  - Evaluating $A_3(t)(t, t, t) - \frac{1}{4} A_1(t)(t) = \sum_{\beta \in S(t)} \beta(t)\big(\beta(t)^2 - \frac{1}{4}\big)$: **every single term in the sum is strictly negative** (for $\beta(t) \in (0, 1/2)$, $(+)(-)<0$; for $\beta(t) \in (-1, -1/2)$, $(-)(+)<0$)!
  - Therefore, whenever $S(t) \neq \emptyset$ (any net matter stands), $A_3(t)(t, t, t) - \frac{1}{4} A_1(t)(t) < 0$ strictly, so **$A_1(t)$ and $A_3(t)$ can NEVER both vanish** — in **any** compact connected Lie group of **any** rank!
  - **Pass / Fail for E1:** PASS if independent numerical verification across all `29` simple groups to rank `8` (and direct sanity verification that the same anomaly check passes $\mathbf{16}$ of $\mathrm{Spin}(10)$ and $\mathbf{10} + \mathbf{\bar 5}$ of $\mathrm{SU}(5)$ while refusing $\mathbf{10} + \mathbf{5}$ and $\mathbf{10}$ alone) confirms $A_3(t)(t, t, t) - \frac{1}{4} A_1(t)(t) < 0$ on every non-empty $S(t)$ (zero solutions across all `29` groups). FAIL if any counterexample exists.

- **E2 (Outside the Identity Component — $T = \tau \exp(2\pi i t)$ with $\tau \in \operatorname{Out}(G)$):**
  The only simple groups with non-trivial $\operatorname{Out}(G)$ are $A_n$ ($n \ge 2$, order `2`), $D_n$ ($n \ge 4$, order `2`), $E_6$ (order `2`), and $D_4$ (order `3` triality).
  - **Order-`2` outer automorphisms ($A_n, D_n, E_6$):** Every order-`2` orbit $\{\alpha, \tau(\alpha)\}$ has $T$-eigenvalues $\pm e^{2\pi i \bar\alpha(t)}$, which cancel identically (`+1 + (-1) = 0`), leaving **only $\tau$-fixed roots**:
    - For $A_n$ ($n \ge 2$): the $\tau$-fixed roots are mutually orthogonal ($\pm 2 e_i$ on $\mathfrak{t}^\tau$), so $A_1(t) = 0 \implies$ no net matter (`NO` solution).
    - For $D_n$ ($n \ge 4$): the $\tau$-fixed roots form $D_{n-1}$ with pinning signs $+1$, so the exact same 3-line proof $A_3(t)(t,t,t) - \frac{1}{4} A_1(t)(t) < 0$ applies (`NO` solution).
    - For $E_6$: the $\tau$-fixed roots form $D_4$ (long roots of $F_4$) with pinning signs $+1$ (we will verify exact Chevalley signs in code!), so the exact same 3-line proof applies (`NO` solution).
  - **Order-`3` triality on $D_4 = \mathrm{Spin}(8)$:** Each order-`3` orbit projects to a short root $\bar\alpha$ of $G_2$ with `3` eigenvalues $e^{2\pi i(\bar\alpha(t) + k/3)}$ ($k = 0, 1, 2$), whose net sign is $\varepsilon(3\bar\alpha(t))$ — NOT canceling, and NOT subject to the simple identity-component sign proof! We will compute the **exact** 2D alcove scan on $\mathfrak{t}^\tau \cong \mathbb{R}^2$ ($G_2$) for $D_4$ triality to determine whether a genuine anomaly-free solution with net matter exists there, or whether $D_4$ triality also fails.
  - **Pass / Fail for E2:** PASS if exact computation over all order-`2` outer components ($A_2..A_8, D_4..D_8, E_6$) confirms `0` solutions and settles $D_4$ order-`3` triality exhaustively. FAIL if any order-`2` component yields an unexpected solution without explaining the pinning sign.

- **E3 (Strict scope — `0 of 19`):**
  Data-free, pure Lie theory; no other section or script of `B2059` read.
