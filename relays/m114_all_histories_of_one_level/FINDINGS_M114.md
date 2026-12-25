# Card M114 — All the Histories of One Level, Together (Blind, P-904, P-920, 0 of 19)

- **Seat / branch:** `fam3-v1-high-02`, `agy/self-consistent-loop-2026-11-11`
- **Card:** `M114` (blind, `P-904, P-920`, strictly data-free, `0 of 19`; main's two sealed answers `35b48ec5...` and `a4a8b8ba...` were NOT inspected)
- **Pre-registered expectations commit:** `13d08031e` ([`EXPECTATIONS.md`](EXPECTATIONS.md), unmodified)
- **Verification script & outputs:** [`m114_all_histories_of_one_level.py`](m114_all_histories_of_one_level.py), [`m114_all_histories_of_one_level_run.json`](m114_all_histories_of_one_level_run.json), [`m114_max_traces_per_level.plate-data.json`](m114_max_traces_per_level.plate-data.json), [`m114_level5_counts_by_criterion.plate-data.json`](m114_level5_counts_by_criterion.plate-data.json) (both `plate-data/1` JSONs validated cleanly against `origin/main:scripts/figures/plate.py` with `problems=[]`).

---

## Executive Summary (Direct Answers to Questions 1–5)

1. **Question 1 (Maximum traces per odd level $N = \operatorname{odd}(t^2 + 4)$, and maximizers):**
   - **At most `3` non-negative traces $t \ge 0$** can share one odd level $N$, because $v_2(t^2 + 4) \in \{0, 2, 3\}$ only.
   - **$N = 5$ (`t ∈ {1, 4, 6}`) is the STRICTLY UNIQUE level achieving `3` traces!**
   - Infinitely many levels achieve `2` traces via two Pell families: $u^2 - 2x^2 = 7$ (`(a=0, a=3)`, e.g. $N = 13, 85, 365, 2813, 12325, \dots$) and $u^2 - 8v^2 = 1$ (`(a=2, a=3)`, e.g. $N = 1, 145, 4901, 166465, \dots$); the pair `(a=0, a=2)` occurs **only** at $N = 5$.

2. **Question 2 (All `5` closed odd histories of level `5`):**
   Exhaustive positive odd-length composition search and Gauss indefinite binary quadratic form reduction for $D = t^2 + 4 \in \{5, 20, 40\}$ (`h^+(5)=1, h^+(20)=2, h^+(40)=2`, total `5`) yield **exactly `5` closed odd histories** of level `5`:
   - **`LP`** ($t = 1$, primitive): cube **corner third-turn** ($S_4$ order `3`, $120^\circ$); link up to $h$ is the **unknot** ($\sigma_1 \sigma_2^{-1}$, 1 comp, $\det = 1$); $\widetilde{X}_1 = S^3$ (spherical $S^3$), $X_1 = \Sigma\mathbb{R}P^2$ — **irreducible**.
   - **`L^4 P`** ($t = 4$, primitive): cube **edge half-turn** ($S_4$ order `2`, $180^\circ$); link up to $h$ is the **composite link $T(2, 4) \# T(2, -4)$** ($\sigma_1^4 \sigma_2^{-4}$, 3 comps, $\det = 16$); $\widetilde{X}_1 = L(4, 1) \# \overline{L(4, 1)}$, $X_1 = L(4, 1) \# \Sigma\mathbb{R}P^2$ — **COMES APART ALONG A 2-SPHERE**.
   - **`(LP)^3`** ($t = 4$, non-primitive 3-fold cover): cube **unturned** ($S_4$ order `1`, $0^\circ$); link up to $h$ is the **Borromean rings $6^3_2 = L6a4$** ($(\sigma_1 \sigma_2^{-1})^3$, 3 comps, $\det = 16$, exterior vol `7.327725`); $\widetilde{X}_1 =$ **Hantzsche–Wendt flat 3-manifold** (Euclidean $\mathbb{E}^3$, unique 4-fold $T^3$ cover) — **irreducible**.
   - **`L^6 P`** ($t = 6$, primitive): cube **face quarter-turn** ($S_4$ order `4`, $90^\circ$); link up to $h$ is the **composite link $T(2, 6) \# T(2, -6)$** ($\sigma_1^6 \sigma_2^{-6}$, 3 comps, $\det = 36$); $\widetilde{X}_1 = L(6, 1) \# \overline{L(6, 1)}$, $X_1 = L(6, 1) \# \Sigma\mathbb{R}P^2$ — **COMES APART ALONG A 2-SPHERE**.
   - **`L^2 P L P L P`** ($= L^2 R L P$, $t = 6$, primitive): cube **face quarter-turn** ($S_4$ order `4`, $90^\circ$); link up to $h$ is the **8-crossing prime alternating 3-braid link $8^3_6 = L8a19$** ($\sigma_1^2 \sigma_2^{-1} \sigma_1 \sigma_2^{-2} \sigma_1 \sigma_2^{-1}$, 3 comps, $\det = 36$, exterior vol `10.666979`); $\widetilde{X}_1 =$ **Seifert fibered space $\operatorname{Seifert}(\mathbb{R}P^2; (3, 1), (3, -1))$ with Euler number $e = 0$** (Thurston geometry **$\mathbb{H}^2 \times \mathbb{R}$**, 2-fold covered by $\operatorname{Seifert}(S^2; (3, 1), (3, 1), (3, -1), (3, -1))$, 6-fold covered by $\Sigma_2 \times S^1$ — **NOT hyperbolic!**) — **irreducible**.
   - **Sphere splittings & where the two special points go:** **Exactly two** of the five spaces come apart along a 2-sphere: **`L^4 P`** and **`L^6 P`**.
     - In the non-orientable closed space $X_1(L^{2k} P) \cong L(2k, 1) \# \Sigma\mathbb{R}P^2 = L(2k, 1) \# X_1(LP)$ ($2k \in \{4, 6\}$), cutting along the separating 2-sphere $S^2$ splits it into a **smooth orientable lens space $L(2k, 1)$** (carrying **ZERO** special points) and **$\Sigma\mathbb{R}P^2 = X_1(LP)$** (carrying **BOTH** special points).
     - Equivalently, in the orientable double cover $\widetilde{X}_1(L^{2k} P) \cong L(2k, 1) \# \overline{L(2k, 1)}$, $T$ swaps the two mirror-image lens spaces ($T(A) = B, T(B) = A$) and acts on the separating 2-sphere $\widetilde{S}^2$ as a $180^\circ$ rotation whose **two poles ARE the two special points $p_0, p_1$** (so both special points sit directly ON $\widetilde{S}^2$ in $\widetilde{X}_1$, and pushing $\widetilde{S}^2$ slightly off into the two sides projects to the single separating 2-sphere in $X_1 = L(2k, 1) \# \Sigma\mathbb{R}P^2$).
     - **Remarkable geometry fact:** Although all five open punctured-torus bundles $\widetilde{M}_{H^2}$ are hyperbolic, **NONE (`0 of 5`) of the five closed spaces $\widetilde{X}_1(H)$ at $T^2 = 1$ is hyperbolic** (`S^3`, `E^3`, `H^2 x R`, and two reducible $L(t,1)\#\overline{L(t,1)}$).

3. **Question 3 (Forms `B2071` net hand on each of the `5`):**
   - Direct exact Mayer–Vietoris cochain computation (`M105` engine) gives Betti `(1, 0, 0, 0)` $\implies$ **`1` Left-handed wave (the constant 0-form $1 \in H^0$), `0` Right-handed waves, net hand `+1`** on **ALL FIVE** histories (both at $n = 1$ and $n = 2$).
   - **Yes — the exact same Left hand (`+1`) on all five.** Because every $X_1(H)$ is non-orientable, there is no global orientation to flip, and degree `0` is canonically Left on every connected space (including the two reducible ones).

4. **Question 4 (Equivalence relations & filters on level `5`, including unwelcome counts):**
   Depending on how histories are distinguished or filtered, the level-5 count spans **`0, 1, 2, 3, 4, 5, 10, ∞`** — in particular:
   - **`5`** unfiltered $\mathrm{GL}(2, \mathbb{Z})$ classes ($= \mathrm{SL}(2, \mathbb{Z})$ classes, proved equal via $P M \in \mathrm{SL}(2, \mathbb{Z})$; $=$ homeomorphism types of $X_1$, $\widetilde{X}_1$, $M_H$, $\widetilde{M}_{H^2}$, and isotopy types of the 3-braid link $\widehat{\beta(H^2)}$);
   - **`4`** primitive histories only, OR histories with a Row-8 fibre sign, OR distinct $S_4$ cube-turn conjugacy classes (`1, 2, 3, 4`), OR distinct $H_1^{\text{orb}}(X_1)$ isomorphism classes, OR distinct Thurston geometric types (`S^3, E^3, H^2 x R, reducible`);
   - **`3`** ONLY if you either (a) collapse distinct spaces by unsigned trace $t \in \{1, 4, 6\}$ ($= H_1(\widetilde{X}_1) =$ link det $t^2$), (b) keep irreducible closed spaces at $n = 1$ **while keeping the non-primitive 3-fold cover `(LP)^3`**, or (c) collapse by mod-2 cone-circle partition (`[3], [1,2], [1,1,1]`);
   - **`2`** if you require **BOTH** primitivity AND irreducibility (`LP` and `L^2 P L P L P`), OR irreducibility AND a Row-8 fibre sign (`(LP)^3` and `L^2 P L P L P`), OR Seifert-fibered $\widetilde{X}_1$, OR link-component count (`1` vs `3`);
   - **`1`** cube-unturned (`(LP)^3` only), OR own level, OR net hand;
   - **`0`** hyperbolic closed spaces at $n = 1$;
   - **`10`** signed traces ($\pm t$); **`∞`** unreduced words in $\{L, P\}$.

5. **Question 5 (Strict count & hardest critique of *"the copies of matter are the histories of one level"*):**
   - Strictly counted, this does **NOT** reduce the premise list relative to putting in `{3}` directly: replacing Row 9 (`1` yes/no + `1` integer `{3}`) requires introducing at least **`+4` to `+6` new independent premises** (all histories of one level coexist; select level $N = 5$ instead of $N = 1, 13, 85, \dots$ or all levels; adopt an asymmetric filter that discards $n = 1$ reducibles while keeping the non-primitive cover `(LP)^3` — or else collapse non-homeomorphic spaces by trace; lock all copies onto a single shared diagonal 4D gauge group $G$ instead of $G^k$; canonically identify their distinct $\mathbb{Z}/5\mathbb{Z}$ place-indices; and reconcile Row 8, which fails on `LP`).
   - **Hardest objections:** (i) Unfiltered level 5 has **`5`**, not `3`, histories, and the natural topological filter (primitive + irreducible) gives **`2`**; (ii) disconnected, non-homeomorphic internal 3-spaces with three completely different Thurston geometries (`S^3`, `E^3`, `H^2 x R`) naturally yield parallel decoupled universes with gauge group $G^3$, different Kaluza–Klein gauge couplings ($\propto \operatorname{Vol}^{-1}$), and zero inter-copy Yukawa overlap; (iii) the sphere-splitting filter is an $n = 1$ artifact (all five open bundles $M_H$ are irreducible and hyperbolic, and for $n \ge 3$ all five orbifolds are hyperbolic); (iv) `B2075` does not force $N = 5$ in $D = 4$ (every $N \neq 3$ is anomaly-free in $D = 4$); (v) keeping `LP` breaks Row 8 (no $\mathbb{Z}_2$ fibre sign on `LP`).

---

## 1. Question 1 — Maximum Traces per Odd Level $N = \operatorname{odd}(t^2 + 4)$

### Proof of the Upper Bound (`max = 3`)

Let $t \ge 0$ be an integer trace, and write $t^2 + 4 = 2^a N$ with $N$ odd ($a = v_2(t^2 + 4)$). Checking $t \pmod 4$:
- **$t$ odd ($t \equiv 1, 3 \pmod 4$):** $t^2 \equiv 1 \pmod 8 \implies t^2 + 4 \equiv 5 \pmod 8 \implies \mathbf{a = 0}$, so $N = t^2 + 4$.
- **$t \equiv 0 \pmod 4$ ($t = 4v$):** $t^2 + 4 = 4(4v^2 + 1)$, and $4v^2 + 1$ is odd $\implies \mathbf{a = 2}$, so $N = 4v^2 + 1$.
- **$t \equiv 2 \pmod 4$ ($t = 4w + 2 = 2u$ with $u$ odd):** $t^2 + 4 = 4(u^2 + 1)$. Since $u$ is odd, $u^2 \equiv 1 \pmod 8 \implies u^2 + 1 \equiv 2 \pmod 8$, so $v_2(u^2 + 1) = 1 \implies \mathbf{a = 3}$, and $N = (u^2 + 1)/2$.

Thus $v_2(t^2 + 4) \in \{0, 2, 3\}$ **exclusively**. Because $t = \sqrt{2^a N - 4} \ge 0$ is uniquely fixed by $(N, a)$, **no odd level $N$ can have more than `3` non-negative traces $t$.**

### Proof of Strict Uniqueness of $N = 5$

An odd level $N$ achieves all `3` traces if and only if all three Diophantine equations hold simultaneously for non-negative integers $(x, v, u)$ with $x, u$ odd:
$$N = x^2 + 4 \quad (a = 0), \qquad N = (2v)^2 + 1 \quad (a = 2), \qquad 2N = u^2 + 1 \quad (a = 3).$$
Subtracting the second equation from the first immediately eliminates $N$:
$$(2v)^2 - x^2 = 3 \iff (2v - x)(2v + x) = 3.$$
Since $2v + x \ge 2v - x$ and both are positive integers (with $x \ge 1, v \ge 0$), the unique factorization $3 = 1 \cdot 3$ forces:
$$2v - x = 1, \qquad 2v + x = 3 \implies v = 1, \quad x = 1 \implies \mathbf{N = 5}.$$
Checking the third equation at $N = 5$: $2(5) - 1 = 9 = 3^2$, so $u = 3$ succeeds automatically! Thus:
- **Strictly unique 3-trace level:** **$N = 5$**, with traces **$t = x = 1$ ($a = 0$)**, **$t = 4v = 4$ ($a = 2$)**, and **$t = 2u = 6$ ($a = 3$)**.
- **Notice also:** the pair `(a=0, a=2)` alone ALREADY forces $(2v - x)(2v + x) = 3 \implies N = 5$, so **no level $N \neq 5$ ever has traces with $(a=0, a=2)$!**

### Levels Achieving `2` Traces (Two Infinite Pell Families)

Verified exhaustively across $0 \le t \le 50{,}000$ in [`m114_all_histories_of_one_level.py`](m114_all_histories_of_one_level.py):
1. **`(a=0, a=3)` family:** $2(x^2 + 4) = u^2 + 1 \iff u^2 - 2x^2 = 7$ ($x, u$ odd), giving infinitely many 2-trace levels:
   $$N = 13\; (t \in \{3, 10\}),\quad 85\; (9, 26),\quad 365\; (19, 54),\quad 2813\; (53, 150),\quad 12325\; (111, 314),\quad \dots$$
2. **`(a=2, a=3)` family:** $2(4v^2 + 1) = u^2 + 1 \iff u^2 - 8v^2 = 1$ ($u$ odd), giving infinitely many 2-trace levels (including $N = 1$ if $t = 0$ is allowed, or starting at $N = 145$ for strictly hyperbolic $t \ge 1$):
   $$N = 1\; (t \in \{0, 2\}),\quad 145\; (24, 34),\quad 4901\; (140, 198),\quad 166465\; (816, 1154),\quad \dots$$
(Note: if $t = 0$ — non-hyperbolic / elliptic — is excluded, $N = 1$ has only $t = 2$, leaving $N = 13, 85, 145, 365, \dots$ as the 2-trace hyperbolic levels.)

---

## 2. Question 2 — All Five Closed Odd Histories of Level `5`

### Complete Enumeration Proof (Two Independent Methods)

Every hyperbolic orientation-reversing mapping class ($\det M = -1, \operatorname{tr} M = t \ge 1$) is conjugate in $\mathrm{GL}(2, \mathbb{Z})$ to a cyclic odd-length positive word $H = L^{m_1} P L^{m_2} P \cdots L^{m_k} P$ ($k$ odd, $m_i \ge 1$), unique up to cyclic rotation (and reversal corresponds to transpose $M^T$).
- For $k = 1$: $\operatorname{tr}(L^{m_1} P) = m_1 \in \{1, 4, 6\} \implies$ **`(1)` (`LP`), `(4)` (`L^4 P`), `(6)` (`L^6 P`)**.
- For $k = 3$: $\operatorname{tr}(L^{m_1} P L^{m_2} P L^{m_3} P) = m_1 m_2 m_3 + m_1 + m_2 + m_3 \le 6$, which admits only **`(1, 1, 1)` (`(LP)^3`, $t = 4$)** and **`(2, 1, 1)` (`L^2 P L P L P`, $t = 6$)** up to cyclic rotation.
- For $k \ge 5$: every $m_i \ge 1$ bounds the trace from below by $\operatorname{tr}((LP)^5) = L_5 = 11 > 6$, so **no** history with $k \ge 5$ has level `5`.

Independently, Gauss reduction of indefinite binary quadratic forms of discriminant $D = t^2 + 4 \in \{5, 20, 40\}$ counts odd-length reduction cycles as `(1, 2, 2)`, summing to **`5`**. Furthermore, for every odd-swap matrix $M$ ($\det M = -1$), $X = P M$ satisfies $\det(X) = (-1)(-1) = +1$ and $X M X^{-1} = P M P^{-1}$, so **$\mathrm{SL}(2, \mathbb{Z})$ conjugacy and $\mathrm{GL}(2, \mathbb{Z})$ conjugacy coincide** on all five histories; and all five compositions `(1)`, `(4)`, `(6)`, `(1,1,1)`, `(2,1,1)` are cyclically palindromic ($M \sim M^T$).

### Master Table of All Five Closed Odd Histories of Level `5`

| # | History $H$ | $t$ | Prim.? | Cube turn ($S_4$ class & angle) | $H^2$ in $\{L, R\}$ & 3-braid $\beta(H^2)$ | Link up to $h$ ($\widehat{\beta(H^2)} \subset S^3$) | Comps ($\widetilde{X}_1 / X_1$) & mod-2 orbits | Closed space $\widetilde{X}_1$ ($T^2 = 1$) & Thurston geometry | Non-orientable space $X_1 = \widetilde{X}_1/T$ | Splits along $S^2$? |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | **`LP`** | `1` | Yes | **Corner third-turn** (ord `3`, $120^\circ$, 3-cycle) | $LR$; $\sigma_1 \sigma_2^{-1}$ | **Unknot** ($\det = 1$, $\Delta = q^{-1}$) | `1` / `1` (`[3]`) | **$S^3$** ($\pi_1 = 1$, $H_1 = 0$, **spherical $S^3$**) | $\Sigma\mathbb{R}P^2$ ($H_1^{\text{orb}} = \mathbb{Z}_2$) | **No** (irreducible) |
| 2 | **`L^4 P`** | `4` | Yes | **Edge half-turn** (ord `2`, $180^\circ$, transp.) | $L^4 R^4$; $\sigma_1^4 \sigma_2^{-4}$ | **Composite $T(2,4)\# T(2,-4)$** ($\det = 16$, lk $\pm 2$) | `3` / `2` (`[1, 2]`) | **$L(4, 1) \# \overline{L(4, 1)}$** ($\pi_1 = \mathbb{Z}_4 * \mathbb{Z}_4$, $H_1 = \mathbb{Z}_4^2$, **reducible**) | **$L(4, 1) \# \Sigma\mathbb{R}P^2$** ($H_1^{\text{orb}} = \mathbb{Z}_2 \oplus \mathbb{Z}_4$) | **YES** |
| 3 | **`(LP)^3`** | `4` | **No** (3-fold cover) | **Unturned** (ord `1`, $0^\circ$, identity) | $(LR)^3$; $(\sigma_1 \sigma_2^{-1})^3$ | **Borromean rings $6^3_2 = L6a4$** ($\det = 16$, lk all $0$, vol `7.327725`) | `3` / `3` (`[1, 1, 1]`) | **Hantzsche–Wendt flat 3-manifold** (unique 4-fold $T^3$ cover, $H_1 = \mathbb{Z}_4^2$, **flat $\mathbb{E}^3$**) | $\mathrm{HW}/T$ ($H_1^{\text{orb}} = \mathbb{Z}_2^3$) | **No** (irreducible) |
| 4 | **`L^6 P`** | `6` | Yes | **Face quarter-turn** (ord `4`, $90^\circ$, 4-cycle) | $L^6 R^6$; $\sigma_1^6 \sigma_2^{-6}$ | **Composite $T(2,6)\# T(2,-6)$** ($\det = 36$, lk $\pm 3$) | `3` / `2` (`[1, 2]`) | **$L(6, 1) \# \overline{L(6, 1)}$** ($\pi_1 = \mathbb{Z}_6 * \mathbb{Z}_6$, $H_1 = \mathbb{Z}_6^2$, **reducible**) | **$L(6, 1) \# \Sigma\mathbb{R}P^2$** ($H_1^{\text{orb}} = \mathbb{Z}_2 \oplus \mathbb{Z}_6$) | **YES** |
| 5 | **`L^2 P L P L P`** ($= L^2 R L P$) | `6` | Yes | **Face quarter-turn** (ord `4`, $90^\circ$, 4-cycle) | $L^2 R L R^2 L R$; $\sigma_1^2 \sigma_2^{-1} \sigma_1 \sigma_2^{-2} \sigma_1 \sigma_2^{-1}$ | **8-crossing prime link $8^3_6 = L8a19$** ($\det = 36$, lk `[-1, +1, 0]`, vol `10.666979`) | `3` / `2` (`[1, 2]`) | **$\operatorname{Seifert}(\mathbb{R}P^2; (3, 1), (3, -1))$, $e = 0$** (6-fold cover $\Sigma_2 \times S^1$, $H_1 = \mathbb{Z}_6^2$, **$\mathbb{H}^2 \times \mathbb{R}$** — NOT hyperbolic!) | $\mathrm{SFS}/T$ ($H_1^{\text{orb}} = \mathbb{Z}_2 \oplus \mathbb{Z}_6$) | **No** (irreducible) |

### Explicit Proof of the Closed Space Identification for `L^2 P L P L P` (Why It Is $\mathbb{H}^2 \times \mathbb{R}$, Not Hyperbolic!)

Closing the SnapPy punctured-torus bundle `b++LLRLRRLR` ($\operatorname{Vol}_{\text{open}} = 7.555015$, `t12548(0,0)`) along the meridian $(0, 1)$ ($T^2 = 1$) gives the exact two-generator presentation:
$$\pi_1(\widetilde{X}_1(L^2 P L P L P)) \;=\; \langle a, b \mid a b^3 a^{-1} b^3 = 1,\;\; a^2 b a^2 b a^2 b^{-2} = 1 \rangle.$$
Setting $h_{\text{fib}} = b^3$, $c_1 = b$, and $c_2 = (a^2 b)^{-1}$ rewrites these two relations identically as:
$$a h_{\text{fib}} a^{-1} = h_{\text{fib}}^{-1}, \qquad c_1 h_{\text{fib}} = h_{\text{fib}} c_1, \qquad c_2 h_{\text{fib}} = h_{\text{fib}} c_2, \qquad a^2 c_1 c_2 = 1, \qquad c_1^3 = h_{\text{fib}}, \qquad c_2^3 = h_{\text{fib}}^{-1}.$$
This is the exact fundamental group of the orientable Seifert fibered space $\operatorname{Seifert}(\mathbb{R}P^2; (3, 1), (3, -1))$ over the non-orientable base orbifold $\mathbb{R}P^2(3, 3)$:
- Base orbifold Euler characteristic: $\chi_{\text{orb}}(\mathbb{R}P^2(3, 3)) = 1 - \frac{2}{3} - \frac{2}{3} = -\frac{1}{3} < 0$.
- Seifert Euler number: $e = \frac{1}{3} + \frac{-1}{3} = 0$.
- Verified directly via SnapPy finite-sheeted covers: its orientable-base degree-2 cover has $H_1 = \mathbb{Z}_3^2 \oplus \mathbb{Z}$ (Seifert over $S^2(3, 3, 3, 3)$ with $e = 0$), and its degree-6 cover has $H_1 = \mathbb{Z}^5$ and presentation $\langle a, b, c, d, e \mid [a, e] = [b, e] = [c, e] = [d, e] = 1,\; a B d c b C A D = 1 \rangle = \pi_1(\Sigma_2 \times S^1)$!
- Hence $\widetilde{X}_1(L^2 P L P L P)$ carries **$\mathbb{H}^2 \times \mathbb{R}$ geometry** (universal cover $\mathbb{R}^3$, aspherical and **irreducible**). Similarly, `(LP)^3` (`b++LRLRLR(0,1)`) has exact presentation $\langle a, b \mid a b^2 a^{-1} = b^{-2},\; b a^2 b^{-1} = a^{-2} \rangle$ and a unique degree-4 cover with $\pi_1 = \mathbb{Z}^3 = \pi_1(T^3)$, proving it is the **Hantzsche–Wendt flat 3-manifold** (Euclidean $\mathbb{E}^3$, universal cover $\mathbb{R}^3$, **irreducible**, and the unique orientable flat 3-manifold that is NOT Seifert fibered).

### Which Spaces Come Apart Along a 2-Sphere, Into What, and Where the Two Special Points Go

1. **Exact splitting list:** **Only `L^4 P` and `L^6 P`** come apart along a 2-sphere.
   - For $H = L^{2k} P$ ($2k \in \{4, 6\}$), $H(A) = B A^{2k}$, $H(B) = A$. In $\widetilde{X}_1$ ($T^2 = 1$), $H^2(B) = B \implies A^{2k} = 1$ and $H^2(A) = A \implies B^{2k} = 1$, yielding:
     $$\pi_1(\widetilde{X}_1(L^{2k} P)) = \langle A \mid A^{2k} = 1 \rangle * \langle B \mid B^{2k} = 1 \rangle \cong \mathbb{Z}_{2k} * \mathbb{Z}_{2k}, \qquad \widetilde{X}_1(L^{2k} P) \cong L(2k, 1) \# \overline{L(2k, 1)}.$$
   - Equivalently, in the 3-braid picture, $\sigma_1^{2k} \sigma_2^{-2k} = T(2, 2k) \# T(2, -2k)$ is split by a decomposing 2-sphere $S^2_{\text{braid}} \subset S^3$ meeting the branch locus in exactly `2` points on the middle strand; its preimage in the 2-fold branched cover $\widetilde{X}_1$ is a single separating 2-sphere $\widetilde{S}^2$ dividing $L(2k, 1) \setminus B^3$ from $\overline{L(2k, 1)} \setminus B^3$.
   - The other three (`LP`, `(LP)^3`, `L^2 P L P L P`) have universal covers $S^3$ or $\mathbb{R}^3$, so every embedded 2-sphere in $\widetilde{X}_1$ bounds a 3-ball; since $T$ swaps any $T$-disjoint pair of lifts of a 2-sphere in $X_1 \setminus \{p_0, p_1\}$, neither ball can contain a fixed point of $T$, proving all three $X_1$ spaces are **irreducible**.

2. **Where the two special points go (both in $\widetilde{X}_1$ and in $X_1$):**
   - On $\widetilde{X}_1(L^{2k} P) = L(2k, 1) \# \overline{L(2k, 1)}$, the orientation-reversing involution $T$ satisfies $T(A) = B, T(B) = A$: it **swaps the two punctured lens-space summands** $L(2k, 1) \setminus B^3 \leftrightarrow \overline{L(2k, 1)} \setminus B^3$, so $T$ has **ZERO fixed points inside either lens space**.
   - Therefore $T$ preserves the separating 2-sphere $\widetilde{S}^2$ and reverses its normal direction. Because $T$ is orientation-reversing on the 3-manifold $\widetilde{X}_1$ and reverses the normal to $\widetilde{S}^2$, its restriction $T|_{\widetilde{S}^2}$ must be **orientation-preserving** on $\widetilde{S}^2 \cong S^2$ (and cannot be the identity, since $T$ has only isolated fixed points). Hence $T|_{\widetilde{S}^2}$ is a **$180^\circ$ rotation of $\widetilde{S}^2$**, whose two poles are **BOTH special points $p_0, p_1$** — sitting **directly ON the separating 2-sphere $\widetilde{S}^2$**!
   - Now pass to the non-orientable closed space $X_1(L^{2k} P) = \widetilde{X}_1(L^{2k} P) / T$: pushing $\widetilde{S}^2$ slightly off itself gives a $T$-disjoint pair of 2-spheres $\widetilde{S}^2 \times \{+\epsilon\}$ and $\widetilde{S}^2 \times \{-\epsilon\}$, which project to a **single embedded separating 2-sphere $S^2 \subset X_1(L^{2k} P)$** missing both special points! Cutting $X_1(L^{2k} P)$ along $S^2$ splits it cleanly into:
     $$X_1(L^{2k} P) \;\cong\; L(2k, 1) \;\#\; \Sigma\mathbb{R}P^2 \;=\; L(2k, 1) \;\#\; X_1(LP)$$
     (matching $\pi_1^{\text{orb}}(X_1(L^{2k} P)) = \langle A, T \mid A^{2k} = 1, T^2 = 1 \rangle = \mathbb{Z}_{2k} * \mathbb{Z}_2$!).
   - **Answer in one line:** When $X_1(L^{2k} P)$ comes apart along the 2-sphere $S^2$, **the lens space $L(2k, 1)$ takes NEITHER special point (`0`), and the $\Sigma\mathbb{R}P^2 = X_1(LP)$ piece takes BOTH special points (`2`)** (equivalently, in $\widetilde{X}_1 = L(2k, 1) \# \overline{L(2k, 1)}$, **both special points sit directly ON the separating 2-sphere $\widetilde{S}^2$** between the two mirror lens spaces).

3. **Important $n \ge 2$ note (why splitting is an $n = 1$ artifact):**
   All five **open** punctured-torus bundles $\widetilde{M}_{H^2}$ are **irreducible and hyperbolic** (volumes `2.029883, 5.573609, 6.089650, 6.391391, 7.555015`), and for $n \ge 3$ all five orbifold fillings $(0, n)$ ($T^{2n} = 1$) carry positive hyperbolic volume in SnapPy (`L^4 P` at $n = 3, 4, 5$: `3.7330, 4.5672, 4.9352`; `L^6 P` at $n = 3, 4, 5$: `4.3460, 5.3003, 5.7073`; `(LP)^3` already hyperbolic at $n = 2$: `3.6639`; `L^2 P L P L P` at $n = 3$: `6.5262`). The sphere splitting of `L^4 P` and `L^6 P` occurs **only** at the $n = 1$ closing $T^2 = 1$.

---

## 3. Question 3 — Forms (`B2071`) Net Hand on Each of the Five Histories

Running our exact `M105` Mayer–Vietoris Fox-calculus cochain engine directly on all five closed spaces $X_1(H)$ (and also at $n = 2$) confirms:

| History $H$ | Trace $t$ | Closed-space Betti $(b_0, b_1, b_2, b_3)$ on $X_1(H)$ | Left waves ($b_0 + b_2$) | Right waves ($b_1 + b_3$) | Net hand |
|---|---:|---|---:|---:|---:|
| `LP` | 1 | `(1, 0, 0, 0)` | `1` | `0` | **`+1` (Left)** |
| `L^4 P` | 4 | `(1, 0, 0, 0)` | `1` | `0` | **`+1` (Left)** |
| `(LP)^3` | 4 | `(1, 0, 0, 0)` | `1` | `0` | **`+1` (Left)** |
| `L^6 P` | 6 | `(1, 0, 0, 0)` | `1` | `0` | **`+1` (Left)** |
| `L^2 P L P L P` | 6 | `(1, 0, 0, 0)` | `1` | `0` | **`+1` (Left)** |

- **Is it the same hand on all five?** **YES — exact net hand `+1` (Left) on all five.**
- **Why (invariant reason):** Every $X_1(H)$ is connected and non-orientable with $H^1 = H^2 = H^3 = 0$ over $\mathbb{R}$ (proved algebraically for all odd-swap histories in `M105`/`B2071`, and unaffected by connected sum with a rational homology 3-sphere $L(2k, 1)$ since $H^*(L(2k, 1); \mathbb{R}) \cong H^*(S^3; \mathbb{R})$). Because the sole harmonic form is the constant $0$-form $1 \in H^0$ (even degree $\implies$ Left) and a non-orientable space has no global orientation to reverse, there is **no sign ambiguity** across the five spaces: all five carry the exact same hand `+1`. (Notice, however, that if one instead passes to the orientable double covers $\widetilde{X}_1(H)$, each has Betti `(1, 0, 0, 1)` $\implies$ net hand `0`, and $T$ flips orientation.)

---

## 4. Question 4 — Ways to Tell Level-5 Histories Apart or Call Them the Same (Including Unwelcome Counts)

| Equivalence / Filtering Criterion | Level-5 Count | What falls in each class / kept set | Welcome for "3"? |
|---|---:|---|---|
| Unreduced positive words in $\{L, P\}$ (allowing $P^2$ insertions) | **`∞`** | Infinitely many word spellings per mapping class | Unwelcome |
| Signed traces ($\pm t \in \{\pm 1, \pm 4, \pm 6\}$, keeping $H$ distinct from $-H$ / orientation-reversed trace) | **`10`** | Two signs for each of the `5` unsigned classes | Unwelcome |
| **Canonical topological equivalence:** $\mathrm{GL}(2, \mathbb{Z})$ conjugacy ($= \mathrm{SL}(2, \mathbb{Z})$ conjugacy $=$ homeomorphism of $X_1$, $\widetilde{X}_1$, $M_H$, $\widetilde{M}_{H^2}$ $=$ isotopy of 3-braid link $\widehat{\beta(H^2)}$) | **`5`** | `{LP}`, `{L^4 P}`, `{(LP)^3}`, `{L^6 P}`, `{L^2 P L P L P}` | **Unwelcome** (the most natural count!) |
| Primitive histories only (dropping the 3-fold cover `(LP)^3`) | **`4`** | `LP`, `L^4 P`, `L^6 P`, `L^2 P L P L P` | Unwelcome |
| Histories admitting a Row-8 $\mathbb{Z}_2$ fibre sign (dropping `LP`) | **`4`** | `L^4 P`, `(LP)^3`, `L^6 P`, `L^2 P L P L P` | Unwelcome |
| Distinct $S_4$ cube-turn conjugacy classes | **`4`** | Ord `1` (`(LP)^3`), ord `2` edge (`L^4 P`), ord `3` corner (`LP`), ord `4` face (`L^6 P, L^2 P L P L P`) | Unwelcome |
| Distinct Thurston geometric types of $\widetilde{X}_1$ | **`4`** | $S^3$ (`LP`), $\mathbb{E}^3$ (`(LP)^3`), $\mathbb{H}^2 \times \mathbb{R}$ (`L^2 P L P L P`), reducible (`L^4 P, L^6 P`) | Unwelcome |
| Distinct $H_1^{\text{orb}}(X_1(H), \mathbb{Z})$ isomorphism classes | **`4`** | $\mathbb{Z}_2$, $\mathbb{Z}_2 \oplus \mathbb{Z}_4$, $\mathbb{Z}_2^3$, $\mathbb{Z}_2 \oplus \mathbb{Z}_6$ (`L^6 P` and `L^2 P L P L P` share $\mathbb{Z}_2 \oplus \mathbb{Z}_6$) | Unwelcome |
| **Distinct unsigned traces $t$** ($= H_1(\widetilde{X}_1) =$ link determinant $t^2$) | **`3`** | `{LP}` ($t=1$), `{L^4 P, (LP)^3}` ($t=4$), `{L^6 P, L^2 P L P L P}` ($t=6$) — collapses non-homeomorphic spaces! | Hits `3` (by throwing away topology) |
| **Irreducible closed spaces at $n = 1$** (dropping `L^4 P`, `L^6 P`, **KEEPING non-primitive cover `(LP)^3`**) | **`3`** | `LP` ($S^3$), `(LP)^3` (HW flat), `L^2 P L P L P` (SFS $\mathbb{H}^2 \times \mathbb{R}$) | Hits `3` (asymmetric filter!) |
| Distinct mod-2 cone-circle orbit partitions on $X_1$ | **`3`** | `[3]` (`LP`), `[1, 2]` (`L^4 P, L^6 P, L^2 P L P L P`), `[1, 1, 1]` (`(LP)^3`) | Hits `3` (collapses 3 spaces into 1) |
| **BOTH primitive AND irreducible at $n = 1$** | **`2`** | `LP` and `L^2 P L P L P` only! | **Unwelcome** (most honest filter!) |
| Irreducible at $n = 1$ **AND** admitting a Row-8 fibre sign | **`2`** | `(LP)^3` and `L^2 P L P L P` only! | Unwelcome |
| Seifert-fibered closed spaces $\widetilde{X}_1$ at $n = 1$ | **`2`** | `LP` ($S^3$) and `L^2 P L P L P` ($\operatorname{Seifert}(\mathbb{R}P^2; 3, 3)$); Hantzsche–Wendt is NOT Seifert! | Unwelcome |
| Distinct link-component counts of $\widehat{\beta(H^2)}$ in $S^3$ | **`2`** | `1` component (`LP`) vs `3` components (the other four) | Unwelcome |
| Cube-unturned only ($S_4$ order `1`, `B2058`) | **`1`** | `(LP)^3` only | Unwelcome |
| Own level $N$ / Forms net hand | **`1`** | All five share $N = 5$ and net hand `+1` | Unwelcome |
| Hyperbolic closed spaces $\widetilde{X}_1$ at $n = 1$ | **`0`** | **None!** Zero of the five closed spaces at $T^2 = 1$ are hyperbolic! | Unwelcome |

*(Note on `GL(2, Z)` vs `SL(2, Z)` and reversal: as proved above, $P M \in \mathrm{SL}(2, \mathbb{Z})$ conjugates $M$ to $P M P^{-1}$ for every odd-swap matrix, and all five level-5 compositions are cyclically palindromic, so splitting by `SL(2, Z)` or time-reversal/transpose does NOT increase the count above `5` at level `5` — though at higher levels with non-palindromic words like `L^3 P L^2 P L P`, $M$ and $M^T$ do split into distinct chiral pairs!)*

---

## 5. Question 5 — Strict Accounting and Hardest Critique of *"The Copies of Matter Are the Histories of One Level"*

Suppose somebody proposes replacing Row 9 (*three copies of matter*, costing `1` yes/no + `1` integer `{3}`) with: *"Nobody chooses a single history; all closed odd histories of one level stand at once, and those are the copies of matter."*

### A. What Has to Be Put In (Strict Premise Count)

Even before touching dynamics or couplings, getting `3` copies of matter feeling the **same** forces requires putting in **at least `5` distinct, independent premises** (every one of which is a real choice that could have gone another way):

1. **Superposition / multi-history ontology (`+1` yes/no):** Matter is a direct sum over *multiple* closed odd histories standing simultaneously, rather than a single background history (one 3-manifold).
2. **Fix a single level $N$ AND pick $N = 5$ (`+1` yes/no + `1` level-selection rule):** If *"nobody chooses"*, why not sum over **all** levels $N = 1, 5, 13, 17, \dots$ (infinitely many copies)? Even if restricted to one level, `B2075` does **NOT** force $N = 5$ in $D = 4$: our exact `M109`/`B2075` proof showed that **every odd $N \neq 3$** ($N = 1, 5, 7, 9, 11, 13, \dots$) is anomaly-free in $D = 4$! So selecting $N = 5$ requires either importing *"pick the unique level with the maximum number of traces"* (a brand-new extremality principle!) or importing $N = 5$ by hand.
3. **An asymmetric counting rule to turn `5` into `3` (`+1` yes/no, and a strained one):** The unfiltered count of closed odd histories at level `5` is **`5`**, NOT `3`! To get `3` instead of `5`, `4`, or `2`, one must inject **one of two ugly, asymmetric rules**:
   - *Rule A (keep irreducibles at $n = 1$, KEEP non-primitive covers):* Throw away `L^4 P` and `L^6 P` because their $n = 1$ closures split along a 2-sphere — **yet KEEP `(LP)^3`**, which is just a 3-fold covering of `LP` (not a primitive closed geodesic!). If you consistently reject BOTH reducibles AND proper covers, you get **`2`** copies (`LP` and `L^2 P L P L P`), NOT `3`!
   - *Rule B (count traces, not histories):* Declare that `L^4 P` and `(LP)^3` are "the same copy" (both $t = 4$), and `L^6 P` and `L^2 P L P L P` are "the same copy" (both $t = 6$) — even though `L^4 P` ($L(4,1)\#\overline{L(4,1)}$) and `(LP)^3` (Hantzsche–Wendt) are **non-homeomorphic** 3-manifolds with different $\pi_1$, different $S_4$ turns, different links, and different Thurston geometries!
4. **What has to be true of the forces so every copy feels the SAME ones (`+2` structural premises!):**
   - **(4a) Shared diagonal 4D gauge field (NOT one gauge field per 3-space):** On a disjoint union of $k$ compact internal 3-spaces $\bigsqcup_{i=1}^k X_1(H_i)$, the space of gauge connections is $\mathcal{A}(\bigsqcup_i X_1(H_i)) = \prod_{i=1}^k \mathcal{A}(X_1(H_i))$. By locality, a gauge field living on the total space naturally produces **`k` independent, mutually invisible gauge groups $G_1 \times G_2 \times \cdots \times G_k$** (3 parallel dark sectors, each feeling only its own force!). For all `3` copies of matter to feel the **same** gauge bosons, the 4D gauge connection $A_\mu(x)$ must be forced to be **independent of the history label $i$** — i.e. a single common 4D external base $\mathbb{R}^{3,1}$ carrying ONE diagonal gauge group $G_{\text{diag}} \subset G^k$ to which all $k$ internal spaces are coupled externally!
   - **(4b) Canonical identification of the $\mathbb{Z}/5\mathbb{Z}$ place-indices across non-homeomorphic spaces:** Each history $H_i$ has its own internal $\mathbb{Z}/5\mathbb{Z}$ action on its own $H_1$ / place set; knowing that $|S_i| = 5$ on every history does **not** supply a canonical bijection between the `5` places of `LP`, the `5` places of `(LP)^3`, and the `5` places of `L^2 P L P L P`, nor guarantee that the same $\mathbb{Z}/5\mathbb{Z}$ generator (up to $\operatorname{Aut}(\mathbb{Z}/5\mathbb{Z}) = \mathbb{Z}_4$, which permutes weights $1, 2, 3, 4$!) acts identically on all three. An extra **cross-history gauge-representation alignment** has to be put in so all three copies transform in the *same* (not Frobenius-twisted or permuted) $\mathrm{SU}(5)$ representation!
   - **(4c) Identical 4D gauge coupling normalization despite completely different internal geometries:** In any Kaluza–Klein reduction, the 4D gauge coupling $1/g_i^2$ of a field living on internal space $X_1(H_i)$ scales with $\operatorname{Vol}(X_1(H_i))$ (and its metric/Laplacian normalization). Here the three irreducible spaces don't even share a Thurston geometry: `LP` is **spherical $S^3$**, `(LP)^3` is **flat $\mathbb{E}^3$** (with arbitrary flat scale!), and `L^2 P L P L P` is **$\mathbb{H}^2 \times \mathbb{R}$** (with two independent scale moduli: fiber length and hyperbolic base area!). Even their open-bundle hyperbolic volumes differ by a factor of `3.7` (`2.03` vs `6.09` vs `7.56`). For all three copies to feel the *same* gauge coupling strength (gauge universality), the gauge field cannot be Kaluza–Klein-reduced separately on each $X_1(H_i)$ — it must live strictly on the shared 4D base with a history-independent kinetic term!

**Strict ledger verdict:** Trying to buy Row 9 (`{3}`) from *"all histories of level 5"* is a **NET LOSS**, not a reduction: it trades `1` honest integer `{3}` for **at least `4–6` ad-hoc structural choices** (multi-history direct sum, selecting $N = 5$ by max-trace extremality, an inconsistent filter that drops $n = 1$ reducibles while keeping the cover `(LP)^3`, diagonal gauge-group locking, and cross-history $\mathbb{Z}/5\mathbb{Z}$ alignment).

### B. What Speaks Against It As Hard As Possible (Seven Kill-Shots)

1. **The raw count is `5`, not `3` — and the consistent topological count is `2`:** Without ad-hoc filtering, level `5` has **`5`** closed odd histories (`LP`, `L^4 P`, `(LP)^3`, `L^6 P`, `L^2 P L P L P`). If you filter out BOTH topological degeneracies — reducible connected sums (`L^4 P`, `L^6 P`) AND proper covering repetitions (`(LP)^3`, which is literally `LP` repeated 3 times!) — you are left with **`2`**, not `3`! Getting `3` requires saying *"3-fold covers count as brand-new matter generations, while connected sums don't"* — or else collapsing non-homeomorphic 3-manifolds by trace alone!
2. **Wait — if `(LP)^3` counts as a distinct generation from `LP`, why don't `(LP)^5`, `(LP)^7`, ... count too?!** The ONLY reason `(LP)^5` ($t = 11$, level $125$) and `(LP)^7` ($t = 29$, level $845$) aren't in the list is that they landed at DIFFERENT levels $N$! That reveals how accidental `(LP)^3`'s membership at level `5` is: $(LP)^3$ is a 3-fold cover of `LP` whose level happens to be $\operatorname{odd}(4^2 + 4) = 5 = \operatorname{odd}(1^2 + 4)$ ONLY because $t^2 + 4$ picked up an extra factor of $4$! Treating a 3-fold cover of a history as a second independent family of matter while discarding other odd covers purely by a 2-adic accident is deeply artificial.
3. **Direct clash with Row 8 (fibre sign) and `B2058` (cube unturned):**
   - **Row 8 kills `LP`:** `LP` has $H_1(\widetilde{X}_1) = 0$ and $H_1(X_1) = \mathbb{Z}_2$ (only the base loop $T$), so `LP` admits **NO $\mathbb{Z}_2$ fibre sign**! Requiring a Row-8 fibre sign leaves `4` histories unfiltered, or **`2`** irreducible ones (`(LP)^3` and `L^2 P L P L P`) — destroying the `3`!
   - **`B2058` (cube unturned) kills four of the five:** Only **`(LP)^3`** leaves the cube unturned ($S_4$ order `1`); `LP` turns a corner (order `3`), `L^4 P` turns an edge (order `2`), and `L^6 P`, `L^2 P L P L P` turn a face (order `4`). So *"all histories of level 5"* directly contradicts the cube-unturned condition (`B2058`) on 4 out of 5 histories!
4. **The sphere-splitting exclusion only exists at $n = 1$:** As proved in Section 2, all five open mapping tori $M_H$ are irreducible and hyperbolic, and for every $n \ge 3$ all five closed orbifolds $X_n(H)$ are hyperbolic and irreducible! So throwing away `L^4 P` and `L^6 P` for splitting along a 2-sphere depends sensitively on the $n = 1$ ($T^2 = 1$) closing choice.
5. **No inter-copy mixing / zero Yukawa overlap (three disconnected universes):** If generation 1 lives on $X_1(LP) = \Sigma\mathbb{R}P^2$, generation 2 lives on $X_1((LP)^3) = \mathrm{HW}/T$, and generation 3 lives on $X_1(L^2 P L P L P) = \mathrm{SFS}(\mathbb{R}P^2; 3,3)/T$, those three 3-spaces are **disjoint and non-homeomorphic**! There is no overlap integral $\int_X \psi_i \psi_j \phi$ between wavefunctions living on different 3-manifolds, so the mass/Yukawa matrix is forced to be strictly **diagonal** (zero generation mixing unless you add explicit topology-changing instantons/cobordisms between $S^3$, $\mathrm{HW}$, and $\mathrm{SFS}(\mathbb{R}P^2; 3, 3)$!).
6. **Three incompatible Thurston geometries (`S^3`, `E^3`, `H^2 x R`) — and ZERO hyperbolic closed spaces:** None of the three irreducible spaces even shares a geometric class (`LP` has finite $\pi_1 = 1$, `(LP)^3` is flat $\mathbb{E}^3$, `L^2 P L P L P` is $\mathbb{H}^2 \times \mathbb{R}$). Every internal spectral invariant (Dirac/Hodge-de Rham KK gap, volume, metric moduli) is completely different across the three, breaking universality unless the forces live entirely outside the internal spaces (making the internal spaces mere passive labels!).
7. **Forms (`B2071`) give ZERO reason for multiple histories to carry the same force — and `B2075` doesn't pick $N = 5$:** Every level $N$ gives net hand `+1` on every closed odd history, and in $D = 4$ every $N \neq 3$ is anomaly-free (`B2075`). Nothing in the axioms forces $N = 5$ except retroactively noticing that $N = 5$ is the unique level with `3` traces — which is precisely putting `{3}` back in through a number-theoretic side door!

---

## 6. Pre-Registered Expectations Scorecard (Committed Before Code at `13d08031e`)

| ID | Pre-registered prediction (`13d08031e`) | Actual computed result | Verdict |
|---|---|---|---|
| **E1** | Max `3` traces per level; $N = 5$ (`t ∈ {1, 4, 6}`) strictly unique; infinitely many 2-trace levels via two Pell families | Exact proof + scan $t \le 50{,}000$ confirmed `v_2 ∈ {0, 2, 3}`, max `3`, unique $N = 5$; **minor parenthetical correction:** `53` in our E1 parenthetical list has only `1` trace (`t = 7`), whereas the actual 2-trace sequence is `N = 1, 13, 85, 145, 365, 2813, ...` (`85` has `t ∈ {9, 26}`). | **PASS** (core theorem 100%; minor parenthetical typo `53 -> 85` noted) |
| **E2** | Exact list of `5` level-5 histories (`LP`, `L^4 P`, `(LP)^3`, `L^6 P`, `L^2 P L P L P`); exact sphere splittings of `L^4 P` & `L^6 P` into $L(t,1)\#\overline{L(t,1)}$ with both special points on $S^2$; `LP` = $S^3$/unknot; `(LP)^3` = Hantzsche–Wendt/Borromean rings | All `5` histories, links (including **`8^3_6 = L8a19`** for `L^2 P L P L P`), sphere splittings (`L^4 P`, `L^6 P` $\implies X_1 = L(t,1)\#\Sigma\mathbb{R}P^2$ with both special points on $\widetilde{S}^2$ / in $\Sigma\mathbb{R}P^2$), `LP` = $S^3$, and `(LP)^3` = Hantzsche–Wendt confirmed! **Two honest corrections caught by code:** (1) exact $2O \to S_4$ multiplication shows BOTH `L^6 P` and `L^2 P L P L P` have **$S_4$ order `4` (face quarter-turn)** rather than order `2`; (2) direct SnapPy + cover proof revealed $\widetilde{X}_1(L^2 P L P L P)$ is **NOT hyperbolic** — it is **$\operatorname{Seifert}(\mathbb{R}P^2; (3,1), (3,-1))$ ($e = 0$, geometry $\mathbb{H}^2 \times \mathbb{R}$, 6-fold covered by $\Sigma_2 \times S^1$)**, so **ZERO** of the five closed spaces at $n = 1$ are hyperbolic! | **PARTIAL PASS** (all `5` histories, links, splittings, special points confirmed; two guesses corrected by exact code) |
| **E3** | Forms (`B2071`) give Betti `(1, 0, 0, 0)`, net hand `+1` (Left) on all five histories | Verified directly by `M105` Mayer–Vietoris cochain engine on all `5` histories (at $n = 1$ and $n = 2$). | **PASS** |
| **E4** | Comprehensive equivalence/filter spectrum spanning `1, 2, 3, 4, 5, 10, ∞` | Verified in code, plus sharpened to **`0, 1, 2, 3, 4, 5, 10, ∞`** (`0` hyperbolic at $n = 1$; `4` distinct $S_4$ classes instead of `3`; `GL(2, Z) = SL(2, Z)` proved via $P M \in \mathrm{SL}(2, \mathbb{Z})$). | **PASS** |
| **E5** | Strict count (`+4` to `+6` extra premises) + hard critique of *"copies of matter = histories of one level"* | Strengthened even further by the three-different-geometries (`S^3, E^3, H^2 x R`) discovery and the explicit $X_1 = L(t,1)\#\Sigma\mathbb{R}P^2$ decomposition. | **PASS** |
| **E6** | Blind, strictly `0 of 19`, zero empirical data touched | Strictly observed. | **PASS** |
