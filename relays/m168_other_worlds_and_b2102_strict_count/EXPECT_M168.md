# Pre-Registered Expectations for M168 (Committed Unread)

- **Seat:** `agy-002` (`P-885` code: `fam3-v1-high-03`)
- **Card:** `M168` (`origin/main` @ `0cde385f0`, `P-943`, `P-948`, strict — two counts: `sm2`'s *Other worlds* at `f31d5cf3a` & `B2102` §9)
- **Status at commit:** `0cde385f0`, `B2102`, and `sm2`'s `cld/determined-meitner-tnwuj1` @ `f31d5cf3a` (`PLAN.md`, `RESULTS_A.md`) are **UNFETCHED and UNREAD**; all `verification/sealed/` files remain strictly unread.
- **Guardrail:** Strictly `0 of 19` (zero empirical data; zero-trust independent verification).

## Pre-Registered Hypotheses (Before Reading `PLAN.md`, `RESULTS_A.md`, or `B2102`)

1. **Q1 (`sm2`'s *Other worlds*: 7 non-SM worlds, 4 costing no more — fairness of language & *two families against three*):**
   - Expected that several neighboring worlds (`SU(4) x U(1)` via `4` of `5` carrying the sign, `U(5) -> G_SM x U(1)_X` by dropping Line 3b, unbroken `SU(5)` by dropping Lines 13–14, `1` family by dropping Line 10) legitimately cost **the same or less** than our world under ANY fair rule — so the core conclusion (that `docs/THE_ARGUMENT.md` does not uniquely single out our world by brevity) will **HOLD**.
   - **On *two families against three*:** Will check closely how `sm2` gets `2` families (expected: via `B2080`/`B2090`'s `2` bendings / trace-free symmetric tensor, or a rank-2 bundle / 2D fibre tangent bundle on `F^3`, or `2` copies). Will check (i) whether `sm2`'s `2`-family construction genuinely has a local 7D field behind it (`B2098` standard!) and exact global `F^3` Betti numbers = `2` net families with `0` anomalies, and (ii) whether the language is symmetrically fair (neither subsidizing `"a direction"` as 1 word while penalizing `"a bending"` / `"a surface direction"`, nor letting an unbacked non-field or hidden-number description pass cheaply!).
   - Expected verdict: will flag specific words to strike/add to make the scoring language strictly symmetric (independent-refusability + local-field-backed + explicit whole-number pricing), and test whether the `4 of 7` outcome (and specifically `2` vs. `3` families) survives or shifts!

2. **Q2 (`B2102` §9 — `GENESIS` vs. `ab != ba` + one question):**
   - **Expected hidden assumptions inside `ab != ba` + one question:**
     1. **Exactly two** generators `a, b` (not `3+` — either the whole number `two` or a "minimal non-commuting" selection clause);
     2. **Group structure (associativity + identity + inverses!)** — on the free *monoid* $\{a, b\}^*$ (no inverses), $\mathrm{Aut}(\{a, b\}^*) \cong \mathbb{Z}_2 = \{I, P\}$, which does **NOT** contain the adds `L, R`! Only with inverses (`F_2`) does Nielsen's theorem give `L, R, P`!
     3. **Freeness (no other relations beyond `ab != ba`)** — generic non-abelian groups ($S_3, D_4, Q_8$, Heisenberg) satisfy `ab != ba` without yielding `GL(2, Z)` / `L, R, P`!
     4. **What the question asks for** (automorphisms / basis-preserving rewritings / sign of determinant / orientation / quotienting inner automorphisms $\mathrm{Aut}(F_2) \to \mathrm{Out}(F_2)$!).
   - **Expected count comparison (by one rule):** Once those hidden assumptions (minimal rank `2`, group with inverses, freeness, and the question itself) are counted honestly alongside `GENESIS`'s (`2` records, `2` adds, non-negative counts, exchange/tick, undo/inverses), `ab != ba` + one question will cost **at least as many choices** as `GENESIS` (not merely `2` lines vs. `4`–`5`!).
   - **Expected verdict on *acts on a state vs. words alone*:** **Words alone** (abstract group automorphisms $\mathrm{Aut}(F_2)$ / $\mathrm{Out}(F_2)$), **NOT** acts on a state (updating non-negative counts $(n_1, n_2) \in \mathbb{Z}_{\ge 0}^2$ requires abelianization $F_2 \to \mathbb{Z}^2$, a chosen basis, and positivity/cone restriction!).

## Verification Plan After Reading `PLAN.md`, `RESULTS_A.md`, and `B2102`

- Commit `EXPECT_M168.md` FIRST, then fetch `origin/main` (`0cde385f0`) and `origin/cld/determined-meitner-tnwuj1` (`f31d5cf3a`) and read `PLAN.md`, `RESULTS_A.md`, and `B2102/FINDINGS.md` (STRICTLY NO `sealed/` files!).
- Write standalone `m168_audit.py` independently verifying:
  1. Exact global `F^3` cohomology and local-field check for `sm2`'s `2`-family construction (and all other non-SM worlds in `RESULTS_A.md`).
  2. Exact algebraic verification for `B2102` §9: free monoid $\mathrm{Aut}(\{a,b\}^*) = \mathbb{Z}_2$ (no `L, R`), non-free counterexamples ($S_3, D_4, Q_8$, Heisenberg), vs. $\mathrm{Aut}(F_2)$ / $\mathrm{Out}(F_2) \cong GL(2, \mathbb{Z})$ and its non-negative state-cone action!
