# Card M112 (Blind, P-904, P-906, 0 of 19): The Hand of a Field of Any Kind

- **Seat / branch:** `fam3-v1-high-02` (`agy-exp`), `agy/self-consistent-loop-2026-11-11`
- **Pre-registered expectations commit:** `7f0427951a78f5b767c98ddb24cb786085224f4d` ([EXPECTATIONS.md](EXPECTATIONS.md), committed & pushed before any code was written or run; untouched since)
- **Blind & scope discipline:** `0 of 19` (strictly data-free). Main's sealed answer (`d5c61bf4...`) and `A164` were NOT read.
- **Verification script & outputs:**
  - [m112_hand_of_any_tensor_field.py](m112_hand_of_any_tensor_field.py)
  - [m112_hand_of_any_tensor_field_run.json](m112_hand_of_any_tensor_field_run.json)
  - [m112_block_hand_vs_l_and_n.plate-data.json](m112_block_hand_vs_l_and_n.plate-data.json) (`seat_data_problems == []`)
  - [m112_min_size_for_hand_1_2_3.plate-data.json](m112_min_size_for_hand_1_2_3.plate-data.json) (`seat_data_problems == []`)

---

## Executive Answers

1. **Question 1 — Exact rule for the net hand of ANY first-order elliptic $\mathrm{O}(3)$-tensorial field on $X_1$ (no axis):**
   - Let $E_L = \bigoplus_{\ell \ge 0} (m_\ell^+ V_\ell^+ \oplus m_\ell^- V_\ell^-)$ and $E_R$ be finite-dimensional $\mathrm{O}(3)$ tensor bundles (where $V_\ell^\pm$ has spin $\ell$, dimension $2\ell + 1$, and spatial inversion $-\mathrm{Id}_3 = \pm 1$).
   - **Necessary and sufficient ellipticity theorem:** A first-order $\mathrm{O}(3)$-equivariant elliptic operator $D : \Gamma(E_L) \to \Gamma(E_R)$ exists **if and only if**:
     1. $E_R \cong E_L \otimes \det_{\mathrm{O}(3)}$ (so $E_L^+ \leftrightarrow E_R^-$ and $E_L^- \leftrightarrow E_R^+$ under $-\mathrm{Id}_3$), AND
     2. Both parity halves satisfy $\sum_{\ell \ge 0} (-1)^\ell m_\ell^\pm = 0$ and all alternating prefix sums $c_\ell^\pm := \sum_{r=0}^\ell (-1)^{\ell-r} m_r^\pm \ge 0$ (Hall's marriage condition on the Clebsch–Gordan graph $\ell \leftrightarrow \ell \pm 1$), meaning $E_L^\pm$ decomposes uniquely into non-negative integer sums of the elementary adjacent-spin blocks
        $$B_\ell^\pm := \bigl(V_\ell^\pm \oplus V_{\ell+1}^\pm \longrightarrow V_\ell^\mp \oplus V_{\ell+1}^\mp\bigr) \qquad (\ell = 0, 1, 2, \dots,\ \dim E_L = 4(\ell+1),\ \text{total } 8(\ell+1)).$$
        *(Each $B_\ell^+$ is realized by the Dirac-type elliptic symbol $\sigma(\xi) = \sum \xi_a (\sigma_a \otimes I_{2\ell+2})$ on $S_3 \otimes V_{\ell + 1/2}$.)*
   - **The exact rule at $n = 1$ (no axis):** Since $\sum (-1)^\ell m_\ell^\pm = 0 \implies \dim E_L^\pm \equiv 0 \pmod 4$,
     $$\operatorname{ind}_1(D) = \frac{\dim E_L^+ - \dim E_L^-}{4} = \sum_{\ell \ge 0} (\ell + 1)\,(c_\ell^+ - c_\ell^-) \in \mathbb{Z}.$$

2. **Question 2 — Least field with any hand, and all kinds with hand `1`, `2`, `3` at $n = 1$:**
   - **Least field with ANY nonzero hand:** **$B_0^+ = (V_0^+ \oplus V_1^+ \to V_0^- \oplus V_1^-) = \Omega^\bullet$ (the forms**, or parity-flipped $B_0^-$): **`4` Left + `4` Right = `8` components total** (strictly unique minimum!).
   - **Purely positive fields ($c_\ell^- = 0$) with hand $H$ at $n = 1$ all have size `4H + 4H = 8H` and are in exact bijection with the integer partitions $p(H)$ of $H$:**
     - **Hand `1`** (`1` kind, `4 + 4 = 8`): $B_0^+ = \Omega^\bullet$ (forms).
     - **Hand `2`** (`2` kinds, `8 + 8 = 16`): $B_1^+ = (V_1^+ \oplus V_2^+)$ (one irreducible block) and $2\,B_0^+$ (two copies of forms).
     - **Hand `3`** (`3` kinds, `12 + 12 = 24`):
       1. $B_2^+ = (V_2^+ \oplus V_3^+)$ (one irreducible block, spin `2 + 3`);
       2. $B_0^+ \oplus B_1^+ = V_1^+ \otimes \Omega^\bullet$ (forms with a direction; opposite-parity $V_1^- \otimes \Omega^\bullet$ gives `-3`, `B2071` §4);
       3. $3\,B_0^+$ (three copies of forms, `B2071` Row 9).
     - *(Allowing mixed parities $c^+, c^-$, any combination with $\sum (\ell+1)(c_\ell^+ - c_\ell^-) = \pm H$ also achieves hand $\pm H$, at larger dimension.)*

3. **Question 3 — With an axis of order $n \ge 1$:**
   - **Exact master rule:** $\operatorname{ind}_n(D) = \sum_{\ell \ge 0} (c_\ell^+ - c_\ell^-)\, I(\ell, n)$, where
     $$I(\ell, n) = (-1)^\ell \sum_{\substack{j = -\ell \\ j \equiv \ell \pmod 2 \\ n \mid j}}^{\ell} (-1)^{j/n} = \begin{cases} \ell + 1 & (n = 1), \\[3pt] 0 & (n \ge 2\text{ even},\ \ell\text{ odd}), \\[3pt] (-1)^{\lfloor \ell/n \rfloor} & (n \ge 2\text{ even},\ \ell\text{ even}), \\[3pt] 2\lfloor \ell/(2n) \rfloor + 1 & (n \ge 3\text{ odd},\ \ell\text{ even}), \\[3pt] 2\lfloor (\ell+n)/(2n) \rfloor & (n \ge 3\text{ odd},\ \ell\text{ odd}). \end{cases}$$
   - **Least field with ANY hand:** Still **$B_0^+ = \Omega^\bullet$ (`4 + 4 = 8`, hand `+1`)** for **every $n \ge 1$**.
   - **Even axis order $n \in \{2, 4, 6, \dots\}$:** Every single elementary block $B_\ell^+$ has $I(\ell, n) \in \{-1, 0, +1\}$ (and every twisted-forms field $V_s^\pm \otimes \Omega^\bullet$ has hand $\pm 1$!). **NO single elementary block (and NO single $V_s^\pm \otimes \Omega^\bullet$) can EVER have hand `2` or `3` at any even $n \ge 2$!** Getting hand `3` requires at least `3` blocks/copies.
   - **Odd axis order $n \in \{3, 5, 7, \dots\}$:**
     - **Hand `1`:** $B_\ell^+$ for even $\ell < 2n$ (least: $B_0^+$, `8` components).
     - **Hand `2`:** least single block is **$B_n^+$** (`4(n+1) + 4(n+1) = 8(n+1)` components: e.g. $B_3^+$, `32` at $n = 3$; $B_5^+$, `48` at $n = 5$).
     - **Hand `3`:** least single block is **$B_{2n}^+$** (`8(2n+1)` components: e.g. $B_6^+$, `56` at $n = 3$; $B_{10}^+$, `88` at $n = 5$), and twisted forms $V_n^\pm \otimes \Omega^\bullet$ also give $\pm 3$ (`8(2n+1)` components).
   - At **all $n \ge 2$**, "forms with a direction" ($V_1^- \otimes \Omega^\bullet = B_0^- \oplus B_1^-$) collapses from `-3` to **`-1`**, and $B_1^+$ collapses from `2` to **`0`**.

4. **Question 4 — Strictly counted: can this replace `B2071`'s whole number `3` (`P-904`), and at what price?**
   - **At $n \ge 2$: NO.** At even $n$, impossible for any single block; at odd $n \ge 3$, requires putting in both $n$ and spin $\ell = 2n$ (or $s = n$), worse than 3 copies.
   - **At $n = 1$ (no axis):**
     - $B_2^+ = V_2^+ \oplus V_3^+$ is a **zero-saving trade** (trades the integer `3` for the integer $\ell = 2$, plus requires "no axis").
     - **Only $V_1^- \otimes \Omega^\bullet$ ("forms carrying a direction", $TX_1$)** replaces the whole number **`3`** by a geometric object already present (the 3D tangent bundle of the history space!), **at three strict prices:**
       1. **`+1` yes/no in Row 2:** forces **no axis ($n = 1$)** (any axis $n \ge 2$ drops `-3` to `-1`);
       2. **`+1` yes/no in Row 3:** matter carries a **direction** (`TX`) in addition to forms;
       3. **Loss of exactness & operator uniqueness:** on curved $X_1$, $TX_1$ is not flat, so `-3` is only the **net index** (vector-like pairs can stand alongside the three, and the first-order elliptic law on $V_1^- \otimes \Omega^\bullet$ is not canonical like $d + d^*$).
     - Strictly counted against `B2071` Row 9 (`1` yes/no + `{3}`), trading Row 9 for *"no axis ($n = 1$) + forms carry a direction"* removes **`{3}`** at the cost of **`+1` net yes/no choice** (`+2 - 1`) while sacrificing `B2071`'s exact zero-pair theorem.

---

## 1. Classification of First-Order Elliptic $\mathrm{O}(3)$ Tensor Fields

Let $\sigma : V_1^- \otimes E_L \to E_R$ be the principal symbol of a first-order $\mathrm{O}(3)$-equivariant elliptic operator $D : \Gamma(E_L) \to \Gamma(E_R)$.
1. Since $P_3 = -\mathrm{Id}_3$ acts as $-1$ on $\xi \in V_1^-$, $\mathrm{O}(3)$-equivariance gives $P_3^{E_R} \sigma(\xi) = -\sigma(\xi) P_3^{E_L}$, splitting $\sigma$ into $\sigma_+ : E_L^+ \to E_R^-$ and $\sigma_- : E_L^- \to E_R^+$.
2. Along $\xi = e_3$, $\operatorname{Stab}_{\mathrm{O}(3)}(e_3) = \mathrm{O}(2)$, so $\sigma_+(e_3) : E_L^+|_{\mathrm{O}(2)} \xrightarrow{\sim} E_R^-|_{\mathrm{O}(2)}$. Since $\mathrm{SO}(3)$ representations are uniquely determined by their $\mathrm{SO}(2)$ weights, $r_\ell^- = m_\ell^+$ and $r_\ell^+ = m_\ell^-$ for all $\ell \ge 0$, i.e., **$E_R \cong E_L \otimes \det_{\mathrm{O}(3)}$**.
3. On the $m = 0$ weight space of $V_\ell^+$, reflection $r_x \in \mathrm{O}(2)$ acts as $(-1)^\ell$, while on $V_\ell^-$ it acts as $-(-1)^\ell$. Thus $\sigma_+(e_3)$ maps even-$\ell$ in $E_L^+$ bijectively to odd-$\ell'$ in $E_R^-$ and odd-$\ell$ to even-$\ell'$. Because $V_1^- \otimes V_\ell^+ = V_{|\ell-1|}^- \oplus V_\ell^- \oplus V_{\ell+1}^-$ connects $\ell$ only to $\ell \pm 1$ of opposite parity, Hall's marriage theorem on the bipartite chain $0 - 1 - 2 - \dots$ holds **if and only if** $\sum_{\ell \ge 0} (-1)^\ell m_\ell^\pm = 0$ and all alternating prefix sums $c_\ell^\pm = \sum_{r=0}^\ell (-1)^{\ell-r} m_r^\pm \ge 0$, i.e. $E_L^\pm = \bigoplus_{\ell \ge 0} c_\ell^\pm (V_\ell^\pm \oplus V_{\ell+1}^\pm)$.
4. **Sufficiency (verified explicitly by matrices in [m112_hand_of_any_tensor_field.py](m112_hand_of_any_tensor_field.py)):** On each elementary block $B_\ell^+ \cong (S_3 \otimes V_{\ell+1/2})^+$, the Dirac-type symbol $\sigma(\xi) = \sum_{a=1}^3 \xi_a (\sigma_a \otimes I_{2\ell+2})$ satisfies $\sigma(\xi)^2 = |\xi|^2 I$, exact $\mathrm{SO}(3)$-equivariance, and Casimir multiplicities `[2l+1, 2l+3]` (verified for $\ell = 0 \dots 8$), whereas $V_0^+ \oplus V_3^+$ ($c_1^+ = -1 < 0$) has $\operatorname{Hom}_{\mathrm{O}(3)}(V_1^- \otimes V_0^+, V_0^- \oplus V_3^-) = 0$ (no elliptic first-order symbol).

---

## 2. Exact Master Formula $I(\ell, n)$ and Independent Verification

On $X_n = \widetilde{X}_n / \langle T \rangle$, since $E_R|_{\mathrm{SO}(3)} = E_L|_{\mathrm{SO}(3)}$, the orientable double cover $\widetilde{X}_n$ and all even powers $g^{2r}$ contribute `0` to $n_L - n_R$. The entire net hand comes from the $n$ orientation-reversing elements $g^k = (-\mathrm{Id}_3) R_{\psi_k}$ ($\psi_k = \frac{k\pi}{n} - \pi$, $k \in \{1, 3, \dots, 2n-1\}$) at the two special points $p_0, p_1$:
$$I(\ell, n) = \frac{1}{4n}\sum_{\substack{k=1 \\ k\text{ odd}}}^{2n-1} \frac{\chi_\ell(\psi_k) + \chi_{\ell+1}(\psi_k)}{\sin^2\bigl(\frac{k\pi}{2n}\bigr)} = \frac{(-1)^\ell}{n}\sum_{\substack{k=1 \\ k\text{ odd}}}^{2n-1} \frac{\sin\bigl((\ell+1)\frac{k\pi}{n}\bigr)}{\sin\bigl(\frac{k\pi}{n}\bigr)} = (-1)^\ell \sum_{\substack{j = -\ell \\ j \equiv \ell \pmod 2 \\ n \mid j}}^{\ell} (-1)^{j/n}.$$

### Verified Master Table $I(\ell, n)$ for $B_\ell^+$ ($\ell = 0 \dots 12$, $n = 1 \dots 8$; max error `3.397e-14`)

| $\ell$ | Left rep ($\dim E_L$) | $n=1$ | $n=2$ | $n=3$ | $n=4$ | $n=5$ | $n=6$ | $n=7$ | $n=8$ |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **0** | $V_0^+ \oplus V_1^+$ (`4`, forms) | **`1`** | **`1`** | **`1`** | **`1`** | **`1`** | **`1`** | **`1`** | **`1`** |
| **1** | $V_1^+ \oplus V_2^+$ (`8`) | **`2`** | `0` | `0` | `0` | `0` | `0` | `0` | `0` |
| **2** | $V_2^+ \oplus V_3^+$ (`12`) | **`3`** | `-1` | `1` | `1` | `1` | `1` | `1` | `1` |
| **3** | $V_3^+ \oplus V_4^+$ (`16`) | `4` | `0` | **`2`** | `0` | `0` | `0` | `0` | `0` |
| **4** | $V_4^+ \oplus V_5^+$ (`20`) | `5` | `1` | `1` | `-1` | `1` | `1` | `1` | `1` |
| **5** | $V_5^+ \oplus V_6^+$ (`24`) | `6` | `0` | `2` | `0` | **`2`** | `0` | `0` | `0` |
| **6** | $V_6^+ \oplus V_7^+$ (`28`) | `7` | `-1` | **`3`** | `-1` | `1` | `-1` | `1` | `1` |
| **7** | $V_7^+ \oplus V_8^+$ (`32`) | `8` | `0` | `2` | `0` | `2` | `0` | **`2`** | `0` |
| **8** | $V_8^+ \oplus V_9^+$ (`36`) | `9` | `1` | `3` | `1` | `1` | `-1` | `1` | `-1` |
| **10** | $V_{10}^+ \oplus V_{11}^+$ (`44`) | `11` | `-1` | `3` | `1` | **`3`** | `-1` | `1` | `-1` |
| **12** | $V_{12}^+ \oplus V_{13}^+$ (`52`) | `13` | `1` | `5` | `-1` | `3` | `1` | `1` | `-1` |

- **Twisted forms $V_s^+ \otimes \Omega^\bullet$** ($\dim E_L = 4(2s+1)$): $\operatorname{ind}_n(V_s^+ \otimes \Omega^\bullet) = 2s+1$ ($n=1$), $(-1)^{\lfloor s/n \rfloor}$ ($n \ge 2$ even), and $2\lfloor s/n \rfloor + 1$ ($n \ge 3$ odd); opposite-parity $V_s^- \otimes \Omega^\bullet$ negates this (reproducing `B2071` §4's `-3` at $n = 1$ and `-1` for all $n \ge 2$ at $s = 1$!).
- **Independent flat 3-torus cross-checks** ($T^3 / \langle g \rangle$ at $n = 1, 2$ and hexagonal $T^3_{\text{hex}} / \langle g \rangle$ at $n = 3$): direct constant-tensor zero-mode traces match $4 I(\ell, 1)$, $2 I(\ell, 2)$, and $I(\ell, 3) + I(\ell, 1)$ identically across all $\ell = 0 \dots 12$.

---

## 3. Purely Positive Fields at $n = 1$ (Hand `1`, `2`, `3`) & Strict `P-904` Audit

| Hand $H$ at $n = 1$ | Purely positive kinds (`dim E_L = 4H`, total `8H`) | Hands at $(n=1, 2, 3, 4)$ |
|---:|---|---|
| **1** (`1` kind) | $B_0^+ = \Omega^\bullet$ (`4 + 4 = 8`) | `(1, 1, 1, 1)` |
| **2** (`2` kinds) | $B_1^+ = V_1^+ \oplus V_2^+$ (`8 + 8 = 16`); $2\,B_0^+$ (`8 + 8 = 16`) | `(2, 0, 0, 0)`; `(2, 2, 2, 2)` |
| **3** (`3` kinds) | $B_2^+ = V_2^+ \oplus V_3^+$ (`12 + 12 = 24`); $B_0^+ \oplus B_1^+ = V_1^+ \otimes \Omega^\bullet$ (`12 + 12 = 24`); $3\,B_0^+$ (`12 + 12 = 24`) | `(3, -1, 1, 1)`; `(3, 1, 1, 1)`; `(3, 3, 3, 3)` |

*(Question 4 strict verdict summarized in Executive Answer #4 above: only $V_1^- \otimes \Omega^\bullet$ at $n = 1$ removes the integer `3` without swapping it for another arbitrary integer $\ell$, at the price of forcing $n = 1$, adding "carries a direction", and losing exact zero-pair purity and operator uniqueness on curved $X_1$.)*

---

## 4. Pre-Registered Expectations Scorecard (`7f0427951`)

| Expectation | Pre-registered prediction | Computed result | Verdict |
|---|---|---|---|
| **E1 (Q1)** | $E_R \cong E_L \otimes \det$, $E_L^\pm = \bigoplus c_\ell^\pm B_\ell^\pm$ ($c_\ell^\pm \ge 0$), $\operatorname{ind}_1(D) = (\dim E_L^+ - \dim E_L^-)/4 = \sum (\ell+1)(c_\ell^+ - c_\ell^-)$ | Explicit symbols verified $\ell = 0 \dots 8$; Hall obstruction verified on $V_0^+ \oplus V_3^+$; flat-torus cross-check exact | **PASS** |
| **E2 (Q2)** | Unique least field `4 + 4 = 8` ($B_0^+ = \Omega^\bullet$); purely positive kinds at $n = 1$ in partition bijection `1, 2, 3` for $H = 1, 2, 3$ | Confirmed exhaustively up to $H = 5$ | **PASS** |
| **E3 (Q3)** | Exact $I(\ell, n)$ formula: even $n \ge 2$ never exceeds $\pm 1$; odd $n \ge 3$ gives hand `2` at $B_n^+$ and hand `3` at $B_{2n}^+$; $V_1^- \otimes \Omega^\bullet$ drops to `-1` for all $n \ge 2$ | Verified across all `204` `(l, n)` pairs (`max err 3.397e-14`), all `108` twisted-forms `(s, n)` pairs, and flat 3-tori at $n = 1, 2, 3$ | **PASS** |
| **E4 (Q4)** | Only $V_1^- \otimes \Omega^\bullet$ at $n = 1$ replaces `{3}` without another integer, at price of `+1` net yes/no (`no axis` + `direction`) + loss of curved-space purity | Confirmed with strict row-by-row accounting | **PASS** |
| **E5 (Scope)** | Blind, `0 of 19`, zero data touched | Strictly data-free, blind maintained | **PASS** |
