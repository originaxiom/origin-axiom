# Pre-Registered Expectations for M159 (Committed Unread)

- **Seat:** `agy-002` (`P-885` code: `fam3-v1-high-03`)
- **Card:** `M159` (`origin/main` @ `48339bff7`, `P-934`, `P-935`, strict count of `B2091` — the one turn, groups of changes, two letters turned, and the plain theory by the same cuts)
- **Status at commit:** `48339bff7`, `B2091`, and updated `docs/THE_ARGUMENT.md` UNFETCHED and UNREAD; all `sealed/` files remain strictly unread.
- **Guardrail:** Strictly `0 of 19` (zero empirical data; every sentence someone could refuse while accepting all others is `1` choice, applied identically on both sides).

## Pre-Registered Hypotheses (Before Reading `B2091`)

1. **Q1 — The One Turn (All 5 Letters Turned, Measure on the History Itself) to Both Ends of `M157`:**
   - Turning all $N$ letters ($\theta_a \mapsto -\theta_a$) distinguishes even-letter place-derivations (`1, 10, 5bar`, even under the turn) from odd letter-derivations (`5bar, 45, 15bar`, odd under the turn), aiming to replace Line 14 (the Berezin measure on the letters).
   - **Expected strict count:** Roughly a trade (`0` net saving, matching `sm3`'s *"two for two, roughly"*, or `+1` if both the history measure AND the one turn are charged separately!).
   - **Check on *"matter has a net hand"*:** Already an implicit requirement of the target end (chiral SM families, non-zero net chirality) on BOTH sides (`B2071`, `B2082`); if charged as an explicit choice, **both** sides owe it equally (`0` net difference) unless `B2091` uses it in a history-specific way (e.g., to eliminate vector-like extra states that the plain theory doesn't generate!).
   - **Check to the fuller end (`M157`):** Verify whether turning all 5 letters kills or keeps the scalar `5` (`r = 1` on places, odd under $\theta_a \mapsto -\theta_a$!) and scalar `24` (`r = 1` on letters, even under $\theta_a \mapsto -\theta_a$!) — if `B2091` kills `B2088`'s scalar `5`, then to the fuller end the history LOSES `B2088`'s `-1` scalar-`5` saving!

2. **Q2 — "Groups of Changes" Replacing Line 15 (`B2091` §4):**
   - **Expected verdict:** **YES — `'what is there is a group'` IS `1` refusable choice** (someone can accept the standing changes and take a non-group anomaly-free QFT subset, such as our `43`-state QFT from `M157`!), trading **1-for-1** for Line 15 (`0` net saving!).

3. **Q3 — Two Letters Turned ($P_{3+2} = \operatorname{diag}(+,+,+,-,-)$ Giving $G_{\text{SM}}$ at Once):**
   - **Expected catches to verify in `B2091`:**
     1. Choosing `2` of `5` letters turned (over `5` of `5` or `4` of `5`) still costs the exact same binary choice as Line 7 (`E22`).
     2. Check whether keeping only $P_{3+2}$-invariant states cuts a generation in half (`Q, L` have $P_{3+2} = -1$ vs `u^c, d^c, e^c, nu^c` with $+1$), forcing doubling or keeping both parities, and whether `B2082`'s unique $N = 5, D = 4$ selection still holds when the unbroken group is only $S(U(N-2)\times U(2))$ instead of $SU(N)$!
     3. Check whether `2` letters turned kills the Higgs doublet $H_2$ or gives geometric doublet-triplet splitting (saving `1` choice to the fuller end!).

4. **Q4 — Plain Theory by the Same Cuts:**
   - Apply every rule used in Q1–Q3 identically to the Plain Theory (short end `8 + 1`, fuller end `12 + 1`): in particular, if *"matter has a net hand"* is charged (`+1` on both), or if *"a turn on `2` of `5` letters"* replaces `P07 + P08` in the Plain Theory too, track the exact twin savings on both sides so no history-only discount is smuggled in.

## Verification Plan After Reading `B2091` and `docs/THE_ARGUMENT.md`

- Fetch `origin/main` (`48339bff7`) and read `B2091/FINDINGS.md` and `docs/THE_ARGUMENT.md` (STRICTLY NO `sealed/` files!).
- Write standalone `m159_audit.py` independently verifying `B2091`'s exact superalgebra / turn-invariance / subgroup computations (`all 5 letters turned` and `2 of 5 letters turned`), anomaly checks for $S(U(N-k)\times U(k))$, scalar survival (`24`, `5`, `H_2` vs `H_3`), and any hidden catches to `< 1e-12`.
