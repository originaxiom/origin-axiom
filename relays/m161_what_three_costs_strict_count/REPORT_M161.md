# M161 Strict Count — *What Does the Three Cost?* (`B2095` §3a, Plain Theory with One Folded Direction, `P-936`)

- **Seat:** `agy-002` (`P-885` code: `fam3-v1-high-03`)
- **Card:** `M161` (`origin/main` @ `b4505e69d`, `B2095` §1b & §3a, `docs/THE_ARGUMENT.md`, `P-936`, strict)
- **Pre-registration & Verification:**
  - [`EXPECT_M161.md`](./EXPECT_M161.md) committed strictly unread at **`5421d3c4c`** (`SHA-256 7313cf408ea49dca6f0a3e9171de57e681651b2fcdfab13612e5859be452f7ac`) before fetching `b4505e69d` or reading `B2095` §3a or updated `docs/THE_ARGUMENT.md`. All `verification/sealed/` files remain strictly unread.
  - Standalone zero-trust verifier [`m161_audit.py`](./m161_audit.py) and raw transcript [`m161_audit_run.txt`](./m161_audit_run.txt) independently verify the 1-fold $S^1/\mathbb{Z}_2$ derivation spectrum (`16` matter, `65` odd letter-changes, `80` bosonic changes with exact SM irreps), standard 5D Kawamura orbifold fields (`A_mu`, `A_5`, bulk $\mathbf{5}_H$ under $\pm P$, bulk 5D fermions in $\Lambda^{\text{even}}$ and $\Lambda^*$), matter definitions `A/B/C` for both `directions = 3` and `directions = 1`, exact weight-vector `Rule C` vs. `Rule H` scans ($N = 3..10$), and the $S^1/\mathbb{Z}_2$ two-endpoint Wilson-line check. Strictly **`0 of 19`**.

---

## Executive Summary

| Road | Short End (Forces + 3 Families) | Fuller End (+ Light Doublet & EWSB) | vs. Plain 4D (`8+1` / `12+1`) |
|---|---|---|---|
| **Plain 4D $SU(5)$** (`M153`, `M157`) | **`8 + 1` (`three`)** | **`12 + 1` (`three`)** | baseline |
| **1-Fold Minimal (`F-Min`)** — $\Omega^*(S^1/\mathbb{Z}_2) \otimes TS^1 \otimes \Lambda^*$, **no** letter-changes, Kawamura bulk $\mathbf{5}_H$ | **`11 + 1` (`three`)** *(char. fold)* / **`12 + 1`** *(strict fold)* | **`14 + 1`** *(char. fold; `13+1` sign bundled)* / **`15 + 1`** *(strict fold; `14+1` bundled; `+1` no-CCB for $A_5$)* | `+3/+4` short; `+1` to `+3` fuller |
| **1-Fold Derivation (`F-Deriv`, `B2095` §3a)** — full $\Omega^*(S^1/\mathbb{Z}_2) \otimes \Lambda^*$ algebra | **`13 + 1` (`three`)** *(char. fold)* / **`14 + 1`** *(strict fold)* *(+1 strict L5)* | **`14 + 1` (`three`)** *(char. fold)* / **`15 + 1`** *(strict fold)* *(+1 strict L5; `+1` no-CCB)* | `+5/+6` short; `+2/+3` fuller |
| **`B2095` (3D History, `m = 2`)** | **`15 + 0`** *(char. L5)* / **`16 + 0`** *(strict L5)* | **`16 + 0`** *(char. L5)* / **`17 + 0`** *(strict L5; `+1` no-CCB)* | `+7/+8` short; `+4/+5` fuller; **`-1` number** |

- **Key Result (Q1):** Taking the parting (`5 = 3 + 2`) from our `B2095` theorem on one folded direction ($S^1/\mathbb{Z}_2$) makes the plain theory **strictly LONGER** than textbook Plain 4D $SU(5)$ at **both** ends (`+3` to `+6` choices short; `+1` to `+3` fuller) — AND a standard 5D bulk Dirac fermion in $\Lambda^{\text{even}}$ or $\Lambda^*$ **cannot** reproduce `B2095` at `(5, 2, 4)` (`Test 1[1B]`: $\Lambda^{\text{even}}$ has $SU(3)_c^3$ anomaly `24 != 0` and gives `(7, 2, 4)`; $\Lambda^*$ is vector-like under $+P$ and has cubic anomaly `-240` under $(-1)^k P$). To use the theorem at all, the 1-fold theory **must** borrow the odd-graded forms-with-direction structure (`Line 13`).
- **What the `three` costs (Q2):**
  - **Apples-to-apples (`B2095` vs. `F-Deriv`, `B2095` §3a — same `B2085` algebra):** **`11` lines shared** (`12` strict L5). The history puts in **`4` lines** (`L6` two records + tick, `L7` space over surface, `L8` odd + $T^2 = 1$, `L9` $F^3$ / 3 direction-waves) in place of **`2` or `3` lines + `1` whole number (`three`)** (`1` folded direction [1 char. / 2 strict] + `copies & three`). **Net price of eliminating `three`: `+2` choices (charitable fold) or `+1` choice (strict fold) at BOTH ends**, plus `32` more unseen place-scalars (`112` vs `80` ordinary states; `3` colored triplets vs `1`).
  - **Against Minimal 1-Fold (`F-Min`, no letter-changes, Kawamura $\mathbf{5}_H$):** **`+3` to `+4` choices** short, narrowing to **`+1` to `+3` choices** fuller (where `B2095`'s list already contains $H_2$, avoiding $\mathbf{5}_H$ + parity sign), plus `100` unseen scalars (`3` colored triplets) vs. only $A_5$ (`12` states, `0` colored triplets).
  - **Against Plain 4D $SU(5)$ (`8 + 1` / `12 + 1`):** **`+7` choices** short (`+8` strict L5) and **`+4` choices** fuller (`+5` strict L5) to eliminate `three`.
- **Q3 (`sm3`'s two potential lines):**
  - **(a) *"A dimension in which the two hands cancel counts as one"*:** **`0` extra lines** on either list — it is the literal wording of *"without an anomaly"* in Line 4 (whereas requiring a net chiral hand `Rule H` is the extra restriction, and `Test 3` catches that `Rule H` opens **two** infinite families: `(2k, 4, 2)` for all even $N \ge 4$ AND **`(2k+1, 5, 4)` for all odd $N \ge 5$**, extending `B2095` §1b's `(5, 5, 4)`!). However, switching between `Rule H` (in `B2091`) and `Rule C` (in `B2095`) is a genuine definition-choice sensitivity.
  - **(b) *"The letters' own changes are shut out"*:** **YES (`1` load-bearing line)** on **both** `B2095` (already counted as `Line 15` — without it, Line 4 picks `(5,4,4)` and `(7,4,4)`) **and** `F-Deriv` (`Test 2` newly finds that with `directions = 1`, keeping the `65` odd letter-changes kills `(5,2,4)` and selects **`(5,4,4), (6,2,2), (7,4,4)`**!); **NO (`0`)** on `F-Min` and Plain 4D $SU(5)$ (which have no letter-changes).

---

## 1. Question 1 — The Plain Theory with One Folded Direction ($S^1/\mathbb{Z}_2$) to Both Ends

### 1.1 Why a Standard 5D Bulk Fermion Fails (`Test 1[1B]`)
Before counting, `Test 1[1B]` tests whether textbook 5D Kawamura orbifold matter (a bulk 5D Dirac fermion on $S^1/\mathbb{Z}_2$, with no forms-with-direction grading) can use our `B2095` theorem at `(N = 5, m = 2, D = 4)`:
- **Bulk 5D Dirac fermion in $\Lambda^{\text{even}}(\mathbb{C}^5)$** (`B2095` §1b Row 2): $L$ keeps $P = +1$ (`u^c, d^c, e^+, nu_R`) and $R$ keeps $P = -1$ (`Q, L` — **opposite** chirality!). Exact $SU(3)_c^3$ anomaly on $x = (1, 1, -2, 0, 0)$ is **`24 != 0`** (anomalous!). Line 4 instead picks `(5, 0, 4)`, `(5, 4, 2)`, **`(7, 2, 4)`**, and `(7, 4, 2)`.
- **Bulk 5D Dirac fermion in all of $\Lambda^*(\mathbb{C}^5)$:** under uniform $+P$, it has **`0` net chiral states** (vector-like); under graded $(-1)^{|s|} P$, it has **`11` nonzero chiral weights** with cubic anomaly **`-240 != 0`**!

Therefore, **any** 1-fold theory that takes `(N = 5, m = 2, D = 4)` from our `B2095` theorem **must** adopt the odd-graded forms-with-direction structure $\Omega^*(S^1/\mathbb{Z}_2) \otimes TS^1 \otimes \Lambda^*(\mathbb{C}^N)$ (precisely as `B2095` §3a states!). There are then **two** clean realizations to count:

### 1.2 Realization A: 1-Fold Derivation Theory (`F-Deriv`, `B2095` §3a — Full $\Omega^*(S^1/\mathbb{Z}_2) \otimes \Lambda^*$ Algebra)
`Test 1[1A]` verifies every state on $S^1/\mathbb{Z}_2$ ($\Omega^0$ has $T = +1$; $\Omega^1 = dy$ has $T = -1$, odd degree; $\partial_y$ has $T = -1$):
- **Odd place-changes (matter):** **`16` states** (`8` on $\Omega^0 \otimes \partial_y$, `8` on $\Omega^1 \otimes \partial_y$ — exactly `1` whole SM generation).
- **Odd letter-changes:** **`65` states** — **identical** to `B2095` (since $\Omega^0, \Omega^1$ on $S^1$ have the exact same degree-parities and $T$-signs as $\Omega^0, \Omega^3$ on $M^3$!). By `Test 2`, these **must** be shut out (`Line 15`), or `(5, 2, 4)` dies and Line 4 selects `(5, 4, 4), (6, 2, 2), (7, 4, 4)`.
- **Even (ordinary) changes:** **`80` states** = `64` letter-changes (`12` SM gauge + `2` Higgs doublets `(1,2)_{-3}, (1,2)_3` + `50` scalars) + `16` place-changes (`(3,2)_1, (3,1)_{-2}, (3,1)_4, (1,2)_{-3}, (1,1)_{-6}, (1,1)_0` — `1` more doublet + **`1` colored Higgs-partner triplet `(3,1)_{-2}`**!). Total: `12` gauge + `68` scalars (`3` Higgs doublets, `1` colored triplet).
- **Two-endpoint Wilson-line check (`Test 4`):** Allowing $P_1 \neq P_2$ at $y = 0$ and $y = \pi R$ reproduces the exact `B2095` §1a counterexamples **`(N = 7; 0,0,2 / 1,1,1 / 2,0,2) -> unique D = 4`**. So `Line 12` ("no Wilson line along $S^1$") is 100% load-bearing on $S^1/\mathbb{Z}_2$ too!
- **Measure (`Line 14`):** Required so $\mathrm{div} = 0$ cuts $W(N) \to S(N)$, keeping the gauge group $SU(N)$ ($\sum x_i = 0$) rather than $U(N)$ (without $\sum x_i = 0$, `B2095` Theorem 1 fails!).
- **Strict Count of `F-Deriv`:**
  - **Short End:** `11` shared lines (`L1–L5, L10–L15`; `12` strict L5) + `1` folded direction (`1` charitable / `2` strict, splitting `1 compact extra direction S^1` + `folded by y -> -y`, parallel to History `L7 + L8`) + `1` (`copies + three`) = **`13 + 1` (`three`)** char. fold / **`14 + 1` (`three`)** strict fold (`14 + 1` / `15 + 1` strict L5).
  - **Fuller End:** Same `+1` EWSB (`+0` doublet-triplet fine-tuning; optional `+1` no-CCB for the `67` unseen scalars including the `1` colored triplet) = **`14 + 1` (`three`)** char. fold / **`15 + 1` (`three`)** strict fold (`15 + 1` / `16 + 1` strict L5; `+1` no-CCB).

### 1.3 Realization B: Minimal 1-Fold Plain Theory (`F-Min` — No Derivation Algebra, Kawamura Bulk $\mathbf{5}_H$)
If the 1-fold plain theory avoids `B2085`'s letter-changes altogether — declaring matter directly as the odd part of $\Omega^*(S^1/\mathbb{Z}_2) \otimes TS^1 \otimes \Lambda^*(\mathbb{C}^N)$ (`L13-lite`) with $SU(N)$ from `L3` — then `L14` (divergence-free on $W(N)$) and `L15` (shutting out odd letter-changes) are **not needed** (`-2` lines at the short end!):
- **Short End (`F-Min`):** `L1–L5` (`5`, plain single-clause L5) + `1-fold` (`1` char. / `2` strict) + `L10, L11, L12` (`3`) + `L13-lite` (`1`) + `copies + three` (`1 + #3`) = **`11 + 1` (`three`)** char. fold / **`12 + 1` (`three`)** strict fold.
- **Fuller End (`F-Min`, `Test 1[1B]`):** Without letter-changes, there is no Higgs doublet (`A_5` gives only `12` real states `(3,2)_{-5} + (3bar,2)_5`, zero doublets and zero color triplets!). `F-Min` must add:
  1. `+1`: Bulk 5D Higgs scalar $\mathbf{5}_H$ on $S^1/\mathbb{Z}_2$ (Kawamura),
  2. `+1`: Its orbifold parity sign **$-P$** (refusable alone: `Test 1[1B]` shows $+P$ keeps ONLY the color triplet `(3,1)_{-2}` and kills the doublet!),
  3. `+1`: EWSB ($m_H^2 < 0$),
  *(+0 fine-tuning — geometric doublet-triplet splitting! + optional `+1` no-CCB for $A_5$ `(3,2)` zero modes).*
  Total: **`14 + 1` (`three`)** char. fold (`13 + 1` if $\mathbf{5}_H$ sign is bundled with $\mathbf{5}_H$) / **`15 + 1` (`three`)** strict fold (`14 + 1` bundled).

**Key Takeaway on Q1:** In **both** realizations, taking the parting from the `B2095` theorem on a folded circle costs **more** choices than Plain 4D $SU(5)$ (`8 + 1` short / `12 + 1` fuller) at both ends!

---

## 2. Question 2 — Line by Line Beside `B2095`: *What Does the Three Cost?*

Comparing `docs/THE_ARGUMENT.md` (`B2095`, `15 + 0` short / `16 + 0` fuller, char. L5) line by line against **both** 1-fold realizations:

| `B2095` Line | Shared with `F-Deriv` (`B2095` §3a)? | Shared with `F-Min` (no letter-changes)? | Notes |
|---|---|---|---|
| **1–4.** Further dims + spin; letters; force $SU(N)$; Line 4 (`exactly one D`) | **SHARED (`4`)** | **SHARED (`4`)** | Identical theorem `#(D)=(N-3)/2+max(0,k-1)` |
| **5.** On one list, each once (`1` char. / `2` strict) | **SHARED (`1`/`2`)** | **SHARED (`1`)** | Plain `F-Min` uses single-clause *"nothing else"* |
| **6.** Two records + tick is an act | **HISTORY ONLY** | **HISTORY ONLY** | Replaced by `S^1/Z_2` + `copies & three` |
| **7.** Closed history is a space over a surface (3D) | **HISTORY ONLY** | **HISTORY ONLY** | Replaced by 1D circle `S^1` |
| **8.** Odd exchanges & $T^2 = 1$ (no axis) | **HISTORY ONLY** | **HISTORY ONLY** | Replaced by fold `y -> -y` (`T^2 = 1`) |
| **9.** Just three direction-waves stand (`F^3`, not single tick) | **HISTORY ONLY** | **HISTORY ONLY** | Buys `3` instead of `copies + three` |
| **10.** Turn does something to letters | **SHARED (`1`)** | **SHARED (`1`)** | Kills `m = 0` (`B2082`) |
| **11.** Turn is one of force's own moves ($SU(N)$) | **SHARED (`1`)** | **SHARED (`1`)** | Kills `(N=4, m=1/3, D=2)` |
| **12.** Nothing else a special point feels acts on letters | **SHARED (`1`)** | **SHARED (`1`)** | Kills `N = 7 -> D = 4` (`Test 4`) |
| **13.** Matter = odd changes of places | **SHARED (`1`)** | **SHARED (`1`, `L13-lite`)** | Required by `Test 1[1B]` & `Test 2` |
| **14.** Measure stands up to a sign ($\mathrm{div} = 0$) | **SHARED (`1`)** | **HISTORY ONLY** | Needed whenever $W(N) \to S(N)$ is used |
| **15.** Whole sort / shut out `65` odd letter-changes | **SHARED (`1`)** | **HISTORY ONLY** | Required on `F-Deriv` (`Test 2`), absent on `F-Min` |
| *1-Fold only:* One folded direction (`S^1/Z_2`) | `1` char. / `2` strict | `1` char. / `2` strict | Replaces `L6–L9` (`4` lines) |
| *1-Fold only:* Copies of matter, and **`three`** of them | `1 + #3` | `1 + #3` | Eliminated by `B2095` |
| *Fuller end:* EWSB (+ Kawamura $\mathbf{5}_H$ & sign on `F-Min`) | **SHARED (`+1`)** | `+3` (`+2` sign bundled) | `B2095` & `F-Deriv` already have $H_2$ on list |

### Exact Price of the `three` (`B2095` minus 1-Fold)
1. **Beside `F-Deriv` (`B2095` §3a — exact apples-to-apples, `11` lines shared):**
   - **History adds:** `4` lines (`L6, L7, L8, L9`).
   - **Goes out for them:** `1` folded direction (`1` char. / `2` strict) + `copies & three` (`1` line + `1` whole number `three`).
   - **Net cost of `three`:** **`+2` choices (charitable fold) or `+1` choice (strict fold) to eliminate the single whole number `three`**, at **BOTH** the short end (`15+0` vs `13+1`/`14+1`) and the fuller end (`16+0` vs `14+1`/`15+1`), **plus `32` extra unseen place-scalars** (`112` vs `80` ordinary states; `3` colored triplets vs `1`).
2. **Beside `F-Min` (no derivation algebra, Kawamura $\mathbf{5}_H$, `9` lines shared):**
   - **Net cost of `three`:** **`+3` to `+4` choices** at the short end (`15+0` vs `11+1`/`12+1`), narrowing to **`+1` to `+3` choices** at the fuller end (`16+0` vs `13+1`–`15+1`), **plus `100` unseen scalars (`3` colored triplets)** vs. only `A_5` (`12` states, `0` colored triplets).
3. **Beside Plain 4D $SU(5)$ (`8 + 1` / `12 + 1`, `5` lines shared):**
   - **Net cost of `three`:** **`+7` choices** short (`+8` strict L5) and **`+4` choices** fuller (`+5` strict L5), because Plain 4D pays only `2` lines for the split instead of the 1-fold theorem's `5`–`8` lines.

---

## 3. Question 3 — Two Specific Lines Flagged by `sm3`

### 3.1 *"That a dimension in which the two hands cancel counts as one"* (`Test 3`)
- **Are these a line on either list?** **NO (`0` extra lines on both lists)** — strictly inside Line 4, *"without an anomaly"* literally means the anomaly polynomial vanishes, which holds for vector-like (cancelling-hand) dimensions (`Rule C`). Requiring a non-vanishing **net chiral hand** (`Rule H`) is the *extra* restriction — and `Test 3` (using exact $SU(N)$ weight vectors to eliminate any integer-hash collision!) proves what happens if you impose `Rule H`:
  - **Under `Rule C` (literal *"no anomaly"*):**
    - $SU(N)$ turns (`m` even): **`(5, 0, 4)` and `(5, 2, 4)`** — UNIQUE!
    - Non-$SU(N)$ turns (`m` odd): **`(4, 1, 2)` and `(4, 3, 2)`**.
  - **Under `Rule H` (requiring a net chiral hand — excluding cancelling dimensions):**
    - $SU(N)$ turns (`m` even): `(5, 0, 4), (5, 2, 4)` **PLUS `(2k, 4, 2)` for EVERY even $N = 2k \ge 4$** (`(4,4,2), (6,4,2), (8,4,2), (10,4,2), ...`)!
    - Non-$SU(N)$ turns (`m` odd): `(4, 1, 2), (4, 3, 2)` **PLUS `(2k+1, 5, 4)` for EVERY odd $N = 2k+1 \ge 5$** (`(5,5,4), (7,5,4), (9,5,4), ...`)! *(Note: `B2095` §1b only mentioned `(5, 5, 4)` — `Test 3` proves that **every** odd $N \ge 5$ with $m = 5$ passes uniquely in $D = 4$ under `Rule H`, because both terms are odd and start at degrees $N \ge 5$ and $m = 5$, killing $D = 8$ while leaving $D = 4$ chiral and $D \equiv 2 \pmod 4$ vector-like!)*
- **Hostile caveat (definition-choice sensitivity):** While `Rule C` adds `0` lines beyond Line 4's literal words (and affects `B2095` and 1-Fold identically, `0` net difference), `B2091` (`m = 5`) **switched to `Rule H`** (which we charged as `+1` in `M159`), whereas `B2095` (`m = 2`) **requires `Rule C`**. Refusing `Rule C` in favor of `Rule H` breaks `B2095` into two infinite families — underscoring `sm2`'s point that Line 4's exact wording is selected by what it yields.

### 3.2 *"That the letters' own changes are shut out (`sm3`)"* (`Test 2`)
- **On `B2095` (History):** **YES — `1` load-bearing line, ALREADY COUNTED as `Line 15`** on `docs/THE_ARGUMENT.md` (not a new `+1` above `15`/`16`). `Test 2` independently confirms `B2095` §1b Row 3: keeping all odd changes (places + `65` odd letter-changes) destroys `(5, 2, 4)` and makes Line 4 pick **`(5, 4, 4)` (`4 + 1`) and `(7, 4, 4)`**.
- **On 1-Fold Derivation Theory (`F-Deriv`, `B2095` §3a):** **YES — `1` load-bearing line here TOO** (exact counterpart of `Line 15`!). `Test 1[1A]` proves the exact same `65` odd letter-changes survive on $S^1/\mathbb{Z}_2$, and `Test 2` (running `what = C` with `directions = 1`) newly finds that keeping them kills `(5, 2, 4)` and makes Line 4 pick **`(5, 4, 4)`, `(6, 2, 2)`, and `(7, 4, 4)`**!
- **On Minimal 1-Fold (`F-Min`) and Plain 4D $SU(5)$:** **NO (`0`)** — neither contains letter-changes in the first place.

---

## 4. Question 4 — In One Sentence

**Relative to the same derivation algebra on a single folded direction (`B2095` §3a), the three-dimensional closed history adds nothing to the gauge split or four dimensions and buys only the number `three` (three families instead of one with `three` put in) at a direct price of `+1` to `+2` extra choices and `32` extra unseen scalars (`+3` to `+4` choices short / `+1` to `+3` fuller against a minimal 1-fold Kawamura theory without letter-changes, and `+7` short / `+4` fuller against plain 4D $SU(5)$).**

0 of 19.
