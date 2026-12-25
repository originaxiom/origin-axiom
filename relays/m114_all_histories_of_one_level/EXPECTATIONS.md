# Pre-Registered Expectations — Card M114: All the Histories of One Level, Together (Blind, P-904, P-920, 0 of 19)

- **Seat / branch:** `fam3-v1-high-02`, `agy/self-consistent-loop-2026-11-11`
- **Card:** `M114` (blind, `P-904, P-920`, data-free, `0 of 19`; main's two sealed answers `35b48ec5...` and `a4a8b8ba...` NOT inspected)
- **Pre-registration rule:** Committed and pushed **before** writing or running any code for `M114`.

## Expectations (Testable Predictions + Explicit Pass / Fail Criteria)

- **E1 (Question 1 — Maximum number of traces for one level $N = \operatorname{odd}(t^2 + 4)$, and which levels achieve the maximum):**
  - Because $t^2 \pmod 8 \in \{0, 1, 4\}$, the 2-adic valuation $a = v_2(t^2 + 4)$ can ONLY take the three values $a \in \{0, 2, 3\}$ (`a = 0` for $t$ odd, `a = 2` for $t \equiv 0 \pmod 4$, `a = 3` for $t \equiv 2 \pmod 4$). Each $a$ fixes $t = \sqrt{2^a N - 4}$ uniquely ($t \ge 0$).
  - Therefore **at most `3` non-negative traces $t$** can share one level $N$!
  - Achieving all `3` requires $N - 4 = x^2$ ($x$ odd), $N - 1 = (2v)^2$, and $2N - 1 = u^2$ simultaneously. Subtracting the first two gives $(2v - x)(2v + x) = 3 \implies 2v = 2, x = 1 \implies N = 5$, which also satisfies $2(5) - 1 = 9 = 3^2$.
  - **Prediction:** **At most `3` traces; $N = 5$ is the STRICTLY UNIQUE level achieving `3` traces (`t = 1, 4, 6`)!** (While infinitely many levels achieve `2` traces via the Pell equations $u^2 - 2x^2 = 7$ and $u^2 - 8v^2 = 1$, e.g. $N = 1, 13, 53, 145, \dots$.)
  - **Pass / Fail for E1:** PASS if exact Diophantine proof + brute-force verification up to $t \le 10000$ confirms max `3` traces and unique maximizer $N = 5$. FAIL otherwise.

- **E2 (Question 2 — Complete list of closed odd histories of level `5`, cube turns, closed spaces at $T^2 = 1$, links up to $h$, sphere splittings, and where the two special points go):**
  - **All `5` cyclic positive reduced odd histories ($\mathrm{GL}(2, \mathbb{Z})$ conjugacy classes with $\det = -1, t \in \{1, 4, 6\}$):**
    1. **`LP`** ($t = 1$): $S_4$ order **`3`** (corner turn); $H^2 = L R$, 3-braid $\sigma_1 \sigma_2^{-1}$ = **unknot** (with closing axis = figure-eight knot $4_1$); orientable double cover $\widetilde{X}_1(LP) = S^3$ (prime/irreducible; $X_1 = \Sigma\mathbb{R}P^2$).
    2. **`L^4 P`** ($t = 4$): $S_4$ order **`2`** (half-turn); $H^2 = L^4 R^4$, 3-braid $\sigma_1^4 \sigma_2^{-4}$ = **connected sum $T(2, 4) \# T(2, -4)$** (`3` components in $\widetilde{X}_1$, `2` circles in $X_1$); **COMES APART ALONG A 2-SPHERE** into $\widetilde{X}_1(L^4 P) = L(4, 1) \# \overline{L(4, 1)}$ ($\pi_1 = \mathbb{Z}_4 * \mathbb{Z}_4$).
    3. **`(LP)^3`** ($t = 4$): $S_4$ order **`1`** (cube unturned); $H^2 = (L R)^3$, 3-braid $(\sigma_1 \sigma_2^{-1})^3$ = **Borromean rings $6^3_2$** (`3` components); $\widetilde{X}_1((LP)^3)$ = 2-fold branched cover of Borromean rings = **Hantzsche–Wendt flat 3-manifold** ($H_1 = \mathbb{Z}_4^2$, prime/irreducible!).
    4. **`L^6 P`** ($t = 6$): $S_4$ order **`2`** (half-turn); $H^2 = L^6 R^6$, 3-braid $\sigma_1^6 \sigma_2^{-6}$ = **connected sum $T(2, 6) \# T(2, -6)$** (`3` components in $\widetilde{X}_1$, `2` circles in $X_1$); **COMES APART ALONG A 2-SPHERE** into $\widetilde{X}_1(L^6 P) = L(6, 1) \# \overline{L(6, 1)}$ ($\pi_1 = \mathbb{Z}_6 * \mathbb{Z}_6$).
    5. **`L^2 P L P L P`** ($= L^2 R L P$, $t = 6$): $S_4$ order **`2`** (half-turn); $H^2 = L^2 R L R^2 L R$, 3-braid $\sigma_1^2 \sigma_2^{-1} \sigma_1 \sigma_2^{-2} \sigma_1 \sigma_2^{-1}$ = **prime alternating 8-crossing 3-component link** ($\det = 36$; exact link ID to be computed in code!); $\widetilde{X}_1$ is prime/irreducible (hyperbolic, $H_1 = \mathbb{Z}_6^2$).
  - **Where the two special points go when `L^4 P` and `L^6 P` come apart along $S^2$:**
    Because $T$ swaps the two mirror-image lens spaces $L(t, 1) \leftrightarrow \overline{L(t, 1)}$ ($T(A) = B, T(B) = A$), $T$ has **zero fixed points inside either lens-space summand** — **BOTH special points $p_0, p_1$ lie directly ON the separating 2-sphere $S^2$** (as the two poles of $T$'s $180^\circ$ rotation on $S^2$; in $X_1$, $L(t, 1) \setminus B^3$ has its boundary $S^2$ folded in half around those two special points!).
  - **Pass / Fail for E2:** PASS if exact $\mathrm{GL}(2, \mathbb{Z})$ class-number enumeration, $\pi_1(\widetilde{X}_1)$ computation, 3-braid Alexander/Jones/linking-number computation, and $T$-action verification confirm all `5` histories, exact splittings for `L^4 P` & `L^6 P`, and special-point placement on $S^2$. FAIL otherwise.

- **E3 (Question 3 — Net hand of forms `B2071` on each of the `5`, and whether it is the same hand on all):**
  - Exact Mayer–Vietoris cohomology on all `5` closed spaces gives Betti `(1, 0, 0, 0)` $\implies$ **`1` Left-handed wave (constant 0-form $1 \in H^0$), `0` Right-handed waves, net hand `+1`** on **ALL FIVE**!
  - **YES — the exact same hand (`+1`, Left) on all five!** (Non-orientable spaces have no orientation choice to flip; even degree `0` is canonically Left on all five, including the two reducible spaces `L^4 P` and `L^6 P`.)
  - **Pass / Fail for E3:** PASS if explicit cochain computation confirms `(1, 0, 0, 0)` on all `5` histories. FAIL otherwise.

- **E4 (Question 4 — Ways to tell level-5 histories apart / call them the same, including unwelcome counts):**
  - We expect to exhibit a comprehensive spectrum of equivalence/filter counts across level `5` — **`1, 2, 3, 4, 5, 10, ∞`** — including: `5` (all $\mathrm{GL}(2, \mathbb{Z})$ classes / homeomorphism types of $X_1$ or $M_H$), `4` (primitive only, OR admitting a fibre sign), `3` (by trace $t$, OR irreducible closed spaces keeping `(LP)^3`, OR $S_4$ cube-turn order), `2` (BOTH primitive AND irreducible, OR irreducible with fibre sign), `1` (cube-unturned only), `10` (signed traces $\pm t$), `∞` (unreduced words in $\{L, P\}$) — plus check $\mathrm{SL}(2, \mathbb{Z})$ conjugacy and amphicheirality in code!
  - **Pass / Fail for E4:** PASS if every equivalence relation and its exact level-5 count is verified explicitly in code.

- **E5 (Question 5 — Hard critique & strict count of *"the copies of matter are the histories of one level"*):**
  - Strictly counted, replacing Row 9 (`1` yes/no + `{3}`) requires adding **multiple** new premises (`+2` to `+4` yes/no choices: all histories of one level stand together, select level `5` rather than all levels $N = 1, 5, 13, \dots$, an asymmetric filter that drops reducible spaces at $n = 1$ while keeping the non-primitive 3-fold cover `(LP)^3` — else you get `5`, `4`, or `2`! — plus a single shared diagonal 4D gauge group and canonical $\mathbb{Z}/5\mathbb{Z}$ identification across disconnected, non-homeomorphic 3-spaces!).
  - **Hardest objections:** (1) Unfiltered count is `5`, not `3`, and filtering both reducibles and covers gives `2`; (2) disconnected spaces naturally give parallel decoupled universes $G^3$ (and zero inter-generation Yukawa overlap / different KK couplings $\propto \operatorname{Vol}^{-1}$) rather than 3 generations feeling one force; (3) the splitting filter only works at $n = 1$; (4) `B2075` does not uniquely select $N = 5$ in $D = 4$ (every $N \neq 3$ is anomaly-free in $D = 4$); (5) incompatible with Row 8 (`LP` has no fibre sign).

- **E6 (Strict scope — `0 of 19`):** Blind, strictly data-free, no empirical numbers touched.
