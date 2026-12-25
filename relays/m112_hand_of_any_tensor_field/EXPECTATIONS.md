# Pre-Registered Expectations — Card M112: The Hand of a Field of Any Kind (Blind, P-904, P-906, 0 of 19)

- **Seat / branch:** `fam3-v1-high-02`, `agy/self-consistent-loop-2026-11-11`
- **Card:** `M112` (blind, `P-904, P-906`, data-free, `0 of 19`; main's sealed answer `d5c61bf4...` and `A164` NOT inspected)
- **Pre-registration rule:** Committed and pushed **before** writing or running any code for `M112`.

## Expectations (Testable Predictions + Explicit Pass / Fail Criteria)

- **E1 (Question 1 — General rule for the net hand of ANY first-order elliptic $\mathrm{O}(3)$-tensorial field on $X_1$, no axis):**
  - Every tensorial field with a left half $E_L = \bigoplus_{\ell \ge 0} (m_\ell^+ V_\ell^+ \oplus m_\ell^- V_\ell^-)$ and right half $E_R$ admitting a first-order $\mathrm{O}(3)$-equivariant elliptic operator $D : \Gamma(E_L) \to \Gamma(E_R)$ (symbol $\sigma : V_1^- \otimes E_L \to E_R$ bijective for all $\xi \neq 0$) MUST satisfy:
    1. $E_R \cong E_L \otimes \det_{\mathrm{O}(3)}$ (because $\sigma(\xi)$ is $\mathrm{O}(2)$-equivariant along $\xi = e_3$ and anticommutes with $-\mathrm{Id}_3$),
    2. $\sum_{\ell \ge 0} (-1)^\ell m_\ell^\pm = 0$ and all alternating prefix sums $c_\ell^\pm := \sum_{r=0}^\ell (-1)^{\ell - r} m_r^\pm \ge 0$ (Hall's marriage condition on the Clebsch–Gordan bipartite graph $\ell \leftrightarrow \ell \pm 1$), so $E_L^\pm$ decomposes uniquely into non-negative integer sums of elementary adjacent-spin blocks $B_\ell^\pm := (V_\ell^\pm \oplus V_{\ell+1}^\pm \to V_\ell^\mp \oplus V_{\ell+1}^\mp)$ ($\ell = 0, 1, 2, \dots$; $\dim E_L = 4(\ell+1)$, total $8(\ell+1)$).
  - **Exact net hand on $X_1$ (no axis, $n = 1$):**
    $$\operatorname{ind}_1(D) = \frac{\dim E_L^+ - \dim E_L^-}{4} = \sum_{\ell \ge 0} (\ell + 1)(c_\ell^+ - c_\ell^-) \in \mathbb{Z}$$
    (always an integer because $\sum (-1)^\ell m_\ell^\pm = 0 \implies \dim E_L^\pm \equiv 0 \pmod 4$).
  - **Pass / Fail for E1:** PASS if direct construction of explicit elliptic symbols $\sigma(\xi)$ on $B_\ell^+$ confirms $\det \sigma(e_3) \neq 0$ for $\ell = 0 \dots 8$, explicit non-existence check confirms $V_0^+ \oplus V_3^+$ ($c_1^+ = -1 < 0$) has no elliptic first-order symbol, and flat 3-torus $T^3 / \{-\mathrm{Id}_3\}$ cross-checks confirm the local special-point normalization $\frac{1}{8}(\dim E_L^+ - \dim E_L^-)$ per special point. FAIL otherwise.

- **E2 (Question 2 — Least field with any hand, and all kinds with hand `1`, `2`, `3` at $n = 1$):**
  - **Least field with ANY nonzero hand:** $B_0^+ = (V_0^+ \oplus V_1^+ \to V_0^- \oplus V_1^-) = \Omega^\bullet$ (the **forms**, or its opposite-parity twin $B_0^-$): **`4` Left + `4` Right = `8` components total** (strictly unique minimum!).
  - **Purely positive fields ($c_\ell^- = 0$, $\dim E_L = 4 H$, total $8 H$) at $n = 1$ are in bijection with integer partitions $p(H)$ of $H$:**
    - **Hand `1`** (`1` kind, `4+4 = 8`): $B_0^+ = \Omega^\bullet$ (forms).
    - **Hand `2`** (`2` kinds, `8+8 = 16`): $B_1^+ = (V_1^+ \oplus V_2^+)$ (single block) and $2 B_0^+$ (two copies of forms).
    - **Hand `3`** (`3` kinds, `12+12 = 24`): $B_2^+ = (V_2^+ \oplus V_3^+)$ (single block), $B_0^+ \oplus B_1^+ = V_1^+ \otimes \Omega^\bullet$ (forms with a direction; opposite-parity $V_1^- \otimes \Omega^\bullet$ gives `-3`), and $3 B_0^+$ (three copies of forms).
    - (And allowing mixed parities $c^+, c^-$, any combination with $\sum (\ell+1)(c_\ell^+ - c_\ell^-) = \pm H$.)
  - **Pass / Fail for E2:** PASS if exhaustive search over all $\mathrm{O}(3)$ tensor fields up to $\dim E_L = 20$ confirms this exact list and minimum size `4 + 4 = 8`. FAIL otherwise.

- **E3 (Question 3 — General axis of order $n \ge 1$):**
  - Exact master formula for $B_\ell^+$ at axis order $n \ge 1$:
    $$I(\ell, n) = (-1)^\ell \sum_{\substack{j = -\ell \\ j \equiv \ell \pmod 2 \\ n \mid j}}^{\ell} (-1)^{j/n} = \begin{cases} \ell + 1 & (n = 1), \\ 0 & (n \ge 2\text{ even},\ \ell\text{ odd}), \\ (-1)^{\lfloor \ell / n \rfloor} & (n \ge 2\text{ even},\ \ell\text{ even}), \\ 2\lfloor \ell/(2n)\rfloor + 1 & (n \ge 3\text{ odd},\ \ell\text{ even}), \\ 2\lfloor (\ell+n)/(2n)\rfloor & (n \ge 3\text{ odd},\ \ell\text{ odd}). \end{cases}$$
  - **Sharp consequences:**
    - **Least field with any hand:** STILL $B_0^+ = \Omega^\bullet$ (`4 + 4 = 8`, hand `+1`) for **every $n \ge 1$**!
    - **Even $n \ge 2$:** Every single elementary block $B_\ell^+$ has $I(\ell, n) \in \{-1, 0, +1\}$ (and every $V_s \otimes \Omega^\bullet$ has hand $\pm 1$!) — **NO single elementary block (and NO single $V_s \otimes \Omega^\bullet$) can EVER have hand `2` or `3` at any even $n \ge 2$!**
    - **Odd $n \ge 3$:** Least single block with hand `2` is $B_n^+$ (`4(n+1)` per hand, e.g. $B_3^+$, `16 + 16 = 32` at $n = 3$); least single block with hand `3` is $B_{2n}^+$ (`4(2n+1)` per hand, e.g. $B_6^+$, `28 + 28 = 56` at $n = 3$); and $V_n^\pm \otimes \Omega^\bullet$ also gives $\pm 3$ (`28 + 28 = 56` at $n = 3$).
    - At **all $n \ge 2$**, "a direction" $V_1^- \otimes \Omega^\bullet = B_0^- \oplus B_1^-$ collapses from `-3` to **`-1`**!
  - **Pass / Fail for E3:** PASS if direct evaluation of the Atiyah–Bott sum $\frac{1}{4n}\sum_{k\text{ odd}} \operatorname{Tr}_{E_L}(g^k)/\sin^2(k\pi/(2n))$ for $\ell = 0 \dots 12$ and $n = 1 \dots 12$ (plus flat-torus cross-checks at $n = 1, 2, 3$) matches $I(\ell, n)$ identically to `< 1e-12`. FAIL otherwise.

- **E4 (Question 4 — Strict count for replacing `B2071`'s whole number `3`, `P-904`):**
  - At $n \ge 2$, the rule offers **nothing** without putting an integer back in (impossible for any single block at even $n$; requires tuning both $n$ and $\ell = 2n$ at odd $n \ge 3$).
  - At $n = 1$ (no axis): $B_2^+$ is a zero-saving trade (`3` traded for $\ell = 2$ plus "no axis"); **only $V_1^- \otimes \Omega^\bullet$ ("forms with a direction", $TX_1$)** replaces the whole number **`3`** by a geometric object already present (the 3-space's own tangent bundle!), **at the strict price of:** (i) `+1` yes/no in Row 2 (**no axis, $n = 1$**), (ii) `+1` yes/no in Row 3 (**matter carries a direction as well as forms**), and (iii) **losing exactness/uniqueness** on curved $X_1$ (`-3` is only a net index with potential vector-like pairs, and the operator on $V_1^- \otimes \Omega^\bullet$ is no longer unique like $d + d^*$). Strictly counted, replacing Row 9 (`1` yes/no + `{3}`) trades `{3}` for `+1` net yes/no choice while sacrificing purity.

- **E5 (Strict scope — `0 of 19`):** Blind, strictly data-free, no empirical numbers touched.
