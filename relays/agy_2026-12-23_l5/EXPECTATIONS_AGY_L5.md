# EXPECTATIONS_AGY_L5 — Pre-Committed Protocol for M49 / P-891 Blind Level-8 Listening

- **Date:** 2026-12-23
- **Lane / Branch:** `agy` (`agy/cusp-action-2026-11-20`)
- **Assignment:** `M49` (`origin/main`, register row `P-891`), blind pure listening (**0 of 19**, no claim card, data-free).
- **Blindness & Custody Rule:** Neither `B2045` nor `M141` has been read. This file is committed **alone** to git **before** any level-8 Dirac collocation solver is written or executed. No bundle label, cutoff, tolerance, or acceptance criterion below may be altered after running.

---

## 1. Exact Level-8 Group & Irreducible Representation Catalog (Pure Group Theory Only)

Let $\Gamma_{m004} = \langle a, b \mid a w = w b \rangle$ ($w = b a^{-1} b^{-1} a$) be the figure-eight knot complement group in $\mathrm{SL}(2, \mathbb{Z}[\omega])$ ($\omega^2 + \omega + 1 = 0$) with $a = \begin{pmatrix}1 & 1 \\ 0 & 1\end{pmatrix}$, $b = \begin{pmatrix}1 & 0 \\ -\omega & 1\end{pmatrix}$, and longitude $\lambda = b a^{-1} b^{-1} a^2 b^{-1} a^{-1} b = -\begin{pmatrix}1 & 2i\sqrt{3} \\ 0 & 1\end{pmatrix}$ fixing the canonical spin lift `(s_m = +1, s_l = -1)`.

- **$G_{\mathrm{PSL}(8)} = \operatorname{im}(\Gamma_{m004} \to \mathrm{PSL}(2, \mathbb{Z}[\omega]/(8)))$:** exact order **`10,240`** $= 64 \times 160$, `82` conjugacy classes, `82` irreducible representations (`10` from level $\le 4$ + **`72` strictly level-8 irreps** of dimensions `4 [x6]`, `5 [x24]`, `8 [x6]`, `10 [x18]`, `20 [x18]`; $\sum d^2 = 160 + 10,080 = 10,240$).
- **$G_{\mathrm{SL}(8)} = \operatorname{im}(\Gamma_{m004} \to \mathrm{SL}(2, \mathbb{Z}[\omega]/(8)))$:** exact order **`20,480`** $= 64 \times 320$, `164` conjugacy classes, `164` irreducible representations (`20` from level $\le 4$ + **`144` strictly level-8 irreps**; $\sum d^2 = 320 + 20,160 = 20,480$).
- **Exact $\chi_i$-twist bijection:** The abelianization map $\Gamma_{m004} \to \mathbb{Z}/4\mathbb{Z}$ factors through $G_{\mathrm{SL}(8)}$ with $\operatorname{exp}(-I) \equiv 2 \pmod 4$, so tensoring with the 1D character $\chi_i(a) = \chi_i(b) = i$ maps the `82` `PSL` irreps ($\rho(-I) = +I$) bijectively onto the `82` `SL_spin` irreps ($\rho(-I) = -I$).
- **Longitude order at level 8:** $\lambda$ has **order `4`** in both $G_{\mathrm{PSL}(8)}$ and $G_{\mathrm{SL}(8)}$ ($\lambda^2 = a^4 \neq I$, $\lambda^4 = I$), so $\rho(\lambda)$ eigenvalues lie in $\{+1, -1, +i, -i\}$.
- **Exact character-orthogonality verification:** full `164 x 164` Schur orthogonality error `< 1e-9` (measured `1.377e-14`).

### 1.1 Scope of Bundles Evaluated (`1,078` New/Unchecked Bundles -> Complete `1,148`-Bundle `SL(8) x 2T` Census)
- **Block A (`PSL` strictly level 8 x `2T`):** `72 x 7 = 504` bundles (`L8P_d{4,5,8,10,20}_* x {1, 1', 1'', 2, 2', 2'', 3}`).
- **Block B (`SL_spin` strictly level 8 x `2T`):** `72 x 7 = 504` bundles (`L8S_d{4,5,8,10,20}_* x {1, 1', 1'', 2, 2', 2'', 3}`).
- **Calibration Block C (`SL_spin` level 4 x `2T`):** `10 x 7 = 70` bundles (`L4S_d{1,2,5}_* x 2T`), independently cross-checking the `SL(4) \ PSL(4)` half of `B2041`.
- Together with `B2038` (`28` `D_5 x 2T`) and `AGY-L4` (`42` `PSL(4) 5D x 2T`), this covers **100% of all `1,148` irreducible flat bundles** of $G_{\mathrm{SL}(8)} \times 2T$ with **zero bundles skipped**.

### 1.2 Frozen Canonical Table of All `144` Strictly Level-8 Irreps (`72` `PSL` + `72` `SL_spin`) + `10` Level-4 `SL_spin` Irreps

*(Each irrep is uniquely identified by its exact basis-independent character vector across all 164 classes; key traces on `(-I, a, a^2, a^4, lam)`, computed `FS`, complex conjugate `conj`, and amphicheiral mirror `tau: (a->a, b->baB)` image are tabulated below.)*

| # | Irrep ID | Sector | Lvl | Dim | `FS` | `conj` | `tau` | `tr(-I)` | `tr(a)` | `tr(a^2)` | `tr(a^4)` | `tr(lam)` |
|---:|---|---|---:|---:|---:|---|---|---:|---|---:|---:|---|
| 001 | `L8P_d4_01` | `PSL` | 8 | 4 | +0 | `L8P_d4_02` | `L8P_d4_01` | `+4` | `+2i` | `+0` | `+4` | `+0` |
| 002 | `L8P_d4_02` | `PSL` | 8 | 4 | +0 | `L8P_d4_01` | `L8P_d4_02` | `+4` | `-2i` | `+0` | `+4` | `+0` |
| 003 | `L8P_d4_03` | `PSL` | 8 | 4 | +0 | `L8P_d4_04` | `L8P_d4_06` | `+4` | `+0` | `+0` | `-4` | `+0` |
| 004 | `L8P_d4_04` | `PSL` | 8 | 4 | +0 | `L8P_d4_03` | `L8P_d4_05` | `+4` | `+0` | `+0` | `-4` | `+0` |
| 005 | `L8P_d4_05` | `PSL` | 8 | 4 | +0 | `L8P_d4_06` | `L8P_d4_04` | `+4` | `+0` | `+0` | `-4` | `+0` |
| 006 | `L8P_d4_06` | `PSL` | 8 | 4 | +0 | `L8P_d4_05` | `L8P_d4_03` | `+4` | `+0` | `+0` | `-4` | `+0` |
| 007 | `L8P_d5_01` | `PSL` | 8 | 5 | +0 | `L8P_d5_07` | `L8P_d5_01` | `+5` | `+1` | `+1.00+4.00i` | `-3` | `+1` |
| 008 | `L8P_d5_02` | `PSL` | 8 | 5 | +0 | `L8P_d5_08` | `L8P_d5_02` | `+5` | `-1` | `+1.00+4.00i` | `-3` | `+1` |
| 009 | `L8P_d5_03` | `PSL` | 8 | 5 | +0 | `L8P_d5_05` | `L8P_d5_05` | `+5` | `-1` | `+1` | `-3` | `+1.00-4.00i` |
| 010 | `L8P_d5_04` | `PSL` | 8 | 5 | +0 | `L8P_d5_06` | `L8P_d5_06` | `+5` | `+1` | `+1` | `-3` | `+1.00-4.00i` |
| 011 | `L8P_d5_05` | `PSL` | 8 | 5 | +0 | `L8P_d5_03` | `L8P_d5_03` | `+5` | `-1` | `+1` | `-3` | `+1.00+4.00i` |
| 012 | `L8P_d5_06` | `PSL` | 8 | 5 | +0 | `L8P_d5_04` | `L8P_d5_04` | `+5` | `+1` | `+1` | `-3` | `+1.00+4.00i` |
| 013 | `L8P_d5_07` | `PSL` | 8 | 5 | +0 | `L8P_d5_01` | `L8P_d5_07` | `+5` | `+1` | `+1.00-4.00i` | `-3` | `+1` |
| 014 | `L8P_d5_08` | `PSL` | 8 | 5 | +0 | `L8P_d5_02` | `L8P_d5_08` | `+5` | `-1` | `+1.00-4.00i` | `-3` | `+1` |
| 015 | `L8P_d5_09` | `PSL` | 8 | 5 | +0 | `L8P_d5_11` | `L8P_d5_17` | `+5` | `-1i` | `-3.00+2.00i` | `+1` | `+1.00+2.00i` |
| 016 | `L8P_d5_10` | `PSL` | 8 | 5 | +0 | `L8P_d5_12` | `L8P_d5_18` | `+5` | `+1i` | `-3.00+2.00i` | `+1` | `+1.00+2.00i` |
| 017 | `L8P_d5_11` | `PSL` | 8 | 5 | +0 | `L8P_d5_09` | `L8P_d5_19` | `+5` | `+1i` | `-3.00-2.00i` | `+1` | `+1.00-2.00i` |
| 018 | `L8P_d5_12` | `PSL` | 8 | 5 | +0 | `L8P_d5_10` | `L8P_d5_20` | `+5` | `-1i` | `-3.00-2.00i` | `+1` | `+1.00-2.00i` |
| 019 | `L8P_d5_13` | `PSL` | 8 | 5 | +0 | `L8P_d5_15` | `L8P_d5_21` | `+5` | `+1i` | `+1.00+2.00i` | `+1` | `-3.00+2.00i` |
| 020 | `L8P_d5_14` | `PSL` | 8 | 5 | +0 | `L8P_d5_16` | `L8P_d5_22` | `+5` | `-1i` | `+1.00+2.00i` | `+1` | `-3.00+2.00i` |
| 021 | `L8P_d5_15` | `PSL` | 8 | 5 | +0 | `L8P_d5_13` | `L8P_d5_23` | `+5` | `-1i` | `+1.00-2.00i` | `+1` | `-3.00-2.00i` |
| 022 | `L8P_d5_16` | `PSL` | 8 | 5 | +0 | `L8P_d5_14` | `L8P_d5_24` | `+5` | `+1i` | `+1.00-2.00i` | `+1` | `-3.00-2.00i` |
| 023 | `L8P_d5_17` | `PSL` | 8 | 5 | +0 | `L8P_d5_19` | `L8P_d5_09` | `+5` | `-1i` | `-3.00+2.00i` | `+1` | `+1.00-2.00i` |
| 024 | `L8P_d5_18` | `PSL` | 8 | 5 | +0 | `L8P_d5_20` | `L8P_d5_10` | `+5` | `+1i` | `-3.00+2.00i` | `+1` | `+1.00-2.00i` |
| 025 | `L8P_d5_19` | `PSL` | 8 | 5 | +0 | `L8P_d5_17` | `L8P_d5_11` | `+5` | `+1i` | `-3.00-2.00i` | `+1` | `+1.00+2.00i` |
| 026 | `L8P_d5_20` | `PSL` | 8 | 5 | +0 | `L8P_d5_18` | `L8P_d5_12` | `+5` | `-1i` | `-3.00-2.00i` | `+1` | `+1.00+2.00i` |
| 027 | `L8P_d5_21` | `PSL` | 8 | 5 | +0 | `L8P_d5_23` | `L8P_d5_13` | `+5` | `+1i` | `+1.00+2.00i` | `+1` | `-3.00-2.00i` |
| 028 | `L8P_d5_22` | `PSL` | 8 | 5 | +0 | `L8P_d5_24` | `L8P_d5_14` | `+5` | `-1i` | `+1.00+2.00i` | `+1` | `-3.00-2.00i` |
| 029 | `L8P_d5_23` | `PSL` | 8 | 5 | +0 | `L8P_d5_21` | `L8P_d5_15` | `+5` | `-1i` | `+1.00-2.00i` | `+1` | `-3.00+2.00i` |
| 030 | `L8P_d5_24` | `PSL` | 8 | 5 | +0 | `L8P_d5_22` | `L8P_d5_16` | `+5` | `+1i` | `+1.00-2.00i` | `+1` | `-3.00+2.00i` |
| 031 | `L8P_d8_01` | `PSL` | 8 | 8 | +1 | `L8P_d8_01` | `L8P_d8_02` | `+8` | `+0` | `+0` | `+8` | `+0` |
| 032 | `L8P_d8_02` | `PSL` | 8 | 8 | +1 | `L8P_d8_02` | `L8P_d8_01` | `+8` | `+0` | `+0` | `+8` | `+0` |
| 033 | `L8P_d8_03` | `PSL` | 8 | 8 | +1 | `L8P_d8_03` | `L8P_d8_06` | `+8` | `+0` | `+0` | `-8` | `+0` |
| 034 | `L8P_d8_04` | `PSL` | 8 | 8 | +1 | `L8P_d8_04` | `L8P_d8_05` | `+8` | `+0` | `+0` | `-8` | `+0` |
| 035 | `L8P_d8_05` | `PSL` | 8 | 8 | +1 | `L8P_d8_05` | `L8P_d8_04` | `+8` | `+0` | `+0` | `-8` | `+0` |
| 036 | `L8P_d8_06` | `PSL` | 8 | 8 | +1 | `L8P_d8_06` | `L8P_d8_03` | `+8` | `+0` | `+0` | `-8` | `+0` |
| 037 | `L8P_d10_01` | `PSL` | 8 | 10 | +1 | `L8P_d10_01` | `L8P_d10_02` | `+10` | `+0` | `+2` | `-6` | `+2` |
| 038 | `L8P_d10_02` | `PSL` | 8 | 10 | +1 | `L8P_d10_02` | `L8P_d10_01` | `+10` | `+0` | `+2` | `-6` | `+2` |
| 039 | `L8P_d10_03` | `PSL` | 8 | 10 | +1 | `L8P_d10_03` | `L8P_d10_05` | `+10` | `+0` | `-2` | `+2` | `+6` |
| 040 | `L8P_d10_04` | `PSL` | 8 | 10 | +1 | `L8P_d10_04` | `L8P_d10_06` | `+10` | `+0` | `+6` | `+2` | `-2` |
| 041 | `L8P_d10_05` | `PSL` | 8 | 10 | +1 | `L8P_d10_05` | `L8P_d10_03` | `+10` | `+0` | `-2` | `+2` | `+6` |
| 042 | `L8P_d10_06` | `PSL` | 8 | 10 | +1 | `L8P_d10_06` | `L8P_d10_04` | `+10` | `+0` | `+6` | `+2` | `-2` |
| 043 | `L8P_d10_07` | `PSL` | 8 | 10 | +0 | `L8P_d10_09` | `L8P_d10_08` | `+10` | `+0` | `-2.00+4.00i` | `-6` | `-2.00+4.00i` |
| 044 | `L8P_d10_08` | `PSL` | 8 | 10 | +0 | `L8P_d10_10` | `L8P_d10_07` | `+10` | `+0` | `-2.00+4.00i` | `-6` | `-2.00-4.00i` |
| 045 | `L8P_d10_09` | `PSL` | 8 | 10 | +0 | `L8P_d10_07` | `L8P_d10_10` | `+10` | `+0` | `-2.00-4.00i` | `-6` | `-2.00-4.00i` |
| 046 | `L8P_d10_10` | `PSL` | 8 | 10 | +0 | `L8P_d10_08` | `L8P_d10_09` | `+10` | `+0` | `-2.00-4.00i` | `-6` | `-2.00+4.00i` |
| 047 | `L8P_d10_11` | `PSL` | 8 | 10 | +0 | `L8P_d10_12` | `L8P_d10_16` | `+10` | `+0` | `-2` | `+2` | `-2` |
| 048 | `L8P_d10_12` | `PSL` | 8 | 10 | +0 | `L8P_d10_11` | `L8P_d10_15` | `+10` | `+0` | `-2` | `+2` | `-2` |
| 049 | `L8P_d10_13` | `PSL` | 8 | 10 | +0 | `L8P_d10_14` | `L8P_d10_17` | `+10` | `+0` | `+2.00+4.00i` | `+2` | `+2.00+4.00i` |
| 050 | `L8P_d10_14` | `PSL` | 8 | 10 | +0 | `L8P_d10_13` | `L8P_d10_18` | `+10` | `+0` | `+2.00-4.00i` | `+2` | `+2.00-4.00i` |
| 051 | `L8P_d10_15` | `PSL` | 8 | 10 | +0 | `L8P_d10_16` | `L8P_d10_12` | `+10` | `+0` | `-2` | `+2` | `-2` |
| 052 | `L8P_d10_16` | `PSL` | 8 | 10 | +0 | `L8P_d10_15` | `L8P_d10_11` | `+10` | `+0` | `-2` | `+2` | `-2` |
| 053 | `L8P_d10_17` | `PSL` | 8 | 10 | +0 | `L8P_d10_18` | `L8P_d10_13` | `+10` | `+0` | `+2.00+4.00i` | `+2` | `+2.00-4.00i` |
| 054 | `L8P_d10_18` | `PSL` | 8 | 10 | +0 | `L8P_d10_17` | `L8P_d10_14` | `+10` | `+0` | `+2.00-4.00i` | `+2` | `+2.00+4.00i` |
| 055 | `L8P_d20_01` | `PSL` | 8 | 20 | +1 | `L8P_d20_01` | `L8P_d20_03` | `+20` | `-2` | `+0` | `+4` | `+0` |
| 056 | `L8P_d20_02` | `PSL` | 8 | 20 | +1 | `L8P_d20_02` | `L8P_d20_04` | `+20` | `+2` | `+0` | `+4` | `+0` |
| 057 | `L8P_d20_03` | `PSL` | 8 | 20 | +1 | `L8P_d20_03` | `L8P_d20_01` | `+20` | `-2` | `+0` | `+4` | `+0` |
| 058 | `L8P_d20_04` | `PSL` | 8 | 20 | +1 | `L8P_d20_04` | `L8P_d20_02` | `+20` | `+2` | `+0` | `+4` | `+0` |
| 059 | `L8P_d20_05` | `PSL` | 8 | 20 | +1 | `L8P_d20_05` | `L8P_d20_10` | `+20` | `+0` | `+0` | `-4` | `+0` |
| 060 | `L8P_d20_06` | `PSL` | 8 | 20 | +1 | `L8P_d20_06` | `L8P_d20_09` | `+20` | `+0` | `+0` | `-4` | `+0` |
| 061 | `L8P_d20_07` | `PSL` | 8 | 20 | +1 | `L8P_d20_07` | `L8P_d20_12` | `+20` | `+0` | `+0` | `+12` | `+0` |
| 062 | `L8P_d20_08` | `PSL` | 8 | 20 | +1 | `L8P_d20_08` | `L8P_d20_11` | `+20` | `+0` | `+0` | `+12` | `+0` |
| 063 | `L8P_d20_09` | `PSL` | 8 | 20 | +1 | `L8P_d20_09` | `L8P_d20_06` | `+20` | `+0` | `+0` | `-4` | `+0` |
| 064 | `L8P_d20_10` | `PSL` | 8 | 20 | +1 | `L8P_d20_10` | `L8P_d20_05` | `+20` | `+0` | `+0` | `-4` | `+0` |
| 065 | `L8P_d20_11` | `PSL` | 8 | 20 | +1 | `L8P_d20_11` | `L8P_d20_08` | `+20` | `+0` | `+0` | `+12` | `+0` |
| 066 | `L8P_d20_12` | `PSL` | 8 | 20 | +1 | `L8P_d20_12` | `L8P_d20_07` | `+20` | `+0` | `+0` | `+12` | `+0` |
| 067 | `L8P_d20_13` | `PSL` | 8 | 20 | +0 | `L8P_d20_14` | `L8P_d20_13` | `+20` | `+2i` | `+0` | `-12` | `+0` |
| 068 | `L8P_d20_14` | `PSL` | 8 | 20 | +0 | `L8P_d20_13` | `L8P_d20_14` | `+20` | `-2i` | `+0` | `-12` | `+0` |
| 069 | `L8P_d20_15` | `PSL` | 8 | 20 | +0 | `L8P_d20_16` | `L8P_d20_18` | `+20` | `+0` | `+0` | `-4` | `+0` |
| 070 | `L8P_d20_16` | `PSL` | 8 | 20 | +0 | `L8P_d20_15` | `L8P_d20_17` | `+20` | `+0` | `+0` | `-4` | `+0` |
| 071 | `L8P_d20_17` | `PSL` | 8 | 20 | +0 | `L8P_d20_18` | `L8P_d20_16` | `+20` | `+0` | `+0` | `-4` | `+0` |
| 072 | `L8P_d20_18` | `PSL` | 8 | 20 | +0 | `L8P_d20_17` | `L8P_d20_15` | `+20` | `+0` | `+0` | `-4` | `+0` |
| 073 | `L4S_d1_01` | `SL_spin` | 4 | 1 | +0 | `L4S_d1_02` | `L4S_d1_01` | `-1` | `+1i` | `-1` | `+1` | `+1` |
| 074 | `L4S_d1_02` | `SL_spin` | 4 | 1 | +0 | `L4S_d1_01` | `L4S_d1_02` | `-1` | `-1i` | `-1` | `+1` | `+1` |
| 075 | `L4S_d2_01` | `SL_spin` | 4 | 2 | -1 | `L4S_d2_01` | `L4S_d2_02` | `-2` | `+0` | `-2` | `+2` | `+2` |
| 076 | `L4S_d2_02` | `SL_spin` | 4 | 2 | -1 | `L4S_d2_02` | `L4S_d2_01` | `-2` | `+0` | `-2` | `+2` | `+2` |
| 077 | `L4S_d5_01` | `SL_spin` | 4 | 5 | +0 | `L4S_d5_02` | `L4S_d5_03` | `-5` | `-1i` | `-1` | `+5` | `+1` |
| 078 | `L4S_d5_02` | `SL_spin` | 4 | 5 | +0 | `L4S_d5_01` | `L4S_d5_04` | `-5` | `+1i` | `-1` | `+5` | `+1` |
| 079 | `L4S_d5_03` | `SL_spin` | 4 | 5 | +0 | `L4S_d5_04` | `L4S_d5_01` | `-5` | `-1i` | `-1` | `+5` | `+1` |
| 080 | `L4S_d5_04` | `SL_spin` | 4 | 5 | +0 | `L4S_d5_03` | `L4S_d5_02` | `-5` | `+1i` | `-1` | `+5` | `+1` |
| 081 | `L4S_d5_05` | `SL_spin` | 4 | 5 | +0 | `L4S_d5_06` | `L4S_d5_05` | `-5` | `+1i` | `+3` | `+5` | `-3` |
| 082 | `L4S_d5_06` | `SL_spin` | 4 | 5 | +0 | `L4S_d5_05` | `L4S_d5_06` | `-5` | `-1i` | `+3` | `+5` | `-3` |
| 083 | `L8S_d4_01` | `SL_spin` | 8 | 4 | -1 | `L8S_d4_01` | `L8S_d4_01` | `-4` | `-2` | `+0` | `+4` | `+0` |
| 084 | `L8S_d4_02` | `SL_spin` | 8 | 4 | -1 | `L8S_d4_02` | `L8S_d4_02` | `-4` | `+2` | `+0` | `+4` | `+0` |
| 085 | `L8S_d4_03` | `SL_spin` | 8 | 4 | -1 | `L8S_d4_03` | `L8S_d4_06` | `-4` | `+0` | `+0` | `-4` | `+0` |
| 086 | `L8S_d4_04` | `SL_spin` | 8 | 4 | -1 | `L8S_d4_04` | `L8S_d4_05` | `-4` | `+0` | `+0` | `-4` | `+0` |
| 087 | `L8S_d4_05` | `SL_spin` | 8 | 4 | -1 | `L8S_d4_05` | `L8S_d4_04` | `-4` | `+0` | `+0` | `-4` | `+0` |
| 088 | `L8S_d4_06` | `SL_spin` | 8 | 4 | -1 | `L8S_d4_06` | `L8S_d4_03` | `-4` | `+0` | `+0` | `-4` | `+0` |
| 089 | `L8S_d5_01` | `SL_spin` | 8 | 5 | +0 | `L8S_d5_08` | `L8S_d5_01` | `-5` | `-1i` | `-1.00+4.00i` | `-3` | `+1` |
| 090 | `L8S_d5_02` | `SL_spin` | 8 | 5 | +0 | `L8S_d5_07` | `L8S_d5_02` | `-5` | `+1i` | `-1.00+4.00i` | `-3` | `+1` |
| 091 | `L8S_d5_03` | `SL_spin` | 8 | 5 | +0 | `L8S_d5_06` | `L8S_d5_05` | `-5` | `+1i` | `-1` | `-3` | `+1.00-4.00i` |
| 092 | `L8S_d5_04` | `SL_spin` | 8 | 5 | +0 | `L8S_d5_05` | `L8S_d5_06` | `-5` | `-1i` | `-1` | `-3` | `+1.00-4.00i` |
| 093 | `L8S_d5_05` | `SL_spin` | 8 | 5 | +0 | `L8S_d5_04` | `L8S_d5_03` | `-5` | `+1i` | `-1` | `-3` | `+1.00+4.00i` |
| 094 | `L8S_d5_06` | `SL_spin` | 8 | 5 | +0 | `L8S_d5_03` | `L8S_d5_04` | `-5` | `-1i` | `-1` | `-3` | `+1.00+4.00i` |
| 095 | `L8S_d5_07` | `SL_spin` | 8 | 5 | +0 | `L8S_d5_02` | `L8S_d5_07` | `-5` | `-1i` | `-1.00-4.00i` | `-3` | `+1` |
| 096 | `L8S_d5_08` | `SL_spin` | 8 | 5 | +0 | `L8S_d5_01` | `L8S_d5_08` | `-5` | `+1i` | `-1.00-4.00i` | `-3` | `+1` |
| 097 | `L8S_d5_09` | `SL_spin` | 8 | 5 | +0 | `L8S_d5_12` | `L8S_d5_17` | `-5` | `-1` | `-1.00+2.00i` | `+1` | `-3.00-2.00i` |
| 098 | `L8S_d5_10` | `SL_spin` | 8 | 5 | +0 | `L8S_d5_11` | `L8S_d5_18` | `-5` | `+1` | `-1.00+2.00i` | `+1` | `-3.00-2.00i` |
| 099 | `L8S_d5_11` | `SL_spin` | 8 | 5 | +0 | `L8S_d5_10` | `L8S_d5_19` | `-5` | `+1` | `-1.00-2.00i` | `+1` | `-3.00+2.00i` |
| 100 | `L8S_d5_12` | `SL_spin` | 8 | 5 | +0 | `L8S_d5_09` | `L8S_d5_20` | `-5` | `-1` | `-1.00-2.00i` | `+1` | `-3.00+2.00i` |
| 101 | `L8S_d5_13` | `SL_spin` | 8 | 5 | +0 | `L8S_d5_16` | `L8S_d5_21` | `-5` | `+1` | `+3.00+2.00i` | `+1` | `+1.00-2.00i` |
| 102 | `L8S_d5_14` | `SL_spin` | 8 | 5 | +0 | `L8S_d5_15` | `L8S_d5_22` | `-5` | `-1` | `+3.00+2.00i` | `+1` | `+1.00-2.00i` |
| 103 | `L8S_d5_15` | `SL_spin` | 8 | 5 | +0 | `L8S_d5_14` | `L8S_d5_23` | `-5` | `-1` | `+3.00-2.00i` | `+1` | `+1.00+2.00i` |
| 104 | `L8S_d5_16` | `SL_spin` | 8 | 5 | +0 | `L8S_d5_13` | `L8S_d5_24` | `-5` | `+1` | `+3.00-2.00i` | `+1` | `+1.00+2.00i` |
| 105 | `L8S_d5_17` | `SL_spin` | 8 | 5 | +0 | `L8S_d5_20` | `L8S_d5_09` | `-5` | `-1` | `-1.00+2.00i` | `+1` | `-3.00+2.00i` |
| 106 | `L8S_d5_18` | `SL_spin` | 8 | 5 | +0 | `L8S_d5_19` | `L8S_d5_10` | `-5` | `+1` | `-1.00+2.00i` | `+1` | `-3.00+2.00i` |
| 107 | `L8S_d5_19` | `SL_spin` | 8 | 5 | +0 | `L8S_d5_18` | `L8S_d5_11` | `-5` | `+1` | `-1.00-2.00i` | `+1` | `-3.00-2.00i` |
| 108 | `L8S_d5_20` | `SL_spin` | 8 | 5 | +0 | `L8S_d5_17` | `L8S_d5_12` | `-5` | `-1` | `-1.00-2.00i` | `+1` | `-3.00-2.00i` |
| 109 | `L8S_d5_21` | `SL_spin` | 8 | 5 | +0 | `L8S_d5_24` | `L8S_d5_13` | `-5` | `+1` | `+3.00+2.00i` | `+1` | `+1.00+2.00i` |
| 110 | `L8S_d5_22` | `SL_spin` | 8 | 5 | +0 | `L8S_d5_23` | `L8S_d5_14` | `-5` | `-1` | `+3.00+2.00i` | `+1` | `+1.00+2.00i` |
| 111 | `L8S_d5_23` | `SL_spin` | 8 | 5 | +0 | `L8S_d5_22` | `L8S_d5_15` | `-5` | `-1` | `+3.00-2.00i` | `+1` | `+1.00-2.00i` |
| 112 | `L8S_d5_24` | `SL_spin` | 8 | 5 | +0 | `L8S_d5_21` | `L8S_d5_16` | `-5` | `+1` | `+3.00-2.00i` | `+1` | `+1.00-2.00i` |
| 113 | `L8S_d8_01` | `SL_spin` | 8 | 8 | -1 | `L8S_d8_01` | `L8S_d8_02` | `-8` | `+0` | `+0` | `+8` | `+0` |
| 114 | `L8S_d8_02` | `SL_spin` | 8 | 8 | -1 | `L8S_d8_02` | `L8S_d8_01` | `-8` | `+0` | `+0` | `+8` | `+0` |
| 115 | `L8S_d8_03` | `SL_spin` | 8 | 8 | -1 | `L8S_d8_03` | `L8S_d8_06` | `-8` | `+0` | `+0` | `-8` | `+0` |
| 116 | `L8S_d8_04` | `SL_spin` | 8 | 8 | -1 | `L8S_d8_04` | `L8S_d8_05` | `-8` | `+0` | `+0` | `-8` | `+0` |
| 117 | `L8S_d8_05` | `SL_spin` | 8 | 8 | -1 | `L8S_d8_05` | `L8S_d8_04` | `-8` | `+0` | `+0` | `-8` | `+0` |
| 118 | `L8S_d8_06` | `SL_spin` | 8 | 8 | -1 | `L8S_d8_06` | `L8S_d8_03` | `-8` | `+0` | `+0` | `-8` | `+0` |
| 119 | `L8S_d10_01` | `SL_spin` | 8 | 10 | +0 | `L8S_d10_03` | `L8S_d10_02` | `-10` | `+0` | `+2.00+4.00i` | `-6` | `-2.00-4.00i` |
| 120 | `L8S_d10_02` | `SL_spin` | 8 | 10 | +0 | `L8S_d10_04` | `L8S_d10_01` | `-10` | `+0` | `+2.00+4.00i` | `-6` | `-2.00+4.00i` |
| 121 | `L8S_d10_03` | `SL_spin` | 8 | 10 | +0 | `L8S_d10_01` | `L8S_d10_04` | `-10` | `+0` | `+2.00-4.00i` | `-6` | `-2.00+4.00i` |
| 122 | `L8S_d10_04` | `SL_spin` | 8 | 10 | +0 | `L8S_d10_02` | `L8S_d10_03` | `-10` | `+0` | `+2.00-4.00i` | `-6` | `-2.00-4.00i` |
| 123 | `L8S_d10_05` | `SL_spin` | 8 | 10 | +0 | `L8S_d10_06` | `L8S_d10_09` | `-10` | `+0` | `-2.00+4.00i` | `+2` | `+2.00-4.00i` |
| 124 | `L8S_d10_06` | `SL_spin` | 8 | 10 | +0 | `L8S_d10_05` | `L8S_d10_10` | `-10` | `+0` | `-2.00-4.00i` | `+2` | `+2.00+4.00i` |
| 125 | `L8S_d10_07` | `SL_spin` | 8 | 10 | +0 | `L8S_d10_08` | `L8S_d10_12` | `-10` | `+0` | `+2` | `+2` | `-2` |
| 126 | `L8S_d10_08` | `SL_spin` | 8 | 10 | +0 | `L8S_d10_07` | `L8S_d10_11` | `-10` | `+0` | `+2` | `+2` | `-2` |
| 127 | `L8S_d10_09` | `SL_spin` | 8 | 10 | +0 | `L8S_d10_10` | `L8S_d10_05` | `-10` | `+0` | `-2.00+4.00i` | `+2` | `+2.00+4.00i` |
| 128 | `L8S_d10_10` | `SL_spin` | 8 | 10 | +0 | `L8S_d10_09` | `L8S_d10_06` | `-10` | `+0` | `-2.00-4.00i` | `+2` | `+2.00-4.00i` |
| 129 | `L8S_d10_11` | `SL_spin` | 8 | 10 | +0 | `L8S_d10_12` | `L8S_d10_08` | `-10` | `+0` | `+2` | `+2` | `-2` |
| 130 | `L8S_d10_12` | `SL_spin` | 8 | 10 | +0 | `L8S_d10_11` | `L8S_d10_07` | `-10` | `+0` | `+2` | `+2` | `-2` |
| 131 | `L8S_d10_13` | `SL_spin` | 8 | 10 | -1 | `L8S_d10_13` | `L8S_d10_14` | `-10` | `+0` | `-2` | `-6` | `+2` |
| 132 | `L8S_d10_14` | `SL_spin` | 8 | 10 | -1 | `L8S_d10_14` | `L8S_d10_13` | `-10` | `+0` | `-2` | `-6` | `+2` |
| 133 | `L8S_d10_15` | `SL_spin` | 8 | 10 | -1 | `L8S_d10_15` | `L8S_d10_17` | `-10` | `+0` | `-6` | `+2` | `-2` |
| 134 | `L8S_d10_16` | `SL_spin` | 8 | 10 | -1 | `L8S_d10_16` | `L8S_d10_18` | `-10` | `+0` | `+2` | `+2` | `+6` |
| 135 | `L8S_d10_17` | `SL_spin` | 8 | 10 | -1 | `L8S_d10_17` | `L8S_d10_15` | `-10` | `+0` | `-6` | `+2` | `-2` |
| 136 | `L8S_d10_18` | `SL_spin` | 8 | 10 | -1 | `L8S_d10_18` | `L8S_d10_16` | `-10` | `+0` | `+2` | `+2` | `+6` |
| 137 | `L8S_d20_01` | `SL_spin` | 8 | 20 | +0 | `L8S_d20_02` | `L8S_d20_03` | `-20` | `+2i` | `+0` | `+4` | `+0` |
| 138 | `L8S_d20_02` | `SL_spin` | 8 | 20 | +0 | `L8S_d20_01` | `L8S_d20_04` | `-20` | `-2i` | `+0` | `+4` | `+0` |
| 139 | `L8S_d20_03` | `SL_spin` | 8 | 20 | +0 | `L8S_d20_04` | `L8S_d20_01` | `-20` | `+2i` | `+0` | `+4` | `+0` |
| 140 | `L8S_d20_04` | `SL_spin` | 8 | 20 | +0 | `L8S_d20_03` | `L8S_d20_02` | `-20` | `-2i` | `+0` | `+4` | `+0` |
| 141 | `L8S_d20_05` | `SL_spin` | 8 | 20 | +0 | `L8S_d20_06` | `L8S_d20_10` | `-20` | `+0` | `+0` | `-4` | `+0` |
| 142 | `L8S_d20_06` | `SL_spin` | 8 | 20 | +0 | `L8S_d20_05` | `L8S_d20_09` | `-20` | `+0` | `+0` | `-4` | `+0` |
| 143 | `L8S_d20_07` | `SL_spin` | 8 | 20 | +0 | `L8S_d20_08` | `L8S_d20_12` | `-20` | `+0` | `+0` | `+12` | `+0` |
| 144 | `L8S_d20_08` | `SL_spin` | 8 | 20 | +0 | `L8S_d20_07` | `L8S_d20_11` | `-20` | `+0` | `+0` | `+12` | `+0` |
| 145 | `L8S_d20_09` | `SL_spin` | 8 | 20 | +0 | `L8S_d20_10` | `L8S_d20_06` | `-20` | `+0` | `+0` | `-4` | `+0` |
| 146 | `L8S_d20_10` | `SL_spin` | 8 | 20 | +0 | `L8S_d20_09` | `L8S_d20_05` | `-20` | `+0` | `+0` | `-4` | `+0` |
| 147 | `L8S_d20_11` | `SL_spin` | 8 | 20 | +0 | `L8S_d20_12` | `L8S_d20_08` | `-20` | `+0` | `+0` | `+12` | `+0` |
| 148 | `L8S_d20_12` | `SL_spin` | 8 | 20 | +0 | `L8S_d20_11` | `L8S_d20_07` | `-20` | `+0` | `+0` | `+12` | `+0` |
| 149 | `L8S_d20_13` | `SL_spin` | 8 | 20 | -1 | `L8S_d20_13` | `L8S_d20_13` | `-20` | `-2` | `+0` | `-12` | `+0` |
| 150 | `L8S_d20_14` | `SL_spin` | 8 | 20 | -1 | `L8S_d20_14` | `L8S_d20_14` | `-20` | `+2` | `+0` | `-12` | `+0` |
| 151 | `L8S_d20_15` | `SL_spin` | 8 | 20 | -1 | `L8S_d20_15` | `L8S_d20_18` | `-20` | `+0` | `+0` | `-4` | `+0` |
| 152 | `L8S_d20_16` | `SL_spin` | 8 | 20 | -1 | `L8S_d20_16` | `L8S_d20_17` | `-20` | `+0` | `+0` | `-4` | `+0` |
| 153 | `L8S_d20_17` | `SL_spin` | 8 | 20 | -1 | `L8S_d20_17` | `L8S_d20_16` | `-20` | `+0` | `+0` | `-4` | `+0` |
| 154 | `L8S_d20_18` | `SL_spin` | 8 | 20 | -1 | `L8S_d20_18` | `L8S_d20_15` | `-20` | `+0` | `+0` | `-4` | `+0` |

Each of the `154` irreps above is tensored with all `7` irreducible representations of $2T = \mathrm{SL}(2, \mathbb{F}_3)$ (`1, 1', 1'', 2, 2', 2'', 3`; dimensions `1, 1, 1, 2, 2, 2, 3`; computed `FS = +1, 0, 0, -1, 0, 0, +1`), yielding the exact frozen list of **`1,078` bundles** (`504` `L8P` + `504` `L8S` + `70` `L4S`). All `1,078` bundles are searched strictly in the $L^2$-normalizable cuspidal space `|k| > 0` (any `k = 0` cusp-periodic component is non-$L^2$ since $\int_Y^\infty t^2 t^{-3}\,dt = \infty$ and is flagged in the output table).

---

## 2. Frozen Calibration Controls, Three-Stage Collocation Settings & Acceptance Tolerances

### 2.1 Mandatory Calibration Controls (must pass before interpreting level-8 results)
- `CTRL-1` (`1 x 1`, rank `1`): `m = 2`, `sv_1, sv_2 < 1e-6`, `sv_3 > 0.5`.
- `CTRL-2` (`sign x 2`, rank `2`): `m = 1`, `sv_1 < 1e-6`, `sv_2 > 0.5`, all `5` `B2038`/`B2040` squared ratios (`1, 3.211103, 18, 14.165525, 7`) matched to `< 1e-4`.
- `CTRL-3` (`sign x 1`, rank `1`): `m = 0`, `sv_1 > 0.5`.
- `CTRL-4` (`5A+ x 3`, rank `15`, `AGY-L4`): `m = 2`, `sv_1, sv_2 < 1e-3` at Stage 1 (`cut = 10.0`) and `< 1e-6` at Stage 3 (`cut = 15.5`), `sv_3 > 0.5`.
- `CTRL-5` (`5A- x 2`, rank `10`, `AGY-L4`): `m = 1`, `sv_1 < 1e-3` at Stage 1 (`cut = 10.5`) and `< 1e-6` at Stage 3 (`cut = 16.5`), `sv_2 > 0.5`.
- `CTRL-FLOW` (`1 x 1` meridian-turn flow): Richardson-extrapolated $\lim_{x \to 0} \lambda(x)/(2\pi x)$ from $x \in \{0.002, 0.004\}$ turns must reproduce `B2037`'s exact closed form $3\Gamma(1/3)^6 / (8 \cdot 2^{2/3} \pi^3 \mathrm{vol}(m004)) = 1.3873960$ to `< 1e-5` (both signs `+-1.3873960`).
- **Calibration Block C (`70` `L4S x 2T` bundles):** evaluated identically to Blocks A & B; serves as a full live cross-check of the `SL(4) \ PSL(4)` sector.

### 2.2 Frozen Three-Stage Collocation Parameters by Bundle Rank

| Rank bucket | Stage 1 Screening (`Y = 0.74`, Gram $X^H X$ + subset `eigh` top-6) | Stage 2 Confirmation (`Y = 0.70`, R-only QR + SVD) | Stage 3 Certification (`Y = 0.70` & `0.78`, R-only QR + SVD) |
|---|---|---|---|
| `1-5` | `cut = 11.0`, `(6, 22)` | `cut = 13.5`, `(8, 28)` | `cut = 17.5`, `(11, 38)` |
| `8-12` | `cut = 10.5`, `(6, 22)` | `cut = 13.0`, `(8, 28)` | `cut = 16.5`, `(11, 36)` |
| `15-16` | `cut = 10.0`, `(6, 20)` | `cut = 12.5`, `(8, 26)` | `cut = 15.5`, `(10, 34)` |
| `20-24` | `cut = 9.5`, `(5, 18)` | `cut = 12.0`, `(7, 24)` | `cut = 14.5`, `(9, 32)` |
| `30` | `cut = 9.0`, `(5, 18)` | `cut = 11.5`, `(7, 24)` | `cut = 13.5`, `(9, 30)` |
| `40` | `cut = 8.5`, `(5, 16)` | `cut = 10.5`, `(6, 22)` | `cut = 12.5`, `(8, 28)` |
| `60` | `cut = 8.0`, `(4, 16)` | `cut = 10.0`, `(6, 20)` | `cut = 11.5`, `(7, 24)` |

### 2.3 Frozen Zero-Mode Acceptance Criteria
- **Stage 1 promotion trigger:** EVERY bundle with Stage-1 `sv_1 < 0.08` is promoted to Stage 2 & Stage 3. In addition, the `6` lowest non-triggering level-8 bundles (covering distinct rank buckets) are run through Stage 2 as negative confirmations.
- **Zero-mode acceptance (`m >= 1`):** A promoted bundle is certified to carry **`m` zero-energy $L^2$ Dirac waves** iff ALL FOUR conditions hold:
  1. **Stage 1 separation:** `sv_1, ..., sv_m < 1e-2`.
  2. **Stage 1 -> Stage 2 exponential decay:** every `sv_j` (`j <= m`) drops by at least **`3x`** from Stage 1 to Stage 2 and satisfies `sv_j < 5e-4`.
  3. **Stage 3 dual-height convergence:** at BOTH `Y = 0.70` and `Y = 0.78`, every `sv_j` (`j <= m`) satisfies `sv_j < 1e-5` (and `< 1e-6` for rank `<= 24`), while `sv_{m+1} > 0.1` (spectral gap ratio `sv_{m+1} / sv_m > 10^4`).
  4. **Out-of-sample automorphy & PDE:** every extracted mode satisfies $\Psi(g P) = (\mathrm{frame}(g, P) \otimes \rho(g)) \Psi(P)$ for $g \in \{a, A, b, B\}$ on balanced independent interior test points to relative error `< 1e-5`, and 3D hyperbolic Dirac PDE residual `|D Psi| / |Psi| < 1e-10`.
- Any promoted bundle with `sv_1 < 0.08` that fails (1)-(4) is recorded transparently as an unresolved anomaly, never silently dropped or forced. If zero strictly level-8 bundles satisfy (1)-(4), the answer is **`None` (`0` of `1,008`)**.

### 2.4 Frozen Fibre-Flow Protocol (`M49` & `B2037`)
- For every confirmed zero-mode bundle of multiplicity `m`, deform the flat connection by an abelian meridian phase $\rho_x(a) = e^{2\pi i x}\rho(a)$, $\rho_x(b) = e^{2\pi i x}\rho(b)$ (leaving $\rho_x(\lambda) = \rho(\lambda)$ unchanged) at small turns $x_1 = 0.002$ and $x_2 = 0.004$.
- Using exact nonzero-$\lambda$ Bessel collocation modes $e^x K_{1/2 \mp i\lambda}(x)$ (trapezoidal quadrature on $[0, 9]$, step $h = 0.06$), locate all `m` branches $\lambda_k(x)$ near `0` (scanning $\lambda \in [-4\theta, +4\theta]$, widening to $[-10\theta, +10\theta]$ if needed, where $\theta = 2\pi x$), refine each branch minimum via bounded scalar minimization (`xatol = 1e-8`), and compute Richardson-extrapolated fibre flows:
  $$f_k = \frac{4\, r_k(x_1) - r_k(x_2)}{3}, \qquad r_k(x) = \frac{\lambda_k(x)}{2\pi x}.$$
- Report the complete multiset $\{f_1, \dots, f_m\}$ (including signs and any `f_k = 0` modes), raw $r_k(x_1), r_k(x_2)$, and residual singular values at both angles.

### 2.5 Frozen Fourier Coefficient & Basis Convention
For every confirmed zero mode, report its cusp Fourier expansion (same convention as `AGY-L4` §3.4), serialize the explicit generator matrices and orthonormal simultaneous eigenbasis `V` in JSON, and extract basis-independent interior Fourier coefficients (phases included) on unique 1D peripheral eigencomponents whenever present (verified under random Mezzadri Haar unitary basis scrambling in `l5_countercheck.py`).

---

## 3. Pure-Listening Declaration
- **0 of 19.** Strictly data-free; no target comparisons; `B2045` and `M141` unread until push.
- What is expected before running: **nothing**. `None`, any finite count, zero flow, or nonzero flow are equally valid outcomes.
