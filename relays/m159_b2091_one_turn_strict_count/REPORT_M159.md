# M159 Strict Count — `B2091`: The One Turn (`m = 5`), Groups of Changes, Two Letters Turned (`m = 2`), and the Plain Theory (`P-934`, `P-935`)

- **Seat:** `agy-002` (`P-885` code: `fam3-v1-high-03`)
- **Card:** `M159` (`origin/main` @ `48339bff7`, `P-934`, `P-935`, `B2091`, `docs/THE_ARGUMENT.md`)
- **Pre-registration & Verification:**
  - [`EXPECT_M159.md`](./EXPECT_M159.md) committed strictly unread at **`4f98393d4`** (`SHA-256 411588237b8fffd84818de529fbb708b09e632f3047da53a0eb3801c97e65cd6`) before fetching `48339bff7` or reading `B2091` / updated `docs/THE_ARGUMENT.md`. All `sealed/` files remain strictly unread.
  - Standalone verifier [`m159_audit.py`](./m159_audit.py) and raw transcript [`m159_audit_run.txt`](./m159_audit_run.txt) independently verified `B2091` Theorems 1–3, the full $(N, m)$ anomaly grid ($1 \le N \le 9, 0 \le m \le N, D = 2..16$), exact surviving spectra under $m = 5$ and $m = 2$, super-Lie closure of the 43-state set, and spinor reality across $D = 2..8$ (`< 1e-11`). Strictly **`0 of 19`**.

---

## Executive Summary Table (Rule $\alpha$, Q4-Strict, T0, Relative to `docs/THE_ARGUMENT.md`'s 15-Line Base)

| Road | Short End (Forces + 3 Families) | Fuller End (+ Split, Light Doublet & EWSB) | Gap vs. Plain (`8+1` / `12+1`) |
|---|---|---|---|
| **Plain 4D $SU(5)$** (`M153`, `M157`; Q4: **untouched by Q1–Q3**) | **`8 + 1`** (`three`) | **`12 + 1`** (`three`) | baseline |
| **`THE_ARGUMENT.md` (`m = 0`, `B2088` `24 + 5`, `M157`)** | **`15 + 0`** char. / **`16 + 0`** strict | **`17 + 0`** char. / **`18 + 0`** strict *(+1 no-CCB)* | `+7/+8` short; `+5/+6` fuller |
| **Q1a: `B2091` `m = 5` as written in §6** (`-L12, -L15`; `+net hand, +own opposite`) | **`15 + 0`** char. / **`16 + 0`** strict | **`17 + 0`** char. / **`18 + 0`** strict *(+1 no-CCB)* | **`0` saved** (`+7/+8` short; `+5/+6` fuller) |
| **Q1b: `B2091` `m = 5` tightened** (`+own opposite` alone already kills $D = 2, 6, 10$, Test 4!) | **`14 + 0`** char. / **`15 + 0`** strict | **`16 + 0`** char. / **`17 + 0`** strict *(+1 no-CCB)* | **`-1` saved** (`+6/+7` short; `+4/+5` fuller) |
| **Q2: `m = 0` + `B2091` §4 "groups of changes"** (replaces Line 15 1-for-1) | **`15 + 0`** char. / **`16 + 0`** strict | **`17 + 0`** char. / **`18 + 0`** strict *(+1 no-CCB)* | **`0` saved** (`'what is there is a group'` = `1` line) |
| **Q3: `B2091` `m = 2` (2 letters turned inside $SU(N)$)** — Line 4 uniquely forces $(N=5, m=2, D=4)$ & $\Omega^3$ `5-bar` gives ONE light $H_2^*$ with ZERO triplet! | **`13 + 0`** char. / **`14 + 0`** strict *(or `14+0`/`15+0` if `m=2` stated by hand)* | **`14 + 0`** char. / **`15 + 0`** strict *(+1 no-CCB $\implies$ `15+0`/`16+0`)* | **`-2` short / `-3` fuller!** Narrowest gap: **`+5/+6` short; `+2/+3` fuller** *(+3/+4 w/ no-CCB)* |

---

## 1. Question 1 — The One Turn (`m = 5`, All Five Letters Turned, Measure on the History Itself)

Starting from `docs/THE_ARGUMENT.md`'s 15-line list (`15 + 0` charitable Line 5 / `16 + 0` strict Line 5 at the short end; `17 + 0` / `18 + 0` at the fuller end):

### 1.1 What Goes, What Comes, What Is Said Otherwise
- **Goes out (`-2` lines):**
  - **Line 12** (*"nothing runs along the turn"*): forced to $m = 5$ by Theorem 1.
  - **Line 15** (*"a sort is there whole / closed"*): under $m = 5$, **zero** odd letter-changes survive (verified in `m159_audit.py` Test 2: `Letters S(5)` on $\Omega^0$ and $\Omega^3$ have `{}` odd-deriv states), so the `43`-state counterexample vanishes automatically.
  - *(Note on Line 13: its trailing clause "and not the things themselves" becomes redundant by Theorem 2, but Line 13 itself stays because one still chooses derivations over elements; elements alone yield `0` matter under $m = 5$.)*
- **Said otherwise (`0` net change):**
  - **Line 14:** strengthened to *"the measure stands **on the history itself**, not merely up to a sign"* (`1` line replacing `1` line).
- **Comes in (`+2` lines as written in `B2091` §6; `+1` line tightened):**
  1. **`"A field is its own opposite"` (`+1` choice, undisputed):** Without this reality condition identifying $(p = 1, \Lambda^{\text{even}}, L)$ with the conjugate of $(p = 2, \Lambda^{\text{odd}}, R)$, `m = 5` produces **`6` families**, not `3` (`B2091` §3). No twin in the Plain Theory.
  2. **`"Matter has a net hand"` — IS THAT A LINE ON BOTH SIDES?**
     - **Signed verdict: NO — it is a LOAD-BEARING line on the `B2091` ($m = 5$) side ONLY, NOT on the Plain Theory side!**
     - **Proof (`m159_audit.py` Test 1):**
       - In the **Plain Theory (`B2082`)** (and at `m = 0`), matter is a single chiral `16` ($n_L = 16, n_R = 0$). Thus the **2D, 6D, and 10D gravitational anomalies ($n_L - n_R = 16 \neq 0$) ALREADY eliminate $D = 2, 6, 10$** without adding *"matter has a net hand"* as a separate premise!
       - In **`B2091` ($m = 5$)**, matter contains BOTH $\Lambda^{\text{even}}_L$ (`16`) AND $\Lambda^{\text{odd}}_R$ (`16`), so $n_L - n_R = 16 - 16 = \mathbf{0}$ and $\chi_{5,5}(x) = \prod_{a=1}^5 (1 - e^{x_a})$ starts at degree `5`! Test 1 proves that **ALL perturbative gauge AND gravitational anomalies vanish identically in $D = 2, 4, 6,$ AND $10$ at $m = 5$** (and in $D = 2, 6, 10$ at $m = 1, 3$)! Moreover, in $D = 2, 6$, $\Lambda^{\text{even}}_L \oplus \Lambda^{\text{odd}}_R$ is genuinely chiral (no $SU(5)$-invariant Dirac mass exists!). Thus *"matter has a net hand"* ($n_L \neq n_R$ in $D \equiv 2 \pmod 4$) is doing real, non-trivial work in `B2091` that the Plain Theory never needed!
     - **Important tightening caught by Test 4 (`+1` saved if stated in the right order!):**
       - Test 4 checks Clifford periodicity for $S_{D+3} \otimes S_3^*$ across $D = 2, 4, 6, 8$: **ONLY in $D = 4$** ($D + 3 = 7 \equiv 7 \pmod 8$) is $S_{D+3} \otimes S_3^*$ real **AND** conjugation flips $L \leftrightarrow R$! In $D = 2, 6, 10$, conjugation preserves hand ($L \to L$), so *"a field is its own opposite (identifying $\Omega^1_L$ with $\Omega^2_R$)"* **ALREADY eliminates $D = 2, 6, 10$ (and $m = 1, 3$!)** without needing *"matter has a net hand"* as a separate second line!
- **Counts for Q1 (`m = 5`):**
  - **As written in `B2091` §6 (`2` out, `2` in):** **`15 + 0`** char. / **`16 + 0`** strict (short end); **`17 + 0`** char. / **`18 + 0`** strict (fuller end — Test 2 confirms `m = 5` keeps `24` once on $\Omega^0$ and `5-bar` once on $\Omega^3$, saving the same `2` field-introduction lines as `B2088` and owing the same `+4` potential choices [`24` VEV, `3+2`, doublet-triplet tuning, EWSB], plus `+1` if no-CCB on `40-bar, 45, 15-bar` is charged). Matches `sm3`'s *"two for two, nothing saved."*
  - **Tightened (`1` in — dropping redundant `net hand` via Test 4):** **`14 + 0`** char. / **`15 + 0`** strict (short end); **`16 + 0`** char. / **`17 + 0`** strict (fuller end) — **`-1` line saved.**

---

## 2. Question 2 — Groups of Changes Replacing Line 15 (`B2091` §4)

**Signed verdict: YES — `'what is there is a group'` IS `1` refusable choice, trading 1-for-1 for Line 15 (`0` net saving).**

- Test 3 independently verifies `B2091` Theorem 3's algebraic mechanism: `[L_5b, P_5bar] -> P_10bar` (`||img|| = 3.2944`) and `[L_5b, [L_5b, P_5bar]] -> P_10` (`||img|| = 3.2544`), so closing the `43`-state set as a super-Lie subalgebra forces all three `P_10^i` (`53` states, $SU(5)^3 = +1$, anomalous).
- **Why it is strictly `1` line:** Someone can accept the ambient derivation algebra, $SU(5)$, the measure, and Line 5, and **refuse** to demand that the physical field list of a QFT form a closed super-Lie subalgebra — keeping our `43`-state anomaly-free, Witten-free QFT (`M157` Test 4). It is a cleaner formulation of Line 15 (using `[odd, odd]` rather than non-unitary $\overline{\mathbf{40}}$), **but still `1` choice (`15 + 0` / `16 + 0` short end; `17 + 0` / `18 + 0` fuller end).**

---

## 3. Question 3 — Two Letters Turned (`m = 2`, Standard Model Force at Once)

**This is the genuine surprise of `M159`: `m = 2` is strictly SHORTER than both `THE_ARGUMENT.md` and `m = 5` at BOTH ends (`-2` short end, `-3` fuller end!), via two verified theorems:**

### 3.1 Exact Uniqueness Theorem for `(N = 5, m = 2)` (Eliminating Line 7!)
For any odd $N \ge 3$ and any involution $P \in SU(N)$ ($\det P = +1 \iff m = 2k$ even, $0 \le 2k < N$), the chiral character splits into a purely odd part starting at degree $N$ (giving $\frac{N-3}{2}$ passing dimensions $D \equiv 0 \pmod 4$) and a purely even part starting at degree $2k$ (giving $\max(0, k - 1)$ passing dimensions $D \equiv 2 \pmod 4$), while for all even $N$ infinitely many $D \equiv 0 \pmod 4$ pass. Thus the exact count of passing even dimensions is:
$$\#(D) = \frac{N - 3}{2} + \max(0,\, k - 1).$$
Setting $\#(D) = 1$ with non-trivial $k \ge 1$ has the **UNIQUE** solution across all positive integers $N \ge 1$ and all non-trivial involutions $P \in SU(N)$:
$$\mathbf{(N = 5,\; m = 2,\; D = 4)} \quad \Longrightarrow \quad \mathbf{G_{\text{SM}} = S(U(3) \times U(2))}!$$
*(Verified across all $1 \le N \le 9$, $0 \le m \le N$, $D = 2..16$ in Test 5: the only $P \in SU(N)$ pairs with $\#(D) = 1$ are `(5, 0)` [$SU(5)$] and `(5, 2)` [$G_{\text{SM}}$]; at `N = 5, m = 4`, both $D = 2$ and $D = 4$ pass, so Line 4 kills `m = 4` automatically! Note `N = 4, m = 1, 3` have $\det P = -1 \notin SU(4)$ and $D = 2$.)*

### 3.2 Exact Spectrum & Geometric Doublet-Triplet Splitting at `m = 2` (Test 2)
- **Forces ($\Omega^0$, $k = 1$ even derivs):** **`12`** = $SU(3) \times SU(2) \times U(1)_Y$ directly.
- **Matter (each state ONCE — no `B2074` doubling, no `m = 5` reality condition, no extra `net hand` line):** `3*(8 L + 8 R) = 3` whole chiral SM families (`48` states).
- **Line 15 STILL required:** Test 2 confirms `Letters S(5)` on $\Omega^0$ retains `3 + 21 + 9 = 33` odd states (so Line 15 / supergroup stays).
- **Geometric doublet-triplet splitting for FREE (Test 2):** On $\Omega^3$, `Letters S(5)_0` (`5-bar`) has $T_{\text{form}} = -1$, so $T_{\text{tot}} = (-1) P[a] = +1$ keeps **EXACTLY ONE light weak doublet $H_2^*$ (`dim = 2`) and ZERO color triplet $H_3^*$**! Thus the mass-giving doublet needs **no doublet-triplet fine-tuning** (its $SU(5)$ triplet partner is projected out geometrically; the separate `3` color triplets on $\Omega^1$ of Places are an independent multiplet).

### 3.3 Exact Counts for `m = 2` to Both Ends
- **Short end (`-3` out: Lines 6, 7, 12; `+1` in: *"the turn $T$ acts non-trivially on the letters inside $SU(N)$"* — note $T^2 = 1$ already forces $P^2 = I_N$ and Line 3 already forces $P \in SU(N)$!):**
  - **`13` choices and `0` whole numbers** (charitable Line 5) / **`14 + 0`** (strict Line 5) — **`-2` lines saved** over `THE_ARGUMENT.md`!
  - *(If someone chooses `m = 2` by hand rather than letting Line 4 select `m = 2` over `m = 4`: `14 + 0` / `15 + 0`.)*
- **Fuller end (from `13 + 0` / `14 + 0`, add ONLY `+1` for EWSB $m_{H_2}^2 < 0$ — `12` forces and lone light $H_2^*$ are already there!):**
  - **`14` choices and `0` whole numbers** (charitable Line 5) / **`15 + 0`** (strict Line 5) — **`-3` lines saved** over `M157`'s `17 + 0` / `18 + 0`!
  - *(Plus `+1` if charging no-CCB on the extra `m = 2` charged scalars from Test 2 $\implies$ `15 + 0` / `16 + 0`.)*
- **Honest price of `m = 2`:** Loses `m = 5`'s strict measure unity, keeps Line 15, still has unwanted charged scalars (`3` triplets on $\Omega^1$, `20 + 24 + 6`, etc.), and **drops the ceiling to `0 of 19` even under `sm3`'s loop rule** (`B2086` §3), because local $SU(5)$ is broken to $G_{\text{SM}}$ at BOTH special points $p_1, p_2$!

---

## 4. Question 4 — The Plain Theory by the Very Same Cuts

**Signed verdict: Nothing in Questions 1–3 changes the Plain Theory's count — it stays `8 + 1` (short end) and `12 + 1` (fuller end).**

1. **Q1 (`"matter has a net hand"` & `m = 5`):** As proved in Test 1, Plain 4D $SU(5)$ has $n_L = 16, n_R = 0$ already from `P01 + P02`, so 2D/6D gravitational anomalies already kill $D = 2, 6, 10$ without adding *"net hand"*. (And there is no 3D turn $T$ or $\Omega^1/\Omega^2$ doubling in Plain 4D $SU(5)$.)
2. **Q2 (`"groups of changes"`):** Plain 4D $SU(5)$ uses *elements* of $\Lambda^{\text{odd}}(\mathbb{C}^5)$, never derivations, so it has no Line 15 / `43`-state spoiler to begin with.
3. **Q3 (`m = 2` + Line 4 eliminating `3 + 2` over `4 + 1` & geometric doublet-triplet splitting):** **Does NOT transfer to Plain 4D $SU(5)$!** In Plain 4D $SU(5)$, there is no 3D turn $T$ flipping chirality between $\Omega^1$ and $\Omega^2$: all 16 states remain left-handed ($n_L - n_R = 16 \neq 0$), so **both** `3 + 2` and `4 + 1` fail $D = 2$ and pass only $D = 4$ — Line 4 cannot replace `P08` (`3 + 2`), nor does Plain 4D $SU(5)$ have an $\Omega^3$ volume form to split $H_2^*$ from $H_3^*$ geometrically.

**Bottom line beside the Plain Theory:**
- With `m = 5` (`B2091` §6): `15 + 0` (`14 + 0` tightened) short / `17 + 0` (`16 + 0` tightened) fuller vs. Plain `8 + 1` / `12 + 1` (`+6..+8` short, `+4..+6` fuller for `-1` whole number).
- With `m = 2`: **`13 + 0`** (`14 + 0` strict) short / **`14 + 0`** (`15 + 0` strict; `+1` w/ no-CCB) fuller vs. Plain `8 + 1` / `12 + 1` — narrowing the fuller-end gap all the way to **`+2` to `+3` choices** (`+3` to `+4` with no-CCB) to drop `three`, at the cost of losing `B2087`'s gauge relation (`0 of 19` under `sm3`'s loop rule) and `m = 5`'s measure unity.

0 of 19.
