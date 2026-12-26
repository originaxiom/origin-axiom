# Cards M178 & M176 (Strict): Audit of `B2116`, `B2119`, & Strict Count of `docs/THE_ARGUMENT.md`

**Seat:** `agy-002` (`fam3-v1-high-03`, branch `agy-002/verify`)  
**Date:** 2026-12-26  
**Baseline:** `origin/main @ 0bb8228b3` (`docs/THE_ARGUMENT.md`, `B2116`, `B2119`)  
**Pre-Registration (Strictly Unread):** `relays/m178_b2116_b2119_argument_audit/EXPECT_M178.md` (committed at `f8482c8d0` before reading `B2116`, `B2119`, or the updated `THE_ARGUMENT.md`)  
**Producer Script & Output:** `relays/m178_b2116_b2119_argument_audit/m178_b2116_b2119_audit.py` → `m178_run.txt` (explicit `Cl(1, D+2)` charge-conjugation & turn-invariance for `D = 2,4,6,8,10`, Haar err $\le 7.65 \times 10^{-16}$, exact `Fraction` polynomial expansion)  
**Cold-Room Zero-Trust Referee:** `relays/m178_b2116_b2119_argument_audit/referee_audit_m178.py` → `referee_audit_m178_run.txt` (**0 violations**, zero imports from producer; disjoint `Spin(1, D-1)` $\times$ `Spin(2N)` Frobenius–Schur reality + brute-force $2^N$ subset anomaly sums + global $\mathrm{SU}(2)$ doublet parity check)  
**Data Policy:** Strictly **0 of 19** (letters and pure numbers only; zero empirical numbers anywhere).

---

## Executive Verdict (`M178` Q1–Q3 & `M176` Q1–Q3)

1. **Q1 (`B2116` & `B2119`):** **BOTH CONFIRMED 100% EXACT** across two completely disjoint proofs (odd-dimensional `Cl(1, D+2)` pairing vs. even-dimensional `Spin(1, D-1) × Spin(2N)` Frobenius–Schur reality + brute-force $2^N$ subset sums).
   - **Self-conjugate field (all products, own opposite):** exists & is chiral + anomaly-free iff $D \le 2N - 6$ AND ($4 \mid D$ with $N$ odd, OR $D \equiv 2N - 6 \pmod 8$ with $N$ even). Thus:
     - For every even $D \ge 2$, the fewest letters are **$N_{\min}(D) = D/2 + 3$** (`B2119` Theorem 1).
     - For every $N \ge 4$, the most even dimensions are **$D_{\max}(N) = 2N - 6$** (`B2119` Theorem 2).
     - "Uniquely one even $D$" has **three** answers: **`(4, 2)`, `(5, 4)`, `(6, 6)`** (`B2116`).
   - **Even-half field (Line 11, $\Lambda^{\text{even}}$ alone):** passes iff $4 \mid D$, $N$ odd, and $D \le 2N - 6$; "uniquely one even $D$" has **one** answer: **`(5, 4)` alone** (`B2116`).
   - **Bonus closure of `B2119`'s open global-anomaly footnote:** For `(4, 2)`, `(5, 4)`, and `(6, 6)`, $\pi_D(\mathrm{SU}(N)) = 0$ (all lie in the stable range $2N > D$ where $\pi_{2k} = 0$), and embedded $\mathrm{SU}(2) \subset \mathrm{SU}(N)$ doublet counts in $\Lambda^{\text{even}}(\mathbb{C}^N)$ are `4, 8, 16` (all even, and matched by $\Lambda^{\text{odd}}$ in `D = 2, 6`), so no global gauge or gravitational anomaly arises for `(4, 2)` or `(6, 6)` either.
2. **Q2 (Strict count of `docs/THE_ARGUMENT.md` at `0bb8228b3` by our `M163`/`M165` rules):**
   - **History page as written:** **`14` lines + `1` whole number (`five`)** bundled (`M163` style, with `three` as a word in L10), or **`18` lines + `1` whole number (`five`)** strictly split (`M157`/`M165` Merger Rule: splitting `L3`, `L4b`, `L7b`, `L8b`), dropping to **`17 + 1`** once the vacuous `"as many as can be"` (`L4b`) is removed at `N = 5`.
   - **Plain 4D $\mathrm{SU}(5)$ by the exact same rules:** **`9` lines + `2` whole numbers (`five`, `three`)** bundled, or **`11 + 2`** strictly split (`10 + 2` without `L4b`).
   - **Gap (strictly invariant under shared splits `L3`, `L4b`):** the history puts in **`+5` more lines bundled / `+7` more lines strictly split** than the plain theory, puts in **`five` openly on both sides**, and saves `three` only as a numeral by encoding it as the word *direction*.
   - **Is *"as many as can be"* a choice of its own?** **YES** on the general-$N$ family (`+1` strict line: at $N = 7$ refusing it yields `(7, 4)` instead of `(7, 8)`; at $N = 8$, `(8, 2)` instead of `(8, 10)`). **HOWEVER, at $N = 5$ specifically it is VACUOUS**: by `B2116`, $D = 4$ is already the **unique** even $D \ge 2$ for $N = 5$! Dropping *"as many as can be"* at $N = 5$ shortens BOTH lists symmetrically by `1` strict choice (`M176` Q3).
   - **Answers to `M176`'s added-word & merger questions:**
     - *Is Line 12 in Line 3?* Textually YES because `"at the special points as well"` was inserted into Line 3 — **which is an unfair merger into the shared block** (Plain 4D has no special points!). Remove `"at the special points as well"` from Line 3 and keep Line 12 as a separate history-only choice (`+1` to history, `0` to Plain 4D).
     - *`"that stand still"` (Line 7):* **`+1` strict choice** (refusing it gives a distinct world with massless radion moduli / runaway, `B2080`).
     - *`"and its sums vanish"` (Line 4):* **`0` extra choices** (quantum consistency condition required implicitly on both sides).
     - *`"which the turn takes over like one"` (Line 10):* **`0` extra choices** (definition of tangent vector $TM_3$ rather than a trivial 3-label).
     - *Is there a shorter list now (`M176` Q3)?* Drop vacuous `"as many as can be"` from Line 4 (at `N = 5`), delete duplicate `"at the special points as well"` from Line 3, and move Line 11 to the shared block. Inside the history road, no further line drops without abandoning the discrete tick/record origin (`L6`).
3. **Q3 (`M178`): Which list should have Line 11?** **The FIRST (shared) list** (*"Six that the plain theory puts in as well"*), because Line 11 now literally states *"Matter holds the products of an even number of letters"* ($\Lambda^{\text{even}}$), which is 100% identical to Plain 4D $\mathrm{SU}(5)$. Keeping it under *"Seven that only the history puts in"* is now inaccurate.

---

## 1. Complete Verification of `B2116` & `B2119` (`Q1`)

### 1.1 Reality Condition (`B2116` Theorem 1)
Verified by TWO disjoint matrix constructions:
1. **Producer (`Cl(1, D+2)` in $D + 3 = 5, 7, 9, 11, 13$ dimensions, Haar err $\le 7.65 \times 10^{-16}$):**
   - `sym(C G_mu)` has period 8: `(-1, -1, +1, +1)` for `D mod 8 = (2, 4, 6, 0)`.
   - Turn invariance `T^T (C G_mu) T = sign_T * (C G_mu)` has `sign_T = +1` for `D = 2, 6 (mod 8)` and `-1` for `D = 4, 0 (mod 8)`.
   - Pairing with antisymmetric own-spin $\epsilon$ (`-1`) and exterior-algebra wedge pairing $P$ on $\Lambda^\bullet(\mathbb{C}^N)$ (forced symmetry `(-1)^{N/2}` for even $N$, either `±1` for odd $N$; turn sign `(-1)^N` if all turned, `+1` if none turned) reproduces `B2116` Theorem 1 identically.
2. **Referee (`Spin(1, D-1)` $\times$ `Spin(2N)` Frobenius–Schur reality directly in even $D$):**
   - `Spin(1, D-1)` Weyl $S_+$ reality: `(real, complex, pseudoreal, complex)` for `D mod 8 = (2, 4, 6, 0)`.
   - `Spin(2N)` half-spinor $\Lambda^{\text{even}}(\mathbb{C}^N)$ reality: `(real, complex, pseudoreal, complex)` for `N mod 4 = (0, 1, 2, 3)`.
   - Total self-conjugate field $(S_+, \Lambda^{\text{even}}) \oplus (S_-, \Lambda^{\text{odd}})$ is real iff `reality(S_+) == reality(Lambda^even)`, identically matching `B2116` Theorem 1!

### 1.2 Exact Perturbative Anomaly Proof & Complete `(N, D)` Table (`B2116` Thm 2 & `B2119` Thms 1–2)
Because $\sum_{a=1}^N x_a = 0$,
$$\operatorname{ch}(\Lambda^{\text{even}}) - \operatorname{ch}(\Lambda^{\text{odd}}) = \prod_{a=1}^N (1 - e^{x_a}) = (-1)^N \prod_{a=1}^N \left(2\sinh\frac{x_a}{2}\right),$$
whose Taylor expansion has **only** degrees $N, N+2, N+4, \dots$, every coefficient being strictly positive (times $(-1)^N$). Since reality forces $p = D/2 + 1 \equiv N \pmod 2$ for every allowed pair $(N, D)$, every degree $p \ge N$ is guaranteed to land on the non-zero even-step series (never accidentally vanishing at higher $D$!), while every degree $p < N$ vanishes identically (along with all mixed and pure gravitational anomalies). Hence all anomalies vanish iff $D/2 + 1 < N \iff D \le 2N - 6 \iff N \ge D/2 + 3$!

| $N$ | Self-Conj Passing Even $D \le 14$ | $\max D$ (`2N - 6`) | Even-Half Passing Even $D \le 14$ |
|---:|---|---:|---|
| `2, 3` | `[]` | — | `[]` |
| `4` | **`[2]`** | `2` | `[]` |
| **`5`** | **`[4]`** *(unique!)* | **`4`** | **`[4]`** *(unique!)* |
| `6` | **`[6]`** | `6` | `[]` |
| `7` | `[4, 8]` | `8` | `[4, 8]` |
| `8` | `[2, 10]` | `10` | `[]` |
| `9` | `[4, 8, 12]` | `12` | `[4, 8, 12]` |
| `10` | `[6, 14]` | `14` | `[]` |

---

## 2. Strict Count of `docs/THE_ARGUMENT.md` (`0bb8228b3`) by `M163`/`M165` Rules (`Q2` & `Q3`)

| Block | Line(s) | Bundled (`M163`) | Strict (`M157`/`M165`) | Plain 4D (`Bundled` / `Strict`) | Notes |
|---|---|---:|---:|---:|---|
| **Shared** | `L1` (further dims + spin) | `1` | `1` | `1 / 1` | Shared |
| **Shared** | `L2` (anticommuting letters, $\mathbb{C}$) | `1` | `1` | `1 / 1` | Shared |
| **Shared** | `L3` (one force, does not count them) | `1` | `2` | `1 / 2` | `U(N)` vs anomaly-free `SU(N)` (`M165`); remove `"at the special points"` back to `L12`! |
| **Shared** | `L4` (`five` letters + `maximal` even $D$) | `1 + [5]` | `2 + [5]` *(or `1 + [5]`)* | `1 + [5] / 2 + [5]` *(or `1 + [5]`)* | `"sums vanish"` = `0` (consistency); `"as many as can be"` = `+1` strict on general $N$, **vacuous at `N=5`**! |
| **Shared** | `L5` (nothing else) | `1` | `1` | `1 / 1` | Shared |
| **Shared** | **`L11` (even half $\Lambda^{\text{even}}$ — MOVED HERE!)** | `1` | `1` | `1 / 1` | **Belongs on First List (`M178` Q3)** |
| **History-only** | `L6` (two records, tick = add+exch) | `1` | `1` | `0 / 0` | History-only |
| **History-only** | `L7` (3-space + lengths stand still) | `1` | `2` | `0 / 0` | `"that stand still"` = `+1` strict (freezes moduli, `B2080`) |
| **History-only** | `L8` (odd exchanges + $T^2 = 1$) | `1` | `2` | `0 / 0` | `M165` split (`odd` vs `T^2=1`) |
| **History-only** | `L9` (own spin of history) | `1` | `1` | `0 / 0` | History-only |
| **History-only** | `L10` (direction of history, `T=-1`) | `1` *(word `3`)* | `1` *(word `3`)* | `0 / 0` | `"which the turn takes over like one"` = `0` (definition of tangent vector) |
| **History-only** | `L12` (nothing tells letters apart at pts) | `1` | `1` | `0 / 0` | History-only (do not hide inside shared `L3`!) |
| **Plain-only** | Copies (`three` copies) | `0` | `0` | `1 + [3] / 1 + [3]` | Plain 4D only |
| **Parting** | `L13, L14` (sign + `two, not four`) | `2` | `2` | `2 / 2` | Matches Plain 4D `24`-VEV + `3+2` |
| **TOTAL** | **All lines + explicit whole numbers** | **`14 + 1`** *(+ word `3`)* | **`18 + 1`** *(`17 + 1` w/o `L4b`)* | **`9 + 2`** / **`11 + 2`** *(`10 + 2` w/o `L4b`)* | **Gap = `+5` bundled / `+7` strict** (invariant under `L3`, `L4b` splits!) |
