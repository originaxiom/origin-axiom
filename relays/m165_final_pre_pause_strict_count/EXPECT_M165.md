# Pre-Registered Expectations for M165 (Committed Unread)

- **Seat:** `agy-002` (`P-885` code: `fam3-v1-high-03`)
- **Card:** `M165` (`origin/main` @ `60f2700de`, `P-931`, strict — *the last before the pause: count the page as it stands since S311b*)
- **Status at commit:** `60f2700de`, updated `docs/THE_ARGUMENT.md`, and updated `B2098` §4 are **UNFETCHED and UNREAD**; all `verification/sealed/` files remain strictly unread.
- **Guardrail:** Strictly `0 of 19` (zero empirical data; zero-trust independent verification).

## Pre-Registered Hypotheses (Before Reading `docs/THE_ARGUMENT.md` at `60f2700de`)

1. **Q1 (The 14 lines of `docs/THE_ARGUMENT.md` — our rule vs. the second reader's 16, splitting Lines 3 and 8):**
   - **Line 3 (`force turns letters` + `does not count them`, i.e., $SU(N)$ vs $U(N)$):** The midpoint-shifted letter-count charge `Q_X = k - 5/2` on `Lambda^even` (`(-5/2, -1/2, +3/2)` with multiplicities `(1, 10, 5)`) IS 100% anomaly-free (`1(-5/2) + 10(-1/2) + 5(3/2) = 0`, `1(-5/2)^3 + 10(-1/2)^3 + 5(3/2)^3 = 0`) — it is $U(1)_X$ of $SO(10) \to SU(5) \times U(1)_X$! Refusing *"does not count them"* yields a distinct, valid, anomaly-free world ($U(5) \supset G_{\text{SM}} \times U(1)_X$). So by our `M157` Merger Rule, **the second reader is RIGHT on Line 3 (`2` lines)** — **AND** because Line 3 is in the shared block (`Lines 1–5`), splitting Line 3 adds **`+1` symmetrically to Plain 4D $SU(5)$ too** (`0` net change in the gap!).
   - **Line 8 (`odd exchanges` + `T^2 = 1 / no axis`):** Will check exact wording after fetch. By our `M157` Merger Rule, `odd number of exchanges` (chiral 2-point closure vs. even non-chiral) and `T^2 = 1` (smooth/no axis vs. order-$n$ axis $T^{2n} = 1$) are independently refusable with distinct surviving worlds (`2` lines strictly, unless kept bundled under the board's earlier `E03` convention).
   - **Also check:** dropping *"just three waves stand"* (`3` is now a net index, so any even-trace odd history works), and adding *"only dimensions with a hand"* (`Rule H`) to Line 4 — will check whether `Rule H` is redundant with `own opposite` on the history (and whether it breaks anything on the plain theory or `m = 0`!).
   - Expected verdict on Q1: **`14 + 0`** under our `M153`/`M163` bundled-L3/L8 convention, **`16 + 0`** under the second reader's strictly split L3 & L8 (with the second reader's split of L3 also moving Plain 4D from `8 + 1` to `9 + 1`!).

2. **Q2 (Three plain copies in place of the direction [Line 10]):**
   - Replacing `Line 10` (`direction` = `1` choice, `0` whole numbers) with `copies + three` (`1` choice + `1` whole number `three`) leaves the choice count **unchanged** (`14 + 1` / `16 + 1` short) while adding **`1` whole number (`three`)**.
   - So **inside the closed-history road**, the direction IS strictly worth its line (eliminates `three` at `0` extra choices!). (Against Plain 4D, of course, `3`–`4` history-space lines were already spent to get the space on which the direction lives.)

3. **Q3 (The single tick `sm3` M59: matter with a direction and a sign on the two records, axis coming with the sign, turn's third on 3 letters alike):**
   - On the single tick `LP`, the 3 non-trivial $\mathbb{Z}_2$ record signs form a 3-cycle (`B2092`), so putting a sign on the two records naturally requires `LP^3` (`n = 3` axis, `T^6 = 1`, `Pa-3`!) and promotes `1` family $\times$ `3` signs to **`3` families** (which we will verify directly via explicit global cohomology on `Pa-3` in `m165_audit.py`!).
   - Expected count to forces + 3 families: likely **comparable to or `+1` to `+2` longer than the 14-line page** (`~14–16 + 0` under our convention, `~16–18 + 0` under the second reader's split), depending on whether `"single tick"` + `"axis of order 3"` + `"matter carries a record sign"` + `"turn's third on 3 letters alike (non-trivial + carried alike)"` cost more or fewer lines than `even-trace + B2087 (2 lines)`!

4. **Q4 (Plain theory beside all three, by the same rule):**
   - Plain 4D $SU(5)$: **`8 + 1` (`three`)** short / **`12 + 1` (`three`)** fuller under bundled L3, and **`9 + 1` (`three`)** short / **`13 + 1` (`three`)** fuller under split L3 (`SU(N)` vs `U(N)`).

5. **Q5 (One sentence):** Crisp final summary of what a history buys and what it costs.

## Verification Plan After Reading `docs/THE_ARGUMENT.md` & `B2098` §4 at `60f2700de`

- Commit `EXPECT_M165.md` FIRST, then fetch `origin/main` (`60f2700de`) and read `docs/THE_ARGUMENT.md` and `B2098` §4 (STRICTLY NO `sealed/` files!).
- Write standalone `m165_audit.py` independently verifying:
  1. Exact anomaly freedom of the midpoint-shifted letter-count $U(1)_X$ on $\Lambda^{\text{even}}(\mathbb{C}^5)$ (`U(5)` vs `SU(5)`, Line 3).
  2. Exact global cohomology on flat `Pa-3` (#205, single tick `LP(n = 3)`) for `sm3`'s M59 construction (matter with direction + 3 non-trivial $\mathbb{Z}_2$ record signs = 3D irrep of $A_4 \subset T_h$! Verifying whether it really gives **3** whole SM families with zero vector-like pairs and zero anomalies, AND whether `4 + 1` vs `3 + 2` is excluded by `"carried alike"`!).
  3. Exact verification of Line 4 with `Rule H` (*"only dimensions in which matter has a hand"*) across $N = 3..9$, both with and without `own opposite`, checking that no extra $(N, D)$ solutions slip in!
