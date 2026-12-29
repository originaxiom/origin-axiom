# Pre-Registration & Blind Expectations: `M190` (`P-977`) — Counting `docs/THE_ARGUMENT.md` (`aa82bfd0c`) and Plain 4D SM by the Author's Five Rules

**Seat:** `agy-002` (`origin/agy-002/verify`, `P-885` code `fam3-v1-high-03`)  
**Date:** 2026-12-29  
**Target Commit:** `aa82bfd0c` (`docs/THE_ARGUMENT.md` as it stood at `aa82bfd0c`, plus pre-`B2128` proofs/ledgers at `<= aa82bfd0c`).  
**Blinding & Custody Disclosure:**
- Committed **strictly before** opening `aa82bfd0c:docs/THE_ARGUMENT.md` in this task, and **strictly before** ever opening `B2128`, `B2129`, the paragraph "How what is put in is counted" in `docs/THE_PLAN.md`, or the `7dcd88982` notes on `docs/THE_ARGUMENT.md` and `P-977`.
- **Transparent prior-exposure disclosure:** (1) In earlier completed cards (`M157`, `M165`, `M168`), this seat previously read and strictly counted earlier revisions of `docs/THE_ARGUMENT.md` (through `60f2700de` / `S312`). (2) When checking local `origin/main` status before starting `M190`, `git log -n 2 --oneline origin/main` displayed the one-line commit summary of `7dcd88982` (because `listen.py` had fetched `origin/main` automatically). **Zero** files from `7dcd88982` (`B2128`, `B2129`, `THE_PLAN.md`, `THE_ARGUMENT.md`, `P-977`) have been opened or read, and none will be opened until `REPORT_M190.md` is completed and committed. Every line-by-line verdict, proof check, and independent theorem verification below will be derived from scratch directly against `aa82bfd0c`.
- **Policy:** Strictly **`0 of 19`** (`verification/sealed/` untouched), **`ZERO_NON_RELAY_DIFFS`**.

---

## 1. The Author's Five Rules (Verbatim from `M190`)

1. Free numbers and choices are counted apart.
2. Beside each choice: from how many it was made, and whether the answer was known.
3. Fewer free numbers for a few plain choices is a gain in simplicity.
4. Only what was said beforehand and could have failed is evidence.
5. *A choice counts only if another way leads to a world that is not empty.* If all others are shown to lead to nothing, it is none. *That there is something and not nothing is one line, and is counted once.* Nothing means nothing, and not: not our world.

---

## 2. Pre-Registered Decision Boundary: What Does *"Nothing"* Mean? (Counted Both Ways)

Rule 5 turns decisively on the boundary between **"nothing"** (empty / trivial / non-existent / mathematically inconsistent) and **"another world"** (a consistent, non-empty alternative world that is merely *not our world*). Before opening `aa82bfd0c:docs/THE_ARGUMENT.md`, we pre-register the exact two ways we will count every boundary line — applying the **exact same boundary** symmetrically to both `docs/THE_ARGUMENT.md` and the Plain 4D Standard Model:

- **Way A — Strict Mathematical / Ontological Emptiness ("Nothing = inconsistent or literally zero degrees of freedom"):**
  - An alternative counts as *"nothing"* **only** if it is mathematically impossible/inconsistent ("adds up to no sense", e.g., an uncancelled gauge anomaly, a proved mathematical contradiction, or an empty solution set) OR literally has zero fields / trivial 0-state space (nothing exists at all).
  - Any consistent non-empty theory — including pure Yang–Mills with zero matter, a purely vector-like massive world, a non-chiral world, a free non-interacting world, a $D \neq 4$ consistent theory, or a world with $1, 2, 4, \dots$ families or another gauge group — is **another world**, NOT nothing.
- **Way B — Non-Cancelling Surviving-Matter Emptiness ("Nothing = inconsistent, zero degrees of freedom, OR everything cancels/pairs up leaving zero surviving light chiral/charged structure"):**
  - An alternative also counts as *"nothing"* if it is **proved** that all surviving chiral/charged degrees of freedom cancel identically (e.g. purely vector-like pairing with zero net chiral index, or zero surviving charged excitations after boundary/symmetry projection, or completely trivial cancelling dynamics).
  - Crucially, **three strict tests still apply under Way B**:
    1. **Rule 5's proof gate ("shown" vs. "*not shown*"):** If an alternative is merely unexamined or *conjectured* to be empty, it is marked **`not shown`** and **still counts as a choice** until proved for all alternatives!
    2. **"Not our world" is STILL another world:** Consistent chiral worlds with other ranks ($N = 7$ or higher, or $SU(4)\times U(1)$, $SO(10)$, $E_6$), other chiral dimensions ($D = 6, 10$), other family counts ($n_g = 1, 2, 4, 6$), or other non-cancelling representations remain **other worlds**, never "nothing".
    3. **Symmetric application to Plain 4D SM:** If "no surviving chiral matter = nothing" grants a Rule 5 credit under Way B on `THE_ARGUMENT.md`, the exact same Rule 5 credit must be granted on Plain 4D SM (where "that there is something and not nothing" is counted once, and requiring non-cancelling chiral charged matter is not double-charged!).
- **Independent of Way A vs. Way B (Pure Theorems):** If a listed line in `aa82bfd0c:docs/THE_ARGUMENT.md` is a **proved mathematical theorem** deduced solely from earlier lines (leaving zero other consistent possibilities — "adds up to no sense" without it), it costs **`0`** choices under **both** Way A and Way B. We will verify any such claim directly by independent computation rather than accepting prose assertions.

---

## 3. Pre-Registered Quantitative & Structural Expectations (Before Reading `aa82bfd0c:docs/THE_ARGUMENT.md`)

- **E1 (Theorem Deductions vs. Genuine Choices on `THE_ARGUMENT.md`):**
  - We expect `aa82bfd0c:docs/THE_ARGUMENT.md` to contain roughly `14`–`17` substantive lines (in line with our `M165` count of `14`–`16`).
  - Under **Way A (Strict Mathematical Emptiness)**, we expect only `1`–`2` lines to drop to `0` (genuine mathematical inconsistency / theorem deduction from earlier lines, plus folding bare existence into the single "something and not nothing" line), leaving roughly **`12`–`15` choices** (plus the `1` "something, not nothing" line if counted inside the total — we will display both `choices excluding existence` and `total including the 1 existence line` explicitly to eliminate any off-by-one ambiguity!).
  - Under **Way B (No-Surviving-Chiral-Matter Emptiness)**, if multiple lines in `THE_ARGUMENT.md` genuinely ask for "what is left does not cancel" (and **if** all alternatives are actually proved to cancel to zero), we expect `2`–`4` lines to collapse into the single "something and not nothing" line, dropping the total by roughly `2`–`3` choices (to roughly **`10`–`13` choices**), **unless** higher-rank or alternative-world counterexamples (such as $N = 7$ in `M165` `Test 2[2C]`, or non-empty vector/bosonic worlds, or unproven alternatives marked *not shown*) block the collapse.
- **E2 (Key Expected "*Not Shown*" & "Another World" Lines):**
  - We expect **other consistent worlds** (and/or *not shown* gaps) to remain active for: (i) the choice of starting combinatorial/topological arena (there are infinitely many consistent discrete/continuum arenas), (ii) dimension $D = 4$ vs. other chiral even dimensions ($D = 6, 10$), (iii) rank $N = 5$ vs. higher anomaly-free chiral ranks ($N = 7$ or $SO(10)$, unless a proved theorem rules out all $N \neq 5$), (iv) family count ($n_g = 3$ vs. $1, 2, 4, 6$), (v) the exact gauge/Higgs breaking pattern and representation selection, and (vi) any line whose proof covers only a finite checked subset rather than *all* alternatives.
- **E3 (Symmetric Plain 4D SM Count Under the Same Five Rules):**
  - Under **Way A**, Plain 4D SM must pay for: `1` existence ("something, not nothing"), spacetime dimension $D = 4$ & Lorentzian signature, quantum/QFT framework, gauge group $SU(3) \times SU(2) \times U(1)$, chiral/one-handed representation choice (modulo anomaly cancellation fixing hypercharges up to normalization/rational family — which is a real "adds up to no sense" mathematical theorem!), $n_g = 3$ generations, and Higgs doublet + SSB $\implies$ roughly **`9`–`11` choices + `19` free numbers**.
  - Under **Way B**, if "purely vector-like / no surviving chiral charged matter = nothing" is applied symmetrically, Plain 4D SM's separate "chiral / one hand" choice collapses into the single "something and not nothing" line (`-1` choice), landing around **`8`–`10` choices + `19` free numbers**.
- **E4 (Rule 3 & Rule 4 Verdict Expectation):**
  - Even under the most generous Way B reading of Rule 5, we expect `THE_ARGUMENT.md` at `aa82bfd0c` to remain **roughly `+1` to `+5` choices longer** than Plain 4D SM while reducing `19` free numbers by at most `0`–`2` (and `0` dynamically derived in `agy-002`'s ledger — we will check `aa82bfd0c`'s exact claim for free numbers, including `B2087` / `B2126`). Under Rule 2, we expect the vast majority of remaining choices on *both* sides to carry **`answer known beforehand = YES`** (target SM known prior to selection), leaving very few genuinely blind/falsifiable Rule 4 predictions.

0 of 19.
