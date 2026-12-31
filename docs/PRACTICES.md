# PRACTICES — the single register of agreed working practices

**Why this file exists.** On 2026-07-29 a full-day sweep found six practices had drifted and five
had held. The split was perfect and it was not about importance:

> **Every practice that drifted had no gate. Every practice that held had one.**

The clearest case: `GOVERNANCE.md` §12 clause two (*"generate the views"*) was adopted
**2026-07-16**, written into the constitution, and **not executed for thirteen days** — while every
navigation surface it governs quietly drifted. A written rule has a half-life. A gate does not.

The second finding was structural: **agreed practices had no single home.** They lived in
`WORKING_RULES.md` prose, in `scripts/gates/gates.py` code, and in conversation — and the
conversational ones reached neither of the other two. This file is the one place. **A practice that
is not in this table is not an agreed practice.**

## How to read the ENFORCEMENT column

| value | meaning | drift risk |
|---|---|---|
| **GATED** | a named gate in `scripts/gates/gates.py` fails the suite if it is violated | ~none |
| **TESTED** | a specific test locks it | ~none |
| **SCHEDULED** | carried as a review action item; enforced by the review cadence, not automatically | moderate |
| **MANUAL** | judgement; **cannot** be mechanically checked, and this file says so rather than pretending | high — see §Judgement below |

**The rule for adding a practice:** if it is mechanically checkable, it must be GATED or TESTED —
writing it here as MANUAL when it *could* be gated is how the last six drifted. If it genuinely
cannot be checked, mark MANUAL and name the mechanism that surfaces it at the decision moment.

---

## The register

### Substrate integrity

| practice | enforcement | mechanism |
|---|---|---|
| `PROGRESS_LOG.md` is append-only (one constitutional roll-up exception) | **GATED** | `append-only` — reads history from 2026-11-10 (B1863): every commit after `f31729801` that touches the log. Before, it compared the working file with HEAD's and could not fail on a committed change (the advisor seat's audit, G1) |
| A sealed-style file does not change after its seal: no commit edits, deletes or moves it; an amendment is a new file beside it; a repair is waived by commit and path with the owner's reason | **GATED** | `seal-immutable` — history, from `76a4ff388` (2026-11-10, B1864; the audit's G2). `seal-ledger-current` recomputes every generated row |
| What a seal hashed does not change after the seal: every entry of every tracked list of hashed files verifies against the tracked file it names, and a list is not edited, deleted or moved once committed; an amendment is a new list beside the old with the old entry named in the gate | **GATED** | `artifact-hashes` — the files' state on every run, and the lists' history from `270a27ee6` (2026-11-10, B1874; the advisor seat's second re-audit, its case s1). 63 entries that did not verify when the gate was written are frozen by key (`docs/ARTIFACT_HASHES_BROKEN.md`), a ceiling that may only shrink. **Widened 2026-11-11 (B1880; the seat's third re-audit, its cases t3, t4, t7):** a list is known by its content under any name (80 more lists, 750 entries); a name that could be read as more than one tracked file is refused; every entry that does not verify is frozen with the state it was found in (`scripts/gates/hash_lists_frozen.json`, 417 keys, its own hash pinned in the gate), so a frozen file that changes again fails; a list under another name cannot be edited, deleted or moved from `3e25c8ec3` on. Controls: `tests/test_artifact_hashes.py` (sixteen, each on a committed violation) |
| The closure map (B1858) and the closure programme (B1861) are generated files; a committed copy is always its builder's output (Review 77's R77-7, P-754) | **GATED** | `closure-generated` — both builders run on every push and each generated file is compared with the committed one; in a clone that lacks the seats' pinned revisions the programme is reported SKIP, never ok. Control: `tests/test_closure_generated.py` (a stale copy of a generated file is refused, for both builders) |
| The aim may be stated and arrival may not: no living page says or implies that a value, or the Standard Model, has been derived (GOVERNANCE.md § 1 and § 2 as amended at the owner's ruling, 2026-11-11) | **GATED** | `arrival-phrases` — the living pages are read for a sentence of arrival, with a window for a denial, a condition or a statement of aim; three old lines are frozen and the count may only shrink. Control: `tests/test_arrival_phrases.py` (the sentence added to the front page is refused). **Mended 2026-11-11 (B1880; the seat's fourth re-audit, r2, r3, r5, r6):** the excusing words are whole words (as first written "claim" passed for "aim"), they excuse only inside the sentence that carries the phrase, every tracked page under `docs/` at any depth and every `.tex` and `.md` under `papers/` is read, and the three old lines are frozen by key. It remains a tripwire for the sixteen phrases it lists: a sentence of arrival in other words passes |
| Every commit is authored `originaxiom`, and no commit message carries a vendor's name or a co-author trailer (WORKING_RULES rule 11; the owner's ruling R3) | **GATED** | `attribution` — besides the tracked files, every commit message after `da25c4f49` (2026-09-16, the last that carried one) is read; fails closed where that history is not in the clone. Control: `tests/test_attribution_history.py` (a trailer, a vendor's name and a foreign author, each committed in a small repository). **Widened 2026-11-11 (B1880; the seat's c3, c4):** every commit reachable from the tip is read, a commit that arrives by a merge too |
| No forbidden artifacts tracked (archives, CI config, surname-bearing files, loose relays) | **GATED** | `tracked-forbidden` |
| No AI labels, seat labels, or the owner's surname in public docs | **TESTED** | `tests/test_public_surface_scan.py` |
| The workdesk is generated from the record at a named commit, loads nothing external, and is never hand-edited (P-420) | **TESTED** | `tests/test_workdesk_builds.py` |
| Two tiers (the owner, 2026-10-29: 'loosening sometimes allow us to understand things when we hit walls or negatives, and we can always make sure the final claim respect the required bar'): claims are gated as they stand; exploration below the gates is allowed — loosened and labelled (unsealed, post hoc, data-free), graded nothing, not a look when data-free, counted for the test it informs when it touches seen data; the final claim returns through a fresh seal. The order: data-free first, then observables nobody has looked at, then the seen data when the look is worth its price (P-509) **[2026-11-03, GENESIS v1.61, B1829: three levels where the joint look count applies — exploration (this lower tier, no look), a fixed screen at p < 0.01 that makes a CANDIDATE (never a result), and a confirmation by held-out prediction (GAP1's v1.60 rule) that makes a result]** | **MANUAL** | — |
| Commits as `originaxiom`; no AI trailer | **GATED** | `attribution` |
| No new frontier arc may reuse a B-number | **GATED** | `id-collisions` |
| The arcs' machine-readable data does not contradict itself (P-420 phase 0, the owner's GO 2026-10-29): no duplicated id beyond the grandfathered, no folder whose number is not its id, no dependency on nothing, on a folder with FINDINGS but no verdict, or on a non-arc id (a seat id goes in `rests_on_seat` or `cites_seat`), and no one-sided supersession in either direction; resolved cases and prose-only candidates are reported by scripts/checks/arc_data.py, not gated | **GATED** | `arc-data` |

### Views and navigation — the class that drifted

| practice | enforcement | mechanism |
|---|---|---|
| Views are **generated**, never hand-maintained (§12 clause two) | **GATED** | `views-generated` |
| Every navigation view refreshed at each decadal review | **GATED** | `views-fresh` |
| Every `knowledge/K*.md` indexed, and every indexed K-number has a file | **GATED** | `knowledge-index` |
| Every backticked repo-path citation resolves | **GATED** | `path-refs` |
| Every repo path a tracked test/script names is itself tracked, not merely on the bench (E57) | **GATED** | `tracked-deps` |
| The atlas is regenerated when arcs change | **GATED** | `atlas-fresh` |
| Every frontier arc with a FINDINGS.md carries a sibling `arc_verdict.json` (the B877 lesson: a banking retry resumed past the failed verdict step) | **GATED** | `arc-verdicts` |
| `PROGRESS_LOG` and `CHANGELOG` are updated together | **GATED** | `log-changelog-paired` |

### Claims and the firewall

| practice | enforcement | mechanism |
|---|---|---|
| `CLAIMS.md` rows well-formed; every PROVEN row cites an existing test | **GATED** | `claims` |
| Every link in THE CHAIN cites a **resolvable** test lock (the ledger's own admission rule) | **GATED** | `chain-locks` |
| `LAW_MAP.md` is an **unenforced index**: every row traceable to an arc, every cited lock resolving (R33-4) | **GATED** | `law-map-provenance` |
| The atlas lexicon must not **go blind**: zero-motif probes may not grow (B806) | **GATED** | `atlas-lexicon-current` |
| Every arc a later arc **supersedes** must say so in its own `arc_verdict.json` — E53's shape at the supersession level; the back-link is derivable from `supersedes`, never a judgement, and it never touches a verdict (B1290) | **GATED** | `supersession-backlinks` |
| No speculative room (`docs/archive/speculations/`, `docs/archive/philosophy/`, `docs/archive/story/`) cited as claim evidence | **GATED** | `firewall-oneway` |
| Banned overclaim phrasings absent from the corpus | **GATED** | `framing` |
| No SM values to `CLAIMS.md` (Gate 5); ~~physics readings wait on L91~~ *[2026-12-26: withdrawn 2026-08-10 (`WORKING_RULES.md`)]* | **MANUAL** | firewall review at banking |
| **Classify before relaying** (the owner's ruling on P-389, 2026-10-27): after the sweep, each new idea is classified before it goes into a relay — on record (cite it), held or queued by a seat (tell that seat), contradicted (drop it, with one line saying why), new (go on, data-free first). With the audit lane's guards: "contradicted: drop it" must mean contradicted under the actual matched hypotheses, not by a nearby representation, domain, approximation or finite search — record that scope and any surviving hatch; source checks must reach the producer and the proof body, and a metadata sweep's count is not a completeness theorem; necessary reproduction is not waste if correctly labelled | **MANUAL** | the seen-first section; the topic sweep reads the register (S225) |
| **Size the calibration to the look ledger's count** (P-389, 2026-10-27): a sealed test's random-target count is chosen so that its result can clear THE_BAR's Bonferroni under the ledger's count at the seal (docs/LOOK_LEDGER.md; e.g. 160 000 targets pass 26 hits at m = 41). With the audit lane's guards: main keeps the target and count decision; a larger budget improves resolution, it does not erase earlier informed choices; do not raise N until a result passes unless the sequential rule and its error control were designed first; keep an earlier underpowered outcome rather than replace it | **MANUAL** | the preregistration's THE_BAR paragraph |
| **A frame card before a frame** (the owner's ruling on P-407, 2026-10-29): free data counted against the object's rigid invariants, the null fixed in advance, the derivation chained backwards, the source read (WORKING_RULES, the 2026-10-29 rule, items 1–3) | **MANUAL** | the hostile referee at landing reads the card |
| **FORCED / ADMITTED / CHOSEN on every claim** (the owner's ruling on P-407, 2026-10-29; item 4), with E20's comparable-object rule for FORCED | **MANUAL** | the hostile referee; a verdict-file field to gate later |
| **Every document watched or frozen; each arc declares its surfaces** (the owner's ruling on P-417, 2026-10-29; item 5): key facts checked | **GATED** (key facts) / **MANUAL** (classification, surfaces) | `doc-facts`; P-417 steps 1, 2, 4, 5 owed |
| **No data-touching existence scan for a held-out target before its card** (the owner's ruling on P-665 D11, 2026-11-05: "yes"): a quantity on V's held-out list (THE_FINAL_ACTS_BAR; P-585, P-638) is never compared with data, scanned for existence against data, or bounded by data before its sealed card. The data-free information budget (P-611) and the card's controls replace any such scan; P-582's existence scan stays open only for quantities off the list, or data-free. The same ruling (D2) fixes the PMNS card's scope: I-33's mass half only, one target r = Δm²₂₁/Δm²₃₁ | **MANUAL** | the card's own order of operations; LOOK_LEDGER counts any breach |

### Verification

| practice | enforcement | mechanism |
|---|---|---|
| No test may pass unconditionally (no-assert / tautology) | **GATED** | `test-vacuity` |
| A gate must be **observed to fail** before it counts as a gate | **MANUAL** | mutation-test at the time of writing; recorded in the arc |
| A **complete** suite run is required before claiming green — a killed run is a *different, weaker* check | **MANUAL** | see §Judgement |
| Superseded review blocks carry no open action items | **GATED** | `review-actions` |
| Gates **fail closed** — a gate whose subject is missing must FAIL, never go quiet | **GATED** | verified by deletion in a fresh clone; see §Restart resistance |

### Cadence

| practice | enforcement | mechanism |
|---|---|---|
| Decadal review, due from 20 landings after the last | **GATED** *[2026-12-26: this said every ~10 merges, SCHEDULED and advisory]* | `review-due` reports it from 20 on; `review-opened` refuses a push from the 34th landing if no review is open, and `review-fires` at the 40th |
| Prereg sealed, hashed into `SEAL_LEDGER.md`, and **committed before** any computation | **MANUAL** | the seal itself is the evidence |
| Push to `origin` after every banked advance, and to the mirror on the author's own drive (Review 66, 2026-10-21; there is no second forge) | **MANUAL** | verified at review; until 2026-12-26 this row still said `codeberg` |
| cc3's branch is **never merged**; deliverables cherry-picked under a new number and verified independently | **MANUAL** | integrate-don't-merge |

---

## The arc-verdict vocabulary (W1) — four values, and the two boundary rules

Measured at **κ = 0.842** across two blind seats (B809), which passed the masterplan's sealed 0.75
gate. **Both disagreements were vocabulary boundaries, not reading errors**, and both are closed
here — the repairs would have taken that sample to κ = 1.0.

| verdict | meaning |
|---|---|
| **PROVED** | the arc's headline is a positive result that was established |
| **NEGATIVE** | the headline is that a claim, candidate or mechanism was killed, refuted, found null, or shown not to hold |
| **OPEN** | the arc advanced something but **settled nothing** |
| **RETRACTED** | the headline is the withdrawal of **this arc's own** previously banked result |

**MIXED ARCS — a verified core with an unsettled extension (B834, 2026-07-30).** Some arcs establish
something exactly *and* leave a labelled extension open. B556 says it in its own header: *"the
computational core is VERIFIED EXACTLY; the tower-as-physics-ladder reading is banked as a labelled
HYPOTHESIS."* The four-category vocabulary forces one label onto both halves.

> **Label a mixed arc by what it ESTABLISHED, and carry the unsettled half in the claim line** —
> prefixed `ESTABLISHED:` … `UNSETTLED:`. `OPEN` is for an arc that settled **nothing**.

**Measured, not asserted:** two independent 12-reader panels, judging blind, were **unanimous
(24/24, 24/24, 23/24)** against the corpus on exactly three arcs — B61, B556, B746 — **all three
mixed, all three drifting the same way.** κ = 0.93 was blind to it; only comparing the panel against
the corpus exposed it. **A panel can be perfectly self-consistent and uniformly drifted.**

**Disambiguation (B818, from the two errors wave 2's untested vocabulary let through).** `RETRACTED` applies only when the arc withdraws **its own** headline. An arc that *establishes* that **another** arc's claim fails is doing positive work: label it by what **it** established (`PROVED` / `NEGATIVE`), and the retraction lands on the **target** arc's record. This is what keeps the ledger usable — `RETRACTED` on X means "do not trust X's old claim", and that is the only thing the label is good for. Mislabelling an auditor as RETRACTED makes the ledger say the audit is untrustworthy, which is the opposite of the truth.


Plus `instrument: true` when the product is a tool/compiler/ledger/census rather than a result.

**Boundary rule 1 — a correction that also proves is PROVED.** `RETRACTED` applies only when the
withdrawal is the arc's **whole** content. If a new positive result supersedes an old one, the
verdict is `PROVED` and the withdrawal is recorded in `supersedes`. *(B809's B212 disagreement.)*

**Boundary rule 2 — the verdict labels what the arc ESTABLISHED, not whether the programme's target
was reached.** An exact result inside a firewalled arc is `PROVED` even when its destination bar is
explicitly not cleared. `OPEN` is reserved for arcs that settled **nothing**. *(B809's B420
disagreement.)*

**Known systematic effect — PREDICTED at n=2, then MEASURED at n=12 and found NOT to hold.** Both
B809 disagreements ran the same direction (one seat labelled PROVED where the other was more
cautious), so a **seat-to-seat conservatism offset** was predicted. B817 put all 12 readers on an
identical 15-arc block and measured it: **10 of 12 produced the exact same verdict mix (5:10)**,
the other two 7:8 and 6:9. **The offset is essentially nil** — so wave 1's 0.364 → 0.917 per-slice
spread reflects **genuine differences between the arc sets**, not who read them. Fleiss' κ = 0.9312.
A fan-out should still report its per-seat distribution; the point is that the prediction was
resolved by measurement rather than carried indefinitely as a caveat.

**But scope the measurement by what it actually exercised.** B817's calibration block used only
**two** of the four verdict categories, and licensed work that used four:

> **A calibration set must be checked, BEFORE the run, to exercise every category it will license.**
> A κ measured on a narrower distinction than the work it gates is a real number about the wrong
> question. This is the vacuity rule one level up: not *can the criterion fail?* but *was the
> criterion even exercised across the range it governs?*

## Judgement practices — the ones that cannot be gated

These are real and they are the most valuable, but **no gate can check them**. Pretending otherwise
is worse than admitting it, because a gate that cannot fail is exactly the defect `test-vacuity`
exists to catch.

- **Compute the discriminating fact.** A negative is only as sound as the in-sandbox computation of
  the fact that discriminates it — never asserted, cited, or proxied.
- **Verify in both directions.** A refutation gets the same scrutiny as a claim. (Error class E33
  was minted when a *correct* computation was discarded in deference to an unverified refutation.)
- **Calibrate a scanner before quoting its number.** A first count is a hypothesis. (103 → 65.)
- **Name the defect path before discarding your own result.** Suspicion that cannot name a route is
  not a reason.
- **An unearned negative is as bad as numerology.**
- **A sealed threshold inherits the seal-writer's bias (R36, measured).** Across ten sealed
  predictions, six failed **directionally**: over-confident about instruments this seat builds,
  **under-confident about reader panels four times consecutively**. The cost is concrete —
  **B842's gate was set at κ ≥ 0.60 because 0.55–0.75 was expected**, and κ came in at 0.8732.
  > **A bar set from a prior is a bar set at the prior's error. Derive thresholds from something
  > external — a pilot run, a published benchmark, a measured history — not from what you expect.**
  The κ history (0.9312 / 0.9305 / 0.9300 / 0.8732) is now that external source for panel gates.
  **Calibration on outcomes is not calibration on instruments:** the predictions that came out right
  were the ones whose answer was already implied by banked work.
- **A literal lock must NORMALISE before it matches (four instances this week).** Markdown defeated
  four locks in one week: a **bolded** value broke a table-row count (B845); `>` blockquote
  continuation markers interleaved mid-sentence and hid two phrases (P5 Phase 2); an exact-match on
  `authored_by` broke when provenance was **appended** (B835); a magic-word check flagged nine
  carried items that each gave a good reason **in different words** (B844).
  > **Strip emphasis, blockquote markers and whitespace before matching; match on the property, not
  > the rendering.** A lock that reads formatting is testing the typesetter.

  **And the normaliser must be IDEMPOTENT, not one-pass (fifth instance).** A single-level strip of
  `>` left a stray marker mid-sentence where the source nested them (`> >`). **A normaliser that
  handles one level of the thing it normalises is itself a literal lock.**
- **A gate that can only fail on ABSENCE cannot detect DRIFT (R36).** Four found this week:
  `log-changelog-paired` watched a file nobody wrote (frozen timestamp ⇒ could never fail);
  `review-actions` reported **0 open items when there were 13** (its regex stopped at the first
  continuation line); the lexicon ceiling was **self-referential**; and B840's `SEALED` was vacuous
  because the branch that could set it was unreachable. The 2026-07-29 restart-resistance audit
  missed all of them **because it only checked what happens when an input goes missing.**
  > **Any gate whose output is a COUNT or a MATCH must assert against an independently derived
  > total.** A count that only ever compares itself to its own source cannot notice that the source
  > moved.
- **A label-lock is not a lock (B828, 2026-07-30).** `test-vacuity` catches tests with *no*
  assertion. It does **not** catch a test that asserts over **literals the test itself defines** —
  e.g. `reasons = {...three strings...}; assert len(set(reasons.values())) == 3`, which verifies
  that three different strings were typed and can only fail if someone edits the dict to repeat one.
  **The question is not "does it assert?" but "what would have to be true in the WORLD for this to
  fail?"** If the answer is "nothing outside this file", it is documentation wearing a test's name.
- **A bounded falsifier declared before its governing theorem is retrieved is not yet known to be a
  falsifier (2026-07-29, the Dirac campaign).** The campaign designed the E34 trap in *advance* and
  caught the spin-count instance of it — then walked into a different instance of the same family:
  a falsifier whose terminating branch turned out to be **excluded by a theorem nobody had looked
  up**. The flaw was not in the reasoning; it was in the **ordering**. The campaign correctly
  insisted on a literature gate and then placed it *after* the falsifier it governs. **Retrieve the
  governing theorem first; only then is a kill branch known to be reachable.** A falsifier that
  cannot fire is decoration, and it is worse than none because it advertises a rigour the design
  does not have.
- **Apparatus-inflation (E34).** Before attributing a conclusion to the object, name the largest
  structure the derivation passes through and ask whether the conclusion is already a property of
  *that*. For an instrument, ask whether the pattern is the tool's own footprint.
- **An instrument that works but cannot be found has failed.** Review 33's sharpest finding was not
  a broken artifact but a correct one: the stagnation oracle (`scripts/atlas/query.py`) worked, was
  honest about its own selection effects, and was reachable from **zero** entry points at exactly the
  moment it was needed. **No gate catches this**, because nothing was wrong with the artifact. When
  you build an instrument, the same commit must put it in the path of the seat who will need it.
- **The commensurability rule (B803, adopted 2026-07-29; CORRECTED 2026-07-29 at review).**
  *A step that depends ONLY on the invariant trace field, the invariant quaternion algebra, or
  arithmeticity is a statement about the COMMENSURABILITY CLASS. A step that depends on the GROUP Γ
  itself is not.* The discriminator is **what the statement's input is**, not whether the field
  appears somewhere upstream.
  - **CLASS** — trace field, quaternion algebra, arithmeticity, and what follows from those alone:
    the ramified prime 3, `SL(2,𝔽₃) = 2T`, **the E₆ label**. m003 shares m004's field `ℚ(√−3)` at
    identical volume (verified), so these tie **by construction**.
  - **MANIFOLD** — anything whose input is Γ: **character varieties `Hom(Γ,G)//G`** (commensurable
    groups have *different* ones), cohomology, torsion at the E₆ exponents, homology, knottedness
    and hence **amphichirality**, congruence data, and the **spectra**.
  - **The first draft of this rule said "everything downstream of the field", which swept in the
    representation theory and was wrong.** Consequence: `CLAIMS` P49/P51 are **not** scope-inflated —
    P51's *"ρ_prin's deformation space in the figure-eight's E₆ character variety"* is correctly
    object-level, because a character variety is built from Γ₄₁, not from ℚ(√−3).
  - **Prior art the first draft missed** — the programme reached this two months earlier from the
    other side: **B302** (the generation ℤ/3 is in the *commensurator*, not the object — Neumann–Reid,
    since m004 is *the* arithmetic ℚ(√−3) knot), **B307** (no hyperbolic knot has a C₃ trace field —
    a theorem, closing the single-knot route), **B486** (hexagonal-cusp route refuted). B803 supplies
    *why* the chain is class-level; B302/B307 supply *what lives in the class* and *what provably
    cannot live in the object*.

- **Apparatus-inflation (E34).** Before attributing a conclusion to the object, name the largest
  structure the derivation passes through and ask whether the conclusion is already a property of
  *that*. For an instrument, ask whether the pattern is the tool's own footprint.
- **An instrument that works but cannot be found has failed.** Review 33's sharpest finding was not
  a broken artifact but a correct one: the stagnation oracle (`scripts/atlas/query.py`) worked, was
  honest about its own selection effects, and was reachable from **zero** entry points at exactly the
  moment it was needed. **No gate catches this**, because nothing was wrong with the artifact. When
  you build an instrument, the same commit must put it in the path of the seat who will need it.
- *[2026-12-26: struck. The three rules above stand here a second time, and the one below in its first wording, which was withdrawn on the day it was written; the corrected rule is above.]*
  ~~**The commensurability rule (B803, adopted 2026-07-29).**~~ *Any derivation step routing through
  the invariant trace field, the invariant quaternion algebra, or arithmeticity is a statement about
  the COMMENSURABILITY CLASS, not about the object.* m003 and m004 share `ℚ(√−3)` and are
  commensurable (verified), so everything downstream of the field — the quaternion algebra, `2T`,
  **E₆ via McKay**, the three 27's, the cascade, the V₄ torsor — ties for the sister *by
  construction*. Only homology, knottedness (hence **amphichirality**), congruence data and the
  **spectra** are manifold-level. Decidable by inspection; it retroactively explains B727. No gate
  can check whether a *mathematical* derivation routes through a commensurability invariant.

**The mechanism that actually works for these is the PREREGISTRATION**, and this is not a slogan —
it was measured. B799's prereg declared in advance that an all-COMPUTED outcome would be a *warning
sign*, and when the result came back with five honest downgrades, that pre-commitment is what made
the outcome interpretable instead of self-congratulatory. A prereg forces the judgement **before**
the answer is visible, which is the only moment at which judgement is cheap.

So: **for anything judgement-shaped, seal a prereg with a two-outcome criterion.** That is the
closest thing to a gate that judgement admits.

---

## Restart resistance — verified, not assumed

The register is worth nothing if a fresh seat never finds it or a fresh clone silently loses it.
Both were **tested in a clean `git clone`**, and both were initially broken:

- **All 16 gates run in a fresh clone**, exit 0, no setup. ✔
- **Discoverability was BROKEN.** the gitignored session pointer file sends a new seat to `WORKING_RULES.md`, and that file
  mentioned **neither** the gates nor this register — zero hits. A seat could work indefinitely
  without learning the enforcement layer exists. `WORKING_RULES.md` now names both.
- **Three gates were FAIL-OPEN**, verified by deleting the very files they guard in a fresh clone:
  `knowledge-index` **passed** with `knowledge/INDEX.md` deleted; `review-actions` and
  `views-fresh` **both passed** with `REVIEWS.md` deleted. All are now **fail-closed** — a gate
  whose subject has vanished reports failure rather than silence. Re-verified by deletion.
- **`docs/PRACTICES.md` is now protected by a second, independent gate**: because
  `WORKING_RULES.md` and `CHANGELOG.md` cite it by path, deleting it trips `path-refs` as well as
  `practices-register`. Linking it from the entry point made discoverability and enforcement guard
  each other — an accident worth keeping.
- **Known and accepted soft-skip:** four gates that read git history report "git unavailable —
  skipped" outside a git checkout. That is an honest limitation, not a hole: a zip download
  genuinely cannot verify git facts, and a fabricated failure would be worse. It is recorded here
  so nobody rediscovers it as a surprise.

## A correction must be propagated to the document's companions (B848, 2026-08-02)

A multi-document delivery arrived where **the same failure occurred twice**: a claim was corrected
in one document, and the companions shipped in the *same bundle* still carried the withdrawn
version.

- the eigenvalue count was corrected to **17** in the final handoff's own error list, while
  **four of six documents still said 43**;
- the Riley polynomial was corrected in the master handoff, while the E6 probe still stated the
  form that correction withdrew.

**Both corrections were honestly recorded. Neither reached the documents that used them.** A
reader opening any single companion gets the withdrawn claim with no signal that it is withdrawn —
which is strictly worse than never having found the error, because the error now carries the
authority of a document that lists its own mistakes.

**Rule:** when a claim is corrected, the correction is not complete until every document in the
same delivery that *uses* that claim has been updated or explicitly marked. An error list is a
record, not a fix. Same shape as `RETRACTED` withdrawing only its **own** headline.

## A true identity can prove the wrong half (B848, 2026-08-02)

`S A S⁻¹ = adj(A)` for symmetric A is true, was verified symbolically, and was used to conclude
"no arrow". It cannot: `det S = +1`, so it supplies the **amphichirality** conjugator, while "no
arrow" needs the **det = −1** one. The counterexample was already inside the same document's own
table — a symmetric matrix with an arrow.

**Rule:** when an argument establishes an existence claim, check *which* of the case's two
branches the exhibited object lands in. A correct conclusion resting on a mechanism that proves a
neighbouring statement is the hardest defect class to see, because every individual step verifies.
This is the "hypothesis nobody listed" failure, and it survives symbolic verification.


## Every sealed digest is recomputed at gate time — GATED (`seal-digests`)

**Rule (adopted 2026-08-20, from the audit seat's two-routes relay after Review 47's
E47).** At gate time, every digest recorded in `docs/SEAL_LEDGER.md` is RECOMPUTED from
the file it claims to certify and compared. Append-only semantics: the LAST ledger row
per path governs, so corrected-by-append rows supersede wrong cells above them;
branch-side and path-as-prose rows are skipped.

**Why route-agnostic.** Two independent corruption routes appeared in two days — E47
(a digest retyped by hand at seal time; caught by Review 47's protocol-integrity
spot-check) and E48 (a bulk identifier remap rewriting hex INSIDE a digest, weeks
after write; re-derived on main from the audit seat's E844 at their request — the
class lives in ERROR_LEDGER as a first-class row, not buried here) — and neither route's
procedural fix catches the other. Recomputation does not care how a digest got wrong.
The pipe-don't-retype discipline (R47-1) stands as the write-time hygiene; this gate is
the read-time verification that subsumes it.

## The seal carries its own provenance — GATED (`seal-provenance`)

**Rule (adopted 2026-08-08, from B946's adjudication of the solo seat's handoff 6).** Every
preregistration sealed on or after 2026-08-08 must name, *in the sealed text*, two things:

- **`BANKED IDENTITY:`** the banked identity this pipeline reproduces inside itself before any
  new number is read; and
- **`PRIOR ART:`** the bank grep / `query.resolutions_for()` run at **design** time.

**Why this and not a new gate.** The banked-identity gate already existed in `docs/TOOLBOX.md`
as a design pattern. A seat with full repo access proposed it mid-session, skipped it, and then
spent nine sections computing a quantity its own banked theorem forbade — and separately
duplicated a sealed arc for want of one grep. **A skipping problem is not fixed by adding
another gate.** It is fixed by making the existing requirement a field that must be present
before the seal hashes, which is the only moment where it can bite. Older seals are exempt by
construction: a rule cannot bind text sealed before it existed.


## LAW_MAP rows carry their arc's scope — GATED (`lawmap-scope`)

**Rule (adopted 2026-08-08, from B965's audit).** A LAW_MAP row citing an arc whose
**verdict** carries four or more scope markers (*only for, scope, assumes, not established,
conditional, up to, one-prime, not certified, not claimed, post-hoc, inferred, cited not
re-derived, screened, necessary-not-sufficient, limits, does not*) must carry **at least one
scope marker of its own**.

**Why.** The B965 audit found 165 rows, 5 flagged, **all five written the same day** — and in
**every** fix the arc's own verdict was *correct and properly scoped*. **The loss happened in
the compression step**: turning a verdict into a one-line row drops qualifiers. This is the
first gate here aimed at claim **scope** rather than at numbers, hashes or file presence —
the class of error that, until now, only a human ever caught.

Calibrated on that audit: it flags all three rows the audit had to fix, and passes the row
the audit adjudicated as already correctly scoped.


## A retraction is not done until the sweep is clean — GATED (`retraction-sweep`)

**Rule (adopted 2026-08-08, L139 from B965).** **Retracting a claim does not retract its
instances.** When a claim is retracted: register its phrase in `docs/RETRACTED_PHRASES.md`,
then run the sweep until it is clean. A retraction is **not complete** until both are done.

**Why.** B964 retracted the bare use of "VEV" and wrote a rule. **One hour later** the LAW_MAP
audit found that exact error still live in a row written the same day — and when the sweeper
was first run over all **2,210** tracked `.md` files it found **B962's own FINDINGS still
asserting both retracted claims, in its title and body, with no banner at all.** The
retraction had never reached its source.

The sweep distinguishes **use** from **mention**: the phrase may appear inside a retraction
record, a correction banner, a quotation of what was formerly claimed, or a test enforcing
its absence. Incoming panel reports (`PRIOR_ART_*.md`, `O3_PRIOR_ART.md`, `DRAFT_FINDINGS.md`)
are **evidence, not our claims**, and are exempt on the same principle as another seat's
scripts.

**Limitation, stated:** a phrase registry can only police wording specific enough to be
unambiguous. Broad phrases (e.g. "the Standard Model algebra") need **correction banners**,
not greps — `docs/RETRACTED_PHRASES.md` records which retractions are handled which way, and
why.


## A retraction that never got a row is invisible — GATED (`retraction-debt`)

**Rule (adopted 2026-09-14, B921-9b).** Every arc whose `arc_verdict.json` says
`verdict: RETRACTED` is **NAMED in `docs/RETRACTIONS.md`, on a line that also carries a
retraction verb.** The verb requirement is what stops a bare incidental mention (*"see B731 for
the index table"*) from discharging the debt: the row has to **say** the arc was retracted.

**Why.** Twelve arcs are RETRACTED; **five had a row.** The other seven were corrected properly —
each carries a correction banner in its own FINDINGS, written at the time — but the correction
never reached the index, and **the index is what a reader consults who never opens that arc's
file.** That is precisely the hazard `docs/RETRACTIONS.md` names in its own preamble: *"a reader
of an old FINDINGS could still act on them."* It compounds: `RETRACTED_PHRASES` is populated
**from** this index, so an unwritten row also means the retracted wording is never swept for.

**Every gate was right to be green.** `retraction-sweep`'s rule is *"registered retracted phrases
must not appear as live claims"* — **the content of rows that exist.** This is the same shape
`relay-debt` was built for in L143, and that gate's own introducing comment had already written
the sentence: *"`lawmap-scope` and `retraction-sweep` police the CONTENT of rows that exist;
neither notices a row that was NEVER WRITTEN."* **The corpus named this gap for itself and then
closed it on one surface only.** It stayed open on the second for four weeks, under a lead row
(B921-9) that was pointing straight at it.

**The general form, now stated three times:** *a proxy checked in place of the thing it stands
for.* Here the proxy was **the sweep being green**, standing for **the retraction being
recorded**.

**Scope, deliberately narrow.** This gate judges **existence**; `retraction-sweep` judges
**content**; they are complementary by construction. It does **not** demand a row for a merely
*superseded* arc — `supersession-backlinks` covers those, and draws the line in its own words:
*"superseding an arc is not retracting it, and the 12 RETRACTED arcs are a separate, deliberate
act."*


## Render before banking — NOT GATED (a human obligation)

**Rule (adopted 2026-08-08, from cc3's render audit, B975).** For any arc whose product is a
**field**, a **spectrum**, or a **set of points**: **render it once before banking.** Not for
presentation — **as a check.**

**Why.** Two defects (a truncated move set documented as complete; a global phase never pinned,
leaving "Re f" an arbitrary rotation) sat latent in code that had **already produced banked
results** and had passed **three §16 review passes, a shakedown, and 58 hours of certified
computation**. Neither surfaced while computing — *a number off by a phase still looks like a
number, and a truncated-but-sufficient move set produces exactly the right answer*. **Both
surfaced within an hour of somebody trying to draw the output.**

This is the complement to `lawmap-scope` and `retraction-sweep`: those catch **claim drift in
prose**; rendering catches **structure drift in numbers** — the class certified numerics absorb
without complaint. The same audit also produced the day's one unlooked-for observation (the
horoball radii are 1/(2N) for N an Eisenstein norm — ℚ(√−3)'s arithmetic visible as sphere
sizes in the cusp packing).

**Not gateable.** "Did you render it" cannot be checked automatically. This is a human
obligation and is recorded as one.


## Every substantial arc is represented somewhere — GATED (`representation-sweep`)

**Rule (adopted 2026-08-08, L143 from B976).** Every **substantial** banked arc — non-instrument,
PROVED or NEGATIVE, `claim_one_line` ≥ 500 characters — that is cited on **no** synthesis surface
must carry a disposition in `docs/REPRESENTATION_TRIAGE.md`: **PENDING** (a debt), **PROCESS**
(correctly absent from an object atlas), or **SURFACE** (the arc *is* a surface).

**Why.** B976 measured it: of 60 arcs banked in B800–B880, **39 were cited on no synthesis
surface**, and **only 1 of the 12 cascade-closure arcs** appeared anywhere. Among the missing was
**B864, which derives hypercharge** — while a ledger row written five days later called
hypercharge *"OPEN — the sharpest available target"*, sending a lead, a literature panel and a
running workflow phase after a solved problem.

**The repo lost nothing. The summaries forgot.** This is the third of the day's three gates, and
the one the other two could not have caught: `lawmap-scope` and `retraction-sweep` police the
**content** of rows that exist; **neither notices a row that was never written.**

**Calibration note.** Substantiality is measured by **claim length, not file size**. On the block
that was actually lost, a 6 KB file-size floor catches **1 of 11**; a 500-character claim-length
floor catches **11 of 11**. B864's FINDINGS is 3.7 KB — short and dense. A seat writes a long
claim line when there is a lot to say.

**Limit.** The gate enforces that an unrepresented arc is *known*, not that it is *rowed*.
Thirteen arcs currently sit at PENDING — that is a recorded debt, not a discharged one.

## Read the code before rebuilding it — MANUAL (a discipline, nine instances in one session)

*(Count updated 2026-08-12: at least three further corpus-level instances this window — B632's walked-and-dissolved cubic re-asked as an open question; B961's frame.py nearly rebuilt; rep27.json nearly re-derived. All three arcs carry double-digit inbound citations: not obscure, unretrieved. Gate-candidate against the atlas.)*

**The rule.** Before building an instrument, **open the files that would already contain one** and
read them. Not `grep` for a claim about them — **read the source**. A claim line says what an arc
*concluded*; the source says what the repo *can do*, and those are different questions.

**Why it is written down.** On 2026-08-09 this failed **nine times in one session**, twice
expensively:

- **B1006 cell D** re-ran B922's parked-H4 axis. The protocol's P3 prior-art step *was* executed —
  and it grepped **claim lines**, so it missed the check sitting in B922's **FINDINGS body**.
- **B1007** rebuilt a Maass solver from scratch **while a working, sealed, arb-based 25-digit one
  sat on main** at `frontier/B878_maass_upper_window/branch_cell9_rung1_v2.py`, carrying **B922's
  own seal hash**. Worse, the new arc then claimed a **cost overturn against B798** that B798's own
  sentence refutes — *"a different numerical stack (arb/mpmath Bessel, mp linear algebra)"* — and
  that the working solver disproves by existing. **Every one of the four defects in the failed
  rewrite is fixed in the working source, with the reason written in a comment.**

**The shape, and it is always the same:** the seat forms a belief about what the programme *lacks*,
then builds against that belief without checking it. **The belief is the thing to check first**,
because it is the one input nothing downstream can correct.

**The check, which costs about two minutes.** Before writing an instrument:

1. `grep -rl` the **code**, not the docs, for the primitives it would use (`bessel`, `svd`,
   `mp.dps`, the object's name).
2. Read any hit's **docstring and comments** — this repo's working sources document their own
   traps, and both B792 and the cell-9 solver name the exact fix B1007 needed.
3. If an arc banked a number, find **the script that produced it**, not the arc that received it.
   `B922_lambda2_receipt` is a *receipt*; the computation lives in `B878_maass_upper_window`.

**Why it is not a gate.** No gate can know what a seat *intends* to build. What a gate can do is
assert an instrument **exists** once found — so `tests/test_b1007_arb_maass.py` locks the presence
of the working solver, turning "we have no high-precision solver" from a false belief into a **test
failure**. **That is the pattern to copy: when a false belief costs an arc, lock the fact that
refutes it.**

## The suite runs parallel; serial is the certificate of record — the ARBITER RULE (B1018)

**The rule.** `scripts/run_suite.sh` runs the lock suite under xdist (`-n 12`) by default —
qualified by B1018 (correctness clean; the one run-1 failure was a baseline-delta the
anti-file-drawer lock was *right* to raise). **Serial (`--serial`) remains the certificate of
record: any parallel-vs-serial disagreement is a FAILURE, investigated and never shipped.** The
qualification is bench-specific; a material environment change (python, xdist, core count)
re-qualifies before parallel certificates are trusted again.

**Why it is written down.** The suite grew 33 min (Review 11) → 60–87 min, and the growth is
corpus-linear. The measured dividend on this bench is **1.42×** (~18 min/merge) — honest and
modest: twelve sympy workers on eight physical cores are cache-bound, not embarrassingly parallel.
**The number to distrust is a parallel run that disagrees with serial by even one test** — that is
never noise; it is a shared-state lock, and it gets a name and a fix before anything ships.

## A concession is not made until it is propagated — same batch (the window handoff's procedural finding)

**The rule.** A defect conceded in an exchange (relay, protocol round, review) is **not conceded**
until the correction lands in the conceding seat's own banked record — the arc, the row, the
claim line — **in the same batch as the concession.** The worked failure: C6/C12's "licensed by
theorem" was conceded in the Phase-2 exchange and left standing in the published Phase-1 arc;
the relay corrected it, the record did not, **and no instrument catches that** — a relay is not
the record. Sealed files take the addendum-beside pattern; everything else takes the edit.

## Maintaining this file

This register is itself gated — `practices-register` checks **both directions**:

1. every row marked **GATED** names a gate that actually exists in `scripts/gates/gates.py`; and
2. every gate in `scripts/gates/gates.py` appears somewhere in this file.

Direction (2) is the one that matters for drift: **a gate added without a row here would make this
register quietly incomplete**, which is precisely how `knowledge/INDEX.md` lost four entries. The
same both-directions check that fixed that fixes this.

When a practice is agreed in conversation, it is **not** agreed until it has a row here.

## No living document misrepresents the current state — GATED (`doc-currency`)

**The rule.** A registered *living document* — one a reader forms their picture of the programme
from — must not lag the corpus. `doc-currency` (B984) measures, for each, the **newest arc it
cites** against the **newest arc that exists**, and fails past a per-document tolerance.

**Why it exists.** `ROADMAP_TOE.md` described the programme's position as *"the kinematic/symmetry
frame is forced arithmetic"* for a month after B862/B863/B864 made that false. `THE_SM_VERDICT.md`
shipped omitting **eleven of the twelve** cascade arcs and contradicting two banked results. Neither
was caught, because **every gate checked arcs, and no gate checked surfaces.**

**The measure is deliberately crude and honest.** Newest-citation lag is a proxy: a document can be
current and cite nothing recent, or stale while citing a fresh arc. It is a *prompt to read*, not a
proof of staleness — which is why the failure message says a stale surface is **owed a read**, not
that it is wrong.

**Two visible pass-throughs, and neither may be silent** — B982 found seven gate exemptions resting
on an audit that never named them:

- **`frozen`** — an in-file marker `<!-- doc-currency: frozen -->` for records, dated snapshots and
  superseded files kept for provenance. **Reported on every run.**
- **`DECLARED_DEBT`** — names *what* is owed and *when* it was declared. **Printed on every run**,
  and `tests/test_doc_currency_gate.py` fails if the set changes. **A debt is not an exemption.**
  *(Corrected 2026-10-01, B1437: from 2026-08-09 this sentence, the checker's own comment and the
  generated verdict view all cited a lock that did not exist. The lock was written on the day the
  absence was found. ERROR_LEDGER E84.)*

**Standing debts declared 2026-08-09:** `docs/TOOLBOX.md` (**613 arcs stale** — and the pre-compute
protocol says read the toolset before any important probe, so this is the highest-priority debt on
the board), `CLAIMS.md` (129), `docs/THEOREM_LEDGER.md` (63), `docs/GUT_REQUIREMENTS_LEDGER.md` (31).
*[2026-12-26: all four are settled. The toolbox is frozen and its live half is `docs/TOOLBOX_LIVE.md`; the other three are closed or retired at their
heads. `scripts/checks/doc_currency.py` holds no declared debt.]*

**Where the rest of the obligation lives:** `docs/BANKING_PROTOCOL.md` — the full banking checklist,
the independent-verification requirement, and the decadal review's room-by-room currency reading.

## A front page states no current fact its source contradicts — GATED (`doc-facts`)

**The rule.** A present-tense statement of a fact on a front page must match the fact's source. The front pages are
README, ROADMAP, MAIN_GOAL, INDEX, CAMPAIGN_STATUS and MASTERPLAN. The first fact checked is the GENESIS version: "`GENESIS.md` is at
vX.Y" against GENESIS's own header. Past-tense and dated mentions are history and are not checked. Facts are added to the
checker; its patterns are never weakened.

**Why it exists.** `doc-currency` measures recency and cannot see a stale statement next to a fresh citation. The README
cited B1792 while its opening banner said "`GENESIS.md` is at v1.14", three weeks after v1.59. The owner asked on
2026-10-28 how every document is kept current (P-417). The split adopted the same day: facts are fixed at each landing,
by script and a one-line edit, and prose at each decadal review.

**The failing path:** `tests/test_doc_facts.py` (registered in `tests/GATE_CONTROLS.json`).

## Never mutate the tree while the suite is running — MANUAL (a discipline, not a gate)

**The rule.** Once a full `pytest` run starts, the working tree is **frozen** until it returns. No
`atlas.py`, no `views/generate.py`, no edits — not even ones that "can't matter".

**Why it is written down.** On 2026-08-08/09 this was violated **three times by the same seat**, and
each time it produced the *identical* artefact: `test_atlas.py::test_render_regenerates_the_map`
failing at collection position ~18, because the atlas was regenerated mid-run and the test read a
half-updated tree. Each violation cost a **~57-minute** run.

**Why it is not a gate.** A gate would have to detect a running pytest and block writes, which means
either a lock file every tool must respect or a filesystem watcher — both heavier than the failure
they prevent, and both new machinery to maintain. **The honest treatment is a named discipline with
its symptom recorded**, so the next seat recognises the artefact in one glance instead of debugging
a phantom test failure.

**The symptom, so it is recognisable:** a suite failure in `test_atlas` or `views-generated` that
**passes when re-run standalone**. That combination means the tree moved under the run. The result
is not a failure — it is a **void run**. Re-run it; do not "fix" anything.

**The sequence that works:** do all the work → regenerate → gates green → *then* start the suite →
do nothing until it returns → commit.

## Every relay carries a disposition, or it is invisible work — GATED (`relay-debt`)

**The rule.** Every seat-to-seat relay has one row in `docs/RELAY_LEDGER.md`: **BANKED** (the row
**names the arc**, so the claim is grep-checkable), **DECLINED** (the row says **why**), or **OPEN**
(a debt, with an age, escalated by name past 21 days). **A relay with no row is the failure state:
invisible work.**

**Why it exists.** Branch protection preserves **files**. Nothing preserved **findings**.
`CC3_TO_CC_2026-07-28_rank4_response.md` answered the ι-status question in July, never reached main,
and **L114 was then promoted asking a question that relay had already answered** — costing a full
campaign to rediscover. The loss audit caught this class once and it was actioned three ways (B909,
B920, B921, branch protection); **it recurred anyway, because every one of those fixes preserved
files.**

**Design credit: cc3 (2026-08-09), re-implemented and verified on main rather than merged, per
integrate-don't-merge.**

**It caught invisible work on its first run:** `CC3_TO_CC_2026-07-22_p3_complete.md` (removed from the tree 2026-11-13; in git's history, last at `5e7f335c9`), tracked in the
repo root with no row, carrying a P3 verdict (8 CLOSED / 6 HELD / 7 EXPOSED) with no trace on main.
**18 days old — the oldest live debt, and exactly the shape that lost L114.**

**Who may mark what.** A seat may seed its own relays **OPEN**. **A seat may not mark its own relay
BANKED** — that is marking your own homework. BANKED is the *receiving* seat's judgement and its row
must name the arc.

## Every seat branch is read within 21 days, and every seat item has a row — GATED (`harvest-debt`)

**The rule.** `docs/HARVEST_LEDGER.md` carries a `## Pins` table: per seat branch, the commit main last READ it up to — a receipt,
advanced only by a landing that read that far. `scripts/checks/harvest_debt.py` (B1307) compares every seat branch with its pin,
maps the changed paths to seat item ids by the seat's own convention, reconciles the ledger against each seat's OWN index both
ways (index ids without a row = BACKLOG; rows resolving to no index id = STALE), lists seat-branch relay files without a
`RELAY_LEDGER` row, and reports mirror lag. **An unrowed item changed on a branch more than 21 days ago fails the push.** Under
`gates.py review-due` the check runs `--strict`: a review opens with the debt and cannot close with unread seat results
(MASTERPLAN v3.1 §1a rule 3).

**Why it exists.** A request or a result that lives on a seat branch reaches main only at a harvest, and nothing counted the hours
in between: three numbering collisions and three relay lags in eight days (the SM seat's range note unanswered while main issued a
numbering relay it never saw; the cloud's memos 156–189 found by fetching, nine days late; the physics seat's relay of R64–R72 with no
row for three days because the relay-debt grammar named other lanes). The relay-debt gate ages relays that have rows; this one ages
the branch.

**It counted on its first run (2026-09-09):** 494 seat-index ids on nine branches, 428 without a row, 348 seat-branch relays without a
row (131 of them the July cc3 lane, named in B921's manifest and rowed nowhere), two seats already past main's pins, two mirrors behind.

**Both sides, before adoption.** Five synthetic plants (a NEW item reported, a harvested one not, a missing index id in BACKLOG, a
stale row flagged, 22 days fails / 20 does not) and a live pin-override control that grew one seat's NEW sets by exactly the ids of
the commits entering the range. The check grades nothing; it counts. Reading and grading stay the harvest arcs' work.


## The foundations are stated once, and every result says how far it reaches — GATED (`genesis-cited`)

**The rule.** `GENESIS.md` is the one statement of the foundations for every seat: the principle, the grammar, the
generated state space, the root and its selectors, the frames, the gaps and the open forks, each with an ID and a
status. Pages that used to state the genesis carry a pointer to it and keep their proofs. The old axiom letters are
never used bare (the uniqueness theorem's A6 is minimality; P019's is orientability). From B1454 on every arc's verdict
file and every kill-graph entry carries a scope tag — frame, object, reach, hypotheses — and a negative blocks only
where its tag reaches (WORKING_RULES, the rule of 2026-10-02 on scope, with the owner's words).

**What the gate checks.** The page exists and its version has a log entry; the eight pages that used to state the
genesis point to it; every GENESIS ID used on a living surface or in an arc from B1454 on is one the page defines. The
scope tag is checked by `tests/test_arc_verdict_schema.py`.

**Why it exists.** The genesis was stated in three labelings whose letters collide, on pages last touched in May and
August; three seats found the collision independently on one day. And negatives computed on the root alone were being
read as statements about the programme. Lock: `tests/test_genesis_gate.py` (the gate fails four ways and passes one).

## An arc says what it looked at before it claimed anything — GATED (`seen-first`)

**The rule.** From B1454 on, an arc's FINDINGS.md carries a section "Seen first": the repo sweep it ran
(`scripts/checks/topic_sweep.py`, whose VERDICT line is the citation, with the arcs it then read) and the literature it
searched and read, a source's own statement with its hypotheses and not its abstract. The gate fails when the section is
missing, cites no sweep, or says nothing of the literature. The same rule binds what a seat says to the owner
(WORKING_RULES, the rule of 2026-10-02, with the owner's words).

**Why it exists.** Statements of absence and of novelty were being made from a seat's working memory. On 2026-10-02
three were made to the owner in one answer and each was contradicted by arcs banked in August; the same day a lead was
found to have called a theorem proved for a case its hypotheses exclude, from the abstract (B1450). Lock:
`tests/test_seen_first_gate.py` (the gate fails three ways and passes one).

## Every point a review raises has a row, a disposition and a queue slot — GATED (`point-debt`)

**The rule.** `scripts/checks/point_debt.py` reads `docs/POINT_REGISTER.md`. Every point raised by a review, an audit
lens, a seat intake, a census or the owner gets a row the day it is raised, with one disposition (DONE naming where;
QUEUED naming a slot of the register's single queue; LEAD naming an L-number and a slot; OWNER; DECLINED with a reason).
The IDs run without gaps and their count is a frozen floor, so a row cannot be deleted. A DONE row must name an arc or a
path that exists. A QUEUED or LEAD row unmoved for 21 days fails unless it carries `ESCALATED(YYYY-MM-DD: next action)`.
Every gate run prints the open count and the next slot.

**Why it exists.** The owner, 2026-10-13: "we come up with conclusions like the ones from this session, we clarify the
picture, but fail to address all the points we made, and get lost to one of the multiple things we have to deal with.
then over and over." Relays, seat items and leads were aged; a point raised in a review or audit was not, and survived
only as prose. Opened with the 72 points of the 2026-10-13 frame audit and intake.

## The total-inputs scoreboard beside "0 of 19" — GATED (`inputs-scoreboard`)

**The rule.** `scripts/checks/inputs_scoreboard.py` reads `docs/total_inputs_scoreboard.json` and renders
`docs/TOTAL_INPUTS_SCOREBOARD.md`. Each frame that claims rows of the 19 (and beyond) lists every joint it stands on, typed
FORCED-BY-MAIN or VERIFIED-BY-MAIN (earned only if the basis names a THEOREM_REGISTRY or LAW_MAP row that exists) or
BORROWED (CHOSEN, FITTED, MEASURED-INPUT, ANSATZ, FORCED-CLAIMED, REFUTED, UNKNOWN); a joint counts once however many
rows it feeds; the identification price is printed with them. Every gate run prints the headline; the gate fails if an
earned joint names no existing row or the page is stale. Progress means the borrowed totals fall.

**Why it exists.** The owner's ruling of 2026-10-29 (P-418): "0 of 19" alone hid the drift — about thirteen discrete
choices were added after B1600 against two removed. And the owner, 2026-11-04 (P-661): a seat may work to a looser
standard if it names every unearned joint, so that a complete picture with its borrowed joints can show which joints to
earn; main relabels each joint itself (B1834).

## The brainstorm rules: direction leads age, hosts cannot close over children, drafts land, owner calls listed — MIXED (adopted 2026-11-04, the owner's ruling on P-659, B1833)

**The rule.** WORKING_RULES' THE BRAINSTORM RULES: M1 direction leads age at 21 days (point-debt rule 7); M2 and M3 a host
cannot close over an open child or merged row (rule 8); M4 the carry scan (report-only until 2026-11-18); M5 a review's
ranked leads become action items (the review template); M6 every open OWNER row printed at every run and audit-room drafts
land or are declined within 7 days (rule 9); M7 a retired frame's ideas translated or declined, and a fit-capacity frame
card needs the owner's word to become the main line (MANUAL).

**Why it exists.** The owner said on 2026-11-04 that the most important leads from the brainstorms kept being forgotten. [In plain words since 2026-11-12 (the owner's ruling of 2026-11-11 on his messages; register rows P-796 and P-825): this line quoted him.]
B1833 measured about 65 ideas with no carrier and twelve mechanisms of loss; the owner adopted all seven rules.

## Every open lead and every arc left OPEN is aged, on a ratchet — GATED (`lead-debt`)

**The rule.** `scripts/checks/lead_debt.py` reads `docs/OPEN_LEADS.md` and every `frontier/*/arc_verdict.json`. A lead (a
`## L<n>` heading that carries no closure marker) or an arc at `verdict: OPEN` older than 21 days is **stale** unless its
own text carries `ESCALATED(YYYY-MM-DD` — or, for an arc that is open by construction, `OPEN-BY-DESIGN(`. The stale counts
are held to two frozen baselines that **may only shrink**: a count above its baseline fails the push; a count below it
prints a reminder to lower the constant. A dateless open lead is stale. A lead number carried by two open leads is a
collision and fails outright. (Owner's decisions of 2026-09-18: a ratchet rather than an immediate failure; leads and
OPEN arcs both.)

**Why it exists.** The record aged relays and seat items and nothing else. A deferral is written as a lead or as an arc
left OPEN, and neither was aged: on 2026-09-18 one seat deferred twelve items in a day into those two places and every
gate stayed green. The diagnosis first offered — that registering a lead resets the leads file's clock — was wrong in
mechanism (the doc-currency watch was inert for another reason) and is recorded as such in the plan this gate comes from.

**It counted on its first run (2026-10-01):** 75 headed leads, 65 open, **43 stale**; 92 arcs at OPEN, **85 stale**. Those
are the baselines. It also caught, as its first failure, two lead numbers each naming two live leads (L222 and L223,
both introduced on 2026-09-18; renumbered L226 and L227).

**Lock.** `tests/test_lead_debt_gate.py`: the closure marker is a marker and not the word in a title; the failure path is
proved against the real register under a far-future clock; the gate is registered.

## The naming gate (proposed at B1033; the day's three same-symbol collisions)

2026-08-11 produced three instances of the corpus's dominant error class in one day —
"θ-even" naming both the F₄ exponents and B1011's mirror set; tone(5) conflated with
mirror(8); "flavor" sealed onto an algebra B1033 adjudicated as chiral. The class (B980:
*the algebra was always right; what failed is what the symbols denote*) is caught today by
TERMINOLOGY rows after the fact. **The generative fix, proposed as an instrument follow-up:
a naming gate at bank time** — any arc introducing a named group, value set, grading, or
index declares its referent against the TERMINOLOGY registry, and the gate fails on an
undeclared collision with an existing name. Until the gate exists, the practice is manual:
**name a new object by its defining equation in the same sentence as its label** (the
window handoff's L154 clause, generalized).

## Point-of-use citation (registered at B1033/B1038; the corpus's measured retrieval defect)

The record's defect is not lost work but work cited everywhere except where it is needed
(measured: a banked arc with 38 inbound citations went unconsulted by the adjacent
same-operator arc; the fourth crossing used "CP phases" six times citing zero arcs of the
object's own CP-phase body). **The practice: an arc's FINDINGS cites the corpus's own
body for every load-bearing term it uses** — before sealing, ask of each key term "where
does the record already speak about this?" and cite it or record the search. The
checkable gate-shape (a future instrument): key terms in a new FINDINGS resolve against
the TERMINOLOGY registry and the atlas's motif index.

## A "no match" is not a finding until a second source agrees — MANUAL (gate candidate)

(B1001, applied at the audit seat's cost this window: seven instances, three species.)
*A search that cannot run returns exactly what a search that finds nothing returns.*

**Sub-clause (2026-09-02, B1235 — THE ABSENCE RULE, WORKING_RULES):** a second source is necessary, not sufficient. Before
"X does not exist on any branch / in the repo" is written, `scripts/checks/absence_sweep.py "<term>"` runs over every
remote head (filenames and content) and deleted-in-history, and the sentence cites its output. Six instances of the
un-swept absence are logged as ERROR_LEDGER E54; two were this bench's.
Sub-clauses: run both φ and phi; verify the tool ran; `head`/`tail` is a window, never a
population; check the flag's unit (occurrences vs lines).

**Sub-clause (2026-09-15, B1410 Addendum 1 — "STILL OWED" IS AN ABSENCE CLAIM IN THE FUTURE TENSE.)**
The rule above triggers on *"X does not exist"*. It did not trigger on **"X is still owed"**,
**"X remains open"**, **"nothing has done X"** — which assert the same absence and carry the same
cost. **They are absence claims and the sweep is owed before any of them is written.**

*The instance, and it is this seat's.* B1410 was sealed and banked on the claim that B861's
registerability definition was outstanding; it had been **paid six weeks earlier at B871**, whose
headline is literally *"the cascade's last owed definition is paid"*. `already_banked.py --wide` was
run twice before sealing — on the arc's framing, never on **the claim that carried it** — and run
afterwards on the load-bearing phrase it returns B871 third. **Run the sweep on the sentence the arc
rests on, not on the sentence the arc is about.**

*Why the general rule bites here:* the corpus's own record of a debt lives in the arc that INCURRED
it, and that arc has no reason to be updated when the debt is paid elsewhere. So a debt's own record
is **structurally** the most likely place in the corpus to be stale — E53 pointed at the one file a
reader would most trust. B861:61 said "still owed" for six weeks after it stopped being true.

## Assert the ordering, not the threshold — MANUAL

(B1002.) *Re-fitting a floor to each new N is fitting, not testing.* A count dressed as
a defect rate is the same error one level up.

## Gate every export against a number you did not compute — MANUAL

(B961.) *A wrong-dimensional space is not obviously absurd; on an unbanked question the
wrong answer looks like a finding.* Every subspace/rank export reproduces a banked value
before any new number is read (applied end-to-end in B1036).

## Ask whether the quantity moves under the gauge — MANUAL

(B647 c3 · B884.) *Only what survives the rescaling is content; the rest is the
pipeline's pivot order.* The census (B1038-verified) shows the banked record already
passes; the practice exists so it stays true.


## claim_drop.py outputs are CANDIDATES, never verdicts — instrument status (2026-08-12)

Held-out validation (the audit seat, item 6, this bench's record of it): real precision
~11% held-out vs 57% tuned — E29's law on the instrument's own numbers; two FP modes
fixed (heading-as-fence; retraction-as-fence), 62 → 30 candidates; the subject-mismatch
mode is a human call by design. **Any figure from this instrument is a candidate rate;
the honest adjudication question is "does the claim line assert something the arc's own
body explicitly refuses" — never "is there a fence somewhere in the body."** The fresh
held-out slice (B101 B109 B111 B120 B125 B126 B139 B145 B148 B158) is reserved — named
by the instrument's author, who must not adjudicate it.

Instrument staleness (2026-08-12, from the Field Ladder's verification): an instrument
built on a branch — a ladder, census, or atlas — sees main only as of its last sync.
**Date-stamp the sync in the instrument's header, and read every absence it reports as
"absent as of that sync."** Species instance: B1034 (banked on main days earlier) was
invisible to the Field Ladder; the miss was structural, not a search failure.

The decoy control (2026-08-12, the odyssey's Task C — its methodological keeper):
premise-level attacks on a registered frame carry evidential weight only against a
sealed decoy null. The audit seat pre-committed a deliberately-wrong premise swap,
sealed the reading "≥ 2 decoy refuters ⇒ K0", and its own headline finding — the S034
modality strike — demoted itself to VACUOUS when the corpus handed the decoy the same
refuters ("found it the way a metal detector finds the beach"). **Pre-commit the decoy
BEFORE the sweep; an attack that fires on a frame built to be wrong says nothing about
the frame under test.**

The sweeper gets swept (2026-08-12, the odyssey's coda; the audit seat's adopted
phrasing): a claim from a trusted seat, amplified because it was well-put, is the
failure species no synonym set catches — **verify-don't-trust binds to the PREMISE
regardless of who supplied it.** Species instance, both directions in one thread: the
banking seat's two-field compositum line (dropped the √−7 leg; B704 banks three) was
amplified unchecked by the audit seat as "the most valuable single line"; caught only
when the B704 grep ran. Twin species: window-read-as-whole struck twice in the same
thread (both seats truncated B733 one line above its explicit B704 bridge citation).

Provenance of debts and blockers (2026-08-13, from species #13 and #14 — one rule,
two faces): **a debt row carries its COMMISSIONING SOURCE the way a law row carries
its arc** (the manual misattribution survived both benches' ledger discipline
because ledgers police shrinkage, not provenance); **a blocker row carries its
BLOCKING REASON, one of {theorem, missing datum, fence, not-run}** — a row that
cannot name which is a NOT-RUN until proven otherwise ("blocked" and "not-run" are
different words this corpus had been spending as synonyms; the scrutiny's score:
seven blockers examined, four were not blockers, and none of the three genuine ones
was a wall). Enforcement: MANUAL at write-time; a gate-shaped check is a digest-
window candidate.

## Currency read 2026-08-20 (B1083–B1095; three practices minted by this run)

1. **Gate pre-checks run on the STAGED state, and artifacts land by explicit filename**
   (the B1090 near-leak, E39's gate catching it twice): the attribution gate scans
   TRACKED files — a pre-check before `git add` proves nothing; and a scratchpad glob
   (`staged/../*.py`) swept 200+ session scripts into a public-bound commit. Land by
   name; pre-check after staging; a silent grep is not a scrub pass — the gate's own
   pytest checkers are.
2. **Prize-first registration** (the owner's importance-vs-evidence correction, L174's
   worked template): rigor labels grade EVIDENCE and are stated per-cell; the PRIZE is
   stated first, in plain language, at its true size. A gate that makes the biggest
   prize sound like a chore is steering attention.
3. **Differential-first preregistration for experimental lanes** (the audit seat's
   warning, adopted at L173 after B1095's computation): before any lab comparison, the
   prereg's FIRST paragraph states what standard theory (here gap labeling +
   bulk–boundary) already forces for the same configuration, and where we differ —
   B724's look-elsewhere discipline transposed to the experimental lane. The computed
   differential, not the raw counts, is the prediction.


- **The `identifications` declaration + `identification-register` gate, a RATCHET
  (2026-09-01; B1231, from this bench's own two failures in one session).** The
  programme's dominant error mode is IDENTIFICATION — gluing two structures whose
  labels match, in different places, without a map (B813; B1223, whose one-line kill
  *"Direct is not semidirect"* is the template; and B1228 + B1230/C-5b, committed one
  cell apart). By **B1225 the object CANNOT identify**, so an unearned identification
  is an **unpriced observer input** and the parameter count is a lower bound until it
  is earned. Rule: `identifications: [...]` declared in `arc_verdict.json` (required
  from B1231 on), a row per identification in `docs/IDENTIFICATION_LEDGER.md`, and
  `gate_identification_register` enforcing **completeness, never judgment** — every
  declared identification has a row, and the UNEARNED count may not **increase**
  against `docs/IDENTIFICATION_BASELINE.json`. **Deliberately a ratchet, not a
  blocker:** a hard block while anything is UNEARNED would make the fastest path to
  green *marking things EARNED*, pressuring the very judgment the gate protects (the
  B1222 shape, turned on ourselves), and would deadlock unrelated work behind a
  research question. UNEARNED is the correct resting state for honest open work.
  Tool: `scripts/checks/identification_audit.py` — and its recall is **partial by
  design and asserted as such in its own selftest**: it finds explicit correspondence
  claims, *not* bare assertions, so it would NOT have caught the very error it was
  built for. Declaration is the mechanism; detection is a lossy net.
- **The `creates_law` declaration + `theorem-registry` gate (2026-08-21; R48-F1's
  response, the audit seat's sharpening adopted verbatim).** THEOREM_REGISTRY's
  standing same-PR rule went unenforced for 179 arcs because no gate read it. The
  naive mechanization (gate on verdict PROVED) was counted over-wide by BOTH seats
  independently (~600 audit/census rows would flood the register — "the register
  degrades in exactly the dimension it exists to serve") and was killed BEFORE being
  built. The adopted rule: `creates_law: true|false` declared in `arc_verdict.json`
  (schema-locked, REQUIRED from B1103 on; legacy omission = false), and the gate
  demands a registry row for every true. A self-declaration a gate reads beats a
  standing rule nobody reads. Registry backfill same bank: the audit seat's seven
  checked absences, THE CHAIN's unrowed [THEOREM] links, and the closing campaign's
  theorem banks (28 rows); the B920–B1082 remainder enters as the creates_law
  re-audit sweeps it — the boundary stated in the registry itself.

- **Respond-to-findings drafting is SCRATCHPAD-ONLY during certification (2026-08-21;
  E46 instance #4, self-caught).** An incoming finding (a relay, a review row) arriving
  mid-suite gets its response DRAFTED in the scratchpad and LANDED at fold-forward —
  never edited into the working tree while a certifying suite runs, however small the
  edit. The fourth instance was two doc corrections landed minutes into a running
  suite; self-caught, suite killed pre-push, folded forward under one fresh
  certificate. The envelope prescribed the remedy; this row removes the temptation.

- **Every gate-read requirement lands in the checklist a seat actually follows, SAME
  PR as the gate (2026-08-21; R48-F4, the audit seat's catch).** The creates_law
  field was gate-read and schema-locked but absent from BANKING_PROTOCOL's binding
  field list — F1's species one iteration up ("the gate exists, the protocol doesn't
  say it"). Fixed one line; the rule here is the durable part.

- **Document-negative scans carry a POSITIVE CONTROL (2026-08-21; B8109, the audit
  seat's R48 close — adopted for every future doc sweep).** R48's lag scan ran a 6%
  hit rate; its banner discriminator false-positived 7 of 13; and the
  overturned-claim scan returned a false zero until a hard-wrap bug was caught BY
  planting a known-positive. The rule: a documentation sweep's negative counts only
  when the instrument first recovers a planted true positive — MB12's bite-control,
  applied to documents. (Two false zeros in one review — an apostrophe and a
  hard-wrap — both caught by controls, neither by re-reading.)

## 2026-09-08 — two instrument notes from the chat1 relay

- **`git grep --all` does not mean all refs.** Git parses `--all` as `--all-match`; `git grep -l <pattern> --all -- '*.md'` searches NOTHING and returns 0 files for every probe. The chat1 seat got fourteen consecutive false ABSENT verdicts this way (eleven of the fourteen were already banked). Use `scripts/checks/absence_sweep.py "<term>"` (which enumerates the heads explicitly) — never a bare `git grep --all`; and run a positive control (a term known to be present) before trusting any zero. This is THE ABSENCE RULE's instrument clause.
- **A null from an uncontrolled instrument is not a negative** (the seat's proposed rule; it is MB12's second half — the criterion must be able to fire where the thing sought is known to live). Four instances across three seats in one day: an unconditional `ALL THREE CONTROLS PASS`, a two-armed PSLQ tautology, the `git grep --all` zero, and `spacetime64.py`'s printed 0 beside its own count of 2 (fc R49; B1140's re-adjudication is B1303's first item).
- **Every quoted string is grepped in its source before it ships** (E68).


## 2026-09-14 — DISCRIMINATION FIRST, and it is binding (B1408/B1409)

**The rule:** any proposal to compute a value for contact states, in its first paragraph and
**before any value is computed**, what precision would be needed to tell its answer apart from
the alternatives — against B1408's table:

| channel | must beat | needed relative precision |
|---|---|---|
| **value** (a `ℚ(√5)` reading) | the height-bounded candidates in its window — 198 at `ε = 10⁻¹`, 18 at `10⁻²`, **1** at `10⁻³` | **`10⁻²`–`10⁻³`** |
| **index** (an integer `n`) | the next integer, at `1/\|n\|` | **`10⁻¹`** for `\|n\| ≤ 2` |
| *available* (B856's bench) | — | *`10⁻¹`* |

**A value-channel row proposed without a `10⁻³` bench in hand is already answered.**

**Why it is a practice and not a preference.** R5 (kind) and R6 (the precision budget,
`N ≈ 1.43·d·log₁₀(H)`) have been **pre-seal requirements since CROSSING_REQUIREMENTS was
written**, and in practice both got checked *after* the value existed. The mirror-row campaign
spent three windows improving an accounting whose binding constraint was a factor of `10²` in
precision — and the check that found it took twenty minutes (B1408). B1409 then ran the same
inversion on a structural question and reached a verdict in one session.

**The general form:** *ask what would make the answer informative before computing the answer.*
When the question is a value, that is precision. When it is a structure, it is a control that
varies the thing that can break (**E67**) — B1409's `k`-sweep, not a repeat run on one object.

## 2026-09-14 — NINE ERROR CLASSES ARE ONE CLASS: name the proxy (Review 57 §5)

E72–E80 were minted in a single window. They are **one failure seen nine times: a proxy was
checked in place of the thing it stands for.**

| class | the proxy that got checked | the thing it stood for |
|---|---|---|
| **E72** | a symbol | its referent |
| **E73** | a rank | what it counts |
| **E74** | a seal | the rule's soundness |
| **E75** | a representation | the object |
| **E76** | a ledger line | the choice actually made |
| **E77** | a relation between two artefacts | either artefact's state |
| **E78** | a measurement | the thing measured |
| **E79** | a question's form | who can answer it |
| **E80** | a committed artefact | its reproduction |

E75 is the loudest only because representations are the most numerous proxies — twelve
instances, three mechanisms. **E78** (an audit reading its own report) and **E80** (a
verification pointing outside the repository) are the same error at the level of *instruments*;
**E79** (a decidable question escalated as a judgement) is the same error at the level of
*judgement*.

> **The practice: every check names the thing it is a proxy for, and states how the two could
> differ.** One sentence beside the assertion. It is cheap, and it would have caught all nine.

**It earned its keep the day it was written.** Closing Review 57's own action items produced
**three self-corrections in one pass, all of this shape**: a wall-audit premise taken from an
arc's text rather than from the ledger that had corrected it; a bootstrap test served by state
it was supposed to create (`/tmp/sweep` already populated — E78 exactly); and a branch-registry
audit that matched `git branch -r`'s full refs against a table which deliberately records
**leaves**, reporting three false gaps (E75 exactly, at the level of the audit). None was caught
by a gate. All three were caught by asking *what is this check actually looking at.*

## The review fires, and the owner alone may hold it — GATED (`review-fires`)

**The rule.** From twice its period — the 40th merge on main's first-parent line since the last review's anchor — the
decadal review is not a report but a block [CHANGED 2026-11-29, Review 91: this read "Past twice its period — 40
merges", and the gate fires at the 40th, not past it]: `review-fires` fails the push unless `docs/progress/REVIEW_WAIVER.md`
carries an owner's line `- waived <date> by the owner through <N> merges: <reason>` that still reaches. The 20-merge
counter stays as the due notice.

**Why it exists.** Review 58 ran 61 merges late against a period of 20 (Review 57 ran 44 late), and the counter
printed "DUE" through every push in between. A report nobody must act on is not a gate (the owner, 2026-09-18;
R58-1, approved 2026-10-02).

## A review is opened by the 34th merge — GATED (`review-opened`)

**The rule.** From the 34th merge on main's first-parent line since the last review's anchor, a push to main is refused
unless `docs/progress/REVIEWS.md`, after that anchor, holds the next review's block, opened:

```
## Review <n> (opened YYYY-MM-DD)

- **held head:** `<the commit the readers' copy is cut at>`
- **plants, SHA-256:** `<the SHA-256 of the sealed plant list>`
```

`<n>` is one more than the last review entered. The held head is a commit the pushed one descends from. A block followed
by its anchor-commit is a review entered, not one open. The commit that writes the block passes, since the block is in
its own tree, and so do the review's own commits until its entry writes the anchor. The 40 of `review-fires` stands as
it is.

**Why it exists.** Reviews 81, 84, 85, 87 and 90 were opened late, each at `review-fires`' refusal at the 40th or 41st
landing since the anchor, though a review is to open by the 34th. The count was printed at each push, and no push had to
read it (R90-5, main's M93, 2026-11-29).

## A lock's own module is its own, and a test leaves shared state as it found it — GATED (`lock-own-modules`) and GUARDED (`conftest.py`)

**The rule.** An arc's lock imports no module of its own folder by bare name when another arc defines a module of that
name. It loads it by its path, under its arc's name (the `_own` of the seven locks mended at M96). A name only one arc
defines may still be imported bare. And no test leaves `sys.argv`, the working directory, or an arc's module in
`sys.modules` changed: the root `conftest.py` fails a test that does, after restoring them for the next. It restores
mpmath's precision after every test, as `tests/conftest.py` does for the tests under it.

**Why it exists.** In the full suite on a fresh clone the locks of B1965 and B1968 failed, and every landing was refused
on them (main's M96). Both passed alone.
- **B1968:** its `import reach` found B2003's `reach.py`, whose folder B2003's lock, collected after it, had put first on
  `sys.path`.
- **B1965:** its `import scan` found B1742's `scan`, already in `sys.modules`. `tests/test_b1745_the_frame_locks_on_main.py`
  loads B1745's `frame_locks.py`, which imports B1742's `scan`.

46 module names are defined by more than one arc. Eight locks imported such a name bare from their own folder.

## Carried action items age — GATED (`carry-age`)

**The rule.** At its third carry an action item is resolved (`[x]`), declined with its reason on its line, or waived
by the owner on its line. A `[>]` carried a third time with none of these fails the push. The fifteen keys already past
the limit on 2026-10-03 (`gates.CARRY_BASELINE`) are exempt at Review 58 only and due at Review 59.

**Why it exists.** Ten of Review 55's items were carried a fourth time unmoved at Review 58, one of them a sentence
still wrong on a living page; the carry-continuity gate (R50) sees that nothing is dropped and cannot see that
nothing moves.

## Every gate has a test that makes it fail — GATED (`gate-controls`)

**The rule.** `tests/GATE_CONTROLS.json` names, for every gate in `gates.GATES`, the test function that plants a bad
input and asserts the gate returns false; the gate checks the register is complete and every named function exists.
A new gate lands with its failing-path test and its row in the register, same PR.

**Why it exists.** Review 58 counted 15 of 34 gates named by no test and twelve whose checker had never been seen to
fail (R58-2); MB12 applies to the gates as much as to anything they police. B1461 wrote the twelve and six more, in
`tests/test_gate_failing_paths.py`.

## A review states its three core checks — GATED (`review-core`)

**The rule.** From Review 59 the latest review entry carries `fresh-clone: <PASS|FAIL> @ <commit>` (gates and the
reproduction belt run in a fresh clone, `review_tools.fresh_clone`, `--fresh-clone`), `sample seed: <anchor>` (the arcs
read in full drawn by the anchor, not chosen) and `gate controls: <n> registered`. `review_tools.render` prints all
three; an entry without them fails the push.

**Why it exists.** Review 58's own §10: it did not run a fresh clone, its sample was six arcs of 38 chosen by hand,
and it was written by the seat that wrote most of the window. Two of the three are now mechanical; the third is
declared.

## The seal ledger is current, and the seal gates read every seal — GATED (`seal-ledger-current`; `seal-provenance` and `seal-digests` repaired)

**The rule.** `docs/SEAL_LEDGER.md` is generated (`scripts/seal_ledger.py`) and must list every preregistration-style file on
disk (`seal-ledger-current`). `seal-digests` recomputes every digest the ledger records for a file on main, in both of the
ledger's row shapes. `seal-provenance` reads the sealed files themselves, not the ledger: every seal from B995 on carries
the two halves of the provenance rule — the markers `BANKED IDENTITY:` and `PRIOR ART:`, or from B1454 a "Seen first" and
a "Disclosed" section — except the 41 named in `gates.SEAL_PROVENANCE_BASELINE`, sealed text that is listed, not repaired,
and a list that may only shrink. A frozen seal leaves the list by **attestation**: `tests/SEAL_PROVENANCE_ATTESTATIONS.json` records, per arc, the two
quotes from its sealed text that state the halves in other words, and the gate accepts the arc only while both quotes are found in
the file (B1468; six attested, 35 frozen).

**Why it exists.** Review 55's R55-13/14/15 (2026-09): the gate iterated ledger rows of one shape, so 31 of 50 digests were
never recomputed and 41 of the 46 seals in the rule's range — including this seat's own of September — carried neither
marker while the gate printed ok (E66's shape; B1464, Review 59). The ledger itself had been ~530 arcs stale with nothing
watching it.

## No living page claims an outside verification — GATED (`pretense-phrases`)

**The rule.** PROVENANCE §0: all verification is internal. The phrases that would say otherwise ("externally verified",
"peer-reviewed", "third-party verif…", "confirmed by experts", "verified by an external …", "an external reviewer/audit")
are counted on living pages — ledgers and dated history exempt, a negated use (the disclaimers) not counted — and held to a
frozen baseline of zero. "Independently verified" is this project's cross-seat language, grounded by §0, and is not in the list.

**Why it exists.** Review 55 (R55-9) counted eleven ungrounded "an external reviewer/reader/audit" added in one window and
found nothing mechanical enforcing the phrase list; by Review 59 two live misnomers remained (TERMINOLOGY, STRATEGIC_SYNTHESIS),
fixed in B1464, and the gate holds the count at zero.

## A negative about one member says the member's name — GATED (`member-scope`)

**The rule (the owner's, stated since the first day and recorded in GENESIS v1.11, 2026-10-04).** The object is the family;
A5 selected a member. A NEGATIVE arc whose computation is on m004 alone writes "m004" (or "the knot member"), never "the
object cannot / impossible on the object / nothing in the object". The gate counts NEGATIVE verdict lines that say "the
object cannot" (and kin) without naming the family or a member and holds them to a frozen baseline of eight (B1157, B1338,
B1407, B429, B713, B760, B959, B960 — scope addenda owed in B1477), which may only shrink; a new one fails the push.

**Why it exists.** B1476's landing counted, by a reading of all 460 kills, 98 m004-only negatives against 30 family-level
ones, and 39 kills that say "the object" for an m004 result; every wall the programme hit and was discouraged by (B849's
2-torsion, B713's "chirality is not in the amphichiral object", the value doors) was a member's wall, and the family
carries what the member cannot (B1418's indices; B1474/B1475's spin swap on seven siblings).

## The listening log — a sealed report-everything run, with a base rate (adopted 2026-10-07, B1480; the web seat's method)

**The practice.** Instead of asking an object one question, run the principle's act step by step and record every native
invariant at every step, with the analysis fixed and sealed before the first step is computed. **Two conditions, both
from the method's own first day:** (1) the record is swept first, in its own vocabulary — the first log "largely
re-found the July breath campaigns" (B469, B470, B479, B596, B701, B732) because it was not; (2) a base rate is logged
beside the object of interest — the first log ran silver and bronze beside golden, and that is what showed that almost
everything the golden act does is shared. **Why it is adopted:** measured, not preferred — on its first day it surfaced
the walk m004, m206, s961, t12839, o10_150696, which led to the sign law (B1479). **What it is not:** a licence to
interpret; a log reports, and anything it suggests is sealed as a prediction before it is tested.

## Load-bearing mathematics is verified on the bench, published or not — MANUAL (adopted 2026-10-07, S65; the owner's rule of 2026-10-06, by way of the SM seat)

The rule is in `WORKING_RULES.md` ("VERIFY LOAD-BEARING MATHEMATICS, EVEN IF PUBLISHED"). In practice: a
preregistration and a FINDINGS page say which cited results a claim rests on; each of those is computed on the
instances used or named as a hypothesis of the scope; a reader's report on the literature is a pointer until the
sources are read here. First applications on main: B1477 (the longitude's trace sign computed on every lift), B1483
(the certificate validated on the manifold before it was believed), B1484 (the running coefficients derived from the
field content). Enforcement: MANUAL — the SM seat validates a `load_bearing` field in its verdict files; main has not
adopted the field.

## A computation is archived at the landing that reports it — MANUAL (adopted 2026-10-07, S65; the owner's instruction that no important computation be lost)

*[In plain words since 2026-11-12 (the owner's ruling of 2026-11-11 on his messages; register rows P-796 and P-825): this heading quoted him. The rule is unchanged.]*

**What happened.** On 2026-10-06 main reproduced sm:B1541 row for row and told the SM seat so in a tracked relay; the
380 rows themselves stayed in a session's scratch folder. The same day an unsealed check of B1477's residue at a longer
cutoff was run inline and survived only as one sentence in a plan. Neither was lost, by luck: both were found and
archived at S65 (`docs/handoffs/cc_2026-10-06_sm_b1541_reproduction/`; B1477's addendum of 2026-10-07 with
`residue_cutoff.py`).

**The practice.** A number that appears in a tracked page, a relay or a ledger row has its script and its output in
the tree at the same landing — under the arc it belongs to, or beside the relay that reports it — labelled with its
grade (sealed, post-seal, unsealed). An exploratory check that is worth one sentence is worth a script that
reproduces it. Before a landing, list the session's scratch folder and ask of each recent file whether a tracked
sentence rests on it.

## A count says where it came from, and a seat's result is built on only once verified — GATED (`seat-positive-verified`); the rest MANUAL (adopted 2026-10-07, B1487; the owner's statement that the programme depends on computing properly)

*[In plain words since 2026-11-12 (the owner's ruling of 2026-11-11 on his messages; register rows P-796 and P-825): this heading quoted him. The rule is unchanged.]*

**What happened.** The only generation-shaped reading at a hyperbolic point on any lane (sm:B1530, 2026-10-03) was read
by one seat for four days while three further arcs on that lane built on it; main's second route (B1485) came only when
the owner asked for an audit. And the lane's search for three had moved through covers of degree 12, 45 and 60 without a
rule that would have told a hit from a selection.

**The practice, four rules.** (1) Every count is reported with its cusp decomposition — the floor's k, m_A, b0 and which
cusps — so a number cannot hide where it came from. (2) No search over covers, characters or classes without a
pre-registered selection rule and a trial budget; a hit found otherwise is graded by `docs/THE_BAR.md` as a selection.
(3) A main arc that builds on another seat's result declares it in its verdict file (`rests_on_seat: ["sm:B1530"]`) and
every such item must carry a VERIFIED row in `docs/HARVEST_LEDGER.md` — **this is the gate**; a result read by one seat
may be cited, not built on. (4) GENESIS says plainly what a frame's count can and cannot carry (v1.15: the class index is
mirror-even for every module; the harmonic frame is spin-blind and its internal group contains the geometry's structure
group). Rules 1, 2 and 4 are MANUAL; rule 3 is gated with a failing-path test.

## The window's practices, B1608–B1626: what a landing reads, what a name is taken from, what a gate can see — MIXED (adopted 2026-10-09, Review 62 and its items)

Five practices came out of the weave's flavour window. Each answers a slip that happened, and each is named for where it
is enforced.
1. **A suite is read by its keywords and its exit status** (E87; GATED in practice by the landing step). S96 was
   committed with "0 failed" because a pattern's optional field defaulted to zero. Every landing since reads "N failed",
   "N passed" and "N skipped" separately and gates on `SUITE_EXIT 0`.
2. **A pattern is named from the computed object, never from the prediction it is hoped to match** (E65, B1625).
   B1620 called its T ⊗ T family "TM1" because P10 is TM1; the family's fixed column was (⅓, ⅓, ⅓), TM2. A fit's
   acceptance test is the stated test, with no slack. MANUAL.
3. **A post-seal change is disclosed on the arc's own page, with its sealed run or sealed hash kept** (R62-4, S102).
   The seal tool now reports such a change as disclosed and only an undisclosed one as a defect. Run on Review 61's
   window, it found two disclosures that had not reached the page. GATED by the review tool.
   [2026-11-10, B1864: from `76a4ff388` on, a change to a sealed-style file is also refused by the `seal-immutable`
   gate unless it is waived there by commit and path. The disclosure on the arc's own page stays required.]
4. **A main arc that rests on a seat's dossier item declares it, and the gate checks it** (R62-3, B1624). `rests_on_seat`
   accepts `sm:W<n>`. The first run caught B1606 resting on an unverified W19. GATED (`seat-positive-verified`).
5. **A relay is closed by the recipient's answer, in the ledger's own grammar** (R62-5, B1626). An outbound row closes
   as BANKED when every ask is answered, its note naming where and the arc that checked it. Otherwise it stays OPEN with
   the outstanding ask named. A disposition the gate cannot parse makes a row invisible. GATED (`relay-debt`).

## The window's practices, B1654–B1666: zeros, re-seals and the instrument's own domain — MANUAL (adopted 2026-10-16, S138)

Three practices came out of the field stage's last window. Each answers a slip that happened.
1. **A ratio is never read at one point of a function that has zeros** (E74, B1664, B1665). B1664's gate read the period
   phase as a ratio at one point, which became 0/0 where the instrument set D to zero in the cusp (593 threads). B1665
   moved the point to the period's lowest point, which is ω, where D also vanishes (22 threads). B1666's least-squares
   phase over two periods, which no zero can spoil, held on all 30 674 threads. An estimator is read over a whole period
   or region, never at a chosen point of a function with zeros.
2. **Every re-seal is reviewed, however small** (B1665). B1665's repair was one line and went unreviewed. A reviewing
   pass told to try the zeros would have found ω. B1666's pass did, before its seal.
3. **A repair to a sealed file is recorded the same day in the form the seal check reads** (E80, B1654, Review 64).
   B1654's relative-path repair was noted in prose, so the seal check read a disclosed repair as an undisclosed change.

## Review 65's practices: the premise audit and the built page — MIXED (adopted 2026-10-17, Review 65)

1. **Every review runs the premise audit on its sample** (resolves R64-2). Every "every", "only", "all", "cannot",
   "exactly", "forced" and "proves" in the sample's claim lines is read against the arc's own premises. The review's §4
   reports what over-reaches, what is stale, and any number that disagrees with its output. Reviews 64 and 65 ran it,
   and it is now a standing step. MANUAL (the review template).
2. **A built page is read, not only built** (E90). After a scripted edit, scan the sources for control characters and
   for command fragments left without their backslash. Read the build log's warnings (an oversized float, an undefined
   reference) as failures. Sweep the rendered text. A table longer than a page is a longtable. GATED for the paper:
   `papers/P9_what_a_grammar_fixes/checks/source_hygiene.py` runs in its `build.sh`, and
   `tests/test_p9_source_hygiene.py` proves it fails on each planted defect (R65-11).
3. **A sealed arc names both hashes** (from B1663, B1665, B1666 at Review 65): the preregistration's beside the seal
   commit, and the instrument's as the first line of ARTIFACT_HASHES. A reader takes the first sha printed as the
   instrument's. MANUAL.

## The paper frozen after draft 9 (the owner, 2026-10-20; P-203)

- The paper's draft 9 is a tagged release (`p9-draft9`). After it, the paper takes **errata only**: a mathematical
  error found by anyone gets a dated correction, and nothing else is written in.
- A result meant for a later draft is queued in the point register, not written into the paper.
- The author line carries the owner's name, at the owner's word of 2026-10-20 (P-202).
- **Why:** nine drafts in five days, the last outside reads found no mathematical error, and every new result was
  pulling the paper along at a full verification cycle each. The foundations questions (P-200, P-201) may reframe the
  paper, so they are answered first.

## The window's practices, B1685–B1707: a limit's regime, a sealed instrument's import, a long run's memory — MANUAL (adopted 2026-10-22, Review 67 and after)

1. **A limit is quoted with its regime.** A statement computed in a limit (B1654's large L, B1692's deep cusp) names the
   limit wherever it is used. B1691's massless first generation and B1692's bound of four were the large-L limit read at
   the canonical end, where L is of order one (corrected S164, S167); B1692's "the real part never matters" is the
   deep-cusp limit (Review 67, B1703's run). MANUAL.
2. **A sealed instrument is import-tested before its seal.** It is imported without computing (its module-level code
   runs, its main does not). B1699's sealed script failed at import after its seal; from B1702 on the check precedes the
   seal. MANUAL.
3. **A sealed lock re-derives its verdict cells from the stored output.** Every sealed arc of the window (B1694–B1702)
   re-runs its comparison live from the committed outputs and the pinned data, so an output edited after the read fails
   the lock whenever the edit changes a verdict (the reason R66-2 was declined at Review 67). MANUAL.
4. **Two numerical zeros are compared absolutely.** A relative comparison of two values at machine zero is noise;
   B1698's criterion check flagged its order-4 lines that way before the comparison was rewritten (disclosed). MANUAL.
5. **A long numerical run's memory is checked once.** B1707's first run held every per-call `np.eye` under the
   environment's NumPy and reached 36 GB before it was stopped; products are built from their first factor. Long runs are
   launched as tracked background tasks, never with a shell `&`. MANUAL.
6. **A lock never writes into the repository root.** B1428's lock ran a driver that writes to its working directory
   with the root as that directory (Review 67's R67-8); a lock that runs a script runs it in a temporary directory. MANUAL.


## The window's practices, B1740–B1747: a ledger row's shape, a runner's cores, a gate before a commit, a paused census — MANUAL (adopted 2026-10-24, S215)

1. **A ledger row is written in its table's full column count.** Main wrote harvest rows 1329–1351 in five cells; the
   harvest checker reads eight and skipped them silently for two days (an E28 instance found by B1306's lock at S205). A row
   is checked for its cell count before a landing; a parser that drops a row it cannot read says how many it dropped. MANUAL.
2. **A seat's relay that main has harvested past has a relay-ledger row, not only a harvest row** (the same lock, S205). MANUAL.
3. **The suite runner respects the owner's eight-core rule by default** (R69-3: `scripts/run_suite.sh` is `-n 8`, which
   `--changed`'s fallback inherits; a lock with a planted default). A post-suite rerun takes an explicit file list. GATED by
   `tests/test_suite_runner_cores.py`.
4. **The gates run before the commit, and a failing gate stops it.** At S214 a commit was chained after the gates without
   stopping on a failure (an ASCII pipe in a register note split the row); the suite was stopped and the commit amended. MANUAL.
5. **A paused sealed census is disclosed in both arcs and its outputs are scanned for local paths before the push** (B1740:
   the run log's one runtime line carried an install path, redacted before any push and disclosed). MANUAL.
6. **A mechanism claimed as new is swept in the record's own vocabulary for the object** (B1742's re-derivation of B1728's
   law, an E54 instance at Review 69): the sweep includes the equalities the mechanism states. MANUAL.


## Review 74's practices: identities before a census, the framing ledger kept, a filter is a look, carries by lineage — MIXED (adopted 2026-11-04, Review 74, B1831)

1. **A frame's proved identities are carried to every graded observable before a census is built on it** (P-563; the agy
   lane's 'Gate 0', the one methodological point of its November work that holds). B1739 had locked both sectors' light
   states to the Higgs's null vector before B1825's census was built, and the corner inversion that census found follows from
   that locking by algebra (B1826). The same holds for a card: S295's relation D, which the candidate family's own six fix to
   about 1%, was not on its card. Before a census or a card, list what the frame's identities force on each graded
   observable (an equality, an inequality, an ordering, a fixed value); each forced outcome is a consistency cell, graded
   first, and the census searches only what the identities leave open. MANUAL.
2. **Every new frame card or sealed card adds its framing commitments to `docs/FRAMING_LEDGER.md` in the same landing**
   (P-565; B1827): each commitment as an FL row with its status (FORCED, CHOSEN, READING, UNEARNED, UNSTATED), what it
   excludes and what it costs; a card that adds none says so. MANUAL.
3. **A filter that is a function of a graded target makes a scan a look** (E95). An exploration whose code reads no
   measured number, but which keeps or ranks its points by ∣V_ub∣ < ∣V_td∣, ∣V_ud∣ > 0.9 or a second-generation split of
   about 3 (the S289–S290 scans), has looked at those targets. Before a scan runs, its filters are listed against KIND_TABLE
   and the disclosed facts; a filter of that kind enters the scan in LOOK_LEDGER, and the targets are not untouched for any
   card it informs (GENESIS v1.61). MANUAL.
4. **A carried review item ages by its lineage, whatever its key** (E84; the carry-age gate's counter follows "carried
   from …", "before it …", "ex-…" and "carried to Review N as …"). GATED (`carry-age`, through `review_tools.action_loop`;
   `tests/test_review_tools.py`).
5. **An answer reaches the relay ledger the day it is harvested** (E53: the SM seat's relay §74 answered five of main's
   relays of 2026-10-13 the next day, harvest row 1116, and the five rows stayed OPEN for 22 days). When a harvest row
   records a seat's reply to main, the relays it answers move to BANKED in the same landing, with the row's number. MANUAL.
6. **The pin moves with the rows** (P-541): a seat's pin is at or past every commit its harvest rows cite on its line.
   GATED (`harvest-debt`, an integrity line; its selftest's sixth planted control).

## Review 75's practices: novelty swept in chat too, the six retired as a decisive cell, a pass decomposed, an orbit covered — MANUAL (adopted 2026-11-06, Review 75, B1844)

1. **A claim that something is new is swept first, in chat as in the record** (E54 ×4 in this window): main told the owner
   that the level-4 covariance (B1736), the order-5 lepton = down identity (B1728), a structurally fixed y_τ/y_b (P-597)
   and B867's transition (B295) were new. Each was on record. Before "found", "new" or "verified today" is said of a
   structural fact, `topic_sweep.py --full` and the register are swept; a fact on record is presented as "re-checked, on
   record as Bnnnn". MANUAL.
2. **The six are retired as a decisive cell** (P-708): no card whose decisive cell is the six alone is sealed unless it
   removes an input. They have carried more than 55 screens, and at B1841's row their specificity is structure (P-706).
   MANUAL.
3. **A pass on the six is decomposed before it is read as value evidence** (P-706): the quark-four read-out and the
   structural identities on its best row (the order dictionary's relations, D = c² on lepton = down rows), each as a
   labelled post-hoc read-out counted as a look. MANUAL.
4. **A control of a geometric search covers the whole orbit it claims, and is checked by a second method** (E52, P-717):
   the approximants' apex search over cyclic shifts alone (conjugation by L and R) missed the S-conjugates and returned
   the golden apex; the continued-fraction formula caught it. MANUAL.
5. **A check a pre-run note promises for the landing is a line of the landing's checklist** (B1839's PRE_RUN_NOTE:
   "the landing re-checks" the measured inputs' hashes; skipped at S305j, done at Review 75, unchanged). MANUAL.

## Review 76's practices: an instrument on a known answer first, folds scanned, a deep grid controlled, an asymptotic checked where used — MANUAL (adopted 2026-11-06, Review 76, B1848)

1. **A new instrument is run on a case with a known answer before it reads anything** (E52, many times in B1846–B1847,
   every one caught this way). B1846's solver reproduced B1295's |c₍₀,₂₎| = 4.260982635. B1847's modulus solver recovered
   a Fuchsian group's τ to < 2 × 10⁻⁴, and a 3D-inverted curved copy agreed. A reading from an instrument that has not
   passed its known answer is not reported. MANUAL.
2. **A level set is scanned for folds before it is parametrized as a graph** (B1847). The excursion's tube level folds into
   a helicoid about the core, the graph method's checks failed there, and `fold_scan.py` showed why. Count the crossings
   of each line of fixed (u, t) first. MANUAL.
3. **A grid that reaches below a domain's floor is controlled at the same settings** (B1847). Extending the grid exposed
   missing small faces. The s = ¼ control, valid at t ≥ 0.25, failed at t ≥ 0.15, so no tube value from the deeper grid is
   used. A setting change is validated on a control before it reads the target. MANUAL.
4. **An asymptotic formula used at a small parameter is checked against the exact value there** (E93, the B1012 ruling).
   R2's exp(N·Vol/2π) is the figure-eight block's leading asymptotic. At N = 5 the exact block is 46 + 2√5, a factor of
   10 larger. MANUAL.
5. **A test's tolerance comes from the stated errors, not from the first value seen** (E29, disclosed in B1846). The
   symmetry test's fixed 0.12 was replaced by a χ² on 20 degrees of freedom after a 0.0002 miss. The replacement is
   principled and passes; the order of events is disclosed. MANUAL.

## Review 76's items worked: a control that can fail, the seal-order class frozen — MIXED (adopted 2026-11-06, S306h)

1. **A control is shown able to fail before its pass is read** (R76-3, B1842's C-T). The first C-T compared two calls
   that the instrument reduces to identical inputs, so it passed at 7.5 × 10⁻¹⁶ whatever the law. Its claim, the same
   matrices up to phases, was also false: ∣Y∣ differs by 7.9 %. A control that compares two evaluations checks that
   they differ after every normalisation the code applies. MANUAL.
2. **The sealed tests whose order git cannot show are a list that may only shrink** (R76-2, P-601). There are 79 of
   them, with rule and record in one commit, listed in `docs/SEAL_ORDER_UNSHOWN.md`. The gate recomputes the class from
   git and fails on a new member, on a row beyond the frozen ceiling, on a listed test whose order now shows, and on
   B1670's off-main order. GATED (`seal-order-unshown`).

## Review 77's practices: a carried value recomputed, the object's own group, weave or thread, a sweep's result banked, a map that checks its quotes — MIXED (adopted 2026-11-10, Review 77, B1860)

1. **A value carried from another arc is recomputed for the object at hand before it is written** (E58, P-751). B1852
   wrote L⁶RLR's Teichmüller apex at Re ½, which B1845 proved for the L⁵ family. The apex is at Re 0. A comparison
   sentence needs the compared value computed in the same arc, by a short exact script that is committed and locked.
   MANUAL.
2. **A bound or a count is stated of the group the object generates, not of a stand-in for it** (E93, B1859, P-604).
   B997 bounded all of SL(2, ℤ/(m² + 4)) and wrote the result of the subgroup the grammar's letters generate. B1221's
   addendum tabulated a 72-point grid of U(1) and wrote the result of U(1). Before a group-theoretic claim is banked,
   the generated group is computed on at least the first few members, and a continuous group is not replaced by a
   grid without a proof that the grid holds every solution. MANUAL.
3. **Every result says whether it is about the weave, a thread or a list, and a weave result does not rest on a
   thread** (E96; the owner, 2026-11-10; THE WEAVE). A value read at a picked point, on a picked thread or by a flat
   average is typed CHOSEN until a weight is derived. The closure map's builder refuses a weave result that requires a
   thread node. GATED for the map (`frontier/B1858_the_closure_map/verification/build_map.py`, with a planted
   failing-path test); MANUAL elsewhere.
4. **A result found by a sweep is banked or carried to the pages that state the opposite, with a date** (E53, B1859).
   The sweep of 2026-10-23 found the m = 4 counterexample and rowed it; the front pages kept the false form for
   eighteen days. A row that says "dated corrections owed" names the pages, and the correction is one arc with a lock
   on those pages. MANUAL.
5. **A map or ledger that quotes the record checks its quotes mechanically** (B1858). Each of the closure map's nodes
   carries a file and a quote, and the builder fails on a quote that is not in the file. A seat's file is quoted only
   in digit-free text, so that the check holds with and without main's mask. GATED by the arc's test.
6. **A seat's relay that reports an owner ask is checked with the owner once** (S306n). The physical lane's handoff
   reported one; main read it, said so, and took it up when the owner confirmed it in their own words. MANUAL.
7. **A stated error names the computation that gives it** (B1854, found by Review 77's reader). The arc wrote
   6.070 ± 0.010 where its own mirror pairs scatter by 0.006 and 0.023 and its fit has one single-sided point. An error
   bar is the output of a named procedure on committed numbers, or it is written as "about", with the scatter beside
   it. MANUAL.
8. **A page does not copy a live count from a generated file; and a correction is written where the corrected line
   stands** (B1858 and B1853, found by Review 77's reader). The map's page copied two counts by hand and both were
   wrong within hours. B1855's correction of B1853 sat in a note at the end while the ladder and the verdict line read
   as before. A page points to the generated file for a count, and a dated correction is marked at each line it
   corrects, the verdict line included (E53). MANUAL.


## Review 78's practices: a correction carried everywhere, a check that can fail, a refusal with its control, a sentence that is printed, a seal that covers what it hashed — MIXED (adopted 2026-11-11, Review 78, B1877)

1. **A correction is carried to every place the old form stands, and a lock says so** (E53 #39–#41). A lock that checks
   the new wording is present where the correction was made is half a lock. The other half reads the whole record for
   the old form and fails wherever it stands without the correction beside it. GATED for B1862's three forms by that
   arc's lock, with a planted control; MANUAL elsewhere: a correction arc names the old form as a pattern and sweeps
   `frontier/` and `docs/` for it before it lands.
2. **A check that prints True is shown able to print False** (E27; B1872's twins). Before a check is counted as a
   fact, the arc says what outcome would have made it fail. If none could, it is an identity and is written as one.
   MANUAL; the vacuity gate catches only the literal classes.
3. **A refusal lands with its planted control** (B1861, found by Review 78's reader: 24 of the programme builder's
   72 refusals had never fired in its lock). GATED for that builder: its lock runs every planting test with the
   builder recorded and fails on a refusal that was never issued. MANUAL for other builders.
4. **A gate's sentence reaches the reader** (B1874). A gate that passes under a waiver, an amendment or a partial skip
   says so in its sentence, and the runner prints that sentence whole. GATED (`result_line`, with a committed, waived
   violation as its test).
5. **A seal covers what it hashed** (B1874; the advisor seat's second re-audit). A file named in a list of hashed files
   does not change, and the list is not edited, deleted or moved. An amendment is a new list with the old entry named.
   GATED (`artifact-hashes`).
6. **A generated page is compared with its builder at every push** (R77-7). GATED (`closure-generated`). *[2026-11-11, B1883: the page that says how far the record is from the final reading is generated and compared the same way, after the two builders it reads.]*
7. **A live count in prose is absent, or a lock compares it** (Review 77's practice 8, broken within a day). B1861's
   findings hold one such line. GATED for that arc; elsewhere the practice of Review 77 stands as written.
8. **A relayed sentence of the owner is not a ruling for main** (P-768; the owner, 2026-11-10). Main records it as
   relayed, raises it with the owner only when main's work depends on it, and gives its own opinion when it asks.
   MANUAL.
9. **A reader returns commands, and main runs them** (the owner's rule for multi-agent runs, 2026-11-10). A reader's
   finding changes a state only after main has checked it at its source. Review 78's two readers found ten faults in
   five of main's arcs; all ten were right, and each was checked before it was applied. MANUAL.
10. **A question to the owner quotes the standing ruling on the same item** (the absence rule applied to rulings;
    found at this review). Before a question goes to the owner, the foundation and the register are swept for a
    ruling already given on that item, and the question puts it beside the new one. Main asked whether the tick is an
    act without quoting "even ticks observed" (2026-10-08), and over-read the answer. MANUAL.

**Three more, added on 2026-11-11 after the advisor seat's third and fourth re-audits (B1880):**

11. **A fetched seat is a read seat, at the same landing.** The gate for unread seat work allows 21 days and passed in
    silence meanwhile; a re-audit of main sat fetched and unread for eight hours while main landed twice. The gate's
    sentence now names every seat whose branch is past its pin and the runner prints it at every push. GATED for the
    printing (`harvest-debt`, `harvest_sentence`); MANUAL for the reading.
12. **A planted test plants what a person would write.** The gate for a sentence of arrival was tested with the plain
    sentence and passed its own test; "We claim that …" went through it, because an excusing word was matched inside
    another word. A control for a text gate plants the natural wordings and the near misses of every excusing word.
    GATED for that gate (`tests/test_arrival_phrases.py`); MANUAL elsewhere.
13. **An old line is frozen by what it is, not by how many there are.** A count lets one old line be traded for a new
    one, and a key that does not hold a file's present content lets a frozen file change again. A frozen entry
    carries its page and sentence, or its file's hash as found. GATED for the two gates mended here; the other
    baselines that are counts are listed under the audit's finding G14.
14. **One channel to the owner, and a question of fact is never put to him** (WORKING_RULES.md, the rule of
    2026-11-11; the owner asked main to settle it for good, main being the one seat that puts questions to him [in plain
    words since 2026-11-12; register rows P-796 and P-825: this quoted him]). A ruling sets a goal, a standard, an order
    of work, or says what he means. What the mathematics can decide is computed. What nothing can decide is a tagged
    postulate of main's, counted as an input. Only main puts questions to the owner, once, with the standing ruling
    quoted. It replaces practice 8's confirmation step: main enters what he said to a seat, lists it in its next
    report, and asks only where it conflicts with a standing ruling. MANUAL.
15. **A landing works the order, and names the package it advanced** (the owner to main, 2026-11-11, with the
    scoreboard page the advisor seat built from main's own files: "are u working according to this"; P-782). Main's
    answer was: inside the order, and not in its order. Every landing sat in a package, and what chose the next task
    was what a seat had pushed, so no package closed. From that date main takes its next task from the programme's
    order: the clean-up packages first, one at a time to done, each with its acceptance test. A seat's new relay gets
    its row at the landing and waits under its package, unless it re-audits the package being closed or the owner
    says otherwise. Each landing's report names the package it advanced and says whether one closed. And the order
    ends in one package: the programme's builder refuses a second package that nothing needs, with the old order
    planted as its test. MIXED.

## A negative is banked only after a second computation — GATED (`negative-second-computation`) in part, the rest MANUAL (adopted 2026-11-13, WORKING_RULES, at the author's instruction after B1918; P-842; the gate by the building session's card C19)

**The rule** is WORKING_RULES' of 2026-11-13: a NEGATIVE verdict is banked only after an independent second computation,
which its verdict file names in `cites_seat` by the words "second computation"; until then its verdict line says
PROVISIONAL and nothing is built on it; "not Y" is tested against Y's own definition; and after every wall the arc's page
says what the wall teaches. **The gate** reads, from B1923 on, every NEGATIVE verdict file: an entry of `cites_seat` that
names a second computation made (one named as owed, assigned, pending or not yet made does not count), or PROVISIONAL in
its verdict line; and a heading "What the wall teaches" in its FINDINGS. Its failing paths are
`tests/test_negative_second_computation.py`. **MANUAL:** whether the second computation is independent, that nothing is
built on a provisional negative, that "not Y" was tested against Y, and the re-verification of the negatives banked
before B1923 (the ledger `audit/negatives/2026-11-13/`).

**Why it exists.** B1918 banked a route closed from fits over a family of forms that did not hold the true one; it stood
for half an hour and was retracted the same day only because the SM seat, given the same step, found the exact formula
from its sealed calibration (B1919).

## A verdict line that claims a selection names its family — GATED (`selection-family`) (adopted 2026-11-12, B1905; WORKING_RULES, the rule "BEFORE A SELECTION OR A HAND IS CLAIMED")

**The rule (main's, in the working rules with B1905).** A selection is claimed only by a criterion that can fail, and the
page says which of the two families that have ever forced anything here it belongs to (B1204): a finite classification with
a test of membership, or a consistency condition that a candidate can violate. The gate reads every verdict line from B1905
on. A clause that says "selects", "picks", "singles out", "is forced" or "forces", with no word of denial or of condition
before it in its own clause and a value or a member as its object, is a claim; its page must name one of the two families.
The older lines are not read, and their count is printed: 114 on the day the gate came in, of which the page of one names a
family. Most are deductions the rule is not about.

**Why it exists.** B1905 read 511 arcs on selection and chirality: a measure settled no question of this kind and an extremum a
quarter of those it was asked, while the record had drawn the lesson in August (B1204) and put it in no governing page. Steps
1, 2 and 4 of the rule are MANUAL; the topic sweep prints the ledger of walls (step 1).

## The public face speaks no inner language — GATED (`public-face`) (adopted 2026-11-13, main's card C14)

**The rule.** The pages a reader outside the project opens use none of the record's inner words: owner, main as a person,
cc, seat, lane, relay, ruling or ruled, card, a session's name. A decision is a choice or a postulate and says what it fixes;
"confirmed", "verified" and "checked" are kept for a check that can fail and say which. The working record (the logs, the
register, the seats' pages, the arcs) keeps its words, and is labelled as the working record where the public face points to
it; the verdict ledger and the spine are labelled working indices. The gate reads the pages of its list, `PUBLIC_FACE` in
`scripts/gates/gates.py`, and holds the count of each word on each page as found on 2026-11-13; a count may only fall, and the
series of card C14 lowers each page to zero. "Main" in a phrase of plain English ("the main goal", "the main result") is
not counted.

**Why it exists.** A reader outside the project met the record's inner words on its front pages, and a decision read as if
an authority had confirmed it.

## A screen sits at the working precision, and an unsettled convention is run both ways — MANUAL (adopted 2026-11-19, B1962 to B1964)

**The rule.**
- **Screens.** A screen that sets points aside as degenerate is tied to the working precision of the code it reads,
  never to a fixed small number. For frame C that is 10^−(dps − 5), with dps = 30 + 2y as the frame sets it. Before a
  screened run is read, its count of points set aside is checked against a control the record already holds.
- **Conventions.** When a convention the result may depend on is not settled (the sign of c in frame D1), the card runs
  every option and states, before the run, what each outcome would mean. It does not choose one first.
- **Hash records.** A script's hash taken before its run is kept in a markdown table with its UTC time and a note. A
  hash taken before an amendment stays in the table, marked as superseded, and the lock checks the script against the
  last hash recorded for it.

**Why it exists.**
- **B1963's first run set all 295 points aside,** order 5's included, which B1946 classifies cleanly. Its screen,
  1e-30, sat above the frame's own hierarchy, about 1e-65 at height 30. The run was kept as void, the screen amended
  before the second run, and the expectations left as they were.
- **B1962 ran c = +2 and c = −2 together.** The outcome did not depend on the sign, so the result needs no convention.
  Choosing one first would have left the result conditional on it.
- **The hash records:** a record kept as a text file of hash lines is read by the artifact-hash gate as a seal list.
  A superseded hash in such a file then reads as a broken seal.


## A seat's own code makes a reproduction, an exploration that shapes a card is stated in it, and a symmetry test takes each input's law from the record — MANUAL (adopted 2026-11-25, B1982 to B2005)

**The rule.**
- **Reproduction against verification.** When main checks a seat's claim by running the seat's own function, even with main's
  code built on top, the result is REPRODUCED, not VERIFIED. It moves to VERIFIED only when the same facts are recomputed on
  main's own implementation. The verdict file cites the seat's function in `cites_seat`, not in `rests_on_seat`.
- **A seat's package is checked by changing what it declares.** Check it against the choices it lists, and every choice it
  does not list: the length of a chain, its start, the wall, the thread. Its claim of zero parameters is then read in the
  record's sense. Discrete structure counts.
- **Explorations are disclosed.** A computation made before a card to design it (a group's order, a hand derivation, a quick
  look) is stated in the card and in its hash record. The card's predictions are only those the exploration did not
  compute.
- **Pairing counts check multiplicities.** A count of modes or factors "paired" between two spectra must check that the
  multiplicities suffice. Where an exact identity is available, it replaces the count.
- **A symmetry test takes each input's transformation law from the record** before testing (the end law of B1921 and B1724
  for frame C). A failure may be the test's own missing law, not the object's.

**Why it exists.**
- **B1982:** frame C "failed S" only because main's test read the canonical end's table outside its domain without the
  record's end law. With the law, S holds to 6e-16, and the withdrawal went through every page that had repeated the failure.
- **B1999:** main first called two of the agy lane's results "true, exactly". They had been checked on the lane's own frame C
  function, and the seat-positive gate refused the arc until they were graded as reproductions. Changing the package's chain
  length and starting sheet showed that its hierarchy follows those choices.
- **B2002:** the first count of paired modes read 24 of 24 while one null mode was unpaired. The exact identity
  p_neutral(2x) = 2^d (x² − 9) x S(x) settled it.
- **B2005:** the group orders that shaped its card were computed before the card. The card states this. Of its
  predictions beyond the exploration's reach, the order at mod 243 failed as worded.

## A verdict file passes the schema's test before it lands — GATED (`verdict-schema`) (adopted 2026-11-26, Review 81's item R81-3; register rows P-810 and P-881; built by the building session at main's M48)

**The rule:** every `frontier/*/arc_verdict.json` passes `tests/test_arc_verdict_schema.py`: the required fields, the
closed verdict enum, `instrument` and `creates_law` as booleans, the id matching its folder, the identifications from
B1231 on and the scope tag from B1454 on, and the kill graph's scope tags. **The gate** runs that test's own checks on
every verdict file, so the rule stands in one place. Its failing paths are `tests/test_verdict_schema_gate.py`.

**Why it exists.** P-810: the full suite of Review 79 found eleven verdict files landed in one window with scope keys the
schema does not have; the test refused them, but it was not a gate, and a landing ran only the locks it touched. Until
now main ran it by hand at every landing that added or changed a verdict file.

## Every card of the queue holds the queue's schema — GATED (`queue-schema`) (adopted 2026-11-26, the framework's thin path, patch T1; register row P-885; built by the building session at main's M54)

**The rule:** every file under `queue/cards/` is one claim card's record, `Q<nnnn>.json`, and holds the schema of
`scripts/queue/queue_schema.py`: its eleven fields; a seat code of the form `fam<n>-v<n>-<effort>-<nn>`, never a name and
never readable as a code of the inputs scoreboard; and an append-only history that opens at FILED and moves only along the
queue's moves, the intake's moves made by the runner alone. A returned card is never moved again; it is refiled as a new
card that names it. **The gate** reads every card in the checkout; the command reads the queue's branch with `--ref`. Its
failing paths are `tests/test_queue_schema.py`.

**[ADDED 2026-11-26, the thin path's patch T4 (custody):** the same gate reads the runner's sighting log,
`queue/SIGHTINGS.jsonl`, for its form, and along the checkout's history it checks that the log is only appended to and that
no card's fixed fields or past history change (`scripts/queue/custody.py`; failing paths in
`tests/test_queue_custody.py`).**]**

**Why it exists.** Draft 1 of the framework (§ 9, agreed by the author on 2026-11-26) puts every claim card through one
queue, written by a runner and read by peers, banking seats and the landing tool. The queue is the record of who moved a
card and when; a record that any writer could bend would make every later check rest on nothing.

## The known failures may only shrink — GATED (`known-failures`) (adopted 2026-11-27, the framework's thin path, patch T10; draft 1 section 9; register row P-885; built by the building session at main's M54)

**The rule:** `queue/KNOWN_FAILURES.json` lists every test that fails and every gate that is red on main, as of a full suite
on a fresh clone, each with the register row that holds it and a line of why. Every entry names a row of
`docs/POINT_REGISTER.md`, and along main's history the list only shrinks. A landing that adds a failure or a red gate the
list does not hold is refused (`scripts/queue/baseline.py --compare`, which the landing tool calls). **The gate** reads the
list and its history. Its failing paths are `tests/test_known_failures.py`.

**Why it exists.** The draft (section 4) asks that a landing run the suite on a fresh clone or be refused, and on
2026-11-26 the suite was red on main: every landing would have been refused, or the rule ignored. A list that may only
shrink lets the rule bind now, and makes each standing failure a debt with its row.

## The plant ledger is sealed before its round and opened after it — GATED (`plant-ledger`) (adopted 2026-11-28, the framework's thin path, patch T12; draft 1 sections 4 and 9; register row P-885; built by the building session at main's M54)

**The rule:** each round's plants are written by main in `queue/plants/ROUND_<n>.json`, kept untracked, and sealed first:
the ledger's SHA-256 is appended to `queue/PLANT_SEALS.jsonl` in a commit of its own. After the round the ledger itself is
committed, which opens it. The seals are only appended to, their rounds go 1, 2, 3, ..., and every opened ledger holds its
form, hashes to its round's seal, was opened in a later commit than its seal, and never changes. Each plant names a
banking rule's shape (K2 and K4 to K10, `docs/roles/BANKING.md`), its stage, its source, its fault in one line, and the
verdicts that catch it. **The gate** reads the seals and the ledgers along main's history. Its failing paths are
`tests/test_queue_plants.py`. `scripts/queue/plants.py --measure` gives each seat's catches over its plants and the shapes
not yet planted.

**Why it exists.** Draft 1 (section 4) measures the peer stage and the banking seats by planted faults, so the review no
longer needs its own plants. A catch rate is only worth what the ledger is: a ledger written after the verdicts could be
fitted to them. Sealed first and opened after, it cannot, and a round with no plant is sealed all the same, so the seals
do not say which rounds had plants.

## A reading is fixed before the computation it governs, and a result may land before its tool — MANUAL (adopted 2026-12-23, B2045 and B2046)

**The rule:** a rule that decides whether a reading stands is fixed before the run that decides it. When the run is main's
own, the rule is sealed by its SHA-256 in a commit of its own and published with the arc (B2045: the rule for which waves
count as particles, sealed in S307k before the first turn). When a seat computes, the reading may instead be committed
in plain words before the card that asks for the computation, so that the seat reads how its answer will be read
(B2046: how level 16 is to be read, committed with B2046 before M142). Either way the record says what was seen before
the rule was fixed, and a later ambiguity is closed by the reading under which the claim falls.

**A seat's result and its tool land apart when they must.** A result may land on main's own recomputation of its deciding
part, with the seat's outputs copied beside it and hashed, while the seat's tool waits for a fault to be mended: a tool
lands only when its tests pass on main's machine (B2046: the builder's census of level 8 landed on 17 of its 18 deciding
bundles recomputed by the record's solver; its tool's rank test and its forked pool failed here, M142).

**Why it exists.** A reading chosen after the numbers can be fitted to them, and a tool that passes only where it was
written is not yet a tool of the record's.

## A sealed answer is met by a blind one before either is published — MANUAL (adopted 2026-12-23, B2047)

**The rule:** when main already holds an answer that a seat is asked to find, main seals it by its SHA-256 in the record
before the seat's card goes out, keeps the text off main, and publishes it byte for byte only after the seat's report is
pushed, with a test that hashes the published text against the seal. The comparison is point by point, and says where
the sealed text was silent (B2047: the sealed answer of S307j named the curve and both laws but had the triplet pending;
agy-002's blind M104 is first in the record on it).

**Why it exists.** Two routes agree only if neither could read the other: a blind seat cannot have fitted main's answer,
and a sealed answer cannot have been fitted to the seat's.

## A line that asks for a reading says so until the reading is in — GATED (`asked-and-in`) (adopted 2026-12-25, Review 100's R100-8; register row P-885; main's M169)

**The rule.** A row of the law map, the open leads or the point register, a line of an arc's page, and a verdict file say that a
reading is asked, under its card's number, only while the harvest ledger has no row that answers the card. When the row is
entered, the lines that asked are mended in the same landing. The least that does it is the row: "asked (M121; in, row 2179)".
What was asked, in the past tense, is history and stands.

**What waits.** `python3 scripts/checks/asked_and_in.py --waiting` lists the cards that a line says are asked and that have no row.

**What it cannot see.** A line that gives no card's number, an answer whose row does not name the card in its title, and whether
what is said of the answer is right. Cards are counted by each seat for itself, so a line that names no seat is read by the arc
or the register row that it shares with the answer's title.

**Why it exists.** Four rows of the law map said "hostile reading asked" for up to ten hours after the answer was in, and Review 99
had found the like. Run over main's 80 commits from 2026-12-22 on, the gate names those four, each from the commit that
brought the answer, and eight lines more that the review had not met; it names nothing else.

## What saves a line here is tried there, and a price is named by somebody who gains nothing — MANUAL (adopted 2026-12-25; B2082, B2083, B2086, B2087; register rows P-923, P-927, P-931)

**The rule.** *(1)* The list of what this line puts in is never told without the plain theory's beside it, counted by the same rules and for the same end. *(2)* A rule that takes a line off the one list is tried on the other
before anything is said of a saving; and a comparison shows every rule on every road, not each road under the rule that suits it. *(3)* What something costs is counted strictly by a seat that gains nothing by it, blind
to main's guess, which is under seal; until that count is in, a page gives what goes out and what comes in, and no sum. *(4)* A result is told to the author as unchecked as long as a blind answer or a hostile reading is missing,
and it is said which. The words "a reason for" and "not needed any more" wait for the hostile reader.

**Why it exists.** Main's own guesses in this window were all too kind, and always the same way: fourteen beside the plain theory's ten when it was fourteen beside nine (B2083, sm3's M45); thirteen of the nineteen numbers when it was none (B2086, agy-002's M152);
a list of twelve to fourteen when it was fifteen (B2085, M153); a reason for the three when it was a place for it (sm2's M41); a comparison with the plain theory under a rule used on one road alone (B2087, M155). None of
these was found by main, and none by a blind computation: they agreed with the seals. *A blind answer tests the sums. It does not test what is said of them.*

**What it cannot see.** A strict counter and main can share a way of cutting sentences apart; two counts that agree are not two rules. And no count says whether a line is worth what it costs (B2088, section 5).

## All documents are read for every tenth review, and an old debt is named at each — GATED (`documents-read`) (adopted 2026-12-25, the author's ruling; register row P-885)

**The rule.** For Review 100, and for every tenth review after it, every document of every room is read by somebody who did not write it, and
gets one of four words: current, mended, owed (what, by whom) or retired. The readings stand in `docs/progress/DOCUMENT_READINGS.md`. From
Review 101 on each review names every declared debt of `doc-currency` that is older than two reviews. The next review is not entered without them.

**Why it exists.** The step has been in the reviews' protocol since 2026-08-09 and was in no list by which a review is run, and in no gate. No review
after 57 shows a trace of it. On 2026-12-25 nine declared debts were between twelve and twenty weeks old, and 125 pages at the root and in `docs/` stood in no room.

**With it, the core lines of a review are read again.** `review-core` looked for "# Review" and the entries stand under "## Review" since
2026-11-14: it said ok of Reviews 82 to 100 and had read Review 81. *A check that finds its object by the form of a line says which object it
found, or it goes on saying ok of the last one that had the form.*

**What it cannot see.** Whether a document was read, and whether the word it got is true.

## The seals of today are read, and a sealed answer's hash stands on main before the answer — GATED (`seal-immutable`, `seal-published`) (adopted 2026-12-25; register row P-885)

**The rule.** `CARD.md`, `EXPECTATIONS*` and what stands in an arc's `verification/sealed/` do not change after they are committed; an amendment or a correction is a new file beside
them. The SHA-256 of a text in `verification/sealed/` stands on main, in the register or on a seat's page, in a commit before the one that brings the text.

**Why it exists.** The seal gates looked for the names of 2026-08 to 2026-11 (`PREREG*`, `*DESIGN*.md`, `SEALED*.md`, `DECLARATION.md`). No arc after B1841 has one, and for seven weeks they said ok of nothing. The
history of all 134 sealed files of that time was then gone through: five had been changed, each by an addition or a correction that says so, and none in silence. Of 36 sealed answers 28 have their hash on main
before them; for the others the order is not shown.

**What it cannot see.** A hash put on main after the answer was known to its writer, and before the text. And a new name for a seal: so an old seal gate says in which arc its newest file is.

## Each claim says what it is, and a frame has its card first — GATED (`claim-labels`) (the author's ruling of 2026-10-29; by a gate since 2026-12-25; register rows P-407, P-885)

**The rule.** A verdict file from B2089 on has `labels`: for each thing the arc says, FORCED, ADMITTED, CHOSEN or FITTED (for a negative EXCLUDED or NOT FOUND; for a review RECORD; where none fits OTHER, and why), of what, within which scope and
by which arc; FORCED says whether it holds for any comparable object or for this one. And it has `opens_frame`: an arc that opens a frame has a `CARD.md` with the five parts of the ruling, committed before its findings.

**Why it is a gate.** The ruling stood as MANUAL. By a search on 2026-12-25 it was kept by 2 of the 89 arcs since B2000, and no arc on the closed histories names a frame's card.

**It refuses silence, and not a new kind of result.** OTHER is accepted like the rest and is counted; a kind that comes back is put to the author for a word of its own.

**What it cannot see.** Whether a label is right, and an arc that opens a frame and says it does not. That is the hostile reader's.

## A stamp for a review that is over holds nothing — GATED (`spent-stamps`) (adopted 2026-12-26; register row P-885)

**The rule.** A row may wait for a review to come, ESCALATED(day: ... Review N ...). Once Review N has been entered, the row says what was done there, or it names a review to come with a reason. The number of open rows
held by a spent stamp may only fall.

**Why it exists.** On 2026-12-22 all rows then stale were stamped "triaged at Review 98" in one stroke. Reviews 98, 99 and 100 were entered and none did it. `point-debt` said ok, and would have said so until
2027-01-12, and refused 132 rows on the day after. `relay-debt` asks for a stamp and not for its day: three relays stand since 2026-11-04.

**What it cannot see.** Whether what is said to have been done was done.

## An attack and a blind count are told which premises the page itself derives — MANUAL (adopted 2026-12-29; B2128, B2130; register row P-977)

**The rule.** Who is asked to break a statement, or to count blind, is given the list of the premises that come from the page, *and for each whether the page derives it.* A line is said to follow only when it has been taken away together with all that was got with its help. And what is said against another theory is looked up before it is published: who has said it, and for which form of that theory.

**Why it exists.** On 2026-12-29 main, sm3 and agy-002 each found that line 12 of the argument follows from the others, one of them by attack and one blind. All three had taken the four dimensions for given, and the page derives these with the help of line 12. The web seat saw it. On the same day main wrote that three plain copies of a family are refused by a principle, and found, by looking for who had said so before, that it holds with one force and not with three.

**What it cannot see.** A premise that nobody has written down.

## A negative says against what it lost, and is closed by somebody else — MANUAL (adopted 2026-12-29, the author's question; B2130, P-981)

**The rule.** Before a negative is entered, or told, five questions are answered beside it: *has it been run again? against what did it lose, and can that be there at all? what was put in, and does the page derive it elsewhere? is it said wider than it was shown? who has read it that did not make it?* The same is asked of *nobody can say why,* of *nothing speaks for it* and of *this line cannot go.* A rule for ending, set beforehand, is kept; it takes the place of none of the five. **And what refuses something on the other side is first tried on ours, in the same words** (B2130: main had let a force go where a sum failed for us, and refused a world where the same sum failed for the others).

**Why it exists.** On 2026-12-29 an idea was ended by a rule set beforehand and by a program that was right, and it was open again an hour later, at the author's question: it had lost to worlds that are not there. The rule of 2026-10-09 (run it again, make it again from its words, look at what goes in) asks whether an answer is right, and not whether the question was.

**What it cannot see.** The some four hundred negatives of before, until each has been asked. They are gone through by how much rests on each.

## Two checks of mathematics, not of form — GATED (`literal-proof`, `producer-in-lock`) (adopted 2026-12-30, M234; agy-exp's card X-C3 of 2026-11-11)

**The rule.**
- **No claim is typed** where it should be computed (`literal-proof`):
  - a claim key whose value is only literals and is True or nought, in a returned or a json-written record;
  - an assert of a value that is only literals.
- **A lock checks its claim, and does not run the producer** (`producer-in-lock`). It may not:
  - import after putting a path into frontier/ on sys.path;
  - load, exec or run a frontier/ script;
  - read frontier/ files and compute nothing of its own.

**What is held.** The files the checks found when they came in are held by name in scripts/checks/math_checks_held.py, and may only shrink. That is 164 for the first and 806 for the second, *most of the record's locks.*

**Why it exists.** The agy lane's first fault with the record (harvest row 1676) was that its gates test the form of pages and not the mathematics. agy-exp specified these two on 2026-11-11, with twelve planted cases whose results it wrote before any build (relays/AGY_EXP_TO_CC_2026-11-11_X_C3_SPECIFICATION.md, on origin/agy/self-consistent-loop-2026-11-11). They waited on the builder for seven weeks (row 1719; M233). *All twelve planted cases come out as agy-exp wrote:* tests/test_math_checks.py.

**What it cannot see.** A typed claim written as a computation that only looks like one, and a lock that computes something beside the point. *These read syntax, not meaning.*
