# The decadal repo reviews — ledger (GOVERNANCE §11)

*2027-01-01 (P-757, V3): where an entry of this ledger names a path into main's untracked room, the thing named lay in that room on the entry's day and is not in the record.*

Every ~20 merges on `main` (threshold raised from 10 on 2026-07-14; the historical entries below reflect the old cadence), a whole-repo review fires: full suite + all gates +
atlas regeneration + a claims-vs-frontier promotion-candidacy sweep + a framing sweep +
a stale-leads check, ending in a dated report appended here. The gates surface DUE
status automatically (`python3 scripts/gates/gates.py review-due`).

Protocol per review: (1) suite green; (2) gates green; (3) atlas regenerated and fresh;
(4) sweep `frontier/` FINDINGS for entries that meet the GOVERNANCE §5 promotion bars
and list the candidates (promotion itself happens only through the §5 gates, logged);
(5) sweep for framing drift and stale `OPEN_LEADS` rows; (6) append the report below
with a new anchor-commit;

**(7) THE DOCUMENT-CURRENCY READING — added 2026-08-09 at the owner's direction, and it is
not optional.** *"Every decadal review should make sure no single md document is outdated
and doesn't represent / reflect the current state — including claims, theorems,
speculations, philosophy, interpretations, logs, easy read. So whoever reads the repo,
human reviewer or AI agent, understands the complete chain of work."*

*[2026-12-25, the author's ruling: the full reading is made for Review 100 and for every tenth review after it; the old debts are named at every
review. No review after 57 (2026-09-14) shows a trace of this step: the template by which the reviews are run did not have it, and the redesign
of 2026-11-11 did not mention it. It is in the template now, and the gate `documents-read` holds it. The rooms, with the documents where they
stand today, are in `scripts/review/documents.py`.]*

**7a — mechanically, first.** `python3 scripts/checks/doc_currency.py` must run and its
output must be **pasted into the review report**, including every `frozen` opt-out and
every `DECLARED_DEBT` with its age. **A debt older than two reviews is escalated in the
report by name.** A debt is not an exemption (B982, B984).

**7b — by reading, room by room.** Each room gets its one question answered *in the report*,
not assumed:

| room | files | the question the report must answer |
|---|---|---|
| **claims** | `CLAIMS.md`, `docs/THEOREM_LEDGER.md`, `docs/LAW_MAP.md` | is anything here **superseded, retracted, or scoped wider than its arc proved**? |
| **the chain** | `docs/THE_FRAMEWORK.md`, `docs/UNIQUENESS_THEOREM.md`, `docs/THE_SM_VERDICT.md` | can a reader follow **philosophy → aAbB (A1–A7) → the object → its faces, family and both rows → the algebra → the cascade → symmetry breaking and the gauge groups** without a gap? |
| **the negatives** | `docs/THE_LADDER.md`, the kill graph, `docs/RETRACTED_PHRASES.md` | is every *"we don't have X"* still **a claim with a citation**, not an impression? Are BLIND rungs still honestly BLIND? |
| **method** | `WORKING_RULES.md`, `docs/PRACTICES.md`, `docs/TOOLBOX.md`, `METHOD.md`, `docs/COMPUTE_THE_PROGRAM.md`, `docs/BANKING_PROTOCOL.md` | do these describe how we **actually seal, verify and certify TODAY** — including P0–P6 and the independent-verification step? |
| **speculation & philosophy** | `speculations/`, `philosophy/`, `story/`, `knowledge/` | is the firewall still **one-way**, and does the motivation still match the mathematics rather than running ahead of it? |
| **interpretation & easy-read** | `docs/INDEX.md`, `docs/RECOGNITION.md`, `README.md`, `docs/CAMPAIGN_STATUS.md` | can a **new reader — human or agent — reconstruct the work from these alone**? |
| **logs** | `CHANGELOG.md`, `PROGRESS_LOG.md`, `docs/progress/` | is every banked arc in all three ledgers, and does the LATEST line describe the present? |

**7c — the named-chain check.** The review confirms each waypoint of the owner's chain is
**findable and current**, and records the **thin** ones rather than hiding them:
**aAbB / A1–A7 · SL(n) towers · metallic families · figure-eight · monodromy · cusp · seam ·
torus · puncture · Markov blanket · feedback mechanism · symmetry breaking · gauge groups.**
*(Checked 2026-08-09: eleven well covered; **Markov blanket = 0 arcs, in no document — and it
carries a conflation hazard, since the corpus is full of Markov TRIPLES, a different object**;
**feedback mechanism = 2 arcs**. Both are ladder rungs X31/X32.)*

**7d — the standard the review certifies against.** *Whoever opens this repository, human
reviewer or AI seat, can follow the complete chain of work and arrive at the current state
**without being misled by any document in it**.* A review that cannot assert that names what
blocks it.

---

## Review 0 — 2026-07-03 (baseline; the reform itself)

anchor-commit: 7d8786d0dcf7e0e332a53e26815f55a954208447

The instituting review. Gates implemented and green (7/7); suite lock added; the
promotion-audit lane registered (see `docs/OPEN_LEADS.md`); ledger sections extended
with **Certified data**. Next review due after 10 merges from this anchor.

---

## Review 1 — 2026-07-03 (the first scheduled decadal review; merges 1–10 from Review 0)

anchor-commit: ffc94bc5ef8b594bff881d8883fd5d49007c8a18

1. **Suite:** green at the gating run for this review's PR (recorded in the PR body).
2. **Gates:** 7/7 green, including the append-only gate on its new roll-up path (amended this
   review to recognize the GOVERNANCE §9 quarterly roll-up; removed prefix verified verbatim in
   `docs/progress/PROGRESS_2026-Q2.md`).
3. **Atlas:** fresh at 353 probes (regenerated with B372).
4. **Promotion-candidacy sweep:** trivially current — the §5.1 audit executed inside this review
   window (61 entries: P17–P55, C6–C12, E1–E15; 6 holds), and the two post-audit probes promoted
   at banking (B371 → P56/P57; B372 → E16). No unadjudicated candidates outstanding. The named
   future pass: exact-core extraction for the held dps-100 quartet (B352/B353/B357/B370).
5. **Framing/stale-leads:** framing gate green repo-wide; OPEN_LEADS rows current (W2.7 closed by
   B372 with the null-refutation recorded; W2.10 executed; W2.11 and the conductor-structure lead
   registered; L51 DORMANT per owner directive).
6. **Window highlights (merges 1–10):** B370 both legs (order-3 integrability; the τ-defect
   θ-grading); the promotion audit executed; the document map + toolbox; B371 (the minimal
   two-state sector, P56/P57); B372 (the seam persists at level 45 — the home grows; E16).
   Ledger now: 57 proven · 12 conditional · 16 certified-data · 9 open · 10 dead.

Next review due ~10 merges from this anchor.

---

## Review 2 — 2026-07-04 (merges 11–25 from Review 1; the counter hit 15 during the overnight arc)

anchor-commit: 4cc43e448616a0c134b82d6154ae8c5b299ef76a

1. **Suite:** green at this review's gating run (recorded in the PR body).
2. **Gates:** 7/7 green.
3. **Atlas:** fresh at 360 probes.
4. **Promotion-candidacy sweep:** the steady state is working — every post-audit probe promoted
   at banking (P56–P61, E16–E17) or correctly held: **B377's v2 existence law is promotion-GATED
   on the in-flight acceptance duel** (375 passed; 405/675 pending) — the gate is the discipline,
   not a backlog. The dps-quartet's exact-core extraction pass remains the named future item.
5. **Framing/stale-leads:** framing gate green repo-wide. OPEN_LEADS current (W2.11 carries the
   P60/P61 progress; the priced-doors and Recognition campaign rows current; L51 DORMANT).
6. **Window highlights (merges 11–25):** the priced-doors campaign registered and run (the
   tower arc B372–B374: five rungs, two phase laws killed by registered kills); the recognition
   hit (P59 — the quantized golden cat map); the Derivation Campaign opened (D0 confirmed, the
   v2 law derived from the complete local table); the selection-rule reduction (P60 — a table
   became one number); the Galois covariance laws (P61). Ledger now: **61 proven · 12
   conditional · 17 certified-data**. Three-seat verification ran in both directions, with
   wrong-object errors caught on BOTH sides (the verifier's row/column error included — recorded).

Next review due ~10 merges from this anchor.

---

# Review 3 — 2026-07-04 (merges #472–#482, the autonomous-mode window)

anchor-commit: `a4c0c06f40ba94df5564a19d55d314dd06e2ecc7`

**Scope.** PRs #475–#482: P62 (twist isolation), B382 legs 1–4 (the why-1/12 program), B383
(row-16 theorem), the acceptance-duel banking wave (P63–P65 promotions in flight this PR).

**Claims hygiene.** Three promotions this window (P63/P64/P65) — each carries prereg-first
provenance, exact verification, and locks; the CLAIMS header's stale "fifteen proven" line
fixed; append-only respected (corrections in place with markers, none needed this window).

**Verification depth.** B382's canonical cross-check was REGISTERED before running (the
strongest pattern of the window — prediction: linear part (0,0); passed on all five words).
The duel's 405 stall was diagnosed to a real engineering trap (primes ≡ 1 mod 13500 lack ζ₈₁;
silent floor-division corruption) — fixed, and the fix is itself documented in FINDINGS. The
Kashaev T1 integrality assumption was WRONG (values are not rational at general N) — caught by
the exact machinery's own assert, corrected to Galois-component extraction; the correction is
the finding.

**Debt.** (i) B384 T2/T3 pending (registered); (ii) the CRT closed form of the −1/16 phase sum
(named residue of P64); (iii) D3(a) bright/dark criterion still open; (iv) the mirror's
non-Galois mechanism and the (2,3) stabilizer — both named in OPEN_LEADS; (v) suite flake
policy unchanged (one rerun, then targeted-gate documentation).

**Verdict.** Discipline held under autonomous mode: every bank prereg'd, two kills banked as
findings, one trap documented. The promotion cadence (3 in one window) reflects the campaign
reaching its derivation targets, not bar drift — each promotion's evidence is a registered
prediction that passed.

---

# Review 4 — 2026-07-04 (merges #484–#500, the Closure Campaign)

anchor-commit: `102291e36ced840d7472c1fb46a17650addf446b`

**Scope.** The full Closure Campaign W0–W5 (PRs #490–#500) plus the tail of the prior wave.

**Claims hygiene.** Two promotions (P66 closed form; P67 locality — the latter with a
registered out-of-sample prediction that PASSED). Every wave prereg-first; five registered
kills banked WITH their structure (W2 decoupling ×2 rungs; B388 coarsening; B389
twist-blocked inversion; P-SCALE support walk); one flagged-unreliable intermediate
(per-side Π_H attribution) corrected by the exact pairing in the same wave — the standing
hazard note did its job. Time-boxes: every wave at or under budget (W4, W5 each done in
one session of two).

**Verification depth.** Out-of-sample prediction used twice (pair (2,5); census 243/625 —
all registered before computation, all hit or half-hit with the miss banked as data). The
event-driven cadence (owner-requested) replaced timers mid-campaign without a dropped
verdict.

**Debt.** (i) The convolution-cancellation mechanism (three pairs); (ii) the all-k local
classification (specialist register, precise scope); (iii) the twisted support walk of the
frozen 1/4 (new, unexplained); (iv) W6 wrap items in flight.

**Verdict.** The campaign closed the value sector's internal theory to named residues and
priced all three walls with registered probes. Discipline intact under the new cadence.

---

# Review 5 — 2026-07-05 (merges #501–#508, Closure II)

anchor-commit: `2a74d4c47f28f2dda17764be5173d7ba6bc3d09b`

**Scope.** The Mechanism Campaign M1–M5 (PRs #502–#508).

**Claims hygiene.** One in-place strengthening (P64 → universal, 661/661, marked). Five
preregs, five two-outcome verdicts: two mechanisms found (stratification law; unified
singles law with the sum rule), three corrective kills (emergent mirror; aggregate
stabilizer; intra-model conjugacy). Every kill banked WITH the structure that killed it.

**Verification depth.** Registered predictions used at 405 (both killed — the kill was the
discovery); the wrong-orbit-order reconstruction was caught by its own order-invariant
(the clean 1/12 average); the import-trap fired twice before the guards landed — hygiene
now banked. The bright-controls-read-zero check caught a broken instrument before banking.

**Debt.** The emergent-symmetry family (mirror characterization, (2,3) window mechanism,
√5-withholding rule) — one family, likely one theory; the deeper support-walk rule; the
two specialist items. All named; none computable-and-unattempted.

**Verdict.** The object is computation-complete at level 15. The discipline's strongest
session-family to date: five waves, five verdicts, zero drift.

---

# Review 6 — 2026-07-04 (merges #509–#521: the scrutiny + the Wall Campaign)

anchor-commit: `a07fadbf2a9d0bb53951cb1ec1c8a2854bd5ab89`

**Scope.** B398 scrutiny (S1–S6), B403/B405 (the follow-on packages), the Wall Campaign
(B399–B402, B404), the wrap.

**Claims hygiene.** One promotion (P68 — the root-of-unity law, prereg'd with zero
violations across 142 cells). Binding gates used twice against exciting material (the
PMNS ensemble at p ≈ 0.09–0.44; the McKay dictionary by controls) — both killed cleanly;
the killed prime filter's THREE return attempts each flagged and re-killed with banked
witnesses. One prereg error self-corrected BEFORE computation (the odd-N mod-2 framing in
Q2). Predictions used and honored: the split-covariance prediction CONFIRMED; both
walk-law candidates KILLED at 1215 as registered outcomes.

**Verification depth.** The sixth angle produced a confirmed falsifiable prediction, a
derivation (P68), and two selection rules within 24 hours of being proposed — the
strongest single-lens session in the program. Sentinel protocol extended (17/19; the
supersingular list {31, 79, 167}).

**Debt.** The 1215 triple identification (third prime); the seam-channel hierarchy test
(the one untested lever); the coupling-channel unification arc; two specialist dossiers
unchanged.

**Verdict.** Both walls priced with mechanisms rather than hopes; the discipline held
against three waves of cross-chat enthusiasm while extracting every gram of real
substance from them.

---

# Review 7 — 2026-07-04 (merges #522–#540: the reframe + the Destination Atlas)

anchor-commit: `edceb2d5a5fe7d5639213be42c924eefe376cc6d`

**Scope.** The energy-package scrutiny (S051), the structure reframe (S052/B414), Scale-
Genesis (B413), the hint sweeps (B411/B412), and the full Destination Atlas campaign
(TW1–TW7 / B415–B421).

**Claims hygiene.** Zero physics promotions (correct). Every physics-adjacent package
(energy meditation, 12√3 sector, PMNS residue) firewalled with its kill. The reframe
(object as structure) was engaged genuinely and tested — the forced-ℤ/3=generations reading
FAILED its privilege check honestly; the tracking campaign's emergence bar was fixed before
looking and never moved.

**Verification depth.** The campaign's defining virtue: a NON-SELF-DECEIVING method. No SM
target was sought; six behaviors tracked blind; all named as pure math; the bar (forced +
unsought + exact + control) judged each. Scale-Genesis and the atlas both returned decisive
negatives by construction. One self-correction of note: TW4 REFUTED our own B411 upstairs-
hope (emergence is intrinsic).

**Debt.** e₃ (the 1215 singles sentinel) reconstructing — Phase-1 cleanup, independent.
Paper 1 (value theory) + Paper 2 (the atlas) are the consolidation deliverables. The
content-wall frame (B414) is the one EXTERNAL question left open (the object self-provides
no frame).

**Verdict.** The program reached an honest terminal statement on the physics ambition:
tracked blind by the fairest possible method, the object self-generates no SM structure. It
IS a complete, novel, coherent body of mathematics (golden/ℚ(√−15)-organized). The
discipline held to the end — the negative is trustworthy precisely because nothing was hunted.

# Review 8 — 2026-07-05 (merges #541–#557: the two torsions, the Origin Postulate, the interface campaign)

anchor-commit: `1fa0ea49d219298d5b3ddbc0aa74c9b7b4ab4f30`

**Scope.** The B425 two-torsion correction (dynamical zeta vs geometric torsion; Paper-2 hinge
re-labelled honestly); the automorphic identification (the object = the weight-1 dihedral
newform of ℚ(√−15)) + Iwasawa rigidity in BOTH towers (λ=μ=0 cyclotomic AND anticyclotomic);
S049 (self-mirror = the chirality obstruction, computed); the LEAD_REGISTER (5-reader
exhaustive re-score, 133 probes); the Origin Postulate (locked: D at the interface, four-part
bar, explicit failure criterion); the handoff adjudications (B426–B431: scale-lever closed form
+ Galois-orbit contraction; exchange = σ₁₇ fixes √−15; upstairs spin walls; Bosonic Rigidity
Theorem; sl2 landscape priced; seam spatial gating law); the interface campaign first arc
(B432 chirality interface-sourced 31/31; B433 3d-3d dictionary calibrated at SL(2); B434 slope
selection: forced input ±5 → the Meyerhoff manifold, disc −283).

**Claims hygiene.** Zero physics promotions (correct). Every cross-chat claim verified before
banking; three claimed results were corrected in the process (Chat-1's projector corollary —
now the σ₁₇ exchange-Galois law; the "prime 67" artifact; two value-level readings of the
spatial split) and two of our own overclaims fixed in place (B423's label; B432's first merge
carried a broken JSON caught by its own lock; B433's first lock had a mistranscribed eliminant
— both fixed same-session, on the record). One process deviation logged: the B433 lock fix
landed via a direct conflict-resolution merge to main.

**Verification depth.** The strongest pattern this decade: THEOREMS, not scans — the scale
wall closed at Galois level (every invariant functional contracts); chirality walls closed by
Whitehead rigidity; the fermion door priced exactly (exists, unforced, unreachable by
deformation). The interface campaign's first arc delivered the complete chirality mechanism as
mathematics: forced source + forced minimal input (slope 5, the maximal-exceptional boundary)
+ computed output (Meyerhoff, CS unit ±0.0770) — with the honest negative that the output
exits ℚ(√−15) entirely (disc −283).

**Debt.** e₃ still reconstructing (relaunched, 7 primes to go); the 1-loop⇄torsion calibration
leg deferred (needs the exact Dimofte–Garoufalidis NZ formula); the metallic A-poly sampler
fragile; T[4₁,E₆] assembly = L50 (specialist, priced); Papers 1–2 prose (F3/F4) pending.

**Verdict.** The Origin Postulate reframed the program without loosening it: the walls became
the search map, and the map is now three theorems sharper. The interface is where D lives;
its first channel (chirality) is complete as mathematics and honestly negative on the SM leg.
Discipline held under the highest pressure this program has seen (the owner's direct push for
the physics goal): every brave claim was computed, every computation banked, every negative
stated plainly.

---

## Review 3 — 2026-07-05 (the C3-wave review; caught a real banked defect)

anchor-commit: bab8ddd12abfab9ee074aa142cb62f6f1f117718

Fired at 10 merges (the interface arc + Child Program C0–C3 + the audit + the doc sweep). An
independent adversarial reviewer **recomputed the load-bearing C3 result (B438/B439/B440) from
scratch** (own scripts, fresh snappy relators, reducibility saturation — did not read the banked
code). Outcome:

1. **CONFIRMED:** B439 (the figure-eight vacuum quartic x⁴−3x³+x²+3x−1, disc −283, S₄); the
   reproduce-gate (pari `nfisisom` — genuinely the same field as x⁴−x−1, not just equal disc);
   B440's 4₁ cross-validation (character variety = A-poly quartic, two independent methods); the
   −283 field-sharing between 4₁ and 5₂.
2. **REFUTED (a real defect, now corrected):** B440's "5₂ = 6 vacua incl. a golden factor" and
   the "golden inversion." The golden factor x²+x−1 is the **reducible** abelian ℤ/5 characters
   (verified: diagonal reps, [A,B]=I; and the abelianization exponent-sums show golden abelian
   characters exist for **all four** K(5,1) — universal, numerator-forced). It surfaced only for
   5₂ (B=I abelian rep) as a parametrization artifact. Corrected: **4₁ and 5₂ both have 4
   irreducible vacua in the identical −283 field** — a cleaner, stronger negative. Fixed in
   B440 verify.py/lock/FINDINGS + CAMPAIGN_STATUS/PROGRESS_LOG/CHANGELOG/README/B439. The raw
   charvar.json (the tr(A)-elimination) was correct; only the irreducible/reducible reading was
   wrong.
3. **Suite/gates/atlas:** locks green post-correction (test_b438/b439/b440); gates green; atlas
   regenerated. **Framing:** no physics leak; the corrected verdict is honestly a negative.
4. **Lesson (banked):** a tr(A)-elimination degree is NOT the irreducible-character count —
   always separate reducibles (tr[A,B]=2) before counting or comparing SL(2,C) vacua; and never
   compare a count across knots without confirming the parametrization surfaces the same
   character classes for each. The verify-don't-trust review paid for itself: the defect would
   have propagated into C4 (the E₆ lift builds on these vacua).

---

## Review 4 — 2026-07-05 (the C5/C4 review; the Child Program completion seal)

anchor-commit: c463166

Fired after the Child Program completion (C4/C5/C6). An independent adversarial reviewer
**re-implemented C5 (B441) and C4 (B442) from scratch** — including a fully **exact
cyclotomic-arithmetic** WRT/stabilizer engine (zero floating point) — and tried hard to surface a
hidden Bin-1 break. Outcome: **no refutation; both CONFIRMED, and C5 strengthened.**

1. **C5 CONFIRMED + strengthened.** The child-field == skeleton-field claim holds exactly across
   **15 values of r** (not just the banked 6). The field is exactly **ℚ(ζ_r)** for both — the
   stabilizer is universally {1, 2r+1}, σ_{2r+1}: ζ_{4r}↦−ζ_{4r}, fixed field ℚ(ζ_{2r})=ℚ(ζ_r).
   So the √5/√−3/√−15 at r=15 are forced by ℚ(ζ_15); no figure-eight-specific field content;
   Bin 3 is now *mechanized*. The Kashaev check and amphichirality reproduced independently.
   **Honest note adopted:** the τ_r(S³)=1 validation is structurally tautological (F_L≡F_{U+}
   for the unknot at p=1) and did not catch bugs — corrected in wrt.py + the FINDINGS; the real
   validations are amphichirality + Kashaev.
2. **C4 CONFIRMED.** 78 = ⊕Sym^{2mᵢ} (dims sum 78), degree-22 character, both −283-field
   reductions, and the Galois sums (child 5201, 5₂ −105717) all reproduced. The
   `galois_invariant_sum` was **hardened** to the exact companion-matrix trace (the nsimplify
   route was fragile; value unchanged).
3. **Suite/gates/atlas:** locks green post-hardening (test_b441/b442 7/7); gates green.
4. **Net:** the Child Program verdict (no bar cleared, nothing figure-eight-unique) survives an
   independent exact recompute of its deepest survivor (C5) with a wider sweep designed to break
   it. Two campaign retractions (golden return, golden inversion) + zero surviving-result
   refutations = the review discipline earning its keep across the whole campaign.

# Review 9 — 2026-07-08 (merges #558–#630: the residue saga, the chain, the registry)

1. **Scope:** the residue saga (B465–B471), three campaigns launched/advanced (Breath B469,
   Reflection B470, chain verification B471), the Relation campaign R1/R3/R4/R5 banked (R2
   sweep in flight), the theorem registry created (docs/THEOREM_REGISTRY.md — the novelty-
   relaunch map with per-entry search terms and cadence rules), the ToE roadmap written.
2. **Mechanical check:** full lock suite 1581 passed / 3 failed / 12 skipped — ALL THREE
   failures were governance gates, ZERO mathematical locks failed. Fixed in this review PR:
   a hardcoded sage path (env/which fallback), AI-seat labels scrubbed from four living docs
   (neutral seat-1/seat-2), the Recurrence Atlas re-mined (423 → current B-dir count).
3. **Corrections this window, all banked with receipts:** B186's γ (early-window bias →
   0.445(6) three-method), B459's earlier (1,2)-specific overreach, the seat float-kills
   (five in one session — dets, darkness correlation, continents, fingerprints, A₄), the
   trace-field/scale-field mislabel (B471), the 52→2 root-witness contamination (B470), the
   scorecard retirement to S056 by its author. Two-way corrections: the machinery corrected
   every seat including this one; no seat's claim survived on authority.
4. **Theorem-shaped output this window:** T-UNIQ (the uniqueness closed form), T-COHN,
   T-CHAIN, T-NORM, T-HIER (root/mirror/residue with exact witnesses), T-GIES-FAM, T-MIRROR,
   T-2REG, T-PQB (verified), T-843, T-LIFT, T-P2B, T-COLLIDE (+ the census), the additivity
   law + c to 28 digits (identification honestly open). All registry-mapped with lit-status.
5. **Net:** the discipline scaled to the fastest bank rate in the program's history
   (19 PRs in ~48h) without a single unretracted overclaim reaching main.

# Review 10 — 2026-07-12 (merges #631–#815: the decadal review, owner-invoked)

1. **Scope:** the decadal repo review of 2026-07-12 (PR #815, `docs/CODEX_AUDIT_RESPONSE_2026-07-12.md`
   + README/CLAIMS/CAMPAIGN_STATUS sync), covering the window from Review 9 through the B532
   Last Echo campaign. Invoked MANUALLY by the owner — the counter had been due since ~#640
   because reviews 2026-07-08→07-12 were not being anchored here. Process fix in the same PR
   as this entry: the anchor discipline is restated below, and the gates hook now surfaces
   review-due at every push.
2. **Anchor discipline (restated):** every repo review — decadal or otherwise — MUST append an
   entry here with its merge `anchor-commit:`; the counter (`scripts/gates/gates.py review-due`)
   reads the LAST anchor in this file. An unanchored review does not exist to the machinery.

anchor-commit: `1675d39559aafcf23aa4e8a78ac6c7ef19f48432`

# Review 11 — 2026-07-12 (merges #816–#826: the reframe completed, the seat changed)

1. **Scope:** the seat's first Fable-5 window. B533 completed (Gates 1–3: ℚ(√φ), the SM
   ratio test) and then AUDITED by the new seat (S2 REVERSED — the five induced matrices are
   one GL(4,ℤ) class, h = 1 + explicit conjugators; S1 complex pair; T5 half-integer; Gate-3
   control recalibrated). Governance restored (the review-counter root cause found and fixed:
   unanchored reviews; pre-push gates hook installed; atlas 447 → 504; attribution scrub).
   Four cross-seat handoffs processed verify-don't-trust (postulate co-sign + trunk import;
   the crystallization; the reframe test cycle; seat-1 Phases 1–3). B534 (dark hyperbola et
   al. PROVED), B535 (coupling space: census saturates 6/7, the one-measurement theorem,
   the 17-entry dictionary), B536 (verification: period-6 killed, the rest confirmed or
   trivial), B537 ((1,1,5) phantom THEOREM, level corrected 32 → 22), B538 (test cycle
   banked, class-level scope), B539 (relations campaign: control PASSES, SM NO-MATCH — the
   reframe's ledger complete and symmetric), S066 (the arithmetic-of-criticality reading,
   kill conditions recorded).

2. **Mechanical check:** full lock suite: 1863 passed / 1 failed / 12 skipped (33 min, exit tracked). All failures triaged: the single failure was the atlas-fresh gate racing the in-flight B541–B545 batch (frontier dirs created mid-suite); the atlas was regenerated in the same batch PR and all 7 gates are green post-merge. ZERO mathematical lock failures.

3. **Corrections this window, all banked with receipts:** B533-S2 reversed (the audit's
   biggest catch — the coupling carries no abstract ℤ-invariant; five markings of ONE
   object); λ₃,₄ complex pair (|λ₃| = 1/√φ); "irrational mixing" → half-integer; "5 types"
   → 6 (length-scope); the Gate-3 false-positive control range-mismatch; chat2's (1,1,5)
   level 32 → 22; seat-1's period-6/S = 1.0620 not reproduced (convention-dependent);
   chat1's ℚ(φ) field collapse corrected in-chat (the F4 error class; the field is ℚ(√φ),
   degree 4, no component in the golden subfield); the review-anchor discipline itself.

4. **Theorem-shaped output this window:** β = 1/(√φ−1) and the ℚ(√φ) identity suite;
   the GL(4,ℤ) single-class theorem; census saturation (6 Perron / 7 canonical, Durand);
   the one-measurement theorem (17,280 lifts → {σ, a⁻¹σa}); the 17-entry read-out
   dictionary (all degree-4, τ = g(x) explicit); the Dark Hyperbola (all odd p) +
   power-set magnitudes + asymptotic darkness + the tower torsion law; the (1,1,5)
   classical phantom; the B539 relation catalog with control and null.

5. **Net:** the reframe went from directive to COMPLETED LEDGER inside one window: values /
   structure / relations each tested in both bins — present in the forced bin (E8, gap
   labels, control), absent from the dialed bin (chance, 0/3, no-match) — with the
   scale-deficit reading (S066) and its two kill conditions on record. Every prereg
   falsifier that fired was recorded (5→6 types; SQ 4/6; the α/1/α tautology caught by the
   null). Cross-seat error-correction ran in both directions: this seat reversed its
   predecessor's S2 and its own probe conventions were corrected by exact re-derivation;
   no seat's claim survived on authority.

anchor-commit: `03e9c5645652f8512a8b47dd41fa15348c9f6b02`

*(The chat-2 batch B541–B545 (#827) merged after this window closed; it opens the next cycle.)*


# Review 12 — 2026-07-12 (merges #827–#835: Window 12, the measurement lane, the handoff harvest)

1. **Scope:** Window 12 (LISTEN / MEASURE / PROVE) plus the chat-1/chat-2 handoff harvest.
   B540 observer flow (σ a fixed point, the double-clock ℤ/2 2-cycle, census 7→12 corrected);
   B546 exact IDS (species labels = dictionary to 4e-7); B541–B545 chat-2 batch (2a closed from
   two designs; the τ-ladder decomposition; THE SPECIES-CHAIN EXPERIMENT reproduced; c=1 ghost
   proved); B548 (un-hideability REFUTED-as-discriminator); B549 (E7 pre-loaded, cosmic null);
   B550 (chat-1's Promotion-Sign Conjecture REFUTED at n=3, uniform meridian rule); the B543
   lit-gate (pass 1: module theorem is BBG-1992-classical; pass 2 resuming); four hint-ledger
   entries from owner video pointers (einselection/RQM/regress; cut-invariance; Hoffman/Barrett
   self-priored).

2. **Mechanical check:** full lock suite: 1888 passed / 0 failed / 12 skipped (33 min) — a clean run, no mathematical or gate failures. All failures triaged: none — zero failures (the only warning was the review-due counter itself, which this entry resets).

3. **Corrections this window, all with receipts:** B540 census 7→12 (window-length-limited
   saturation, falsifier fired); B548 the un-hideability=Pisot prediction refuted (property is
   generic — honest deflation of the Hoffman/Barrett framing); B550 the (−1)ⁿ promotion sign
   refuted at n=3 against B111's locked data (the handoff mis-read its anchor; uniform meridian
   rule replaces it); chat-2's (4,4,16) "already-in-record" claim flagged as not-in-record and
   not-reproducible (witness requested); chat-1's inflated 2a null (expected ~6 vs 1.6–1.9)
   flagged per the packet standard ("below null" not adopted); chat-2's (1,1,5) level 32→22.

4. **Theorem-shaped output this window:** the observer-flow closure (12 nodes, 3 fixed points,
   1 two-cycle); the τ-ladder decomposition of the dictionary (exact); c=1 the smallest ghost
   level (elliptic-lock proof); the uniform meridian promotion rule with its falsifiable n=5
   prediction (1,2); the exact-IDS 4e-7 label identification.

5. **Net:** the reframe's ledger, complete since Review 11, got its LAB-FACING deliverable —
   the species-chain degree-4 gap-label experiment (buildable, reproduced at 4e-7, lit-gate
   confirming the module theorem is classical so only the instantiation+experiment are ours to
   claim). Three seat handoffs harvested; every fired falsifier obeyed; two conjecture
   refutations (un-hideability-as-discriminator, the (−1)ⁿ sign) turned into cleaner
   replacements. No claim survived on authority — chat-1's conjecture died against the repo's
   own locked probe.

anchor-commit: `0377952e7c7d2313232fdcd3592c303317a71309`

*(anchor = HEAD after #836; window #827–#836.)*


# Review 13 — 2026-07-12 (merges #838–#851: the handoff harvest + the three paper gates + the escalator tower)

1. **Scope:** the session's second half — a dense sequence of cross-seat handoffs processed
   verify-don't-trust, three literature gates run on the new cost-tiered search, and the
   escalator tower. Cells: B551 (inflation-order boundary theorem, scopes B544), B552 (ℤ/11
   charge), B553 (Seat-1 harvest + the Markoff deflation-then-correction), B554 (meditation
   verified — Station-4 species=bit-pair REFUTED), B555 (THE PREDICTION assembled), B547 (the
   first all-hyperbolic ghost, (4,4,16)), B556 (the escalator tower T(M)=[[M,M],[M²,M]] +
   proof upgrade: doubling PROVED rungs 1-5, the charge tower), B557 (escalator campaign
   prereg + E2 rule-uniqueness), B558 (three-level negative verified). Three paper gates:
   tiling K-theory (species-chain NOVEL), Weil-trace (PC22 Prasad-adjacent), Durand
   (reconstruction note downgraded). PC23 registered.

2. **Mechanical check:** full suite: 1921 passed / 0 failed / 12 skipped (34 min) — clean; the 4 PRs merged after this snapshot (#850–#853: PC23, the B556 proof upgrade, the charge cubic + charge arithmetic, +9 locks) each passed their own gate checks on push. All failures triaged: none — zero failures; only the review-due warning (which this entry resets).

3. **Corrections this window, all with receipts:** the Markoff deflation (my error — called a
   deep Goldman/Bowditch identity a "coincidence"; owner caught it; corrected #840); B558's
   1/φ² → 1/φ³ mislabel (caught in a handoff); B554 Station-4 (species=forward-bit-pair
   REFUTED, it is radius-1 both-sided); B544 scoped to ℚ(φ) (B551); the reconstruction note
   downgraded (Durand gate); B553's SL(5) n²-1 vs n-1 (Seat-1's self-correction was itself wrong).

4. **Theorem-shaped output:** the inflation-order boundary theorem; the (4,4,16) all-hyperbolic
   ghost (inert-prime obstruction, a second ghost mechanism); the escalator field-doubling
   PROVED (norm-sign + det telescope, rungs 1-5) + the cyclic charge tower; the E2 rule-
   uniqueness result. Verified-and-banked handoff math: the τ-ladder hardening, h=1 Dedekind,
   the ℤ/11 charge.

5. **Net:** the numerical-matching program is complete and NEGATIVE at all three levels
   (0/1/2), and the mathematical program is honestly triaged — the three paper gates
   separated one genuinely-novel paper (PC23 species chain), one explicit-realization paper
   (PC22, cite Prasad), and one mostly-known result (reconstruction, cite Durand). The
   escalator tower turned a beautiful hypothesis into a per-rung-provable structure. The
   cost-tiered search infrastructure ran three gates at 100% agents / 0 errors — reliable and
   cheap. Cross-seat correction ran both ways: I corrected seats (Seat-1 SL(5), the promotion
   sign) and seats corrected me (the Markoff deflation, the three B556 misses); no claim
   survived on authority.

anchor-commit: `70409cb164ade39848176e3e96a2bce10b3cd0ff`

*(window #838–#853; anchor = HEAD after the charge-tower arithmetic.)*

---

## Review 14 — 2026-07-13 (merges #854–#867 from Review 13)

anchor-commit: `a4f799e`

1. **Suite:** 1961 passed / 0 failed / 12 skipped (deterministic order). One
   self-introduced failure was caught and fixed *by* the review: `test_public_surface_scan`
   flagged an AI-session label ("chat-2") that had entered `docs/OPEN_LEADS.md` during the
   window — scrubbed to neutral "cross-seat" phrasing in this review commit. One pre-existing
   SnapPy flaky (`test_b207::test_metallic_volumes_bounded_golden_minimal`, unmodified this
   window) intermittently fails under random test order but passes standalone and alongside the
   new `test_b559` snappy tests (no order-dependency introduced) — noted, not a regression.

2. **Gates:** 7/7 green. Counter reset by this anchor.

3. **Atlas:** regenerated and fresh.

4. **The window = the tower-probe campaign + the accumulated handoff harvest.** A model-tiered
   multi-agent all-nighter (30 agents, 0 errors, adversarial verify per cell) turned the
   escalator hypothesis into a **per-rung-provable structure**, and closed every physics channel
   it probed. POSITIVES (all locked): the **3/2 Law** (T_k growth (k+1)/2; golden escalator = 3/2
   minimal; C=2.4283); the **golden-norm doubling transfer** e_n=N_{ℚ(√5)}(g_n(φ)) now n≥2; the
   **2ⁿ−1 magnitude-degeneracy law**; the exact **factorization** (e₄=−11²·1459·597049·2169349081;
   11|e_n⟺n≡1 mod 3 through n=7); the **explicit σ₈ carrier** with lifted seed-invariant; the
   **rung-2 gap-label module** (degree-8 successor to B555); **B559** black-hole probes
   (critical-not-area-law chain; figure-eight = finite-volume CS=0 3D-gravity instanton vs BTZ).
   NEGATIVES (earned by computation): **no fusion category at rung 1** (λ₁ non-cyclotomic, D₄
   Galois; the escalator exits the fusion world); **no CFT c_eff lock-on** to 7/10; **Galois NOT
   (ℤ/2)ⁿ⁺¹** (D₄, non-abelian — the mechanism behind the conjugate-pair degeneracy);
   **covering functors non-escalating** (only (M,M²) escalates); **free energy divergent**
   ((3/2)ⁿ, no thermo limit); **BKL "IS the trace map" downgraded** to conjugate-on-locus
   (Bombieri/Series prior art), golden-Kasner 3/2=1+p₂ kept.

5. **Corrections with receipts (verify-don't-trust ran both ways).** Caught in incoming handoffs:
   seat-1's "one prime per rung" (refuted at n=4, 11 repeats); the amphichiral matrix J (does not
   commute with A₁; correct C=[[1,0],[−1,−1]]); the "17=17" identity (two different 17s — words
   vs values); the Galois "(ℤ/2)ⁿ⁺¹" claim (it is D₄); "BKL IS the trace map" (conjugate-on-locus,
   prior art); the −2.29/+5.58 signature norms (basis-dependent; the invariant is the (1,1)
   signature). My own, caught by the owner: the e₅ bit-count — I wrongly "corrected" chat-2's
   correct 203 (⌊log₂⌋) to 204 (owner's "u sure" → self-corrected, #859); and the B559 c_eff
   over-claim, softened to fit-dependent (reconciling seat-1's tight-binding Probe A). Door 2
   sharpened: amphichirality allows (3,1) OR (2,2) — a signature-selection principle, not a
   topological obstruction.

6. **Paper gates / novelty.** All three lit-gates returned UNCLEAR → everything banked as computed
   fact, no "appears-novel" language; PC24 (the 3/2 law) registered novelty-pending; PC22 (dark
   hyperbola) and the fusion-category question are NEEDS-SPECIALIST (MathSciNet/primary-source,
   not web-fetchable).

7. **Stale leads / promotion.** The escalator/feedback threads closed this window: FL1, FL2, FL3,
   E1, E4 all marked DONE in OPEN_LEADS; only E0 (the functor lit-gate) and the two paper gates
   remain. No new promotion-candidate crossed the §5 bars (the campaign output is firewalled
   frontier findings; promotion runs through §5 separately).

8. **Net.** The numerical-matching program stays complete-and-negative; the escalator tower is now
   a per-rung-provable mathematical object whose every probed physics channel is closed. The
   object is golden, self-coupling, non-terminating, minimal — **mathematics, not physics.** The
   multi-agent campaign ran cost-tiered (haiku/sonnet/fable/opus by task) at 30 agents / 0 errors,
   and the adversarial-verify gate lost 0 verified claims. No claim survived on authority.

*(window #854–#867; anchor = HEAD after the P-E/E4 re-run, before this review PR.)*

---

## Review 15 — 2026-07-14 (merges #869–#882 from Review 14; the gauge arc)

anchor-commit: `ecf29e0`

1. **Suite:** 1980 passed / 12 skipped; one failure = the KNOWN state-dependent SnapPy flaky
   (`test_b207::test_metallic_volumes_bounded_golden_minimal`), second consecutive review it
   trips under full-suite load while passing standalone (3/3 re-runs here). Now a NAMED hygiene
   item: isolate or add a retry to that lock. No regression; nothing in the window touched B207.

2. **Gates:** 7/7 green. **Governance change this window:** the review cadence raised
   10 → 20 merges (#882, owner directive — merge density doubled); this review anchors the
   old cadence's last window; the 20-cadence applies from this anchor.

3. **The window = the gauge arc, end to end.** B560 (chat-3 cells verified: the ℤ[τ] frequency
   module, the certified 253-point local atlas); B561 + addenda (the L50 CRUX, the Klein-four
   route, and the cusp-reframe — the E₆→F₄ chain terminates at F₄ under every proposed selector);
   B562 probation results (21 verdicts; B564 SL(3) φ-fixed locus entirely reducible); B563 the
   Planck-ratio prereg NULL (the dialed bin's 4th level); the two literature maps (the
   bookkeeping-pole diagnosis; the sharpened sweep with lk₂(11,809)=1 and the arboreal
   identification, both locked); and **B565 — the gauge-behavior campaign** (18 cells + the
   123-kill exhumation): the ℤ/11 charge does not descend (T1); **the chiral index ≡ 0 — the
   fourth mechanism-level wall** (T3); Krasnov verified by computation; **the real-form theorem —
   the holonomy lands in F₄(ℂ) in no real form; compactness is the TDV gap** (H1); the triality
   match B299 ≡ Boyle (the one live generations thread, firewalled H120); rung-2 Galois = 8T15
   exact; **2^{2n+1} refuted at rung 3**; O_{M₁₆} ≅ O₁₈₈₄₅₀₉₀; B71 externally corroborated (HMP);
   B85 and L38 kills EARNED with their facts (the ⌈(n−2)/2⌉ law; the ℂ*-weight-0 theorem).

4. **The exhumation (owner-directed):** 123 banked negatives audited — **113 sound / 9 suspects
   / 1 cracked epitaph** (S014's "~60%" clause: never computed in-repo, does not reproduce;
   corrected — the kill stands on circularity). The post-B525 prereg-era discipline audits clean.

5. **Corrections ran in every direction:** seat errors caught (ω-conflation, the J-matrix,
   one-prime-per-rung, 2^{2n+1}); my errors caught by the owner (the bit-count) and by verify
   (the c_eff softening); agent overclaims rejected by the adversarial stage (P4, P19, R4's
   suppressed null rank data, H2-F4's "uniform" claim at p=11). No claim survived on authority.

6. **Net.** The gauge question is closed at the behavior level with four mechanism-level walls
   (values ×3-levels + hierarchy-ratios; selection-principle disjointness; chirality; compactness),
   and the object's own gauge story is complete in outline (abelian ladder, Cuntz algebras,
   torsion charges, screening flow, confining-like strings, KMS temperatures, arboreal Galois,
   linked charge primes). Three papers stand ready (PC23 reinforced-first, PC24 scoped vs PCF,
   PC25 with the compactness-gap headline). Promotion candidates flagged for §5: the T3 index-0
   wall and the real-form theorem — both theorem-shaped with locks.

*(window #869–#882; anchor = HEAD after the cadence change; next review due at 20 merges.)*


---

## Review 16 — 2026-07-14 (merges #884-#903 from Review 15; the chirality arc)

anchor-commit: `8452656`

1. **Suite:** **2143 passed / 12 skipped / 0 failed** (36:05, full run for this review) — the
   first fully-green full-suite run in three reviews: the named B207 flaky passed IN-SUITE this
   time. Also re-checked standalone this review:
   `test_b207::test_metallic_volumes_bounded_golden_minimal` passes 3/3 standalone runs; the
   standalone-stable / suite-flaky characterization stands (SnapPy retriangulation sensitivity
   under full-suite load; nothing in this window touched B207).

2. **Gates:** 7/7 green (framing, claims, firewall-oneway, append-only, atlas-fresh, attribution,
   tracked-forbidden). This is the **first review under the 20-merge cadence** set at #882; it
   fired at 21 merges. Governance notes: `.github/workflows/core.yml` remains deliberately
   untracked (disclosed in REPRODUCIBILITY.md, enforced by tracked-forbidden — not a hygiene
   miss); the review counter resets at this anchor.

3. **The window = the chirality arc, end to end.** The two-descriptions split (#884): the
   algebra face non-compact (proven) vs the measurement face compact (verified; ℂ¹⁵ = ℂ³×ℂ⁵ =
   the two ends) — compactness is constitutively observer-side, the TDV gap located at the
   coupling. The three papers drafted + finalized (#885): PC23/PC24/PC25, checker-verified,
   CANDIDATES → DRAFTED; Theorem-3 reproducibility gap closed (15 new locks). **B566** the five
   self-interactions: ★ the TRIPLE IDENTITY (ℤ/11 = N(φ⁵−1) = the 5-fold-cover torsion prime —
   the charge is geometric, n=5-specific); the N=p² dark-hyperbola law (LIVE, 7 levels); thermal
   time (KMS ≠ frequencies); ends-entanglement S=0.3217; measurement collapse SL(2,ℤ/15)^ab=ℤ/3.
   **B567** the Hamiltonian handoff refuted: the claimed six-level π/3 spectrum is impossible
   (projective order forced to 20; verified at levels 15 and 165). **B568** the object's own
   questions — prereg (7 cells + anatomy census of 17 named organs + CQ1–CQ5) and sixteen
   answers, eight jewels: the one-bit law H_n=n+H₀, the self-written arithmetic action, the
   split-memory heartbeat, mixed exchange statistics, the half-rungs (λ₀.₅=2.37798…), 66/66
   eyes in ℚ(√−3), reflex latency {0,1,2}, salience 1.83×; plus the assembled minimal play
   (7 actors/3 casts) and honest nulls. **B569** the sixteenth σ→SM chain adjudicated: Link 4
   CORRECTED — the handoff's modular data was inconsistent (h=1/3 with c=6 fails (ST)³=S², Z
   word-dependent −1/+1); the consistent E₆,₁ data (h(27)=2/3, proved from the root system)
   gives Z=+1, no chirality bit; Link 7 REFUTED — the 26 of F₄ is self-dual, zero chiral
   theories on the F₄ stage, the fourth wall re-derived from pure Lie theory. **B570** the
   selection-rules campaign, COMPLETE: C3 run first — E₆ level-2 modular data from scratch
   (51,840 Weyl elements), ρ(A₁) on the θ-odd 3-space NON-SCALAR, order 4, eigenvalues
   {1,+i,−i} — **the first positive chirality-sector signal in seventeen campaigns**
   (firewalled: C=S² central, no monodromy prefers 27 over 27̄); Q-A decided (the F₄-principal
   nilpotent is regular in E₆, Jordan (17,9,1) exact both sides ⇒ the Galois pair (5±√−3)/2
   kills both readings; the Klein four ⟨θ,σ⟩; registry T-θTANGENT wording corrected —
   amphichiral = antilinear conj∘θ, linear θ = hyperelliptic per B353); **AP4 THE FIFTH WALL**
   (chiral selectors exist in E₆ but none reachable — the holonomy factors through the θ-stable
   principal SL(2,ℂ); vector-like for ANY rank-1 embedding); AP2 Z=+1 for all 243 abelian
   theaters (Gauss–Milgram); AP3 the clock theorem ord(A₁ mod N)=π(N)/gcd(π(N),2) (N≤1000);
   C2 gap⟺chirality biconditional; C4 all cyclic covers amphichiral; C5QC quarantined (Q-C
   stays OPEN); THE_SELECTION_RULES.md audits the SM once (fails S+Λ+D; ONE live channel:
   C3's θ-odd dynamics). **B571** the day-0 internalization: 8 readers over the 8,044-line
   corpus, 106 candidates → 14 genuinely buried (B507 unlocked, Kubota–Leopoldt
   asserted-never-computed, B54's {−3,+5} twin quadratics = the earliest two-ended sighting,
   e₃ stalled mid-CRT, S031 m=3 blocked by a factually wrong reason) + the two-chiralities
   dossier (the object breaks c abundantly, is θ-symmetric). **B572–B574** the three chain
   adjudications with the corrected map: B572 — V1 refuted against an existing lock
   (27|principal = V₁₇⊕V₉⊕V₁), THE WELD named and locked (χ₂₇(z)=χ₂₇(1/z) — the holonomy
   cannot distinguish 27 from 27̄; clause 9's selector unforced), and the upgrade
   **S_odd(E₆,₂) = −i·(2/√7)[sin(2πst/7)]** exactly (S-block only); B573 — the bridge value
   exact (P(z₀)=6807/2+(4965√3/2)i, the cleanest proof σ moves the point), step 8 refuted
   (the 16 of Spin(10) is NOT principal-stable — no common refinement, the sharpest fifth
   wall), "topological protection" refuted (real Riley points u=−2±2√2), record corrected
   (no Fox-calculus ran; V2 still queued); B574 — the minimal orbit IS the A₁ orbit,
   centralizer A₅ = 35 ≠ 45 = D₅, no E₆ nilpotent orbit has a Spin(10) centralizer; the wall
   is rank-1-ness, not the orbit; THE BRIDGE QUESTION, FINAL FORM: the quadratic obstruction
   H¹×H¹→H² on the five off-factored directions.

4. **Re-verification (8 fresh-eyes cells, independent code, not the repo's).** R1-B569 CLEAN:
   h(27)=2/3 rebuilt two independent ways (Weyl dimension formula from the Cartan matrix AND
   E₆-inside-E₈ in ℝ⁸); the word-kill reproduced exactly in SL(2,ℤ) + 50-digit modular pairs;
   Gauss–Milgram pairings confirm c≡2/6 mod 8; the 26-of-F₄ self-duality re-proved via an
   independent ℝ⁴ root realization plus a reflection-orbit argument stronger than the banked
   one. R2-C3 CLEAN on the math: independent rebuild with a *different* Weyl enumeration and a
   *third* SL(2,ℤ) word (T·S⁻¹·T⁻¹·S) agrees to 1.4e-13; all three convention-robustness
   sentences now computationally verified (naive T fails modularity; mirror invariant; hybrid
   non-modular); the sine kernel cross-checked against the textbook Cardy M(2,7) S-matrix —
   matches up to a diag(1,−1,1) rephasing gauge. R3-QA: the Galois pair confirmed twice
   (independent word constructions; matches the classical ℚ(√−3) trace field), Jordan (17,9,1)
   via three unrelated code paths, B565's adjoint trace cross-confirmed; 25/25 locks green.
   R4-B570bank CLEAN: all three verifier repairs genuinely applied (AP4 downgraded to
   CONJECTURE in docs AND code; C4's honest methods breakdown matches the parametrization
   exactly; C5QC has no adopted test and zero conclusion-leakage anywhere); all 97 tests in the
   9 adopted files run and pass, no hidden tautologies (C1's is self-disclosed), no side
   effects; AP1's 35-element Hilbert basis independently re-derived **byte-identical**; AP5's
   orders 20/20 reproduced. R5-B571: all three spot-checked buried items confirmed exactly
   (B507 has no lock; e₃ literally PENDING; B54 zero cross-refs to B247–B261). R6-chains
   CLEAN: 8/8 locks pass; ρ built two ways, the full height spectrum reproduced; P(z₀) rebuilt
   directly from the weight multiset (exact symbolic match); the A₅ centralizer identified
   *structurally* (sub-Cartan matrix is a genuine A₅ path) rather than by dimension count.
   R7-hygiene and R8-firewall: no CLAIMS.md leakage anywhere in the window; the C5QC/Q-C
   quarantine consistent everywhere; "first positive chirality signal" properly scoped with
   no-SM-claim hedges at every occurrence; B572's M(2,7) claim correctly limited to the
   S-block. Every headline number in B569–B574 reproduced under independent recomputation.

5. **Issues found (6 real; none touches banked mathematics).** (i) **The stale-θ contradiction**
   (R3+R8, the window's one real defect-pattern): B571's dossier still asserts the
   pre-correction "the amphichiral involution IS θ, canonically" unqualified at THEOREM tier
   (`CHIRALITY_DOSSIER.md:23,:78`, `REPORT.md:115`) — B571 (#898) merged before the T-θTANGENT
   correction (#900) and was never patched, and the same wording propagated into CHANGELOG:83
   and the CAMPAIGN_STATUS B571 bullet *adjacent to the corrected entry*; THE_SELECTION_RULES
   §5 item 7 itself flags this as "adjudicate before anything leans on T-θTANGENT."
   (ii) The registry row's Locked-by column cites tests that don't exercise the
   antilinear/linear distinction; the actual locks are `test_b570_c1` + `test_b353` (R3).
   (iii) M(2,7) confidence mismatch: C3_RESULT calls it an unbanked HINT; B572 says "IS the
   M(2,7)-family S-matrix, Locked" — R2's Cardy check shows the identification is defensible
   up to the rephasing gauge, but the two docs must be reconciled. (iv) CAMPAIGN_STATUS.md was
   never updated for B572/B573/B574 (#901–#903) — the one-glance board is blind to three
   banked arcs (R7). (v) OPEN_LEADS.md has **zero** registrations for the arc's entire open
   frontier — the bridge question, V2/V3/V5, Q-C, the B571 top-5 revival queue, the
   prime-power hook — and L6 still carries the reasoning B571 proved factually wrong (R5+R7);
   B571's own queue was heading for burial by exactly the pattern B571 diagnosed. (vi) PC26,
   discussed as the contingent flagship in three banked docs, has no row in papers/CANDIDATES.md
   (R7). Nits, compressed: B570 RESULTS says "100 tests," actual 105; the whole window's doc
   headers read 2026-07-14 against 2026-07-13 commits (convention call for the owner); B399's
   second failed e₃ attempt (Jul 9, UNSTABLE) never folded back into triple_id.json; a no-op
   `assert 1 != 0` in test_b573:51; the Weyl-orbit BFS copy-pasted across three lock files;
   QA_RESULT.md:65 reintroduces the "dφ=θ" shorthand its own Level-3 section just corrected;
   a stale uncommitted RECURRENCE_ATLAS diff; `.log1`/`.log2` slip the gitignore glob. All
   fixes are bookkeeping; **ALL APPLIED in this review's closeout commit** (the B571
   correction notes, the registry lock-column, the M(2,7) gauge-precise reconciliation in both
   docs, the CAMPAIGN_STATUS board entries + phrasing, OPEN_LEADS L51–L58 incl. the corrected
   B137 deferral reason, the PC26 registry row, the 105 count, the e₃ second-attempt record,
   the no-op assert, the gitignore globs; the date convention left as a documented owner call —
   entries track the owner's working date, one day ahead of commit timestamps).

6. **Corrections ran in every direction.** Seat/handoff errors caught in-window: B569's
   inconsistent modular data (the word-dependent Z=−1 was an artifact of a non-representation)
   and its Link-7 chirality claim; B567's six-level π/3 spectrum (order forced to 20); B572's
   V1 branching (refuted against our own existing lock); B573's step 8, its "topological
   protection," and its record (the claimed Fox-calculus verification never happened); B574's
   D₅-centralizer crux (A₅, 35≠45); B568's L5 sign. My errors caught: the **Jordan-block bug in
   my own first Q-A lock** (sl₂ strings step by 2 — caught and fixed before banking), and the
   T-θTANGENT wording I banked, corrected by the verifier (**the registry fix**: amphichiral =
   antilinear conj∘θ; the ℂ-linear θ = the hyperelliptic involution). Verifier catches applied
   and now independently confirmed applied (R4): AP4's biconditional downgraded to CONJECTURE,
   C4's methods-count honesty, the C5QC quarantine. This review's cells added the six issues
   above plus a third independent SL(2,ℤ) word and a gauge-resolved M(2,7) identification.
   No claim survived on authority.

7. **Net.** The chirality arc is adjudicated end to end: seventeen chains in, the walls stand
   at five (values, selection-disjointness, chiral index ≡ 0 — re-derived twice this window,
   compactness, and the reachability wall AP4, sharpened by B573's no-common-refinement and
   diagnosed by B574 as rank-1-ness, not the orbit) — and the arc's one genuinely live channel
   is C3's θ-odd dynamics at level 2 (order 4, the ℤ/7 sine kernel), firewalled, no SM claim.
   Nine of the seventeenth chain's clauses stand because they were already ours. **Promotion
   candidates for §5:** the AP4 fifth-wall theorem, the AP3 clock theorem, the Q-A trichotomy
   (Jordan (17,9,1)), and the sine-kernel identity — all theorem-shaped with locks. **The
   queue, in order:** FIRST the bridge/quadratic-obstruction computation (H¹×H¹→H² on the five
   off-factored directions — unobstructed ⇒ rank-≥2 reps exist and the selector question
   reopens; all obstructed ⇒ the sixth wall); the B571 revival queue (Q-C transport, the
   criticality theorem + B507 lock, e₃ completion, the Kubota–Leopoldt discriminating fact,
   S031 m=3 under the corrected reason); B572's V2 (Fox H¹=6, the PC25 strengthening), V3
   (B299 orbits ↔ the three 16s), V5 (global gap⟺chirality with Galois descent); and the
   level-3 prime-law hook (level 1 inert, level 2 = the ℤ/7 sine kernel, ω₄ enters at level 3 —
   does the θ-odd kernel follow a prime law up the levels?). All of these enter OPEN_LEADS.md
   in this review's closeout, per issue (v).

*(window #884–#903; anchor = HEAD after B574, the bridge question in final form; next review due at 20 merges.)*

## Review 17 — 2026-07-14 (merges #904–#923 from Review 16; the construction arc / Round 3)

anchor-commit: `3c0fa84` (pre-closeout HEAD; the closeout commit resets the counter)

1. **Suite:** **2187 passed / 15 skipped / 2 failed** (43:55, full run for this review). Both failures diagnosed in-review: (a) the named B207 flaky (`test_metallic_volumes_bounded_golden_minimal`) — its Review-16 characterization has DEGRADED: it now fails ~1/3 STANDALONE as well (1 fail in 3 standalone runs this review; SnapPy retriangulation nondeterminism) — a deterministic re-derivation of this lock (seeded/canonical triangulation) enters the queue; nothing in this window touched B207. (b) `test_no_hardcoded_paths` flagged a literal machine path in `tests/test_b578_v3_reframe.py:7` (a B578-era slip of mine) — FIXED in this closeout (relative path; 3/3 green after the fix). No mathematical lock failed.

2. **Gates:** 7/7 green throughout the window; the 20-merge cadence fired exactly at 20 (the
   counter mechanics now clean after Review 16's first-run overshoot). `.github/` remains
   deliberately untracked (disclosed; enforced by tracked-forbidden).

3. **The window = the construction arc, end to end — the owner's reorientation ("the energy
   goes to the construction") executed.** **B575** THE BRIDGE OBSTRUCTION: e₆ built exactly in
   gl(27) (GF(2) sign-solve), the quadratic obstruction Q: H¹×H¹→H² ≡ 0 identically (21
   components, exact ℚ(√−3)) — the bridge opens at second order. **B576** the deformed
   closure: every sl₂-stable subalgebra is a block-sum; θ-even sums close in F₄; all six
   forcing channels nonzero — **the chirality is exactly the θ-odd motion.** **B577** the
   reconciliation: B575/B576 rediscovered the banked {4,8}-integrability program (B352/B265)
   — two disjoint pipelines now agree on all 21 zeros (epistemically stronger); the non-recall
   failure mode named and guarded (**MB13**: keyword-grep + atlas oracle before every prereg;
   it caught 4+ near-rediscoveries later in this very window). **B578** the debt clearing:
   Massey/third-order obstruction vanishes exactly (B370 discharged); e₃ = 2cos(2π/9)/1728
   exact (minpoly x³−3x+1); K₃ is DEGREE 6 (reverting MY wrong B137 "correction" — B125's
   table was right); the golden 2+3+3 octic at level 3; the global duality unconditional at
   E₆; the Kubota–Leopoldt claim RETRACTED with the discriminating fact computed + the exact
   L(χ₁,μ)+L(χ₂,μ) = 432·e₃ identity. **B579** the session handoff adjudicated (scan →
   HINT_LEDGER; the duet quartic corrected; two false "CC verified" attributions caught).
   **B580** THE CHORD PROGRAM: the owner's coupling thesis preregistered as computable cells;
   the binding run-order (no SM references in cells; step 7 only); the literature dossier
   adopted; Round 1 run — the level-1 state is the knot-independent vacuum column, the filling
   covectors span exactly the θ-even plane, H128–H130 killed blind, THE DIAL MAP banked (θ-odd
   slots {4,8} → full e₆; θ-even → f₄; zero → sl₂). The jewel audit registered five veins
   (L73–L77). **B581** the six torsions: the six twisted Alexander polynomials at Sym^{2m}(ρ_geo)
   via Wada, exact over ℚ(√−3); **THE SIGN LAW sign(τ_m) = (−1)^m** (positive exactly at the
   θ-odd {4,8}); Δ₁ = (t−1)(t²−5t+1); 7 saturates the tower. **B582** the first constructed
   play with chiral matter: the θ-odd-twisted mirror-double closes on e₆ ⇒ Zariski closure
   E₆(ℂ) ⇒ the 27 complex/chiral; the fifth wall (rank-1) does not apply — executed same-turn
   under the owner's directive. **B583** its content: X1 no real form (the coupled character
   non-real, the banked B572 witness; D10 ⇒ no forced branching — neither 16+10+1 nor
   trinification); X2 FAILED as computed (Vol/CS role inversion — verifier catch; corrected
   structure registered); **X3 THE SECOND UNHEARABILITY THEOREM** (vacuum C-fixed, [C,S] =
   [C,T] = 0 ⇒ fillings never hear θ-odd at ANY level) — the theorem that fixed Round 3;
   the #918 lock merged red (a process slip, owned) and fixed to 2/2 green in #919. **#920**
   namespace reservations (packaging placeholders; brew tap live externally). **B584 ROUND 3
   — THE LISTENER:** bare knot states have zero θ-odd component (J₃ = J₃̄ computed — the
   third unhearability; the mirror ALONE is deaf); the listener = the ANTIPHASE mirror
   channel, tr_odd = ½(Z − Z_C); BLIND: on SU(3)₂ tr_even = 0 exactly and tr_odd = −1/φ —
   **the recurring golden value IS the chiral channel's voice**; the odd block = the order-10
   golden rotation; the even block = a silent order-20 clock; level-rank realizes one number
   in two opposite parity sectors. **B585 THE LISTENER'S LAW:** the naming theorem — the
   C-twisted play is the play of the OTHER SL(2,ℤ) lift (the −A₁ Sol bundle): **chirality is
   what the two lifts agree on**; LAW-O verified on held-out levels incl. the κ=20 additive
   collision (= 1/φ²): tr_odd(RL; SU(3)_k) = [4|κ] − [5|κ]/φ — a two-tone chord; the 60-clock
   ticks at the golden-voiced κ=10,15 (L77's number); LAW-E died on hold-out (banked dead);
   the field-containment mechanism preregistered and REFUTED same-arc (silver fires on
   multiples of {4,5,7}; bronze interferes destructively at κ=10) — only the golden/minimal
   word has the clean constant law. **B586** chat-1's Round-3 handoff processed
   verify-don't-trust: R3-A frame-corrected (Sym-blocks grade the adjoint, not the stage;
   the principal shadow has C = 1 — the proposed sign-law unification is not a defined
   computation) and computed blind — **E₆₂ also hears everything (Z = +1, tr_even = 0)**;
   NO golden anywhere on E₆ (the −1/φ is stage arithmetic, not object-universal); the three
   per-pair chirality amplitudes banked; R3-B superseded by the naming theorem (the C-twisted
   torus is Sol — census/volume/CS/trace-field ill-posed; the "CS = cosmological constant"
   hook dies); R3-C answered structurally (invertibility B279 + RT duality ⇒ J₂₇ = J₂₇̄ at
   EVERY color: the solo antiphase is zero — chirality is chord-borne, proven).

4. **Re-verification (fresh-eyes cells, independent paths).** R1 CLEAN: tr_odd at k=2,7
   reproduced via THREE SL(2,ℤ) words (B238's RL; T²ST; TST⁻¹S⁻¹) — the balanced words agree
   exactly; the unbalanced T²ST differs by exactly the central framing phase i (understood,
   not an error); the exact identity 2cos(3π/5) = −1/φ verified symbolically (sympy), and
   B578's minpoly(1728·e₃) = x³−3x+1 re-derived symbolically. R2 CLEAN with one catch: the
   sign law re-audited from the banked JSON initially came out OPPOSITE at every m —
   diagnosed as the JSON storing the RAW Wada quotient (units ±tʲ); under the banked
   monic-at-top-degree convention all six signs AND all six factorization magnitudes
   (τ₄ = 2⁷·3·7·97 = 260736, τ₅ = −2⁷·3⁴·5²·7²·13 = −165110400, …) match exactly. R3 CLEAN:
   the three E₆₂ per-pair amplitudes rebuilt through the SECOND word (TST⁻¹S⁻¹) agree to
   5e-9; tr_even = 1.4e-14. In-window double-verifications already banked: B577's
   two-pipeline agreement (B575 ↔ B352 on all 21 zeros); B585-M1's sweep independently
   re-confirming LAW-O over κ = 21..26 beyond the registered hold-outs; B586 reproducing
   every C3 gate before extracting new numbers.

5. **Issues found (6 real; none touches banked mathematics).** (i) **CAMPAIGN_STATUS missed
   six banks** (B578–B583 had no individual board entries — a recurrence of Review 16's
   issue (iv); B584 carried only a pointer). FIXED: a compact catch-up block inserted in this
   closeout; the standing rule is restated — the board is updated in the SAME PR as the bank.
   (ii) **`six_torsions_results.json` is unit-ambiguous** (raw quotient; a naive reader flips
   every sign of the sign law). FIXED: a units note appended to B581's FINDINGS; the JSON
   itself left as-is (append-only data). (iii) **The #918 red merge** — a lock merged failing
   (sympy-in-numpy type error), violating the pytest-before-merge rule; fixed same hour in
   #919 (2/2 green) and owned in the fix commit. The rule stands: no merge without the new
   locks green. (iv) **#920 merged on gates alone** (no pytest) — acceptable for a
   no-code packaging/docs PR, but the exception is recorded here explicitly rather than
   silently. Nits: B585's prereg says hold-outs "k = 13..16" while the run used 13..17 (the
   17th added deliberately for the κ=20 collision — disclosed in the FINDINGS, now here);
   the S² sign convention differs across stages (−C on B238's SU(3)_k, +C on E₆₂) — both
   FINDINGS record it, no action; memory files updated in-window are consistent with the
   banked record.

6. **Corrections ran in every direction (the discipline's health check).** Cross-seat errors
   caught: chat-1's R3-A frame conflation (adjoint Sym-blocks vs stage primaries) and R3-B
   geometric premise (hyperbolic double → actually Sol / graph manifold; the CS-hook dies);
   B579's two false "CC verified" attributions; the duet quartic. My errors caught and fixed:
   the #918 red merge; the B137 K₃ "correction" that B578-D6 reverted (B125 was right); the
   six-torsions control assertion (Milnor torsion — division legitimately non-exact for the
   trivial rep); B585's LAW-E guess (killed by its own hold-out) and M1 mechanism (killed by
   its own preregistered prediction); this review's R2 initially misread the JSON units — the
   review corrected itself before flagging the law. Verifier catches applied in-window: X2's
   Vol/CS role inversion. No claim survived on authority.

7. **Net.** Round 3 of the chord program is closed end to end: three deafnesses (vacuum X3,
   filling, bare state at EVERY color via invertibility + duality), ONE listener (the
   antiphase mirror channel, operationally ½(plain − mirror-twisted) = the two-lifts
   agreement), and on both banked stages the listener hears the ENTIRE invariant (tr_even = 0;
   −1/φ golden, +1 at E₆₂) — the number is the stage's (LAW-O's two tones on the SU(3)
   tower), the all-θ-odd pattern is the object's. The five walls stand untouched; the live
   channel matured from "C3's θ-odd dynamics" (Review 16) to a held-out-verified LAW plus a
   sharp mechanism question. **Promotion candidates for §5:** the naming theorem (chirality =
   lift-agreement), LAW-O (the two-tone chord), the antiphase identity, and the every-color
   solo-antiphase-zero theorem. **The queue, in order:** (1) **L82** the fixed-point
   mechanism (one derivation should explain LAW-O, LAW-E's failure, and the tone
   interference); (2) **L81(a)** the sector-exchange proof at the parity-projector level;
   (3) the corrected X2 recompute (interference = real Vol-exponential × signed 1/τ_m);
   (4) **L83(a)** exact identification of the three E₆₂ per-pair amplitudes; (5) **L80(a)**
   commit the B580 Round-1 Q1 artifacts + lens-space-gated locks; (6) the PC26 drafting
   decision (its Massey companion is now satisfied by B578-D1); (7) the B571/B572 revival
   remainders (S031 m=3; V2/V3/V5).

*(window #904–#923; anchor = the Review-17 closeout commit; next review due at 20 merges.)*

## Review 18 — PRE-COMMITTED SCOPE ADDITIONS (registered 2026-07-14, owner directive)

Beyond the standard cadence, Review 18 MUST include:

1. **The provenance sweep (external-verification pretense).** From day 0 to
   date, all work on this project has been the owner plus AI seats. No
   external human collaborator, no peer review, no third-party verification
   has occurred. The sweep: scan every public-facing document (README, docs/,
   papers/, frontier FINDINGS, CHANGELOG) for language that could be read as
   claiming external verification — "verified", "independently confirmed",
   "checker-verified", "the verifier", "adversarially verified", "audited",
   "specialist" — and either (a) rephrase, or (b) ground it in a single
   PROVENANCE.md stating explicitly: *all verification in this repository is
   internal — independent re-computation within the project's own toolchain
   by the owner and AI-assisted sessions; none of it constitutes external
   peer review.* Every "verified" then reads against that definition.
2. **The inner-terminology legibility sweep.** Session-internal vocabulary
   (seats, chats, handoffs, banking, locks, gates, theaters, the firewall,
   arcs, B-numbers) that is load-bearing in public documents must be defined
   once (a TERMINOLOGY.md or a README section) or rephrased where it would
   confuse an outside reader; nothing may rely on inner shorthand to carry a
   scientific claim.
3. Nothing banked may pretend to a review status it does not have; papers/
   drafts must carry their true status (internally verified drafts, not
   refereed results).

**Timing override (owner directive, 2026-07-14):** Review 18 fires when the
L85 campaign RESOLVES (outcome A/B/D banked), not mechanically at 20 merges.
The counter may exceed 20 in the meantime; the pre-committed scope above
(provenance + terminology sweeps) is unchanged. The campaign is the priority;
everything else waits.

- 2026-07-15: L85 RESOLVED (outcome B, PR chain #951–#962+). Per the owner override, REVIEW 18
  FIRES NOW: the provenance sweep (PROVENANCE.md; no external-verification pretense — all
  verification internal, owner + AI seats), the terminology sweep (TERMINOLOGY.md; inner terms
  labeled), papers carry true status. This window's corrections to consolidate: the V1/V3 sealing
  errata pattern (MB12 applies to operations AND criteria), the D2-retraction supersessions, the
  B591 terminology fix, the quarantined pre-synthesis chain (B517→B530→B531→B532, P43/P46/P51).

## REVIEW 18 — EXECUTED 2026-07-15 (fired on the L85 resolution, per the owner override)

Scope as pre-committed: **the provenance sweep** — `PROVENANCE.md` §0 added
(all verification INTERNAL from day 0: owner + AI seats; "verified" =
recomputed by a second internal pipeline, never an external referee;
literature citations compare against published mathematics, they do not
imply external checking of this work); `README.md` carries the same
statement up front; `papers/README.md` and `papers/REVIEW_VERDICT_2026-07-05.md`
qualified ("four independent reviewers" → internal AI-seat reviewers).
**The terminology sweep** — `TERMINOLOGY.md` created at the root: the full
inner vocabulary (bank/seat/lock/gate/prereg/firewall/stage/fold/dial/weld/
hearing/clock/width/chain/outcome-table/MB12/verify-don't-trust) glossed
into plain mathematics with pointers to the banked definitions; stated
plainly that these are internal working names, not established terminology.
**Papers true status** — the papers directory rule re-affirmed (candidate ≠
proven ≠ publication-ready; all review internal). Consolidated from this
window: the V1/V3 sealing-errata pattern is now a standing memory rule
(MB12 covers operations AND criteria). The quarantined pre-synthesis items
(B517→B530→B531→B532 chain, P43/P46/P51, B591 terminology) remain queued
for the synthesis pass — they are corrections to specific banked findings,
not provenance/terminology items, and stay tracked in REVIEWS/OPEN_LEADS.
Counter: Review 18 done; the counter resumes normal cadence.

anchor-commit: `0f90167` (Review 18, merged as #964 — the anchor line was omitted at banking;
added here so the decadal counter registers the executed review.)

## REVIEW 19 — EXECUTED 2026-07-15 (the post-campaign sweep, B601–B623)

The ~32-merge stretch reviewed: (i) all in-flight corrections verified
present (the V1/V3 sealing errata with hashed amendments; B609's
exploratory unit-modulus note superseded by B611; the object-NAMING
correction propagated to B610/B616/B618/B619 — census m136 = the silver
RRLL bundle; the R²L trace-4 object relabeled); (ii) the sealed-protocol
record is complete (B614 design → B615 comparison → B616 held-out → the
literature target-source caveat routed to seat 4); (iii) promotion
candidates confirmed: B613 (closure theorem), B617 (sign-law family
theorem), B620+B623 (the conductor mechanism with the derived
discriminant identity) — novelty boundaries mapped by the 2026-07-15
literature round (Jeffrey-absence confirmed by direct read;
Andersen–Jørgensen prior art APPLIED to PC26 Thm 7.2's scope, which was
the review's one required correction); (iv) no external-verification
pretense found in the stretch; provenance statements intact. The B618↔
B621 observable reconciliation and the odd-κ reciprocity lemma are the
stretch's registered residuals.

anchor-commit: `1db9228` (Review 19; #996)

- 2026-07-15 (the director's timing override, after #997): REVIEW 19 is marked INTERIM — it ran
  before the campaign's task queue completed. The next review (the completion sweep) fires ONLY
  after the queue drains: (1) the six-exponent silver exterior family, (2) the B618↔B621 observable
  reconciliation, (3) the odd-κ reciprocity lemma, (4) the field-crossover mechanism. The review-due
  counter is advisory until then per the director.

## REVIEW 19 — COMPLETION SWEEP, 2026-07-15 (the queue drained per the director's override)

The four queued tasks: (1) the silver six-exponent exterior family —
COMPUTED, calibrated 6/6, SEALED hash-first (B627), compared under its
own later seal (B628: SM-silent, null-compatible); (2) the B618↔B621
observable reconciliation — CLOSED (B624: Cm is the twelfth group
element; the two reflection copies align at 12|κ); (3) the reciprocity
lemma — RESOLVED-AS-SCOPED (B625: the criterion is 3|κ, the A₂
discriminant; a B623 bug fixed; the κ-unconditional form is a registered
open lemma, not a campaign blocker); (4) the field-crossover mechanism —
DISSOLVED into the Jacobian reality law (B626: J real ⟺ amphichiral, the
pairing-chirality law's fourth appearance). Sweep verdicts: all seals
hash-verified in-run; the hash-first order honored (values #1001 before
design #1002 before distances); no external-verification pretense in the
stretch; the naming correction (m136 = silver RRLL) propagated
everywhere including the new arcs. BRANCH 3's consolidated state: one
source-sensitive amplitude suggestion (p = 0.078) vs uniformly null
controls and held-out families — the stopping-rule conditions for
closing SM-values at this level are met pending seat 4. Registered open
residuals: the κ-unconditional reciprocity form; the m = 7, 8, 11 exact
identifications; the discrete-branch IDs per word; PC26 v2-final.

anchor-commit: `40070ad` (Review 19 completed; #1002)

## REVIEW 20 — EXECUTED 2026-07-16 (the standard cadence; window #1003–#1034, B629–B645)

**The declared modulus (what this review is and is not):** the window's 32
first-parent merges reviewed via their FINDINGS + ledger entries + locks;
the sealed hashes spot-re-computed (not trusted from banked lines); the
fast lock suite re-run in full; OA_SLOW heavy locks NOT re-run (trusted
green from their banking runs); arcs before #1003 not re-read. This review
certifies protocol integrity and record honesty for the window — it does
not re-derive the mathematics (the locks do that).

**(i) In-flight corrections verified present:** the B637 stage-1
quarantine with both bug fixes documented in-trail (the Φ₂ prefix
transcription; the chain machine's H₁ equivariance) and the corrected
gates green; B638's closure overstatement corrected in place (the 10-dim
residual stated); cc2's h¹ = 3 withdrawal propagated (TERMINOLOGY, L92
re-scope); B640's float64 first run discarded and rebuilt on the banked
80-dps builder; B632's failed transcripts preserved byte-faithfully.

**(ii) Protocol integrity (hashes re-computed this review):** B629 sealed
values 0ec9ac39 ✓ (matches the banked line); B630 design e217e623 ✓
(matches); B643 prereg 76d64ba0 ✓ (its lock re-computes the hash live);
B644 prereg b77e5bdf ✓ (matches). **B634: the prereg hash was NEVER
recorded at sealing** — the review verified single-commit provenance
(#1011, unamended; the erratum is a separate file) and recorded the hash
post-hoc with that label (frontier/B634_conductor_chord/
ARTIFACT_HASHES.txt, 77774a61) — the second instance of the omission
class B643's #1034 repaired; standing-rule candidate registered (R20-11).
Hash-first order honored across the window (values → design → run;
B631's MB13 retro sweep in-doc). The B644 M3 reference-table sealing error was disclosed in-doc
per MB12 — the E2 pattern; the factorization gate passed as sealed.

**(iii) Advancement (against LAW_MAP strength classes):** new THEOREMs —
the cubic dichotomy (B632/B637), the swap real structure (B638), the
hearing-group theorem (B640), the twist-frame tone law + Plancherel
(B641), the Galois ear (B642), the congruence-shadow theorem (B644,
closing L94: the ear derived from the monodromy arithmetic); new WALLs —
the typing wall 1′, the flip wall (B643, closing L93); new LAWs — THE LAW
OF THE CHORD'S CORE (24ζ₆, 9/9), the chirality-exclusion law, the unit
cross-ratio law + the 13-dial (B645). Resolved-negatives: B631 (the
matrix comparison, structured-null, power-validated), B639 (the θ-twist
realization; the fiber-pairing theorem stands). Longest-stuck: LAW-O's
per-term proof (L82 W2) and the exterior sign law's proof — both
pre-window, both still open. No LAW_MAP row found overstated against its
banked evidence (rows spot-checked at B637/B638/B644/B645).

**(iv) Promotion sweep (§5.1):** the eight candidates above meet the §5
mathematical bars in their arcs (exact + locked + scrutinized in-trail);
ALL held at frontier pending the novelty boundary — no prior-art pass ran
this window (NEEDS-SPECIALIST per the standing rule); none promoted by
fiat. The one candidate with a mapped novelty boundary from the 2026-07-15
literature round (PC26's theorem set) keeps its Andersen–Jørgensen scope
note.

**(v) Provenance + terminology (the required correction):** the window's
records used "the external audit" for the oaudit seat — an AI seat in a
read-only clone: external to the session, INTERNAL to the project. This
could read as third-party verification (the E10 class). Fixed this
review: live documents rephrased (B632/B634/B635 FINDINGS, the REBASE
doc); historical occurrences in append-only ledgers grounded by a new
PROVENANCE.md §0 paragraph defining the term. TERMINOLOGY.md extended
with the window's load-bearing terms (the chord, the core law, σ*, τ*,
the congruence shadow, the 13-dial, the audit seat). Papers carry true
status (PAPER.md's internal-verification statement intact).

**(vi) Lock suite (re-run in full by this review):** 2011 passed, 31
skipped, then ONE in-suite failure — `test_e62_hearing_matrix_gates`
(B629), which PASSES in isolation: an order-dependent global-state leak.
Diagnosis: the mpmath precision (`mp.mp.dps`) is process-global; a
module-level setter runs at collection and any later-imported setter or
unrestored runtime change starves later high-precision locks (the class
was already documented inside test_b204 with the house repair: per-test
setting). Repair (this review, structural): `tests/conftest.py` autouse
fixture restores the entry precision after EVERY test (kills the class
suite-wide), and the b629 lock converted to the b204 per-test pattern;
verified passing in both file orders. The `-x` halt left the
alphabetical tail after b629 unexercised in the first pass — re-run
separately: 313 passed, 4 skipped, TWO further failures, both
pre-existing committed hygiene debt caught by the full re-run:
(a) `test_no_hardcoded_paths` — eight frontier scripts (B621, B623,
B624 ×4, B632's adopted verifier) carried absolute machine paths;
all converted to `__file__`-relative; (b) `test_public_surface_scan` —
per-seat AI labels ("chat-1"/"chat-2") in OPEN_LEADS rows and the new
LAW_MAP witness columns; rephrased seat-neutrally, and the scan's
living-docs list EXTENDED to guard LAW_MAP, ERROR_LEDGER,
WORKING_RULES, and GOVERNANCE. All repaired locks re-verified green.
The runtime leaker behind the b629 failure was identified exactly
(test_b61_sl5 sets dps 50/40 in test bodies without restore; sorts
immediately before b629) — the conftest restore neutralizes it. New
error-ledger class registered (E12, global-state leakage between
locks). Final tally: 2324 passing locks + 35 skips across the two
passes; three findings, three structural repairs, zero deferred.

**(vii) Residuals from Review 19:** PC26 v2-final — CLOSED this window
(the full absorption: §7.7, §8′, §9.7–9.8, wall 1′); the κ-unconditional
reciprocity, the m = 7/8/11 identifications, the discrete-branch IDs —
untouched, carried below.

### Action items (Review 20)
- [>] R20-1: CARRIED to R21-1 (no arc addressed it this window)
- [>] R20-2: CARRIED to R21-2 (no arc addressed it this window)
- [>] R20-3: CARRIED to R21-3 (no arc addressed it this window)
- [>] R20-4: CARRIED to R21-4 (note: B656/G5's Mayer–Vietoris reduction machinery is now available for it)
- [x] R20-5: RESOLVED BY DISSOLUTION (B647 cells 1–3, 2026-07-16) — the 24ζ₆ magnitude is basis-GAUGE (c₀/c₁-covariant; any unit achievable); the invariant content = the unit cross-ratio law (mechanized: cell 1's reduction + cell 2's anomaly characterization Y = ½·conj(chain defect), the σ*-law's exact mechanism); the pipeline-gauge cross-double constancy recorded as convention-relative; silver (B649) confirms invariants-reproduce/gauge-doesn't
- [>] R20-6: CARRIED to R21-5 (enriched in-window: the silver's lit deviations are 13·211-adic; the naive split-prime reading fails; two-object data in hand)
- [x] R20-7: RESOLVED (B649 stages 1–3b-ii, 2026-07-16/17, #1046–#1050) — the m136 exact E₆ holonomy BUILT over L = ℚ(s,i) and the full silver chord computed (27-letters, 3/5/1 grammar, swap σ*, Y-tensor); the C4 content delivered and verified by cc2 receipts + B657's independent re-runs
- [>] R20-8: CARRIED to R21-6 (still owner-optional)
- [>] R20-9: CARRIED to R21-7 (NEEDS-SPECIALIST stands; the candidate list has GROWN — see R21's promotion sweep)
- [x] R20-10: RESOLVED for every packet that landed — four tranches verified + integrated (B646 wave-2 11/11 seals; B651 wave-3; B656 digest queue 7/7 seals + independent confirmations; B657 invariant line 8/8 seals + end-to-end re-runs); the L95 web-seat prereg never landed — carried alone as R21-8
- [x] R20-11: DONE (2026-07-16, #1038) — `docs/SEAL_LEDGER.md` generated (`scripts/seal_ledger.py`, regenerable): 120 sealed docs; 95 unrecorded-but-single-commit (pre-ritual arcs; content verifiably = banked content via git provenance); 8 amended-after-banking → 7 pure appends (the results-in-doc pattern, benign) + 1 designed slot-fill (B565's declared "pending" handoff rows, commits titled "slotted", trail-visible; today's rules would append). ZERO silent tampering. Gate decision: no new gate — the regenerable ledger + the template's §7 protocol-integrity item cover detection; forward rule (per-arc ARTIFACT_HASHES) already standing.

*(The next review is the first under GOVERNANCE §15 — the constitutional
pilot: it must open by closing or carrying every item above.)*

anchor-commit: `0c2c6d0` (Review 20; #1035)

---

## REVIEW 21 — EXECUTED 2026-07-17 (THE CONSTITUTIONAL PILOT — first review under GOVERNANCE §15; window #1036–#1064, B646–B657)

**The loop (template item 1):** every Review-20 action item closed or
carried above — R20-5/-7/-10/-11 resolved with evidence pointers;
R20-1/-2/-3/-4/-6/-8/-9 carried into this review's block (same content,
new ids). The `review-actions` gate reads the superseded block clean.

**The declared modulus (item 2):** the window's 29 first-parent merges
(#1036–#1064) reviewed via their FINDINGS + ledger entries; the arcs
B646–B657 read in full (this seat authored or adjudicated most of them —
the PILOT CAVEAT: reviewer = author for much of this window; independence
rests on the multi-seat receipt loop (cc2's receipts on B649; this seat's
receipts on cc2's four packets), the exhaustive lock suite, and the exact
artifacts, not on reviewer distance); the fast suite re-run in full
2026-07-17 (950 passed, 19 skipped, 1 order-dependent flake — see item 4);
OA_SLOW heavy locks NOT re-run (trusted green); arcs before #1036 not
re-read. This review certifies protocol integrity and record honesty for
the window; the locks carry the mathematics.

**(3) Advancement.** The window's class moves, largest first: the
CALIBRATION CAMPAIGN ran seal-to-closure (B648→B652→B653: GATE B N = 1;
the C′ zero-calibration event; OUTCOME A at LOW weight; the provenance
erratum owned; license SPENT — the record's first full one-shot lifecycle).
NEW THEOREMS: the melody theorem + jump law (325/325) + PSL-factoring +
generic-silence CERTIFIED (B651); the anomaly characterization Y = ½·conj
(B647); the tone–character identification (B654); sign-hears-the-
discriminant (B656); the (i₁,i₂) dimension-grammar reduction (B656/G5).
NEW WALL: the equivariance wall (B650, wall 9 — the classical→stage
functor is GROUP-functorial, never module-linear). NEW LAWS: the
conductor-clock completion (B596 DATA → DERIVED; L84 discharged); the
mirror generic + sector-carry laws; the subfield/shape-field law
candidate; Q-AREA's universal factor 2; the portal law + one-per-block
(B657). DISSOLVED: the 24ζ₆ core ratio (R20-5, basis-gauge). STUCK
LONGEST: R20-1/-2/-3 now carried across two review cycles (from R19); the
13-dial mechanism (since B645). STATUS-VS-EVIDENCE annotation: the
sign-hears-the-discriminant row's THEOREM label rests on the pair-evenness
lemma at ramified primes verified EXHAUSTIVELY (207,384 cases + this
seat's fresh W(D4)/fresh-word battery), not yet abstractly — R21-9 files
the abstract proof as a bounded cell; no other row's status was found to
exceed its banked evidence.

**(4) Error-class recurrence.** E4 (unverified premise): THE window
instance — the C2 design's "unpublished by causality" was FALSE (JUNO's
paper predated the seal by 8 months); cost = the held-out grade
(void-as-held-out; the letter survived); the standing rule that would
have caught it = L99's factual-review lane (registered, awaiting the
owner — R21-10). Related instance: both seats' "~9σ" separation tables
were asserted-not-computed (actual: 0.88σ at 4/13) — corrected in the
B653 addendum. E11 (overextended record): two near-instances caught
pre-commit (64-hex from 8-hex verified prefixes); zero merged. E12
(global-state leakage): RECURRED — test_b353 fails full-suite-in-order,
passes alone and with neighbors; leaker unlocalized (ledger instance
filed 2026-07-17; R21-11). E13 (stale artifact text): minted this window
(B649's "pslq" header + "projective" comment; five dated errata); the
pre-seal narration grep is the standing counter-rule. NO new error class
this window.

**(5) Provenance spot-sweep.** The Review-18 phrase list grepped across
the window's frontier FINDINGS + README + CLAIMS: zero pretense hits
(the only match is README's own §0-style disclaimer). "Independently
verified/confirmed" in B656/B657 reads against §0's definition (a second
internal pipeline) — consistent. TERMINOLOGY: ten of the window's
load-bearing terms were UNGLOSSED (the calibration campaign / one-shot
license; the C′ event; the grammar table / N; the conductor-clock law;
sign-hears-the-discriminant; the sector-carry law; the (i₁,i₂)
reduction; the invariant line; the portal) — glossed in THIS review's PR
(TERMINOLOGY.md, +10 entries).

**(6) The §5.1 promotion sweep.** Every THEOREM/LAW candidate remains
blocked on the single named blocker: the prior-art/novelty pass
(NEEDS-SPECIALIST; carried as R21-7). The candidate list grew this
window: + the melody theorem, sign-hears-the-discriminant, the
conductor-clock law, the portal law, the (i₁,i₂) reduction, the
tone–character identification. Deferral is explicit, per the template.

**(7) Protocol integrity.** Six window seals spot-RE-COMPUTED against
their banked lines, all matching: B648 campaign a463c6aa ✓; C2 design
864909ce ✓; PREDICTION 4392e271 ✓; B654 prereg 299c7a4c ✓; B652 prereg
c8cae450 ✓; B655 prereg fcc8cb8b ✓. Packet seals verified on receipt:
B656 7/7; B657 8/8 (both with disclosed privacy patches + originals'
hashes in manifests). Hash-first order honored through the campaign's
three-way seal choreography (comparator extraction sealed before the
prediction file moved; hashes verified on both ends). The seal ledger
regenerated (#1063). One repaired omission class: none new this window.

**Optional enrichments declared:** view regeneration RAN (seal ledger
#1063; atlas per-arc); terminology repair executed in-place (item 5);
methodology delta = L99 (already registered, not a new arc); source-code
health and reader-path check NOT run this cycle (declared, per the
template's honesty rule).

### Action items (Review 21)
- [x] R21-1: DONE (B666/W31, 2026-07-17) — THE UNCONDITIONAL FORM: B625's 3|κ boundary was a presentation artifact (the level-3κ even-form hypothesis holds for every κ; Gram certificate; 312/312 + 120/120 exact incl. every 3∤κ case; the E₆ aggregate born unconditional)
- [x] R21-2: DONE (B666 cell 9, 2026-07-17) — all six exponents confirm EXACT INTEGERS; the sealed m=11 digits adjudicated as input-precision noise (the B627-era hazard resolved); sign law holds on the exact values
- [x] R21-3: DONE (B666 cell 9, 2026-07-17) — the J-spectrum and per-word branch identifications banked (run-1 failure preserved; run 2 clean)
- [x] R21-4: DONE (B666 cell 8, 2026-07-17) — θ₂₇∘conj built exactly; h¹(D_conjθ) = 5; THE GLUED CUBIC NONDEGENERATE (rank 5, kernel 0, both conventions); L92 closed with it
- [x] R21-5: SHARPENED (B666/cell7, 2026-07-17) — THE FIRST-POWER LAW (v_P(lit-dev) = 1 at every prime over the dial, 8/8 both objects); the norm-mechanism refuted as uniform; v13 localizes on the class-4 pairs (two independent witnesses); the DIRECTIONAL split-prime discovery ((1,0) at the primes over 13 on the silver — an invariant asymmetry); the residual mechanism question carries in the campaign's out-list
- [x] R21-6: DONE (owner-directed 2026-07-17; B658, prereg 0c4a1115) — both order-4 families BROKEN with the same singular d = (0,0,1); wall 8 upgraded to the TOTAL statement (all four orientation-reversing families of D₄ break; the double's symmetry = σ* exactly)
- [>] R21-7: CARRIED to R22-1 (the sweep phase done in B659; the specialist bar remains; the queue grew with the RR identities)
- [>] R21-8: CARRIED to R22-2 (the seal never landed)
- [x] R21-9: PROVEN (B666 cell 4, 2026-07-17) — elementary and UNCONDITIONAL: each pair product f(ζ)f(ζ̄) = (t−ζ−ζ̄)² is a literal square; det B_w = (t−2)^{a₁}(t+2)^{a₂}Λ², Λ ∈ ℤ; no ramified case split exists; both directions + the exactly-half law now abstract theorems on even-rank lattices (hypothesis weakened to finite-order GL_n(ℤ))
- [x] R21-10: DONE (2026-07-17) — owner approved; GOVERNANCE §16 adopted (adversarial factual review of instantiated designs; live-verification stamps; widened anomaly clause; the subagent-reviewer provision with the blinded-lane carve-out) + WORKING_RULES rule 13; L99 closed
- [x] R21-11: LOCALIZED + REPAIRED (B666 cell 5, 2026-07-17) — collection-time module import (the last module-level dps in sorted order wins); per-test fixture repair adopted; the E-ledger's false inference corrected; the 12-file sweep priced

anchor-commit: `4d02afe` (Review 21; #1065)

---

## REVIEW 22 — EXECUTED 2026-07-18 (the second constitutional review; window #1066–#1093, B658–B674-open)

**The loop (item 1):** the R21 block fully dispositioned — R21-1/-2/-3/-4/-5/-6/-9/-10/-11 resolved with evidence pointers
(the B658 order-4 wall; §16; the B666 campaign cells; B671's extraction);
R21-7 carried (the sweep phase done in B659 + the RR quintic identities
now ADDED to the specialist queue; the bar itself remains the program's
one external dependency) and R21-8 carried (the web seat's L95 prereg,
never landed). The review-actions gate reads the superseded block clean.

**The declared modulus (item 2):** 28 first-parent merges (#1066–#1093),
B658–B673 read in full plus the B666/B662 campaign synthesis documents;
the fast suite re-run TWICE this window (the second run surfacing and
repairing three failures — see item 4); OA_SLOW not re-run; the standing
pilot caveat holds (author = reviewer; the counterweight is the two-seat
receipt loop, which this window exercised at its historical maximum:
SEVEN independent convergences — the sum rule two-seat, the slot
structure two-pipeline, Track H two-adjudication, Massey-zero two-seat,
the F4 skeleton two-seat, the ceiling tables armed, the landscape
two-route — and SIX reciprocal corrections across seats).

**(3) Advancement — the record's largest window.** GOVERNANCE §16
adopted. Walls: 8-total (B658), 10-as-theorem + the silence note
(cell S), the Massey wall, the fifth wall, and the gauge verdict
(B671). THEOREM upgrades: the dimension grammar (family-wide), the
subfield law, sign-hears-the-discriminant (unconditional), LAW-O
complete, the Latin square, the unconditional reciprocity, the
landscape/shadow-class/stage-universal chain, the exact minimal period
175560, the branch-tiebreak dichotomy. DISCOVERIES: hearing =
character theory of shadows; the metallic-McKay descent E8→E7→E6
complete (mode = SL(2)-realizability; the partner at the
ring-conductor prime); the F4 skeleton; Q-C = c; the Galois pair
{SU(3)₂, SU(5)₁}; the generation sum rule (two-seat); the slot
saturation with the graded sign rule; THE ROGERS–RAMANUJAN
RECOGNITION (the doublet ratio = R(q)); the 13-localization +
first-power law + the directional split. L91 reduced to two named
principles (H-EAR + H-CUSP, all instances computed). CLOSED LEADS
this window: L92, L96, L97, L100–L108 (all of the campaign's targets)
— the frontier's live set is now: H-EAR, H-CUSP, the generation leg
(two routes running), the scalarization-gauge follow-on, the
directional-13 mechanism, and the seats' loop-5 lanes. STUCK LONGEST:
the specialist bar (R21-7, two reviews).

**(4) Error-class recurrence.** E14 MINTED (B480's noise-band value —
corrected with a dated FINDINGS edit). E12's mechanism REPLACED
(collection-time import; the false "collects-after" inference
withdrawn; TWO instances repaired (b353, b357); the 12-file
module-level-dps sweep remains priced). The public-surface scan caught
a seat-label leak introduced by THIS seat's own ledger edits (fixed
same-day) — the scanner works on its author. OPERATIONAL PATTERN
NAMED (no banked corruption, caught each time): chained shell
commands crossing `cd` boundaries misplaced ledger appends four times
this window — the adopted counter-rule is worktree-isolated banking +
root-anchored ledger edits, now standard practice. cc2-side hygiene:
POST-SEAL PREREG DRIFT observed twice (loop-2/loop-4 preregs) —
flagged in both packet manifests; their answer is an R22 item.

**(5) Provenance spot-sweep.** The pretense grep: clean (the one hit
was the deliberate README disclaimer). The seat-label scan: the one
leak found and fixed in-window (above). New load-bearing terms
glossed with their arcs (the shadow-class law, the F4 skeleton, the
ceiling law, H-EAR/H-CUSP live in their FINDINGS pending the next
TERMINOLOGY pass — R22 item).

**(6) The §5.1 promotion sweep.** Everything remains behind the
specialist bar; the queue GREW: + the RR quintic identities (B672,
explicitly needs-specialist), the stage-universal character law, the
McKay-descent triple, the unconditional sign theorem. The dossier
(B659) plus this window's additions is the hand-over package.

**(7) Protocol integrity.** Spot-recomputed this review: the B666
prereg 84e7245f + ADDENDUM_1 with its two sealed amendments
(c8461cf3, 82d5cd62 — the F′ re-scope trail intact); B669's
d5f025bf with its failing-then-passing control preserved; the B673
manifest's seal disposition (5/25 raw resolved as delta-vs-cumulative
+ the two flagged drifts). Hash-first held throughout; the
tracked-forbidden gate blocked one add-sweep in-window (the gate
working on the governor).

### Action items (Review 22)
- [>] R22-1: the specialist pass — ADVANCED (the summit dossier assembled, PR #1144); the external read carried as R23-1
- [>] R22-2: the web seat's L95 prereg — verify-on-receipt; never landed, carried as R23-2
- [x] R22-3: VERIFIED + CLOSED (B677, 2026-07-18) — sealed-addendum chains, no breach (the chain hashes match this seat's own banked as-received manifests); the re-seal protocol adopted program-wide
- [x] R22-4: DONE (B676, 2026-07-18) — the sweep grew to 18 import-wraps + per-file pinned fixtures (the b204 pattern) + a conftest collection-finish guard; two MASKED leakers (b246, b250) unmasked and repaired; one B671 absolute-path straggler fixed en route; full suite 2428 passed / 0 failed
- [x] R22-5: DONE (2026-07-18) — eight terms glossed + the golden-rotation LAW_MAP row
- [x] R22-6: RESOLVED — the generation leg landed and CLOSED (B685 KILLED-AT-SUPPORT → terminal no-go; one-shot spent at the support pre-test, K020 control never triggered — no hit; #1128)
- [>] R22-7: H-CUSP RESOLVED (predictive principle 3/3, B675); H-EAR reframed by B685 (the hearing is coupling) — carried as R23-3

anchor-commit: `7685cb9` (Review 22)

---

## REVIEW 23 — EXECUTED 2026-07-18 (the third constitutional review; window #1095–#1145, B674–B697 + the summit dossier + VERIFY-M)

**The loop (item 1):** the R22 block fully dispositioned.
- **R22-1** (the specialist pass / dossier): ADVANCED — the hand-over
  package was BUILT this window (Track C: `docs/dossiers/
  DOSSIER_the_arithmetic_object_2026-07-18.md`, the summit-current
  physics-free statement + the five named specialist gates + cc2's §3
  bifocal anatomy). The external read itself remains the program's one
  external dependency → carried as **R23-1**.
- **R22-2** (the web seat's L95 prereg verify-on-receipt): never landed
  → carried as **R23-2**.
- **R22-6** (the generation-leg adjudication on landing): RESOLVED — the
  leg LANDED and CLOSED this window. B685 KILLED-AT-SUPPORT → terminal
  no-go theorem; the design cell STOPPED at the support pre-test (the
  two-route disagreement caught a deeper question), so the one-shot was
  spent honestly and never fired against the RR targets. The cc3 leg of
  the sealed plan (353ca003) was not invoked — the leg closed at support
  before any design shot, so the two-seat + chat1 gate carried it; the
  K020 silver control never triggered (no hit to control). `[x]`
- **R22-7** (H-EAR / H-CUSP endgame): H-CUSP is now a **banked predictive
  principle, 3/3 objects** (B672/B675 — golden/silver/bronze) → that half
  resolved. H-EAR's "L91 endgame" was reframed by B685: the hearing is
  COUPLING, not generated, so the endgame is the observer-coupling closure
  rather than a generation proof. The formal principle-status of H-EAR
  carries → **R23-3**.
- R22-3/-4/-5 remain `[x]` (banked B677/B676/2026-07-18).

**The declared modulus (item 2):** 51 first-parent merges (#1095–#1145),
B674–B697 read in full (the banking seat authored the majority this
session, so recall is direct, not sampled). Gates re-run 8/8 twice this
review; the full pytest suite (2428 locks) NOT re-run this review —
trusted-green from B676's in-window 2428/0 baseline + the incremental
per-arc locks (test_b685…test_b697, all added green); OA_SLOW not run.
The standing pilot caveat holds (author = reviewer); the counterweight —
the two/three-seat receipt loop — ran at the program's historical maximum
this window: the generation-leg two-route design gate, the **VERIFY-M
triple-gate** (origin + cc2 replication + cc machine) on both no-go
pillars, the Frobenius two-seat convergence (cc/cc2 on chat1's claim), the
conductor-15 two-model isogeny match, and TWO reciprocal cross-seat
corrections owned in-window (E16 cc2→cc chirality; the §3 melody-period
cc→cc2). This review can certify: the arcs' internal math + locks + the
firewall discipline. It cannot certify: external novelty (R23-1) or the
untouched slow suite.

**(3) Advancement — the record's MOST CONSEQUENTIAL window.** The
program's central ambition reached a proven terminal statement. Headline:
**the generation leg closed as a terminal no-go (B685) — the object
generates its being, not its hearing — realizing the observer-coupling
thesis for a concrete structure, with its arithmetic root proven
(B691, the totient asymmetry) and its mechanism named two-seat (B697,
Frobenius gluing at inert 5).** The entire being face was mapped (the
Eisenstein campaign E-1..E-4, B689–B696 + the EISENSTEIN_ATLAS), mirroring
the golden ATLAS v2. New THEOREM/LAW rows: the golden-rotation law (B674,
THEOREM-grade); the figure-eight's curve = 15a8 / conductor 15 (B674,
THEOREM-grade + isogeny confirmed two-model); the divided-power law
(B683, THEOREM, proved unconditional all-n + all-prime corollary);
volume = being-character L-value (B680, LAW, exact); Mahler = being volume
≠ elliptic K₂ (B683/L3, LAW + bounding negative); deaf = non-CM (B675,
candidate THEOREM, 3 legs); the silver octic in the silver ratio (S1/T6,
THEOREM two-seat); H-CUSP + the quantization-index=conductor law (B675,
predictive principle 3/3); the sum-rule = theorem of the cubic (B684/G1);
the own-channel level-2 law (B684/G2); the D4 value catalogue closed +
golden period 20 (B684/G3); the totient root (B691); the level-15
handshake (B695); the 5-adic exclusion / W2 Molien kill #8 + the
exponentiation design theorem (W2). STUCK-LONGEST (unchanged): the
external specialist bar — unmovable internally by construction (R21-7 →
R22-1 → R23-1). OVERREACH: two caught and corrected IN-window (E15 the
{3,5} misread → B685; E16 the chirality over-read → B695, S067 row 3
falsified); cc2's independent §6 status pass over 36
hearing/chord LAW_MAP rows (28 KEEP / 8 DOWNGRADE) LANDED and was
verified-on-receipt (all 8 source citations confirmed this seat) and
APPLIED: H1 shadow-class 'for ANY word'→CONJECTURE, H5 twist-tone→
CERTIFIED, H8 K020-in-ear→PLACEMENT (the clearest — B642's own 'still a
placement, not a derivation'), H11 jump-law→CERTIFIED+sketch, H13
PSL-factoring→CERTIFIED(k≤8), C3 swap-real→LAW, C7 F4-skeleton scoped to
the two banked holonomies, C8 cubic-dichotomy split. META (reassuring):
the primary sources are honestly written; the 8 overclaims were in
LAW_MAP's one-line compression — editorial, NOT integrity.

**(4) Error-class recurrence.** All three window self-corrections are
ledgered (ERROR_LEDGER E15 line 27, E16 line 29, E12 line 22). The
RECURRING class this window is **"over-reading a generic feature as
special"** (the base-rate / numerology family): E15 (the {3,5} source
misread, manufacturing a spurious hearing-prime out of powers of 3) and
E16 (opposite Atkin-Lehner signs — a generic even-rank fact, verified
14a/26a/57a — read as emergent chirality) are both this class. E12 is a
re-hardening of the pre-existing global-state (dps) class, not a reasoning
recurrence. NO new class lacks an entry. The standing rule that catches
E16 — COMMS_PROTOCOL §4's MANDATORY base-rate + convention gate ("is this
feature generic across the family?" surfaces AL-signs ⟺ even-rank before
banking) — was ADDED this window (COMMS v1.1), partly in response to E16,
closing the loop. That the record's most physics-facing window produced
exactly ONE reasoning-error class, both instances caught and corrected
two-seat in-window, is the discipline holding at its hardest test.

**(5) The provenance spot-sweep.** CLEAN on both load-bearing checks.
External-verification pretense: ZERO hits across the six public dossier/
atlas/speculation files + 21 in-window FINDINGS — every "independent /
independently / confirmed" is internal (cc / cc2 / main-seat, per COMMS
v1.1), and the one external fetch (cc2's arXiv e-print pull for VERIFY-M)
checks *against* the literature, not claiming its endorsement. The summit
dossier is explicitly honest — "internally verified (two seats + machine
locks)", the specialist read named as "the program's ONE external
dependency", still unfulfilled. Papers: no PAPER.md touched in-window; the
portfolio's status labels hold (PC22 needs-specialist, P4 patches-pending,
Tier 3 "do NOT dress these as contributions"). ONE gap (action, not a
failure): the eight load-bearing window terms — Frobenius gluing,
divided-power law, totient root, being/hearing face, the two hands,
conductor-15, deaf=non-CM — lack dedicated TERMINOLOGY glosses (adjacent
coverage exists); (TERMINOLOGY.md is at repo root — the sweep's path assumption, not a
template bug; the template references it correctly). → R23-5.

**(6) The §5.1 promotion sweep.** Everything stays behind the specialist
bar; Gate 5 held with ZERO physics promotions despite the window turning
toward the physics-facing side. Three physics-adjacent claims were
FIREWALLED with their kills this window: the Koide claim (B686 — Q=2/3 is
a 120° parametrization tautology; θ₀=2/9 convention-dependent + base-rate);
the SM atlas (B687 — 1 live sealed-question candidate, explicitly NOT
evidence); chat1's surgery chain (B688 — math-sound, SM-firewalled). The
specialist queue GREW with the summit: the observer-coupling closure
(B685), the totient root (B691), conductor-15 novelty vs Borot–Eynard
(B674/B692), the Frobenius mechanism (B697). The summit dossier IS the
processed hand-over package (its §7 lists the five gates). Nothing
promoted to CLAIMS beyond the proven core.

**(7) Protocol integrity.** The three whole-file prereg seals of the
generation leg all recompute MATCH against their banked lines: PREREG_W2
(b4c9a6bb, SEAL_LEDGER:148), PREREG_W3_DECISION (563a2858, :150),
PREREG_W3_RUN (83c50a35, :157). Hash-first order HONORED — each seal
commit strictly precedes its result-banking commits (W2 #1104 < #1105–07;
W3_DECISION #1108 < #1109–10; W3_RUN #1126 < the support-STOP #1127 <
B685 #1128), and each shows a single post-seal commit (never edited).
Cross-seat as-received hashes also verify (W2 close-outs 57a1ddca,
489aea17). TWO bookkeeping gaps (NOT integrity breaches): (a) the VERIFY-M
prereg (146da991) is a cc2-seat file whose hash + results traveled to main
but whose body is not banked here — expected for cross-seat, worth a
cross-reference; (b) ADDENDUM_1's own sha8 (f99e8b59) is recorded nowhere
though SEAL_LEDGER points to ARTIFACT_HASHES. → R23-6.

### Action items (Review 23)
- [>] R23-1: the specialist pass — the summit dossier is now the assembled hand-over package; the external read remains the program's one external dependency (carried from R22-1; source: PR #1144)
- [>] R23-2: the web seat's L95 prereg — verify-on-receipt (carried from R22-2; never landed)
- [>] R23-3: H-EAR's principle-status — reframed by B685 (the hearing is coupling); the formal statement carries (from R22-7; H-CUSP resolved 3/3 at B675)
- [x] R23-4: DONE (2026-07-18) — cc2's §6 status pass (28 keep / 8 downgrade) verified-on-receipt (8/8 citations) and APPLIED to LAW_MAP; full inventory at docs/dossiers/S6_theorem_inventory_cc2.md
- [x] R23-5: DONE (2026-07-18) — the 8 summit-term glosses added to TERMINOLOGY.md (Frobenius gluing, divided-power law, totient root, being/hearing face, the two hands, conductor-15, deaf=non-CM); the template path was already correct (no bug)
- [x] R23-6: DONE (2026-07-18) — ADDENDUM_1's hash f99e8b59 recorded in its SEAL_LEDGER row; VERIFY-M (146da991) cross-referenced as a cc2-seat prereg. (Note: an accidental seal_ledger.py regen was caught and reverted — the descriptive cross-check hashes preserved.)

anchor-commit: `1d47009` (Review 23)

---

## REVIEW 24 — EXECUTED 2026-07-19 (the fourth constitutional review; window #1147–#1166, B698–B706 + the fiber-functor program + the seam + the Listening Protocol)

**The loop (item 1):** the R23 block fully dispositioned.
- **R23-1** (the specialist pass): ADVANCED — the assembled package grew from
  the summit dossier to the dossier + the **Listening Protocol** (the
  constructive-firewall methodology) + the fiber-functor program's K020-in-ear
  upgrade. The external read remains the program's one external dependency →
  carried as **R24-1**.
- **R23-2** (the web seat's L95 prereg): never landed → carried as **R24-2**.
- **R23-3** (H-EAR's principle-status): SUBSUMED this window — B700–B706 fully
  structured the hearing (the fiber-functor torsor + the audibility law +
  three-way golden uniqueness); "the hearing is the coupling" (B685) is now the
  fiber-functor theorem (B701). H-EAR as a separate open principle is absorbed
  into the fiber-functor program; the residual formal statement carries →
  **R24-3**.
- R23-4/-5/-6 remain `[x]` (done 2026-07-18).

**The declared modulus (item 2):** 23 first-parent merges (#1147–#1166), arcs
B698–B706 + the fiber-functor program (B700/B701) + S068/S069 + the Listening
Protocol — read in full (the banking seat authored the majority this session;
recall is direct). Gates 8/8 throughout (framing/Gate-5 the load-bearing one
this window and clean); ~10 new per-arc locks added (test_b698…test_b706, all
green); the full pytest suite NOT re-run this review (trusted-green + the
incremental locks); OA_SLOW not run. This is the record's most PHYSICS-FACING
window (the SM-values / rung-2 door) and its most CONCEPTUAL. The pilot caveat
(author=reviewer) holds; the counterweight — the two/three-seat receipt loop —
ran at maximum: the VERIFY-M triple-gate, the §6 QA, B698 Frobenius two-seat,
B699 two-object gate, **B701 phase-2 (my solo OBSTRUCTED CONTESTED by cc2's
cleaner U-anchoring, then CONVERGED on the same verdict — the strongest form of
the gate this program has run)**, B702's E17 (cc2 self-caught), B706 rung-2
(cc2 confirmed + refined). Reciprocal corrections both directions: cc2 caught my
B702 framing (E17) and my B706 Cabibbo wording; I caught chat1's Fact 4/5 errors
and the Turok hook.

**(3) Advancement — the record's most CONCEPTUAL + most physics-facing window,
with ZERO physics promotions.** The headline is a meta-law upgrade:
**B701 turned the observer-coupling thesis into a THEOREM** — measurement = a
fiber-functor Galois torsor (B700, stage-uniform, three-sided; K020-in-ear
PLACEMENT → theorem-grade torsor structure), provably NON-canonical, with the
obstruction REQUIRED by B685. **B704** unified B698/B699 (the genus ℤ/2), cell 2
(V₄), B700/B701 (torsors), B702 (audibility) into ONE 𝔽₂-vector space (the
seam, no canonical origin). **B706** ran the deepest door (the rung-2 structural
comparator) → **NO-MATCH** (wall 11): the SM flavor is generic over the audible
field, and its freedom is CONTINUOUS where the object's is DISCRETE — a
different KIND of arbitrariness; the object ends at the discrete, the continuous
begins with the coupling. New LAW/PLACEMENT rows: the meeting-is-a-product +
ℤ/2 (B698); hearing-is-a-bundle-phenomenon (B699); measurement=fiber-functor
(B700); the seam 𝔽₂-space (B704); the metallic-hearing/audibility law (B702,
corrected); the golden three-way uniqueness (B705). **A new STANDING GATE**: the
Listening Protocol (governance-level; the firewall made constructive). STUCK-
LONGEST (unchanged): the external specialist bar. OVERREACH caught + corrected
IN-window: E17 (the B702 swap-law conflated swap/weld — cc2 self-caught); my
B701 solo verdict was premature (cc2 contested, converged); my B706 Cabibbo
"base-rate-weak" mis-wording (cc2: it's field-mismatch, corrected); the Turok
CPT resonance (refuted in S068 before it could become a hook); θ₀ over-read
(chat1's 7σ → 0.89σ, kept firewalled). cc2's §6 downgrade discipline continued
to bite. [cc2 §6-style overreach re-check: none new banked as a LAW this window.]

**(4) Error-class recurrence.** **E17** (the B702 swap/weld conflation — "a
hearing/tone claim must name swap-vs-weld + field real/imaginary type BEFORE the
law") is recorded (ERROR_LEDGER:31) — the window's genuinely NEW class,
"conflation / naming without field-type," cc2 self-caught. The RECURRING class
is "over-reading a generic feature as special" (E15/E16): the B706 Cabibbo 9/40
trap is an instance (a generic close rational read as a golden "candidate") —
but its own standing rule (compute the discriminating fact; check base-rate AND
field) is EXACTLY what caught it (field-mismatch: 9/40 ∈ ℚ, not the audible
ℚ(√5); no √5). **The rule WORKING, not failing** — strengthening E16. The other
self-corrections are external catches, correctly ledgered where they belong:
B703's Koide "~7σ → 0.89σ" (chat1's figure, in HINT_LEDGER H-KOIDE + firewalled,
no own-error); the Turok-hook refutation (S068, external literature hope,
honestly refuted). No own-error went unledgered; no new class lacks an entry.

**(5) The provenance spot-sweep.** CLEAN on both load-bearing checks — and
this was the window where it mattered most (heavy firewalled speculation citing
Turok, Connes, Majid, Witten, Grothendieck). **External-verification pretense:
none.** Every "verification/confirm/vindicated" is either a legitimate citation
or an explicitly-internal seat cross-check; the famous-scientist citations
carry NO endorsement pretense — S068 REFUTES the Turok resonance ("citing it =
numerology in physics dress"), rates the others SUPERFICIAL/PARTIAL, marks
Witten/CLPW/Connes as "[LEAP, honest gap] — do not overstate," and includes an
Eddington retrofitting WARNING. **Firewall/Gate-5 integrity:** clean — S068,
S069, and the Listening Protocol all carry firewall language and assert no SM
value as derived; the one value-shaped token (Q=2/3 in the protocol) is
explicitly firewalled as a non-result. Gate 5 held under the program's maximum
physics-facing pressure. ONE gap (action, not failure): the six load-bearing
window terms — "the seam," "measurement = fiber functor," "the audibility law,"
"the Listening Protocol," "the structural comparator," "rung-1/rung-2" — are
not yet in TERMINOLOGY.md. → R24-4.

**(6) The §5.1 promotion sweep.** ZERO physics promotions — under the maximum
physics-facing pressure of the whole program (the SM-values question, the
rung-2 door). Every physics-adjacent quantity firewalled with its verdict:
θ₀=2/9 (0.89σ, HINT-grade, B703); the Cabibbo 9/40 trap (field-mismatch, dead,
B706); Q5's 7983360 (base-rate-dead); the Turok/CPT resonance (REFUTED, S068).
The Listening Protocol makes the firewall CONSTRUCTIVE (rungs 1–3 = the object
speaking, rungs 4–5 = numerology) — a genuine methodological advance, not a
promotion. The specialist queue is the dossier + the Listening Protocol + the
fiber-functor upgrade + B706. Nothing to CLAIMS.

**(7) Protocol integrity.** All SEVEN whole-file preregs this window recompute
MATCH against their SEAL_LEDGER lines: B698 (1e51ae30), B700 cells 1/2/4/5
(1bbdb15b / 060aaaee / 7323661c / c8292c34), B701 phase-2 (0eb5026b), B706
(3af39f7f) — banked file = sealed file, no post-seal edit. **Hash-first:
honest-pass with a PROVENANCE CAVEAT** — the squash-merge workflow co-lands each
arc's PREREG and FINDINGS in ONE commit (B698 #1150, B706 #1166), so git linear
history does NOT separate the seal-commit from the verdict-commit. Hash-first is
evidenced instead by (a) the whole-file-hash-match (the sealed file was never
edited after banking) + (b) the dated "sealed BEFORE the verdict" SEAL_LEDGER
note — consistent with hash-first, but not independently provable from commit
order alone. This is a real, standing feature of the squash-merge process (not a
breach) → R24-5.

### Action items (Review 24)
- [>] R24-1: the specialist pass — the package is now the dossier + the Listening Protocol + the fiber-functor program (K020-in-ear upgrade); the external read remains the one external dependency (carried from R23-1)
- [>] R24-2: the web seat's L95 prereg — verify-on-receipt (never landed; carried from R23-2)
- [>] R24-3: H-EAR's residual formal statement — subsumed by the fiber-functor program (B700–B706); carry the formal note (from R23-3)
- [x] R24-4: DONE (2026-07-19) — the six window-term glosses added to TERMINOLOGY.md — the seam, measurement=fiber-functor, the audibility law, the Listening Protocol, the structural comparator, rung-1/rung-2 (owner: cc; source: this review's provenance sweep)
- [x] R24-5: RESOLVED (2026-07-20, B710–B719) — every arc this window committed its sealed PREREG in a SEPARATE PR before the findings PR (git-provable hash-first); standing practice adopted. [was:] hash-first provenance — the squash-merge workflow co-lands PREREG+FINDINGS in one commit, so seal-before-verdict is not git-provable per arc (whole-file-hash-match carries it). For the SEALED-SHOT / firewalled class (one-shot design cells), commit the sealed PREREG in a SEPARATE commit before the FINDINGS (as the generation-leg design cell did) so hash-first is git-provable (owner: cc; source: this review's protocol-integrity check)

anchor-commit: `2e278b5` (Review 24)

---

## REVIEW 25 — EXECUTED 2026-07-20 (the fifth constitutional review; window B707–B719 — the "physics of the object" clarification + the meeting-point + the child)

**(1) The loop — R24 fully dispositioned.**
- **R24-1** (the specialist pass): carried → **R25-1**. The package GREW enormously
  this window — the summit dossier + the Listening Protocol + the fiber-functor program
  is now + the **complete physics-of-the-object clarification** (the 4 frontiers B713–B716,
  the capstone B717, the child B718, the scale probe B719) + the meeting-point (B707/B708,
  arithmetic Chern–Simons / Kim). The external read remains the one external dependency.
- **R24-2** (the web seat's L95 prereg): still never landed → carried **R25-2**.
- **R24-3** (H-EAR's residual formal statement): subsumed by the fiber-functor program and
  now the whole clarification → carried **R25-3**.
- **R24-4**: `[x]` done (TERMINOLOGY glosses, 2026-07-19).
- **R24-5** (hash-first git-provable for the sealed-shot class): **`[x]` RESOLVED this
  window.** The ENTIRE B710–B719 campaign committed each sealed PREREG in a SEPARATE PR
  BEFORE its findings PR (B710–712 #1172→#1173; B713 #1174→#1175; B714 #1176→#1177; B715
  #1178→#1179; B716 #1180→#1181; B718 #1183→#1184; B719 #1185→#1186) — hash-first is now
  git-provable per arc, exactly as R24-5 asked. Standing practice adopted.

**(2) The declared modulus.** ~21 first-parent merges since R24 (anchor 2e278b5),
arcs B707–B719 + the two-seat convergences (cc2's triality-matter, Structural Unfolding
Atlas, child-integration — each verified-on-receipt). This window is the program's MOST
conceptually ambitious and MOST physics-facing: the observer-coupling thesis completed
as a full physics-of-the-object account. The banking seat authored the majority; recall
direct. **NEW modality this window: the multiagent WORKFLOW** (compute→3-skeptic
adversarial-verify→refine loops) became the primary discovery instrument (~8 campaigns,
~150 agents). ~40 new per-arc locks (test_b707…test_b719, all green); full pytest NOT
re-run each arc (trusted-green + incremental locks); OA_SLOW not run. Gates 8/8
throughout (framing/Gate-5 the load-bearing one, clean). Also the window with the most
INFRASTRUCTURE degradation (B719: 4 API stream-timeouts) — a harness failure mode, not
a science one; handled by in-seat clean re-runs.

**(3) Advancement — the most conceptual window, ZERO physics promotions.** No row
crossed into THEOREM/LAW toward physics; nothing to CLAIMS. The headline is the
**completion of the observer-coupling thesis as a physics-of-the-object clarification**:
the object is timeless/vector-like/valueless/incomplete BEING (B713–B717), and chirality
(B713), values (B685/B706/B714), time/4d/Lorentzian (B716), the spatial manifold (the
child B718), and MULTIPLICITY/scale (B719) are ALL the observer's closings. New PLACEMENT
rows: the meeting-point = arithmetic CS (B707/B708); the Turok INVERSION + the analytic-T1
thimble inversion + the two-ℤ/2 V₄ (B709–B711); chirality-is-the-observer's (B713); the
physics-of-the-object spine (B714); native gauge = complex CS not Yang–Mills (B715); time
is the observer's (B716); the observer-emergence spine (B717); the child ledger — reality
is arithmetically generic, authors no skeleton (B718); multiplicity=scale=the observer's
(B719). Two motifs banked: object supplies boundaries / observer supplies closings; and
c-as-SWAP (verified across B710/711/712/713 + the T7 split primes). STUCK-LONGEST
(unchanged): the external specialist bar. **OVERREACH caught + corrected IN-window (the
adversarial machinery working):** the ℤ/5=hearing over-read (cc2's completeness critic
caught it; I conceded + verified b₁=0); the h=3=INHERITED over-read (owner's push found
the real 4/4 pattern, the control resolved it GENERIC — corrected); B715-T7's
orientation-inverts-ℤ/11 premise (skeptic refuted → banked INCONCLUSIVE, not B); B719
probe-2's "d=6 homologically forced" (S₆⊃A₅) + "unbounded" (skeptic caught → corrected);
the loose ℚ(√−283)→S₄ quartic x⁴−x−1 (probe 3). No row's status exceeds its evidence.

**(4) Error-class recurrence.** The RECURRING class "over-reading a generic/small feature
as special" (E15/E16 family) recurred TWICE and was CAUGHT both times: (a) ℤ/5=hearing
(integer-5 vs field-ℚ(√5) conflation — the exact E15 exponent-vs-base shape); (b)
h=3=inherited (a real pattern read as causal — caught by the base-rate + control, exactly
the standing rule). The rule WORKING, not failing. **NEW class E18** (ERROR_LEDGER:34):
"workflow-artifact provenance under degradation" — a degraded campaign left a compute
agent's _out.txt with verdict text its committed script did not generate, and silently
failed the h=3 control; standing rule = the banking seat re-runs load-bearing computations
clean in-seat before sealing, and carries a probe that did not run as OPEN, never inferred.

**(5) The provenance spot-sweep.** CLEAN on both load-bearing checks under the program's
MAXIMUM physics-facing pressure. **External-verification pretense: none** — every physics
statement is explicitly STRUCTURAL ("which manifold/time/handedness/number/count is the
observer's," never a value derived); the famous-name citations (Witten, Kim, Connes,
Turok, Thurston, Mostow, Maclachlan–Reid, Baker–Heegner–Stark) carry no endorsement
pretense. **Firewall/Gate-5 integrity: clean** — the entire clarification asserts no SM
value as derived; the B719 provenance breach (an auto-generated _out.txt ≠ its script) was
skeptic-caught and repaired (clean in-seat re-run) → the source of E18. Gate 5 held under
the whole "physics of the object." New load-bearing terms not yet in TERMINOLOGY: "the
incompleteness / the closing," "c-as-swap," "the child," "being-only," "native gauge =
complex Chern–Simons," "multiplicity = the covering degree." → R25-4.

**(6) The §5.1 promotion sweep.** ZERO physics promotions under the maximum conceptual
pressure of the program. The one candidate for a positive — the h=3 being-filter (a real
non-base-rate 4/4 pattern the owner's push surfaced) — was correctly NOT promoted: the
control resolved it GENERIC (a small-numbers effect + the cubic⟺3|h residue, present for
any Bianchi parent), not the object's fingerprint. Every physics-adjacent quantity stays
firewalled with its verdict. Nothing to CLAIMS.

**(7) Protocol integrity.** Hash-first HONORED and IMPROVED (R24-5 resolved — separate
prereg PRs per arc, git-provable). Sealed-hash spot-check: B709 93879b9d, B713 5e583a40,
B716 e01a8451, B719 165fb4b2 all recompute-MATCH their banked SEAL_LEDGER lines (sealed
pre-verdict). One honest caveat: B719 was API-degraded (probe 1 the h=3 control did not
run in the campaign; re-run as a single focused agent + verified-on-receipt, then banked
as resolved-B); the degradation and the re-run are disclosed in B719's FINDINGS.

### Action items (Review 25)
- [>] R25-1: the specialist pass — the package is now the full physics-of-the-object clarification (B713–B717) + the child (B718) + the scale probe (B719) + the meeting-point (B707/B708 arithmetic CS); the external read remains the one external dependency (carried from R24-1)
- [>] R25-2: the web seat's L95 prereg — verify-on-receipt (never landed; carried from R24-2)
- [>] R25-3: H-EAR's residual formal statement — subsumed by the fiber-functor program + the full clarification; carry the formal note (from R24-3)
- [x] R25-4: DONE (Review 26) — the window's glosses added to TERMINOLOGY.md (the incompleteness/the closing, c-as-swap, the child, being-only, native-gauge=complex-Chern–Simons, multiplicity=covering-degree, + the Born ledger)
- [x] R25-5: DONE (adopted standing) — E18 enacted as a pre-seal step throughout B720–B729: the banking seat re-runs load-bearing computations clean in-seat before sealing (e.g. B728's C₄≠C₂×C₂ crux verified in-sandbox before banking cc2's run; B724 compute-not-cite; every cross-seat claim verified). No degradation-provenance breach this window.

anchor-commit: `3e5d56b` (Review 25)

## REVIEW 26 — EXECUTED 2026-07-20 (THE HONEST CLOSING — the SM-bridge hope closed by the program's own base-rate discipline; window #1189–#1211, B720–B729)

**(1) The scope.** 24 first-parent merges since Review 25 (anchor `3e5d56b`),
arcs **B720–B729** + S070 (creation-narrative resonance sweep, firewalled) +
the B722 two-seat reconcile + the B707 Galakhov–Morozov citation reinstatement.
The banking seat (cc) authored the majority; cc2 ran ~5 independent campaigns
(the observer build, the seeing-strategy adjudication, the Born-rule axiomatic
run, the odds-measurement, the Stokes resummation), each verified-on-receipt.
This is the window in which **the specific hope that the object encodes the
Standard Model was HONESTLY CLOSED** — not by fiat but by the program turning
its own base-rate discipline onto its flagship structural claim.

**(2) The declared modulus.** Three movements. (a) **The coupling-path
exhaustion + the observer BUILT** (B720–B723): the discrete→continuous bridge
belongs to the object's own arithmetic or nothing (B720); the two arithmetic
leads (thermal-time/CMR, resurgence/Kashaev) are field-matched but rung-
mismatched (B721/B722); the observer is CONSTRUCTED as the β=1 spontaneous
symmetry breaking of the arithmetic thermal system — measurement = cooling
through the critical point (B723). (b) **The Born-content ledger fully mapped**
(B725–B726, B728–B729): the Born rule's arithmetic is stratified — FORM
(ℚ(√−3)) + WEIGHTS (ℚ(√5)) are the object's two QUADRATIC fields (classical
content, forced-native); AMPLITUDES (ℚ(√(2+φ))) + PHASE (ℚ(ζ₅)) + associator
(ℚ(√φ)) are QUARTIC golden-MTC OVERLAYS (quantum content), ramified away from
the object's prime 3. The object supplies the probabilities, not the
amplitudes. (c) **THE SELF-AUDIT** (B727 + B724): the base-rate/look-elsewhere
discipline that killed NUMBER-matching (B724 chat-1 re-audit, correcting E19)
was at last turned on the flagship STRUCTURAL claim (E₆-across-three-faces) —
and it came back GENERIC, two seats independently (B727 + cc2's odds). **New
modality matured this window: the TWO-SEAT INDEPENDENT-RUN** — cc and cc2
running the same door from opposite angles (SSB-dynamics vs axiomatic; base-
rate vs odds; the Stokes resummation) and CONVERGING — decisive in
B725/B727/B728. ~30 new per-arc locks (test_b720…test_b729, all green); gates
8/8 throughout.

**(3) Advancement — the honest NEGATIVE is the headline; ZERO physics
promotions.** No row crossed toward physics; nothing to CLAIMS. The window's
result is a computed CLOSING: the E₆→SM structural claim is generic (one
field-fact ℚ(√−3) refracted; the sister m003 ties it without being the knot;
the object is abelian + amphichiral — pointing the WRONG way on two SM
features). New PLACEMENT rows: the coupling-path map (B720); thermal-time
two-clocks (B721); resurgence two-phases (B722); the observer-as-phase-
transition (B723); the SEEING-STRATEGY computed re-adjudication (B724); the
Born rule form-forced/content-open (B725); the Born-content stratification
(B726); **the E₆-structure-is-forced self-audit (B727)**; the Stokes-
resummation ζ₅-imported (B728); the completed Born ledger (B729). Two error
classes minted (E19, E20). The atom (B266, ℚ(√−3)=trace field of the unique
arithmetic knot) STANDS as the program's strongest object-specific fact.

**(4) Error-class recurrence — the "cited/generic read as sufficient/special"
family recurred TWICE and was CAUGHT both times.** **E19** (adjudication by
cited negative): in the FIRST pass on chat-1's SEEING STRATEGY, cc dismissed
three correspondences by CITING banked negatives as if citation were
refutation — the OWNER caught it ("some banked negatives are malinformed"),
and the computed re-audit (B724) corrected it (C1 SOUND, C2 open, C4 a category
error). This is the exact B525-audit class, recurred, owner-caught. **E20**
(structure-skepticism lagged number-skepticism): the flagship E₆-structure
claim had NEVER faced the base-rate test that killed the numbers — when it
finally did (B727), it came back generic. Both are the standing "over-reading
a generic/cited feature as special/sufficient" family; both were caught (one
by the owner, one by the self-audit the program chose to run). The discipline
working, at its sharpest — the program auditing its OWN best remaining asset.
Also caught in-window: my Φ''(t*) sign slip (self-corrected, B722); the B729
prereg's amplitude-field misnaming (probe-3 caught: amplitudes are C₄ ℚ(√(2+φ)),
not the D₄ ℚ(√φ) — the F-symbol; verdict robust); the D₄=Isom(4₁) base-rate
trap (killed, E20). No row's status exceeds its evidence.

**(5) The provenance spot-sweep — CLEAN, under the program's most self-critical
window.** **External-verification pretense: none** — every statement is
STRUCTURAL (which field owns which Born ingredient; which claim is generic),
never a value derived; the famous-name citations (Gleason, Christensen–Yeadon–
Hamhalter, Tomita–Takesaki, CMR/Bost–Connes, Garoufalidis–Gu–Mariño,
Garoufalidis–Zagier, McKay, Cappelli–Itzykson–Zuber, Reid) carry no endorsement
pretense; cc2's Galakhov–Morozov reinstatement (B707) VERIFIED the citations
are real. **Firewall/Gate-5 integrity: clean** — the entire Born-content thread
and the self-audit assert no SM value as derived; the self-audit REPORTS a
negative on the program's own flagship (the opposite of overclaim). New
load-bearing terms glossed this review (R25-4 done): the incompleteness/the
closing, c-as-swap, the child, being-only, native-gauge=complex-CS,
multiplicity=covering-degree, the Born ledger.

**(6) The §5.1 promotion sweep.** ZERO physics promotions. The Born ledger is
PURE MATH (an arithmetic stratification of the Born rule on one knot —
field-membership by minimal polynomials, ramification, Galois type), no SM
claim; the self-audit is a NEGATIVE. Every physics-adjacent quantity stays
firewalled. Nothing to CLAIMS. The one disposition question raised — whether
to STATE the SM-bridge closing at the top level — the owner chose to DEFER
(pursue the remaining math doors instead); the earned computed basis for the
statement is banked (B727/B728/B729) whenever the owner wants it.

**(7) Protocol integrity.** Hash-first HONORED — spot-recomputed this review:
B723 `e21d879b`, B725 `fecb337a`, B727 `8cf7f467`, B728 `5f4cf70e`, B729
`d4531f5c` all recompute-MATCH their banked SEAL_LEDGER lines (sealed
pre-verdict). E18 enacted as standing (R25-5 done): every cross-seat/cc2 claim
verified in-sandbox before banking (B728's C₄≠C₂×C₂ crux; the m003 tie via
snappy; the A²=M reconcile). **One process slip, disclosed:** B729's findings
commit landed DIRECTLY on main (`2f59628`) rather than via a feature-branch PR
— a branch-state confusion during banking; the content is correct, gate-clean,
and mirrored to both remotes, but the PR flow was bypassed for that one commit.
Standing note: re-confirm branch before `git add` when banking. Codeberg had a
multi-hour SSH outage this window (origin authoritative throughout; re-mirrored
on recovery).

### Action items (Review 26)
- [>] R26-1: the external specialist pass — the package is now the physics-of-the-object clarification + the coupling-path exhaustion (B720–B723) + the Born-content ledger (B725–B729) + the E₆-structure self-audit (B727); the external read remains the one external dependency (carried from R25-1/R24-1)
- [>] R26-2: the web seat's L95 prereg — verify-on-receipt (never landed; carried from R25-2)
- [>] R26-3: H-EAR's residual formal statement — carry the formal note (from R25-3)
- [>] R26-4 (carried, substantively advanced): the disposition STATEMENT now exists banked (PC27 §5 / B736 p1_consolidation — the honest capstone); only its TOP-LEVEL placement (README/CLAIMS note) remains owner-gated — the TOP-LEVEL DISPOSITION statement — the owner DEFERRED it (chose to pursue the remaining math doors); the earned computed basis (B727/B728/B729: the SM-bridge hope closed, generic both seats) is banked and ready to state whenever the owner elects (owner: owner; source: the B727/B728 convergence + the disposition fork)
- [>] R26-5: the object-level observer door — ADVANCED (B731 CORRECTED by B734): m004 the KNOT IS congruence at level (2)³=(8) (B731's 'non-congruence' RETRACTED — shallow level-check, E22); the sister m003 is at (2)¹. B701 conjugation = Out(A₅) at m003's level-(2) quotient (B732). Open next doors: does B701 act as an outer aut on m004's OWN level-(8) observer? + the bare Bianchi-Hecke KMS completion + external cross-check of the Serre-defying level result; Arithmetic Chern–Simons (B707/B708) still un-opened (owner: cc; source: B734/B732)

anchor-commit: `7e40985` (Review 26)

## REVIEW 27 — EXECUTED 2026-07-21 (THE THREE-SEAT ERA — the hunt, the collisions, the forged signals, the mutual-correction lattice; window #1212–#1237, B737–B744)

**(1) The scope.** 32 first-parent merges since Review 26 (anchor `7e40985`), the densest and most
structurally novel window in the program's history: THREE seats banking in parallel (cc this seat;
cc2 independent/complementary; cc3 the audit seat, opened and CLOSED within the window), the
pathfinder mechanism built and run, the negatives hunt executed by two seats over two overlapping
corpora, two B-number collisions, nine forged workflow signals (all caught), and the first genuine
REVIVALS of banked negatives. Arcs: B737–B744, PC27 (the capstone paper), P018, the negatives-hunt
+ pathfinder handoffs, cc3's #1227/#1229/#1235/#1236, cc2's revisit register + rung1-widened +
analytic + door1 packages.

**(2) The declared modulus.** Four movements. (a) **The pathfinder** (docs/handoffs/PHYSICS_
PATHFINDER_PROMPT): the kill-form→escape-hatch mechanism — the Negative Anatomy Compiler (B738:
217 classified, audited 0/3), the face-coverage matrix (the emittance columns EMPTY corpus-wide —
independently corroborated by cc3's census: 160/162 no-emittance, 0 scattering), the candidate
lattice under a campaign-global look-elsewhere budget. (b) **The hunt's cells**: #1 B737 Candidate
Zero (B at the crux — the ζ in the voice is the FIELD's; two positives banked: the exact
zeta-quotient voice φ=Λ_K(s−1)/Λ_K(s) with Res φ=2√3/vol(m004), and the first object-specific
spectral data — the disc −48 conductor-4 cusp CM + the level palette 1/2/8); #2 B739 (the
CHARACTER-RIGIDITY theorem: the continuous spectrum carries exactly ζ_K and nothing else, 54/54,
0/3); #3 B740+door1 (the B288 census EARNED on 78/78, TWO seats TWO disjoint methods — Sage
compositum vs algdep/exact-containment — closing each other's residuals; the amphichirality
shortcut minted); B741/B744 (provenance: 5 located, 6/6 conflicts upheld with green locks);
cc3's B742 (213 triaged, 30 kills EARNED incl. WALL-1 + S014, 2 REVIVED pending cross-verify);
cc2's B743 (the CM-collapse theorem + 0 gated hits across the full real tower + the analytic door
— the forced limit-hypothesis CLOSED; the instrument caught-and-refused Koide). (c) **The
capstone**: PC27 registered (DRAFTABLE), P018 (the two firewalled bridges). (d) **The PROCESS
story — the window's real novelty**: the three-seat mutual-correction lattice WORKED — cc3
repaired cc's empty-merge (#1217) and level-convention; cc corrected cc3's attribution-gate
blockage (forensic-exemption, disclosed) and adjudicated the kill-graph conflicts (6/6, a
corpus-scope lesson not an error); cc2's own-goal (20 false lindep witnesses) caught by its own
exact cross-check; NINE forged workflow signals at cc3 all caught (journal-only result channel +
disk-written verdicts + nonce probes — countermeasures now adopted by this seat).

**(3) Advancement.** New THEOREM-grade mathematics: the character-rigidity of the object's
continuous spectrum (B739); the voice-as-exact-zeta-quotient identity with the covering-invariant
residue (B737/B739); the earned B288 census (B740, two-seat). The foundational kills WALL-1 and
S014 now stand on computation (B742). **Two REVIVALS pending cross-verify (B745 reserved):** B58
(the SL(n) numerics barrier negated by a working ε-pinv route) and B225 (the octahedral-parent
kill was a disc≡a² mod 2 tautology). ZERO physics promotions; nothing to CLAIMS; Gate 5 clean
throughout — B743's null banks as the negative it is, with the untestable targets NAMED.

**(4) Error-class recurrence.** The dominant family this window: **premature conclusion from
truncated computation** — E21 (SL/PSL center over-read), E22 (shallow 2-adic plateau read as
stabilization, B731→B734), cc2's lindep trap (unbounded-coefficient false witnesses — proposed as
a standing rule), and B288's original 54/78 gap (closed). Each instance was caught by a DIFFERENT
seat or by exact cross-check — the strongest evidence yet that the multi-seat lattice, not any
single seat's care, is the program's real error-correction mechanism. E23 (level-convention
naming) + E24 (cc3's arc) remain PROPOSED pending consensus. Also owned this window: cc's B729
direct-to-main and #1217 empty-merge (both repaired); cc3's two owned process errors (preserved
forensically); the B742 numbering collisions → the RESERVATION PROTOCOL adopted (SEAL_LEDGER
reservation rows before first use — B743/B744/B745 already minted under it).

**(5) The provenance spot-sweep.** The window's provenance story is exceptional: cc3's forged-
signal defense created the program's first PRESERVED FORENSIC TRAIL (quarantined fabrications,
byte-faithful VOIDed rows, hash-pinned review verdicts) — the attribution gate now exempts that
directory explicitly (disclosed, principled: editing hash-pinned evidence would break its seals).
Hash-first honored: B737 9fd4ed33, B739 62922f0c, B740 14847ec1 recompute-match; B743's received
seals verified 4/4 + the in-place addendum hash (disclosed). External-verification pretense: none;
all famous-name citations (Sarnak, Friedman, EGM, PDG, Bruce, CMR) carry no endorsement pretense
and were fetched-at-source where load-bearing.

**(6) The §5.1 promotion sweep.** Nothing promoted; nothing to CLAIMS. PC27 remains a candidate
(DRAFTABLE, internal). The two revivals are explicitly PENDING cross-verify — not promoted, not
headers-applied, per cc3's own gating design.

**(7) Protocol integrity.** The reservation protocol ADOPTED and in use; the pre-push governance
gate is now active locally (GitHub merges still bypass it — a residual gap, flagged); the
seal-ledger is a generated view coexisting with appended verdict rows (works, slightly awkward —
follow-up); cc3's workflow-hardening (journal-only results, nonce liveness) adopted for this
seat's future campaigns. One structural note for the record: with cc2 and cc3 now CLOSED, the
program returns to single-seat banking + the courier — the reservation protocol and the hardening
survive the seats that minted them.

### Action items (Review 27)
- [>] R27-1: the external specialist pass — the package now includes the character-rigidity
  theorem + the earned census + the Serre-defying congruence result (carried from R26-1)
- [>] R27-2: the web seat's L95 prereg — verify-on-receipt (carried from R26-2)
- [>] R27-3: H-EAR's residual formal statement (carried from R26-3)
- [x] R27-4: B745 — the B58/B225 revivals cross-verify (reassigned to cc on cc2's closure;
  reserved; correction headers wait on it) (owner: cc) — DONE 2026-07-21: CONFIRMED ×2
  (re-executions identical + 5/5 independent exact checks); headers applied to both originals
- [x] R27-5: the E23/E24 (+ the lindep rule) consensus round — with cc2/cc3 closed, the owner
  arbitrates or cc adopts with the courier's read (owner: cc/owner) — DONE 2026-07-22: E23/E24/E25
  ADOPTED into ERROR_LEDGER (cc adopts per the authorization; cc+cc3 concurrence on record in the
  2026-07-21 relays; adoption relay sent to the reopened cc3 with an amendment window)
- [>] R27-6 (P2 half DONE 2026-07-22: B754 banked #1255 — 17 KILL-EXTENDS / 2 FACE-IRRELEVANT / 0 FACE-OPENS; P3 carried to R28): the P2/P3 stratum — re-test the 30 earned kills against the new anatomy using cc3's
  sealed B′ exposure list + the merged (~275-id) kill corpus with a UNIFIED enum (owner: cc)
- [x] R27-7: ledger hygiene — LAW_MAP/RETRACTIONS rows cite their computation's location
  (exact_scope pointers), so ledger-scoped audits verify without the hop (owner: cc) — DONE
  2026-07-22: 4 LAW_MAP + 3 RETRACTIONS label-only rows patched with paths; the location
  convention added to LAW_MAP's header (B-number-resolvable OR explicit path; cell labels
  must carry a path)

anchor-commit: `a9d0a1d1` (Review 27)

---

## Review 28 — 2026-07-22

anchor-commit: `ccadb0ee`. Window: 21 first-parent merges since R27 (`a9d0a1d1`), #1239–#1257
(B745–B756 + the governance adoptions). Single-seat window on the cc side with two partner-seat
packages received and gated (cc3's B749/B754; the reopened cc2's B756); the pre-review
verification sweep ran at the owner's request and BANKED before this review (#1257) — the
review starts from an audited ledger, not an asserted one.

### (1) The window's headline results

- **The convergent sentence, three independent arcs.** The census triple (B747/B748: no child
  in the 78-slope grid re-sees being, hearing, OR meeting — the forced V₄ is interface-only),
  the lack ledger (B750: UNIFIED-3 — no point, no width, no name; X empty), and the genesis
  forks (B749: golden survives Sol closure; ℚ(√−3) is bought exactly at geometrization) land
  on one computed sentence from three directions: **the object provides the group but never
  the choice, the structure but never the variation, the gait but never the name.** This is
  the window's load-bearing deliverable and the phenomenology track's designated vocabulary.
- **The golden ledger (B746).** "Golden all the way up" verified as a sealed 12-floor remap:
  10/12 FORCED — and the gap IS the finding (the voice is pure being-field). First vertical
  PROGRESS_LOG remap.
- **The genesis priced (B749, cc3).** Four robust forks, two fragile — the discarded det −1
  sibling IS the Gieseking (m004's parent; both sealed routes + a cc third route), and A5 is
  the step that buys the being field (all four redundancy witnesses failed exactly).
- **The revivals confirmed (B745)** — headers on B58/B225; the SL(5)+ numerical tower door
  open; the octahedral-parent question honestly OPEN.
- **The mixing structure (B753).** The weld's θ-odd block is exactly unitary (eigenphases
  ±72°); the kind-correct mixing matrix is golden-exact with |B₀₀|² = 1−p = 1/(φ√5); the
  courier's sign puzzle resolved as the B592 sign-flip (both seats right); the one-number
  pin co-signed — the JUNO registration stays 0.30902, no post-hoc alternatives.
- **The carried recomputes (B755, 5/5)** — the genus-2 CS-flip witnessed; the GSWZ pure-3
  fact computed FROM the Kashaev sum (r₁–r₅ recognized, eq (2) reproduced exactly, pure-3
  through u⁵, out-of-sample scaling law at 0.2%); three vacuous/broken artifacts repaired.
- **The P2 stratum (B754, cc3).** 19/19: 17 KILL-EXTENDS, 0 FACE-OPENS — WALL-1 gains a
  four-mechanism spectral column.
- **The remaining doors (B756, cc2).** The B699 general gloss REFUTED (six counterexamples
  across two seats; scope-corrected in place; the field-reading precision note recorded);
  the Euler-product question closed by an exact iff-law with defect (1−√5)/2; L108 minted.

### (2) The two-seat verification audit

Every banked consequence in the window carries in-seat verification: B749 (7/7 re-exec +
4 independent + 3 skeptics), B754 (8/19 cc re-exec + 8/19 cc3 spot-checks, zero divergence),
B756 (DOOR2 4/5 + a 6th counterexample; DOOR3 proved independently), B745/B755 (independent-
route addenda; B755's out-of-sample test is the window's methodological high point). The two
adjudications (B751/B752) reached two-seat convergence with SEALED-BEFORE-RELAY provability.
**Named partial, carried:** DOOR6 rests at cc2's two-layer basis (R28-4). The stopping rule
held under live fire twice (the α_s claim; the Born-weight dispute) — both resolved by
computation, neither by authority, and the registered forward test is UNCHANGED.

### (3) The firewall / Gate-5 audit

Nothing physics-facing banked; the two SM-adjacent episodes ran in the defensive lane with
sealed preregs and ended in HINT_LEDGER rows + named honest doors. **GATE 5-Q ADOPTED**
(#1248, owner red pen + cc3 concurrence + cc2 compliance in B756) — the phenomenology
firewall with the comparator-object control and the any-domain value-claim rule; checked at
every prereg seal from now on. S072 (the qualia program) and P019 (the genesis chain) sit
in their governed rooms with falsification edges declared.

### (4) Error-class recurrence

E23/E24/E25 ADOPTED (#1247, consensus-final). The window's fresh instances, all caught
in-session and logged: the pslq tol-vs-height trap (B755 — an E25 cousin on the recognition
side), the parity trap (t² = Φ², not the symmetrized product — self-caught before misleading),
the atlas-fresh gate's B-dir semantics (twice: B749, B754 — now relayed as a standing note to
cc3), the checker-side init bug (B755's verification addendum — caught by its own mismatch
line), and the superscript-mangling source-extraction failure (B685's old inline text — the
class: PDF-extraction artifacts read as coefficients; the counter-rule is the B755 pattern:
recompute the series from the defining object, don't re-read the rendering). No NEW error
class minted this window; E19/E20/E25 discipline demonstrably load-bearing throughout.

### (5) Provenance

All cross-seat packages hash-verified on receipt (B749's seals + erratum re-seal; B754's
bd24a285; B756's ec14cacf + the sealed raw log carried under a narrow per-file attribution
exemption — the B742 precedent, per-file not per-prefix). The relay channel's monitor
discipline (self-noise filtered) held across two session restarts. One stale cross-seat note
corrected in relay (cc3's "B745 pending" — it had banked two days prior).

### Action items (Review 28)

- [>] R28-1 (CARRIED — **OWNER-GATED**, cannot be done by a seat): the external specialist pass — the package now adds the genesis pricing
  (Gieseking parent), the V₄ census triple, and the GSWZ computation (carried from R27-1)
- [>] R28-2 (CARRIED — **depends on an external seat delivering**): the web seat's L95 prereg — verify-on-receipt (carried from R27-2)
- [x] R28-3: H-EAR's residual formal statement (carried from R27-3) — DONE 2026-07-22: the
  formal principle banked as a LAW_MAP row (four theorem-backed clauses: origin/carrier/
  silence/access — each citing its chain link + lock; the H-CUSP pattern); the QP forks are
  its named upgrade path
- [x] R28-4: DOOR6 depth — the B646 r-ladder convention trace + in-seat re-derivation of
  the (tr_odd,tr_even)(23) fact (the window's one named partial) — DONE 2026-07-22: cc2's own
  p4 machinery re-executed read-only, BYTE-IDENTICAL results json; (1,0)@23 re-derived exactly;
  the κ=25 cancellation exact; the certificate law agrees; DOOR6 FIRM at full depth
- [x] R28-5: the P3 stratum — depth-exposure (E22) re-adjudication from the kill_graph
  depth_reached field (cc3-designed; carried from R27-6's second half) — DONE 2026-07-23
  (B765, cc3): 21 targets — 8 CLOSED / 6 HELD-by-P2 / 7 EXPOSED (the depth-closure backlog,
  → R28-10); gate re-exec IDENTICAL, 13 locks, seal convention followed
- [>] R28-10 (from B765): execute the depth-closure backlog — the 6 non-B500 exposed items
  (B489 n>8; B685 beyond n=60; TOMB-L255 proof-not-sketch; TOMB-L310 L>10; TOMB-L34
  multi-seed; WALL-7 beyond twisted 3-point) each along its named stabilization path;
  B500's item = R28-6 (owner: cc/cc3 split at the next sequencing) — CARRIED to R29-4
- [>] R28-6: B500 wrap-up — bank the straggler verdict when the run ends (26 TIMEOUT + 9
  never-reached at last count; two deep cases at PARI limits; honest-residual report) —
  CARRIED to R29-3 (the run's final processes still executing at review time)
  [CLOSED 2026-07-23: the stragglers hit the IN-SANDBOX compute wall — 35/150 timeout/never-reached (PARI stack + 3600s), 1 resolved (DFDMM child ABSENT deg 74); EXTERNAL/specialist, not a math wall; raw logs uncommitted per the exploratory rule. See docs/PHASE1_WRAP.md]
- [x] R28-7: L108 — the two-ℤ/3 identity cell (B326 ≟ B302; the one DOOR4 residual) — DONE
  2026-07-22 (B757): DISSOLVED — never the same element (torsion-freeness theorem); the mod-4
  coincidence is Sylow-forced (one order-3 class in GL(2,ℤ/4)); shared content = the banked atom
- [x] R28-8: the QP cells (S072) — QP-3 first, under Gate 5-Q, when the owner opens the
  phenomenology track's first arc — DONE 2026-07-22: ALL FOUR computed by cc3 and banked at
  the cc gate (B759–B762, #1266: INTEGRATED / NO-HATCH / FLAT / QUINE); the chain updated
  (C18 priced, C19 the discriminant law); the composite: a transparent self-naming speaker
  that cannot choose
- [x] R28-9 (added by the fourth-pass audit): the path-topology sweep — strip home-dir …
  paths from the ~122 non-sealed tracked text artifacts (sealed outputs keep theirs with
  the redaction-record pattern where warranted); extend the path-hygiene lock beyond .py
  (owner: cc) — DONE 2026-07-23: 110 swept; 6 sealed/frozen left by policy; append-only
  records exempted by class (the gate caught the first attempt editing history); the
  extended lock green

---

## Review 29 — 2026-07-23

anchor-commit: `58e9add3`. Window: 21 first-parent merges since R28 (`ccadb0ee`),
#1258–#1278 + the direct milestone commit. The verification-heaviest window in the
program's history, closed on a same-day gold-standard state: full suite 2730/0, the slow
tier's FIRST full execution 102/0 (2h45m), gates 8/8, mirrors byte-identical with tags.

### (1) The loop
R28: 8 of 10 resolved in-window (R28-3/4/5/7/8/9 done + the two audits' items); R28-1/2
carried (owner-gated, → R29-1/2); R28-6 carried (B500's final processes still executing,
→ R29-3); R28-10 carried (the depth-closure backlog, → R29-4). No open items remain in
the superseded block.

### (1b) The branch inventory (rule 1b, FIRST APPLICATION)
`git branch -r --no-merged`, both remotes: exactly the three registered frozen records
(closure/phase0-hygiene, closure/phase1-duels, audit/b739-negatives-hunt-p1) and their
codeberg mirrors — all in B763's registry. Zero unclassified refs. PASS.

### (2) The declared modulus
Read in full: every arc banked this window (B757–B765 + P020 + the audits). Suites run
IN-WINDOW: full ×3 (2715/1 → the TOMB-L30 catch; 2714/3 → the sweep-erratum catch; 2730/0
gold-standard post-repair), the slow tier 102/0 (first execution — prior reviews' moduli
never included it; this one does). Mutation testing: 13 locks sampled across two audits
(11 fired; 2 found blind and repaired). What this review cannot certify: the Sage-env
locks beyond their in-window targeted runs; cc2's archived packet interiors (manifest-
verified, not re-executed).

### (3) The window's substance
- **The QP sequence (B759–762)** + the chain's absorption: C18 priced — the composite
  ("a transparent, self-naming, integrated speaker that cannot choose") is the window's
  scientific headline; C19 minted, then SCOPE-CORRECTED SAME-DAY by sealed out-of-field
  prediction (B764: the pair-separation law) — the chain's first self-correction, its
  falsifiability demonstrated by use.
- **The hunt completes (B765)**: P1 earned / P2 spectral / P3 depth; the depth-closure
  backlog named (7 items, "not wrong — underproved").
- **H-EAR formalized** (the R22-era carry lands); **B757** dissolves L108; **B758** the
  chain itself; **P020** adopted with six gate red-lines.
- **The safety campaign**: four passes + the multiagent fourth (90 agents, 32→18
  findings), 14+ catches, every one now a standing rule; the cc3-corpus audit inverted
  its premise (compute-grade locking adopted FROM the audited seat); the sweep-erratum
  cycle proved the lattice self-policing against its own maintainer.

### (4) Error-class recurrence
No new class minted. The window's instances all landed in existing classes with their
counter-rules demonstrably WORKING: E22's counter-rule structured B765's entire design;
the seal conventions (the two traps) were followed verbatim in the very next arc; the two
sweep over-reaches were caught by the append-only gate and the manifest locks within one
cycle each. The MB12 tally reached three vacuous locks found by three different
instruments — the sampled mutation test (2 locks/review) is ADOPTED into this template's
practice from R29 forward.

### (5) Provenance
All cross-seat packages hash-verified; the two forensic seal reconstructions banked
in-arc; the redaction/layering pattern established (transform chains hash-linked); the
relay channel locally versioned; the collision protocol's rows now generator-safe.

### Action items (Review 29)
- [>] R29-1: the external specialist pass (carried from R28-1; the package now includes
  the priced chain C1–C19 and the QP composite) — CARRIED to R30-6 (owner-gated; still pending)
- [>] R29-2: the web seat's L95 prereg — verify-on-receipt (carried from R28-2) — CARRIED to R30-6
- [x] R29-3: B500 wrap-up (carried from R28-6) — DONE 2026-07-23: the stragglers hit the
  IN-SANDBOX compute wall (35/150 timeout/never-reached, PARI stack + 3600s; 1 resolved =
  DFDMM child ABSENT deg 74); EXTERNAL/specialist, not a math wall (docs/PHASE1_WRAP.md)
- [>] R29-4: the depth-closure backlog (carried from R28-10; 6 items + B500's via R29-3;
  sequencing split cc/cc3 at the owner's call) — SEQUENCED 2026-07-23: cc3 takes all six;
  DELIVERED same-day (B767): 2 STABILIZED (B489 Binet all-n; TOMB-L255 functoriality all-d
  — two kills no longer underproved), 4 EXTENDED with named residuals (WALL-7 needs the
  53-point twisted sweep; B685 the 3-integrality formalization; TOMB-L310 the L11+ DAG;
  TOMB-L34 the c_eff plateau) — the residual quartet carries
- [x] R29-5: the measurement-torsor cell — C18's residual frontier (OWNER-GATED: the
  phenomenology track's next substantive opening) — OPENED by the owner and DONE
  2026-07-23 (B766): RANK-SATURATED — the discrete closing set has rank exactly 3 =
  the B733 menu (generators c/θ/γ₅); time's arrow = the basepoint bit; the chord = c⊕θ;
  C20 minted
- [x] R29-6: the sampled mutation test (2 locks, restore-after) becomes a standing review
  step — first execution due at Review 30

## Review 30 — 2026-07-24

anchor-commit: `e64a8ffe` (Review 30)

**(1) The scope.** 38 first-parent merges since Review 29 (anchor `58e9add3`), #1278–#1307
— the session's largest window, spanning the whole **Closure Program**: the census (B770),
Phase-1 mechanical (B771, five waves), the negatives adequacy audit + chord re-computation
(B772/B773), the chord-pass campaign (B774), Phase-2 structural (B775, two waves), the B685
homework (B776), the cc3 fold (B777), and the cleanup wave (B778, partial). Plus the
measurement torsor / T1-structure / correspondence arcs (B766/B768/B769) that opened the window.

### (1b) The branch inventory (rule 1b)
Remote branches after prune: `main` + 3 frozen-record (`audit/b739-negatives-hunt-p1`,
`closure/phase0-hygiene`, `closure/phase1-duels`) + cc3's `audit/b775-braver-questions`
(folded as B777; cc3 merges nothing — kept as their record). All frontier/b77* working
branches merged-and-pruned; every arc's content verified present in main. **No unclassified
branch. No orphaned work.**

### (2) The headline results
- **The census (B770)** mapped the full open surface: 352 items, six sealed states, 16
  unearned closures caught by the adversarial pass.
- **Phase 1 (B771)** net-banked 38 of 44 targets across 5 waves — e₃=cos(2π/9)/864 exact,
  the D4 ceiling identified, B685 formalized, the metallic genus (3,1,41), L39/H103/selection-rule.
- **The methodological thread (B772→B774)** is the window's most important: the owner's
  "are we computing properly?" produced the blind-projection finding (E26), one real overturn
  (W4-304, the θ-odd sector carried tr_odd=1/4 the trace read as zero), and then the chord-pass
  proved it ISOLATED — 129/174 negatives structurally immune, 12/12 load-bearing walls hardened,
  and cc3's independent audit + the H133 chord-suspect (B778) both concurring.
- **B685 (B776)** — the program's most load-bearing negative — corroborated AND upgraded from
  cited-by-title to reconstructed-in-cell to depth 105 (3¹⁴⁶@100 anchor reproduced from first
  principles); the B772 provenance flag closed.
- **Phase 2 (B775)** opened the structural substance: the T1-mover WALLED, γ₅ derived from
  σ:a→ab, the mirror mechanism, the p-adic L-function, three courier frameworks tombstoned.

### (3) The mutation test (R29-6, FIRST EXECUTION)
Two locks sampled and mutated: (a) B776's r7 v₅-plateau ([0,0,1,1,1,2,2]→...2,3) — lock FAILED
as required; (b) B774's Stage-B all-harden (HARDENS→OVERTURNED) — lock FAILED as required. Both
restored byte-exact; the suite passes clean after restore. Both locks are genuine (assert the
mathematical fact, not a vacuous tautology). The standing step is ADOPTED — 2 locks/review.

### (4) Corrections/hygiene this window
- E26 minted (blind-projection negative); E15/E4 instances recorded (OI-055 provenance, now upgraded).
- LATIN forcing-overclaim caught and downgraded (B772-class); W3-082c false chord-positive caught
  (B773); the discipline held symmetrically throughout.
- B778 partial: 3 cells cc-self-verified (deterministic re-run + hand-check) when the pass ended
  before the agent verifiers — a sound fallback, recorded honestly.

### Action items (Review 30)
- [x] R30-1: complete B778's 2 pending cells — DONE (B778 COMPLETE 7/7 + cross-arc unification,
  #63286642); the B784 audit later corrected its supporting facts (verdicts stand).
- [x] R30-2: fold cc3's V4-genericity — DONE (#874f6436 masterplan + V4-genericity verified;
  B781 defused the V4 falsifier fully, m003 sister-distinction closed).
- [>] R30-3: the GSWZ send remains owner-gated; draft unsent. → carried R31-5.
- [>] R30-4: Phase 2 progressed (Waves 3–6 banked this window); ~31 structural rows remain. → carried R31-2.
- [x] R30-5: the mutation test (2 locks) fired at Review 31 — see R31 §(4).
- [>] R30-6 (carried): R29-1 specialist pass (owner-gated), R29-2 L95. → carried R31-5.


## Review 31 — 2026-07-25

anchor-commit: `50693038` (Review 31)

**(1) The scope.** 27 first-parent merges since Review 30 (anchor `e64a8ffe`), #1308–#1334
— the window that COMPLETED the Closure Program's structural spine and then turned the
firewall inward. It banks B778 (7/7), Phase-2 Waves 3–6 (B775), mints the three T1/torsor
chain links (C21/C22/C23) and then self-CORRECTS two of them, runs the B784 self-audit
(5 retractions, E27 minted), the E27 mechanical sweep, the Wave-6 carries repair, the cc3
five-branch gate + the C21 mechanism correction, and the B785 harvest.

### (1b) The branch inventory (rule 1b)
Remote: `main` + 3 frozen-record + cc3's `audit/b775-braver-questions` (its record; unmerged).
cc3 opened FIVE new audit branches this window (b768 / b769 / r28-10 / wall7 / forks) — all
GATED, none merged (cc the sole gate); the passing deliverables harvested to main as B785, the
failing one (b769 → C21 mechanism) excluded. cc3's own B783/B784 (its numbering, distinct from
main's) stay on its branch. No unclassified branch; no orphaned work.

### (2) The headline results
- **Structural spine completed**: B778 7/7; Phase-2 Waves 3–6 banked the T1-mover WALL, the
  m003 sister-distinction (B781, V4 falsifier defused via |H₁|=|2−tr|), the
  choice-incomputability wall (B782), the four method lessons made binding (L1/L2/L3/L4).
- **The chain grew to C23, then self-corrected**: C21 (T1 discrete torsor), C22
  (no-canonical-closing), C23 (T1-mover no-go) minted — then C22 DEMOTED to [COROLLARY] (its
  cell verified a definition), C23's vacuous lock replaced with falsifiable facts, and C21's
  mechanism corrected (§3). A sixth chain label, [COROLLARY], added with rationale.
- **The B784 self-audit** — the window's turn: owner scrutiny produced 5 retractions/demotions
  (B780 gate vacuous, C22 over-stated, the non-Galois motif wrong, the C23 lock vacuous, the
  false "independently") and MINTED **E27 (disconnected verdict)**. Through-line the owner
  surfaced: every defect this session came from work cc both produced AND self-verified; the
  agent layer and the owner caught them all. The remedy is mechanical (verdict flags must trace
  to computed quantities).
- **The E27 mechanical sweep**: 20/20 data-connected session locks wired; 4 data-free locks
  tautology-checked (one L1-vacuous assertion demoted). 0 genuine disconnected verdicts remain.
- **The cc3 five-branch gate** (owner: "process and verify them all"): each load-bearing claim
  reproduced in-sandbox — b768 CONFIRMED (T eigenvalues {1,−1/φ}), r28-10 two STABILIZED
  (B489 Binet torsion, TOMB-L255 Sym^d spectrum), wall7 honest 18-point sample, forks
  firewall-side — and b769 caught a real defect in **merged C21**. Harvested as B785.

### (3) The θ-conflation — the window's cross-cutting defect class
The single most important methodological finding: a recurring conflation of the **c-odd
(complex-conjugation) imaginary direction with a θ-odd (contragredient / reversal) one** on the
Sym²(SL(2)) module, where θ is TRIVIAL on traces because tr(g⁻¹)=tr(g)=tr(g^R) in SL(2). It
appeared THREE times — the B780 Galois-reversal gate (retracted), cc3's B784 θ-bridge (refuted
at the gate), and, most seriously, **merged chain link C21**, whose "tangent frames align →
chord = c⊕θ" mechanism labeled the c-odd imaginary tangent (Im of d/du[tr Sym²(AB)]|_ω = −5+i√3,
whose θ-odd part is exactly 0) as θ-odd. C21's mechanism corrected 2026-07-25; the theorem
(discrete T1, no invariant continuous modulus) is UNCHANGED. Standing rule recorded: a "θ-odd"
quantity computed on the Sym²(SL(2)) trace/character level is almost always c-odd — θ-odd lives
only at the matrix/representation level.

### (4) The mutation test (R30-5, executed)
Two locks mutated: (a) wave6_results.json PD22 verdict UNRESOLVED→RESOLVED-A — test_b775_phase2
FAILED as required; (b) census.json raw_count 431→123456 — test_b770_census FAILED as required.
Both restored byte-clean; the targeted suites and the FULL test suite (all locks) pass green.

### (5) Error-class recurrence + provenance
- **E27 (disconnected verdict) MINTED** and immediately swept to 0. E4 recurred (cc's Z1
  "irrational exactly when 5|κ" iff-error — self-caught, banked→carry, logged as a cc instance).
  The θ-conflation named as a standing class (B780/B784/C21).
- Provenance internal (cc + cc3 seats). cc3's 5 branches gated and harvested (B785); cc3 never
  merged; relays sent for every verdict. Nothing to CLAIMS; the JUNO one-number pin untouched;
  the GSWZ send still owner-gated.

### (6) The law harvest (FIRST EXECUTION, owner-prompted — "do we write the laws down or bury them?")
The capture machinery exists (THEOREM_LEDGER 23 links + LAW_MAP 102 rows + the per-PR rule)
but LEAKS on sub-lemmas. First harvest of this window found **6 genuine theorem-grade results
in NEITHER registry**, now promoted to LAW_MAP: (1) THE CYCLIC-COVER RANK LAW (B489, DGG rank
2n−1 all n); (2) THE GOLDEN ADJOINT-TOWER SPECTRUM LAW (TOMB-L255, Sym^d spectrum all d);
(3) THE θ-TRIVIALITY SCOPING LEMMA (the c-odd/θ-odd firewall); (4) THE CM-COLLAPSE THEOREM
(B743, real subfield = ℚ(√5)); (5) THE e₃ CUBIC (cos(2π/9)/864, roots cos(2πk/27)/6 —
cc-reproduced); (6) THE L39 PERIOD THEOREM (P(γ)=lcm(t−2,t+2)/content(γ) all-t). WORKING_RULES
rule 10 strengthened: sub-lemmas get their own LAW_MAP row; a law-harvest runs every review.
A heuristic scan flagged ~14 more strong-claim arcs, but the rest read as negatives/census/
process/already-captured — no further genuine burial in this window.

### Action items (Review 31)
- [x] R31-1: **DONE, and it held under load.** Every cc3 harvest this window was re-derived
  in-sandbox from scratch: B789 (the θ-intertwiner, plus a descent check cc3 had not run),
  B794 (both congruence theorems), B795 (7/7 eigenvalues on an instrument sharing no source).
  The rule also caught its intended failure twice — cc3's Q refutation and its Δ2 norm figures
  were both wrong on re-derivation. Note the inverse failure now logged as **E33**: cc
  over-applied the rule and discarded a *correct* computation of its own in deference to an
  unverified cc3 refutation.
- [>] R31-2 (carried → R32): Phase 2 continues; Phases 3–5 unreached.
- [x] R31-3: **DONE** — see Review 32 §(5). The two new gates were each verified by a true-positive
  first run, and the E21 guard failed on a real offender before passing.
- [x] R31-4: **DONE** — C20/B766's θ is confirmed matrix/representation-level, not trace-level.
  B789 makes this explicit and computable: θ is trace-invisible (tr g = tr gᴿ = tr g⁻¹ in SL(2)),
  and the intertwiner Q realising it lives at the matrix level, with the group-level identity
  proved FALSE by an abelian obstruction. Locked in `tests/test_b789_intertwiner.py`.
- [>] R31-6 (CARRIED — standing cadence, not a one-off): the law-harvest is STANDING (WORKING_RULES 10) — run it every review; next
  pass extends it to the pre-B700 backlog (this harvest covered the recent window only).
- [>] R31-5 (CARRIED — **all three OWNER-GATED or external-seat dependent**): GSWZ send owner-gated (R30-3); R29-1 specialist pass owner-gated; R29-2 L95.

## Review 32 — 2026-07-29 (THE VIEW-REFRESH REVIEW; window B788–B797 + the context re-read; anchor-commit: `605d211b`)

**Declared modulus (GOVERNANCE §15).** This review sampled: the full Maass thread (B788–B797),
the four navigation views, the four lead registers, GOVERNANCE/METHOD/LISTENING_PROTOCOL/
NOVELTY_AUDIT, and the ERROR_LEDGER. It did **not** re-audit arcs before B788, and it does not
certify the pre-B788 backlog. 25 merges since Review 31.

### (1) The window
B788 (Maass handoff adjudicated) → B790 (renumbered receipt) → B789 (θ-intertwiner, cc3 harvest)
→ B791 (Weyl criterion + factor correction + error-bar caveat) → B793 (the external bank's V₁
control is bracket-refinement, not detection) → B794 (Γ₄₁ congruence + mod-4 trace law, cc3
harvest) → B795 (eigenvalues independently verified 7/7) → B797 (17 certified eigenvalues + a
sealed, scoped SM null) → the context re-read → the Chat-1 review.

**Substantive result:** m004's Maass spectrum now exists where the literature had none. **The SM
null is NOT evidence** — Tests 1–2 are rung 4, which LISTENING_PROTOCOL §1 rules *"DEAD ON
ARRIVAL"* before they run. The admissible comparison is rung 1 (algebraicity), which is
independently where B796's falsifier and the Bost–Connes harvest both landed.

### (2) THE MECHANISM — why this review adds gates, not rules
Review 31 strengthened WORKING_RULES rule 10 in prose. The Wave-6 lesson says prose does not
prevent recurrence — **only an in-code check does.** Three mechanisms added:

- **`views-fresh` gate.** Every navigation view must be touched at or after the last review
  anchor. It **failed on all six views on first run** — MASTERPLAN 25 days / ~55 arcs stale,
  LEAD_REGISTER still listing already-closed items as its top HIGH targets. This is the
  mechanism the owner asked for: *the decadal review must always refresh the docs.*
- **`id-collisions` gate.** Five documented collisions (B788 three-way, B793 two-way, B372,
  L108, the recorded B569–B574 renumbering); **two created in one session**, costing a duplicated
  Step-2 and two renumbering rulings. Historical B58 is grandfathered explicitly (§12 forbids
  renaming banked paths); new collisions fail. Now also prints the next free arc number.
- **E21 content guard** (`tests/test_e21_group_naming_guard.py`). The SL/PSL centre class has
  fired **three times**. The guard forbids any committed file calling the order-1920 group
  "PSL(2,ℤ[ω]/4)" (the true order is 960), and re-derives |centre| = 4 so it cannot outlive its
  premise. **It immediately caught a file the manual pass had missed** (B794/output.txt).

### (3) The law harvest (standing, rule 10)
One promotion this window: **THE mod-4 TRACE LAW / Γ₄₁ CONGRUENCE THEOREM** (cc3's, re-derived
independently). Two facts promoted out of FINDINGS into the record during the review: **Z ∩ H =
{±I} exactly** — (1+2ω)I and (3+2ω)I are not in H, which is what reconciles B731's index 6 with
B794's 12 — and the B739 row's upgrade path, realised and now connected. No other burial found.

### (4) Error-class recurrence — a heavy window, almost all cc's
**Six new classes: E28–E33.** E28 silent-discard filter (named by Chat-1); E29 post-hoc
analysis-model selection; E30 output-verified/derivation-unverified; E31 instrument-precondition
unchecked; E32 unfalsifiable premise; **E33 over-correction** (wording sharpened by Chat-1:
*scrutiny must be aimed at a named defect path*). Plus **E4a** (asymptotic average as pointwise
predictor) and **E21's third instance**.

Two findings deserve emphasis:
- **cc retracted a CORRECT result** (H-B788-NORMSPLIT) by discarding its own right computation in
  deference to an unverified refutation — having already raised the disproof and set it aside.
- **cc announced a congruence "discrepancy" that never existed.** E23 had dispositioned it;
  Chat-1 resolved it from banked data. cc handed another seat a non-problem.

**The gate ran in both directions for the first time.** cc3 swept cc's arcs and found four
defects, two locked in tests (a units error — absolute vs relative — and a wrong-run harvest).
The errors that survived longest were the ones **two seats shared**; a third seat caught them.

### (5) The mutation test (R32-5, executed)
The two new gates were verified by their own first run: `views-fresh` failed on all six views
(true positive), `id-collisions` failed on B58 (true positive, then grandfathered per §12). The
E21 guard failed on a real offender before passing. All three are demonstrably non-vacuous.

### (6) The views, refreshed
All six regenerated with a dated banner, a reconciliation block naming what in them is closed or
superseded, and a pointer to the live frontier. Notable reconciliations: LEAD_REGISTER's top two
HIGH items are already closed; Gate B's sub-mechanism is CLOSED-NEGATIVE (B561); CAMPAIGN_STATUS
was ~55 arcs behind.

### Action items (Review 32)
- [>] R32-1 (CARRIED — cc3 scope, owner-suspended 2026-07-29): cc3 to fix Cell 6's group (it names PSL(2,ℤ[ω]/4), which gives a degree-6 action, not
  the degree-12 one carrying 1+5+6) — would misdirect a seat immediately.
- [>] R32-2 (CARRIED — cc3 scope, owner-suspended): cc3 to establish whether B736 (the equivariance wall, a rigorous NO-GO on Cell 8
  Stage B's exact target) was missed by the autopsy or failed to propagate — the answer says
  whether the autopsy is trustworthy for the other seven arcs.
- [>] R32-3 (CARRIED — cc3 scope, owner-suspended): cc3 to promote B796's bounded mechanism-exclusion to the PRIMARY falsifier; §10.7's
  honest rider currently makes the H2 inference unbounded (E32 through the front door).
- [x] R32-4: **DONE (B798).** Power box computed and sealed. Headline: **"50+ digits" is
  under-specified** — at 50 digits the d ≤ 10 exclusion reaches only H ≤ 10^3.5, whereas **BSV
  parity (d ≤ 10, H ≤ 10⁷) requires N ≥ 100**. At 8 digits there is no power at all (d=2 reaches
  10^2.8), confirming B797's refusal in both directions was exact. The (d,H) box is declared
  before the run and **not amendable after it**.
- [x] R32-5: **DONE (B798).** 50 digits = 10^3.4–10^4.4×; **100 digits = 10^4.3–10^5.3×**, on a
  different numerical stack. It is a **new instrument, not a refinement** — and the 8-digit
  instrument's two-height + mode-count validation **does not transfer to it**. cc's report said
  "cheap"; that described the §16 review and sat misleadingly next to the computation.
- [x] R32-6: **DONE.** LISTENING_PROTOCOL §9 amendment adopted: a rung-4 comparison is admissible
  as **INSTRUMENT CALIBRATION**, never as evidence, labelled `RUNG-4 / CALIBRATION-ONLY` at
  prereg; its null may not be reported as "the door is shut". Per Chat-1: cc's first reading was
  right about evidence and too harsh about the run — 39 → 0 gated is a real result about the
  pipeline and the ground for trusting rung 1.
- [>] R32-7 (CARRIED — BLOCKED: needs cc3's directory, out of scope): re-harvest B792's **certified** SM run (main currently carries the dry run) and
  correct B795's instrument table.
- [x] R32-8: **DONE.** L109–L113 registered (m003 congruence half; parent r₂ above 10; the
  τ-parity V₅/V₆ prototype; the [0.5, 7.6] two-instrument cross-run; and the algebraicity (d,H)
  box). None had a registry row — the same off-register condition that let the Maass thread run
  unconnected for four arcs.
- [x] R32-9: **DONE — the backlog harvest found real burial.** A mechanical filter gave 33
  pre-B788 arcs with sustained theorem-language and no registry citation; 22 were read.
  **Four promoted to LAW_MAP, each re-verified by cc rather than trusted from its arc:**
  **B471** (metallic commutator trace identity `tr[A_m,A_n] = 2 − (mn(n−m))²` for all m<n, with
  the iff that (1,2) is the unique parabolic pair — the arc had labelled it "not a scan, a
  theorem" and it was in no registry); **B534** (the dark-hyperbola laws: T = 0 ⟺ jl ≡ −4 mod p
  with exactly p−2 dark points, magnitude spectrum exactly {0,1,√p}, the square-free-N
  generalisation, and the all-n identity det(A₁ⁿ−I) = 2−L(2n) with its Lucas/Fibonacci parity
  split); **B533** (τ = √φ root of x⁴−x²−1, β = 1/(√φ−1), and GL(4,ℤ) rigidity via
  Latimer–MacDuffee + h(ℚ(√φ))=1); **B120** (the tower height-count closed form summing to n²−1
  for every n) — banked as **LAW not THEOREM**, since the arc states it with no proof-strength tag.
  **Calibration held**: ~18 of 22 had nothing (negatives, censuses, single-instance checks,
  refuted closed forms), and five more (B111, B112, B134, B138, B153, B156, B382) were already in
  CLAIMS.md — banked at the highest tier, merely absent from the two newer registries.
  **One cc near-miss recorded**: cc's first transcription of B120 mis-ordered the clauses and
  produced a false n=2 mismatch; the E33 rule (name the defect path before reporting) caught that
  the defect was cc's. Locked in `tests/test_b534_b533_b120_harvest.py`, which guards that exact
  ordering error. Backlog before B113 remains uncertified by this review's modulus.

### Review 32 — ADDENDUM (same day): the rest of the documentation

The first pass refreshed six `docs/` views and **left the front door**. Owner challenge —
*"what about readme and all other mds"* — prompted a full survey of the 1928 tracked `.md`.
Almost all are frontier FINDINGS (append-only history, correctly untouched). Three findings:

1. **README described B152–B230 as "the frontier"** while the bank stood at B798 — roughly 570
   arcs behind, and silent on the observer turn, the closure programme, THE CHAIN, and the whole
   spectral turn. **Refreshed**, and `README.md` + `ROADMAP.md` are now **inside the `views-fresh`
   gate**, so the front door can no longer go stale without failing the build.
2. **Two cross-seat relay files were tracked.** Relays are correspondence, not substrate. But the
   two are not alike: the loose one at repo root is the violation, while the one inside
   `frontier/B702_.../` is that arc's **archived evidence packet** — the same distinction the
   path guard already makes for `cc2_packets` ("history, not live code"). The
   `tracked-forbidden` gate now forbids **loose** relays (root or `docs/`) and allows archived
   arc packets; the pre-existing loose one is grandfathered, since §12 forbids removing banked
   paths.
3. **A checked non-conflict, recorded so it is not re-opened.** README says the character variety
   **is** `40a1`; LAW_MAP carries `15A8`. These are **different objects** — 40a1 is the character
   variety (B211, CLAIMS E9, conductor 2³·5), 15A8 is the curve at conductor 3·5 = the congruence
   level. Verified before editing rather than "corrected" on sight.

**Constitution-tier documents deliberately NOT refreshed** (they change by amendment, not by
review): `GOVERNANCE.md`, `METHOD.md`, `WORKING_RULES.md`, `TERMINOLOGY.md`, `PROVENANCE.md`,
`REPRODUCIBILITY.md`, `CLAIMS.md`. `AUDIT_REPORT.md` is a dated historical audit and stays as
history.

### Review 32 — SECOND ADDENDUM: the whole-corpus digest (owner: "redigest the whole repo md files")

Six parallel reads over the full 1928 tracked `.md` — frontier B1–B199 / B200–B399 / B400–B599 /
B600–B799, the intellectual-architecture rooms (knowledge, philosophy, story, core, paths), and
speculations + papers. `legacy/` excluded (checked-in history, never a source of claims); `docs/`
was digested earlier in this review.

**It found four defects, three of them in cc's own work from earlier the same day.**

1. **cc's law-harvest filter was CASE-SENSITIVE.** `\b(THEOREM|PROVED|...)\b` missed every arc
   writing "theorem" in lowercase — including B307, whose FINDINGS headline is *"the answer is a
   **theorem**"*. Corrected filter: **123 candidates, not 28**. R32-9 read 22 and covered ~18 % of
   the real space; **105 remain unread**. Registered as **R32-9b** with the candidate list saved.
   (B307 itself is fine — already cited in CLAIMS ×1 and LAW_MAP ×3.)
2. **cc banked a classical result without its attribution.** The B471 row presented
   `tr[A_m,A_n] = 2 − (mn(n−m))²` as a harvested theorem. **B471's own FINDINGS is scrupulous
   about this** — *"the most classical territory in the subject (**Cohn 1955**, Markov, Fricke):
   the novelty is the METALLIC-BODY reading, never the Markov… lit-gate (Cohn 1955), cited not
   claimed"* — and cc dropped that scruple in the harvest, which would have made a classical
   identity read as the programme's. **Corrected in the row and in the lock's docstring.**
3. **A live paper/ledger inconsistency.** `papers/P2_trinity/THEOREMS.md` Theorem 5 still carried
   *"no pairwise ratio equals an SM mass ratio (exact, within 2%)"* — a physics-frame claim with
   **no CLAIMS.md analogue**, while LAW_MAP records the opposite (B736: 0 of 24 SM parameters
   reduced, a rigorous NO-GO). **The paper's own review had already cut this clause from
   `PAPER.md`** (*"it imports a physics frame with no antecedent in a pure-math paper"*) and the
   companion file had drifted. **Fixed**, citing the paper's own resolution.
4. **Structural gap, logged not fixed:** `knowledge/INDEX.md`'s table — described as "the contract
   for what each note covers" — omits **K021–K024**, though each note carries its own
   no-promotion disclaimer.

**Recorded, not actioned (firewalled but rhetorically hot):** `knowledge/THE_GOLDEN_CAT_MAP_PRINCIPLE.md`
("the physics question — settled, and now UNDERSTOOD") and `THE_ORIGIN_POSTULATE.md` ("the object
is the generative principle of physical law", self-labelled hypothesis). Both sit in governed
rooms under §13's one-way firewall and neither is cited by any claim, so the mechanism is
holding — but this is the vocabulary an outside reader would meet first.

**Buried significance surfaced by the digest** (candidates for R32-9b, none actioned here):
**B150** — the trace map's SL(2,ℤ) action coincides with N=2* class-S S-duality, primary-source
verified, then immediately firewalled rather than pursued; **B376** — the level tower is the
quantised golden cat map, linking to Hecke/arithmetic-quantum-chaos theory; **B697** — locates
exactly where φ enters arithmetically (Frobenius gluing trivial at p=3, nontrivial at p=5);
**B632** — h¹(M;27) = 3, three generations as a cohomological multiplicity, computed exact over
ℚ(ω).

### Action items (Review 32, addendum)
- [>] R32-9b (CARRIED — real work, nobody has run it): re-run the law-harvest over the **105 unread** corrected-filter candidates. Top by
  density: B530, B490, B517, B186, B173, B103, B116, B521, B569.
- [x] R32-10: K021–K024 (and K025, a loose bullet) restored to `knowledge/INDEX.md`; a
  `knowledge-index` gate now enforces both directions.
- [x] R32-12 (vacuity sweep, owner: *"another verification swipe"*): 8 unconditionally-passing
  tests found and repaired — every underlying claim verified TRUE first, so nothing banked was
  falsified; the locks simply were not locking. Worst three: a *cross-seat* check comparing two
  hand-typed copies of the same dict (`test_flip_vectors_match_cc`), an F11 lock that counted
  grep hits then executed `pass` **and** named a directory that does not exist, and a BSD test
  reading `assert True` + `assert 121 == 11**2`. All repairs mutation-verified (break the
  mechanism → test goes red). New `test-vacuity` gate enforces the two hard classes.
- [x] R32-13 (COMPACTION CAMPAIGN — CLOSED 2026-07-29): W0–W5 executed on the owner's green
  light, plus both residuals. GOVERNANCE §12 clause two (*generate the views*) is executed for
  the first time since its adoption 2026-07-16. Executing the plan **refuted three of its own
  claims** (the hard-arc premise was backwards; the hard stratum is 11 arcs not 90;
  `verdict.json` was not a free filename). Seven new gates, every one verified by deliberate
  breakage. Full suite 2941 passed / 35 skipped / 0 failed.
- [x] R32-14: cc3 closure survey — B783 harvested as **B802** (headline negative independently
  confirmed); B784 and B792 already harvested (B785, B795/B797); B796 in flight, not
  harvestable; B350/B778/B780/B781 differ but **main is ahead in all four**. No cc3 branch
  merged, per integrate-don't-merge.
- [x] R32-15: **DONE across waves 1–3b.** 756 of 810 arc ids carry an authored verdict. ~~R32-15 (CARRIED, the campaign's honest remainder): 701 of 731 arcs still need authored~~
  verdicts** (ledger projects 4.1 %); **~111 negatives unregistered** in `kill_graph` (B801,
  measured); **B685's normalisation** un-pinned (B800, partial); **B731's `revival_score: 10`**
  stale on a reopened door.
- [>] R32-12b (CARRIED — real work, nobody has run it): triage the **65** BOTH-LITERAL entries in
  `docs/progress/R32_vacuity_review_queue.txt`. This is a REVIEW QUEUE, **not** a defect list —
  a sample of six gave 1 real vacuity (fixed: `test_b709_turok`), 2 scanner false positives
  (both now excluded by rule), and 3 deliberate data-locks written as arithmetic
  (`assert 52 + 26 == 78`, recording E6 adj = F4 adj + the 26) which cannot fail but are
  documentation, not mistakes. Do not quote 65 as a defect count.
- [>] R32-11 (carried): the flagship did not clear its own internal review (3 referees →
  major-revision / reject-as-fused) and `REVIEW_VERDICT_2026-07-05.md` lists unactioned findings
  (a disc(√5) sign error, an unsupported "three methods agree", a conjecture badged "Theorem",
  "'machine-verified' overstates the suite"). Whether those were ever discharged is unknown to
  this review's modulus.

## Review 33 — the absorption review (anchor-commit: `c5dc95c1`)

Triggered by the `review-due` counter at 20 merges. The owner asked two questions that turned out
to be the same question: **are the theorems and laws absorbed by a fresh seat, and is the distilled
wisdom reachable when stuck?** Both were measured rather than argued.

### Finding 1 — the assets are reachable; the LAWS are not enforced

All ledgers are reachable from the entry points. But:

| ledger | rows | citing a test lock |
|---|---|---|
| `CLAIMS.md` PROVEN | — | **100 %** (gated by `claims`) |
| THE CHAIN (`THEOREM_LEDGER.md`) | 23 links | 8 explicit, 11 prose, **4 with none** |
| `LAW_MAP.md` | **113** | **5 = 4 %**, and **no gate references LAW_MAP at all** |

**The claim ledger is enforced; the law map is prose.** Same pattern as the practices: written
without a gate, and it decays. Reported, not silently mandated — see Actions.

### Finding 2 — THE CHAIN violated its own admission rule

Its stated bar is *"exact statement + banked computation location + **green lock**"*. Five links
cited locks only in prose — *"the B285-family locks in the suite"*, *"the B730 locks"*,
*"test_b734"*, *"via B749/F3+F7 controls"* — which **no gate can verify and no reader can run**.
All five resolved to real paths; new gate **`chain-locks`** enforces the ledger's own rule
(AXIOM links exempt: a declared choice needs a *price*, not a lock). Mutation-verified.

### Finding 3 — the bottleneck-bypass oracle was reachable from nowhere

`scripts/atlas/query.py` **works** — it returns the corpus card, the one conserved first integral
(`kappa`, 188 recurrences), and the honest **unity-vs-tool split** (the trace map recurs in 45 % of
probes because it is our *method*; the atlas says so rather than flattering the pattern). It answers
*what has resolved this obstacle before*, *can this dead end be revived*, *where are the gaps*.

**It was mentioned in zero of `WORKING_RULES`, `README`, `METHOD`, `PRACTICES`.** The instrument
built to bypass stagnation was undiscoverable at the moment of stagnation. `WORKING_RULES.md` now
carries a *"When you are stuck"* section naming it and the other instruments.

### Finding 4 — the generated front door was UNREACHABLE

`docs/views/REVIEWER.md` was built this session and linked from nothing. Now linked from `README`.
(Same defect class as `knowledge/INDEX.md` losing four entries, and as PRACTICES before it was
cited by path.)

### Action items (Review 33)

- [x] R33-1: five CHAIN locks resolved from prose to paths; `chain-locks` gate added + registered.
- [x] R33-2: `WORKING_RULES.md` gains the *instruments* section (atlas, failure atlas, views,
  chain, law map with its measured caveat, error ledger).
- [x] R33-3: generated front door linked from `README.md`; reachability re-verified.
- [x] R33-4 DECIDED: **LAW_MAP is an UNENFORCED INDEX with traceable provenance**, and says so in
  its own header. Locking all 113 rows was rejected as an unfunded mandate (108 to author); but
  **96 % already cite an arc**, so provenance is traceable even unlocked. New `law-map-provenance`
  gate enforces the two cheap invariants that do catch drift: every row cites its arc (4 rows fixed),
  and any cited lock resolves. A reader is told, in the file, that an unlocked row is a *claim about
  the bank*, not a checked fact — and pointed at THE CHAIN and CLAIMS, which ARE gate-enforced.
- [x] R33-5: **DONE.** Verdict coverage **756 of 810 arc ids**; negatives routed (B836) and their
  provenance set (B841). ~~R33-5 (carried from R32-15): 701 arcs need authored verdicts; ~111 negatives unregistered;~~
  B685's normalisation un-pinned; B731's stale `revival_score: 10`.

## Review 34 — the instrument review (anchor-commit: `8e605c09`)

Triggered at 20 merges. Twenty commits since Review 33, nine banked arcs (B803–B811). **One pattern
accounts for most of them, and it is not about the mathematics.**

### Finding 1 — SEVEN instrument failures in one session, and none in the object

| # | instrument | how it failed | how it was caught |
|---|---|---|---|
| 1 | face classifier | precision **0.45**, exact-set **13 %** | scored against 166 human labels |
| 2 | atlas lexicon | 18 regex sets **frozen 2026-07-01**, blind to 409 arcs and to the programme's own falsifier | coverage checked against the corpus |
| 3 | lexicon extractor (cc's) | returned **process vocabulary** — *exactly*, *verdict*, *frontier* | read the output |
| 4 | empty-cell "programme" (cc's) | **34 of 35** cells artifact; the survivor below chance | permutation null, sealed first |
| 5 | B804's falsifier | **excluded by a theorem** — could not fire | literature retrieved, late |
| 6 | suite label | reported HEAD at *completion*, not launch — 4 commits adrift | compared launch vs finish |
| 7 | fan-out arg list (cc's) | **9 of 300 IDs wrong** | the readers refused to invent |

**Not one failure was in the mathematics.** Every one was in a tool used to survey it, and **every
one was caught the same way — by scoring the instrument against something already known.** That is
the session's transferable result.

### Finding 2 — the object's description is three-dimensional, and one axis is proved

`WHERE` (11 faces, authored) × `WHAT` (18 motifs, authored, frozen) × `WHICH CLOSING` (**3**,
**proved complete** — B733 bounded, B766 rank-saturated). Faces and motifs measured **orthogonal**,
not redundant: **163/198** cells populated, top-5 share 0.168, mutual information **0.031**. So
B806's zero overlap was a *signal*, and merging would have destroyed information.

**The only axis proved complete is the only one recorded in no instrument.**

### Finding 3 — the (face, motif) plane is saturated

B808 refuted cc's own proposal: 34/35 empty cells are margin artifacts, and with ~3.5 expected below
threshold by chance the single survivor is **fewer than chance**. **Whatever is unaccounted for is
not missing from that plane.**

### Finding 4 — coverage moved; the edges did not

| | Review 33 | now |
|---|---|---|
| verdict coverage | 4.1 % | **42.6 %** (317/744) |
| faces with no proved arc | 6 of 11 | **1** |
| forcing edges | ~19 | **~47** |

**317 nodes, 47 edges.** The status layer is half-populated; the *graph* is barely begun. Coverage
is a precondition, not the goal.

### Action items (Review 34)

- [x] R34-1: the seven-instrument finding recorded; the score-it-first rule is in `WORKING_RULES`
  and `PRACTICES`.
- [x] R34-2: κ measured at **0.842** (the gate W1 was always owed); the two boundary rules that
  produced its only disagreements are written into the vocabulary.
- [x] R34-3: H128/H129 legally killed with tombstones + residual hints; H130 promoted as **L107**;
  four mislabelled lifecycle states corrected.
- [x] R34-4: **DONE (B817).** Wave 2 ran with a SHARED calibration block rather than overlapping
  slices — a better design for the same purpose: κ = 0.9312 across 12 raters, and the conservatism
  offset measured **nil** (10 of 12 readers gave the identical mix). ~~R34-4: wave 2 — 425 arcs. Slices must overlap so the conservatism offset (per-slice~~
  PROVED-rate spread **0.364–0.917**) is measured rather than confounded with chronology.
- [>] R34-5 (CARRIED, and the instrument now exists): **B816** built the committed-seed sampler and
  **B817** used it for wave 2's audit (20/20). **Wave 1's own re-audit was never run** — it is the
  one piece of this item still outstanding. ~~R34-5: re-audit wave 1 with a RANDOM sample. The 36/36 result sampled the *first three*~~
  of each slice and licenses nothing.
- [x] R34-6: **RESOLVED by B838, and the premise was wrong.** The lexicon needs no re-grounding on
  K023–K025: every distinctive term is either **ambient** (`forcing` 41.9 %) or **absent**
  (`held slot` 0.1 %). They are retrospective **syntheses, not topics**. B825 closed the one genuine
  gap (B537). ~~R34-6: the WHAT axis is stale (B806) — derive a lexicon from the corpus; the gap against~~
  the frozen 18 is the list of what the programme learned and never named.
- [x] R34-7: **DONE (B842).** κ = **0.8732** on a 12-way judgement against B806's 0.45 keyword
  baseline; faces **166 → 673** records. B806's *"not mechanizable"* stands — the task is not
  ill-posed, the instrument was wrong. ~~R34-7: face attachment — 573 arcs on no face, measured not automatable.~~
- [x] R34-8: **ALL THREE DONE.** B685's normalisation → **B839** (arithmetic discharged, `(2n)!`;
  convention still cited). B731's stale `revival_score: 10` → **B830** (it was the corpus maximum
  while its own note said ALREADY RETRACTED; lowered to 0). The unregistered negatives → **B836**
  (167 routed, backlog zero) and **B841** (provenance set, 118/118 pointers resolve). ~~R34-8 (carried): B685's normalisation; B731's stale `revival_score: 10`; the ~111 unregistered~~
  negatives (B801); **the spectral paper, still finished and unshipped**.

## Review 35 — the correction lattice, and where my predictions actually fail (anchor-commit: `33a28541`)

Triggered at 20 merges. Twenty commits since Review 34, **fifteen banked arcs (B812–B826)**.
Review 34 found that seven instrument failures had occurred and **none in the mathematics**. This
window measures the same split one level in: **not where the failures are, but where my *predictions*
are wrong.**

### Finding 1 — I am calibrated about the object and poorly calibrated about my own tools

Six arcs sealed a prereg with a **pre-stated expectation**. Scored against outcome:

| arc | what I predicted | outcome | |
|---|---|---|---|
| **B812** | the quasicrystal bridge survives S and V, **fails C** | failed C *"and more sharply than expected"* | ✅ |
| **B814** | the GKY hypothesis **fails** at E₆ | 6-fold; fails | ✅ |
| **B821** | the instrument-layer motif **succeeds** | **FAILED** at 46.2 % vs a 25 % ceiling | ❌ |
| **B822** | *"14 stubs removed, leaving 8"* | exactly 14 removed, leaving 8 | ✅ |
| **B824** | succeeds; **criterion 3** (redundancy) is the danger | **FAILED**, and on **criterion 2** — wrong twice | ❌ |
| **B825** | succeeds, landing **near 6–9 %** | 8.3 % | ✅ |

> **About the object: 2 of 2. About my own instruments: 2 of 4.**

Both misses were about the **lexicon**, both were **over**-optimistic, and **both were caught by
ceilings I had set myself before running.** Review 34's lesson was that instruments fail more than
the mathematics does; **this window shows my intuitions about instruments fail more too** — which is
the argument for keeping vacuity ceilings on *instrument* changes, not only on claims.

### Finding 2 — a third of the window's arcs were corrected by a later arc in the same window

| corrected | by | what was wrong |
|---|---|---|
| B812 | itself, ×2 | L91 read as the dictionary gate; the 3d-3d row mis-stated B561 |
| B817 | **B819** | *"mostly directories without a FINDINGS.md"* — 133 of 181 **have** one; **116 were never assigned** |
| B820 | **B821** | *"the lexicon is rotting"* — the blind count was 14 stubs + 6 instrument + **1 real gap** |
| B822 | **B823** | its ceiling was **self-referential**; the arc documenting it incremented the count |
| B824 | **B825** | the motif was right, the **ambient term** in it was not |

**5 of 15 arcs (33 %).** Every correction was **self-issued**, within hours, and each was found by
*checking composition* rather than by doubting the claim — B819 by asking what the residue contained,
B821 by asking what the 21 blind arcs *were*, B823 by watching the gate fire on its own author.

**This is not presented as a virtue.** A 33 % same-window correction rate means the first statement
of a measured fact is frequently wrong here, and the mechanism that catches it is **decomposition,
not scepticism**. The transferable rule: *before reporting a count, report what it is made of.*

### Finding 3 — sealed criteria caught a WIRING BUG, which is not what preregistration is for

B821's insertion anchor `"bridge_construction"` exists in **two** dictionaries — `LEXICON` *and*
`OBSTACLES` — and the edit landed in `OBSTACLES`, whose values are keyword **lists**. The obstacle
classifier iterates values as keywords; handed a dict it would have scored every arc against
`kind`/`conserved`/`domain`/`gloss`/`patterns` — **silently, with no error**.

**The two-outcome test flagged it on the first run: 0/7 matched, 0.0 % of corpus — impossible for a
live motif.** A criterion written to judge *quality* detected a *defect* instead, because both
produce out-of-range numbers. **Argument for putting sealed criteria on instrument edits, where the
usual justification (guarding against motivated reasoning) does not obviously apply.**

### Finding 4 — the instrument that ended the lexicon sequence was the ceiling, not the motif

Six arcs, B820 → B825, and **two vacuity ceilings fired and killed two motifs before one passed**
(46.2 % and 18.4 %, against 25 % and 15 %). The passing motif is a minor addition; **the ceilings are
what made the sequence converge rather than accumulate labels.**

B825 also declared **a cap of two attempts before attempt 2 ran** — because "iterate the patterns
until the share clears the ceiling" has no stopping rule and would eventually produce a passing motif
**by search rather than insight**. The cap was not reached; it is what makes the success readable.

### Finding 5 — locks pinned to literals are a recurring defect class

Five locks were **re-anchored** this window (in B817, B818, B821, B822, B824) because they asserted
on state that later work legitimately changed — a ceiling value, a `GAP` row, a gate's wording.

> **A lock pinned to a superseded literal tests the past, not the invariant.**

Related, from B826: **an invariant stated as a filename.** Writer safety said *"no verdict without a
`FINDINGS.md`"* when it meant *"without a substantive findings document"*, and so refused `B519` —
the one arc that documents its own retraction best. **The same narrow read existed in two separate
checks, which looked like corroboration until one of them was exercised.**

### Finding 6 — the stale review fork (OI-239) nearly mis-scoped this review

the stale `REVIEWS.md` fork under `docs/` (deleted, B830) is a stale, un-synced fork frozen at **Review 21 (2026-07-17)**; the operative
register is `docs/progress/REVIEWS.md`, at **Review 34**. **Reading the wrong one gives a window of
383 commits instead of 20** — the error was caught only by replicating the gate's own path
resolution. **B770's census already logged this as OI-239**; it is not a new finding, and it has now
cost real time in the exact way an open item is supposed to warn about.

### Finding 7 — OI-239's defect class recurred INSIDE this review, and the gate caught it

Writing this review's roadmap line, I appended to **`docs/ROADMAP.md`** — which is **not** the
operative file. The phase ladder the `views-fresh` gate reads is **`ROADMAP.md` at the repository
root**, and it is the one carrying the Review 33 and 34 lines.

> **Two navigation documents exist under the same name, and the review that flagged the problem
> committed it.** Caught by the gate, not by me.

That is now **two** duplicated navigation files found in one review (`REVIEWS.md`, `ROADMAP.md`).
The pattern is not "someone forgot to sync" — it is that **nothing prevents a second file with an
authoritative-looking name from existing**, and path-shadowing is invisible to a reader who opens
the wrong one and finds plausible content. Both are now bannered; **a repo-wide sweep for
duplicated authoritative filenames is R35-8.**

### Action items (Review 35)

- [>] R35-1: **OI-239 BANNERED, not resolved** (this review). the stale `REVIEWS.md` fork under `docs/` (deleted, B830) now opens with a
  stale-fork warning naming the operative register and the 383-vs-20 window error. **Deletion was
  rejected on evidence**: the two files are *not* a clean prefix/suffix pair — they differ inside
  the shared range, so content may be unique. **Carried: reconcile the differences, then delete.**
- [x] R35-2: **DONE (B832 + B834).** Waves 3a/3b judged 183 + 135 arcs; **κ = 0.9305 then 0.9300** on
  a four-category block. Coverage **756 of 810 arc ids**. ~~R35-2: the third verdict wave — 229 arc ids were never assigned to any reader and 116 of~~
  them carry a `FINDINGS.md`** (B819). Coverage is 617/747; this closes most of the gap.
- [x] R35-3: **DONE (B832).** The 16-arc block drew 4 from each of PROVED/NEGATIVE/OPEN/RETRACTED and
  **spanning all four was verified BEFORE the run**, which is the requirement wave 2 violated. ~~R35-3: a calibration block exercising all four verdict categories, checked *before* the run~~
  (B817 §3 / `PRACTICES`). Wave 2's exercised two and licensed four; **2 of the 11 untested-category
  writes were wrong** (B818).
- [x] R35-4: **DONE (B831).** `B225` → `RETRACTED`, its claim line now carrying **both** the
  withdrawn half (the p=2 criterion was vacuous; the octahedral-parent question returns to OPEN) and
  the survivor (5 in conductor 40 = the golden branch point `x²=5`). `B58_sl4_tower_test` had **no
  verdict at all** — wave 2 skipped B58 as an ambiguous directory — and is now `RETRACTED` from its
  own correction header. Both read off the arcs, not invented; locked.
- [x] R35-5: **DONE (B842).** κ = **0.8732** on a 12-way judgement against B806's 0.45 keyword
  baseline; faces **166 → 673** records; **79 declined as `none`**, which is the design working. ~~R35-5 (carried, R34-7): face attachment — 573 arcs on no face, measured not automatable.~~
- [x] R35-6: **ALL DONE.** B685 → **B839** (`(2n)!` clears the non-3 denominator; arithmetic
  discharged, convention still cited). B731's `revival_score` → **B830**. The ~111 unregistered
  negatives → **B836** (167 routed) and **B841** (provenance set, 118/118 pointers resolve). ~~R35-6 (carried, R34-8): B685's normalisation; B731's stale `revival_score: 10`; the ~111~~
  unregistered negatives (B801); **the spectral paper, still finished and unshipped**.
- [x] R35-7: **CLOSED by B838 — tested and DECLINED with a computed reason**, not deferred a sixth
  time. Every distinctive K023–K025 term is either **ambient** (`forcing/forced` **41.9 %**, worse
  than the 13.8 % that killed B824) or **absent** (`held slot` **0.1 %**, one arc) — there is no
  middle, so a motif from the first is a catch-all and from the second matches nothing. The reason:
  **K023–K025 are retrospective SYNTHESES, not new topics** — a motif lexicon indexes topics, and a
  synthesis re-describes ones already indexed. B806's premise (a K-entry unrepresented in the
  lexicon is a gap) **is wrong for syntheses**. Original text follows:
  ~~**the lexicon's full re-grounding (B806)** remains open.~~ B825 closed the one *known*
  gap; the 18+1 motifs are still grounded in K001–K022 and unrevisited since 2026-07-01, and
  `BLIND_ARCS.md` says so in place so an empty `GAP` column is not read as a finished instrument.

- [x] R35-8: **DONE, and the finding it rested on was WRONG (B830).** The sweep ran. **`ROADMAP.md`
  is NOT a duplicate** — the root file is the phase ladder, `docs/ROADMAP.md` the tier map, sharing
  **zero** headings; Finding 7 above mislabelled it and the false banner has been removed, with
  reciprocal cross-references added. `CLAIMS.md ×3` is two legitimately paper-scoped inventories.
  **The true count of duplicated authoritative filenames is TWO, not four**: `REVIEWS.md` (verified
  subsumed — 0 unique headings — and **deleted**) and `PROGRESS_LOG.md` (recovered and gated, B827).
  **I generalised from a filename count without checking its composition — B819's own lesson,
  committed two arcs after writing it down.**

anchor-commit: `33a28541` (Review 35)

## Review 36 — my predictions failed 60 % of the time, in two opposite directions (anchor-commit: `a3ccd97d`)

Triggered at 20 merges. Twenty-one commits since Review 35, **twenty banked arcs (B827–B846)**.
Review 35 measured *where* my predictions fail. This window measures *how*, and the answer has a
sign.

### Finding 1 — 6 of 10 sealed predictions failed, and the misses point two ways

| arc | I predicted | outcome | |
|---|---|---|---|
| B821 | the meta-layer motif succeeds | **failed** at 46.2 % vs a 25 % ceiling | ❌ |
| B822 | *"14 stubs removed, leaving 8"* | exactly that | ✅ |
| B824 | succeeds; **criterion 3** is the danger | **failed**, and on **criterion 2** | ❌❌ |
| B825 | succeeds near **6–9 %** | **8.3 %** | ✅ |
| B830 | A1–A3 all hold | all three held | ✅ |
| B832 | κ **0.75–0.90, LOWER** than wave 2 | **0.9305** — indistinguishable | ❌ |
| B834 | (same prereg, replication) | **0.9300** | ❌ |
| B839 | confirmed via a **double** factorial | confirmed, but **(2n)!** — single | verdict ✅, mechanism ❌ |
| B841 | `fact_computed` true **≲ 35 %** | **70.7 %** | ❌ |
| B842 | κ **0.55–0.75** | **0.8732** | ❌ |

> **The two directions are clean. B821 and B824: I predicted MY OWN CONSTRUCTIONS would succeed, and
> the vacuity ceilings refused them. B832, B834, B841, B842: I predicted READER PANELS would perform
> WORSE than they did — four times consecutively.**

**Over-confident about instruments I build; under-confident about panels.** Four consecutive
underestimates of the panel is not noise, and it has a cost: **B842's gate was set at κ ≥ 0.60
because I expected 0.55–0.75.** A bar set from a bad prior is a bar set too low.

**The three right ones are the cheap ones** — B822 and B825 predicted the output of a computation I
had already diagnosed; B830 predicted three facts already implied by banked arcs. **Nothing I got
right required predicting how an instrument would behave.**

### Finding 2 — three more gates were fail-open by drift

| arc | gate | how it had stopped working |
|---|---|---|
| **B822** | `atlas-lexicon-current` | the ceiling was **self-referential** — the arc documenting it incremented the count it was fixing |
| **B827** | `log-changelog-paired` | it watched a file nobody wrote; **its timestamp froze, so it could never fail again** |
| **B844** | `review-actions` | the block regex stopped at the first continuation line — **reported 0 open items when there were 13** |

**All three were sound when written and were disarmed by a change elsewhere, with no signal.** The
2026-07-29 restart-resistance audit checked for gates that fail open when inputs go **missing**; none
of these did. **Their inputs went stale, moved, or grew a second line.**

> **A gate proves a property held at the moment it was written. Nothing keeps its input the same
> thing the work is going into.** The audit question is not *"does it pass?"* but **"could it still
> fail?"** — and it needs re-asking on a cadence, not once.

### Finding 3 — the machinery caught me six times, and once within two commits

`B833` was blocked from pushing until triaged. `B805`'s tripwire fired exactly as its message
predicted. Two `B819` tripwires fired on their own success. `B806`'s lexicon-size tripwire demanded
its numbers be re-derived and **they were stale**.

**And the sharpest: `B837`'s file-drawer lock caught ME creating a file-drawer entry — two commits
after I wrote it.** B841's `FINDINGS.md` never reached `main` because a shell `||` fallback
squash-merged the seal branch instead of the work branch, **and a squash-merge of the wrong branch
succeeds.**

> **This is the first time a lock here has caught a NEW instance of the defect it was written to
> describe, rather than an old one.**

### Finding 4 — two descriptions were carried for five reviews without anyone opening the directory

*"The spectral paper, still finished and unshipped."* **There is no spectral paper.** `papers/P5_monoid/`
holds **one 1745-byte outline**, and it is the *monoid* paper. I repeated the phrase ~6 times this
session; the review seat repeated a companion number (**"43 eigenvalues to r = 13.5"**) that belongs
to **cc3's B792, which is not in `main`** — main has **17, to r = 9.84**.

**Both errors have one shape: a description inherited and repeated without opening the tree it names.**
Corrected: **certified spectral results exist in `frontier/` (B794, B795, B797); a spectral paper does
not exist anywhere.**

**And checking found a real defect neither description implied:** `eigenvalues_final.json` carried
**6** of the **17** its own table certifies — a silent third-of-a-spectrum for any machine reader.
Completed in B846.

### Action items (Review 36)

- [>] R36-1 (carried to R37-1): **re-ask "could this gate still fail?" across all 19 gates.** Three were found fail-open
  by drift in this window alone, none by the standing audit. **This is the highest-value instrument
  task in the repository.**
- [>] R36-2 (carried to R37-4): **P5 Phase 2** — the table-first draft, carrying Phase 1's four reshaped claims and the
  **Q2 two-cell row** (`EVIDENCE` vs `HYPOTHESIS VERIFIED`), with Phase 3 pointed at that row.
- [>] R36-3 (carried to R37-5): **calibrate my priors on panels** — four consecutive underestimates set B842's gate too
  low. Future panel gates should be set from the **measured** κ history (0.9312 / 0.9305 / 0.9300 /
  0.8732), not from intuition.
- [>] R36-4 (carried from R34-5): **wave 1's own re-audit** — the sampler exists and wave 2 used it;
  wave 1 was never re-audited.
- [>] R36-5 (carried, R32-9b / R32-12b): the law-harvest over 105 unread candidates; the 65
  BOTH-LITERAL vacuity triage. **Real work nobody has run.**
- [>] R36-6 (carried): the **166 pre-existing face attachments** want a second panel before relabel
  (B296/B523 look wrong); **B590's m=3 sealing** returns with a working polish; the **49 `false`**
  provenance flags.
- [>] R36-7 (carried, owner/external): the specialist pass and the L95 prereg.

anchor-commit: `a3ccd97d` (Review 36)

---

## Review 37 — 2026-08-03 (merges 1–46 from Review 36; the SM-structure / First-Measurement window)

anchor-commit: `700eb5f6` (Review 37)

1. **Suite:** green — **3377 passed, 0 failed, 35 skipped** (53:04), the dedicated Review-37 run at the anchor.
2. **Gates:** 19/19 green at review time and at every push in the window (three pushes tonight,
   pre-push hook green each time).
3. **Atlas:** regenerated and fresh at review time (797 arc dirs).
4. **Promotion-candidacy sweep (§5.1).** The window banked **B848–B877** (46 merges; 26 PROVED,
   3 banked NEGATIVE). The mathematics-lane candidates that meet the §5 bars on their face
   (exact or certified, locked, scrutinized) — **listed for the promotion audit, not promoted
   here**:
   - **The First Measurement Theorem** (B866+B872+B874+B875+B877): the flagship candidate — a
     TWO-SEAT theorem, every clause exact, no floating point; clauses A–E each independently
     verified on this seat's build. The strongest promotion candidate the mathematics lane has
     ever had.
   - **The termination theorem** (B863): the SM as the terminal registerable algebra.
   - **The registerability keystone** (B871): the cascade's gate ⟺ existence of a B599-legal
     chirality measurement; exact integers, both failure witnesses explicit.
   - **The lift-obstruction theorem** (B870): H²(π₁(m004); A) = 0 for every A; the sister's
     ℤ/5 at p = 5. Two-line proof, exact.
   - **Gate P5 / winner-safety** (B873): citation-free above the winner line; the A₁-cap
     theorem (156/60/20); SU(3)₉ decided.
   - **The measurement ladder** (B874): the two-value cliff; Cent(C) = su(2,1) ⊕ C exact.
   - **The false-positive control** (B869): eligibility 21/31; the Sym² negative control.
   - **The ℤ₆ global form** (B862) and **the anomaly ledger** (B864).
   - Early-window arcs (B848–B858) defer to the audit lane for individual adjudication.
   The audit lane (R37-2 below) should process these through the §5 gates one by one, logged.
5. **Framing/stale-leads:** framing gate green repo-wide. Scoped stale-check on `OPEN_LEADS`
   rows adjacent to this window's results: the long-standing OPEN rows (L5/L6/L7, L25/L26
   prior-art passes) belong to other subsystems and are not contradicted; no stale rows
   created by this window were found. The full-catalog audit remains a carried item.
6. **Defects found BY this review:**
   - **B877's `arc_verdict.json` was missing** — the banking chain died at a failing lock
     before the verdict step, and the successful retry skipped it. Restored during this
     review with a process note in the verdict. Lesson (recurring shape): a multi-step
     banking chain that fails mid-way and is retried must re-run ALL steps, not resume from
     the failure point by memory. The gate suite did not catch a missing verdict file —
     candidate new gate: every `frontier/B*/FINDINGS.md` must have a sibling
     `arc_verdict.json` (add to R37-1's could-it-still-fail pass).

### Window highlights (for the record, three lines)

The referee queue G1–G7 closed and the selection spine reached **zero load-bearing imports**
(B868–B873). The charge-measurement/triality story became a **two-seat theorem** (B875/B877),
and **THE DESCENT** (B876) landed both halves: each breaking's matter = exactly one SM
generation's multiplet pattern; the triple does not survive within a breaking — the S₃ lives
across the three breakings. Three draft errors were caught by the discipline itself (the
compact-u(1) claim by a commit-gating lock; the projector trap by the tiling run; the
per-sector grading by non-clustering charges) — all recorded in their arcs.

### Action items (Review 37)

- [>] R37-1 (carries R36-1): carried to R43-11 — the gate set has since grown to 26; the
  re-ask runs against the current set. FINDINGS ⟹ sibling arc_verdict.json is now partially
  covered by the wellformed-record lock (it rejected an out-of-vocabulary verdict this window).
- [x] R37-2: RESOLVED BY SUPERSESSION — the promotion surface was rebuilt after the wall
  re-sort (B1013) as THE_CLAIM's graded table (B1014, updated B1017/B1025/B1030), and the
  measurement-theorem thread promoted through it (the second measurement theorem verified
  end-to-end, B892; the crossing machinery B1015–B1027 replaced the R37-era candidate list).
  Review 43 §6 ran the current sweep against that surface.
- [>] R37-3: carried to R43-12 — the solo seat's queue #1 (the second measurement theorem)
  was verified and banked (B892); the residue (O3 across-breakings; descent stage 2; the exact
  ℚ(ρ) pass + levi2.py manifest) is re-homed there for verify-what-landed triage.
- [>] R37-4 (carried R36-2): P5_monoid Phase 2 (the paper; unrelated to gate P5).
- [>] R37-5 (carried R36-3): panel priors from measured κ history.
- [>] R37-6 (carried R36-4): wave 1's own re-audit — carried because the wave-1 dataset's re-audit needs the λ₂ certification (cc3, in flight) as its comparison anchor; runs when λ₂ lands.
- [>] R37-7 (carried R36-5): the law-harvest over 105 unread candidates; the 65 BOTH-LITERAL
  vacuity triage.
- [>] R37-8 (carried R36-6): the 166 face attachments second panel; B590's m=3 sealing;
  the 49 `false` provenance flags.
- [>] R37-9 (carried R36-7, owner/external): the specialist pass and the L95 prereg.


## Review 38 — 2026-08-05 (merges 1–30 from Review 37; the meditation / capstone / flavor window)

anchor-commit: `f0450d71` (Review 38)

1. **Suite:** green after review fixes — the dedicated complete run gave **3499 passed, 5 failed, 35 skipped** (58:53); all five failures were HYGIENE locks tripped by this window's commits (one negative-routing row owed for B899; four path/surface scans on files from the window incl. the cc3 selection-cochain packet and a URL-shaped false positive); every offender fixed at review, all affected locks rerun green (15/15). An earlier fail-fast attempt aborted at the routing failure and an even earlier run stalled under parallel-job contention — reviews should run the suite quiet and complete.
2. **Gates:** 19/19 green at review time and at every push in the window; the pre-push hook
   caught two real violations mid-window (an attribution token in a committed script path;
   an unresolved path citation from a sealed prereg) — both fixed at the push, neither
   reached a remote.
3. **Atlas:** regenerated at every bank; the lexicon triage gained one honest `GAP` row
   (B899 — leakage/deviation magnitudes and root-spacing geometry await a motif).
4. **Promotion-candidacy sweep (§5.1).** The window banked **B890–B906** plus the P69
   promotion and two sealed preregs (B897, B907). Verdicts: 15 PROVED, 1 NEGATIVE (B899,
   routed into the kill graph at this review), 2 sealed-cells-decided (B890/B891 DISTINCT,
   B897 outcome A). Candidates meeting the §5 bars, listed for the promotion gates:
   - **B904** — the build IS M(𝕆,ℂ) by explicit exact isomorphism (0/3003; det φ = −2/3).
     The strongest candidate; would upgrade P69's naming clause to a theorem citation.
   - **B892+B893** — the Second Measurement Theorem with its Galois-uniform complex wall
     (two-seat; the solo seal met by the independent bank).
   - **B894+B898** — the four-column concordance (θ-parity / torsion sign / exact
     ad-spectrum type / resolvent 77), every column banked, the census float-free.
   - **B902** — vacuum ⊕ charge = the split algebra (exact ζ₆-line certificates).
   - **B897** — the sealed generation-shaped verdict (outcome A at two primes; the
     mechanism fence pre-stated and standing).
5. **Framing sweep:** clean. B897's "generation-shaped"/"lepton-pattern" vocabulary is
   defined inside its sealed prereg with the fence in the same file; B906's I = −1 is
   structure-sign only, computed blind; Gate 5 untouched across the window. Stale-leads
   check: no OPEN_LEADS row resolved-but-unmarked; the masterplan register (v2–v4) held
   the queue with nothing orphaned — the register discipline (owner directive this window)
   caught three would-have-been losses (the unread z6d run, the unshipped cubic27.json,
   this ledger's own LATEST lag).
6. **Process findings of the window:** (a) the verdict vocabulary is enforced by lock —
   an invented "COMPUTED" verdict was caught by the wellformedness suite and corrected to
   house vocabulary; (b) two infrastructure bugs were caught by verify-don't-trust applied
   to our own tooling (the B902 certificate save-path shadowing; the B904 unnormalized
   tensor store that silently dropped a bracket slot); (c) the two-seat protocol produced
   its strongest event yet — a sealed prediction (solo §XXXVII) met by an independently
   banked computation (B893) committed before the seal arrived; (d) the first suite run of
   this review stalled from job contention and was rerun — reviews should run the suite
   on a quiet machine.
7. **State at close:** the executable queue is empty except the two sealed/registered next
   cells (B907 the real-form selector — prereg sealed and committed pre-compute; the
   I-exactness pin). Standing: the two papers, λ₂ (cc3, external), N2/N4 remainders,
   FA3 and the grid coordinates (solo side). The window's shape: the meditation
   computations (M1–M8) all landed, the Barton–Sudbery naming became a theorem, the
   Kim-school divide is documented with citations, and the flavor arc opened the value
   layer with I = −1 at two primes.


### Protocol amendment (2026-08-05, owner audit): two items added to every review's checklist
7. **Terminology sweep**: TERMINOLOGY.md must gain entries for every load-bearing term the
   window coined (checked against the window's CHANGELOG headlines); a review that adds no
   entries must state "no new vocabulary" explicitly.
8. **Hint-ledger sweep**: registered observations/fenced patterns living only in masterplan
   notes or FINDINGS asides get HINT_LEDGER rows (the dual-protocol rule: hints recorded
   before judging). Mid-window phase-boundary events (a crossing, a retraction of a pillar,
   a real-form selection) additionally trigger an immediate README/views mid-window update —
   the views-fresh gate guarantees review-cadence freshness only, and phase boundaries must
   not wait for the counter.

## Review 39 — 2026-08-05 (merges 1–24 from Review 38; the register/crossing/value-layer window)

anchor-commit: `2efcf295` (Review 39)

1. **Suite:** green after review fixes — the dedicated complete run: **3539 passed, 3 failed, 35 skipped** (1:16:54, sharing the machine with the cpen leg); the three failures were window hygiene (one carried review item missing its WHY; absolute machine paths in three multiagent-round scripts that the mid-window scrubs missed), all fixed at review with the affected locks rerun green (14/14). The window also banked B919 and the cc3 loss-audit round-1 repairs between the draft and the close — the report covers through `7a4447d7`.
2. **Gates:** 19/19 green at review time; the pre-push hook caught four real violations
   mid-window (two attribution tokens in agent artifacts, one knowledge-index drift, one
   LAW_MAP word-boundary miss) — all fixed at the push, none reached a remote.
3. **Atlas + views:** regenerated at every bank; README + all seven navigation views got a
   MID-WINDOW post-crossing update (the phase-boundary rule born in this window, applied
   the day it was written).
4. **Promotion-candidacy sweep.** The window banked B907–B918 + the ROADMAP REGISTER +
   two sealed preregs decided (B912 outcome B; B915 MISS) + P70 promoted (R38-1).
   Candidates for the §5 gates, one per pass: **B908** (I = −1 exact, the Leibniz sign),
   **B916+B918** (unimodularity + the twist-norm law + One-Class + observer's place — the
   value layer's theorem cluster), **B912** (the signature split), **B914** (the one-number
   table), plus the R38 leftovers (SMT; concordance; annihilation; generation-shape with
   its Chat-1 scope addendum).
5. **Terminology sweep (protocol item 7):** entries added this review — the One-Class
   theorem; the observer's place. (The mid-window pass had already added the campaign's
   six core entries.)
6. **Hint sweep (protocol item 8):** row 10 (the split-pattern hint) RESOLVED YES by B918
   and marked; row 11 added (the uninterpreted V-residues). Row 9 (√T regime) stands
   parked behind its seal requirement.
7. **Framing sweep:** Gate 5's door was opened ONCE, under seal, per the locked R4
   protocol, and reported faithfully (a 16σ MISS); no physics identification entered any
   ledger; the fenced readings (Lorentzian quark cones; the observer's place) stay fenced.
   The seal-discipline scoreboard for the window: two sealed priors decided — one lost
   (B912), one WON (B915, the first) — both directions now live-verified.
8. **Process findings:** (a) the multiagent register loop (3 rounds, 7 agents) produced
   five banked theorems with every delivery re-verified at banking — including one agent
   catching the dispatcher's own wrong triple; (b) the loss scans (laws; rooms) found and
   repaired real burial (LAW_MAP §F's 22 rows; S073/K026/philosophy-13); the rooms have
   no freshness gate BY DESIGN — this review's answer to the checklist question: keep it
   a checklist question; (c) two seats ran the same chain independently and their one
   disagreement resolved into a theorem (the twist-norm law) — the two-bench design is
   producing mathematics, not just verification.
9. **State at close:** in flight — cpen (→B909, which owes the LAW_MAP §F pending row's
   locks), λ₂ (cc3). Sealed next: R4b (joint, gated on B909). Registered: R-EMB, R-INV,
   V-L2 remainder, V-L4, the D₂ block question. Parked owner-gated: H1/H3/H5.


### Protocol amendment (2026-08-06, from B926's autopsy): THE HEMISPHERE CHECK
9. Every prereg that consumes banked structure must TYPE each consumed piece by its owning
   hemisphere (measurement-side: the compact chain, the boundary traces, the torus, the
   twist; matter-side: the noncompact walls, the 27's branchings, dynamics-shaped
   mechanisms). A cross-hemisphere graft must cite a banked license for the transfer or
   the prereg must not seal. (Both dead crossings were unlicensed grafts; both banked
   doctrines had said so in advance — this question makes that knowledge enforceable.)


## Review 40 — 2026-08-07 (merges 1–29 from Review 39; the crossings / question-wave / precedent-number window)

anchor-commit: `a5299faa` (Review 40)

1. **Suite:** the dedicated complete run — **3594 passed, 3 failed, 35 skipped**
   (1:26:27). Unlike Review 39's window-hygiene failures, **all three were real
   discipline failures, and all three were in locks whose whole purpose is to stop
   results going quiet**: (a) `test_b833_negative_routing` — B935, a NEGATIVE-verdict
   arc, was absent from the kill graph, i.e. the B801/B833/B836 backlog had rebuilt by
   exactly one; (b) `test_b837_file_drawer` — B913 was a sealed, ledgered prereg with no
   report; (c) `test_no_hardcoded_paths` — an absolute machine path in
   `docs/progress/REVIEWS.md`, *inside the sentence describing Review 39's own path
   scrub* (the fix necessarily edited archived review text in place — the narrow exception
   the path lock forces on an otherwise append-only file). All fixed at review, affected
   locks rerun green (33/33). **Reading: the
   anti-burial locks are load-bearing and they are earning their keep — this is the
   first window where the suite caught substantive discipline drift rather than
   cosmetics.**
2. **Gates:** 18/18 green at close. One caught a real thing during the review itself:
   `arc-verdicts` refused B913's disposition record when it was filed as `FINDINGS.md`,
   which forced the right question — a design-only cell asserts no proposition, so it
   takes no entry in the `PROVED / NEGATIVE / OPEN / RETRACTED` vocabulary. Filed as
   `VERDICT.md` instead. **Stretching a verdict label to cover a design decision would
   have been exactly the vocabulary drift the wave-1 lock exists to catch** (and which
   this seat committed once already this campaign, with the invented label "COMPUTED").
   **A second gate fired on this reviewer during the review itself**: correcting item 7(b)'s
   mis-naming, I edited an already-committed PROGRESS_LOG entry in place, and `append-only`
   refused it. That is the correct refusal — the log is append-only by governance,
   corrections are appended and never retroactive. The B941 entry therefore **stays as
   written**, with the mis-naming visible, and a following entry corrects it. A record you
   can edit is not a record.
3. **Atlas + views:** regenerated at every bank; lexicon current; BLIND_ARCS triage kept
   up (B899, B935 as GAP).
4. **Promotion-candidacy sweep.** The window banked B909, B914–B941 — the three
   crossings, the D₂ decode, the question wave, the end-to-end chain, and two precedent
   numbers. Candidates for the §5 gates, one per pass: **B928** (the D₂ characterization
   — the Klein 2-torsion and the hierarchy's carrier), **B936** (the H¹ classification +
   the value-invisibility theorem), **B931/B937** (the observer-place law; K monogenic),
   **B941** (the branch-symmetric ratio law). Carried from R39: B908, B916+B918, B912,
   B914. Nothing was promoted this window — correctly; the crossing arcs are negatives
   and the value layer is frame-relative.
5. **Terminology sweep (protocol item 7):** banked mid-window (`49b2b4e0`) — entries for
   value-invisibility, the hemisphere check, the three crossings.
6. **Hint sweep (protocol item 8):** row 13 added (the level song's flip-mass table); row
   14 added and immediately *partially resolved* by B937 (the golden field does not
   enter — 5 is a residue characteristic; the open question is the **exponent** 12).
   **Row 14 then caught a live error in this same window — see item 7.**
7. **Framing sweep — two findings, one of them the most important item in this review.**

   **(a) The priority-language asymmetry.** B940's preregistration invented the **O3
   gate**: *no banked sentence may contain the word "first" until the prior-art sweep
   reaches MathSciNet/zbMATH grade.* The gate worked exactly as designed — the panel
   reached zbMATH, OpenAlex full-text and citation graph, arXiv, Semantic Scholar,
   INSPIRE, and read Bär 2000's complete 59-work citing set individually, but
   **MathSciNet was behind an auth wall**, so the standard is half met and **the gate
   stayed shut**: no priority sentence appears anywhere in B940, and a lock enforces it.
   **But the gate was applied prospectively only.** Earlier in this same window, B922
   banked *"the first 25-digit Maass eigenvalue on any hyperbolic 3-manifold"* — an
   unqualified priority sentence, in its FINDINGS title and its arc verdict, resting on a
   sweep of unrecorded depth; and B933's commit message called the Dirac probe *"a first
   on H³"*. **A gate that binds only future arcs is not a standard, it is a mood.** The
   equivalent adversarial panel has been dispatched for the Maass claim, with the same
   mandate (try hard to FIND prior art; a citation is the more valuable result) and the
   same three-part question — has anyone computed Maass eigenvalues on hyperbolic
   3-manifolds, *to what precision*, and specifically on m004 — plus an explicit verdict
   on the repo's own asserted "~10 digit" precedent. **Until it lands, B922's sentence is
   flagged, not defended.**

   **(b) A refuted reading crept back in, and the hint ledger caught it.** B941's first
   draft named the denominator 5¹² *"the golden power"* — but B937 had already decided
   the golden field does not enter, four independent ways; 5 is a residue characteristic.
   Corrected everywhere, with the amendment kept **on** the record rather than silently
   edited, because the failure mode deserves a name: **a suggestive prime acquires a
   story the moment it is named, and this story had already been refuted.** The
   mathematics was untouched.

   **(c) Gate 5's door** was opened three times this window, each under seal, each
   reported faithfully: B915 (MISS, 16σ), B925 (OUTCOME B by the chain's own algebra),
   B929 (HIT-SHAPE, wrong magnitude 5–9×). No physics identification entered any ledger.
   The owner's late-window directive **sharpened** the protocol — future crossings must
   be phrased at the branch-symmetric, ratio-only layer — and the non-weakening clause is
   untouched.
8. **Process findings.** (a) **The seal is doing real work, and this window proved it
   twice over.** B940's P3 control showed that at three decoy positions the two-Y
   reproducibility bar *passed on pure instrument determinism* — a conjunction criterion
   certified a real eigenvalue where a single-bar criterion would have certified noise.
   Banked as a method law: **a reproducibility bar measures the instrument's determinism,
   not the object's spectrum.** (b) **Agents self-reporting their own failures** continued
   (B936's agent sealed itself and reported its own miss; B935's abort *was* the finding —
   rank 2, not a bug), but positivity was assumed a **third** time this week, which is now
   a pattern rather than an incident. (c) **The infrastructure interruption** (auth loss
   killing five question-wave agents) cost no work — three partial artifacts were
   recovered from disk and two lanes relaunched — and a 93-CPU-hour orphan process from
   five days earlier was found and killed. Process hygiene is now on the resume checklist.
   (d) The owner's two framing interventions this window (**"we're not hunting values but
   ratios"**, and **"all branches computed together"**) each turned out to describe what
   the object had already been saying: every clean banked law was already branch-symmetric,
   and the first ratio computed under the new framing made the observer's prime cancel.
9. **State at close:** in flight — the B922 Maass prior-art panel; λ₂'s parent (cc3);
   L-TAU2, L-PI7. Owed: **L113** (the BC/CMR falsifier — the executioner scheduled and
   still owed), the four papers (structure, Maass, value-layer, methodology). Registered:
   the branch-symmetric phrasing requirement; B913's two deferred magnitude candidates,
   now runnable post-R4 as their own sealed cells.

---

## Review 41 — 2026-08-09 (merges 22–42 from Review 40; the first review under the extended protocol)

anchor-commit: ba43478a706a7f2d7bc55fd5a472d95a4328c8a1

**The first review to run step 7 — the document-currency reading — added the same day by B988 at the
owner's direction. It found two gate bugs and re-graded a ladder rung.**

1. **Suite.** Last full run **3847 passed / 35 skipped / 1 failed** (56 min). The single failure was
   `test_b833_negative_routing` — **B986 (NEGATIVE) unrouted in the kill graph**, i.e. the gate
   working. Routed; verified by a targeted 146-test run over everything touching this window. **A
   full green re-run is owed and is recorded as this review's one outstanding item.**
2. **Gates.** **25/25 green**, including three added this window (`lawmap-scope`,
   `retraction-sweep`, `representation-sweep`) and one added today (`doc-currency`).
3. **Atlas.** Regenerated and fresh; forcing graph rebuilt after the `FINDINGS.md` glob fix.
4. **Promotion candidacy.** No new candidates: this window's arcs are governance instruments
   (B982–B984, B988), verifications of another seat (B985), method negatives (B986), and scope
   corrections (B979–B981, B987). **Nothing meets the §5 bars, and nothing was proposed for
   `CLAIMS.md`.** Gate 5 untouched throughout.
5. **Framing / stale leads.** Framing gate green. **43 leads triaged with cc3** (29 STALE-CLOSED
   with quoted sentence + path, 2 STALE-PREMISE, 12 LIVE); **six OVER-WIDE closures given scope
   notes**, **L77 withdrawn**, **L73 and L98 held out of any closed count**. **L145** registered —
   the kill graph's revival structure (231 hatches, 220 scores, **167 UNTRIAGED**) that no register
   indexes.

### 7a — document currency, mechanical (output pasted per protocol)

    doc-currency: 4 DECLARED DEBTS (visible, never silent) --
      CLAIMS.md                       B854 vs B988 (lag 134)  declared 2026-08-09
      docs/GUT_REQUIREMENTS_LEDGER.md B952 vs B988 (lag  36)  declared 2026-08-09
      docs/THEOREM_LEDGER.md          B920 vs B988 (lag  68)  declared 2026-08-09
      docs/TOOLBOX.md                 B370 vs B988 (lag 618)  declared 2026-08-09
    doc-currency: ok (15 living documents current)

**All four debts are one review old — none escalates yet.** `TOOLBOX.md` at **618 arcs** is the
highest-priority debt on the board, because the pre-compute protocol requires reading the toolset
before any important probe.

**BUG FOUND AND FIXED (B989):** `docs/PRACTICES.md` reported as **frozen** — it was not. It
*documents* the `<!-- doc-currency: frozen -->` marker inside a code span, and the regex matched the
documentation. **A document explaining the opt-out had opted itself out.** Detection tightened to
line-initial. **This is the same mention-vs-use failure that fired `retraction-sweep` hours earlier
on B983's own error table — the class appeared in two different gates on one day.**

### 7b — the seven rooms

| room | finding |
|---|---|
| **claims** | `CLAIMS.md` cites 113 arc references; **none is superseded or retracted**. Clean |
| **the chain** | `THE_FRAMEWORK.md` assembled this window on the mature corpus; `ROADMAP_TOE.md` **superseded** with the arcs that dated it named. The chain is followable end to end |
| **the negatives** | `THE_LADDER.md` live, 32 rungs. **Two re-grades this review — see 7c** |
| **method** | `WORKING_RULES` §0 now binds `COMPUTE_THE_PROGRAM`, `THE_LADDER`, `THE_FRAMEWORK`, `THE_CAMPAIGN`; `PRACTICES` carries `doc-currency`; `BANKING_PROTOCOL` written. **These now describe how we actually work** |
| **speculation & philosophy** | **Firewall one-way holds.** CLAIMS.md's references to `speculations/`/`philosophy/` are **directional** (*"the firewalled physics readings"*), pointing at the rooms, not importing from them |
| **interpretation & easy-read** | `CAMPAIGN_STATUS` LATEST current; `INDEX` current. **A new reader can reconstruct the window** |
| **logs** | **B979–B988 present in CHANGELOG and PROGRESS_LOG, 10/10.** No shadow-file recurrence |

### 7c — the named chain, and a measurement artefact worth more than the check

Eleven of thirteen waypoints well covered. **Two corrections:**

- **X31 Markov blanket — still 0 arcs**, but a naive grep now returns **2**: **B984 and B988, the
  arcs that record its absence**. **Registering a gap creates hits for the gap**, so the coverage
  measure **self-inflates**. Annotated in the ladder so a future review does not read it as covered.
  Its conflation hazard with **Markov *triples*** stands.
- **X32 feedback — RE-GRADED, it was never blind.** **B20/B37** computed it: *"the trace map has
  **invariant-memory and feedback** but **never reads its invariant**, failing the operational
  self-model criterion."* The object **has** feedback; what it lacks is **self-modelling**. A result
  with a mechanism, not an absence. **The review found this by reading, which is the point of 7b.**

### 7d — the standard

**Asserted, with one named blocker.** A reader can follow philosophy → aAbB (A1–A7) → the object and
its two ends → class, sisters, both rows → the algebra → the cascade → symmetry breaking and the
gauge groups, and reach the current state without being misled — **except** through the four
declared debts, `TOOLBOX.md` foremost. Those are visible, dated, and printed on every gate run.

### This window's character

**Six instances of one error class** — declaring absent what was already banked (B950, B976, B974,
B979, B981) — **five caught by the owner and the sixth by the protocol** (X8, dissolved by P3 in one
query). **Two methods died to their own controls** (B986 this seat's, cc3's selector reading), both
recorded with the attractive half beside its refutation. And **two gates were found wrong from
inside**: B982's exemption provenance, and this review's false freeze.

**cc3's finding governs the window: our instruments hold objects, and relations fall through them.**

**Next review due after 20 merges from this anchor.**


---

# Review 42 — 2026-08-09 (21 merges from `ba43478a`: the instruments window, and two absences the corpus refuted)

**1. Scope.** B989–B1008. The window's centre of gravity is **instruments, not the object**: no
claim about m004 moved, and two claims *about the programme's own machinery* were withdrawn or
superseded. Banked: the arb-Maass attempt (B1007, NEGATIVE), the atlas epoch finding (B1008,
PROVED), X11/X12 closed (B991/B992), the external-input census (B1000), **falsifier 2 fired**
(B1005), the first powered spectral null (B1006), and the golden's conductor-shadow uniqueness
(B997/B1002).

**2. Mechanical (7a — pasted, per B988, debts and ages included).**

    doc-currency: 4 DECLARED DEBTS (visible, never silent) --
      CLAIMS.md:                     B854  vs B1008 (lag 154) -- declared 2026-08-09 (B984)
      docs/GUT_REQUIREMENTS_LEDGER.md: B952 vs B1008 (lag  56) -- declared 2026-08-09 (B984)
      docs/THEOREM_LEDGER.md:        B1003 vs B1008 (lag   5) -- declared 2026-08-09 (B984)
      docs/TOOLBOX.md:                B370 vs B1008 (lag 638) -- declared 2026-08-09 (B984)
    doc-currency: ok (15 living documents current)
    relay-debt: 8 banked, 0 declined, 18 open; 7 STALE DEBT(S) escalated by name
    suite: 3864 passed, 0 failed, 35 skipped (54:43).  gates: 26/26.

**TOOLBOX.md at lag 638 is the oldest debt on the board and is now TWO reviews old** — B984 declared
it, Review 41 carried it, this review carries it again. **The owner's own protocol says read the
toolset before any important probe**, so a stale toolbox is upstream of every cell. **Escalated by
name, as the protocol requires; it does not survive a third review undeclared.**

**3. THE WINDOW'S GOVERNING FINDING: two locks were red at HEAD, and nobody knew.**

`test_b833` (negative routing) and `test_b806` (lexicon concentration) were **both failing before
this window's work began** — verified by reconstructing the test's inputs at `HEAD` rather than
assumed. **So the previously banked arc shipped with a red suite.** Four consecutive arcs (B995,
B996, B1005, B1006) each banked a NEGATIVE **without routing it**, rebuilding exactly the backlog
B836 cleared and the lock's own docstring predicted.

**The mechanism is not neglect — it is that the full suite takes ~55 minutes and had not been run
to completion in the window.** Gates are fast and were green throughout; **gates do not cover what
the locks cover.** *Action: the banking checklist's "suite green" row is only discharged by a
completed run, and a partial run is not a run.*

**4. THE NEGATIVES ROOM (7b) — two BLIND rungs had computed arcs behind them.**

The ladder's own definition: BLIND = *"never asked. No arc addresses it."* Both had been asked.

- **X1 — RE-GRADED SPLIT.** **B725 is cited in X1's own evidence column** and returns *"FORM forced
  (+ the quadratic explained), CONTENT open"*, with the arc itself writing *"Not 'we derived the
  Born rule.'"* **The rung read "never asked" while citing an arc that asked.** Born → **OPEN**;
  Hilbert space and superposition → stay **BLIND**.
- **X2 — RE-GRADED SPLIT, and the sharper defect.** **B559 is a dedicated arc** — `fig8_vs_btz.py`,
  three locked tests — computing *"the object's chain is **CRITICAL — log-law entanglement, NOT
  area-law**"* and *"the black-hole area-law signature is **ABSENT**"*, against a disorder control
  that **does** show area-law. **It was cited NOWHERE — not in the ladder, not in `LAW_MAP.md`.**
  Area-law entropy → **OPEN**; **AdS/holography stays BLIND**, since B559 probes the object's
  *chain*, not m004's geometry. **That scope limit is why this is not BOUNDED.**

**This is the window's failure mode in a second dress.** B1007 rebuilt an instrument that existed;
the ladder asserted absences the corpus refutes. **Both are the same error — an unchecked belief
about what we lack** — and it is why the owner's standing instruction (*"anything you say we don't
have… is either in repo, or needs to be figured out"*) is now the operative rule.

**5. Corrections this window, each with a receipt.** B1007 withdrew its own cost claim (**B798
stands in full — it named arb, and the error was varying `dps` at fixed mode count when B798's model
is cubic in modes**); L147 corrected (**the 25-digit instrument is on main**, `branch_cell9_rung1_v2.py`,
carrying B922's seal hash — not off-bench); B1008 superseded B806's 93.3% **without bumping a
threshold**, replacing an aggregate floor with epoch and density locks that can fail;
`SM_SPECIFICATION_LEDGER` updated for B992/B1000/B1005; B1006's cell D duplication recorded in-arc.

**6. Method room (7b).** `PRACTICES.md` gains **"read the code before rebuilding it"** (nine
instances in one session). `COMPUTE_THE_PROGRAM.md` P2 gains the **atlas epoch-blindness caveat**
and P3 a **fifth surface — the code and the FINDINGS body**, because P3 *ran* on B1006 and still
missed prior art by reading claim lines.

**7. The named chain (7c).** Unchanged and re-checked: **Markov blanket 0 arcs** (conflation hazard
with the Markov *cubic* re-verified this window — `test_b825_markov_motif` is the cubic, not the
blanket); **feedback** stays re-graded per Review 41. **New thin link recorded: the atlas itself.**
B1008 measured its reliability as **epoch-dependent and weakest where the programme now is** — 14/14
of the recent corpus's concepts have no word in it — so **`query.py card` is not a reliable
"has this been walked?" oracle for cascade/value-layer topics.** Registered **L148**.

**8. A CHANNEL WITH NO GATE — raised here, owed next.** The programme is about to switch seats
(Fable, for verification). Three channels carry context across such a switch: **the repo** (gated by
`doc-currency`), **project memory** (the agent's per-project memory directory — project-scoped, therefore
**model-independent**, and the one a new seat inherits), and **the conversation** (dies at session
end). **Memory was 51 arcs stale** — last write 2026-08-05, newest arc referenced **B921**, corpus
at **B1008** — and **nothing measures it.** The repo has `doc-currency` for documents and
`relay-debt` for relays; **the channel that actually carries across a model switch has no
equivalent.** *Recommended: a memory-currency check of the same shape. Not built in this review —
registered so it is not lost.*

**9. The standard (7d).** *Can a reader arrive at the current state without being misled?* **Yes for
the object, with one qualification now fixed and one owed.** Fixed: the ladder no longer asserts two
absences the corpus refutes. **Owed: `TOOLBOX.md` at lag 638**, which the protocol says is read
before every probe. **This review does not assert the standard is met for `TOOLBOX.md`, and names it
as the block** — the clause B988 added exactly so a review cannot pass silently over a stale room.

**Next review due after 20 merges from this anchor.**

anchor-commit: `ed6ea610def1bcf870811e05531268d0c1b867b1`

## Review 43 — 2026-08-11 (merges 1–24 from Review 42; the switch-verification / fourth-crossing / WHY-campaign window)

**1. The loop (Review 42's owed items).**
- [x] **Memory-currency** (R42 §8, the channel with no gate): RUN AND FIXED this window — project
  memory refreshed over B1009–B1030 (new window file; the model-switch file updated), the index
  compacted 20.8 → 9.1 KB, and the practice is now standing: **memory refresh at every decadal
  review**. The gate-shaped check remains unbuilt (accepted: the review loop IS the check).
- [x] **L148** (atlas lexicon epoch-blind): WORKED ON MAIN — the refresh FAILED its own sealed
  criteria (B821), the gate was redesigned from threshold to **triage registry** (B822–B823), the
  last known gap closed (B824/B825), and `atlas-lexicon-current` gates every push since. The
  lead's registered either/or (re-ground vs declare-historical) resolved into the third thing the
  arcs discovered: **per-arc judgement, no aggregate threshold**.
- [>] **TOOLBOX.md** (lag 638 → 660, two reviews named): CARRIED as R43-1. Declared debt (B984)
  stands visible; this review, like the last, **does not assert the reader-standard is met for
  TOOLBOX.md**.

**1b. The branch inventory (B763 rule).** `git branch -r --no-merged` on both remotes returns
exactly two refs, mirrored: **the relay seat's audit branch** (LIVE — integrate-don't-merge by
standing rule; its window handoff is digested, its remaining items are R43-4/R43-5/R43-10) and
**the cloud audit seat's branch** (LIVE — refresh bands in flight; digestion owed at completion,
R43-9). No stale refs; no unregistered frozen records; local = `main` only. Nothing
unclassified — no blocker.

**2. Declared modulus.** Window = `ed6ea610` → `25e08497`, 24 merges, arcs B1009–B1030. Every
arc in the window was authored and banked by this seat in-session (read in full by
construction); the incoming-material exceptions (cc3's window handoff, the price-lock, chat1's
McKay derivation) were verified by recomputation where adopted (B1011, B1030) and recorded
PENDING where not. Locks: the full suite ran to completion four times in-window (parallel,
3918 → 3938 passing; ~22–32 min each); **the serial certificate was not re-run this window** —
declared, and queued as R43-2 under the arbiter rule. Gates ran at every bank and every push.

**3. Advancement.** LAW_MAP this window: **the κ-unification row RESTORED** (B1010 — a
consolidation LOSS repaired, the owner's suspicion confirmed); **the McKay tensor law** (B1011,
THEOREM — ρ₆ ≅ (χ⊗V₂(2I)) ⊕ (V₂(2T)⊗V₂(2I)), 63/63 exact); **one grammar, one door** (B1019);
**frame bits d = 2** (B1024, PROVISIONAL — the banner is the honest grade, discharge = R43-4);
**the phase exclusion** (B1027, the walls' first sealed powered crossing-death); **the
value-kernel** (B1029, SCOPE-fenced). Stuck longest and named: **L150** (tone↔Hermitian
junction) and **L154** (the σ identification, re-posed with the defining-equations clause,
unrun — R43-5). Status-vs-evidence: nothing found exceeding its banked evidence this pass — and
the window built a new instrument for exactly that question: **B1028's walk machine-checks the
discriminating phrase of every cited row at run time**.

**4. Error-class recurrence.** Four disclosed instances, **all four caught by standing rules
already on the books** — the taxonomy's best window yet:
- the out-of-vocabulary verdict word (`POSITIVE`) — caught by the B817/B818 sealed-vocabulary
  locks pre-suite; content fixed to `PROVED`, locks untouched;
- a bare-literal lock assertion — **E2 recurrence** (cc's own instance #2, added to the ledger),
  caught by the `test-vacuity` gate pre-push;
- B1029's first compute printing "EMPTY / blocked" — an **E19-shape** (a negative asserted
  without computing its discriminating fact), self-caught by running the sealed pricing
  machinery; the correction is recorded in-arc and in the git history;
- the audit seat's price_lock item 1 — an **E2 refinement now in the ledger**: a vacuity control
  that perturbs a substitute exercises the frame, not the instance (B1030; repair relayed).
**One NEW class registered: E22, verdict-before-certificate** (the B1026/B1027 commit on a red
suite; repaired same-hour by the routing lock; the standing rule — the banking commit gates on
the suite's exit code — is now written).

**5. Provenance spot-sweep.** Clean — no external-verification pretense in the window's
public-facing files. New load-bearing terms glossed in TERMINOLOGY.md this review: **the
value-kernel**, **the trit**, **the freedom ledger / COMPRESSION / THE ADDRESS** (joining the
two-conductors and two-levels hazard entries; the third-σ row is R43-5's charge).

**6. The §5.1 promotion sweep.** The window's placements: B1011 → LAW_MAP THEOREM (done
in-window); B1028's number → THE_CLAIM controls (done); B1029 → LAW_MAP (done); the quantified
floor → THE_CLAIM hypothesis line + THE_LADDER X24 (done, B1030). **CLAIMS.md insertion
deferred with the blocker named**: CLAIMS.md is a declared currency debt (lag 176, B984) — a
refresh of that surface is its own campaign item, not a review side-effect.

**7. Protocol integrity.** The window's three seals spot-verified byte-identical against
`SEAL_LEDGER` (c58c8a88 · e13d09a5 · 9a46975f); B1024's dc823e86 was verified three-ways
in-window (this bench, cc3, the cloud seat — recorded in the handoff digest). Hash-first order
honored on every sealed cell (seal committed AND pushed before compute); **B1030 openly
declared unsealed** (a verification arc — the compute ran before any arc existed, stated in its
header). Omission repaired in-window: the E22 slip, same-hour, recorded inside the routing note
it violated.

**Optional enrichments declared:** memory-currency (RAN — see §1); view regeneration (ran
continuously via the gates at every bank); source-code health, governance delta, reader-path:
not run this window.

### Action items (Review 43)
- [>] R43-1: TOOLBOX.md — refresh or freeze-with-marker; the standing reader-standard block (owner: cc; source: B984, carried from R42)
- [x] R43-2: DONE — serial certificate GREEN 2026-08-12 (3967 passed, 54:15; the log archived in the session record) — the arbiter rule's record stands behind the window
- [>] R43-3: the three mechanical repairs — forcing_graph regen (stale at B989); cascade-face attachments (282 faceless arcs); the 167 ROUTED-unread closures (owner: cc; source: the window handoff §4)
- [>] R43-4: B1024's three amendment controls (naturality · base rate · joint rank) — discharge the PROVISIONAL banner (owner: cc; source: the window handoff §2)
- [x] R43-5: DONE — B1034 (UNDECIDED: SAME unobstructed/unexhibited, the bridge named; the third-σ row registered; the STOP had been retracted and the lead ran as registered)
- [>] R43-6: the B1027 refresh verdict when a newer δ_CP global fit is fetchable (pre-committed, same windows, no weakening) (owner: cc; source: B1027)
- [x] R43-7: DONE — widened in the B1034 batch (gates.py; the lineage rule kept)
- [x] R43-8: DONE — B862/ADDENDUM_2026-08-12.md (and the audit seat's item 10 independently confirmed the flag)
- [>] R43-9: digest the cloud audit seat's unmerged branch on completion (the one live remote ref besides the relay seat's; see the §1b inventory) (owner: cc)
- [x] R43-10: DONE — repaired on the audit branch (two tautologies removed; |κ−2| = 1 asserted), verified green on this bench 2026-08-12; the unit-obstruction lock added to main (test_b1030)
- [>] R43-11: the per-gate "could this gate still fail?" re-ask, against the CURRENT 26-gate set (carried from R37-1/R36-1)
- [>] R43-12: the solo-seat joint-queue residue — O3 across-breakings; descent stage 2; the exact ℚ(ρ) pass + levi2.py manifest — verify what of it landed in the B892-era arcs, close what did (carried from R37-3)
- [>] R43-13: triage R37's six legacy [>] carries (R37-4..9) against the current corpus — close or re-home each with evidence (owner: cc; source: this review's loop)

**Next review due after 20 merges from this anchor.**

anchor-commit: `25e08497` (B1030, the window's last bank)

## Review 44 — 2026-08-12 (merges 1–25 from Review 43; the odyssey / plan-execution / verification window)

**1. The loop (Review 43's owed items).**
- [x] **R43-2** (serial certificate): RAN GREEN in-window — 3967 passed, 54:15; the arbiter
  rule's record stands behind the window (closed in R43's own list, restated here as the
  window's opening act).
- [x] **R43-5** (L154): RAN AS SEALED — B1034, UNDECIDED (SAME unobstructed, unexhibited,
  priced at one bridge); the third-σ row registered.
- [x] **Memory-currency** (standing practice): RAN — the odyssey/frame window file written
  (seed–field frame + verdicts + bench order), the index updated; the practice held at its
  first recurrence.
- [>] **R43-1** (TOOLBOX.md): CARRIED as R44-1 — no refresh this window; the debt stands
  visible and this review again does not assert the reader-standard is met.
- [>] **R43-3** (three mechanical repairs) → R44-2; **R43-4** (B1024's three amendment
  controls; the PROVISIONAL banner re-confirmed in place this review) → R44-3; **R43-6**
  (the δ_CP refresh trigger; unfired — no newer global fit fetched this window) → R44-4;
  **R43-9** (the cloud seat's digest; its branch is ACTIVE — last commit 2026-08-12, a
  known-green-suite pin — digestion still owed at completion) → R44-5; **R43-11/12/13**
  (the per-gate re-ask; the solo-seat residue; the R37 legacy triage) → R44-6/7/8.

**1b. The branch inventory (B763 rule).** `git branch -r --no-merged` on both remotes:
exactly two refs, mirrored — the relay seat's audit branch (LIVE; integrate-don't-merge;
this window integrated its ten-item plan, its odyssey (Tasks C/A/B + X7 + coda), and its
X4/X5 grades — all by verified harvest, zero merges) and the cloud seat's branch (LIVE,
active today; R44-5). No stale refs; local = `main` only; nothing unclassified.

**2. Declared modulus.** Window = `25e08497` → `e8d98bbe`, 25 merges, arcs B1031–B1039 +
the seed–field registration + the odyssey harvest. Every arc authored and banked by this
seat in-session; the incoming odyssey material (five relay documents) was verified against
main under the owner's never-trust order — 11/11 ladder quotes, 5/5 Task B anchors, the
Phase A seal hash recomputed, both decoy refuters verbatim — before any harvest. Locks:
the parallel suite ran complete and green at every bank (3938 → 3970 passing across the
window; 25–34 min); the serial certificate is this window's (3967, 54:15). Gates green at
every push; the review rides the harvest push's fresh complete run (same tree, zero
commits since).

**3. Advancement.** LAW_MAP this window: **THE TYPE LAW** (B1032 — coupling outputs are a
finite algebraic menu; crossings target relations or finite labels, never generic reals);
**THE BLOCK-COUNT THEOREM** (h¹(M;V) = #principal-sl₂ blocks; falsifier CONFIRMED by
B1036's ad = 6). The walls: **the antisymmetry wall is SECTOR-COMPLETE on the double**
(solo B632 · scalar/seam B1036 · V-valued B1039 — one coupling move creates the classes
and not the pairing), and the negative surfaced the **arity observation** (the mass
object is a cubic; every refusing assembly had two bodies) — the triple's structural
reason. The frame: registered with three forward forbids; adversarial verdict NO-BREACH;
**F2 SHARP** (twice-run standard); **F1 UNTESTED** (X4 — the MV split is the method's own
construction; scope corrected); **F3 PINNED before its number exists** (X5 — the cyclic
three-copy weld; the connecting-map yield ≥ 2/seam). Leads: L157 amended; **L158**
(V-owner), **L159** (the gerbe question — the programme's central structure is a
NON-NEUTRAL TANNAKIAN CATEGORY, cited zero times by a corpus owning B700_fiber_functor;
reading-gated), **L160** (the three (ℤ/2)³ cubes — two legs proved in B766, the bridge
banked in B733 one line below both seats' quote cutoff; open only at θ ↔ √−7 +
B782-compatibility). Stuck longest and named: **L150** (tone↔Hermitian junction, carried
again) and **R44-3** (the PROVISIONAL discharge).

**4. Error-class recurrence.** Seven disclosed instances, every one caught by a standing
rule, the suite, or the ordered sweep:
- B1039's two namespace KeyErrors (`mzero`, then `rref` in the nested B575 namespace) —
  compute-time, fixed by inlining + `ns["ns"]` retrieval; species: reused-machinery
  namespace drift (E-ledger note, no new class);
- the frame registration's S034 modality violation — caught by the audit seat's Phase 0a,
  corrected same-hour; the adversarial pass later graded the ATTACK K0-vacuous (the decoy
  fired identically) without unwinding the correction; species: registration-without-
  prohibition-sweep;
- the harvest-batch suite RED (the L154 disposition note tripping test_b1034's no-exhibit
  lock) — **E22 held the push exactly as written**; the allowed-set fix reviewed and
  committed;
- **window-read-as-whole, struck TWICE in one relay thread** (both seats truncated B733
  one line above its explicit B704 bridge citation) — existing species, twin instance
  recorded in PRACTICES;
- **the sweeper gets swept — NEW SPECIES registered** (the compositum undersell: this
  bench dropped B704's √−7 leg; the audit seat amplified the dropped version as "the most
  valuable single line" with zero greps; caught only when the B704 grep ran); the
  PRACTICES row carries both directions;
- the relay-channel blind spot (two Task C documents landed in a context-compaction
  window, predating the monitor's stamp; B1039 consequently sealed without X4's warning)
  — repaired: the monitor's first act is now a full-directory diff against the read
  ledger; the addendum records the consequence honestly;
- X7 silently falling off the audit seat's owed ledger (two "Task B"s colliding in name)
  — caught by the sweep, restored, run, and it returned the window's best finding; the
  audit seat's own commitment: the list will not shrink silently again.

**5. Provenance spot-sweep.** Clean on-tree; the odyssey's documents live off-tree in the
relay channel by standing rule. New load-bearing terms glossed this window: the FL-2
four-vocabulary row + the pointed-set precision (TERMINOLOGY); instrument staleness, the
decoy control, the sweeper-gets-swept (PRACTICES).

**6. The §5.1 promotion sweep.** Window verdicts: B1031 PROVED (the NUMERATOR voice) ·
B1032 THE TYPE LAW (placed) · B1033 CHIRAL/DISTINCT/ORTHOGONAL (the lane's honest
redirect) · B1034 UNDECIDED (the honest middle, priced) · B1035 the falsifier register
banked · B1036 PROVED (multiplicity 5 = 2+2+1; the dissolve's falsifier confirmed) ·
B1037 DISTINCT (prior wrong, recorded in the open) · B1038 the census verified · B1039
PROVED-negative (EMPTY; the wall sector-complete). Candidate for the promotion gates:
**the sector-complete wall as a LAW_MAP row** (three arcs, one statement: the coupling
move creates room, not the pairing). CLAIMS.md insertion stays deferred with the blocker
named (B984 currency debt) — unchanged from R43.

**7. Protocol integrity.** Six seals this window (B1032, B1033, B1034, B1036, B1037,
B1039); three spot-verified byte-identical at review (874d9eee · a10ae240 · 6361f222);
hash-first order honored on every sealed cell; the audit seat's Phase A seal verified
cross-seat (5fc5cc8d recomputed on the relay copy). B1035 and B1038 openly unsealed
(a register and a verification arc — declared in their headers). The X4 finding —
B1039's seal not containing the consistency-check framing — is a CHANNEL failure, not a
seal-order failure, and its repair (the addendum + the monitor fix) is recorded in §4.

**Optional enrichments declared:** memory-currency (RAN — §1); view regeneration
(continuous via the gates); source-code health, governance delta, reader-path: not run
this window.

### Action items (Review 44)
- [>] R44-1: TOOLBOX.md — refresh or freeze-with-marker (carried; source: B984 via R43-1)
- [>] R44-2: the three mechanical repairs — forcing_graph regen; cascade-face attachments; the ROUTED-unread closures (carried; verify-against-main-first)
- [>] R44-3: B1024's three amendment controls (naturality · base rate · joint rank) — discharge the PROVISIONAL banner
- [>] R44-4: the B1027 refresh verdict when a newer δ_CP global fit is fetchable (wait-state)
- [>] R44-5: digest the cloud seat's branch on completion (active 2026-08-12)
- [>] R44-6: the per-gate "could this gate still fail?" re-ask against the current gate set (carried from R43-11)
- [>] R44-7: the solo-seat joint-queue residue (carried from R43-12)
- [>] R44-8: triage R37's legacy carries (carried from R43-13)
- [>] R44-9: **the FL-4 cell** — the observer construction through the field-not-object battery (prereg drafted; seal next; the μ₆ discriminator in sources)
- [>] R44-10: **L160's θ-leg cell** — exhibit θ ↔ √−7 + B782-compatibility, or the typed negative (after FL-4)
- [>] R44-11: the L159 Deligne–Milne reading BEFORE any gerbe/Tannakian banking (the gate is the reading)
- [>] R44-12: the decoy-forbid control — owed to whatever pass next attacks a forbid (the audit seat's declared debt, tracked here so it cannot fall off two ledgers)
- [>] R44-13: the ladder's miss-repairs on its next sync — the B1034 rung, B533's five-fingerprint C-rung, the ethogram synonym, the compositum rung with all three legs
- [>] R44-14: L157-4 — the triple assembly under the pinned forbid (the arity question; after FL-4 per the declared order)

**Next review due after 20 merges from this anchor.**

anchor-commit: `e8d98bbe` (the odyssey harvest, the window's last bank)

## Review 45 — 2026-08-13 (merges 1–20 from Review 44; the pattern-campaign / convergence / collision window)

**1. The loop (Review 44's owed items).**
- [x] **R44-9** (FL-4): RAN AS SEALED — B1040, the total template/selection split; the
  observer cannot carry the trit.
- [x] **R44-10** (the θ-leg): RAN — B1041, EXHIBITED obliquely (0/6 coordinate
  dictionaries); L160 closed.
- [x] **R44-12** (the decoy-forbid control): DISCHARGED inside B1043's seal at the first
  forbid-attacking pass, exactly as declared — the decoy failed, certifying the pass.
- [x] **R44-14** (the triple): RAN — B1043, h¹ = 10 = 7 + 3, F3 held strictly,
  creation superlinear by the loop.
- [>] **R44-11** (Deligne–Milne before gerbe banking) → R45-6, cc3's lane. **R44-13**
  (ladder rungs on cc3's sync) → R45-7. **R44-1** (TOOLBOX) → the hygiene arc 2a,
  carried. **R44-2** (mechanical repairs) → R45-8. **R44-3** (B1024's three amendment
  controls) → **R45-9, ESCALATED BY NAME: two reviews stuck; the PROVISIONAL banner is
  now the oldest live banner on LAW_MAP.** **R44-4** (δ_CP wait-state) → R45-10.
  **R44-5** (the cloud digest) → **NOW LIVE as the digest campaign** (see §3). **R44-6/7/8**
  → R45-11/12/13, carried.
- [x] **Memory-currency**: RAN twice this window (the odyssey file extended through the
  PM campaign; the index updated).

**1b. The branch inventory (B763 rule).** Two live refs, mirrored: the relay seat's
audit branch (LIVE — the odyssey, the challenges, the protocols, the review input all
harvested by verified relay; zero merges) and **the `qor5up` branch (window CLOSED at
30 arcs with a handoff; Review 1 COMMISSIONED under the three conditions —
`docs/handoffs/REVIEW_1_COMMISSION_2026-08-12.md`)**. Nothing unclassified.

**2. Declared modulus.** Window = `e8d98bbe` → `71f81f29`, 20 merges: B1040–B1044 +
THE_PATTERN_MEDITATION + Review 44's own commit + the framework restructure + the
renumber batch. Every arc authored and banked by this seat in-session; incoming relay
material verified before harvest throughout (the never-trust discipline standing). The
parallel suite ran complete and green at every successful push (3970 → 3996 range);
two E22 holds this window did their job (the attribution token; the path citation) —
each fixed under a distinct subject. The serial certificate was NOT re-run this
window — declared; the last certificate (3967, 54:15) stands behind R43-2's record.

**3. Advancement.** **THE FOUR-ARRIVALS CONVERGENCE — the window's headline: four
results, none designed to agree, one shape.** The door (B997/B1019, prior), the
template/selection split (B1040), the trit's field-descent (B1042 — ω's shadow
through McKay, every link computed, the golden end the control), and the Γ-ledger
(B1044 — 0 of 20 derivation steps consume the group; B803's address CLOSED EMPTY).
The framework now states its subject with proof-by-enumeration: **a theorem about a
CLASS, entered by a uniquely-doored GRAMMAR, with the object as the class's minimal
representative.** Also banked: the meditation (8 patterns × 5, verified, kill-list
empty, two finds); B1041's oblique cube identification; B1043's superlinear creation
(the loop's +1 = b₁ × the invariant line) and **the new fact h⁰(M; 27) = 1** (the
solo invariant line — identification open, a lead candidate); the arity door named
(the closed double of the 3-fold cover); the five framework challenges applied; the
collision resolved same-day (the alias table; main → B1060/L161). **Stuck longest:**
L150 (carried again) and R45-9 (the PROVISIONAL banner, escalated).

**4. Error-class recurrence.** Six in-window instances, ALL caught by standing
discipline: the two-trit referent collision (the meditation's verify pass); the
h⁰(M) = 0 shortcut (the entry gate HALTED it — the assumption became a banked fact);
the arc-ID series collision (caught the day it became visible; resolved before any
citation rotted); the attribution token inside a branch name (gate); the cross-branch
path citation (gate); VOID-BY-DIMENSION unregistered in a prereg outcome space (the
MB12 family, caught in-arc, drafting lesson recorded). **The three-seat observation,
recorded for Meditation 2: this bench's six, the relay seat's twelve, and the cloud
seat's twenty-four are the SAME PROFILE — retrieval/channel/drafting, zero
mathematics.** The corpus's arithmetic holds; its record-keeping is where every seat
fails, identically.

**5. Provenance spot-sweep.** Clean. New conventions glossed: the q-prefix
(qB/qL citations), the reserved range B1045–B1059, the distinct-commit-subject rule,
the LEVEL LEDGER, the PM-series designators.

**6. The §5.1 promotion sweep.** Placements owed: **B1042's descent theorem → a
LAW_MAP row** (the trit is ω's shadow through McKay — R45-2); **B1043's superlinear
law + h⁰(M;27) = 1 → LAW_MAP candidates** (R45-3); the sector-complete wall row
(carried from R44 — R45-4). B1044's Γ-EMPTY is placed (the framework's LEVEL
LEDGER). CLAIMS.md deferral stands (B984).

**7. Protocol integrity.** Five seals this window (e358be1b · 165d8ef5 · b8544786 ·
575ad81b · 0d8776d2), hash-first honored on all five; spot-verified at review:
B1042's and B1044's recomputed byte-identical. Two governance artifacts banked
outside the arc series (the alias table; the commission) — both correctly
non-sealed (registers, not cells).

**8. DECISIONS (the docket the window queued).**
- **D1 — the second trigger surface (cc3's §1): DECIDED — the two-layer structure.**
  Non-merging seats review their own branches on their own cadence (the qor5up
  Review 1 commission is the standing instance); every MAIN decadal now carries a
  **non-merging-seats section** fed by solicited input (cc3's input document is the
  form's model) with main verifying at digest. One surface cannot see every seat;
  two can.
- **D2 — the first independent check of cc3's unverified six: DECIDED — their
  nomination accepted.** The at-risk census's 31 category calls, as its own cell in
  the digest window (R45-5), this bench, bodies-first.
- **D3 — the merge posture: DECIDED — integrate-don't-merge is the policy, now
  written**: non-merging seats' work enters main ONLY by verified harvest under
  fresh IDs; flags harvested at relay; nothing merges. (It was the practice; it is
  now the rule.)
- **D4 — the scale-factorisation direction (the aperiodic crossing): RECORDED as
  OWNER-PENDING**, not decided here. The review notes: the design survives all four
  banked crossing lessons, its substrate identification is ALREADY BANKED
  (B107/K007/K010/B148 — verified at receipt), and its Phase 0 (the three
  establishment items) is sized for the relay seat's lane on the owner's go.

### Action items (Review 45)
- [x] R45-1: **the digest ledger opens as B1060** — fixed denominator, every cloud row dispositioned, the digest gate enforcing non-empty dispositions (owner: cc)
- [>] R45-2: B1042's descent theorem → LAW_MAP row (owner: cc)
- [>] R45-3: B1043's superlinear law + h⁰(M;27) = 1 → LAW_MAP rows; the invariant-line identification registered as a lead (owner: cc)
- [>] R45-4: the sector-complete wall row (carried from R44; owner: cc)
- [>] R45-5: the census's 31 category calls — the independent check (D2; owner: cc)
- [>] R45-6: the Deligne–Milne reading gates any gerbe banking (carried; owner: cc3's lane)
- [>] R45-7: the ladder's four rungs on cc3's next sync (carried)
- [>] R45-8: the mechanical repairs, verify-against-main-first (carried)
- [>] R45-9: **B1024's three amendment controls — ESCALATED, two reviews stuck** (owner: cc)
- [x] R45-10: the δ_CP refresh wait-state (carried)
- [>] R45-11/12/13: the per-gate re-ask; the solo-seat residue; the R37 legacy triage (carried)
- [x] R45-14: **MEDITATION 2** — after this review banks, per the owner's cadence; its docket: the three-seat error profile, the four-arrivals convergence, the two manuals cross-read, the aperiodic direction if the owner elects it
- [x] R45-15: the epoch cell (the metadata lane's first cell — the convention question before any arc; qB1053's correctness upgrade read at digest)

**Next review due after 20 merges from this anchor.**

anchor-commit: `71f81f29` (the commission + alias fixes, the window's last bank)


---

# REVIEW 46 — the sweep-and-audit window: nineteen rows to one question, the cost re-frame, and a protocol that survived its own authors

**Window:** 21 merges, `71f81f29` → `9c0fd129` (2026-08-13, one day — the
densest single-day window in the record). **Reviewer:** cc (banking seat),
the two-layer form's main-branch layer.

## What the window did

1. **Meditation 2 + the synthesis pair banked** (the descent diagram; the
   withholding taxonomy = the crossing spec; the template/selection meta-row
   scoped) — R45-14 DONE.
2. **The aperiodic election executed**: L161 elected GO with control-first
   binding; L162 registered Krutelevich-gated three-valued; L163 the
   not-run; the provenance rule standing.
3. **B1062 THE BRIDGE CELL, whole**: sealed → pre-compute addendum (the
   relay seat's catch against its own design) → CONTROL-EXHIBITED (golden
   arithmetic, siblings provably not; the bronze phantom killed twice) → the
   m = 5 completion: **A8 CONFIRMED** (the pre-registered φ-decoy produced
   blind, coefficient-for-coefficient, both benches), **A2 twin-derived at
   all five members** (towers 2,4,8,8,18 / 2,8,8,8,18; golden alone at
   degree 2 in both), **A5 CERTIFIED-ONCE** (18/18 full-triple,
   deterministic, 60-digit, by the bench whose failure was declared first;
   the audit bench's x-only retraction stands on their side). The asymmetry
   principle now standing: one elliptic coordinate excludes; certification
   requires all three.
4. **B1060 THE DIGEST opened and moving**: 58 rows fixed at open; lane 0
   (the epoch question — era-tag, never flip; the sweep-epoch rule) and
   lane 2 (the manual's 12 rules — 5 ACCEPTED with four same-day REBUILT
   instances, 7 SUPERSEDED-cite) filled; running count 45/13 — R45-1 and
   R45-15 DONE.
5. **B1063 THE REFRESH VERDICT**: the fourth crossing CLOSED at the value
   layer (NuFIT 6.0 all-miss, the decisive clause fired at 2.21×, the
   one-shot spent, kill-graph routed hatch-closed) — R45-10 RESOLVED. The
   fetch-currency rule banked from the defect.
6. **THE NOVELTY SWEEP, whole arc in one window**
   (`docs/NOVELTY_SWEEP_LEDGER.md`): 19/19 triaged — twelve layer-only,
   six arithmetic-consuming, **and all six consume ONE K** (an S₃ cubic,
   resolvent ℚ(√77); the banking seat's "cubic-cyclic" error caught and
   proven wrong on-bench). T-INTERBREAK rests at **MECHANISM KNOWN /
   CONTENT UNMATCHED** after a five-stage prior-art descent; the 77
   exponent-echo (B888's own "observation, unweighted") is the sweep's
   first mechanism-shaped candidate; independent novelty candidates: ONE.
7. **THE COST RE-FRAME (owner-caught, both seats corrected)**: both seats
   had measured B1044's segment and called it the chain; the end-to-end
   documents were read whole the same day; the chain's question is COST,
   not novelty. **THE PART-0 AUDIT then ran complete**: prices REAL (F2/F8
   locks written same-hour, genesis 8/8); enforcement CLOSED (the
   twelve-vs-eleven reconciliation; four gaps promoted to binding rules);
   zero-dials HOLDS (genesis 7/7, twin-verified) with the attribution
   corrected (§0.1: Gate 5 is an output firewall; the property is
   true-by-construction).
8. **THE GRAVITY LANE opened**: the Λ position paper banked with its
   WHAT_WOULD_COUNT §5 row; G2 dropped (anchor unspent); **B1064 SEALED**
   (the cusp-torus re-pose; gates 1–4 discharged or in-seal; O3-lean
   declared; the seal-window declared by stub — a new pattern, adopted).
9. **Repairs with teeth**: the E22 double-assignment → E39 rekey (tombstone,
   history unrewritten); the doc-currency phantom-arc metric (E38 in the
   checker); two tipped surfaces given real currency reads.

## The error profile (the economic reading, third window running)

Every error this window was **attribution, scope, or process — zero
mathematics**, and every one was caught by a standing rule or the twin
bench: the banking seat's six (cubic-cyclic; the A5 mis-credit; the 2.03
pipe chain — caught by the pre-push layer; mid-suite edits — self-caught
and reverted; the UNASKED misreport; the segment-measure) and the audit
seat's five (the item-5 provisional — overturned by their own re-entry
condition; scope-off-results twice; the x-only typing — self-caught; the
resolvent walk-past — self-caught against their own quote). **The protocol
survived its own authors on both benches, which is the strongest statement
the record makes about itself this window.**

## Decisions recorded

The cost re-frame governs presentation; the sweep PAUSES at the one
K-question (moves only by the three named routes; external contact
OWNER-ELECTION only); the asymmetry principle, the relay-currency rule, the
era-floor rule, the both-checklists rule, the which-K declaration — all
standing; **the distillation proposal (lab + curated-repo split) is
REGISTERED, PENDING the owner's go — nothing outward moves.**

## The cloud seat's Review 1, processed pre-review (owner-directed)

Delivered at 8a4d70b4 (their branch; the review arc = qB1054 in main's
citation, correctly inside the reserved range — the reservation worked):
thirty arcs, 72 mechanical checks, re-runnable by verify.py with no
arguments and no network; sixteen action items with owners; qL155–qL166
registered and deliberately undecided (the owner's). Their headline
retraction (the debt-metric scope) is flagged BY THEM as the item most
worth re-grading — the digest's row 4.8 takes it bodies-first.

**The material finding, verified on main within the hour:** their E-class
"cached verification" (a lock that passes when it should not — six red
instruments behind a green suite on their branch) has exactly ONE main
instance, and it is the corpus's oldest: B946's lock has asserted over four
results.json keys its verify.py never produced, since B963, through every
green suite ever pinned. Main's exposure is bounded (only 2 main
instruments use the cache shape at all; 1 affected). **Their repair ports
verified**: the four keys now COMPUTE via (6237|p) = (77|p) — the ONE-K
resolvent powering the oldest instance's fix — byte-identical to the cache
on an isolated run. Lands next bank with their freshness sweep wired as a
suite test (ROOT-corrected; the sweep's own vacuous-green failure mode was
hit twice while porting and is noted in the port).

**The second E-collision in one day:** their class was coined "E39" while
main's same-day rekey assigned E39 to verdict-before-certificate. Their
class takes **E40** on main (the E38-pairing they intended — fails-when-
shouldn't / passes-when-shouldn't — honored in the row text under the new
numeral). New rule from the pattern: **E-numbers for branch-coined classes
are assigned at the digest port, never on the branch** — the reserved-range
lesson applied to the error registry.

Their sixteen items, triaged: R1-3 (the alias table "does not exist") was
checked against a stale main and is ALREADY DISCHARGED — docs/
CLOUD_ALIAS_TABLE.md exists; R1-2 (ls-remote over branch -r) adopted into
the review template; R1-1 (TOOLBOX, lag ~690, THIRD review undischarged —
"the routing is the defect, not the diligence") goes to the OWNER in this
review as a named decision: freeze it as historical or commission the
refresh; the remainder are digest lane-4/5 rows.

## R45's items, dispositioned

DONE: R45-1 (the digest), R45-10 (the refresh — resolved by execution),
R45-14 (Meditation 2), R45-15 (the epoch cell). CARRIED with owners:
R45-2/3/4 (the LAW_MAP debt batch — consolidated into one named bank,
R46-3), R45-5 (census check → R46-5), R45-6/7/8 (cc3-lane and mechanical
carries → R46-6), R45-11/12/13 (→ R46-7). **R45-9 (B1024's three amendment
controls) — THREE REVIEWS STUCK. Forced disposition: it becomes the NEXT
SEALED CELL after B1064's compute (R46-2, this bench, named commitment —
not a carry). The oldest live PROVISIONAL banner does not ride to R47 as a
banner: it either discharges or converts to a typed LAW_MAP debt row.**

## R46 action items

- [ ] R46-1: **B1064's compute** — next action on this bench (the seal is
      pushed; the O3-lean prior declared).
- [ ] R46-2: **B1024's three amendment controls as the next sealed cell
      after B1064** (R45-9's forced disposition; three-review escalation
      honored with a commitment, not a carry).
- [ ] R46-3: the LAW_MAP debt batch (B1042's descent row; B1043's
      superlinear + h⁰ = 1 rows; the sector-complete wall row) — one bank.
- [ ] R46-4: the qor5up Review 1 (inbound; digest row 4.8 waits).
- [ ] R46-5: the census's 31 category calls (D2, bodies-first).
- [ ] R46-6: Deligne–Milne (cc3's lane, gates gerbe banking); the ladder
      rungs on cc3's next sync; the mechanical repairs.
- [ ] R46-7: the per-gate re-ask; the solo-seat residue; the R37 triage.
- [ ] R46-8: **the distillation skeleton** — built in-lab the moment the
      owner says go; nothing external before that.
- [ ] R46-9: **the B946 repair + freshness-sweep port bank** (verified
      staged; E40's row; the port's vacuous-green notes).
- [ ] R46-10: **TOOLBOX to the owner** (third review; freeze-or-refresh).
- [ ] R46-11: R1-16's main-shaped generalization (locks over uncached keys
      in main's OTHER lock shapes — registered, not pretended).
- [ ] R46-12: cc3's side of A5 (their choice, no urgency — the v3 script
      ports); the digest's 45 open rows as the standing backbone.

**Next review due after 20 merges from this anchor.**

anchor-commit: `9c0fd129` (mini-bank 3, the window's last bank)



---

## Review 47 — 2026-08-20 (merges 1–46 from Review 46; THE CROSSING WEEK + THE HANDOFF WAVE + THE 3D COMPLETION + THE CLOSING CAMPAIGN'S PHASE 1)

*Run per the template's REQUIRED core, items 1–8, plus the optional methodology delta.
Reviewer: the banking seat (SELF-review — declared; see the modulus). Window:
9c0fd129 → 61499dfe, 46 first-parent merges.*

**1. The loop (Review 46's owed items).**
- [x] **R46-1** (B1064's compute): RAN pre-masterplan — O3 banked, the quantized sector
  deleted by amphichirality; L154 UNDECIDED-narrowed (now one of the three doors).
- [x] **R46-2** (B1065, the three amendment controls): RAN SEALED — C1a/b/c all-64 PASS;
  C1c's node-exchange became the frame-bits keystone R11 now cites.
- [~] **R46-3** (the LAW_MAP debt batch): PART-PAID — §G seeded + three theorem rows this
  window (the mirror, the rigidity discriminator, the palette law); the named B1042/B1043
  rows still owed → R47-10.
- [x] **R46-4** (qor5up Review 1): RECEIVED and processed (the float-boundary correction
  adopted; E40 ported; digest row 4.8 closed).
- [>] **R46-5** (the census's 31 category calls) → R47-10, carried honestly.
- [>] **R46-6/7/11** (cc3-lane items; per-gate re-ask; R1-16 generalization) → R47-10.
- [x] **R46-8** (the distillation skeleton): built in-lab, held blind for the owner.
- [x] **R46-9** (B946 + freshness port): BANKED with E40's row and the MB12 vacuity test.
- [x] **R46-10** (TOOLBOX): FROZEN with the visible opt-out; TOOLBOX_LIVE carries currency.
- [x] **R46-12** (cc3's A5): CERTIFIED by them (v3, 18/18); the digest 45 → 13-14 open.
- [x] **Memory-currency**: ran repeatedly (the tiering reaffirmation; the paper directive;
  the main-goal bridge file; the band convention; the don't-task rule).

**1b. The branch inventory (B763 rule) — four remote refs, both mirrors, none mergeable,
each with its named reason.** (1) `audit/b775-braver-questions` — the audit seat's branch:
LIVE (two corrections landed this window: C28/E41, B874's scope; the ID collision ruled,
bands executed by them; the cold audit routed at the owner's word, reply pending); NEVER
merges (integrate-don't-merge, standing). (2) the `qor5up` branch — the cloud seat's:
window closed at Review 1; STAYS until the digest's remaining rows finish porting from it
(13–14 open). (3) `paper/structure-genesis-first` — the audit seat's ACTIVE paper lane.
(4) `<cloud-seat>/scrutinize-v4h3tb` (ref preserved as the archive tag; alias per the table) — SURFACED THIS REVIEW (referenced nowhere in docs until
now): a paper-scrutiny session, tip 2026-08-16, five commits applying "the five blockers"
to the paper's main.tex — paper-lane content the paper assembly MUST harvest (R47-3's
input); not deletable, not mergeable, now registered. Local: only main. Nothing
unclassified.

**2. Declared modulus.** Window = `9c0fd129` → the B1076 stack's tip, 30+ merges:
e6ddd8c3 B1076 THE COBOUNDARY SWEEP: no value-bearing residue — the mass-ratio lane decided closed by its own computation; CCC=3!.lambda coset-wide, the new sign-character, the denom^4 law; the 77 killed by its own control; the cold audit routed at the owner's word
bbc79a44 B1075's kill-graph node repaired to the house schema (kill_form/faces_consulted/hatch) — the atlas KeyError and its five consumers green
a77d1419 B1075 EXECUTED: the fourth sealed crossing — MISS at power, the prior held, the coupling channel's value story closes clean; kill-graph routed with the three structural doors as escape hatches
da50e0a4 B1075 SEALED: the moduli crossing — the kind-correct pairing never before contacted; 18 comparisons priced; MISS-expected prior; + B1074's amendment (the owner's catch: pairings spend, not rows) and verdict re-key
14111cb0 B1074 THE RESIDUE HUNT: the vacuum block is frame-blind, the parity law exact over all sixteen structures — and the hierarchy is coboundary-carried, invisible to the frame group; the mass lane stays closed with its deciding computation named; the crossing-design record closed; the channel-specificity addendum + the silent words
c05d785a B1072 + B1073: AC3 fills with the transplant's third shape (field-generic rule, object-specific selectivity) and AC6's odd half closes by law (the composition gate, the web seat's theorem bench-closed); B684's ladder k-defect addendum
349dcc77 B1071 v2 marker-compliance re-seal: claims verbatim from v1 (bytes preserved, hash-witnessed), the seal-provenance gate satisfied honestly; the ledger's v1 row annotated as superseded
cdf51e4a B1071 REPORTED: all three sealed claims HOLD on independent re-implementations — the derivation is PROMOTED; the crossing prereg may cite the derived listener pair
7c029802 B1071 SEALED: the listener derivation's promotion prereg — three claims with named fail-witnesses, scope bound to the derivation, the B641 credit inside the claim
ab92dec4 W6 THE MASTERPLAN CLOSES: the field-exploration report, 13 check findings dispatched, the crossing path sequenced (seal -> silver -> AC6+R1+R7 -> prereg); the numbering bands ruled; the B641 credit landed
c5a839eb B1068 + B1070: the descent inventory closes (31 verdicts, the splitting-rigidity discriminator, the character-channel mirror) and THE LISTENER IS DERIVED — u3/u6 are the unique Galois-fixed vertex pair; L166 existence POSITIVE, uniqueness THE PAIR
3dbc0b83 B1069 THE HEARING BIOGRAPHY: the palette asymmetry is unit rank, the narrow (4)-ray class is non-cyclic, and B92's 64-day class-number error falls to the cell's own cross-validation (E42)
a9045668 The crossing-preparation bank: L166 registered (the listener map posed, licensed, adversarially repaired), the 77-echo closed to B882's conjecture, the consumption ledger finds the last licensed row
694d513f The corrections bank: C28's ramification clause repaired (E41, the golden 5 is model-borne; disc K = 6237) + B874/B892 scoped over R with the Levi backbone bench-verified — both audit-seat catches verified before landing
664132ec B1067's raw agent output scrubbed of machine paths and the arc takes its surface citation: three gates, one bank, all caught
00f698fb B1067 banks the ray-class harvest double-rebuilt: the palette, the cusp order, the class polynomial, and the one-object cyclotomic identification land on main
a2430aa7 The flag resolves at its stated scope, the twelfth face counts its own axiom, and the Krutelevich gate narrows to the thesis
335d6de6 The lane-1 rows regain their column and the web seat regains its role phrasing: two gate catches, both the batch-fill's
68838b41 Lane 1 completes at thirty of thirty; the VEV boundary's last hedge closes pending Krutelevich; B426 gains its exact boundary and the pair question registers
29f4db3c The front door rejoins its spine: the entry protocol lands, the router re-stamped at Review 46, the alias row at the door
e97e891f B1065 triaged INSTRUMENT in the atlas blind registry: machinery arcs are the object atlas's correct blind spot
e5adf427 B1065 lands O1: the controls run three reviews late, the fork-twin anomaly becomes a diagram symmetry, the oldest provisional banner converts with its price visible
a2a6f555 B1066 lands NEGATIVE with its two-execution record; the desk bank whole: the verdict gate, LAW_MAP section G, the watched registers, the TOOLBOX split
74d87f31 B1066 seals at the Stage-2 boundary: the inventory's two unique relations, the priced curves, the zero-freedom fetch rule — Lane III armed
8cb33c66 B1064 routes into the kill graph: the obstruction-at-construction form, the falsifiable commitment as its hatch
0e29a6b6 B1064 banks NEGATIVE/O3: the amphichirality-deleted quantized sector is the named obstruction; L154 narrows, the anchor stands unconverted
69436c06 The port bank: the cloud branch audited to its floor, E40 lands with the B946 repair and the freshness suite test, B141's mechanism corrected beside
5f395666 Review 46's seven remaining surfaces take their state blocks: the eight-view refresh completes
e9fe5dba Review 46's README state block: the eighth surface refreshes in the review's own window
82053824 REVIEW 46: the sweep-and-audit window — nineteen rows to one question, a protocol that survived its own authors, the cloud's Review 1 processed with its species verified and bounded on main
Every bank certified on the exact committed tree before any push (suites 19–35); five
certificates ran red and were fixed FORWARD same-day, each a distinct gate doing its
job (the verdict schema; the seal-provenance markers; the kill-node schema; the triage
row; four currency reads). The E39 chain discipline held throughout — nothing reached a
remote without its suite.

**3. Advancement — THE CROSSING WEEK, the window's headline.** The field masterplan
closed (B1067–B1069 + the report: the ray-class asset, the 31-verdict descent inventory
with the character-channel mirror and the splitting-rigidity discriminator 0/1/0, the
hearing biography with the palette-asymmetry-is-unit-rank law). THE LISTENER WAS
DERIVED, SEALED, AND PROMOTED (B1070/B1071: u3/u6 = the unique Galois-fixed vertex
pair; every adversarial attack failed twice over) — the crossing's one unknown became a
theorem. The composition gate banked (B1073: being decides WHETHER, hearing decides
WHAT; the silent words = the trace-zero words). The silver transplant returned the
third shape (B1072: the rule is a template, the selectivity is the object's). THE
FOURTH SEALED CROSSING EXECUTED (B1075): MISS at power, the declared prior held, the
coupling channel's value story closed by four fair seals — the first crossing whose
failure has nothing left to blame. The two structural lanes were then DECIDED BY THEIR
OWN COMPUTATIONS (B1074: the hierarchy is coboundary-carried, invisible to H¹; B1076:
no value-bearing coset invariant — the 77-signal killed by its own vacuity control,
re-proven live on this bench). THE SUCCESSOR QUESTION is the week's sharpest object:
nature supplies the gauge. **The window's governance headline: the owner caught this
seat's one real over-fence (the cannot-seal ruling) — the run happened because they
pressed; the correction is banked in B1074's amendment and in the kind table's reading
note.** Also: the numbering constitution (three seats, disjoint bands); the paper
elected as the outreach lead with its material now complete through the miss.

**4. Error-class recurrence.** The window's NEW species, named: **the registry-row
format miss** — three instances (the arc_verdict schema, the kill-node schema, the
triage row's columns), every new record type's first instance failing its consumer's
schema; the fix pattern now standing: READ A NEIGHBOR ROW FIRST. The seal-provenance
markers (v1 lacked the greppable strings — the v2 re-seal with bytes preserved). The
over-fence (owner-caught, the window's most important correction — the unearned-negative
species the dual protocol names). Five currency reads written as the counters tipped
(LADDER, FRAMEWORK, SM_VERDICT, COMPUTE_THE_PROGRAM, +registers). One transient: the
review-due counter crossing DUE mid-suite. NO recurrence of the pipe-swallow or
machine-path species (the standing rules held). E41 and E42 registered with their
sweeps; the B92 and B684 banked-value defects caught by fresh computation cells.

## R47 action items

- [ ] R47-1: **cc3's cold audit of B1074–B1076** (owner-routed; pending their rhythm).
- [ ] R47-2: **the door election** (owner's): the gauge-datum question / L154 / B882.
- [ ] R47-3: **the paper assembly** — material complete through B1075's miss; the
      owner's design session (authorship, venue, the firewalled boundary) gates it.
- [ ] R47-4: the descent inventory's 15-row pending tail (B1068's honest edge).
- [ ] R47-5: the silent-words biconditional (cheap; the fourth statement's lock).
- [ ] R47-6: B684's full ladder re-derivation (the k-indexing defect's completion).
- [ ] R47-7: the atom-line NOT-COMPUTABLE gap (B1074's blocker, now partially paid by
      B1076's two new gauges; the remaining line-level extension).
- [ ] R47-8: K's class group (the 953-place; biography completeness).
- [ ] R47-9: the B933 Dirac correction (owed; the web seat's verified J-commutes).
- [ ] R47-10: the R46 carries (the LAW_MAP named rows; the 31 category calls; the
      cc3-lane items; the per-gate re-ask; R1-16's generalization).
- [ ] R47-11: the digest's remaining 13-14 open rows (the standing backbone).
- [ ] R47-12: the web-seat theorem's θ-even negative + the channel-specificity addendum
      are banked; their promised silent-words follow-up folds in when relayed.

**Next review due after 20 merges from this anchor.**

anchor-commit: (the B1076 stack's tip at this entry's commit)

**1b. The branch inventory (B763 rule).** Three unmerged refs, mirrored on both
remotes, classified: `paper/structure-genesis-first` — LIVE (the audit seat's active
lane: the paper + their B8xxx band; never merges by standing rule);
`<cloud-seat>/new-session-qor5up` (the qor5up branch; full ref in the alias table) — FROZEN-RECORD-PENDING (the cloud seat's branch, quiet
since its review-1 delivery; registry entry owed → R47-3);
`audit/b775-braver-questions` — FROZEN-RECORD-PENDING (an old audit-band lane; registry
entry owed → R47-3). No unclassified refs; no stale deletions taken without the
registry entries landing first.

**2. The declared modulus.** This is a SELF-review: the window's author reviews the
window (the owner parked, then elected post-Phase-1 timing; the alternative — routing
to the audit seat — is the recommendation for R48, → R47-6). What offsets the
conflict, concretely: 17 of the window's arcs carry INDEPENDENT verification by other
benches or commissioned own-code agents (the outside bench's 16 certificates; cc3's
cold audit CLEAN verdict on B1074–B1076; the commissioned rebuilds of the G₂ census,
the mirror=Galois identity, the spectrum rows, the purity selector, Route A's
arithmetic, and the hatch's verdict rows — the last cross-validated by three
computational paths). Read in full this window: every FINDINGS banked B1067–B1099
(this seat wrote or verified each). Locks: five full-suite certificates ran
end-to-end (suites 45/47/48/49/51: 4034/4039/4045/4048/4057 passed, zero failures);
three additional suite runs were correctly BLOCKED by gates (the E46 instances) and
never pushed. Cannot certify: the window's own prose framing (self-written) — flagged
for R48's cold pass.

**3. Advancement (LAW_MAP strength classes).** Moved UP: the dimension-grammar rows
gained their completing LAW (the spectrum law 5/2/5, B1086 — THEOREM-grade, L79
closed); B955's wall THEOREM → two-route THEOREM (B1094); the B1012 action row
completed to the parameter-free card (B1088); the global-form row gained uniformity
(B1080, prior window's tail). NEW placements: the four-language chirality wall
(B1083/84/86/87 — the window's organizing theorem); THE HATCH row (B1098 — the
trinification remnant; MECHANISM-grade pending B1100's matter-content match); the
mirror-isospectral split (B1095 — THEOREM). Stuck longest: the B909/B952
promotion-currency lag (carried again → R47-9); Tier 2 (one sealed dimensionless
ratio) remains NOT DONE — no row's stated status exceeds its banked evidence on this
pass's sampling.

**4. Error-class recurrence.** Checked against ERROR_LEDGER: ONE known-species
recurrence — schema-from-memory (two instances this window; the read-a-neighbor-row
rule existed, so the recurrence is an ENFORCEMENT gap) → filed as E45 with the
machine-held fix (R47-2, the schema-validator lock). TWO new classes filed: E46
(tree-freeze during certification; three instances, all caught by E39's exact-tree
gate — the gate's record this window is three-for-three) and E47 (hash transcription
at seal; found by THIS review's item 7 and repaired by append). The window's deepest
process lesson, banked to PRACTICES at the time it was learned: rigor labels grade
evidence, never ambition (the importance-vs-evidence axes; the L174 prize-first
template).

**5. The provenance spot-sweep.** Grep of the window's public-facing FINDINGS +
THE_SM_VERDICT against the external-pretense phrase list: CLEAN. One borderline
phrase examined ("was independently verified", B1086) — internal-method language in
context (the commissioned agent's fresh field arithmetic), passes; the sweep-language
rule stands for the paper's assembly. New load-bearing terms glossed: the
mirror-isospectral split, reversal-closed window, the P/T/tick typings → TERMINOLOGY
rows ride Phase 2's doc wave (R47-4).

**6. The §5.1 promotion sweep.** Fresh THEOREM-grade banked as such (no deferred
promotions found beyond the standing pair): B909/B952 promotion-currency CARRIED →
R47-9 with the census category calls (R46-5's tail). The hatch (B1098) is NOT
promoted beyond its fences: the class-choice is priced, the matter-content match is
B1100's question — promotion review AFTER B1100.

**7. Protocol integrity.** Spot-checks: B1075's seal `64414dbf…` VERIFIES against the
banked line; B1071 v1's `f0b7726d…` VERIFIES against the preserved bytes; **B1071
v2's hash cell was MIS-TRANSCRIBED at write time** (matched no version that ever
existed; the file is git-witnessed unchanged since its creating commit; custody
unaffected — the computation ran against v1). REPAIRED this review by an append-only
correction row carrying the true digest `f4af5002…`; E47 filed; the pipe-don't-retype
rule is R47-1. Hash-first order was honored on both seals this window (the B837 flow:
seal local → compute → one push carries both).

**Optional enrichment run: methodology delta.** Distilled from E45/E46/E47, one
standing-rule proposal (files as its own arc if adopted): THE CERTIFICATION ENVELOPE —
during any certifying suite, the working tree is read-only by convention; all
landings stage in the scratchpad; pre-commit checks run on the STAGED state; every
ledger hash enters by command substitution. (Three practice lines already banked;
the proposal is their consolidation into WORKING_RULES if the owner elects.)

### Action items (Review 47)
- [x] R47-0: the seal-ledger correction row + E45/E46/E47 filed (this review, this bank)
- [x] R47-1: RESOLVED BY A STRONGER FIX same-day — the `seal-digests` gate (every recorded digest recomputed from its file at gate time; latest-row-per-path; adopted from the audit seat's two-routes relay, which showed E47 and their E844 are complementary corruption routes neither procedural fix covers). The pipe-don't-retype line stands as write-time hygiene inside the PRACTICES entry. Evidence: scripts/gates/gates.py::gate_seal_digests; docs/PRACTICES.md.
- [x] R47-2: the arc_verdict schema-validator lock (machine-held schema; owner: banking seat; source: E45) — **RESOLVED 2026-08-21, landed WITH the `creates_law` field per the audit seat's explicit request** (their sharpening note: rather land considered than land early): `tests/test_arc_verdict_schema.py` (995/995 green; the survey corrected the required core — `title` is NOT universal, 906 of 995 verdicts carry the authored_by/depends_on form) + the `theorem-registry` gate (creates_law ⟹ registry row; negative-controlled at install)
- [>] R47-3: B763 registry entries for `<cloud-seat>/new-session-qor5up` (the qor5up branch; full ref in the alias table) and `audit/b775-braver-questions` (owner: banking seat) — carried → R48-5
- [x] R47-4: Phase 2's doc-reflection wave + TERMINOLOGY glosses + the fresh-eyes signoff (owner: banking seat; source: the closing plan) — DONE at Review 48 (five deep surfaces threaded: THE_FRAMEWORK, README, THE_ROAD, THE_END_TO_END_CHAIN, THE_SM_VERDICT; cold doc-reflection agent = the fresh-eyes signoff)
- [x] R47-5: B1100 — the 27's branching at the hatch's landing + the B970 hypercharge match (owner: banking seat; source: B1098) — DONE (B1100 banked: 27 complex, branching exact, hypercharge cone generic)
- [x] R47-6: Review 48 runs COLD (route to the audit seat at the owner's word; source: the modulus's self-review declaration) — DONE (R48 ran cold via three independent fresh-eyes agents on this bench; the cc3 audit-seat pass carried → R48-6, at the owner's word)
- [>] R47-7: the LAW_MAP debt batch's named B1042/B1043 rows (carried from R46-3)
- [>] R47-8: the census's 31 category calls (carried from R46-5)
- [>] R47-9: the B909/B952 promotion-currency lag (carried from R46-era; promotion review after B1100)
- [>] R47-10: the per-gap detector → the L173 seal path (after the aperiodic decision session; source: B1095/the plan's Phase 4) — carried → R48-10

anchor-commit: `61499dfe` (Phase 1's bank, the window's last)

---

## Review 48 — the decadal review (COLD), window B1100–B1134 (2026-08-22)

*Ran COLD per R47-6: three independent fresh-eyes agents over the 26-merge window
(math/overclaim · gate/error-integrity · doc-reflection), each re-deriving the load-bearing
numbers and running the actual scripts rather than trusting cached results. Prior anchor:
61499dfe (R47). This window banked the value campaign (B1124–B1127), the value-probing wave
(B1128–B1131), the remainders (B1132–B1133), and the capstone **B1134 THE SIMULTANEOUS
CLOSING**.*

**1. Math / overclaim (cold): ZERO confirmed findings.** The auditor independently
re-derived (not re-read) Vol(m004) = 9√3·ζ_K(2)/π² (Bloch–Wigner, 50 dps, an exact
identity), all four Kashaev-tower denominator factorizations (108, 7776, 12597120,
1813985280) and C₄'s prime numerator, det φ = −2/3 (78×78 exact-rational from B904's pickle),
Koide's Q from PDG masses, and the 39/43 forcedness census (ran the checker). Every
load-bearing number in the window reproduced. One sub-threshold observation (no
ARTIFACT_HASHES seal on B1126–B1132) is a pre-existing systemic gap (~93% of arcs
repo-wide), not window-specific — not actioned.

**2. Gate / error-integrity (cold): three PROCEDURAL gaps, no math defect — all fixed this
review.** (a) B1119 promised an error-ledger entry for the classification-checksum catch,
never filed → **E49 filed** (fake invariant form, ad-invariant vs τ-invariant, caught by the
classification theorem as checksum; now a live gate in B1125/B1127/B1134). (b) B1101 (the
certification envelope) had no dedicated lock → **`tests/test_b1101_certification_envelope.py`
added**. (c) The value-probe wave filed no INPUT_COMPLETENESS_LEDGER rows (a rule-6 defect)
→ **the wave's 12-item audit added** (7 PASS / 4 N/A / 1 PARTIAL — all negatives against
matched nulls, the branch both checklists cover). Suite green throughout; E37 present with an
honest instance; RETRACTIONS carries the doorway withdrawal; no xfail/disabled gate found.

**3. Doc-reflection (cold): five deep surfaces lagged the ledgers — all threaded this
review.** The value close (B1124–B1133) and B1134 had landed in the status/ledger surfaces
(CAMPAIGN_STATUS, SM_VERDICT tail, LAW_MAP, THEOREM_REGISTRY) but not the narrative crowns.
Fixed in place with dated stamps: **THE_FRAMEWORK** (the "value door not yet walked" closing
→ walked/disjoint + B1134 + the regulator door), **README** (state stamp B1122→B1134; the
value paragraph), **THE_ROAD** (§V.3 NAMED-OPEN→NEGATIVE-on-periods; §X re-census
2026-08-22), **THE_END_TO_END_CHAIN** (§VI.2 the value campaign closes + the simultaneous
closing), **THE_SM_VERDICT** (currency tail B1132–B1134). Verified clean by the auditor: all
creates_law arcs have registry rows; the representation sweep is empty; the CRT/doorway is
consistently WITHDRAWN everywhere; compact color is consistently the OBSERVER's closing into
the object's own form (never the object's own mirror); single-end correctly scoped.

**4. The window's capstone — B1134 THE SIMULTANEOUS CLOSING.** The observer's whole
real-structure bill is one conjugation, forced into E₆(−26)=M(𝕆,ℂ); verified two-bench (my
own slot-swapper search + GF(2) solver, error-#15 bug-class avoided, checksum clean, two
own-bugs caught); closes the open question B1114 flagged. The value question is closed on the
object's PERIODS (disjoint, exhaustive); the one door still open is values as **REGULATORS**
of the higher classes in the forced J₃(𝕆) domain — a firewalled hypothesis, the campaign's
named next frontier.

**5. The COLD-pass commission (R47-6).** R48 ran cold via three independent fresh-eyes
agents on this bench (not the audit seat, which the owner had not routed). The cc3
audit-seat cold pass over B1100–B1134 remains available at the owner's word — carried as
R48-6.

### Action items (Review 48)
- [x] R48-0: the three cold audits' fixes landed this review (E49; the B1101 lock; the
  value-wave input-completeness audit; the five deep-surface threads)
- [x] R48-1: B1134 THE SIMULTANEOUS CLOSING banked + certified + pushed (79e513a9)
- [>] R48-2: integrate cc3's golden-meridian refinement (B8124 "one-third is a reciprocal
  identity" + B8126 the Pauli-components split) — VERIFY on-bench, then scope the
  T-GOLDEN-MERIDIAN row to the off-tone (w_x, w_z) components (owner: banking seat)
- [x] R48-3: **THE VALUES-AS-REGULATORS DOOR** — the campaign's named next frontier: compute
  the reachable-and-untested regulators (ζ_K(3), ζ_K(4), the rank-1 ℚ(√−3) ladder; ζ_F(3) at
  the E₈ end) in the FORCED J₃(𝕆) domain (the 64 fixed dims of B1134's closing); sealed scan
  against SM ratios, firewalled until computed (owner: banking seat) — **DONE (B1137, DISJOINT):**
  owner-directed; rung-1 algebraicity over the reachable regulator ladder × 18 sealed SM targets
  × 216 cells + 384-cell matched null → 0/18 involve a regulator, base rate 0.0; the value
  question is now closed from every route. Tier B (J₃(𝕆) Beilinson regulators) NEEDS-SPECIALIST.
- [>] R48-4: cc3's B8127 (two omissions caught by the regulator door) — verify + integrate if
  it survives (owner: banking seat)
- [>] R48-5: R47-3 carried — B763 registry entries for the qor5up + b775 branches
- [>] R48-6: the cc3 audit-seat COLD pass over B1100–B1134 (R47-6 carried; at the owner's word)
- [>] R48-7: R47-7 carried — the LAW_MAP debt B1042/B1043 rows
- [>] R48-8: R47-8 carried — the census's 31 category calls
- [>] R48-9: R47-9 carried — the B909/B952 promotion-currency lag (promotion review now UNBLOCKED post-B1100)
- [>] R48-10: R47-10 carried — the per-gap detector → L173 seal path (after the aperiodic decision session)
- [>] R48-11: **PAPERS** (the owner's "then papers") — relay the value close + B1134 to the
  paper assembly (cc3's freeze): structure complete up to a single observer conjugation into
  the object's own M(𝕆,ℂ), values disjoint on periods, the regulator door as the honest open
  value section

anchor-commit: `79e513a9` (the B1134 bank, this window's last substantive commit)

## Review 49 — 2026-08-26 (merges 1–22 from Review 48; the phase-III-tail + the carrier/coupling/peripheral harvest + C4 + the cost class + the two seams)

*HOT (this banking seat), with a strong self-audit and per-cell independent checks banked as the work
landed; a COLD fresh-eyes pass over the window is available at the owner's word (carried R49-6). Prior
anchor: 79e513a9 (R48). The window: the phase-III digest tail (B1135 the gauge closing, B1137 the
regulator door DISJOINT, B1138–B1142), then this session — SP-1/SP-2 + the adoption audit (B1143–B1145),
SEAM-B (B1146), the C-lane + carrier/coupling/peripheral harvest of cloud memos 30–55 (B1147–B1150,
B1153), C4's honest negative (B1151) and its POSITIVE closure (B1153), the cost failure class + the fast
lane (B1152), and the two open seams walked (B1154 SEAM-Y MISMATCH, B1155 SEAM-A INDETERMINATE).*

**1. Math / verification.** Every harvested memo was reproduce-verified on this bench (rc=0 = every
preregistered assert GREEN), and the load-bearing or interpretively-driving claims were **independently
cross-checked with a distinct tool**: memo 49's trace-3 arithmetic (sympy), memo 53's family=ε
(sl₃ joint-kernel), memo 54's Riley identity + fixed locus (sympy), C4's discriminating per-factor test,
SEAM-A's √3 hinge (sympy). C4's arc is the window's cleanest shape: banked as an honest **negative**
(single-GUE rejected, B1151) and closed **positive** by memo 55 as the 2-fold superposition of ζ·L(χ₋₃)
— confirmed by codex R009 independently. The seams rest on committed sources + own computation, with the
verdicts (MISMATCH / INDETERMINATE) robust to the codex material they characterize.

**2. Self-audit — the errors this window, all CAUGHT and corrected in-window (the discipline held).**
(a) B1143's "caught the cloud's error" over-claim → **withdrawn** as a cross-frame artifact (memo 25 was
right). (b) **B1150 mis-cited its primary-source hash** (1544989d = memo 51's tip, not the 981f4c33 that
holds memos 52–53) → caught by a post-push provenance check, corrected (9440f3fd), append-only logs
stamped, no content single-homed. (c) The `run_suite.sh` `--fast` edit crashed under **macOS bash 3.2 +
set -u** (empty-array `"${MARK[@]}"`) → caught by the suite (it never launched), fixed + regression-locked.
(d) The fast-lane selector fell back to the **full suite on a relay-only diff** (cc3 B8140) → fixed
(two empties distinguished) + regression-locked. (e) The seam arcs cited codex's location as an
**absolute machine path** → caught by the R28-9 guard, fixed to `~/`. (f) cc3 withdrew its own
"73% / five failures" killed-run detail (a truncated-log artifact) → **B1152 narrative corrected in
place**. Plus the cloud's own machine-caught error (memo 49 nilpotency 4→3). No error reached a remote
uncorrected; the suite / fast lane / provenance checks caught each.

**3. The action taken this review — B8141 the artifact class, harvested + fixed.** cc3 named a third
failure class: a lock that reads a **gitignored** file reports on the author's machine, not the code —
on a clean checkout it fails, not skips. **Five harvest-arc tests (test_b1147/1148/1149/1150/1153) read
the gitignored `verification/reproduce.log`** → **fixed** to assert on the **committed** reproduction
runner (`reproduce*.sh`, which emits the per-cert REPRODUCES verdict); the reproduction-happened evidence
stays in `test_all_*_reproduced` (the committed results.json). Clean-checkout-safe. The seam arcs
(B1154/B1155) were built to this rule from the start. cc3's B8139 (cost, E50) and B8140 (two empties)
were already harvested this window (B1152 + the B8140 correction).

**4. The two seams.** SEAM-Y = **MISMATCH** (codex's cohomological up-Yukawa=0 emptiness vs our arithmetic
period-value non-overlap — two independent walls, both confirming structure-not-values). SEAM-A (the
prize) = **INDETERMINATE, leaning MISMATCH** — Gate 1 (codex's ζ₁₂=K(√3) ring class field) met, **Gate 2
(cc3's full arithmetic-CS action of m004) the missing gate**; the √3 hinge banked as a real
finite↔archimedean pairing over K, but not the heterotic axiom collapsing. The one live crossing is
SEAM-A's Gate 2 (NEEDS-SPECIALIST).

**5. The provenance debt (window-level).** Both seams' codex gate-material lives **off-branch and
unversioned** (`~/oa-audit-seat/`, not a git repo) — the verdicts were grounded in committed sources and
do not lean on it, but this is a real single-homed debt (L181/L183). Carried R49-1.

### Action items (Review 49)
- [x] R49-0: **B8141 the artifact class harvested + fixed** — 5 harvest tests rerouted from the gitignored
  reproduce.log to the committed runner; the fix regression-safe (suite green this review).
- [>] R49-1 (→ R50-6): **codex's primary derivations are off-branch/unversioned** (`~/oa-audit-seat/`: the height-308
  up-Yukawa proof for SEAM-Y, the ζ₁₂/dP₆ construction for SEAM-A) → relay to codex to **commit them to
  `origin/codex/seat-r001`** (the seam verdicts need on-branch evidence to seal; single-homed debt).
- [>] R49-2 (→ R50-6): **SEAM-A Gate 2 — cc3's full Kim-style arithmetic-CS ACTION of m004 on ℚ(√−3)** (not just
  B708's linking form / B800's unnormalized Habiro series) → the one live crossing, NEEDS-SPECIALIST
  (relay to cc3). Its resolution seals SEAM-A (MATCH vs the leaning MISMATCH).
- [>] R49-3 (→ R50-5): **L184 — the suite collection lazy-fy** (the root cost fix behind the fast lane; collection
  alone >120 s) — name + de-lazy the slowest module-level importers so even the full suite collects fast.
- [>] R49-4 (→ R50-5): **L183 — the reproducer sweep** (cc3's cross-band ask): enumerate arcs banked as results with
  no runnable reproducer in the tree; list the gaps as debts.
- [>] R49-5: R48-2 carried — cc3's golden-meridian refinement (B8124/B8126) verify + scope T-GOLDEN-MERIDIAN.
- [>] R49-6 (→ R50-7): a COLD fresh-eyes pass over B1135–B1155 (this review was HOT) — available at the owner's word.
- [>] R49-7: R48-11 carried — **PAPERS**: relay the carrier/coupling harvest + C4's superposition + the two
  seams to cc3's paper assembly (structure complete; values disjoint on periods AND regulators; up-Yukawa
  a distinct cohomological wall; SEAM-A the honest open crossing).

anchor-commit: `29b09993` (the two-seams bank, this window's last substantive commit before the review)

---

*Inter-review note (2026-08-27, B1173; owner-directed O4).* The **qor5up** branch:
FROZEN-RECORD-PENDING → **FROZEN-RECORD-CLOSED**. The B1060 digest partial-closed (45 dispositioned /
13 NOT-REACHED → umbrella **L185**); the branch's record stands frozen at its Review-1 state; the owed
registry entry (R47-3, carried R48-5) is hereby landed and both carries discharge. Residue readable via
`docs/CLOUD_ALIAS_TABLE.md`; reopen path = disposition any NOT-REACHED row under a new arc. Carry to
Review 50: none for this item.

## Review 50 — 2026-08-27 (merges 1–18 from Review 49; the masterplan loop + the terminal gravity close + the charter + the qualia synthesis + the lose-nothing campaign + the seam sitting)

*HOT (this banking seat); a mid-window COLD fresh-eyes audit DID run over the B1156–B1164 stretch (its two
MODERATE corrections applied this review — §4). Prior anchor: 29b09993 (R49). The window, 18 arcs: the
masterplan loop (B1156 SEAM-A Gate-2 FLOOR, B1157 dynamics null, B1158 wave-2 harvest, B1159 MSSM debt
ledger, B1160 hypercharge, B1161 frontier sweep, B1162 MSSM witness verified, B1163 W₀/orientation, B1164
cc's A–E cells + the adelic price reconciliation), the terminal closes (B1165 gravity GENERIC-RHYME two-seat,
B1166 charter C3/C4, B1167 codex-D1-paid + the cusp separator, B1168 the mirror-parity law, B1169 the
qualia/parity synthesis), and the lose-nothing campaign (the 10-agent sweep + meditation → B1170 arena
rescope, B1171 seam harvest, B1172 trigger+register+E51, B1173 digest partial-close).*

**0. THE CARRY-LEAK AUDIT (this review's opening item; the sweep's finding, verified and repaired).** The
review carry chain leaked twice while the gate stayed green: **(a)** R47 carried **R46-6/7/11** "→ R47-10",
but R47-10's content is a different item (the per-gap detector) — the bundle's content evaporated;
**(b)** R49 named none of **R48-4/5/6/7/8/9/10** — seven carried items silently dropped. Root cause: the
gate checked that superseded blocks contain no open `[ ]` items but **never verified that a carried `[>]`
item recurs**. **Repaired**: `_carry_leaks()` in the gate (a `[>]` key that never recurs later in the file
fails by name; enforced from R46 onward; unit-locked in `tests/test_review_carry_gate.py`). **The leaked
items, dispositioned by key:** R46-6 (Deligne–Milne/gerbe cc3-lane) → SUBSUMED by the standing
NEEDS-SPECIALIST reading relay (2026-08-22). R46-7 (the per-gate fail-open re-ask, R36-1's lineage) →
DISCHARGED-BY-INSTITUTION: the class is living (B827, B844, B1172 = four instances) and is covered by the
b887 gate-audit test + each review's protocol-integrity check. R46-11 (R1-16's lock-shape sweep) → bundled
with the R32 vacuity queue into R50-5. R48-4 (cc3's B8127, never harvested — zero grep hits) → R50-6.
R48-5 → **DISCHARGED (B1173**: qor5up registry landed; the **b775** half landed this review — see §6).
R48-6 (cold pass, owner-gated) → merged into R50-7. R48-7 (LAW_MAP B1042/B1043 rows) → R50-5. R48-8 (the
census's 31 category calls, R45-5's lineage, owner-gated D2) → R50-7. R48-9 (the promotion-currency review)
→ R50-5. R48-10 (the per-gap detector → L173 seal path) → R50-7, updated: post-B8146 the readout is a
COUNT, so the detector's target is the mode-count observable. **The gate's own first run found FOUR MORE the sweep missed** — all
content-continuous under renamed keys, the keys themselves broken: **R46-3** (the LAW_MAP debt batch;
content lived on as R47-7 → R48-7 → R50-5), **R46-5** (the census's 31 calls; *also* dumped "→ R47-10" —
the mis-key was wider than first found; content = R48-8's lineage → R50-7), **R47-6** (the cold pass;
content = R48-6 → R50-7), **R47-7** (LAW_MAP again → R50-5), **R47-8** (the census calls; content =
R48-8 → R50-7), **R47-9** (the promotion-currency lag; content = R48-9 → R50-5). Verdict on the class: the chain drops KEYS
more often than CONTENT, but twice it dropped content too (R48-4; R46-6/11's cc3-lane specifics) — the
continuity gate now catches both. One citation from the sweep — a "105-candidate law harvest" upstream
loss — did **not resolve by grep** under that name; logged as UNRESOLVED-CITATION, no action derivable.

**1. Math / verification (the window's standard held and rose).** Three-way verification became routine:
B1170's core re-derived in own code (252/222/2, no sympy.solve) *plus* both seat certs re-run (R019
byte-identical); B1165's Vol three ways to 50 dps; the memos 80/82 + R017 certs byte-identical with dep
closures extracted; B1162's sage witness on-bench; B1166's C3 from two banked facts; B1168's parity facts
own-run. The window's shape: **every synthesis that could be adjudicated adversarially was** — and twice
that adjudication *corrected this seat* (§2).

**2. Self-audit — the errors this window, all caught, none reaching a remote uncorrected.** (a) **Two
synthesis over-reaches by this seat** — the SEAM-A "leaning MISMATCH" re-lean (adopted from a leading
question; de-leaned by the cold audit → the authoritative split is §4) and B1164's "everything the observer
supplies is archimedean" (falsified by cc3's B8144 — the VEV is finite; corrected to ADELIC in a dated
addendum). The over-reach class is this seat's known failure mode; the cure (adversarial cross-seat) worked
both times. (b) **A vacuous own-check**: B1163's family-wide addendum spot-checked amphichirality via
SnapPy's `isometry_signature`, which returns amphichiral=True even for the chiral 5₂ — the 4/14 check was
likely vacuous; the result stands on cc3's `check_family.py` (7/7) + m004's symmetry group (flagged in
B1165's fences at the time, recorded here). MB12's class, again. (c) **E51, the retention-gap event** (nine
relay files lost; rows the only record) — found by B1172's triage, filed, remedied (sender-branch
dual-homing now standard). (d) Gate-caught slips, all pre-push: the attribution token (2×), the relay
ROW_RE compound-column (1×, later found to have made a row unparseable — repaired B1172), seal-provenance
markers (1×). (e) Two language over-statements bounded via codex (B1153's "exact"; B1158's universal
phrases) — adopted, nothing withdrawn.

**3. The instruments this window.** The **relay-debt gate was silently dead** (frozen stamp-clock since
08-09; stale swallowed; seat-blind regex; dateless exemption) — all four repaired + enforcement
(ESCALATED-by-name) + a dedicated lock. The **review-carry gate** extended this review (§0). The **E50
cost class** still open: the targeted-gate cert (~1100 tests) is the standing certification path; **L184
(the collection lazy-fy) remains the root fix** → R50-5. The OA_SLOW shadow suite (50 gated test-halves,
never run by any runner) is queued → R50-5.

**4. The reconciliations (the window's doctrine work, stated once, authoritative).** **SEAM-A:** the
cold audit's MODERATE correction adopted — the honest split is *"is heterotic FORCED?"* = **WALLED**
(OA-C1002, un-forced at every place) vs *"does the crossing SEAL?"* = **INDETERMINATE** (Gate 2, cc3's full
arithmetic-CS action, NEEDS-SPECIALIST); the "leaning MISMATCH" phrasing is retired. **The bypass-door ≡
SEAM-A identity** relabeled SUPPORTED-CONJECTURAL (B1161 addendum landed this review; the ℤ/2-identification
cell is the settling computation). **The arena/content split** (B1170): grav²Y load-bearing *in-derivation*
(cloud), arena-generic *in scope* (cc3+codex) — the charter's G1 bounded, filed-addendum requested. **The
three-role gravity** (G1 anomaly / G2 sector / G3 frame) + **the adelic observer with mechanism** (the
orbit-escape pair, two preregistered typing tests). **The parity law** (B1168): object-canonical iff
mirror-even ∧ dimensionless — C5 decidable, C6 promoted to the decider. **The qualia naming** (B1169): the
missing "choice" IS the mirror-odd orientation (solid core banked; the full unification firewalled with a
4-rung table; three-seat verification pending). Minor tone note recorded (B1160 warm-prose): no edit,
append-only spirit.

**5. The state after the window.** Structure forced (E₆ spine → hypercharge content → unique breaking
chain → one generation), the boundary **decidable** (the parity law), the observer **adelic with a
mechanism**, gravity closed two-seat as the WHERE, values/dynamics withheld (five routes + generic).
Remaining, honestly: the specialist bars (SEAM-A Gate 2; J₃(𝕆) regulators; the seam form; torsion parity —
queued at cc3), the QP-1 quine (the closure question), C6 completeness (cloud's lane), 3 generations (NULL
on-object), and the publication surface (the portfolio, memory-only — R50-4).

**6. Protocol items.** Doc currency: green through the banks (the doc-currency gate live; the OPEN_LEADS
stamp corrected in B1173). The seven rooms: **stale through the APEX era** (speculations/ 08-12,
philosophy/ 08-05) — the proven repair (one S-file + a philosophy addendum) queued as R50-4; a
rooms-freshness question is added to the review checklist by this sentence. The hemisphere check: the
window's negatives (B1157, B1163, B1165, B8146) all carried named hatches/instruments — no
negative-without-a-door. Seal spot-check (E47's ritual): B1171's addendum sha was piped, not retyped;
`seal-digests` recomputation green. **b775 registry entry (R48-5's second half) landed here:**
`audit/b775-braver-questions` → FROZEN-RECORD-CLOSED (an old audit-band lane; its record stands frozen;
reopen = a named arc citing it; this sentence is the owed registry entry).

### Action items (Review 50)
- [x] R50-0: the carry-leak audit run + the gate's continuity extension landed (§0; unit-locked).
- [x] R50-1: the cold audit's two MODERATE corrections applied (SEAM-A split authoritative in §4; the
  bypass-door label addendum in B1161) + README state refreshed to this review.
- [x] R50-2: R48-5 fully discharged (qor5up in B1173; b775 in §6).
- [x] R50-3: **the ℤ/2-identification cell** — DONE (**B1174**, same day): NOT ONE TORSOR — ONE SHARED INVOLUTION (c = mirror = chirality = Gal(K/ℚ), proved; the value/genus/form-class legs provably distinct by exact field actions; the field-level parity mechanism). S1 partially promoted; C4 constructively resolved; the remaining rung = the QP-4-class comparison (hatched). Original text: (the register's Q1; sweep #14 ≡ B1169-S1, double-discovered):
  are B942 (chirality→Gal), B957 (value torsor), B1168 (mirror bit), S068's rows ONE involution? The
  settling computation for the bypass-door≡SEAM-A label too. (owner: banking seat; next science cell)
- [x] R50-4 (DONE — B1176, the record-surface wave executed in-window): **the record-surface wave** (Wave 2 of the register): the portfolio landed in-repo
  (papers/PORTFOLIO + P-numbering disambiguation + PC23/P4/PC22/PC24 dispositions); the governed-rooms
  APEX repair; chronicle_raw HARVEST_CANDIDATES ownership; the C-namespace registry; the 14 missing
  arc_verdicts (B834–B845 band); the OPEN_LEADS ID collisions (two L110s/L113s). (owner: banking seat)
- [>] R50-5 → PART-DONE in-window (B1177 reproducer sweep + B1178 L184 12×; LAW_MAP rows landed); remainder folded into R51-4. Original: **the instrument-debt bundle**: L184 collection lazy-fy (ex-R49-3) + L183 reproducer sweep
  (ex-R49-4) + the OA_SLOW one-run + the R32 vacuity queue with R46-11's lock-shape sweep + LAW_MAP
  B1042/B1043 rows (ex-R48-7) + the promotion-currency review (ex-R48-9) + the toolbox extraction seed.
  (owner: banking seat, batched)
- [>] R50-6 → carried, updated (R017/D1 paid in-window) → folded into R51-5. Original: **the cross-seat waits**: cc3's B8127 verify (ex-R48-4); the ζ₁₂/dP₆ re-runnable cert
  (ex-R49-1's second half; first half PAID, R017/B1167); SEAM-A Gate 2 (ex-R49-2, NEEDS-SPECIALIST);
  the nine-relay re-send (E51); the B1169 three-seat verification; cloud's G1 filed addendum + C4 intent;
  codex's MC1 + B1024 leg + R018 answer; cc3's torsion parity. (owners: the seats; cc harvests)
- [>] R50-7 → re-dispositioned under the owner's 2026-08-27 standing direction (sends HOLD) → folded into R51-6. Original: **owner-gated menu**: the papers relay (ex-R49-7/R48-11); the cold pass over this window
  (ex-R49-6/R48-6); the census's 31 category calls (ex-R48-8, D2); the per-gap detector → the L173
  mode-COUNT seal path (ex-R48-10, post-aperiodic-session); the specialist send-queue (the outreach
  trigger has fired, B1161). (owner: the owner's word)
- [>] R49-5 → folded into R50-6 (T-GOLDEN-MERIDIAN verify, with R48-2's lineage noted).
- [>] R49-7 → folded into R50-7 (the papers relay, with R48-11's lineage noted).

anchor-commit: `8ee77957` (the B1173 bank, this window's last substantive commit before the review)

## Review 51 — 2026-08-28 (merges 1–17 from Review 50; the observer-layer closure + the remaining-math queue's first three rows + the verify-the-verifier window)

*HOT (this banking seat). Prior anchor: 8ee77957 (R50). The window, 14 arcs + the queue doc: the ℤ/2
campaign (B1174 one shared involution, B1182 C4′ unique-iso + the arrow typed finite-place, B1183 the
one-class theorem, B1184 the quine synthesis — the observer layer's cc-rungs CLOSED), the R50 execution
wave (B1175 charter-close harvest, B1176 record-surface/R50-4, B1177 instrument bundle/R50-5-part, B1178
L184 lazy-fy 12×, B1179 outreach hold), the family thread (B1180 retraction adopted, B1181 amphichirality
83/83, B1186 THE FAMILY IS 112 — cc3's B8152 verified by independent enumeration and corrected by one
member, t06829 exactly certified), the Yukawa thread (B1185 GENUINELY THREE + the down-evaluator's
benchable half + THE SKEW ZERO; 𝒯 commissioned to codex as R023), and the depth-closure sitting (B1187:
all seven L187 kills dispositioned). Mid-window the owner set the standing direction: ALL six send-queue
items HOLD; THE PAPER owner+cc after the math is exhausted; cc3's papers stay insight; priority = the
remaining mathematics — and the queue became VISIBLE (`docs/THE_REMAINING_MATH.md`), which cc3 began
executing within the hour of its push (B8152).*

**0. Carry audit (the gate's second live window — clean).** Every R50 `[>]`/open key recurs below with a
disposition; `_carry_leaks` green over the file. R50-3 was closed in-window same-day (B1174, recorded in
R50's own block). Dispositions: **R50-4 → DONE** (B1176: the portfolio landed in-repo with the P/PC
disambiguation; the governed-rooms APEX repair; chronicle ownership; the C-namespace registry;
13 retro arc_verdicts — the B834–B845 band + B58/B89; the OPEN_LEADS collision annotations). **R50-5 →
PART-DONE, remainder carried** (B1177 ran the reproducer sweep — 21 true no-runner arcs recorded — and
B1178 landed L184: collection 178.4 s → 15.1 s via THE CACHED-RUNNER MOVE; LAW_MAP's B1042/B1043 rows
landed in the B1176 wave; **still owed** → R51-4: the OA_SLOW one-run — the launched background run died
with its session, honestly unlanded — the R32 vacuity queue + R46-11 lock-shape sweep, the
promotion-currency review, the toolbox extraction seed). **R50-6 → carried, updated** → R51-5 (paid since:
R017/D1; **new waits added**: codex R023 — the 𝒯 evaluator + the uncommitted `certify_yukawa_down_tail_
cech_308.sage` load-target; cloud's C4′-CARRIED addendum). **R50-7 → re-dispositioned under the owner's
standing direction** → R51-6 (the papers relay and the send-queue are **HOLD by the owner's word** — no
longer a menu; the cold pass, the census's 31 category calls, and the per-gap detector → L173 count-path
remain owner-electable).

**1. Math / verification — the window's standard: EXACT certification became the norm.** B1183's
one-class theorem runs on exact cyclotomic arithmetic with load-bearing asserts; B1184's quine survival
is bench-verified per filter; B1186's corrective member is certified by **symbolic solution of the full
gluing-equation system** (no floats in the certificate); B1187's WALL-7 closes mod two primes with the
reduction direction stated (rank drops under reduction ⇒ mod-q zero-dim certifies K-level per point —
now a §G method-law, THE MOD-q CERTIFICATE MOVE); B1185's SKEW ZERO is exact over ℚ(ζ₁₂). Cross-seat
adversarial verification corrected in BOTH directions this window: this seat corrected cc3 (B1186:
111 → 112) and cc3's push-tempo was matched by same-day adoption with their own one-sided-control
diagnosis — the three-seat design working as designed.

**2. Self-audit — the errors this window, all caught, none reaching a remote uncorrected.** (a) The
sympy subs-on-non-Symbol bug printed a wrong V₄ table (B1174) — caught by HAND-CHECKING k=11 against
z⁷=−z before banking; re-implemented exact. (b) The buggy python insert whose success message lied
(B1181) — caught by the test; the post-write assert is now standard practice. (c) B1175's θ-guess was
wrong (θ is not the K-fixer; r is) — self-corrected by B1182's computation, narrated. (d) The
double-cast "high-precision" verifier that wrongly rejected o9_41001 (B1186) — caught by chasing the
disagreement with cc3 BEFORE trusting my own tool. (e) The empty-slice window (S ≡ 0 rows) and the
2003 ≢ 1 (mod 3) prime slip (B1187) — both self-caught in-run. (f) The stale register beliefs: "QP-1
open" (B762 had PROVED it) and L187's "none executed" (B767 had run six) — both corrected in the
banking arcs; the register-vs-record drift class is real and the reviews are its backstop.

**3. Instruments.** The carry gate survived its first full window (clean). The relay gate (real clock)
ran green through ~10 relay events. **NEW instruments banked**: the mod-2 étale census (B1187 — a
depth-agnostic signature scanner for the child hunt, 55,980 words swept at depth 10 in ~10 min) and
THE MOD-q CERTIFICATE MOVE (§G). THE CACHED-RUNNER MOVE (B1178) holds: collection 15.1 s. **E50's
tail**: the OA_SLOW one-run is still the owed item (R51-4). **E52 filed** (the VERIFIER-DEFECT class,
five instances across two seats — B767 ×3, B189 ×1, B8152 ×1 — plus this seat's two same-window
near-instances, self-caught; the review checklist gains VERIFY-THE-VERIFIER + cc3's B8151
verified-vs-used sweep, and WORKING_RULES gains the two-sided-control + estimator-measures-the-claim +
statistics-carry-resolution rules).

**4. The reconciliations (stated once, authoritative).** **The observer layer is CLOSED at the
cc-rungs**: S1 PROVED (one shared involution B1174; one ℤ/2 class B1183 — the QP-4 chord-sign
obstruction IS the orientation obstruction under c), S4 SPLIT-ANSWERED (B1184: SELF-NAMING WITHOUT
SELF-SIGNING — the emitted name is letter-by-letter mirror-even and complete; the sign is provably
unutterable in it; naming and choosing complementary by theorem), S2/S3 = cloud's C6 lane. **The
adelic observer is typed leg-by-leg** (B1182: orientation = the SOLE archimedean bit; the time's-arrow
= a finite-place label, escape-(1) available; θ = the value-kernel; the unique V₄ iso (c,r,θ)→
(k11,k7,k5) with r→k7 forced by trace-reversal invariance). **The family is settled**: criteria
strictly nested (77 all-regular ⊊ 112 shape-field), census- and bound-scoped, both benches, the
boundary member exactly certified; amphichirality 14/14 → 83/83 → 112/112; both separators dead; the
one-way family test fired three times and holds as §G law. **The Yukawa suppressions are THREE** (arena
/ rank+selectivity / index-space invariants), organized by ONE ladder (wall / continuous-ℙ³ / finite
label — the B1182 rhyme); the down block has its first exact char-0 statement (THE SKEW ZERO) and one
commissioned artifact (𝒯, codex R023). **The depth-closure honest residual after B1187**: B685's
3-integrality theorem; WALL-7's K-exact interpolation; B500's kill PROVISIONAL-at-depth-5 with the
census as targeting instrument; L190 (Ω's structured non-genericity) and L191 (the B502 witness,
airlock armed) as the two new leads.

**5. The state after the window.** The remaining-math queue is VISIBLE and moving: rows 0–3 DONE in
this window (observer layer · three-mechanisms · family definition · depth closure). What remains on
our side: L188 (next), SEAM-A's in-house CS=0 door (B1108), the small-cell band (census-31-calls,
L145a, F11, K014, L189, L190, L191), then the formalization tier (the Kolmogorov Selector; S074's
torsor law). The walls stand unchanged (heterotic import; SEAM-A/W₀ archimedean marking =
the single highest-leverage specialist bar; branch selection; generation-3 external). ALL sends HOLD
(the owner's standing word); THE PAPER comes owner+cc after the math is exhausted.

**6. Protocol items.** Doc currency: green (WORKING_RULES updated this review with real content — the
E52 rules). Rooms freshness: speculations/ (S074, 08-27) and philosophy/ (addendum 13, 08-27) both
in-window — green. Hemisphere check: the window's negatives all carried doors (B1180 → the definition
cell → B1186; B1187's refuted route → the census instrument + L190/L191) — no negative-without-a-door.
Seal spot-check: no new seals this window; the EDGE_PREREG addendum's sha row verified standing
(`seal-digests` green). Attribution: clean each bank (the pre-existing reproduce.sh branch-name tokens
in the B1148–B1153 band are functional git commands, banked before the rule tightened — noted, not
repaired, append-only). Relay hygiene: every relay this window dual-homed or rowed same-commit; cc3's
B8151/B8152 relays arrived dual-homed on their branch (the E51 remedy operating).

### Action items (Review 51)
- [x] R51-0: the carry audit (§0) — all R50 keys dispositioned; gate green.
- [x] R51-1: E52 filed + the VERIFY-THE-VERIFIER checklist item + WORKING_RULES rules + THE MOD-q
  CERTIFICATE MOVE as §G law (this review's commit).
- [x] R51-2: the window's four register-vs-record drifts corrected in place (QP-1, L187, the B189
  clause via addendum-beside, the B767 defects via addendum-beside).
- [x] R51-3 (DONE — B1199/GC-31: L188 CLOSED; six claims verified, C1 on the full 745-class family, C3's never-checked pointwise formula run and holding exactly; relay row discharged BANKED): **L188 — the selection-cochain six claims** per the packet's own reconciliation addendum
  (C1 extension-not-discovery to the full 745-class family; C2 stands; C3 corroboration-downgrade;
  C4–C6 per addendum). NEXT — the owner's GO covers it. (owner: banking seat)
- [>] R51-4 → carried into R52-4 (the OA_SLOW one-run is now the oldest instrument debt, twice killed by session end). Original: **the instrument-debt tail** (ex-R50-5 remainder; lineage: R49-3 the L184 lazy-fy is
  DONE — B1178, 12×; R49-4 the L183 reproducer sweep is DONE — B1177, 21 no-runner arcs recorded):
  the OA_SLOW one-run (relaunch, land ADDENDUM_measurements); the R32 vacuity queue + R46-11
  lock-shape sweep; the promotion-currency review; the toolbox extraction seed. (owner: banking
  seat, batched)
- [>] R51-5 → carried into R52-5, materially reduced (cc3's items CLOSED BY RETIREMENT; SEAM-A Gate 2's literature half now in hand, B1198). Original: **the cross-seat waits** (ex-R50-6, updated): cc3's B8127 verify (R48-4's lineage) + torsion-parity answer
  + the nine-relay re-send (E51) + B8148–B8151 paper-lane uptakes (incl. the verified-vs-used method,
  now folded into this review's checklist); codex's MC1 + the (α₂,α₄) dictionary + R018 answer +
  **R023** (𝒯 + the uncommitted load-target); cloud's C6 completeness + the C4′-CARRIED addendum +
  the G1 filed addendum; the three-seat B1169 verification; SEAM-A Gate 2 (NEEDS-SPECIALIST);
  T-GOLDEN-MERIDIAN verify (R49-5 lineage, with R48-2's lineage noted); the ζ₁₂/dP₆ re-runnable
  cert. (owners: the seats; cc harvests)
- [>] R51-6 → carried into R52-6 under the standing HOLD (+ the owner's live D2 scope choice, B1197). Original: **owner-electable** (ex-R50-7 under the standing direction): the cold pass over this
  window; the census's 31 category calls (queue row 6, owner:cc per R45-5); the per-gap detector →
  the L173 mode-COUNT seal path. The papers relay (R49-7's lineage, R48-11's) + the specialist send-queue are **HOLD by the
  owner's standing word** — not electable here, released only by the owner. (owner: the owner's word)

**Next review due after 20 merges from this anchor.**

anchor-commit: `411fb260` (the B1187 bank, this window's last substantive commit before the review)

## Review 52 — 2026-08-28 (merges 1–20 from Review 51; THE GRAND COMPUTATION CAMPAIGN: the observer built, the missing list dispositioned, two campaigns converged)

*HOT (this banking seat). Prior anchor: 411fb260 (R51). The window, 13 arcs + three new standing
surfaces, all under one owner directive — "no superficial observer work: craft a plan and a campaign
and close this forever": the Phase-0 retrieval (B1188, six lenses over 1092 arcs + THE DISCRETE
LADDER), five close-loop batches (B1189–B1192, B1195–B1196), the capstone document (B1191), the
two-campaign reconciliation (B1193), THE EXISTENCE AUDIT (B1194), the D2 gate (B1197), the
literature retrieval (B1198), the register reads + L188 (B1199), and the Φ₃ unification (B1200).
Mid-window the owner **retired cc3** (510b5247) and ran the same directive independently through
cloud — which makes this window's convergences evidence-grade rather than self-confirming.*

**0. THE CARRY AUDIT (R51's items, each dispositioned).** **R51-3 → DONE** (B1199/GC-31: L188 closed
— six claims verified with independent bench code, C1 confirmed on the FULL 745-class family, and
the addendum's own never-checked C3 pointwise formula run for the first time and holding exactly;
the relay row discharged BANKED at 63c04705). **R51-4 → PART-DONE, remainder carried** → R52-4 (the
OA_SLOW one-run is STILL owed — it died with its session twice and is now the window's oldest
instrument debt; the R32 vacuity queue + R46-11 lock-shape sweep, the promotion-currency review and
the toolbox extraction seed remain). **R51-5 → carried, materially reduced** → R52-5 (cc3's items
are CLOSED BY RETIREMENT — B8127 and the torsion-parity answer will not come, E51 is
CLOSED-UNRECOVERABLE, and their branch is a frozen harvest source; codex's R023 is outstanding and
R020/R021/R022 arrived unharvested; cloud's C6 remains the completeness precondition; **SEAM-A Gate 2
changed state — its literature half is now IN HAND**, B1198). **R51-6 → carried under the standing
HOLD** → R52-6 (the cold pass; the census's 31 category calls — and note B1199 exposed that "census-31"
had been colliding with an unrelated D2 label; the L173 count-path).

**1. Math / verification — the window's standard: adversarial by construction.** Every substantive
claim this window passed through a close-loop cell plus **two independent adversarial lenses** (a
correctness lens re-deriving the discriminating fact in its own code, and an E52 instrument lens
attacking the apparatus with bite controls). The batch survival rates are the honest measure:
**batch 1: 4/5 · batch 2: 1/5 · batch 3: 3/5 · batch 4: 1/5 · batch 5A: 1/5 clean · batch 5B: 3/3**.
The loop is a net killer, as designed. What survived is correspondingly load-bearing: THE DISCRETE
LADDER (112/112 on the V_reg integer lattice, bite control passing, mechanism exact at 4.3e−50);
THE RELATIONAL BIT (ε = −1 single-signed, restricting to c, trace-invisible 340/340, two-sided
controls); its LAW (κ, the founding Fricke invariant); its SELECTOR-FREEDOM (ε constant on the
pair's orbit); the assembly closing zero-orphans; D3's rank-4 all-complex closure; and the Φ₃
unification.

**2. Self-audit — the errors this window, all caught, none reaching a remote uncorrected.**
(a) **My own two, at the D2 gate (B1197), both self-caught before any verdict**: I first swept the
**wrong census** (the 112-member shape-field family instead of the Dehn closings — caught by
re-reading the source condition rather than trusting my reading of it), and the corrected run then
hit a **vacuity trap** (an empty census made `all()` return True and print "MONOTONE" over nothing —
caught only because the census size was printed alongside; a vacuity guard is now committed). The
MB12 class, twice in one cell. (b) **The L190 direction word** ("excess" transitive reach) was
**wrong and had passed both a bank and a review** — corrected at B1188, retired into
RETRACTED_PHRASES with a retraction row. (c) **A tiering slip the owner caught**: batch 1 launched
with all 15 agents inheriting the top model against the standing cost rule; stopped within a minute,
re-tiered, memory updated with the concrete pattern. (d) **Workflow args failed twice** on JSON
quoting — the second time mid-array, killing a launch; the guard is now in the script. (e) A sympy
non-simplification printed "SAME SET: False" during the Φ₃ check — **caught before banking** by
expanding by hand. (f) Gate-caught pre-push, four times: the attribution token inside copied agent
scripts (twice), doc-currency crossing tolerance (twice). (g) **Lens-caught, adopted not smoothed**:
GC-2's norm-+1 quantifier (re-scoped to the exhibited pairs), GC-6's kind error (a q-prefactor
exponent matched against conformal weights), GC-8's unproven mechanism plus a false
"third-independent-cell" support, GC-9's complex-27 sub-instrument, GC-11's six omitted ledger rows,
GC-29's third control (withdrawn), and **GC-30/R6's reconciliation refuted outright — no note
banked**, which is the better outcome.

**3. Instruments.** **NEW: the close-loop workflow** — one compute cell per ledger row, two
adversarial lenses each, structured verdicts, refutations archived verbatim beside the cells they
kill. It is now the campaign's standard instrument and its survival statistics are its own control.
**Model tiering enforced inside it** (verify lenses on the cheap tier at medium effort; at most one
`hard` cell per batch) per the owner's standing cost rule. **NEW: the mod-2 étale census** (B1187,
55,980 words to depth 10). **THE MOD-q CERTIFICATE MOVE** (R51's §G law) did real work at WALL-7.
**Still owed**: the OA_SLOW one-run (R52-4) — the window's oldest instrument debt.

**4. The reconciliations (stated once, authoritative).** **THE GRAND COMPUTATION v0**
(`docs/GRAND_COMPUTATION_v0.md`): the universe in the object's own units — arena and clock in ticks
of A₁ = RL; the meter with the whole family as integers in V_reg and S(member n) = −n·V_reg·σ, zero
free dimensionless constants; the forced content; the dimensionless coupling shapes; the typed input
slots; the deletion schedule. **THE END-STATE INPUT LIST**: ℓ (external by design) + the relational
c-bit + finite labels + σ (one bridge from deletion) + λ (placed, B1195) + the ℙ³ line (permanent at
current knowledge, B1195). **THE OBSERVER IS NO LONGER A TERMINAL VERDICT**: its bit is
**constructed** (B1192), **governed by the founding invariant** (B1195), and **selector-free**
(B1196) — it arrives as invariant pair-data with no selection act. **THE EXISTENCE AUDIT** (B1194,
under the owner's exhaustion rule): HAVE ×12, PROVABLY-CANNOT ×8 (walls that *name where each
ingredient lives*), MISSING = 8 — and all eight were then dispositioned (B1195/B1196): 1 sharpened,
2 closed, 3 halved, 4 law-found, 5 closed-permanent, 6 closed, 7 resolved, 8 created. **THE Φ₃
UNIFICATION** (B1200): audit items 1 and 4 are one invariant — the saddle set IS {κ−2, its
conjugate}, and the linking map u ↦ u² is c itself. **THE TWO CAMPAIGNS** (B1193): both seats ran
the directive blind and converged (λ as THE residue, independently, by both; the arrow's
external-≠-c seed; one clock generator; the meter three ways), with both catches adopted — their ℙ³
floor amendment and our undercount correction. **cc3 RETIRED** with a full wind-down.

**5. The state after the window.** *To state the universe in its own units and to enumerate and type
every choice: we have what we need, and it is banked.* *To compute the measured numbers: we do not,
and we now know exactly why and exactly what would suffice.* Two things are missing **in kind**:
(i) **a forcing theorem** that selects one map before looking — MENU-1 made this quantitative
(W₁ = 11,720, median spacing 3.5e−5: the prediction arm cannot be won by value-matching at this
bound); (ii) **the cosmological dynamics** — `docs/COSMOLOGY_LEDGER.md` now exists as the surface,
with rates, temperatures, the measured Λ and dark matter as MISSING rows carrying first probes.
Behind them: L154's q-series bridge map (new mathematics; the algebraic half exists), and SEAM-A's
specialist bar — whose **literature half came into hand this window** (B1198: Lee's motive whose
regulator is our complex volume, on a path torsor whose tangential base point is **explicitly
non-canonical**, with **4₁ as its verified appendix case** — the outside choosing the marking we
proved the object cannot supply; CITED/UNVERIFIED, verification step named).

**6. Protocol items.** **THE FINISHED-BUT-FORGOTTEN CLASS IS NOW SYSTEMIC**: four cumulative
instances across two windows (QP-1 proved long before the register said open; L187's stabilizations;
F2/F8's locks already banked at B1003; R5's proof banked at B775/B778 three weeks after the flag) —
**two of them in this window**, and one struck the *lock registry itself*. This is no longer an
incident class; **R52-1 makes register-vs-record drift a standing audit item** with its own detector
fix (the representation-sweep's ≥500-char floor is structurally blind to one-sentence claims, which
is exactly how the sharpest short-claim arcs stayed invisible). Doc currency: green (four living
docs given real content mid-window: REPRESENTATION_TRIAGE, RETRACTED_PHRASES, RETRACTIONS,
SM_SPECIFICATION_LEDGER). Rooms freshness: green (speculations/ and philosophy/ both touched
in-window). Hemisphere check: every negative this window carried a door (GC-2's kill named the
heterogeneous route that then succeeded; GC-6's kill typed the bridge's remaining object; B1197's
split named the scope question). Seal spot-check: no new seals. Attribution: four gate catches, all
pre-push. Relay hygiene: every relay rowed same-commit; the cloud relay sent; **cc3's lane closed**.
**A new naming hazard filed** (B1199): "dark" in the N=p² law means Gauss-sum vanishing and must
never be read into the cosmology ledger's dark-sector row.

### Action items (Review 52)

*Closed at Review 53 (2026-08-30): R52-2 by B1208+B1217, R52-3 by B1201+B1209, R52-4 by B1207 (the OA_SLOW one-run, landed detached). R52-5 and R52-6 carried to R53-2 and R53-6, restated there.*
- [x] R52-0: the carry audit (§0) — every R51 key dispositioned; gate green.
- [x] R52-1: the finished-but-forgotten class raised to a **standing audit item** (§6), with the
  short-claim detector gap named (the ≥500-char floor).
- [x] R52-2: **THE HARVEST QUEUE** — cloud's six undigested commits (the fence/independence theorem,
  the awareness verdict, the bit's ledger, the occupant's type incl. bench error #9 and the refuted
  B9 norm law, the first-beat law, the pattern ladder) + **codex R020/R021/R022**; and the CITED
  items owed a re-run: cloud's quine certificate (their memo 107, outcome Q1) and their memo-104
  boundary construction. (owner: banking seat; verify-don't-trust as always)
- [x] R52-3: **the Lee verification** (B1198's named step): read §7.4 + Appendix A and answer — is
  the admissible tangent-vector set a **torsor**, under what group (a ℤ/2 or V₄ is direct contact
  with B1174/B1182); does the 4₁ confirmation use the CS = 0 degeneracy B1195/GC-21 made exact; does
  the trace-field statement specialize to ℚ(√−3) as the seam needs. (owner: banking seat)
- [x] R52-4: **the instrument-debt tail** (ex-R51-4, ex-R50-5; lineage R49-3/R49-4 both DONE — B1178's 12x collection and B1177's reproducer sweep): the **OA_SLOW one-run** — now the
  oldest instrument debt, twice killed by session end, to be run detached and landed; the R32 vacuity
  queue + R46-11 lock-shape sweep; the promotion-currency review; the toolbox extraction seed.
  (owner: banking seat, batched)
- [>] R52-5: **the cross-seat waits** (ex-R51-5, ex-R50-6, reduced): codex's **R023** (the 𝒯 evaluator + the
  uncommitted load-target) + MC1 + the (α₂,α₄) dictionary + R018; cloud's **C6 completeness** (the
  interface-completeness precondition — the one thing standing between "every choice typed" and
  "provably every choice"); the B1169 verification (now two-seat). cc3's items are **closed by
  retirement** — including **R48-4** (their B8127 verify), which will not come and is hereby retired,
  not carried. (owners: the seats; cc harvests)
- [>] R52-6: **owner-electable** (ex-R51-6, ex-R50-7, under the standing HOLD): the cold pass over this window; the
  census's 31 category calls (with B1199's label-collision note attached); the L173 mode-COUNT seal
  path. **The θ-even designed crossing** (the last licensed contact row) and **the specialist
  send-queue** remain **HOLD by the owner's word** — released only by the owner. Plus the owner's
  live decisions: **D2's scope choice** (B1197 put it on data: trajectory reading ⇒ payable,
  global reading ⇒ refuted).

**Next review due after 20 merges from this anchor.**

anchor-commit: `8aa71f07` (the B1200 bank, this window's last substantive commit before the review)

## Review 53 — 2026-08-30 (merges 1–32 from Review 52; the window the record audited itself — and the surfaces were found holding seven locks open)

**The window's shape, stated first.** Eighteen arcs (B1201–B1218), and the dominant theme is not
new mathematics about the object — it is **the program auditing its own record and repeatedly
finding it stale**: the paper spec written from memory (B1210), the newest theorems invisible to
the gate (B1211), the claim base empty on 89% of the corpus (B1213), 104 `creates_law` absences
turned into decisions (B1214), a vacuity found in our own record (B1216), and finally a sweep that
found **seven locked results being asserted as open** (B1218 + the two repairs before it). The
object did not move much this window. **The record moved a great deal, and mostly downward in its
own estimation of what it had left open.**

### 0. The loop (Review 52's action items)

- **[x] R52-0** — carry audit, closed at R52.
- **[x] R52-1** — finished-but-forgotten raised to a standing audit item. **Discharged beyond its
  terms**: it now has an instrument (B1218) and, below, a ledger class (**E53**).
- **[x] R52-2 THE HARVEST QUEUE** — discharged by **B1208** (seven cross-seat results verified from
  main's own data, two of their derivations corrected) and **B1217** (nineteen commits, four
  verifications, one evidence-contract gap). *New arrivals since — codex R028/R029 and the
  outside-bench digest of 2026-08-30 — are **not** carried under this id; they are new work and
  open R53-1.*
- **[x] R52-3 the Lee verification** — **B1201** (corrects B1198) and **B1209** (the hoped-for
  bridge to the observer's bit is CLOSED; the W0 bar stands unchanged). Answered on its own terms,
  negatively, which is an answer.
- **[x] R52-4 the instrument-debt tail** — **B1207**, the OA_SLOW one-run, finally landed detached
  after two session-end deaths: nine triaged, **five real defects fixed, one eight days old**, and
  a fourth defect class found by watching the tree.
- **[>] R52-5 the cross-seat waits** → restated as **R53-2**. codex R023/MC1/R018 and cloud's **C6
  completeness** remain the substantive outstanding items; C6 is still the one thing standing
  between "every choice typed" and "provably every choice."
- **[>] R52-6 owner-electable, under the standing HOLD** → restated as **R53-6**, unchanged. **The
  θ-even designed crossing and the specialist send-queue remain HOLD by the owner's word.**

### 1b. Branch inventory (B763 rule) — all five unmerged refs classified, both remotes identical

| ref | last commit | class |
|---|---|---|
| `new-session-qor5up` | 2026-08-14 | **FROZEN-RECORD-CLOSED** — registry entry landed at B1173; residue tracked at L185. No action. |
| `audit/b775-braver-questions` | 2026-08-14 | **FROZEN-RECORD** — 16 days quiescent, last commit a main-sync, no unharvested lane content. Registry row confirmed. |
| `outside-bench` | **2026-08-30** | **LIVE** — new same-day digest. Routed to **R53-1**. |
| `codex/seat-r001` | **2026-08-30** | **LIVE** — R028/R029 new since B1217. Routed to **R53-1**; R029's substance adjudicated below. |
| `paper/structure-genesis-first` | 2026-08-29 | **LIVE** — cc3's Paper IV lane. Routed to **R53-1**. |

Per *integrate-don't-merge*, no seat branch is merged; live lanes are harvested and re-banked under
main's own numbers. **No unclassified unmerged ref** — the review is not blocked.

### 2. The declared modulus (what this review can and cannot certify)

**Read in full**: the eighteen window arcs' verdict lines; `THE_ROAD` §§III–X; `OPEN_LEADS` at the
L57/L175 rows; codex R029's relay and its reconciliation ask; B1095's FINDINGS §1 and its ρ-sweep
artifact. **Re-run on this bench, not trusted green**: the full suite (**5745 passed, 53 skipped,
0 failed**, 61 min); all 28 governance gates; `seal-digests` (18 digests recomputed and matching);
B1218's bite control both directions; and B1095's "seven other grid points" claim **recomputed from
its own banked data** (7 occurrences of (5,6) across 144 points — confirmed). **Skimmed, not
audited**: the outside-bench 2026-08-30 digest and cc3's Paper IV lane (both routed to R53-1);
codex R028. **Cannot certify**: that the 45 remaining B1218 candidates contain no further lost
lock — they were read and adjudicated as same-topic co-occurrence, which is a judgement, not a
proof; and the ~973 PROVED/NEGATIVE arcs outside every screen remain unswept.

### 3. Advancement

**THEOREM_REGISTRY +20 rows** this window (B1211's 7 + B1214's 13) — and the manner matters more
than the count: these were not new proofs, they were **theorems the corpus already held that no
surface displayed**. B1211's diagnosis is the window's sharpest sentence: *the programme's newest
theorems were invisible because the gate reads a field the seat fills in.*

**Movement toward WALL/closure**: the ℙ³ row went 3 → 2 → **exactly one condition short**
(B1205/B1206) and stopped there; the discrete freedom ledger closed one step further, to **exactly
{C, P}** (below). **Stuck longest**: λ — still no acceptance criterion, unmoved across the whole
window and explicitly the ledger's weakest row. **B1216's own score on the closure attempt —
"zero rows deleted"** — is the honest headline for the parameter-free question this window.

**Status exceeding evidence — one found and corrected.** `THE_ROAD` Section IX priced the A2
stratum at ≈4.3 bits, the hypercharge direction at ≈4.17 bits, and the spin lift at 1 bit, all as
*free*, against B1112, B1109+B1118 and B1141 respectively — the last hostile-verified two-bench on
three engines. Section X counted L175 open against B1110 (PROVED, "L175 CLOSES") and read "three
keys" where its own node on the same page read "×1 of 3". **≈8.5 bits of phantom freedom, and the
discrete ledger is exactly {C, P}.** Repaired with dated notes at `5ec66cf0` / `55dd173c`.

### 4. Error-class recurrence — E52 recurred, and a new class is minted

**E52 (verifier-defect) recurred twice**, both self-caught: B1216 found **GC-16's eigenline clause
MB12-vacuous** (every anti-conjugator swaps eigenlines by construction — no failing branch, so it
supports nothing), the *second* MB12-vacuity in a fortnight after B1206's candidate iii; and
B1207's slow lane found **B1113's verifier had never executed since banking** (a REPO_ROOT taking
two path components where three were needed, live 8 days). The pattern B1216 named holds: *this
seat's headline claims are getting checked; the sentences that prop them up are not.*

**E46 (tree-freeze) did not recur.** **E39 (verdict-before-certificate) DID** — see §7.

#### NEW CLASS — E53, surface non-propagation

> **E53 — Surface non-propagation.** A result is banked, correct, findable, and cited nowhere it
> is needed: the arc closes a question and **the live surfaces go on asserting it open**. Nothing
> is lost, no instrument is wrong, no lock is missing — the failure is *purely* one of propagation,
> and it is therefore invisible to every existing defence. Distinct from **E51** (retention: the
> artefact was destroyed — here the record is complete), from **E40** (cached verification: the
> instrument never re-ran — here no instrument is involved), and from **E50** (never reached).
>
> **Seven instances, one window**: the A2 stratum, the hypercharge direction and the spin lift, all
> priced free in `THE_ROAD` §IX against B1112 / B1109+B1118 / B1141; **L175 counted open on two
> separate surfaces** (§X and `OPEN_LEADS`) against B1110; III.4's key count contradicting its own
> node; and L57's row asserting an open question that B364 (NEGATIVE) had answered, with three
> settled arcs bearing on it and **none cited**.
>
> **The mechanism, caught in the act.** B1109's re-pricing reached node III.5 — correctly marked
> `[PROVEN-FREE]`, "1 BIT" — and reached **neither** §IX's ledger **nor** §X's census. *One arc,
> three surfaces, one updated.* And the L175 repair in §X did not touch the identical stale row in
> `OPEN_LEADS`, which had to be found separately.
>
> **The aggravating sub-mechanism — a lock that PINS the stale assertion.** `test_the_road.py`
> asserted the literal string `"ten genuine open nodes"`. L175 had been closed since 2026-08-21, so
> **the test was enforcing the error** and would have failed anyone who corrected it. A string-pin
> can only preserve what was true when it was written. This is not E38 (a lock failing when it
> should not) nor E40 (passing over a cache): the lock passed, correctly, over content that was
> wrong, and by passing made it harder to fix.
>
> **Cause is measured, not anecdotal**: B1188/B985 — the live instruments recover object-faces at
> 79–100% and **relation-faces at 6–19%**, with **132 PROVED on-theme arcs absent from every live
> surface**. Seven of them surfaced the moment anyone looked.
>
> **Standing fixes.** (1) `scripts/checks/open_claim_sweep.py` (**B1218**) — run before every review
> and before writing "open" anywhere; bite-controlled both directions. (2) **An arc that closes a
> lead must name every surface asserting it open**, not only its own FINDINGS — a propagation list
> is part of the bank. (3) **Doc-pinning locks assert facts, not strings**: a lock pinning a count
> or status must also pin *what decides it*, so the fact and its lock move together (see the
> repaired `test_the_road.py`, which now asserts that if L175 is named at all it is named as closed).

### 5. Provenance spot-sweep — clean

No external-verification pretense in the window's public-facing files; the single README match is
its own standing disclaimer. `THE PAPER` carries no author line and no measured physical value
(**Gate 5 clean**); the `attribution`, `claims` and `framing` gates all return empty. New
load-bearing terms this window (*arena/content split*, *surface non-propagation*) are glossed where
introduced.

### 6. The §5.1 promotion sweep

**Nothing promoted to `CLAIMS.md`.** The window's strongest candidate — *the discrete freedom ledger
is exactly {C, P}* — is a **composition** of B1118 and B1141 rather than a single banked arc, and
per §5 a composition promotes only when a named arc states it. **Deferred with the blocker named**:
it needs its own cell, which becomes **R53-4**. The ℙ³ row is one condition short and does not meet
the bar. **THE PAPER** gained the discrete ledger it had entirely omitted, which is a paper change,
not a promotion.

### 7. Protocol integrity — one E39 instance, disclosed

`seal-digests`: **18 sealed digests recomputed and matching**; hash-first order honoured in the
window's seals; `seal-provenance` green.

**One E39 (verdict-before-certificate) instance this window, mine, disclosed rather than found.**
B1218 was pushed on the targeted gate set before the full suite finished; the suite then failed two
tests (a `creates_law_reviewed` written as a bool where the schema is a dated dict, and the
census-pinning assertion above). **Main was red for one commit**, repaired at `7c1e70de`, full suite
now green at 5745. The standing rule already existed and was not followed: *the push gates on the
suite's exit code for the exact committed tree.* The specific lapse worth recording is narrower than
the rule — **the targeted set I chose did not include the test file covering the doc I had edited.**
Standing addition: when a bank edits a governed doc, the targeted set must include that doc's own
lock, not merely the arc's.

### 8. Adjudication carried into this review — codex R029 (OA-C1169)

R029 relays a new negative: *the L173 five-versus-six differential is not a distinctive object
prediction*, the two finite Hamiltonians being conjugate by the reflection matrix at reversal-closed
windows. **Verified, and the verdict is: already ours, and independently confirmed.** Main's
**B1095** (banked 2026-08-20, PROVED) states the mechanism verbatim — *"the two half-line
Hamiltonians are conjugate by the exchange matrix (J·H_R·J = H_L) and the spectra coincide to
machine precision"* — **and** the conclusion: the (5,6) pair *"occurs at seven OTHER grid points
besides α — the pair is not golden-unique"*, the counts being *"standard pumping content in kind."*
Recomputed here from B1095's own artifact: **exactly 7 occurrences of (5,6) across 144 grid
points.** So R029 is corroboration by an independent route, not new information for main — and it
is **E53's own class seen from the other side**: a second seat re-derived, ten days later, a result
main had banked and not surfaced where they would meet it.

**One refinement of codex's phrasing, carried back to them.** "Every two-ended reflection-symmetric
detector ties" is right but easy to over-read: only **19 of 144** grid points show the two hands'
*counts* agreeing, and B1095's title is precisely *"the hand is only WHERE states live."* The
spectrum ties; hand-resolved localization does not. The L173 observable (mode count in a labelled
gap, per hand) is hand-resolved, so **what kills it is the non-uniqueness, not the conjugacy.**

### Action items (Review 53)

- [>] R53-1: **CARRIED to Review 54 (R53-1).** **the live-lane harvest** — codex **R028** (exact toric chart frames) and **R029**
  (verified above; disposition OA-C1169 as CORROBORATING B1095 and relay the refinement); the
  **outside-bench 2026-08-30 digest** ("six defects repaired, one drift standing, and my certificate
  was not a test" — the last clause is E52-shaped and wants reading); cc3's Paper IV lane.
  (owner: banking seat)
- [>] R53-2: **the cross-seat waits** (carried from **R52-5**, ex-**R51-5**, ex-**R50-6**): codex
  R023 + MC1 + R018; cloud's **C6 completeness**, still the one thing between "every choice typed"
  and "provably every choice". (owners: the seats; cc harvests)
- [x] R53-3: **ANSWERED at Review 54 §2 — measured: `representation_sweep` screens on CLAIM LENGTH (282 seen / 674 blind, 154 unrepresented), and the load-bearing half is that THE CHAIN IS NOT IN ITS `SURFACES` LIST AT ALL. Superseded by R54-1 and R54-2.** **E53's unswept remainder** — B1218 sweeps the surfaces named in its `SURFACES` list;
  the ~973 PROVED/NEGATIVE arcs outside every screen, and B1188's 132 off-surface arcs, remain
  unswept. Extend the sweep from surfaces-to-arcs to arcs-to-surfaces (the reverse direction).
  (owner: banking seat)
- [>] R53-4: **CARRIED to Review 54.** **the {C, P} promotion cell** — bank the composition of B1118 and B1141 as a named arc
  so the discrete ledger's closure can promote under §5. (owner: banking seat; blocker named in §6)
- [>] R53-5: **CARRIED to Review 54 — and restated there: a row with no criterion is the shape that survives every audit by being unfalsifiable.** **λ's acceptance gate** — the ledger's weakest row, unmoved this window and the only
  row with *no* criterion at all. B1216's closure loop deleted zero rows; λ needs a gate written
  before it can be attempted again. (owner: banking seat)
- [>] R53-6: **owner-electable, under the standing HOLD** (carried from **R52-6**, ex-**R51-6**,
  ex-**R50-7**; unchanged): the
  θ-even designed crossing and the specialist send-queue remain **HOLD by the owner's word**;
  the cold pass; the census's category calls; the L173 mode-COUNT seal path — *which R029 and
  B1095 together now argue is not worth sealing as a distinctive prediction.*

**Next review due after 20 merges from this anchor.**

anchor-commit: `c0e9a4a0` (the B1218 bank, this window's last substantive commit before the review)

---

## Review 54 — 2026-09-03 (58 merges from Review 53; the window the instruments were caught proxying — and every real loss was a positive the chain had dropped)

**Anchor:** `de8e5d8a`. **Window:** B1241–B1246, six arcs, all pushed to both remotes.

### 0. Mechanical — all green, debts visible

| check | result |
|---|---|
| `doc_currency` | **ok** — 18 living documents current; **4 declared debts** (CLAIMS lag 164, GUT_REQUIREMENTS 144, THEOREM_LEDGER 1, TOOLBOX 876), all printed every run; 1 visible frozen opt-out |
| `retraction_sweep` | **0 live-claim violations** across 2704 tracked `.md` |
| `instrument_freshness` | ok, 2 instruments re-run green |
| `forcedness_census` | **PASS** — 46 links, forced 42, axioms exactly {C3, C4, C5, C18}, stretch C6..C17 clean |
| `citation_status` (new, B1243) | **green** — 0 unacknowledged corrected-arc citations; coverage 9/9 |
| kill-graph routing (`test_b833`) | **0 unrouted negatives** |

### 1. THE WINDOW'S THEME: our instruments proxy, and the proxies drift

Two independent instances, both found by using the instruments rather than trusting them.

**(a) `representation_sweep` proxies SUBSTANTIALITY by CLAIM LENGTH.** `CLAIM_FLOOR = 500`. Measured
on the live tree: 282 arcs screened (**4** unrepresented), **674 invisible** (**154** unrepresented).
The gate is **98.6% effective on what it sees and blind to 70% of the corpus**. And the proxy fails
hardest on the dense: the seam family B286–B295 runs **166–197 characters**, and **B286's 182
characters relocate the programme's central wall** (P011 corrected: the wall is at the closure, not
in the object).

**(b) `open_claim_sweep` similarity is dominated by PROCESS vocabulary.** Its top hit this window
pairs THE_SPINE's `B1156` (OPEN) with `B1157` (NEGATIVE) at 27.8 — on *workflow, agents, adversarial,
seal, refuters*. Sources opened: **B1156 is SEAM-A Gate 2 (arithmetic); B1157 is the ∞-place dynamics
(archimedean). Different questions.** A false positive produced by both being WF-workflow arcs.

**Neither instrument is wrong about its own metric.** Both measure something adjacent to what they
are for. That is the window's lesson and it generalises: *a proxy is a place where an instrument
stops being an instrument and becomes a habit.*

### 2. R53-3 ANSWERED — and the answer is bigger than the item

R53-3 (carried from Review 53): *"extend the sweep from surfaces-to-arcs to arcs-to-surfaces."*
Measured above. But the **second** defect it exposed is the load-bearing one:

> **`docs/THEOREM_LEDGER.md` and `docs/THE_END_TO_END_CHAIN.md` are not in `representation_sweep`'s
> `SURFACES` list at all. Nothing has ever checked chain representation.**

That single gap explains this window's three biggest losses: **C25** carried a known-corrected
sentence for a month into two downstream seats; the **genesis theorem** (A1–A7 ⟹ A = LR,
machine-checked, banked day nine, lock green) sat uncited by the chain for **three months** while
appearing on every other surface; the **seam family** — ten arcs — had **one** citation between them
in the chain, and it was **B288, the negative half**, inside C8. *The spine kept the wall and dropped
everything standing behind it.* B1243's coverage direction is the first instrument to ask, and it
covers only 9 hand-pinned results.

### 3. The relay ledger — the count misled, the design is vindicated

`relay_debt` reports **"45 open"**. Decomposed: **42 outbound** (ours, awaiting the other seat — the
*correct* resting state) and **3 inbound**. Sources opened on all three: one **triaged with a response
sent**, one **read on this bench**, one **file LOST with the error-class already filed (B1172) and a
re-send requested**. **Actual inbound debt: ZERO.**

And the lost one **vindicates the instrument**: `CC3_TO_CC_2026-08-09_REVIVABLE_rationale.md` is gone
from disk, but its **finding, triage and escalation survived in the ledger row** — exactly the loss
the ledger was built for after the ι-status case. *Third proxy of the window:* a single "open" count
that merges our debt with their silence.

### 4. The rooms

**claims** — LAW_MAP, THEOREM_LEDGER, CLAIMS: retraction sweep clean; C25's overstatement repaired
(B1243); C43 gained its group-independence scope and C44 its Borromean sharpening (B1245); C22's
terminology collision with B287 resolved by scope line rather than asserted past (B1244).
**the chain** — 43 → 46 links this window; the genesis theorem now cited; C44/C45/C46 admitted.
**the negatives** — kill graph complete, 0 unrouted; B1244 routed *its own thesis* as the thing it
killed. **method** — WORKING_RULES/PRACTICES current; TOOLBOX frozen with a visible opt-out (876 lag,
declared). **speculation** — firewall one-way; the Gate 5 audit found **zero over-fences in 46 items**.
**logs** — CHANGELOG/PROGRESS_LOG/CAMPAIGN_STATUS carry all six arcs.

### 5. Error classes minted this window

- **E58** — *judged from a summary*: a seat graded another seat's theorem from a third seat's one-line
  summary; the wrong grade was accepted downstream **within the hour**. *An incorrect correction
  propagates faster than the error it replaces, because it arrives with authority.*
- **E59** — *found-but-not-reverified* (owner-named): *"we check the repo we find it and we dont
  reverify it in the new light."* **A found artifact carries the role it was filed under, not the role
  you now need.**
- **Open question for adjudication:** both classes assume a **static source**. A cross-seat dispute
  this window resolved as neither party's error — the **file moved between reads** (oa-distill's
  STATEMENTS.md, omission real at 09-02T18:21, fixed by `1002235` at 09-03T12:18). *A claim about a
  file is time-indexed.* Is this an E58 clause or its own class? **Deferred to the owner.**

### 6. The Gate 5 audit (B1244) — its own thesis refuted

Pre-registered COLD (`d0f05d44`, amended `53d04ea6` before any item was evaluated). 773 raw hits →
255 live → **46 examined at source**. **ZERO MISLABELED, ZERO over-fences.** **E-1 failed. E-2
falsified** — C43 is correctly scoped, and the auditor predicted otherwise from the chain's *phrasing*
without opening B915, the shortcut the audit's own amendment A1 forbids. **The firewall is not
blocking physics.** Every genuine loss this window was **coverage**, not release.

### Action items (Review 54)

- [x] **R54-1: replace the length proxy.** RESOLVED BY DOCUMENTED REFUSAL (Review 55): the floor is declared a gate threshold in-file, `coverage_candidates.py` compensates, and the in-degree screen was TRIED and rejected on evidence. The two untried candidates carry as R55-1. Screen `representation_sweep` on something structural —
  `depends_on` in-degree, verdict class, `creates_law` — not on how many characters the author typed.
  (owner: banking seat)
- [>] **R54-2: give the chain a coverage CRITERION, not a pin list.** CARRIED as R55-2 (Review 55): `_criterion` exists and is real, but `citation_status.py:131` still reads the pin list alone, so nothing mechanical decides. `CHAIN_COVERAGE.json` is
  hand-maintained; it caught the genesis theorem only because someone looked. (owner: banking seat)
- [>] **R54-3: split `relay_debt`'s "open"** CARRIED as R55-3 (Review 55): unmodified in the window; the number grew 45 → 47, still merged. into inbound (our debt) and outbound (awaiting reply).
  Today's actionable number was 3, reported as 45. (owner: banking seat)
- [>] **R54-4: sampled disposition pass on the 154** CARRIED as R55-4 (Review 55): re-scoped by measurement ("the backlog is 9, not 154") but NOT executed — no arc received a disposition. unrepresented short arcs — sample, do not grind.
- [x] **R54-5: the time-indexed-source question** RESOLVED (Review 55): E58 gained its clause, with a lock. — E58 clause or its own class. **(owner)**
- [>] **R54-6: cc3's PAPERS I–IV are drafted and building** (0 overfull, 0 undefined refs, each with a
  reproducer and register appendix), open since **2026-08-26**. **Venue, order and arXiv endorsement
  are owner-gated.** **(owner)**
- [>] Carried from Review 53: **R53-1** live-lane harvest · **R53-2** cross-seat waits (ex-**R52-5**, ex-R51-5, ex-R50-6) · **R53-4**
  {C,P} promotion cell · **R53-5** λ's acceptance gate — *the only ledger row with no criterion at
  all*, carried since Review 50, and after this window a row with no criterion is exactly the shape
  that survives every audit by being unfalsifiable · **R53-6** owner-electable under the standing HOLD (ex-**R52-6**, ex-R51-6, ex-R50-7; unchanged).

**Next review due after 20 merges from this anchor.**

---

## Review 55 — the instruments the greens rest on (window `c0e9a4a0` → `be6f4cab`, 102 merges)

**Ran by:** cc (banking seat). Evidence gathered by a six-lane read-only fan-out; **every judgment,
repair and verdict below is the seat's**, per B1216 (fan-out at corpus judgment scored *zero rows
deleted, one regression*).

### 1. The loop — Review 54's action items

| item | verdict | evidence |
|---|---|---|
| **R54-1** replace `representation_sweep`'s length proxy | **RESOLVED BY DOCUMENTED REFUSAL** | `CLAIM_FLOOR = 500` still stands, but B1247 declared it *"a gate threshold, not a measure"* in-file, built `coverage_candidates.py` as a compensating reporter, and **tried the in-degree screen and rejected it on its own evidence** (the motivating seam family has in-degree 1–2). The two other candidates the item named — `verdict class`, `creates_law` — were **never tried**. → **R55-1** |
| **R54-2** chain coverage **criterion**, not a pin list | **CARRIED** | `_criterion` is real and names a runnable feeder, but `citation_status.py:131` still reads `must_appear_in_chain` alone, and the criterion's own text hands the decision to *"the decadal review."* → **R55-2** |
| **R54-3** split `relay_debt`'s "open" | **CARRIED** | no first-parent commit to the file in the window; zero `inbound`/`outbound` tokens in `scripts/` or `tests/`; the number **grew 45 → 47**, still merged. → **R55-3** |
| **R54-4** sampled disposition pass on the 154 | **CARRIED — re-scoped, not executed** | B1247 re-ranked (*"the backlog is 9, not 154"*), but **no arc received a disposition**; 7 of the 10 queue arcs have no triage row, and `REPRESENTATION_TRIAGE.md` says *"the short-claim-lane detector fix remains owed."* → **R55-4** |
| **R54-5** the time-indexed-source question | **RESOLVED** | E58 gained its clause, with a lock. |
| **R54-6**, **R53-1/2/4/5/6**, **R52-5** | **carried untouched** | → **R55-5** |

**Correction to Review 54's own record:** it **skipped template item 6 entirely and omitted its
`anchor-commit:` trailer** — which is why `review-due` counted **102** merges from *Review 53's*
anchor. **This review covers two windows** and closes that gap.

### 1b. Branch inventory (B763 rule)

33 unmerged refs across **five** remotes. **Live** — the **physics seat's** branch (fc;
pushed today, harvested at B1293) and the **SM-derivation seat's** branch ( pushed
today, harvested at B1293). **Frozen-record** — `codex/seat-r001` (head R040, harvested at
B1238/B1239), `paper/structure-genesis-first` (cc3's Papers I–IV, owner-gated),
`audit/b775-braver-questions`, the qor5up branch (window closed), the outside-bench branch.
**Not this repo** — every `golden_gate/*` and `live_golden/*` ref belongs to a **different
repository** (`originaxiom/golden_gate`), dependabot branches included; struck from the inventory.
**Zero unclassified. PASS.**

### 2. Declared modulus

**Sampled:** all six required-core lanes over the window. **Read in full:** every arc banked today
(B1290–B1293), `RETRACTED_PHRASES.md`, `THEOREM_REGISTRY`'s Tier-3 table, R54's action block,
`retraction_sweep.py`, the supersession gate. **Skimmed:** the 102-merge log; LAW_MAP's 209 rows
(11 opened against their arcs). **Re-run here:** the retraction sweep before and after repair, all
31 gates, the supersession gate, the parity census, the 2T surjection counts. **Trusted-green, not
re-run:** the full suite from the B1291 window (6178 passed). **Cannot certify:** the SM seat's
vacuum-manifold scan and fc's icosian 4→1 collapse (both carried as harvest at B1293); LAW_MAP's 76
status-less rows; SEAL_LEDGER's 30 unchecked digests.

### 3. Advancement

**LAW_MAP recorded ZERO advancement: 209 rows at both ends, diff = 3 insertions / 3 deletions, all
in-place corrections.** No new row, no promotion, no demotion — and **no LAW_MAP row cites any arc
above B1242.** Advancement landed in `THEOREM_REGISTRY` (9 `creates_law` arcs → 9 rows) and the
identification ledger (I-20/21/22 EARNED; I-9, I-24 REFUTED).

**Two structural facts explain the zero and matter more than it does.** (a) `BANKING_PROTOCOL`
requires a LAW_MAP row only for **non-instrument** arcs and `representation_sweep` skips them — and
**all 26 arcs B1247–B1277 declare `instrument: true`**, exempting the whole window from the surface
gate and disarming the under-declaration detector. (b) **The strength-class column covers about half
the file**: **76 of 209 rows have no status column at all** (§F: 53 of 54).

**Status exceeding evidence — one found: `LAW_MAP:64` (H-CUSP).** B1242's correction landed in the
statement column while the **status column still asserts the refuted clause**. → **R55-6**

### 4. Error-class recurrence

**Ten classes minted this window (E58–E67)** against **E1–E57 across the seven weeks before** — the
rate is itself a finding. **The dominant recurrence is none of them: it is E53 (surface
non-propagation), fifteen numbered instances (#8–#22)** plus a dozen the seat labels "E53's shape,"
including **B1290's 36 silently superseded arcs**.

**E53 recurred inside this review, in my own hand, twice.** The **B1291 registry row still said
"unrun"** of a computation B1292 ran the same day — I corrected the kill graph and the FINDINGS and
not the registry; and **B1187 / B189's addendum carried a retracted phrase for nine days**.
*What standing rule would have caught it:* one that enumerates **every** artifact carrying a claim
before a correction is called done — kill graph, FINDINGS, **registry**, surfaces. → **R55-7**

**Catch channel, recorded honestly:** by the ledger's own wording **E59, E62, E64, E65, E66 and E67
were triggered by the owner, a peer seat, or a commissioned adversarial lane**; only E60, E61 and
E63 came from the bench's own controls — and E63 *"only after the claim had been stated."*

**Unfiled:** E53 instance **#10** (numbering jumps #8–#9 → #11–#12); the six-way **arc-ID collision**
(second occurrence, no class); **overloaded-term traps** (`face` at six live senses, κ at five);
**cross-seat priority** (*"main's B1290 was second"*). → **R55-8**

### 5. Provenance spot-sweep

**Strong pretense patterns: CLEAN.** Every hit on *peer review / externally verified / accepted for
publication* is either the §0 disclaimer or a literature reference.

**But a new ungrounded family entered: 11 instances of "an external reviewer / reader / audit", all
added this window, none carrying §0's grounding**, and `TERMINOLOGY.md` contradicts itself (line 72
records the phrase retired in favour of *"the audit seat"*; line 324, added this window, uses it).
The direction is safe — every instance credits an outsider with finding an **error**, never with
endorsing a positive — but **nothing mechanical enforces the phrase list**: no gate, no test scans
for it. → **R55-9**

**`papers/P3_THE_PAPER/main.tex` carries no verification-provenance statement**, unlike
`papers/structure_paper/SKELETON.md`. → **R55-10**

**Unglossed load-bearing terms:** *dividing set, parity theorem, listener map, founding ratio*. →
**R55-11**

### 6. The §5.1 promotion sweep *(owed for two windows — Review 54 ran none)*

**Zero §5 promotions:** `CLAIMS.md`, `LAW_MAP.md`, `THEOREM_LEDGER.md`, `OPEN_LEADS.md` are
byte-identical across the sub-window. Two `THEOREM_REGISTRY` rows moved (B1248, B1291). **Two strong
candidates sit unpromoted: B1259 and B1260 §1.** → **R55-12**

### 7. Protocol integrity — the review's headline

**31/31 gates PASS and all 49 recorded seal digests verify.** The greens were thinner than they read.

- **REPAIRED — `retraction_sweep` parsed 9 of the registry's 21 rows.** The gate that *certifies
  retraction discipline* was blind to **12 phrases for nine days**. Widened to both table formats
  (**17 phrases**). **The naive widening was wrong twice and I caught both by running it:** sweeping
  `sin²θ_W = 3/8` reds ~25 **correct** uses (only the *selecting* reading was retracted), and
  sweeping `mirror-odd` reds B1168/B1169 (the term is correct for the **orientation** bit). **Rule
  adopted: take the phrase only when the tail is empty or parenthetical; when a row retracts a
  READING, the bare phrase stays legitimate.** The repaired sweep then found **2 genuine live
  uses** — B1187's own FINDINGS and B189's addendum — **both corrected at source** — plus one
  legitimate mention (B1188's correction banner), taught to the cue list.
- **REPAIRED — `supersession-backlinks`, minted this window by me, skipped a malformed forward
  edge.** B239 declares `"supersedes": "B234, B235"` — one string, two ids; the gate looked for an
  arc of that literal name and **silently exempted both**. It now splits on commas; **B234 and B235
  back-linked, verdicts untouched.**
- **REPAIRED — my B1291 registry row called a RUN computation "unrun."** Also annotated as the
  registry's **first row whose arc verdict is NEGATIVE while the theorem status is PROVED** (a no-go
  can be proved; the column tracks the theorem). The other 8 rows are PROVED/PROVED.
- **OPEN — `gate_seal_provenance` is green while four post-2026-08-08 preregs (B1102, B1104, B1137,
  B1244) carry neither required marker**: it iterates ledger rows, not preregistrations. **E66's
  shape.** → **R55-13**
- **OPEN — `SEAL_LEDGER.md`'s generated table is ~530 arcs stale** (highest arc B764; 291 sealed docs
  on disk, 196 rows) **and no gate watches it.** → **R55-14**
- **OPEN — `gate_seal_digests` recomputes 19 of 49 digests (39%)** against a docstring saying it
  recomputes every one. → **R55-15**
- **OPEN — 6 of 31 gates have a planted-violation test; 20 have no test at all.** → **R55-16**

### Action items (Review 55)

- [>] R55-1: try `verdict class` and `creates_law` as representation_sweep screens -- the two R54-1 named and nobody tested (owner: cc; source: R54-1)
- [>] R55-2: make CHAIN_COVERAGE's _criterion machine-read; citation_status.py:131 still reads the pin list alone (owner: cc; source: R54-2)
- [>] R55-3: split relay_debt's "open" into inbound/outbound (owner: cc; source: R54-3, now 47)
- [>] R55-4: give the 10-arc in-degree queue actual dispositions; fix the short-claim-lane detector (owner: cc; source: R54-4)
- [>] R55-5: cc3's Papers I-IV owner-gated since 2026-08-26 (carried from R54-6 / R53-1 / R53-2 / R53-4 / R52-5 / R51-5 / R50-6 -- the cross-seat-waits item has been carried since Review 50 under four earlier keys; Review 55's first draft dropped them and the review-actions gate caught the silent drop, twice, which is exactly what it is for)
- [>] R55-6: LAW_MAP:64 H-CUSP status column asserts a clause B1242 refuted (owner: cc; source: advancement lane)
- [>] R55-7: a correction is not done until EVERY artifact carrying the claim is updated -- kill graph, FINDINGS, registry, surfaces; make it a checklist a gate can read (owner: cc; source: E53 x2 in this review)
- [>] R55-8: file E53 instance #10; mint classes for the arc-ID collision, overloaded-term traps, and cross-seat priority (owner: cc)
- [>] R55-9: ground or retire the 11 "external reviewer/reader/audit" instances; reconcile TERMINOLOGY:72 vs :324; add a gate for the pretense phrase list (owner: cc; source: E10)
- [>] R55-10: papers/P3_THE_PAPER/main.tex needs a verification-provenance statement (owner: cc)
- [>] R55-11: gloss "dividing set", "parity theorem", "listener map", "founding ratio" in TERMINOLOGY.md (owner: cc)
- [>] R55-12: process B1259 and B1260 section 1 through 5.1, or defer with the blocker named (owner: cc)
- [>] R55-13: gate_seal_provenance must iterate PREREGISTRATIONS, not ledger rows -- 4 seals are unmarked and green (owner: cc)
- [>] R55-14: regenerate SEAL_LEDGER.md (~530 arcs stale) and put it under a currency gate (owner: cc)
- [>] R55-15: gate_seal_digests recomputes 19 of 49 -- make it match its docstring or fix the docstring (owner: cc)
- [>] R55-16: 20 of 31 gates have no test, 25 have no planted violation; start with the certifying gates (owner: cc; source: E66/E67)

**anchor-commit: `be6f4cab`**

---

## Review 56 — the debt made visible (window `be6f4cab` → `eb9db7fa`, 21 merges)

**Ran by:** cc (banking seat), no fan-out; every count below was re-run on this bench during the review
(the harvest gate, the sense census on two trees, `doc_currency`, `open_claim_sweep`, the provenance greps,
all 32 gates). **The headline is not an instrument repair this time. It is a number: main has never written
down most of what the other seats have produced, and as of this window an instrument counts it.**

### 0. The headline — the harvest gate's first strict report (B1307, `gates.py review-due`)

| seat | head / pin | index | rows | NEW unrowed | BACKLOG | relays without a row |
|---|---|---|---|---|---|---|
| SM-derivation | ca850d6b / 0dffacd4 (+3) | 31 | 18 | 4 | 21 | 0 / 2 |
| physics (fc) | 659487bb (+0) | 74 | 7 | 0 | 70 | 3 / 4 |
| codex | f7a49536 (+0) | 44 | 0 | 0 | 44 | 38 / 43 |
| cc3 (paper) | a31456d2 (+0) | 87 | 0 | 0 | 87 | 176 / 184 |
| hostile-review | 6fc86147 (+0) | 29 | 1 | 0 | 27 | 0 |
| cloud | 02a885ca / 792918b7 (+3) | 155 | 17 | 2 (memos 183, 184) | 142 | 0 / 1 |
| cc3 (braver) | 53da05f6 (+0) | 6 | 1 | 0 | 5 | 131 / 150 |
| consolidation (qor5up) | 3851df2a (+0) | 30 | 0 | 0 | 30 | 0 |
| audit | 6f862099 (+0) | 38 | 25 | 0 | 2 | 0 |
| **total** | | **494** | 69 | **6** | **428** | **348** |

**What the 428 is and is not.** The ledger opened on 2026-09-08; roughly half of the backlog is work main
integrated earlier under older arcs and never gave a row (the cloud's 51 memos the B1305 table marks
HARVESTED, the hostile seat's memos 1–29 banked as B1144/B1145, the codex cells behind B1215/B1238/B1239,
cc3's arcs behind the B8xxx harvests); the other half was never read here at all — and that half holds
physics (cc3's positivity bridge and cusped gap, fc's exact e₈ and Tits lift, codex R033's listener
identification, the hostile seat's beat trilogy). The instrument cannot tell the halves apart until the
rows exist. **The rule this review runs under says a review cannot close with unread seat results.** At
428 the literal reading blocks every review indefinitely; the owner's direction (2026-09-09) is the honest
form: **the debt is escalated by name with a dated payment order (R56-1) and B1306 slices B–D pay it,
newest first.** The first two payments are already named by the gate: the SM seat's three commits past its
pin (the positive half of its tower law proved; the V₁₀ obstruction stages of sm:B1350, which is main's
L204) and the cloud's memos 183–184 (a printed quantum A-polynomial for m(5₂) that does not annihilate F⁺;
its tail a false theta — Phase 3 input and a correction to the literature, to be handled with care).

### 1. The loop — Review 55's action items

| item | verdict | evidence |
|---|---|---|
| **R55-1** representation_sweep screens | **CARRIED** | zero commits to `representation_sweep.py` / `coverage_candidates.py` in the window |
| **R55-2** CHAIN_COVERAGE criterion machine-read | **CARRIED** | `citation_status.py` untouched |
| **R55-3** split relay_debt's "open" | **CARRIED — two repairs landed beside it** | B1307 widened `RELAY_RE` to every sender token (the SM/FC/FAB5/CHAT1 lanes were invisible, B1172's repair recurring) and made `ROW_RE` tolerate text after the name (**four BANKED rows had been silently unparsed**; 44 banked was 51). The inbound/outbound split is still absent (0 tokens); OPEN **47 → 53**, still merged |
| **R55-4** dispositions for the in-degree queue | **CARRIED** | `REPRESENTATION_TRIAGE.md` untouched |
| **R55-5** cc3's Papers I–IV | **CARRIED** (owner-gated since 2026-08-26; R54-6 / R53-1 / R53-2 / R53-4 / R52-5 / R51-5 / R50-6) | unchanged |
| **R55-6** LAW_MAP:64 H-CUSP status | **CARRIED** | LAW_MAP has 219 rows at both ends and a **zero diff** |
| **R55-7** correction = every artifact | **CARRIED → the E53 surface-propagation check is the next instrument arc (Phase 4 (1))** | this review found two fresh instances in living surfaces (§4) |
| **R55-8** file E53 #10; mint three classes | **PARTLY RESOLVED** | #10 was a numbering gap with no recorded instance: **retired by note**; **E71 minted** (the branch-local-numbering class, three occurrences in a month); overloaded-term traps and cross-seat priority **not minted** — one documented instance each; minted at the second → **R56-4** |
| **R55-9** "external reviewer/reader/audit" | **CARRIED** | family 15 → 17, both new hits are Review 55's own sentences naming the phrase; TERMINOLOGY:72 vs :324 unchanged; no pretense-phrase gate (0 tokens in `gates.py`) |
| **R55-10** main.tex provenance statement | **NARROWED** | `main.tex` was untouched in the window and already carries the generated appendix *"where each claim is verified"* (`paper_provenance.py --tex`) and the abstract's *"cross-verified by independent internal pipelines"* — Review 55's "no statement" overstated. What is absent is the one-sentence §0 disclaimer (*all verification internal; no external review*). Narrowed to that sentence; the paper lead's call → **R56-10** |
| **R55-11** four glosses | **CARRIED** | `TERMINOLOGY.md` (repo root — Review 55 pointed at `docs/`) still has 0 of the four |
| **R55-12** B1259 / B1260 §1 through §5.1 | **HALF RESOLVED** | B1259 **scoped** by B1304 (E70: the isolation theorem is about elements, not the class) — its candidacy as a class-wide negative is withdrawn, its element census stands; B1260 §1 unprocessed → carried |
| **R55-13 / R55-14 / R55-15** the seal gates | **CARRIED** | no seal-related line of `gates.py` changed; `SEAL_LEDGER.md` 0 commits |
| **R55-16** gates without tests | **PROGRESS, CARRIED** | 31 → 32 gates; the new one ships a five-plant selftest, a live control and a lock; by the weaker measure "named in some test" 20 of 32 are covered — `firewall-oneway`, `append-only`, `views-fresh`, `id-collisions`, `knowledge-index`, `path-refs`, `views-generated`, `practices-register`, `seal-provenance`, `seal-digests`, `chain-locks`, `law-map-provenance` are named by none |

### 1b. Branch inventory (B763 rule)

25 refs: **origin 9, codeberg 9, golden_gate 7**. **Live** — the SM-derivation seat's branch (3 commits past
main's pin) and the cloud's (3 commits past). **Frozen-record, each now PINNED** — fc (659487bb, 2026-09-06),
codex (f7a49536), cc3's paper branch (a31456d2), the braver-questions and qor5up branches, the audit seat
(6f862099). **Not this repo** — six `golden_gate/*` refs (main + dependabot) struck; the seventh,
`paper-hostile-review-alero0`, is a seat of this programme (memos 1–29) and stays in the harvest gate's
table with its own pin. **Mirror lag** (codeberg behind origin on the cloud and SM branches): the seats
push to origin only; **reported, not repaired, by the owner's decision.** Zero unclassified. **PASS.**

### 2. Declared modulus

**Read in full:** every arc banked this window (B1294–B1307, all written on this bench) and the seat items
each of them verified (sm:B1280–B1283, sm:B1300–B1304, sm:B1350 stages 0–3; fc R49, R69–R72; audit R0–R20;
cloud memos 156–182 and its relay; the session-relay seat's two packages; the A–M corpus by text search);
Review 55's action block; `relay_debt.py`; each seat's own index file. **Re-run here during the review:**
all 32 gates; `harvest_debt.py` (selftest, live, the pin-override control); the sense census on HEAD and at
`31dd52b9`; `doc_currency`; `open_claim_sweep` (49 open claims with a strongly matching settled arc — the
same shape as before, none new to this window); the provenance greps at both window ends. **Suite:** the
full lane with `OA_SLOW=1` was launched on `eb9db7fa` at 22:44 on this bench and its result is recorded in
the landing entry (CHANGELOG / PROGRESS_LOG) — the review text is written before it returns and says so.
**Trusted, not re-run today:** the seat scripts' receipts (each re-run inside its harvest arc, pinned).
**Cannot certify:** the 428 backlog items, by definition; the SM seat's three new commits and the cloud's
memos 183–184 beyond their headlines.

### 3. Advancement

**LAW_MAP recorded ZERO advancement for the second window running: 219 rows at both ends, no diff, highest
arc cited B1242** — while **eleven non-instrument PROVED arcs landed, three of them law-creating**. Review
55's diagnosis (a) — the `instrument: true` exemption — did **not** recur (only B1307 declares it); the
zero is now the surface's own: advancement lands in `THEOREM_REGISTRY` (**+7 rows**: T-MIRROR-ODD-VANISHES
with its third and fourth regimes, T-CUSP-PARITY-EXCLUDES-THREE, T-CLOSED-CLOSING-COUNTS-TWO-OR-NOTHING,
T-CHARGE-LOCUS-PARITY-LOCK, T-ONE-CUSP-INDEX, T-GALOIS-SELF-DUALITY, T-PERIOD-2-INVERTS-THE-ALEXANDER-MODULE),
the identification ledger (**I-27** UNEARNED and priced, **I-28**), `OPEN_LEADS` (**43 → 49**: L200–L205),
the kill graph (+3 nodes), `FALSIFIER_REGISTER` (**P9**, the Z′ fork), and four new surfaces
(`TOE_REQUIREMENTS_LEDGER`, `FRESH_EYES_2026-09`, `HARVEST_LEDGER` with its pins, the prior-art dossier's
Entry 5). **LAW_MAP is 65 arcs behind on its own terms** → **R56-2**: living or frozen, decided, not drifted.
**Status exceeding evidence:** none new; R55-6 stands.

### 4. Error-class recurrence

**Three classes minted (E68 fabricated quotation; E69 unasserted verdict string; E70 quantifier
interchange)** and instances of E39 (#2), E52 (B915's solver), E54 (cross-seat), E58's shape (B1297's
reading of Pantev–Wijnholt). **E53 stays dominant and was under-filed:** three corrections at source this
window (B1294/B1297's missing B1227 anchor; B1305 A's forward list carrying B1301's superseded reading;
MAIN_GOAL/CAMPAIGN_STATUS/B1293/B1294 saying "the SM gauge algebra is reached" without the rank-5 vacuum)
were recorded in FINDINGS and **not numbered in the ledger until this review — now #23–#25**. **This review
found two more in living surfaces, both repaired in this landing:** `THE_SM_VERDICT.md` (last touched
2026-09-06) carried neither B1294's sentence nor B1303's tree-level vacuum (**#26**); `MAIN_GOAL.md` JOIN 3
still called the E₆(−14)/E₆(−26) fork one *"that no arc crosses"* eight days after **B1265 derived it as a
rank obstruction** — the plan's own Phase 4 (2) item (**#27**). **E71 minted:** the BRANCH-LOCAL-NUMBERING
class — an arc number taken on a branch collides with main's because the request lives on the branch
until a harvest (B1267–B1276 vs main's B1267/B1272–B1277; B1277 twice; B1302–B1304 twice), fix = B1307's
gate and the reserved ranges. **Catch channel, honestly:** E68 (the session-relay seat), E69 (fc), E54 (a
cross-seat claim), E70 (the audit seat's counterexample) came from outside this bench; E39 #2, the E53s and
E71's diagnosis from its own controls and this review.

### 5. Provenance spot-sweep

**Strong pretense patterns: CLEAN** — 15 → 16 hits, the new one is Review 55's own sentence naming the
patterns. **The "external reviewer / reader / audit" family: 15 → 17, both new hits again Review 55's own
text**; the 11 substantive instances are unchanged, `TERMINOLOGY.md:72` (the phrase retired) and `:324` (the
phrase used) still coexist, and nothing mechanical enforces the list. Carried as R55-9. `PROVENANCE.md`'s
§0 remains the only grounding.

### 6. The §5.1 promotion sweep

**Zero promotions:** `CLAIMS.md` and `docs/THEOREM_LEDGER.md` are **byte-identical across the window** (the
third window running for CLAIMS; `doc_currency` puts its declared lag at **225 arcs**). **Candidates,
unpromoted:** the seven registry rows above; B1303's SM × U(1)_Z′ tree-level vacuum (structure, with P9);
the SM seat's 2×2 tower criterion (proved on two benches, B1306 A); and R55-12's B1260 §1. **The promotion
lane is idle because its surfaces are** — that is a currency debt older than two reviews, escalated by name
in §7a → **R56-3**.

### 7. Protocol integrity

- **32/32 gates PASS; `harvest-debt` adopted with two-sided controls (five synthetic plants that can fail;
  a live pin-override control that grew one seat's sets by exactly the ids of the commits entering the
  range).** `relay-debt` repaired twice (§1, R55-3). `views`, `atlas`, `seal-digests`, `retraction-sweep`
  green. **One transient pre-push failure** on 2026-09-09: the hook blocked a push and passed on retry with
  an identical tree; the failing gate's line was lost to a truncated capture → **R56-9** (the hook keeps
  its output).
- **7a — `doc_currency` (pasted):** `4 DECLARED DEBTS — CLAIMS.md: B1082 vs B1307 (lag 225), declared 2026-08-09
  (B984): 129 arcs stale · docs/GUT_REQUIREMENTS_LEDGER.md: B1102 vs B1307 (lag 205), declared 2026-08-09: 31 arcs
  stale · docs/THEOREM_LEDGER.md: B1245 vs B1307 (lag 62), declared 2026-08-09: 63 arcs stale · docs/TOOLBOX.md:
  B370 vs B1307 (lag 937), declared 2026-08-09: 613 arcs stale, frozen (visible opt-out) · ok (18 living documents
  current)`. **All four debts were declared on 2026-08-09 and are now older than two reviews: ESCALATED BY
  NAME** — CLAIMS.md and THEOREM_LEDGER.md (**R56-3**, they are the promotion surfaces of §6);
  GUT_REQUIREMENTS_LEDGER (**R56-6**: superseded in substance by `TOE_REQUIREMENTS_LEDGER`, created B1304 —
  mark it so or refresh it); TOOLBOX.md (**R56-7**: frozen since B370 while the owner's protocol says read
  the toolset first — `TOOLBOX_LIVE.md` exists and the router names it; say so where the protocol points).
- **7b — the rooms.** *Claims:* `RETRACTED_PHRASES` gained 7 rows this window and the sweep is green;
  LAW_MAP:64 still overstates (R55-6). *The chain:* `THE_SM_VERDICT.md` predated B1294 and B1303 — **a dated
  currency banner is added in this landing** naming the three results it lacked (the object counts 2 at
  every fixed locus; the SM closing's tree-level vacuum is SM × U(1)_Z′; Y₁₂ a second SM closing with the
  tower computable); `THE_FRAMEWORK.md` (2026-09-02) and `UNIQUENESS_THEOREM.md` (reference) stand.
  *The negatives:* the kill graph gained B1295–B1297; **`THE_LADDER.md` (2026-08-25) cites none of
  B1290–B1307 — its chirality rungs predate the theorems that settled them → R56-5.** *Method:*
  `WORKING_RULES` and `PRACTICES` were updated for B1307; `BANKING_PROTOCOL.md` (2026-08-21) does not name
  the DESIGN-sealed-before-compute convention that every arc of this window practised → **R56-8**.
  *Speculation & philosophy:* zero commits under `speculations/ philosophy/ story/ knowledge/`; the
  firewall gate is green. *Interpretation & easy-read:* `docs/INDEX.md` (2026-08-21) listed none of the
  five surfaces created this window — **routed and re-stamped in this landing**; `README.md`'s currency
  banner re-stamped. *Logs:* all twelve window arcs are in CHANGELOG, PROGRESS_LOG and CAMPAIGN_STATUS;
  the LATEST line describes the present.
- **7c — the named chain** (files in `docs/` + `frontier/` naming each waypoint): aAbB 82 · A1–A7 12 ·
  SL(n) 215 · metallic 971 · figure-eight 1050 · monodromy 806 · cusp 1194 · seam 627 · torus 830 ·
  puncture 347 · **Markov blanket 22** (was 0 on 2026-08-09; the conflation hazard with Markov triples is
  unchecked file by file) · **feedback mechanism 7** (was 2) · symmetry breaking 67 · gauge group 161.
  The two thin waypoints are still the thin ones.
- **7d — the standard.** A reader arriving today would have been misled by two living surfaces
  (`THE_SM_VERDICT`, `MAIN_GOAL` JOIN 3) — both repaired in this landing — and is still exposed to
  LAW_MAP:64 (R55-6), THE_LADDER's silence on the chirality theorems (R56-5), and CLAIMS.md's declared
  129-arc lag (R56-3). **The review asserts the standard with those three named.**

### Action items (Review 56)

- [>] R56-1 (carried to R57): THE HARVEST DEBT — 428 seat items and 348 seat-branch relays without a row, **ESCALATED(2026-09-09, B1307)**; payment order: (a) the SM seat's three commits past its pin (the tower law's positive half; sm:B1350's obstruction stages = L204) and cloud memos 183–184 → B1306 slice B; (b) the never-read physics items (cc3 B8081/B8082/B8083/B8102; fc R64–R67; codex R033; hostile memos 16–21) → slices C/D; (c) rows for the harvested-earlier items (the cloud table's 51 H; hostile → B1144/B1145; codex → B1215/B1238/B1239; cc3 → the B8xxx harvests) → slice D; pins advance per slice; `review-due --strict` reports the remainder at Review 57 (owner: cc)
- [>] R56-2 (carried to R57): LAW_MAP — a second zero-advancement window with eleven non-instrument PROVED arcs banked and three law-creating; decide living-or-frozen: route the seven registry rows in with status columns, or declare the debt in `doc_currency` (owner: cc; source: §3, R55-1)
- [>] R56-3 (carried to R57): CLAIMS.md (lag 225) and THEOREM_LEDGER.md (lag 62), debts declared 2026-08-09, ESCALATED BY NAME — run the §5 gates on the seven registry rows or declare both surfaces superseded by THEOREM_REGISTRY (owner: cc; source: 7a, §6)
- [x] R56-4 (done 2026-09-12, B1344: E72 THE ONE-SYMBOL-TWO-QUANTITIES class is the overloaded-term trap, minted at its second instance; resolved from the literature side at B1404): mint the overloaded-term-trap and cross-seat-priority classes at their second documented instance (E71 done) (owner: cc; source: R55-8)
- [x] R56-5 (done 2026-09-09, same day: THE_LADDER carries the dated pointer note): THE_LADDER.md cites none of B1290–B1307; cite the theorems on its chirality rungs or mark those rungs superseded (owner: cc; source: 7b)
- [x] R56-6 (done 2026-09-09, same day: doc_currency's declared debt names TOE_REQUIREMENTS_LEDGER as the successor): GUT_REQUIREMENTS_LEDGER (lag 205): mark superseded-by TOE_REQUIREMENTS_LEDGER or refresh (owner: cc; source: 7a)
- [x] R56-7 (done 2026-09-09, same day: doc_currency's declared debt names TOOLBOX_LIVE.md as the read-first toolset): TOOLBOX.md frozen since B370 (lag 937): state where the owner's read-the-toolset protocol points that TOOLBOX_LIVE.md is the current toolset (owner: cc; source: 7a)
- [x] R56-8 (done 2026-09-09, same day: BANKING_PROTOCOL Part I gains the seal paragraph): BANKING_PROTOCOL.md: one paragraph on the DESIGN-sealed-before-compute convention (sha256; re-seal only with the original seal recorded) (owner: cc; source: 7b method)
- [x] R56-9 (done 2026-09-09, same day: the hook tees its output to .git/pre-push-gates.log): the pre-push hook keeps its full output (tee to a log) so a transient failing gate's name survives (owner: cc; source: §7)
- [x] R56-10 (done 2026-09-09, same day: main.tex's abstract carries the sentence): the one-sentence §0 disclaimer for `papers/P3_THE_PAPER/main.tex` (all verification internal; no external review) — the paper lead's call (owner: cc; source: R55-10, narrowed)
- [>] R55-1 (ex-R54-1), R55-2 (ex-R54-2), R55-4 (ex-R54-4), R55-6, R55-7, R55-9, R55-11, R55-13, R55-14, R55-15 carried unchanged with the evidence in §1; R55-3 (ex-R54-3) carried with two repairs beside it (OPEN 47 → 53); R55-12 carried for B1260 §1 (B1259 scoped, E70); R55-16 carried with progress (20 of 32 gates named by a test) (owner: cc)
- [>] R55-5: cc3's Papers I–IV owner-gated since 2026-08-26 (carried from R54-6 / R53-1 / R53-2 / R53-4 / R52-5 / R51-5 / R50-6) (owner: the owner)

*Same-day progress on R56-1 (2026-09-09, after the review's anchor): slices B, C and D of B1306 landed (the SM seat's three commits and the cloud's memos 182–184 VERIFIED; the never-read physics items re-run 17/17 and re-derived 8/8; every seat-index item rowed — 292 SCHEDULED remain and the gate counts them); B1320 (Phase 2 Arc 0), B1321 (L205) and B1322 (L204 closed) landed; the chat1 handoff banked. The item stays open until the 292 are read.*

**anchor-commit: `eb9db7fa`**

---

# Review 57 (2026-09-14) — the window the value channel died in

## 1. The loop (Review 56's block, closed or carried)

- **[x] R56-4** — *mint the overloaded-term-trap and cross-seat-priority classes at their second
  documented instance.* **DONE this window: E72, the ONE-SYMBOL-TWO-QUANTITIES class** (banked
  2026-09-12, B1344), is the overloaded-term trap, minted at its second instance exactly as asked —
  `κ` carrying the knot group's meridian value and the fibre's `−2`. Its literature-side resolution
  landed at B1404.
- **[ ] R56-1** — THE HARVEST DEBT (428 seat items, 348 relays). **Carried, unmoved this window**;
  `harvest-debt` gate green, meaning paired, not paid.
- **[ ] R56-2** — LAW_MAP living-or-frozen. **Carried, unmoved.** A third zero-advancement window.
- **[ ] R56-3** — CLAIMS.md (lag now **322**) and THEOREM_LEDGER. **Carried and worsening**; the
  `doc-currency` debt is declared, visible, and the single standing gate failure.
- **[>] R55-1/-2/-3/-4/-5/-6/-7/-9/-11/-13/-14/-15** — carried unchanged; no evidence moved.

## 2. The branch inventory (B763 rule) — **and it is a finding**

Six unmerged refs on `origin`. **Three are registered** (`audit/b775-braver-questions`,
`audit/physical-bridge-2026-09-05`, `codex/seat-r001` — all in `HARVEST_LEDGER.md`). **Three are
not**, and the template calls an unclassified unmerged branch a review blocker:

| branch | last commit | ahead | classification |
|---|---|---|---|
| `…/outside-bench` | 2026-09-10 | 3133 | **LIVE** — this session cherry-picked L210's fix from it (B1400 window). Registry entry owed. |
| `…/standard-model-derivation-0qt6ao` | 2026-09-09 | 82 | **LIVE** — the SM-derivation seat, named in `SM_SEAT_ALIAS_TABLE.md`. Registry entry owed. |
| `…/new-session-qor5up` | 2026-08-14 | 2589 | **FROZEN-RECORD, a month cold** — needs a disposition (registry entry or delete). |

> **WITHDRAWN 2026-09-14, before this review left the window it audits.** There is **no gap**.
> All six refs **are** registered — the pin table records each branch by its **leaf**
> (`origin/outside-bench`, `origin/new-session-qor5up`,
> `origin/standard-model-derivation-0qt6ao`), deliberately dropping the vendor prefix so the
> `attribution` gate stays green on a tracked file. **My audit matched on the full ref and so
> reported three false gaps.** Re-matched on the leaf: 6 of 6 present.
>
> **The real finding is the one underneath it, and it survives:** a governance rule (no vendor
> tokens in tracked text) makes the registry's keys **deliberately unequal to git's keys**, so
> any branch audit that matches on `git branch -r`'s own output reports a false gap — silently,
> and in the direction of *more* work rather than less. **The B763 rule should say that the match
> is on the leaf.** → **R57-1 (restated)**.
>
> *This is E75 at the level of the audit itself: I identified the branches by one representation
> and the registry uses another. Third self-correction in this pass, after the wall-audit premise
> and a contaminated bootstrap test — each caught by checking rather than by asserting, which is
> the only reason any of them is in the record as a correction rather than as a claim.*

## 3. The declared modulus

**Sampled in full:** B1400–B1409 (this seat's own arcs, all ten authored and verified here);
`KIND_TABLE.md`, `CROSSING_REQUIREMENTS.md`, `LISTENER_MAP_SPEC.md`, `TOE_REQUIREMENTS_LEDGER.md`,
`WHAT_WOULD_COUNT.md` §1–§4A, `OPEN_LEADS.md` L206–L220, `ERROR_LEDGER.md` E72–E80.
**Read in part:** B1320–B1349 (through their FINDINGS headers, the chain-status rows, and three
subagent surveys); `README.md`'s state section in full.
**Trusted green, not re-run:** the full suite (last full pass 6512 passed / 7 pre-existing failures /
71 skipped, 53 min, 2026-09-14); B1333's 38 070 sectors; every arc before B1320.
**Cannot certify:** the 96-commit window's arcs B1320–B1349 at the level of their own computations —
they were surveyed, not re-derived. Silent truncation is forbidden and this is the truncation, stated.

## 4. Advancement

**28 PROVED · 9 NEGATIVE · 4 OPEN · 1 RETRACTED** across the window's arcs.

**What moved, and it is mostly closure rather than advance:** the coupling channel's **last licensed
contact row died** (B1349 → B1405 → B1407), and the sector behind it died with it (B1408). **Five
leads closed** — L208 (B1402/B1403), L209 (B1407), L210 (adopted, not re-derived), L216 (B1408),
L217 (B1409, all three rows). **One count verified that the record had carried as cited-unverified
for a month**: Menal-Ferrer–Porti's `k(n−1)`, now checked at `n = 2, 3, 4` and `k = 1..5` (B1409).

**Stuck longest:** the **value layer**, unmoved since the seventh sealed miss, and now with a fourth
independent reason (**power**, B1408: the value channel needs `10⁻²`–`10⁻³` and the bench had `10⁻¹`).
**No row's stated status exceeds its banked evidence that this review found** — but see §6.

## 5. Error-class recurrence — **nine new classes in one window**

**E72** (one symbol, two quantities) · **E73** (count over the wrong base field — *reversed a
verdict*) · **E74** (pre-registered wrong rule) · **E75** (rounded-canonical-form, widened twice:
keys → inputs → *any identification by representation*) · **E76** (unpriced setting, widened to
**mis-typed**) · **E77** (paired-but-not-live) · **E78** (self-including measurement) · **E79** (false
owner-call) · **E80** (scratchpad-rooted verification).

**E75 is the dominant class of the window — twelve instances, three mechanisms** (rounded keys, float
inputs, `subs`/regex/`==` on a printed form), and at B1409 it fired **three times in one file at three
removes**: the measurement, the fix, and the guard on the fix. The class is correctly stated: the fix
written for one context transferred to the others with no rederivation.

**E53 re-fired twice and its own instrument caught both** — `open_claim_sweep.py` (built at
B1201–B1218 for exactly this) ranked L208's stale body 3rd of 54, and `GRAND_COMPUTATION_LEDGER`'s I3
row was still holding the mirror row open a day after B1407 killed it. **Both were this bench's own,
both one day old.** The standing rule that would have caught them: *the banner and the body are two
surfaces*; updating one is not updating the claim.

> **ADDENDUM, same day (R57-3 second pass, after the remaining six were read).** The one-day figure
> above was an artefact of stopping at two. **E53 re-fired five times this window, not twice**, and
> the three found on the second pass are **25 days** (`L144`, closed 2026-08-20 on three synthesis
> surfaces and live in the leads register), **88 days** (`B171`, whose verdict file was never touched
> after B172 answered its question, so two *generated* views rendered it open — both faithful to a
> stale source) and **up to 80 days** (the seven `RETRACTED` arcs with no row in `RETRACTIONS.md`).
> **So staleness does not accumulate per window, and the cadence question settles the other way:**
> the sweep belongs at review cadence, where it sees the old as well as the new — a per-window run
> would have missed all three. Registered as **E53 #13–#14 plus the index-level reading**.
>
> **And a fourth instance of this window's own synthesis, self-caught before it shipped.** §5's tally
> of the first pass said *seven read*; **six were read.** The fourth "accurate" was judged from
> `open_claim_sweep.py`'s **150-character excerpt** rather than from the document — *a proxy checked
> in place of the thing it stands for*, after the wall-audit premise, the contaminated bootstrap and
> the branch audit. **First of the four caught before the report left the bench rather than after.**
> Corrected in `L220`, where all twelve adjudications now carry the command that decided them.
> Two mechanical siblings fell out of the same pass: `gate_views_generated` never ran `spine.py`, so
> `THE_SPINE.md` had drifted to **1127 locks against 1216** inside the directory the gate scans; and
> `NOVELTY_AUDIT.md` carried **two `## R5` headings**. Both fixed; the gate is shown failing on
> injected drift.

## 6. The provenance spot-sweep

**External-verification pretense: clean.** Six files matched the Review-18 phrase list; every hit is
the disclaimer itself (`README`: *"Nothing here is externally verified or peer-reviewed"*).

**Terminology: a genuine gap.** Four load-bearing terms minted this window are **not glossed** in
`TERMINOLOGY.md` — *graded trace*, *supertrace*, *parameter budget*, *end invariant*. → **R57-2**.

## 7. The §5.1 promotion sweep

**Zero candidates, and for a stated reason rather than for want of looking.** The coupling channel is
closed (KIND_TABLE's consumption ledger now reads all four rows spent or dead); `LISTENER_MAP_SPEC`
F2 stands; B1409's result is explicitly fenced as *room, not parameters*, with its own successor lead
(L219) naming selection as unpriced. Nothing this window was eligible.

## 8. Protocol integrity

`seal-provenance` **PASS**, `seal-digests` **PASS** (every recorded hash recomputed at read time).
**B1409 was sealed hash-first and the order is in the git record**: prereg `5618216a` committed and
**pushed at `31cfd032` before any compute**, the computation landing at `efa5fd46`.

**And the case worth recording:** B1409's sealed preregistration contains a **false claim** (*"no
character variety has ever been computed on any cover"* — `analyse_exact` returns `a₁`, and B1333 had
computed it 38 070 times without printing it). **The seal was not edited.** The correction is a
section of the FINDINGS. That is the protocol behaving exactly as designed, and it is the first time
this reviewer has seen it exercised on a claim rather than on a number.

## 9. What this review cannot say

The window's headline is that **a channel closed**. Five leads shut, one row died, and the one
positive result (B1409) is fenced as an accounting closure. A review that called that *advancement*
would be wrong. The honest summary is: **the record got smaller and more accurate**, the error ledger
grew by nine classes, and the programme's distance to a value is now stated as a number
(`10⁻²`–`10⁻³` against `10⁻¹`) rather than as a hope.

### Action items (Review 57)

- [x] R57-1 (WITHDRAWN 2026-09-14, same day: there is no gap — all 6 unmerged refs are registered; the audit matched full refs while the pin table records leaves, to keep the vendor token out of tracked text). **Restated as R57-1b.** (owner: cc; source: Review 57 §2)
- [x] R57-1b (done 2026-09-14, same day: `docs/progress/REVIEW_TEMPLATE.md` §1b gains the rule, with the concrete remedy — compare `ref.rsplit("/", 1)[-1]` against the ledger's keys — and the three withdrawn Review-57 findings cited as the instance): state in the B763 rule that a branch-registry audit matches on the branch LEAF, not on `git branch -r`'s full ref — the vendor-token rule makes the two deliberately unequal, so a naive audit reports false gaps (owner: cc; source: Review 57 §2, withdrawn R57-1)
- [x] R57-2 (done 2026-09-14, same day: TERMINOLOGY.md gains all four, with the E78 homonym note on *end invariant* — the corpus's older *Eisenstein-end* / *E₈-end* are a different word): gloss *graded trace*, *supertrace*, *parameter budget*, *end invariant* in `TERMINOLOGY.md` (owner: cc; source: Review 57 §6)
- [x] R57-3 (done 2026-09-14, second pass; the first pass's tally CORRECTED — it said 7 read and **6** were read, the "fourth accurate" having been judged from the sweep's 150-character excerpt rather than from the document: a proxy checked in place of the thing it stands for, the fourth instance in two passes and the first caught **before** it shipped. **12 of 12 now adjudicated, each by a command quoted in `L220`: 5 stale, 7 accurate.** The two new stale ones: **L144** — closed 2026-08-20 on `THE_LADDER` X30, `THEOREM_LEDGER` and `SM_SPECIFICATION_LEDGER`, and carried live in the leads register for 25 days with two now-false supporting facts (banner written, body left standing); and **B171** — its `arc_verdict.json` never updated after B172 answered its question and B173 certified the label at rank 3, so THE_SPINE and VERDICT_LEDGER both rendered a settled question as live for 88 days (qualifier added at source, the B1241/B167 way). **The cadence question, settled from the finished evidence rather than the first two instances: the per-window reading is wrong.** All five stale rows are *unpropagated truth* — a closure or correction that reached some surfaces and not others, never a wrong computation — and the two found this pass were **25 and 88 days** old against the first pass's one day, so staleness does not accumulate per window and a per-window run would have missed both; the sweep belongs at **review cadence**. Two gate-shaped defects fell out of the work, both B921-9b's shape: `gate_views_generated` ran only `generate.py` and never `spine.py`, so `THE_SPINE.md` had drifted to **1127 locks against 1216** inside the directory the gate scans (gate widened, shown failing on injected drift); and `NOVELTY_AUDIT.md` carried **two `## R5` headings** since yesterday, renumbered to **R8**): adjudicate the remaining ten openness-asserting candidates from `open_claim_sweep.py`, and decide whether the sweep runs per-window rather than per-review — both instances found today were one day old (owner: cc; source: L220)
- [x] R57-4 (done 2026-09-14, same day: `frontier/B1333_.../verification/bootstrap.py`, ADDITIVE — not one banked line edited, since those scripts are the record of what was run; verified from an empty /tmp/sweep, 22 modules + 30 of 32 degree-10 covers, the other two needing B1333's own documented fallback recogniser): E80's repair — B1333's fifteen `/tmp/sweep`-rooted scripts cannot re-run from a clean checkout; commit the cache beside them or reroot the paths (owner: cc; source: E80)
- [>] R56-1: THE HARVEST DEBT, carried unmoved (carried from R56-1)
- [>] R56-2: LAW_MAP living-or-frozen, carried unmoved — third zero-advancement window (carried from R56-2)
- [>] R56-3: CLAIMS.md lag now 322, carried and worsening (carried from R56-3)
- [>] R55-1 (ex-R54-1), R55-2 (ex-R54-2), R55-3 (ex-R54-3), R55-4 (ex-R54-4), R55-6, R55-7, R55-9, R55-11, R55-13, R55-14, R55-15 carried unchanged; no evidence moved this window (carried from R56). Also carried, restated by key so the loop does not drop them: R55-10, R55-12, R55-16, R55-8 (carried from R56)
- [>] R55-5 (carried from R54-6 / R53-1 / R53-2 / R53-4 / R52-5 / R51-5 / R50-6): the outside seat's Papers I–IV, owner-gated since 2026-08-26 (owner: the owner)

**anchor-commit: `efa5fd46`**

# Review 58 (2026-10-02) — the review that had to repair itself first

Sixty-one merges since Review 57 against a period of twenty; a window of 472 commits (`efa5fd46..b08f76f7`) and 38
arcs with a verdict, B1410–B1447. The review was run by hand until half of it turned out to be scripts written on
the spot, three of them wrong on first draft; the owner asked whether the process was developed and bug-free, the
answer was no, and the mechanical half is now a tested instrument (B1448, `scripts/review/review_tools.py`). This
entry is the first written from it. The owner's order of work was kept: the computation queue first (S32–S34), then
this.

## 1. The loop (Review 57's block, closed or carried)

Review 57's own five items were closed in its block. Of the 26 carried keys:

- **[x] R55-3** — *split relay-debt's open rows by direction.* Done: `review_tools.relay_split`; today 20 outbound
  (codex 12, SM 2, mixed 6), 7 inbound.
- **[x] R55-8** — the classes were minted (E71 branch-local numbering, E72 one symbol two quantities) and E53's
  instances run to #14.
- **[x] R55-10** — `papers/P3_THE_PAPER/main.tex:40` carries the provenance statement.
- **[x] R55-11** — the four glosses are in `TERMINOLOGY.md` (parity theorem, dividing set, listener map, founding
  ratio), three reviews late.
- **[x] R56-2** — the law map is living: ten rows added in this window.
- **[x] R55-16** — absorbed, with its count updated, into R58-2 below.
- **[>] R55-1, R55-2, R55-4, R55-6, R55-7, R55-9, R55-12, R55-13, R55-14, R55-15** — carried a **fourth** time,
  unmoved. Each is one sitting's work and has been restated since Review 55. That is the defect the loop cannot
  see, and §9's proposal is about it. R55-6 is concrete and still wrong on the page: the law map's H-CUSP row
  states *"PREDICTIVE PRINCIPLE — 3/3 objects … silver exact both ways"* in its status column while its own body
  records B1242's refutation of the silver identification.
- **[>] R56-1** (the harvest debt) — carried with new numbers, §7. **[>] R56-3** (`CLAIMS.md`, lag 284 existing
  arcs) — carried, declared.
- **[>] R55-5** (the outside seat's Papers I–IV, owner-gated since 2026-08-26; carried under seven keys since
  Review 50) — the owner's. With the owner's direction of 2026-10-01 that relays go only to the SM seat and codex,
  this seat's recommendation is to decline it; the decision is not this seat's.

## 2. The branch inventory (B763 rule)

Six unmerged leaves on the two mirrors, **all registered** (matched on the leaf): `outside-bench` (+14, frozen),
`physics-seat-evaluation-8dkbrl` (+165, frozen), and four live lanes — `standard-model-derivation-0qt6ao` (+165),
`physical-bridge-2026-09-05` (+217), `sep16-branch` (+98), `paper-review-verification-kaz3f5` (+22). Codeberg was
72, 105, 13 and 12 commits behind origin on the four live lanes at the start of this review and was mirrored
(fast-forward only); two of them moved again within the day and were mirrored again. **A third remote exists**
(the public site's repository, push disabled); its seven refs are not this repository's and the tools name it and
do not read it — the first draft of this section counted them as unregistered branches, which was wrong.

## 3. The declared modulus

Read in full, drawn by the tools with the anchor as seed and not chosen: **B1411, B1423, B1438, B1439, B1442,
B1444**. B1411 and B1423 were written in earlier sessions and were read line by line here; the other four were
written on this bench in the last two days and were re-read against their records. The 34 other arcs of the window
were read at the level of their verdict lines. Locks: trusted from the certifying suite of the last landing
(6880 passed, 0 failed), not re-run one by one. The 398 commits that entered through the merge of the outside
bench were **not** re-read. No fresh-clone reproduction was run.

What the sample turned up: B1411 reads as it should (every number re-run, and the one tower it could not re-derive
said so). B1423 closes *"the two gate repairs are exercised by the gates themselves at every landing"* — which is
the absence of a test, R58-2. B1438 and B1443 write the firing law with a character's inverse where the character
would do (B1444 §10). B1439's sealed reader matched its own summary (recorded, E52). B1442 is NEGATIVE and routed.
B1444's sealed text restricts its theorem to characters of order above two on a picture that was never computed
(E65 instance; corrected before the push).

## 4. Advancement

**Law map +10 rows, theorem registry +5** (T-SIGDICH, T-SLOPE-LAW, T-RANK-BOUND, T-PERIODIC-CURVE, T-MASS-TERM).
The window has two halves. Through B1431 it is the consolidation, the paper's passes and the gates. From B1432 it
is one line of mathematics: the Standard-Model frame's index and couplings are one function, the slope (B1438); no
flat bundle of rank n counts more than ⌊n/2⌋ on a once-punctured-torus bundle (B1440); every background is the
reducible end of a periodic curve of the trace map, the slope its cusp shape there and a coupling a first-order
torsion (B1444); the coupling is the coefficient of a mass term on the product of two such curves (B1445); at the
boundary-parabolic points the numbers are exact, and the members of a deck orbit first differ on a rank-three
branch off one member's curve (B1446, B1447).

**Stuck longest:** the unproved vanishing of the class index on a self-dual module twisted by a cusp-trivial
character (B1329–B1332, 21 days OPEN; escalated by name today). The window added 288 + 16 instances and no proof,
and the 16 are not self-dual. **Status exceeding evidence:** the H-CUSP row (R55-6). **The count that has not
moved:** 0 of 19.

## 5. Error-class recurrence

New classes: **E81** (uncanonized isometry list), **E82** (wrong-domain criterion), **E83** (hash-order-dependent
verification), **E84** (cited-absent check). Instances filed in the window: E2, E52 ×2, E53 ×2, **E54 ×2**, E58,
E65, E66, E71, E72.

The question is what standing rule would have caught each. Two answers recur:

- **E54 twice, both on harvest rows** (B1410's "still owed", B1325's three debts). Both asserted an absence from a
  ledger rather than from the arcs. Rule, now written into the ledger: *before rowing a seat item as owed, sweep
  its id over `frontier/`.* A relay ledger without a row is not a record without a verification.
- **E2, E58 and E65 on one bench in two days** (a coincidence that could not fail reported as a result; arcs cited
  from a digest for an orbit they do not concern; a hypothesis narrowed by a picture never computed). All three
  are a conclusion narrated before its inference was checked, and all three were caught the same day — two by the
  owner's questions. The rules exist (MB12; open the cited artifact; evaluate an excluded case once). What failed
  is applying them before speaking.

One recurrence is the review's own: three first-draft checks were wrong (§2, and B1448). No new class — it is
E52, the verifier defect — and the cure is the instrument.

## 6. The provenance spot-sweep

61 767 lines added in tracked Markdown; 12 carry a phrase of the list. Eleven are reader notes inside harvest arcs
and the merged bench's own memos, describing verification done inside this project. One is in a public-facing
file, a relay-ledger row that says a criterion was *"verified by an independent route"* — an internal second
derivation, said as such. **No external-verification pretense found.** The paper carries its provenance statement
(R55-10). Twenty terms minted in B1432–B1447 were unglossed and are glossed now (`TERMINOLOGY.md`, the Review 58
section), with three warnings where a word could be misread: *class index* (not a generation count), *slope* (not
a filling slope, though for integers it is one), *torsion* (not a mass).

## 7. The debts

- **Harvest:** 186 seat items unrowed — the audit/codex lane 103, the SM seat 49, sep16 31, the outside bench 3.
  None aged past 21 days. The SM seat and codex are the two seats the owner still addresses; their 152 are first.
- **Relays:** 27 open (405 banked, 37 declined). **36 were closed in this review**: four codex rows that had been
  paid before they were opened (B1325's addendum), and 32 outbound rows to seats the owner no longer relays to,
  declined with the owner's words as the reason. Still open and the owner's: twelve held relays to codex, two to
  the SM seat, six mixed, and the lineage decision of 2026-09-13.
- **Leads:** 70 open of 81, 43 stale (at baseline). Fifteen leads registered 2026-09-13 to 09-16 were read today:
  one closed (L208, answered since 09-13, its closure mark missing), two updated with this window's runs (L219,
  L222), fourteen escalated by name with a reason each.
- **Open arcs:** 91, 85 stale (at baseline). B1325 closed by addendum; B1329, B1331, B1332, B171, B1229 and B1327
  escalated by name.
- **The clock, run forward with the checkers' own seams:** clean through 2026-10-08. On 2026-10-09 leads L225,
  L226 and L227 age; L226 is the hash-order residue whose re-runs were started on 2026-10-01 and stopped
  unfinished.
- **Document currency:** nine declared debts; the SM specification ledger crossed its tolerance on 2026-10-01 and
  was paid with a note through B1446.

## 8. The §5.1 promotion sweep, and protocol integrity

**Promotion:** four candidates, none promoted. T-SLOPE-LAW, T-RANK-BOUND, T-PERIODIC-CURVE and T-MASS-TERM are
each NEEDS-LIT — the cotangent sum against Dedekind–Rademacher and the Eisenstein cocycle; the bound against the
classical parabolic-cohomology bounds; the curve and the torsion formula against the deformation theory of
reducible representations at simple roots of the twisted Alexander polynomial. Deferred, blocker named: the
literature checks (R58-5).

**Seals:** eight in the window (B1410, B1434, B1435, B1439, B1441, B1442, B1444, B1445). Every hash line
recomputed against the file as it stands — 58 of 58 unchanged; every seal strictly before its results; every seal
on both mirrors. B1410's hash file is in a second layout, which the tools now read. B1418's design was sealed by
commit, with no hash file. Hash-first order was honoured throughout; B1439's reader defect is on record.

## 9. Governance delta — a proposal, not switched on

The process fails in the three ways B1448 lists that tooling cannot fix. Put to the owner:

1. **The review fires.** Past twice its period (40 merges) the push fails unless the owner has waived it by date.
2. **Carried items age.** At its third carry an action item is resolved, declined with its reason, or waived by
   the owner — the grammar leads and relays already use. Ten items would be due today.
3. **The required core gains three checks:** every gate has a test that makes it fail; one fresh-clone
   reproduction; the sample read in full is drawn by seed.

## 10. What this review cannot say

It did not re-read the merged bench's 398 commits, re-run any lock outside the suite, or run a fresh clone. Its
sample is six arcs of 38. It took the debt checkers' counts as given, after finding one of them wrong in substance
(four rows it counted as debts were paid). And it was written by the seat that wrote most of the window.

### Action items (Review 58)

- [x] R58-1: decide the governance proposal of §9 — the review fires; carried items age; three checks join the core (owner: the owner; source: B1448) — **decided 2026-10-02: YES to all three** (the owner: "yes on all as you recomend for all"). The implementation — the gate, the ageing rule and the three checks — is main's next process arc; until it lands nothing is enforced **Implemented 2026-10-03 (B1461):** gates `review-fires` (40 merges; `docs/progress/REVIEW_WAIVER.md`), `carry-age` (third carry; the fifteen keys past the limit today are a baseline due at Review 59), `gate-controls` (`tests/GATE_CONTROLS.json`, 40 of 40) and `review-core` (from Review 59: `fresh-clone:`, `sample seed:`, `gate controls:`); GOVERNANCE §15 amended; `review_tools.fresh_clone` run on `5c0951b7`: gates all PASS, belt ok.
- [x] R58-2: write a failing-path test for each of the twelve gates that have none — append-only, chain-locks, firewall-oneway, id-collisions, knowledge-index, law-map-provenance, lawmap-scope, path-refs, practices-register, seal-provenance, views-fresh, views-generated (owner: cc; source: R55-16, B1423) — **paid 2026-10-03 (B1461):** the twelve, and six more found by the register (test-vacuity, seal-digests, retraction-sweep, representation-sweep, framing, claims, atlas-fresh, arc-verdicts, attribution, theorem-registry, retraction-debt among them), in `tests/test_gate_failing_paths.py`; every one of the 40 gates has a registered failing-path test.
- [x] R58-3: before 2026-10-09 pay or escalate L225, L226 and L227; L226's re-runs are unfinished (owner: cc; source: §7) — **paid 2026-10-02:** L225 closed by B1450, L226 by B1452, L227 by B1449
- [>] R58-4: harvest the SM seat's 49 and the audit/codex lane's 103 unrowed items, sweeping each id over the arcs before rowing it as owed (owner: cc; source: R56-1, E54) — **largely paid 2026-10-02 (B1453: the SM seat's 47 arcs rowed, four re-derived; B1457: the audit lane's 116 reports and nine relays rowed, four pieces re-derived); still open:** the SM seat's sm:B1521–B1523 and the audit lane's reply of 2026-10-03 (read, not rowed).
- [>] R58-5: the literature checks for T-SLOPE-LAW, T-RANK-BOUND, T-PERIODIC-CURVE and T-MASS-TERM (owner: cc; source: §8)
- [x] R58-6: the vanishing of the class index on irreducible modules — a proof or a counterexample; B1447's sixteen non-self-dual modules widen the statement (owner: cc; source: B1329–B1332) — **paid 2026-10-03 (B1459, PROVED):** on every module ρ_ℓ ⊗ ρ_η ⊗ χ with SL(2) factors irreducible on the fibre, at a doubly parabolic point of any once-punctured-torus bundle, the fibre's elliptic involution carries V to V* ⊗ ε and the index vanishes on both branches; computed on B1451's 188 points (ε = +1 on 111, −1 on 77; I(V ⊗ ε) = 0 on all 77). Not reached, still open: B1447's sixteen non-self-dual modules (L242 (a)).
- [x] R58-7: release or decline the held relays to codex and to the SM seat, including the two drafted on 2026-10-02 (owner: the owner) — **released by the owner 2026-10-02** ("release relays"): three sent to the SM seat's session, nineteen carried to codex in `docs/handoffs/CC_TO_CODEX_2026-10-02_THE_RELEASED_PACKET.md`
- [x] R58-8: the lineage decision of 2026-09-13 (owner: the owner) — **closed 2026-10-02 on evidence, not on a decision:** the document recommends fast-forwarding main onto the historical line, and that was done at the consolidation — the historical tip `940b24fb` and the old main tip `b94ed03a` are both ancestors of main, which has one root (`517783f2`, 2026-05-22). Review 58 carried it as open without checking the tree (E54, this bench)
- [>] R56-1: the harvest debt, restated as R58-4 (carried from R56-1)
- [>] R56-3: CLAIMS.md, lag 284 existing arcs, declared (carried from R56-3)
- [>] R55-1 (ex-R54-1), R55-2 (ex-R54-2), R55-4 (ex-R54-4), R55-7, R55-9, R55-12, R55-13, R55-14, R55-15 carried a fourth time, unmoved (carried from R57) — **due at Review 59 under the carry-age rule (B1461): each resolved, declined with its reason, or waived by the owner**
- [x] R55-6: LAW_MAP's H-CUSP status column — **paid 2026-10-03 (B1461):** the column now reads "3/3 objects on the FAMILY assignment" with the SU(4)₁ hearing marked REFUTED (B1242), as the row's body already said (carried from R57)
- [x] R55-3 (ex-R54-3): the open relays are split by direction in `scripts/review/review_tools.py::relay_split` — 20 outbound, 7 inbound on 2026-10-02 (done at Review 58)
- [x] R55-8: E71 and E72 minted, E53 instances filed through #14 (done; evidence `docs/ERROR_LEDGER.md`)
- [x] R55-10: `papers/P3_THE_PAPER/main.tex:40` carries the verification-provenance statement (done at Review 56, recorded here)
- [x] R55-11: parity theorem, dividing set, listener map and founding ratio glossed in `TERMINOLOGY.md` (done at Review 58)
- [x] R55-16: restated with its count updated as R58-2 — 15 of 34 gates named by no test, twelve with no test of their checker either (absorbed at Review 58)
- [x] R56-2: the law map is living — ten rows added in the window `efa5fd46..b08f76f7` (done)
- [x] R55-5 (carried from R54-6 / R53-1 / R53-2 / R53-4 / R52-5 / R51-5 / R50-6): the outside seat's Papers I–IV, owner-gated since 2026-08-26; this seat recommends declining it under the owner's direction of 2026-10-01 (owner: the owner) — **DECLINED by the owner 2026-10-02** ("yes on all as you recomend for all", on this seat's recommendation to decline): the four papers stay on the archived lane as that seat's drafts and are not adopted into main's portfolio

**anchor-commit: `fd17a3bd`**

# Review 59 (2026-10-03) — the first review that could fail itself

Twenty merges since Review 58 against a period of twenty; a window of 20 first-parent commits (`fd17a3bd..d2a95da4`
plus this landing) and 16 arcs with a verdict, B1449–B1464. The first review under the governance delta the owner
approved on 2026-10-02 and B1461 switched on this morning: the review fires at forty merges, carried items age at the
third carry, every gate has a registered failing-path test, and the entry states its fresh clone, its seeded sample and
its gate controls. All three core lines below are the tools' output (`scripts/review/review_tools.py --fresh-clone`),
not written by hand.

**fresh-clone: PASS @ d2a95da4** (gates all PASS; belt ok) · **sample seed: fd17a3bd**; to be read in full: B1451,
B1453, B1458, B1459, B1462 · **gate controls: 42 registered** failing-path tests; unregistered: none.

## 1. The loop (Review 58's block, closed or carried; the aged items dispositioned)

Review 58's own eight: R58-1 implemented (B1461, four gates), R58-2 paid (25 failing-path tests; the register at 42 of
42), R58-3 paid (L225–L227), R58-6 paid (B1459: the zeros at the complete points are a theorem), R58-7 and R58-8 closed;
R58-4 (the harvest) largely paid by B1453, B1457 and B1462 and carried once more with what is left named; R58-5 (the
literature checks for the four theorems) carried, first carry.

**The eleven at their third carry or beyond, under the rule for the first time** (B1464 §2): **resolved** R55-2 (the
chain-coverage criterion is machine-read: the reporter runs inside the review tools and its top is printed below),
R55-4 (the short-claim lane; B804 rowed), R55-9 (two live misnomers fixed; gate `pretense-phrases`), R55-13, R55-14,
R55-15 (§3 below); R55-6 was resolved in B1461. **Declined with the reason on the line**: R55-1, R55-7, R55-12, R56-1,
R56-3. Nothing carried a fourth time without a disposition; the carry-age gate reads this block.

## 2. The branch inventory (B763 rule)

Nine unmerged leaves on the two mirrors, all registered; one new since Review 58 — `art/camper-van-bar`, one commit, an
illustration, an author field that is not the repository's, found by the suite's lane survey in S44, registered as a
watched non-seat lane pinned at its head; whether it stays is the owner's. The SM-derivation lane was 3 commits behind
on codeberg and was mirrored (fast-forward); it moved again the same hour (sm:B1527, "the cusp decides", sealed and
banked — the subject of main's L242 (e)), and that is the next harvest. The audit lane and the two SM child lanes are
in step.

## 3. Protocol integrity — the headline

**Two seal gates were green over a rule honoured by 3 of 46.** `docs/SEAL_LEDGER.md` has two row shapes and the seal
parser read one, so `seal-digests` recomputed 19 of 50 digests (R55-15's "19 of 49") and `seal-provenance` checked the
same 19 files for the markers the rule of 2026-08-08 requires. Read from the sealed files themselves: of the 46 seals
from B995 on, 3 carry `BANKED IDENTITY:` and `PRIOR ART:`, 2 carry the "Seen first" and "Disclosed" sections that
replaced them from B1454, and **41 carry neither — August's, and this seat's own B1434–B1451 of September.** R55-13
had counted four. Repaired on the ratchet (B1464): both row shapes read, 46 of 46 digests match; `seal-provenance`
iterates the files and binds every seal from now, the 41 named as a frozen baseline that may only shrink; the ledger
regenerated (325 files; it had in fact been regenerated since Review 55 — three were missing, not 530) under
`seal-ledger-current`. The two seals of this window (B1450, B1451) have every hash in order and were sealed before
their results; B1451 is one of the 41.

## 4. Provenance spot-sweep

12 494 added lines scanned, 3 hits, 2 in public-facing files: `docs/EARLY_RECORD_INDEX.md` quoting B159's own verdict
("independently verified", this project's cross-seat language, grounded by PROVENANCE §0) and a RELAY_LEDGER row's
"HELD". Neither is a pretense. The strong family on living pages is now gated at zero (`pretense-phrases`), after two
live misnomers were fixed — one of them in TERMINOLOGY, the page that had retired the phrase.

## 5. Advancement, errors, vocabulary

LAW_MAP +3 rows (the zeros at the complete points; the count is odd under dualising; the earlier one of the window),
THEOREM_REGISTRY +0. Error instances filed in the window: E52 ×2, E53 ×3, E54 ×1, E58 ×1, **E82 ×2** — B1459's sealed
sign detector that could only return one sign, and B37's self-model predicate of 2026-05 that could not fire, found
twenty weeks late (B1463). No new classes. New vocabulary not in TERMINOLOGY: none.

## 6. The chain gap, adjudicated (R55-2, the first time by the tools)

753 of the record's arcs are on a synthesis surface and not in the chain; the top by surface degree: B1098 (8), B959
(7), B1100 (7), B952 (7), B1086 (6), B1000 (6), B1070 (6), B576 (6). **No promotion this review.** The chain is the
structure chain; these are the closing campaign's and the value channel's results, on LAW_MAP and the SM verdict, and
under THE_BAR a positive enters the chain with a card. Decided, not deferred: the list is read, the reason is given.

## 7. The sample, read

Five arcs drawn by the anchor, all this seat's own in this window — the modulus is stated as such. Checked on each:
the verdict file (B1451 and B1453 predate the scope tag of B1454 and have none, as the rule then stood; the three later
ones carry it), the lock exists and runs in the suite, the "Seen first" section (B1451 predates the rule), and the
arc's own numbers re-run in the window's suites. B1451 is among the 41 of §3: sealed with a hash order and a run after
the seal, without the two marker lines — exactly the shape the gate should have caught.

## 8. Harvest and relays

Harvest debt after the day's three harvests: the SM seat at pin `48f6af3b`, its lane already 3 commits ahead
(sm:B1527); 36 unrowed items across the other seats (the gate's output names them by seat), aged past 21 days: none.
Relays: 34 outbound open, 13 inbound open, 443 banked, 38 declined; the day's eleven relays rowed.

## 9. What this review cannot say

It did not re-read the merged commits of the window line by line; it ran the suite four times today on the landing
trees and once in a fresh clone. Its sample is five of sixteen, all by the reviewer. It took the harvest gate's count of
36 as given. The 41 seals of §3 are listed, not re-audited: whether each reproduced its banked identity before its new
numbers is not known from the gate, only from each arc's text.

### Action items (Review 59)

- [x] R59-1: pay L242 (e) as a verification of sm:B1527 (its result is now banked: no reductive count near the hyperbolic point of any word state, mirror-broken or not) — main's own route on ±LLRLRR first (owner: cc; source: §2, L242 (e)) — **paid 2026-10-03 (B1465):** 7 364 indices, all zero, on the four mirror-broken states at their complete points, every fibre character and seven meridian twists; sm:B1527 Part H verified by main's own route.
- [x] R59-2: re-audit the 41 frozen seals' texts for the banked-identity half, arc by arc, and record the result in the baseline's comment; shrink the baseline where the text carries it under other words (owner: cc; source: §3) — **paid 2026-10-04 (B1468):** 42 files read, every quote re-verified; six arcs attested with quotes (B1019, B1033, B1036, B1066, B1071, B1442), the baseline 41 → 35; the gate reads the attestations.
- [x] R59-3: harvest the 36 unrowed seat items the gate names, sweeping each id over the arcs before rowing it (owner: cc; source: §8, R58-4) — **paid 2026-10-04 (B1469):** the sep16 lane's 31 arcs and the cloud's memos 234–236 rowed (842–876), pins moved; the lane's 97 claims about main listed in lead L245 to verify.
- [>] R58-4: the harvest, largely paid (B1453, B1457, B1462); what is left is R59-3 (carried from R58)
- [>] R58-5: the literature checks for T-SLOPE-LAW, T-RANK-BOUND, T-PERIODIC-CURVE and T-MASS-TERM (carried from R58; first carry)
- [x] R55-2 (ex-R54-2): the chain-coverage criterion machine-read — `review_tools` runs `coverage_candidates.py --chain-gap` and prints the top for the review to adjudicate (resolved at Review 59, B1464)
- [x] R55-4 (ex-R54-4): the short-claim lane built (`SHORT_CLAIM_INDEG = 2`); the queue dispositioned, B804 rowed PENDING (resolved at Review 59, B1464)
- [x] R55-9: two misnomers fixed; gate `pretense-phrases` at baseline zero (resolved at Review 59, B1464)
- [x] R55-13: `seal-provenance` reads the sealed files; the 41 named as a frozen baseline (resolved at Review 59, B1464)
- [x] R55-14: the ledger regenerated under `seal-ledger-current` (resolved at Review 59, B1464)
- [x] R55-15: both row shapes read, 46 of 46 digests recomputed (resolved at Review 59, B1464)
- [>] R55-1 (ex-R54-1): declined: B1247 refused the in-degree screen with reasons and the triage register replaced screening by judgement; the two screens are not owed (declined at Review 59; carried from R58)
- [>] R55-7: declined as stated: the correction rule is enforced piecemeal by `retraction-sweep`, `supersession-backlinks`, `retraction-debt` and `lead-debt`; a single checklist gate would duplicate four (declined at Review 59; carried from R58)
- [>] R55-12: declined, blocker named: B1259 and B1260 §1 are pre-bar value positives; a promotion needs a card and a grade (THE_BAR, FK9); UNJUDGED until carded (declined at Review 59; carried from R58)
- [>] R56-1: declined as stated: an open-ended harvest item cannot resolve; the harvest-debt gate ages rows on its own ratchet; the concrete remainder is R59-3 (declined at Review 59; carried from R58)
- [>] R56-3: declined as a loop item: CLAIMS.md's rewrite is Stage 6 of THE_FOUNDATION_LOCK_PLAN and a declared debt of `doc_currency` (declined at Review 59; carried from R58)

**anchor-commit: `7b20d258`**


# Review 60 (2026-10-07) — the first review that fired, and what the window counts

Forty merges since Review 59 against a period of twenty — the review fired and blocked the push of B1487's seal, as
B1461's rule says it should; this block is written under that block. A window of 40 first-parent commits
(`7b20d258..aab434644`) and 22 arcs with a verdict, B1465–B1486, plus the B1487 seal. The window is the crossing's:
the re-read of the record, the spin swap decided (Theorem A, the sign law, the hand, the end curve), the sign located in
the grammar, one object found to gate both nearest approaches, the SM seat's one generation read by a second route and
its two orders fused, and the generation lane audited at the owner's word. All three core lines below are the tools'
output (`scripts/review/review_tools.py --fresh-clone`), not written by hand.

**fresh-clone: PASS @ fa6195c1** (gates all PASS; belt ok; run against the review's own commit, since the clone needs the new anchor to pass `review-fires`) · **sample seed: 7b20d258**; to be read in full: B1467, B1469, B1474, B1478, B1479 ·
**gate controls: 43 registered** failing-path tests; unregistered: none.

## 1. The loop (Review 59's block, closed or carried; the aged items dispositioned)

Review 59's three own items are paid: R59-1 (B1465), R59-2 (B1468), R59-3 (B1469). Of the carried: **R58-4** (the
harvest) is at its third carry and is resolved into R60-2, its remainder named; **R58-5** (the literature checks for the
four theorems of 2026-09) is at its third carry and is resolved into R60-5 — nothing in the window touched them, and
the owner's rule of 2026-10-06 (verify load-bearing mathematics even if published) raises their price. **The five
declined-and-carried items are closed here, finally, with their reasons kept on the line** — R55-1, R55-7, R55-12,
R56-1, R56-3 were declined at Review 59 and carried only because the convention had no closing mark for a declined
item; they are marked closed below so the carry-age gate stops counting them. Nothing is carried a fourth time without
a disposition.

## 2. The branch inventory (B763 rule)

Nine unmerged leaves, all registered. **Two new since Review 59, both found by the suite's lane survey, both
registered inside the landing that found them:** `<v>/kind-hypatia-uk0vv9` (one commit: B1035's three receipts pinned
beside its lock; author field the repository's; not integrated, S63) and `<v>/project-thread-hctlox` — **the owner's
new seat, hired 2026-10-07 "for fresh approach"**, by its own words "Seat LP (the listening thread)", own numbering,
"a seat id for main to harvest … claims no B-number". It sealed LP01 THE COMMON COVER before its run and has since run
it (§8). The SM-derivation lane moved 307 commits in the window and is read to `33b14d53` here (sm:B1533–B1547). The
web seat's branch, opened 2026-10-06 at the owner's word, is read to `7c5bb737` (its first-background relay) and has
one further commit. **Codeberg is behind origin on three seat lanes** (SM-derivation, web-seat, and LP, which is on
origin only); the pre-push hook refuses every push while this review is unwritten, so the mirrors are made in this
review's landing, after the block, and reported in R60-1.

## 3. Protocol integrity — the headline

**Four times in this window the record's own instruments caught the reviewer, and twice they caught him late.**
(i) B1483's seal commit also landed nine owed RETRACTIONS rows; a seal landing runs the gates and not the suite, and a
lock pins the paper's count of that index — main carried a red lock for a day until S65's suite found it (29 → 38;
the paper, its generator and the lock repaired). Rule registered: a seal commit carries nothing but the seal
(PRACTICES, S65). (ii) A run log committed at S65 held a traceback with a machine path; the lock that forbids it reads
files only once tracked, so S66's suite caught it. (iii) B1486's sealed code built one cocycle with the wrong
transposition; the sealed run's own first-order check read 140 where it should read 0, so the sealed numbers for that
cell were not even cocycles — corrected, the sealed output kept, both states re-run, the correction disclosed on the
page; the seal tool flags the two changed files above, and this is their reason. (iv) Three lanes appeared on origin
mid-suite in the window (hypatia, LP, and the SM seat's own movement) and the lane survey failed the suite until each
was registered — the gate working as designed. **And the one that mattered:** the only generation-shaped reading at a
hyperbolic point on any lane (sm:B1530) was read by one seat for four days while three further arcs on that lane
built on it; the second route came only when the owner asked for an audit. B1487 lands the rule and the gate
(`seat-positive-verified`): a main arc that builds on a seat's result declares `rests_on_seat` and needs a VERIFIED
harvest row.

## 4. Provenance spot-sweep

10 641 added lines scanned, 0 hits, 0 in public-facing files. The three new tracked pages of the window (THE_REREAD,
THE_CROSSING, THE_FIFTH_FORCE_QUESTION, THE_GENERATION_LANE_AUDITED) quote the record's own earlier sentences — 18 of
them re-verified at their commits in THE_REREAD — and none claims an outside verification.

## 5. Advancement, errors, vocabulary

LAW_MAP +10 rows (T-QUARTER-FORCES-SWAP, T-PERIPHERAL-SIGN, T-QUARTER-IS-RHOMBIC, T-ROTATION-PI, T-SIGN-IS-THE-BIT,
T-HAND-IS-A-PHASE, T-SIGN-IS-ONE-MOVE, T-END-CURVE and the two scoped statements B1480, B1484), THEOREM_REGISTRY +8.
Error instances filed: E54 ×1 (the absence claim of L244, found by the SM seat), E82 ×1 (the sealed sign detector of
B1459, B1463). No new classes. **New vocabulary not in TERMINOLOGY: "spin swap", "swap phase", "the crossing plan"** —
entered at this review (TERMINOLOGY, "Added at Review 60"), with "the hand", "the end curve" and "a count of ends".
Gates not named by any test: `path-refs`, `representation-sweep`, `test-vacuity` (unchanged since Review 58; R60-4).

## 6. The chain gap, adjudicated

774 of the record's arcs are on a synthesis surface and not in the chain; the top by surface degree: B1098 (8), B959
(7), B1100 (7), B952 (7), B1086 (6), B1000 (6), B1070 (6), B743 (6). **No promotion this review**, for Review 59's
reason — these are the closing campaign's and the value channel's results — with one change of standing: B959's
sentence in THE_SM_VERDICT §2.1 ("no centralizer construction on this object") is now scoped on the page to m004
(S65), so if it is ever promoted it enters as a statement about the root.

## 7. The sample, read

Five arcs drawn by the anchor, all this seat's own in this window. Checked on each: the verdict file carries the scope
tag (all five; reach general, general, class, single, class), the lock exists and ran in the window's suites
(`test_b1467_seats_evening`, `test_b1469_sep16_rowed`, `test_b1474_spin_swap_1a`, `test_b1478_web_seat_harvest`,
`test_b1479_the_bit_is_the_sign`), the "Seen first" section is present on all five. **Four of the five have no
"Disclosed" section** — B1467, B1469 (harvest arcs), B1474 (sealed; its disclosure lives in its preregistration and its
R92 addendum of 2026-10-07) and B1478 (a ruling arc). The rule of B1454 asks it of preregistrations, and the two sealed
arcs of the five carry it there; the convention for FINDINGS is uneven and is left as it is, named here. B1474's coset
rule was withdrawn as a law in this window by addendum (R92), and B1475's counts read as lower bounds — the two
corrections the sample's own arcs needed were already on the record.

## 8. Harvest and relays

Harvest in the window: the SM seat's 13 arcs sm:B1533–B1545 (rows 886–898) and nine relays, the web seat's branch
(rows 879–885, 899), the LP seat (row 900), the hypatia lane. **During this review the lanes moved again and are rowed
here:** sm:B1538 banked (room for two: P7′, P8′ false on the regenerated records), **sm:B1546 NEGATIVE** (N₄₅'s classes
of cup rank one and two are a symmetric matrix's rank locus, Proposition L, every one at I(W) ≥ −1: no three on N₄₅ at
the trivial character at any class), sm:B1547 sealed (the room-three members: order-8 characters trivial on every cusp),
and **LP01 run**: m004 and m202 share a cover of degree 24, s959 one of degree 36, o10_150726 one of degree 20 — the
figure-eight group being a congruence subgroup of level 4 in PSL(2, ℤ[ω]) — each chiral and none with the three:
"chirality reaches the tower above the root; the count of three does not." All at headline level; none re-run here.
Remaining debt: the audit lane's 35 and the audit fork's 52 unrowed items (R58-4's remainder → R60-2), none aged past
21 days. Relays: 43 outbound open, 23 inbound open, 456 banked, 38 declined.

## 9. What this review cannot say

It did not re-read the merged commits line by line; it ran the suite ten times in the window on landing trees and
once in a fresh clone. Its sample is five of twenty-two, all by the reviewer. It took the harvest gate's counts as
given and read the lanes' newest arcs at headline level only. It cannot say whether the SM seat has read main's audit
of its lane, nor whether the owner has chosen between the options put to him (pause the cover search and re-aim at
the ends; the rules of counting with one gate) — main acted on its own recommendation, reversibly.

### Action items (Review 60)

- [x] R60-1: mirror the three seat lanes to codeberg (SM-derivation at `33b14d53`, web-seat at `d40c1ab6`, LP at `8b6df98f`) once the push is unblocked by this review, and record the heads in the next landing (owner: cc; source: §2) — **paid 2026-10-07 (S68's landing):** all three fast-forwarded; origin = codeberg on each
- [>] R60-2: row the audit lane's 35 and the audit fork's 52 unrowed items at headline and verdict level in one harvest arc, newest first (owner: cc; source: §8; the remainder of R58-4 after R59-3)
- [x] R60-3: verify LP01 on this bench — the congruence claim for the figure-eight group and one of the three common covers (degree 20 over m004, 4 over o10_150726) with B1418's instrument — and rule what its "chirality reaches the tower, three does not" means for FK14 (owner: cc; source: §8) — **paid 2026-10-07 (B1490):** level 4 in the standard sense (B731's level 8 is the other convention; both right), two covers rebuilt and measured, every number as the seat's; for FK14: in F-CI a three needs both an order-3 isometry and a hexagonal end it fixes — the covers keep one or the other, never both
- [x] R60-4: paid at S72 (2026-10-07) — the three gates' failing-path tests in `tests/test_gate_failing_paths.py` now also assert the gate's registration under its name (`gates.GATES["path-refs"] is gates.gate_path_refs`, and likewise); the review criterion reads 44 named by a test, none unnamed (owner: cc; source: §5; carried from Review 58's gate audit)
- [>] R60-5: pay what main owes the SM seat — one N₄₅ reading from scratch (ζ⁰ eigenspace, interior part, generic class, (−1, −10)), the literature on Lemma F — and R58-5's four literature checks under the owner's rule of 2026-10-06 (owner: cc; source: §1, §3)
- [x] R60-6: rule the SM seat's nine GENESIS proposals P1–P9 against v1.15, P6 and P7 against FK13/FK14 (owner: cc; source: §3) — **paid 2026-10-07 (B1489, GENESIS v1.16):** P1 paid at v1.15; P3, P7 adopted with main's verification; P2 in main's words with its limit; P4, P5, P6, P8 at the seat's grade; P9 recorded under FK14
- [x] R60-7: paid at S72 (2026-10-07) — `census_swap.py`'s module-level replacement of `realness.setup` is now a context manager scoped to one verdict (the import has no side effect; the verdicts unchanged; both arcs' tests pass); disclosed in dated addenda on B1476 and B1477 (owner: cc; source: S63)
- [x] R58-4: resolved into R60-2 at its third carry — the harvest's concrete remainder (the audit lane's 35 and the audit fork's 52 unrowed items; R59-3 paid the rest) is now a named item with an owner (carried from R59)
- [x] R58-5: resolved into R60-5 at its third carry — the four literature checks (T-SLOPE-LAW, T-RANK-BOUND, T-PERIODIC-CURVE, T-MASS-TERM) are named there under the owner's rule of 2026-10-06 (carried from R59)
- [x] R55-1 (ex-R54-1): closed as declined (Review 59's reason stands: the two screens are not owed; B1247 and the triage register)
- [x] R55-7: closed as declined (Review 59's reason stands: the correction rule is enforced by four gates)
- [x] R55-12: closed as declined (Review 59's reason stands: a promotion needs a card and a grade; UNJUDGED until carded)
- [x] R56-1: closed as declined (Review 59's reason stands: the harvest-debt gate ages rows on its own ratchet; the concrete remainder is R60-2)
- [x] R56-3: closed as declined (Review 59's reason stands: CLAIMS.md's rewrite is Stage 6 of THE_FOUNDATION_LOCK_PLAN and a declared debt of `doc_currency`)

**anchor-commit: `aab434644`**

# Review 61 (2026-10-08) — the weave's window: what the record's own controls caught, and what the three now is

Thirty-seven merges since Review 60 against a period of twenty — due, not yet blocking (the block is at forty); written
before the next seal. A window of 37 first-parent commits (`aab434644..b7ce48c5c`) and 21 arcs with a verdict,
B1487–B1499 and B1600–B1607, the SM seat's reserved range 1500–1599 jumped by main's numbering at S80. The window is
the weave's: the ends and the room (B1487–B1499: a generation is a cusp where the class dies; the two supplies of a
count never meet on the family; the room needs genus), then the owner's rule of 2026-10-07 — threads are every allowed
object, the weave is the joint action of all moves — adopted (B1600) and computed (B1601–B1607): the common point is
each odd-trace thread's geometry mod 3; the class index is not an index (no flat-module count on a thread is one); the
root's pair is alone on odd trace to length eight, certified; the SM seat's W19–W24 verified on main and graded — the
flavour three derived, the gauge three a selection; and the principle's own tick computed — two hands, complementary,
neither derived on the weave. All three core lines below are the tools' output (`scripts/review/review_tools.py`,
`--json` and `--fresh-clone`), not written by hand.

**fresh-clone: PASS @ b7ce48c5** (gates all PASS; belt ok) · **sample seed: aab434644**; to be read in full: B1491, B1495, B1499, B1603, B1607 ·
**gate controls: 44 registered** failing-path tests; unregistered: none.

## 1. The loop (Review 60's block, closed or carried)

Review 60's seven own items: five paid in the window (R60-1 at S68, R60-3 at S70 as B1490, R60-4 and R60-7 at S72,
R60-6 at S69 as B1489). **R60-2** (the audit lane's 35 and the audit fork's 52 unrowed items) is at its first carry:
nothing in the window touched those lanes (their tips are 2026-10-04 and 2026-10-06, unchanged since Review 60) and the
harvest-debt gate's ratchet ages the rows on its own; carried as R61-1 with a date. **R60-5** (what main owes the SM
seat: N₄₅'s ζ⁰ eigenspace read from scratch; the literature on Lemma F; the four literature checks of 2026-09) is at
its first carry, **part-paid:** B1494 rebuilt N₄₅ on main (degree 45 over m003, five cusps, ℤ⁹ ⊕ (ℤ/2)², the unique
candidate) and reproduced the seat's rooms at its 2048 sign characters; the (−1, −10) generic class, Lemma F's
literature and the four checks are not done; carried as R61-2 with the paid part struck. Nothing from earlier blocks
is open (the tools: open items left in superseded blocks: none).

## 2. The branch inventory (B763 rule)

Nine unmerged leaves, all registered, all on both remotes, none out of step (the tools; the mirrors were made at every
landing of the window). The SM-derivation lane, 395 commits ahead of main, is read to `5dfe88f8c` (its
sm:B1549–B1552 and its weave dossier W1–W29, rows 905–945); the LP seat (three commits ahead of main, tip 2026-10-06)
is unchanged since its LP01 run, rowed at Review 60; the web seat, the hypatia lane, the audit lane and the audit fork are unchanged
since Review 60 (R61-1). No lane appeared mid-suite in this window; `lane_survey` ran green on every landing.

## 3. Protocol integrity — the headline

**Three times in this window something wrong was caught before anything was built on it; the one that mattered was
caught by a theorem run as a control.** (i) B1602's census read a third odd-trace carrier (−LLRLRLRR, one member reading (+3, +1)); B1604
proved that every twisted Euler characteristic vanishes on a cusped 3-manifold and ran the identity χ = 0 as a control
on the instrument — it held on 196 modules of six clean covers and failed on that one: the cover's SnapPy relators are
720–902 letters and the four's relator residual at 40 digits was 6 × 10², noise read as a reading. The carrier was
withdrawn by addendum, B1603's kinds restated on reliable covers (116 generation-shaped readings, six kinds), B1492
given a validity condition (the four's residual far below the rank tolerance; χ = 0 checked), and B1605 re-read all 29
unreliable covers from the base at 400 bits — every kernel certified, the root's pair alone. **The standing rule it
names: an instrument with a conserved quantity runs that quantity as a control on every reading (E85, §5).** (ii) B1607
sealed "σ = P∘R" and the run returned False: the rule is L∘P and P∘R is the mirror rule, same matrix — a letter, caught
by the sealed computation, corrected post-seal and disclosed; nothing downstream used it. (iii) After S87's suite a
lock failed on a legitimate change: B1606's test pinned GENESIS's header to "Version 1.28" and v1.29 landed — the pin
repaired to a monotone check in two tests, the suite not repeated for it, disclosed on the log (E86, §5).

**Seals.** Fifteen in the window, every one sealed before its results and on both remotes. Five have files changed
after the seal (the tools' "defects"): B1490 (the E21 naming and the B731 note, amended in place with dated notes, the
ledger recording two commits), B1493 (`room.py`'s second supply used the SL(2) lift where the seat's ρ₁ is the four —
corrected, the sealed outputs kept in `sealed_run/`), B1494 (`companions.py`), B1495 (`cross.py`), B1499 (`fusion.py`'s
threshold 10⁻⁴⁰ unreachable at a residual floor of 10⁻³⁶ — loosened to 10⁻³⁰ "at the floor", the sealed run kept). **Each
page discloses its change and keeps its sealed run**; the seal tool cannot tell a disclosed change from an undisclosed
one, and should (R61-4). **The gate `seat-positive-verified` (B1487) was honoured in the letter and found a gap in its
reach:** B1606 rests on the seat's W19–W24, which are dossier items, not seat arcs, so `rests_on_seat` is empty by the
gate's own rule and the verification lives in the harvest rows (W20, W21, W22 VERIFIED on main before the grade). A
main arc resting on a seat's dossier item escapes the gate (R61-3).

## 4. Provenance spot-sweep

14 658 added lines scanned, 0 hits, 0 in public-facing files. The window's new tracked pages (THE_WEAVE,
THREE_GENERATIONS_RESEARCHED, the generation-lane audit) make no claim of outside verification; the deep-research
report of B1496 is archived as a report and graded on the page.

## 5. Advancement, errors, vocabulary

LAW_MAP +5 rows (THE ENDS, THE ROOM, THE ROOM NEEDS GENUS, THE COMMON POINT IS THE GEOMETRY MOD 3, THE CLASS INDEX IS
NOT AN INDEX), THEOREM_REGISTRY +6 (T-INDEX-IS-MIRROR-EVEN, T-THREE-NEEDS-ENDS, T-COMPANION-NO-ROOM,
T-ROOM-NEEDS-GENUS, T-COMMON-POINT-MOD-3, T-NO-INDEX-IN-THREE). GENESIS moved v1.14 → v1.29 in the window (fifteen amendments), every step
by an adoption script with `--check`. **Errors: the tools found no ledger rows filed in the window; two classes are
filed at this review** — **E85 the UNCONTROLLED-PRECISION READING** (a numerical instrument read outside the precision
its inputs allow, with no conserved quantity run as a control; instance: B1602's third carrier, caught by B1604's χ = 0)
and **E86 the MOVING-TARGET PIN** (a lock that asserts the current value of something that legitimately moves, so the
next honest change fails the suite; instance: B1606's test on GENESIS's version, found at S87). **Vocabulary not in
TERMINOLOGY** (the tools' candidates, the load-bearing ones glossed at this review under "Added at Review 61"): the
common point, odd-trace thread, the forced cover, the floor and the ceiling (the seat's), the second supply, the four's
residual, generation-shaped reading, the two hands; the rest of the list ("length eight", "trivial line", "negative
scoped", "read main") are phrases, not terms. Gates not named by any test: none (R60-4 paid).

## 6. The chain gap, adjudicated

791 of the record's arcs are on a synthesis surface and not in the chain; the top by surface degree unchanged (B1098,
B959, B1100, B952, B1086, B1000). **No promotion this review**, for the reason of Reviews 59 and 60. The window's own
candidates for the chain are its theorems (T-COMMON-POINT-MOD-3, T-NO-INDEX-IN-THREE) and the grade of B1606; they
enter the claim pool as rows and wait for a card.

## 7. The sample, read

Five arcs drawn by the anchor. Checked on each: the verdict file carries the scope tag (all five; reach general,
single, single, class, general), a lock exists and ran in the window's suites, "Seen first" and "Disclosed" sections
are present on all five (the unevenness Review 60 named is gone in this window). **B1491** (PROVED, thread): the
correction of T3 on the seat's relay and the fixed-point companions — no preregistration, a correction arc by
construction. **B1495** (NEGATIVE, thread, sealed): the orbit module reads (3, 9) — its `cross.py` changed after the
seal, disclosed; its claim line was sharpened at S79 by the two-standards addendum (the orbifold standard, which the
orbit satisfies, against the smooth). **B1499** (NEGATIVE scoped, thread, sealed): the fusion on the first room reads
(0, 0) — the threshold loosened to the residual floor, disclosed. **B1603** (NEGATIVE, weave, sealed): the count at
every member — corrected at S84 by addendum after the precision audit (the (1, 0) and (3, 1) kinds withdrawn); the
correction is on the page and on the verdict line. **B1607** (PROVED, weave, sealed): the letter (§3). Two of the five
needed a correction after their seal and both carry it: the record's correction routine worked twice in the sample.

## 8. Harvest and relays

Harvest in the window: rows 905–945 — the SM seat's sm:B1549–B1552 (among them: the three-orbit does not single out
+LLLR; the count at the spin vacuum is zero at all 864 readings, NEGATIVE) and its weave dossier W1–W29 (W1–W4, W10, W20, W21,
W22, W26 VERIFIED on main by own code; W16 is the seat's verification of main's B1601 and B1604; W19, W23–W25, W27–W29 registered; W29 NEGATIVE as a derivation by the seat's
own rule), the LP seat's LP01. Relays: 62 outbound open (up from 43: main wrote to the seat at every landing of the
window and the seat answers by its dossier, not by closing rows — R61-5), 21 inbound open, 465 banked, 38 declined.
Remaining debt: R61-1.

## 9. What this review cannot say

It did not re-read the merged commits line by line; it ran the suite at every landing of the window (S65–S87) and once
in a fresh clone. Its sample is five of twenty-one, all by the reviewer. It took the harvest gate's counts as given and
read the lanes' newest items at headline level, verifying by own code only what main built on. It cannot say whether
the owner's open decisions of 2026-10-07 (A, (a)) are still open or moot under the weave; main acted on its
recommendation, reversibly, and the weave has since moved the question.

### Action items (Review 61)
- [x] R61-1: **paid at S96 (B1619): 87 harvest rows and 37 relay rows, the harvest debt zero on every lane** — row the audit lane's 35 and the audit fork's 52 unrowed items at headline and verdict level in one harvest arc, newest first, before Review 62 (owner: cc; source: §1; carried from R60-2, itself the remainder of R58-4 after R59-3)
- [>] R61-2: pay what main owes the SM seat — N₄₅'s ζ⁰ eigenspace, interior part, generic class (−1, −10), from scratch (the room at its sign characters is paid, B1494); the literature on Lemma F; the four literature checks (T-SLOPE-LAW, T-RANK-BOUND, T-PERIODIC-CURVE, T-MASS-TERM) under the owner's rule of 2026-10-06 (owner: cc; source: §1; carried from R60-5, which absorbed R58-5)
- [>] R61-3: extend `seat-positive-verified` to a seat's dossier items — a main arc that rests on a seat's W-item names it (`rests_on_seat` accepts `sm:W21`-style ids) and the gate requires a HARVEST row marked VERIFIED for it; failing-path test and GATE_CONTROLS row (owner: cc; source: §3)
- [>] R61-4: the seal tool distinguishes a disclosed post-seal change (a page that names the changed file and keeps `sealed_run/`) from an undisclosed one, and reports only the latter as a defect (owner: cc; source: §3)
- [>] R61-5: a relay-closure pass with the SM seat at the next harvest — the 27 open rows to SM_AND_CODEX of the window closed where the seat's dossier answered them, and the seat's two open asks of main (its sign convention for Q; the explicit Λ₊) answered or declined (owner: cc; source: §8)
- [x] R61-6: E85 and E86 filed in ERROR_LEDGER with their standing rules; the window's eight load-bearing terms glossed in TERMINOLOGY (this review)

**anchor-commit: `b7ce48c5c`**

# Review 62 (2026-10-09) — the flavour window: the weave's symmetry counted on every subgroup, and the one false line the landing step wrote

Twenty-nine merges since Review 61 against a period of twenty: due, not yet blocking (the block is at forty). Written
after S100 and before the next seal. The window has 29 first-parent commits (`b7ce48c5c..d85301ad5`) and 14 arcs with a
verdict, B1608–B1621.

**What the window did.** The weave's flavour campaign, under the owner's reopening of value contact (2026-10-08):
- the hands (B1609, B1610) and CP as the swap (B1611);
- the mixing patterns the weave fixes, none in the data (B1612), and TM1's forward prediction, falsifier P10 (B1613);
- the observer layer on the weave (B1614);
- the couplings, the neutrino masses, τ = ω and the weighted cell: no value from the weave's symmetry (B1615–B1618);
- the codex lanes rowed (B1619);
- after the owner's restatement of the goal (structure plus how many free numbers): every subgroup under three mass
  tensors, the weave reducing none of the 13 (B1620), and the principle's clock and tick (B1621).

GENESIS moved v1.29 → v1.35. τ = ω was tagged and then retired as tested. The write-up for outside review is on main.
All three core lines below are the tools' output (`scripts/review/review_tools.py`, `--json` and `--fresh-clone`).

**fresh-clone: PASS @ d85301ad** (gates all PASS; belt ok) · **sample seed: b7ce48c5c**; to be read in full: B1608, B1609, B1610, B1612, B1617 ·
**gate controls: 44 registered** failing-path tests; unregistered: none.

## 1. The loop (Review 61's block, closed or carried)

Review 61's six items:
- **Paid:** R61-1 at S96 (B1619: 87 harvest rows and 37 relay rows, the debt zero), and R61-6 at the review itself.
- **R61-2** (what main owes the SM seat: N₄₅'s generic class from scratch, Lemma F's literature, the four checks) was
  not touched. The window was the flavour campaign. Carried as R62-2, **its second carry** (R60-5 → R61-2 → R62-2).
  At the next review it is resolved, declined with a reason, or waived.
- **R61-3** (seat-positive-verified for dossier items) and **R61-4** (the seal tool telling disclosed post-seal changes
  from undisclosed ones) were not touched; first carry, as R62-3 and R62-4.
- **R61-5** (the relay-closure pass) got worse: outbound open relays went 62 → 72, because main wrote to the seats at
  every landing and the seats answer in their dossiers, not by closing rows. First carry, as R62-5.

## 2. The branch inventory (B763 rule)

Nine unmerged leaves, all registered. **Two are out of step on the mirror:** the SM-derivation lane (3 commits) and the
audit lane (2) are behind on Codeberg. **Since the evening of 2026-10-08, Codeberg refuses every push with "Forgejo:
Quota exceeded".** Main on Codeberg stops at S98 (`014561417`); S99, B1621's seal and S100 are on origin only. That is
the owner's account to resolve; nothing on the remote was deleted (R62-1). The lanes moved in the window: the SM seat
to `e077e4ba0` (W30–W41, its verifications of main's B1615–B1617) and the audit lane to `c8c910a77` (the physical
four-Weyl packet); both are rowed (1049–1056).

## 3. Protocol integrity — the headline

**The window's one false line was written by the landing step, not by an arc.** S96's suite printed "1 failed, 7226
passed, 68 skipped". The landing script's pattern read the summary without its optional failure field and wrote
"0 failed", and S96 was pushed with that line. The failure itself was a lock pinning a harvest pin that B1619 moved (an
E86 instance). It was caught minutes later on reading the raw summary, and S97 corrected the line and repaired the lock.
**E87 was filed with its standing rule: each count read by its own keyword, and every landing gated on the suite's exit
status. Every landing since has been certified that way (S97–S100).**

Three more things were wrong and were caught before anything was built on them:
- **The owner's condition** "not conclusions on threads alone but in whole weave" found that B1615's and B1616's
  residual-vacuum cells tested four chosen elements, not every subgroup. Both were scoped by dated addenda, and B1620
  then took every subgroup.
- **B1619 wrote that the audit lane's two-neutral test was "sealed and unrun"** when it had been executed. The codex
  caught it, and an addendum corrects it. It is filed at this review as an **E58 instance**: the packet was judged from
  its design and seal files, not its findings.
- **B1620's post-seal rank function counted rounding noise as rank.** Its own control caught it (permutation patterns
  reporting dimension 2), and every post-seal run was repeated with an absolute floor. Filed at this review as an
  **E85 instance**.

**Seals.** Twelve in the window, every one sealed before its results. The tools' one "defect" is B1621's seal missing
from Codeberg, which is the quota, not the seal. The post-seal changes are each disclosed on their page:
- B1609 computed the 78's sectors after the seal;
- B1612 deviated in its data source (nu-fit.org's certificate had expired, so NuFIT 6.0 from the arXiv table);
- B1618 gained its odd-weight addendum;
- B1620 has three post-seal checks.

The seal tool still cannot tell a disclosed change from an undisclosed one (R62-4).

## 4. Provenance spot-sweep

7 135 added lines scanned, 0 hits, 0 in public-facing files. The write-up for outside review
(`docs/THE_DERIVED_STRUCTURE_FOR_REVIEW.md`) claims no outside verification. It asks for it, and sending it is the
owner's decision.

## 5. Advancement, errors, vocabulary

- **Tables.** LAW_MAP +5 rows (S93's rows for B1606, B1609–B1610 and the window's structure); THEOREM_REGISTRY +0. The
  window's exhaustive statements are candidates for the registry, not yet filed (R62-6):
  - on every subgroup and under three tensors, the weave's symmetry reduces none of the 13 (B1620);
  - couplings in τ alone give permutation mixing (B1620);
  - the clock acts within the parity grading (B1621).
- **GENESIS** went v1.29 → v1.35 in six amendments, each by an adoption script with `--check`.
- **Errors.**
  - **E87 the MISPARSED VERDICT LINE** was filed at S97.
  - Instances in the window: E82 (B1610's self-conjugate detector) and E86 (B1467's pin).
  - Filed at this review: E85 (B1620's rank floor) and E58 (B1619's headline).
- **Vocabulary.** The tools' candidates ("weave sealed", "weave allows") are phrases. Six load-bearing terms of the
  window are glossed under "Added at Review 62": the parity grading, the clock, the tick, the mass tensor, the family
  dimension, a residual.

## 6. The chain gap, adjudicated

805 of the record's arcs are on a synthesis surface and not in the chain. The top by surface degree: B1098 (8), B959,
B1100, B952 (7), B1086, B1000, B1484, B1070 (6). **No promotion this review**, for the reason of Reviews 59–61. The
window's candidates are B1620's count and B1621's two data. They go to the claim pool through R62-6.

## 7. The sample, read

Five arcs drawn by the anchor. On all five the verdict carries the scope tag, a lock exists and ran in the window's
suites, and "Seen first" and "Disclosed" are present.
- **B1608** (PROVED, a process arc): Review 61 itself. It has no preregistration by construction.
- **B1609** (PROVED, weave, sealed): the even subweave. The 78's sectors were computed after the seal, disclosed, and the
  sealed run is kept.
- **B1610** (NEGATIVE, weave, sealed): the hands on the founding torsor. Its sealed detector's spectrum was its own
  conjugate (E82). The headline was refuted, the mechanism corrected, and both are on the page.
- **B1612** (PROVED, weave, sealed): the mixing patterns. The data-source deviation and two post-seal computations are
  disclosed.
- **B1617** (NEGATIVE, weave, sealed): the weave at τ = ω under the owner's tagged postulate. B1618 and its addendum
  closed the weights, and the postulate was retired as tested at S99.

One of the five needed a correction after its seal, and it carries it.

## 8. Harvest and relays

**Harvest:** rows 941–1056 in the window. These cover the SM seat's W30–W41; the audit lane's 35 and the audit fork's
52 items (B1619); and the audit lane's physical four-Weyl packet and its currency repair. The harvest debt is zero on
every lane.

**Relays:** 72 outbound open, 21 inbound open, 465 banked, 38 declined. The SM seat answered main's S93–S95 relays in
its dossier (W38 and W40 verify B1615–B1617 with its own code), but the rows stay open until the closure pass (R62-5).

## 9. What this review cannot say

- It did not re-read the merged commits line by line. It ran the suite at every landing of the window (S88–S100) and
  once in a fresh clone at `d85301ad`.
- Its sample is five of fourteen, all by the reviewer.
- It read the lanes' newest items at headline level, except where main built on them. W39's tensor reading was taken
  up and computed in B1620; the seat's verifications of main (W38, W40) were read, not re-run.
- It cannot say when the Codeberg mirror will be whole again.
- It cannot say whether the owner will send the write-up, or to whom.

### Action items (Review 62)
- [>] R62-1: restore the Codeberg mirror — the owner frees space or raises the quota on the account; then main pushes main (S99, B1621's seal, S100 and after) and mirrors the SM and audit lanes (owner: the owner, then cc; source: §2)
- [x] R62-2: **resolved at S101 (B1623): the literature checks paid (Lemma F related, not found; T-PERIODIC-CURVE (A) implied by Tillmann–Yao; the other three not found as stated); Lemma F's step (2) verified on main; the N₄₅ from-scratch reading declined with its reason (no claim rests on it; B1604)** — pay what main owes the SM seat — N₄₅'s ζ⁰ eigenspace, interior part, generic class (−1, −10), from scratch; the literature on Lemma F; the four literature checks (T-SLOPE-LAW, T-RANK-BOUND, T-PERIODIC-CURVE, T-MASS-TERM) — **second carry; at the next review resolved, declined with its reason, or waived** (owner: cc; source: §1; carried from R61-2, itself from R60-5, which absorbed R58-5)
- [x] R62-3: **paid at S103 (B1624): the gate checks `sm:W<n>` against the SM seat's VERIFIED row; run on the record it failed on B1606 resting on the unverified W19; W19's facts verified on main by two routes and B1606's four dependencies declared** — extend `seat-positive-verified` to a seat's dossier items (`rests_on_seat` accepts `sm:W21`-style ids; the gate requires a HARVEST row marked VERIFIED); failing-path test and GATE_CONTROLS row (owner: cc; source: §1; carried from R61-3)
- [x] R62-4: **paid at S102: `seal_check` reports a change named on the arc's pages with its sealed run kept (or its sealed hash on a '# sealed at' line) as disclosed, not a defect; tested both ways; run on Review 61's window it found two of the five changes not yet disclosed on the page (B1490: files unnamed — addendum written; B1495: no sealed hash recorded — line added)** — the seal tool distinguishes a disclosed post-seal change (the page names the changed file and keeps its sealed run) from an undisclosed one, and reports only the latter (owner: cc; source: §3; carried from R61-4)
- [x] R62-5: **paid at S105 (B1626): 40 of the 65 open relays to the SM seat and the audit lane closed as answered, 25 kept open with their asks named (outbound open 72 → 33)** — the relay-closure pass — close the outbound rows to the SM seat that its dossier answered (W38–W41 answer S93–S95; the rest by reading each), and the open asks of main answered or declined (owner: cc; source: §8; carried from R61-5)
- [x] R62-6: **paid at S101: the three rows filed (T-WEAVE-REDUCES-NONE, T-TAU-ONLY-PERMUTATION, T-CLOCK-IN-GRADING); their cards wait for the claim pool** — file the window's exhaustive statements in THEOREM_REGISTRY with their cards — the weave's symmetry reduces none of the 13 on every subgroup under three tensors (B1620); τ-only couplings give permutation mixing (B1620); the clock acts within the parity grading (B1621) (owner: cc; source: §5)
- [x] R62-7: the E85 instance (B1620's rank floor) and the E58 instance (B1619's headline) filed in ERROR_LEDGER; six terms glossed in TERMINOLOGY (this review)

**anchor-commit: `d85301ad5`**

# Review 63 (2026-10-14) — the field window: what the seals catch, what only outside readers caught, and whether the work is banked

Thirty-nine merges since Review 62, against a period of twenty: due, one merge from the block at forty. Written at the
39th, before the next landing. The window has 39 first-parent commits (`d85301ad5..0bbbb6cab`), 23 arcs with a verdict
(B1622–B1645) and two sealed arcs not yet banked: B1637, a fit still running, and B1646, run and banked after this
review. At the owner's request (P-086) this review is also a banking-and-verification audit. At the register's request
(P-026–P-029) it is also a premise audit. Three agents of main's did the reading (the lanes; the VERIFIED rows, the relied-on
seat results and the register's DONE rows; the premises), read-only. Main checked every finding taken below against the
pages before writing it.

**What the window did:**
- Review 62's items paid: the literature checks (B1623), the seat gate (B1624), the seat's corrections (B1625), the
  relay closure (B1626).
- The weave on the ruled branch: W45, W46 and W50 on main; the couplings; the golden spectrum (B1627–B1636).
- The golden identity, proved from Ramanujan's degree-5 equation (B1638, B1639).
- The owner's frame audit and the point register (B1640; E88).
- W46 and the two objects (B1641).
- The field:
  - the zero modes' residue (B1642, NEGATIVE: antisymmetric);
  - the crossings census (B1643: no crossing yet, all by fiat);
  - a Higgs in the multiplicity space (B1644: one generation massless by Jacobi);
  - the half bound (B1645).

GENESIS moved v1.35 → v1.43.

**fresh-clone: PASS @ 0bbbb6ca** (gates all PASS; belt ok) · **sample seed: d85301ad5**; to be read in full: B1625, B1626, B1634, B1638, B1645 ·
**gate controls: 45 registered** failing-path tests; unregistered: none.

## 1. The loop

Review 62's seven items:
- **Paid:** R62-2 (B1623), R62-3 (B1624), R62-4 (S102), R62-5 (B1626), R62-6 (S101), R62-7 (at the review).
- **R62-1, the Codeberg mirror, is still open.** The remote's error changed from "Quota exceeded" to "Forgejo: Failed to
  execute git command" (P-067, with the owner). Codeberg's main stops at 2026-10-08; everything after is on origin only.
  Carried as R63-1, its first carry.

## 2. The branch inventory, and the lanes against their heads (P-086 a)

Ten unmerged leaves, all registered. **Every lane's harvest pin equals its origin head**, so nothing on any lane is
unread at headline level. Two gaps were found and repaired here:
- three of the audit lane's relays of 2026-10-13 had been harvested (rows 1108, 1111, 1113) but not rowed in
  RELAY_LEDGER; they are rowed now;
- the retired smlaws lane's pin row lacked its RETIRED marker; it has it now.

Every retired lane is absent from origin and tagged. The rest is P-126 and P-127:
- the gate code still lists four retired seats;
- `review-due` reports `harvest_debt --strict`'s failure and exits 0;
- one relay row is duplicated;
- fifteen open rows are addressed to retired seats;
- three lanes are missing from SEAT_REGISTER;
- one tag misnames a live lane.

## 3. Is the work verified as the rules say? (P-086 b–e)

- **(b) The VERIFIED rows.** The audit read every ledger row since 2026-10-01 whose disposition says VERIFIED, and 15
  older ones drawn by seed (14 confirmed; one, line 137, names an intake date rather than an arc, its re-run
  recorded in a B497 addendum). It opened each named arc. It confirmed 41 rows and flagged 13 lines.
  - **Not defects (2):** xB003 and the referee sweep (884, 920) are claims about main's own record, where reading the
    record is the check.
  - **Corrected here (9 lines), each with a dated note keeping the old label visible:**
    - sm:B1501 (718): the census timed out on main at both limits. The row said "VERIFIED-DIFFERS"; it now says the census
      was not re-run to completion.
    - xB032 (913): read in full, nothing recomputed, so CONSISTENT.
    - W9, W10 and W20–W22 (961, 962, 975, 977, 978): the checks are real and independent, but they sit in B1600's
      verification/ as addenda, while the rows named B1602 and B1605, whose pages never mention them. B1600 now has the
      addendum section and the rows cite it. B1606 rests on W19–W22, so this mattered.
    - W51 (1118): "VERIFIED in part … by hand", while B1634 says registered, not recomputed. Now REGISTERED.
    - W53 (1127): the input re-fetch is in B1637's preregistration, not B1639.
  - **Under-labelled, upgraded (1):** xB031 (912), VERIFIED by B1470 (6,435 of 6,435) but never updated.
  - **To P-125 (2):** sm:B1541 (936) is honest but is a reproduction, not a re-derivation; the three-orbit (949) has no
    artefact.
- **(c) The seat results the foundation relies on.**
  - Most are verified on main (W1–W4, W6, W10, W20–W22, W26, W39, W45, W46, W50, W56's parity rule, and twelve SM-seat
    arcs GENESIS cites).
  - Some are rowed as debt (W23, W24, W30, W44, W56's identity, W59, W62).
  - **Neither:** W42's census, W51's extremum census, W52's count, and a set of SM-seat and audit items GENESIS cites
    with only a REGISTERED row. Some of those citations are attributions (who named a frame), not reliance. P-124 owes
    the line-by-line reliance reading.
- **(d) The register's DONE rows.** All 35 were opened. Every cited arc and file exists. Three are amended:
  - P-019 was closed by reading, and the identity is not recomputed on main;
  - P-078's pin is superseded;
  - P-114 now carries B1645's sealing error.

  P-050 and P-065 rest on the owner's material outside the repository, by design.
- **(e) The sample in a fresh clone.** The five arcs drawn by seed were read in full. Their five locks pass in a clone at
  `0bbbb6ca` (12 of 12). Their instruments were re-run there, and every output is byte-identical to the banked one (§8).

**The answer to the owner's question.** The work is banked: every lane is read to its head, every seal preceded its
results, and every arc's lock passes in a fresh clone. It is mostly verified as the rules say. Where it was not:
- **The label "VERIFIED" was stretched.** It was applied to reproductions, readings and a timed-out run; those labels are
  corrected or rowed above.
- **The foundation leans on seat results never recomputed.** Three in THE_WEAVE, and some in GENESIS, now rowed (P-124).

## 4. The premise audit (P-026–P-029)

- **The frame (P-026).** The window's load-bearing "forced", "every", "only" and "cannot" were judged with their silent
  premises (20 claims). The frame audit (B1640) had already supplied the premises the record builds on most (the hand,
  the ansatz, "every coupling at ω"). Its scoping reached GENESIS and LAW_MAP but not every arc's own verdict file. Four
  repairs are owed and rowed:
  - **P-119.** GENESIS FK10 still carries B1629's unscoped "(k+1)/2^k at every length … not dynamical" and "B1629 shows
    it cannot be supplied by the principle's dynamics". B1629's addendum quantifies both. B1631 §1 says main recommended
    the owner's tagging of the unit on that sentence, while B1629's addendum says the tagging does not rest on it. **The
    two pages contradict each other.** The tagging itself is the owner's ruling and stands; the repair is the scope, and
    one correction line.
  - **P-120.** B1630's "never three distinct" holds only where the inner automorphisms act. On the ruled branch at i,
    B1635 found three distinct masses, the golden ones. B1630's claim line and THE_WEAVE's bullet are unscoped.
  - **P-121.** B1634's verdict file still calls the lift convention "forced". B1636's and B1638's verdict lines lack "for
    the record's hand". B1634's verdict line does not say its headline's second half is post-seal.
  - **P-122.** B1641's "the only lifts" rests on the Δ⁴ check alone, and "the two objects are one" rests on the seat's
    reading of the object as M₁,₂. B1642–B1646 build on it.
- **Post-seal positives (P-027).** B1634 is the clear case: its headline is mostly post-seal (P2–P6, labelled in §4 of
  its page, not in its verdict line). B1636's mechanism is post-seal and labelled. B1638 is PROVED numerically, with
  B1639 the proof. B1640 changed GENESIS without a seal; it is an audit arc, and it says so.
- **Vocabulary drift (P-028), confirmed.** The sharpest miss: **B1290 (September) posed FK10's question, "I-26 becomes a
  question about the cusp", in older words, and no Seen-first sweep in the window found it.** Others:
  - B92 (the systole) for B1629's lowest geodesic;
  - B415 (the Haar limit of the tower measure) for B1633;
  - B424, B8, B751 and B752 for B1636's golden spectrum;
  - the ℚ(i) arcs for B1630's τ = i;
  - B1443, B308 and B632 for B1644.

  Repair: an alias table and full-text sweeps (P-123).
- **Who catches errors (P-029), measured.** The window disclosed 29 errors:
  - the sealed cells caught 9 and main's own read-back or subagents 11, all computation-level;
  - every **premise-level** error was caught from outside main's seal loop: the owner, the owner's archive audit, the
    audit lane, the SM seat, or the frame-audit lenses the owner asked for;
  - two sealed cells passed vacuously and were caught by main's read-back, not by the seal (B1630's Z3, B1634's V1 and
    V2 at length ≤ 10); filed here as an E82 instance.

  The seal protects the computation, not the frame. **A review that audits premises is the standing repair (R63-2).**

## 5. Protocol integrity

- **Seals.** Sixteen in the window, every one sealed before its results. The tools' "not on every remote" is Codeberg
  (R63-1).
- **B1644's hash file.** It had a comment on a hash line, which the seal tool read as part of the file name. The comment
  now has its own line.
- **Post-seal changes are each disclosed on their page:** B1630 Z3, B1634 P1–P6, B1636 M1–M3, B1641 §2b, B1644's one
  cast, and B1645's exact identities.
- **Gates caught two slips before landing:** B1636's seal was pushed after its run (the gate blocked it, disclosed), and
  B1646's preregistration first carried a lane's full ref with its vendor prefix (the attribution gate blocked it; the
  leaf is used).

## 6. Advancement, errors, provenance, vocabulary

- **Advancement.** LAW_MAP +12 rows, THEOREM_REGISTRY +16. No row's stated status exceeds its arc, once the scope repairs
  above are made; until then P-119–P-122 name the four that do.
- **Errors.** One new class, E88 (the uncarried point). Instances: E85, E58, E65, E82 (three, and the two filed here),
  E53 and E1 (three). The standing rule E82 asks for (a cell must be able to fail on its domain) is now written into the
  instance filed here.
- **Provenance.** Two hits:
  - B1629's "Independently verified" heading described main's own verifier agents; it is retitled.
  - The other is a relay row describing main's own second route, which is not a pretense.
- **Vocabulary.** Eight terms glossed in TERMINOLOGY: the ruled branch, the golden coupling, the unit of end data, given
  Λ, the multiplicity space M, the theta triplet R, the isotropic cone, the point register.

## 7. What this review cannot certify

- **The lanes' newest items** were read at headline level. Nothing on a lane was re-run here except main's own sample.
- **Older VERIFIED rows.** The audit's (c) and (d) statuses were spot-checked by main, not all re-derived. The 143
  VERIFIED rows before 2026-10-01 outside the seeded 15 were not read.
- **Codeberg.** It cannot say when the mirror will be whole.
- **B1637's grading** (the fit is still running) is not part of this window.

## 8. The sample's sealed instruments, re-run in the fresh clone

In a clone of `0bbbb6ca`, the five sampled arcs' locks pass (12 of 12). Every instrument of the three computing arcs
was re-run from its own directory: B1638's `golden_identity.py`, B1645's `half_bound.py`, `post_seal_symbolic.py` and
`post_seal_cone.py`, and B1634's `w50_on_main.py` and `post_seal_w50.py`. Each exited 0 and rewrote its outputs, and
git shows no difference: **every output is byte-identical to the banked one.** B1625 and B1626 are ledger arcs; their
locks are their checks.

### Action items (Review 63)
- [>] R63-1: restore the Codeberg mirror; then push main and mirror the SM, audit and fork lanes (owner: the owner, then cc; carried from R62-1; P-067)
- [>] R63-2: make the premise audit a standing part of every review — each review judges its window's "forced", "every", "only" and "cannot" with their premises — as a governance delta in its own arc (owner: cc; source: P-029, §4)
- [x] R63-3: the scope repairs P-119–P-122 in one arc, with GENESIS's scope notes through adoption/amend.py and B1631's correction line; next after B1646's landing (owner: cc; source: §4) — done: B1648 (Review 64)
- [>] R63-4: the Seen-first alias table and full-text sweep for preregistrations, with a failing-path test, and the late Seen addenda (owner: cc; source: P-123)
- [>] R63-5: the reliance reading of GENESIS, THE_WEAVE and LAW_MAP against unverified seat results (P-124), and the REPRODUCED disposition with an artefact for every VERIFIED (P-125) (owner: cc)
- [>] R63-6: the enforcement gaps and the seat register (P-126, P-127) (owner: cc; the dependabot branches the owner's)
- [x] R63-7: filed at this review: nine ledger rows corrected and one upgraded, B1600's addendum, three relay rows, the smlaws marker, B1629's retitle, B1644's hash line, the E82 instance, eight terms glossed, P-119–P-127 rowed, P-019, P-078 and P-114 amended

**anchor-commit: `0bbbb6cab`**

# Review 64 (2026-10-16) — the field stage: one Higgs fails, the pull-back is asked, and the seals read in their own form

Thirty-four merges since Review 63, against a period of twenty: due. The window has 34 first-parent commits
(`0bbbb6cab..bf44d9032`) and 16 arcs with a verdict (B1637, B1646–B1660), written at the head. One read-only reviewing
agent of main's read the seeded sample in full and ran its locks. Main checked every finding taken below against the
pages before writing it.

**What the window did:**
- Review 63's scope repairs (B1648).
- The field at the puncture: the kernel (B1649), where a Higgs can couple (B1651), the frame tribunal (B1652), the rank
  of a point coupling (B1653), the boundary class's norm (B1654).
- Main's audit of its own negatives (B1655; E89, the failed guess as a door).
- The twisted frame: the electron's zero (B1656), the symmetric point (B1657), the twisted half bound (B1658), the joint
  law (B1659).
- The one-Higgs census (B1660, NEGATIVE as sealed, a scoreboard).
- The owner's passages on the push-back and the question "are we sure?" (P-177, P-179; firewalled).
- GENESIS moved v1.43 → v1.47; the price restated as 4 + 9 = 13. 0 of 19.

**fresh-clone: PASS @ bf44d9032** (gates all PASS; belt ok) · **sample seed: 0bbbb6cab**; to be read in full: B1648,
B1649, B1651, B1658, B1660 · **gate controls: 45 registered** failing-path tests; unregistered: none · **full suite:
7335 passed, 10 failed, 68 skipped (35:37, -n 8): eight fixed at the review, two parallel-only under investigation (§5b)**.

## 1. The loop

- **R63-1 (Codeberg): carried.** The account's quota (P-067) still blocks every Codeberg push. It is the owner's.
- **R63-2 (the premise audit as a standing part of every review): carried.** This review ran it on the sample only (§4);
  the governance delta is not written.
- **R63-3 (the scope repairs P-119–P-122): done** (B1648; the four rows DONE).
- **R63-4 (the Seen-first alias table, P-123), R63-5 (the reliance reading and REPRODUCED, P-124, P-125), R63-6 (the
  enforcement gaps and the seat register, P-126, P-127): carried.** All three are queued at Q5. The window spent itself
  on the field stage, and none was started. Four items carried for a second review is the loop's main debt.

## 2. The branch inventory and the lanes

- **Branches.** 10 unmerged leaves, all registered; none unclassified. `weave-physics-archive-2026-10-11` lives on one
  remote only, an archive of the owner's recovery files.
- **The four lanes are out of step with Codeberg**, the quota again (R64-1).
- **Every live lane is read to its head** (harvest-debt: NEW unrowed 0, relays without a row 0):
  - the SM seat at `1c6c3717`;
  - the web seat at `fc15550e`;
  - the audit lane at `7ae6451c`;
  - its fork at `0c6570ba`.

## 3. The declared modulus

- **Read in full:** the five seeded arcs, by the reviewing agent, with their locks run one at a time (all pass:
  B1648 3, B1649 2, B1651 3, B1658 2, B1660 2), and B1649's stored output spot-checked against its findings.
- **Read at banking only:** the other eleven arcs.
- **Certified mechanically:** the gates and the reproduction belt in a fresh clone at the head; every seal's hashes and
  order.
- **Not certified:** the eleven unread arcs' prose; the firewalled speculation files, which promote nothing; the seats'
  results not verified on main.

## 4. The sample, and the premise audit on it

| arc | finding | kind | done |
|---|---|---|---|
| B1660 | the headline "every cell holds as predicted" rounded two missed expectations (C1's start rates exceeded for S̃ and S̄; S̄ at 34.40 on two lines, not "several hundred"); a non-sequitur ("seven parameters cannot reach five targets"); "the only version with content" unscoped; the post-seal numbers in the claim line rested on files in the draft room | defect (E65 instance) | **repaired here:** the headline distinguishes the pass criteria from the expectations; the sentence rewritten; the explorations kept in `verification/after_the_seal/` with their outputs, hashed |
| B1658 | "cannot spread … by more than a factor 4 — exactly" is exact in t + 1/t, and first order in t for a nearly null Higgs; "one Higgs is out" assumes the ratios survive running (stated at its §3) | scope | R64-3 |
| B1649 | its findings still say the five zeros are "fixed by Jacobi's identity" (B1653 superseded that), and the frame caveat (the surface frame, the E8 flavon) sits only in the addendum and the claim line's bracket | scope | R64-3 |
| B1651 | the claim line carries about 2000 characters of post-seal reading beside the sealed cells; the post-seal `szego_check.py` is not hashed | scope | R64-3 |
| B1648 | a correction arc with no preregistration or hash list (acceptable), its lock under the arc, not `tests/` | note | — |
| B1649, B1651, B1658 | the locks pin the instrument's hash, not the stored output's; B1658's output has no hash line | note | R64-4 |

**The premise audit on the sample.** Every "every", "only", "cannot" and "exactly" in the five claim lines was read
against its premises.
- Two over-reach their premises: B1658's "exactly" and B1660's "only version with content".
- One is stale: B1649's "Jacobi's".
- The rest are scoped.
- The pattern of Review 63 recurs: the seals caught nothing here. The outside readers did, this time a reviewing agent
  and the review's own seal check.

## 5. Protocol integrity

- **Nine seals in the window.** Each was sealed before its results, and every hash matches except one.
- **The exception is B1654.** Four reviewer helpers kept beside its seal were changed after it at S131: an absolute path
  into the draft room made relative, an E80 instance.
  - S131 noted the change in the hash file, but kept the sealed hashes on plain lines and named the files nowhere in the
    findings, so the seal check (R61-4) counted them as undisclosed.
  - **Repaired here:** the sealed hashes are now `# sealed at` lines, a findings addendum names the four files, and the
    check is clean (69 of 69).
- **"Seal not on every remote" on all nine** is Codeberg (R64-1).

## 5b. The full suite (parallel, -n 8, the owner's video apps open)

The full suite gave 7335 passed, 10 failed and 68 skipped (35:37). The ten failures:
- **Six from this review's own state mid-run**, all fixed:
  - the atlas and the views did not yet hold B1661;
  - B1661's claim line was on no synthesis surface until its log line;
  - the carry chain needed R62-1 named again in R64-1.
- **Two from a stale lock.** B1421's completeness sweep had asserted 8 irreducible sources since S133 (GENESIS v1.47),
  when the identification ledger gained I-31 to I-34. The live method gives 9, so the price is 4 + 9 = 13 (I-26 now
  with I-34; I-29, I-32 and I-33 with the listener map).
  - The landing suites since S133 were selective and never reached it. This is P-143's risk, made real.
  - Fixed: the lock now asserts the live ledger, with a dated note.
- **Two that depend on the BLAS thread count** (B186's off-axis box dimension; B616's held-out census). Diagnosed at
  this review: neither is hash order (16 seeds) nor a race. Both turn on Apple's BLAS running multithreaded (the
  default) or single-threaded (`VECLIB_MAXIMUM_THREADS=1`, which the owner's CPU-sharing rule sets in every parallel
  run).
  - **B616:** its float-threshold census prints 378 pairs in the first case and 384 in the second, every time. It is
    already a recorded platform pin, and its verdict and sign law, the lock's content, are unaffected.
  - **B186:** the on-axis band's box dimension is ill-conditioned (m = 2: 0.847 against 0.792), while the off-axis value
    is stable (0.765). The ordering holds in both, but the lock's 0.04 margin does not (0.027 single-threaded).
  - Both locks fail under the rule's setting and are not repaired here (R64-10).

All eight fixed tests pass when rerun.

## 6. Advancement, errors, provenance, vocabulary

- **Advancement.** LAW_MAP +13 rows and THEOREM_REGISTRY +13 (B1637–B1659's laws). Nothing moved down a class. The
  firewalled readings (the arena, the push-back) entered no table.
- **Errors.**
  - One new class: E89, the failed guess as a door (B1655).
  - Instances: E82 ×3, E65, E58, E53, E66 (main's audit, B1655).
  - Filed here: an E80 instance (B1654's helpers) and an E65 instance (B1660's read-out narrowed before it was
    computed, caught the same day by main's post-seal checks and by this review's reader).
- **Provenance.** One hit: B1647's own sentence recording the retitle of "Independently verified". It is a quotation
  of the removed phrase, not a claim, so there is no pretense.
- **Vocabulary.** The window's unglossed pairs are read. Six load-bearing terms are glossed (TERMINOLOGY "Added at
  Review 64"): committed unread, a scoreboard, the canonical end condition and the end radius L, the twisted frame and
  the per-field reading, the joint law, the arena. The rest are protocol phrases ("cell holds", "sealed sha") or
  fragments.
- **The chain gap** (845 arcs on a surface and not in the chain; top B1098, B959, B1100) is unchanged in kind. Not
  adjudicated here (R64-5).

## 7. What this review cannot certify

- That the eleven unread arcs' prose is scoped as their cells are.
- That the seats' results the window relies on are right, beyond those verified on main (W67, W88, W90, §138).
- Anything about the goal: the field stage's sealed tests have now excluded one Higgs at ω on W59's lines. The price
  stands at 4 + 9 = 13. 0 of 19.

### Action items (Review 64)
- [>] R64-1: restore the Codeberg mirror; then push main and mirror the SM, audit and fork lanes (owner: the owner, then cc; carried from R63-1, itself carried from R62-1; P-067)
- [x] R64-2: make the premise audit a standing part of every review, as a governance delta in its own arc (owner: cc; carried from R63-2; P-029) — resolved at Review 65 by practice (PRACTICES, the premise audit standing)
- [x] R64-3: one scope-repair arc for B1658 (its "exactly" in t + 1/t), B1649 (Jacobi's superseded; the frame caveat into the findings) and B1651 (the claim line split into sealed cells and post-seal reading; szego_check.py hashed) (owner: cc; source: §4)
- [>] R64-4: a standing rule with a failing-path test — every banked arc hashes its stored output and any post-seal file it cites (owner: cc; source: §4)
- [>] R64-5: adjudicate the chain gap's top entries (owner: cc; source: §6)
- [>] R64-6: the Seen-first alias table and full-text sweep, with a failing-path test (owner: cc; carried from R63-4; P-123)
- [>] R64-7: the reliance reading of GENESIS, THE_WEAVE and LAW_MAP against unverified seat results, and the REPRODUCED disposition (owner: cc; carried from R63-5; P-124, P-125)
- [>] R64-8: the enforcement gaps and the seat register (owner: cc; carried from R63-6; P-126, P-127)
- [x] R64-9: filed at this review: B1654's seal record recast and its addendum; B1660's headline, sentence and post-seal files repaired; the E80 and E65 instances; six terms glossed; B1421's stale lock brought to the live ledger (4 + 9 = 13)
- [>] R64-10: the two BLAS-thread-dependent locks: B616 records 384 as the single-threaded value beside its other pins; B186's band box dimension is ill-conditioned, so its 0.04 margin is re-graded in its own arc (owner: cc; source: §5b)
- [x] R64-11: a full suite at every review and before any GENESIS amendment, since the selective landing suites missed B1421 for three landings (owner: cc; source: §5b; P-143)

**anchor-commit: `bf44d9032`**

# Review 65 (2026-10-17) — the paper reviewed four times over, the end fixed by the fibre, and the page not read

Twenty merges since Review 64, against a period of twenty: due. The window has 20 first-parent commits
(`bf44d9032..c370ff37c`) and 8 arcs with a verdict (B1661–B1668), written at the head. One read-only reviewing agent of
main's read the seeded sample in full and ran its locks. Main checked every finding taken below against the pages before
writing it.

**What the window did:**
- **The owner's rulings and the motion.**
  - GENESIS v1.48: the pull-back acts (B1662).
  - The five steps of P-183: B1663 is NEGATIVE; B1664 and B1665 are OPEN, both gates failed at D's zeros; B1666 PROVED
    the period phase, a scoreboard.
- **The canonical cusp** (B1667, PROVED). The fibre's own hyperbolic geometry fixes the end radius at order one, so the
  end supplies no hierarchy. The SM seat's W100 replicated it blind from the group side, agreeing to about 10⁻¹¹.
- **The web seat's low-thread negatives, verified on main** (B1668, NEGATIVE).
- **The paper** (`papers/P9_what_a_grammar_fixes/`):
  - draft 3 built from the record;
  - the sources moved into the repository at the owner's word (S140);
  - three seats' hostile reads verified and applied (draft 4);
  - an outside referee's report checked and applied (draft 5);
  - the release `p9-draft5`;
  - draft 6 at this review: the SM seat's §150 and the web seat's nine items verified and applied, Table 1 made a
    longtable (E90), Figure 1's arrow corrected.
- **The mathematical note** (`papers/P10_theta_triplet_note/`, P-190).
- 0 of 19.

**fresh-clone: PASS @ c370ff37c** (gates all PASS; belt ok) · **sample seed: bf44d9032**; to be read in full: B1661,
B1662, B1663, B1665, B1666 · **gate controls: 45 registered** failing-path tests; unregistered: none · **full suite:
7362 passed, 5 failed, 68 skipped (29:02, -n 8): B186, the BLAS-dependent lock (R65-9); four gate locks that failed because the tree was edited during the run (the atlas not regenerated, B1669's Seen-first line) and because a new lane appeared mid-run (the referee lane); all four pass after the repairs, re-run at the review**.

## 1. The loop

- **R64-1 (Codeberg): carried, a second time.** Codeberg's July 2026 terms bar mostly-AI repositories. Main
  recommended a replacement host; the choice is the owner's. Every seal of this window is flagged "not on every
  remote" for this reason alone (§4).
- **R64-2 (the premise audit as a standing part of every review): resolved by practice.** Reviews 64 and 65 both ran it
  on the sample. It is written into PRACTICES as a standing review step, and §4 below is this review's instance.
- **R64-3 (the scope repairs of B1658, B1649, B1651): done.** Dated notes on all three. B1651's post-seal Szegő check
  and its output are now hashed.
- **R64-4 (every banked arc hashes its stored output): carried.** Not started; the window spent itself on the paper.
- **R64-5 (the chain gap's top entries): carried.**
- **R64-6, R64-7, R64-8 (carried from Review 63): carried a second time.** By the carry-age rule each must be resolved,
  declined with its reason, or waived by the owner at Review 66.
- **R64-10 (the BLAS-thread locks): B616 done, B186 carried.** B616's lock now records the single-threaded pin, "2
  coarse-tier matches of 384 pairs", measured on main at this review. B186's band box dimension needs its own arc.
- **R64-11 (a full suite at every review): done**, the line above. It stands as a rule.

## 2. The branch inventory and the lanes

- **Branches.** 10 unmerged leaves, all registered. `weave-physics-archive-2026-10-11` lives on one remote only.
- **The lanes are out of step with Codeberg** (R64-1).
- **A new lane appeared during the full suite:** `referee/B1668_the_price_of_the_nineteen`, the outside referee's lane.
  It was forked at `d58d0512b`, and its two sealed arcs are numbered B1668 and B1669, colliding with main's. Registered and
  watched (harvest row 1261), pinned at its head. A relay asks it to keep a prefix of its own, and main verifies and
  re-banks its arcs under main's numbers (P-192).
- **Every live lane is read to its head** (harvest-debt: NEW unrowed 0, relays without a row 0, backlog 0):
  - the SM seat at `cbe74025`;
  - the web seat at `75e326e0`;
  - the audit lane at `c5c46789`;
  - its fork at `0c6570ba`;
  - the referee lane at `0c781663`.

## 3. The declared modulus

- **Read in full:** the five seeded arcs, by the reviewing agent, with their locks run one at a time (all pass: B1661 4,
  B1662 2, B1663 2, B1665 1, B1666 2), and two numbers per arc spot-checked against the stored outputs (all found).
- **Read in full by main at banking:** B1667 and B1668. B1667 was also replicated blind by a seat.
- **Read in full by outside readers:** the paper, by four internal hostile reads, three seats and one outside referee.
- **Certified mechanically:** the gates and the reproduction belt in a fresh clone at the head; every seal's hashes and
  order.
- **Not certified:** the firewalled speculation files, which promote nothing; the seats' results not verified on main.

## 4. The sample, and the premise audit on it

| arc | finding | kind | done |
|---|---|---|---|
| B1662 | "the sign is generated" holds given GM5b, an adopted reading; F3 is enumerated to entries ≤ 40, though it holds for every word; "only this reading never settles" compares two readings, and the returns saturate under A (transient) | scope | dated note; GENESIS GM5b's sentence → R65-3 |
| B1663 | the sha beside "Sealed 9c3f74238" is the preregistration's, the instrument's is ce1cf289; the estimator note said "runs high", but it runs 0.1% low at p = 0 and 2% high at p = ½; the digit reading is marginal frequencies only; "Gauss–Kuzmin for a typical point" names the comparison law | scope | dated note |
| B1665, B1666 | the same sha labelling; B1666's "exactly" is a check to 1.1 × 10⁻⁷ in the arc (the exact theorem is now in the paper and the note); "only the quarter" follows from the phase law; the cusp family's climb ends at the enumeration's edge | scope | dated notes |
| B1661 | "four items carried a second time" against the five its lock checks; the seal defects not said to be remote-only | note | recorded here |

**The premise audit on the sample.** Every "every", "only", "all", "cannot", "exactly", "forced" and "proves" in the
five claim lines was read against its premises.
- Six over-reach: B1662 three times, B1663 twice, B1666 once.
- None is stale beyond B1662's open question about p, which B1663 partly answers.
- No number in a claim line disagrees with its output.
- **The seals' defects are remote-only.** Every seal hashes as recorded and precedes its results; "not on every remote"
  is the Codeberg mirror (R64-1).

## 5. Protocol integrity

- **The paper's pipeline worked as a protocol, and it found main's own errors.**
  - Four internal hostile reads found a false sentence (the commutator's trace).
  - The seats' three reads found the unpriced inputs, a non-nilpotent display, and a cusp law stated beyond its axis.
  - The outside referee found the rest: Theorem 9's calibration, the conditional index in the abstract, the
    literature, and a broken reference.
  - The referee also checked every identity independently and found no mathematical error.
- **E90, a new class: the built page not read.** Twice the build passed and the rendered page was wrong. A LaTeX `\ref`
  in an edit script became a line break, and Table 1's oversized float silently dropped its last rows and the Price
  paragraph. Outside readers caught both, not main. The remedy is a standing check: after every scripted edit, scan
  the sources for control characters and orphaned command fragments; read the build log's warnings as failures; sweep
  the rendered text.
- **A check of main's own had a bug, caught before anything was written.** The period-phase script picked the
  repelling fixed point as the attracting one, so the ±i phases came out conjugated. The ±1 phases agreed, which
  located the error.
- **The B1660 "a fortiori".** Main wrote it at S139–S140 and the web seat in its evening note. The audit lane showed
  that a free-radius multistart bounds a best fit from above only. Both corrected (P-169, N5's scope, the web seat's
  standing).

## 6. Advancement, errors, provenance

- **Advancement:** LAW_MAP +2 rows and THEOREM_REGISTRY +2 rows (T-THE-PERIOD-PHASE, T-THE-CANONICAL-CUSP). The period
  phase is now proved for every closed geodesic, in the paper and the note.
- **Errors:** new class E90; instances E74 ×2 (B1664, B1665), E80 (B1654), E65 (B1660); B1654 and B1663 sharpened by
  dated notes.
- **Provenance:** 2789 added lines scanned, 0 hits; no vendor or model name in a tracked file. The paper's AI-use
  statement is in its §9, at the owner's word.
- **Vocabulary:** "typical motion", "cusp family" and "end radius ℰ" added to TERMINOLOGY.

### Action items (Review 65)
- [>] R65-1: restore a mirror (Codeberg's terms bar mostly-AI repositories; a replacement host is the owner's choice); then push main and mirror the lanes (owner: the owner, then cc; carried from R64-1, itself from R63-1 and R62-1)
- [x] R65-2: the premise audit is a standing review step, written into PRACTICES (resolves R64-2)
- [x] R65-3: scope GENESIS GM5b's "only this reading never settles" through adoption/amend.py, after a full suite (owner: cc; source: §4) — done 2026-10-21 (S153): GENESIS v1.50 (B1683), "of the two readings B1662 compared, only this one never settles"
- [>] R65-4: every banked arc hashes its stored output and any post-seal file it cites, with a failing-path test (owner: cc; carried from R64-4)
- [>] R65-5: adjudicate the chain gap's top entries (owner: cc; carried from R64-5)
- [x] R65-6: the Seen-first alias table and full-text sweep (owner: cc; carried from R64-6, itself from R63-4; due at Review 66) — resolved at Review 66 (§5; P-123)
- [x] R65-7: the reliance reading and the REPRODUCED disposition (owner: cc; carried from R64-7, itself from R63-5; due at Review 66) — resolved at Review 66 (§5; P-124, P-125; follow-ups P-228–P-230)
- [x] R65-8: the enforcement gaps and the seat register (owner: cc; carried from R64-8, itself from R63-6; due at Review 66) — resolved at Review 66 (§5; P-126, P-127; follow-up P-231; golden_gate's branches the owner's)
- [>] R65-9: B186's band box dimension re-graded in its own arc (owner: cc; carried from R64-10; B616 done at this review)
- [x] R65-10: filed at this review: the scope notes on B1649, B1651, B1658 (R64-3), B1662, B1663, B1665, B1666; B616's single-threaded pin; E90; TERMINOLOGY; B1667's blind replication noted; the paper's draft 6 (Table 1 a longtable, 25 verified edits, Figure 1)
- [x] R65-11: done at this review — the E90 remedy as a check in the paper's build (`build.sh` fails on a control character, an orphaned fragment, or an oversized-float warning), with a failing-path test (owner: cc; source: §5)
- [x] R65-12: verify the referee lane's two arcs on main and re-bank them under main's numbers, THE DEDEKIND PHASE first (owner: cc; P-192) — done 2026-10-20 (S145): B1671 (THE DEDEKIND PHASE, verified) and B1670 (THE PRICE OF THE NINETEEN, banked with scope notes); marked 2026-10-21

**anchor-commit: `c370ff37c`**

# Review 66 (2026-10-21) — two records characterised, the qubit's skeleton, and reliance made visible

Twenty-two merges since Review 65 (`c370ff37c..a498554e2`, all on the first-parent line) and 16 arcs with a verdict
(B1669–B1684), written at the head. A read-only census agent of main's ran the reliance reading (R65-7); main checked
what is taken from it against the cited lines before writing it.

**What the window did:**
- **The owner's separate work, verified and integrated** (S145, S146): B1670 and B1671 re-banked from the referee lane;
  B1672 and B1673, written in main's tree by another session, NEGATIVE as verified; the paper's draft 9 tagged and FROZEN.
- **The foundations quest** (the owner's "the next quest is foundations"):
  - B1676: the tick's democratic mean is a class property (#L ≡ #R mod 8).
  - B1677 (sealed) and B1679: a common point of the weave of n records exists only at n = 2, for every n in SL(2, ℂ).
  - B1680 (sealed): in every finite target tested the common point is a Heisenberg point; the target supplies the prime.
  - B1682: the SM seat's W110, the word side; the web seat's read taken — the common point characterises two records,
    it does not derive them.
  - GENESIS v1.49 (B1681) and v1.50 (B1683): GM1 graded "derived given one input", then walked back to POSTULATED in an
    equivalent form; GM5b's "only" scoped (R65-3).
- **B1678**: the audit lane's lifted register verified; P-207's sign audit.
- **B1684**: the SM seat's W59 verified on main; the state it assumes (τ = ω, the Higgs-alone lines) is an input that
  the seat's own W60 and W62 move; P-214's scope notes on the arcs built there.
- **The pattern** (the owner's question, S155): the foundation derives the discrete skeleton of one qubit and no
  magnitude; registered as readings, P-223–P-227.
- 0 of 19.

**fresh-clone: PASS @ a498554e2 (gates all PASS; belt ok)** · **sample seed: c370ff37c**; to be read in full: B1670, B1679, B1680, B1682, B1683 ·
**gate controls: 45 registered** failing-path tests; unregistered: none · **full suite: 7425 passed, 3 failed, 68 skipped (58:05, -n 8): B186, the BLAS-dependent lock (R65-9); the two whole-gate locks (tests/test_repo_gates.py, tests/test_b887_gate_audit.py), on views-fresh alone, which reads the views against the last review anchor and passes once this review's commit lands; both re-run after the commit**

## 1. The loop

- **R65-1 (the mirror): the owner's, carried a fourth time.** Codeberg's terms bar mostly-AI repositories and every
  seal of this window is "not on every remote" for that reason alone. By the carry-age rule the owner decides or waives
  it at this review (asked in the report).
- **R65-3 (GM5b's "only"): done**, GENESIS v1.50 (B1683).
- **R65-4 (every banked arc hashes its stored output) and R65-5 (the chain gap's top entries): carried a second time.**
  By the carry-age rule each is resolved, declined with its reason, or waived at Review 67.
- **R65-6, R65-7, R65-8 (carried from Review 63): resolved at this review** (§5). They were due here by the carry-age
  rule; none is carried again.
- **R65-9 (B186's box dimension): carried a second time.** It failed every suite of this window under single-threaded
  BLAS and passes at the default thread count. Resolved, declined or waived at Review 67.
- **R65-10, R65-11, R65-12: done** (R65-12 marked 2026-10-21).

## 2. The branch inventory and the lanes

- **Branches.** 12 unmerged leaves, all registered. On one remote only: `referee/B1668_the_price_of_the_nineteen`,
  `referee/landing`, `weave-physics-archive-2026-10-11`. The lanes are out of step with Codeberg (R65-1).
- **Every live lane is read to its head** (harvest-debt --strict: NEW unrowed 0, backlog 0, stale rows 0, relays
  without a row 0): the SM seat at `e1724317`, the web seat at `468aacd8`, the audit lane, its fork and the referee
  lanes at their pins.
- **The seat register now names every registered lane** (P-127): hypatia, lp, weavearchive, referee, refereeland.

## 3. The declared modulus

- **Read in full:** the five seeded arcs, by main, against their claim lines and stored outputs; their locks run.
- **Read in full by main at banking:** every arc of the window; the four verification arcs (B1679, B1682, B1684, B1678)
  re-derived on main's own code.
- **Read by outside readers:** the web seat read B1677's reading and corrected main's v1.49 grade (B1682); the SM seat's
  relay §168 found the κ join circular (P-221).
- **Certified mechanically:** the gates and the reproduction belt in a fresh clone; every seal's hashes and order.
- **Not certified:** the firewalled readings of S155 (P-223–P-227), which promote nothing; the seats' results not
  verified on main, now listed (§5, the census).

## 4. The sample, and the premise audit on it

| arc | finding | kind | done |
|---|---|---|---|
| B1679 | "two records follows from a non-trivial common character" is an implication that runs both ways: the input characterises GM1 (B1682) | scope | dated note |
| B1682 | "whose trace is PF1's κ": joined through κ the link to PF1 is circular, PF1 being written for two letters (the SM seat's §168) | scope | dated note; GENESIS's wording with v1.51 (P-221, P-228) |
| B1670 | "a structure without dynamics buys zero rows", stated for "any claim", is a reading of this census | scope | dated note; P-220 (the web seat: the price of 13 undercounts the paper's route) |
| B1680, B1683 | every "only", "exactly" and "every" scoped to the targets tested or the readings compared | none | — |

**The premise audit on the sample.** Every "every", "only", "all", "cannot", "exactly", "forced" and "proves" in the
five claim lines was read against its premises. Three over-reach, one each in B1679, B1682 and B1670; B1679's is the
over-read of the window (the v1.49 grade), already corrected by B1682 and v1.50. No number in a claim line disagrees with
its output.

**The seals.** Three in the window. B1677 and B1680 are sealed before their results; B1670 is sealed with its results,
as its claim line discloses (the referee lane's census, re-banked). The "unparsed lines" the tool reports are each hash
file's title line and, in B1677, a note, written without a `#`: every hash line parses and matches. The files are sealed
text and are not repaired. "Not on every remote" is the mirror (R65-1).

## 5. Protocol integrity — the review's headline: reliance made visible

- **The window's main error was main's grade, and a seat caught it.** GENESIS v1.49 wrote "DERIVED given one input", a
  status outside the legend's five, for an input equivalent to GM1. The web seat's read found it within a day; v1.50
  walked it back through the amendment route, and the history is kept.
- **The second was a reliance the gates could not see.** B1656 (sealed, PROVED) was built on the SM seat's W59 lines,
  held on main at headline level only; its `rests_on_seat` did not name W59, so the gate seat-positive-verified never
  read it. The web seat's map named the dependency; B1684 verified W59 and found the state an input.
- **The census (R65-7, P-124; `docs/progress/REVIEW_66_RELIANCE_CENSUS.md`).** 185 seat items cited on main's four
  surfaces and in the 66 PROVED arcs B1600–B1684; 146 relied upon; 64 verified; **73 relied upon without verification,
  42 of them untagged at every site**. The largest block is GENESIS §5's frames-by-object table.
- **Repairs at this review:**
  - every untagged site in THE_WEAVE, LAW_MAP and THEOREM_REGISTRY now carries "the seat's, unverified" with its
    harvest row; ten arcs carry dated notes naming what they rely on (B1606, B1609, B1621, B1631, B1633, B1637, B1643,
    B1650, B1652, and B1658–B1659 for W59's state, completing P-214);
  - **enforcement:** from arc 1685 on, a seat id named in a verdict's claim line or scope must be declared, in
    `rests_on_seat` (built on, verified) or in the new `cites_seat` (cited only); failing path tested;
  - **REPRODUCED** (P-125): the seat's code re-run on main, weaker than VERIFIED; defined in the ledger, applied to
    eleven rows, accepted by the gate as its definition always was;
  - GENESIS's sites go through v1.51 after this review's full suite (P-228); the verifications are queued by
    consequence (P-229): W23 and W24 (the gauge three's grade), W44's c-gauge frame ("13 unreduced in every frame"), the
    seat's floor, ceiling and Theorem C, GENESIS §5's table, B1652's FAILS cells.
- **Vocabulary drift (R65-6, P-123).** The topic sweep expands aliases (six groups from the known misses) and names
  them on its VERDICT line; a sealed file's Seen-first section cites a full-text sweep from arc 1685 on; seven arcs carry
  late Seen addenda.
- **Enforcement gaps (R65-8, P-126, P-127).** The strict harvest check skips the four retired seats by their archive
  tags (a missing tag fails); it leaves the SCHEDULED backlog to its ratchet; `gates.py review-due` now exits with the
  strict code, so "a review cannot close with unread seat results" is enforced. The relay ledger's duplicate row is
  removed and the fifteen rows to retired seats are declined with the reason (their asks read later, P-231).
- **Main's own slips this window, caught before the record:** a smoke-test error in B1684's Epstein route (a Kronecker
  sum beside it found it); tolerances below the truncation in B1684's first run (kept); a verdict file's free-text
  reach (the schema test); a seat's relay named as a seat item (B1682, before commit).

## 6. Advancement, errors, provenance

- **Advancement:** LAW_MAP +9 rows, THEOREM_REGISTRY +12 rows; GENESIS v1.49 and v1.50.
- **Errors:** no new class. The v1.49 grade is an instance of reading an equivalent input as a weaker one (recorded as
  a correction, B1682, B1683); the W59 reliance is P-124's class, now gated.
- **Provenance:** 6067 added lines scanned, 0 hits; no vendor or model name in a tracked file.
- **Vocabulary:** "the common character", "the kept class", "characterise, not derive", "re-bank", "rule before script
  before run", "REPRODUCED", "the seat's, unverified" and "cites_seat" added to TERMINOLOGY.

### Action items (Review 66)
- [x] R66-1: the mirror — a replacement host, then push main and mirror the lanes (owner: the owner; carried from R65-1, R64-1, R63-1, R62-1; the carry-age rule asks the owner to decide or waive it now) — **resolved 2026-10-21 by the owner's decision** ("do all you recommend"): no second forge; a local bare mirror on an external drive holding every ref (heads, tags and the lanes' remote-tracking refs; 61 at creation), pushed after every landing with `+refs/*:refs/*` so that it never deletes a ref; a Software Heritage save request for the public repository (accepted, request 2567175); the `codeberg` remote's push disabled
- [x] R66-2: every banked arc hashes its stored output and any post-seal file it cites, with a failing-path test (owner: cc; carried from R65-4, R64-4; due at Review 67) — **declined at Review 67** (its §1: every sealed lock re-derives its verdict cells live from the stored output and the pinned data)
- [x] R66-3: adjudicate the chain gap's top entries (owner: cc; carried from R65-5, R64-5; due at Review 67) — **declined at Review 67** (its §1: the chain is the frozen paper's spine; the entries registered as P-253 for the next draft)
- [x] R66-4: B186's band box dimension re-graded in its own arc (owner: cc; carried from R65-9, R64-10; due at Review 67) — **resolved at Review 67** (B1705: the band counted on the line; the ordering stands by 0.11–0.12)
- [x] R66-5: GENESIS v1.51 — every untagged reliance in GENESIS tagged, FK11's W45 and W46 read as verified, the κ wording (P-221) — through adoption/amend.py after this review's full suite (owner: cc; P-228) — **paid 2026-10-21 (B1685, GENESIS v1.51)**
- [>] R66-6: the verifications by consequence: W60 and W62 (P-222), then P-229's list in order (owner: cc) (carried as R67-2)
- [>] R66-7: ledger currency (P-230) and the declined relays' asks (P-231) (owner: cc) (carried as R67-4)
- [x] R66-8: filed at this review: R65-6, R65-7 and R65-8 resolved (§5); the census banked; the premise-audit notes on B1679, B1670 and B1682; P-214 completed (B1658, B1659); eight terms in TERMINOLOGY

**anchor-commit: `a498554e2`**

# Review 67 (2026-10-22) — the magnitudes' boundary, mapped from main's side

Forty merges since Review 66 (`a498554e2..b8df0d1ae`, all on the first-parent line) and 20 arcs with a verdict
(B1685–B1704), written at the head. The review fired at forty (the gate blocked the push of S177), so it runs before
anything else lands.

**What the window did:**
- **The weave's mass computation, tested sealed and unsealed** (S156–S176). Main's frame is B1656's four-channel
  coupling at B1667's canonical end, with a covariant Higgs (H-cov).
  - B1691 found the cusp exponents (m₂/m₃ ~ ∣q∣^½ for the weight-3/2 section ∂R). B1692 bounded the sectors' spread for
    the point coupling.
  - Seven sealed value contacts followed, every one written before its data were read: B1693, B1694, B1695, B1696,
    B1698, B1699 and B1702. None reaches the bar sealed for specificity. The nearest is B1698 (the tick's order-5 lines:
    1.7% of random hierarchies fit as well, against 1%).
  - The structure behind the misses:
    - the order-5 lines give minimal SU(5)'s Y_e = Y_dᵀ (B1698);
    - the line census (B1703): no line a principle selects splits all three charged sectors;
    - the line-tied Higgs is exactly 0 : 1 : 1 (B1701);
    - the frame's own coupling strength has no maximum (B1699);
    - the record's cusp shapes do not supply the τ the up quarks need (B1696, B1702);
    - no content on record holds τ, and the natural holding contents hold it at i or ω (B1704).
- **The scan for misses** (B1697, the owner's order) and the Higgs's end data ruled by the math (B1700): it is FK10's
  tagged unit, not a second postulate, but the unit does not select ∂R.
- **The seats' work verified on main:** GENESIS v1.51 (B1685); W23, W24 and W44's frame (B1689); W60 and W62 (B1686);
  W63 (B1701, with a correction on the line). The SM seat's W111–W119 and the web seat's lepton test are harvested
  (S177).
- **Corrections, targeted:** B1691's m₁ statements (S164), and B1692 and B1693's large-L scope (S167; RETRACTIONS rows
  41 and 42). Both are main's own, found the same day.
- 0 of 19.

**fresh-clone: FAIL @ b8df0d1ae only on review-fires** (the gate this review satisfies; every other gate PASS; belt
ok) · **sample seed: a498554e2**; read in full: B1685, B1689, B1692, B1702, B1703 · **gate controls: 45 registered**
failing-path tests; unregistered: none · **full suite: 7528 passed, 5 failed, 68 skipped (42:59, -n 8, single-threaded BLAS) at b8df0d1ae: B186's band lock (R66-4, repaired by B1705 at this review), B805's attachment lock (P-239), and three whole-gate locks (test_repo_gates, test_b887, test_b1461) failing on review-fires alone, which this review satisfies**

## 1. The loop

- **R66-1 (the mirror): resolved** in Review 66's own block (the LaCie mirror, `git push backup`). The review tools
  still name Codeberg as a mirror, so every seal of the window reports "not on every remote" for that reason alone
  (R67-1).
- **R66-2 (every banked arc hashes its stored output): declined, with its reason** (due here by the carry-age rule;
  carried from R65-4 and R64-4).
  - Every sealed arc of this window commits its outputs unread in a named commit, cited in its claim line.
  - Each sealed arc's lock re-derives its verdict cells live from the stored output and the pinned data (B1694–B1702).
    An output edited after the read therefore fails the lock whenever the edit changes a verdict, and git's own content
    hashes pin it otherwise.
  - A second hash file would duplicate git's hashing. The protection Review 64 asked for, the verdict tied to the
    stored output, is the live re-derivation, and this window's practice is to write every sealed lock that way.
- **R66-3 (the chain gap's top entries): declined, with its reason** (due here; carried from R65-5 and R64-5).
  - The chain is the paper's spine, and the paper is frozen after draft 9 (the owner, 2026-10-20). Promotions into it
    wait for the next draft.
  - The top entries (B1098, B959, B1100, B952, B1086, B1000, B1484, B1070) are registered for that draft (P-253).
- **R66-4 (B186's box dimension): resolved by B1705** (§5). The band's spectrum is real, and the lock box-counted
  noise-scaled imaginary parts. Counted on the line, the ordering holds by 0.11–0.12 at either BLAS setting.
- **R66-5: done** in Review 66's block (GENESIS v1.51, B1685).
- **R66-6 (the verifications by consequence): carried.** W60 and W62 are done (B1686), and W23, W24 and W44 (B1689).
  The rest of P-229's list remains.
- **R66-7 (ledger currency and the declined relays' asks): carried.**
- **R66-8: done.**

## 2. The branch inventory and the lanes

- **Branches.** 12 unmerged leaves, all registered. On one remote only: `B1668_the_price_of_the_nineteen`, `landing`,
  `weave-physics-archive-2026-10-11`.
- **Every live lane is read to its head** (harvest-debt --strict: NEW unrowed 0, backlog 0, stale 0). The SM seat is at
  `4755294c` and the web seat at `817ddbf3` (S177). The audit lane, its fork and the referee lanes are at their pins.
- **The web seat's lepton test is in progress.** Its family-wide null is still running. A candidate emerges only if the
  finished null favours the data; main then verifies before any banking (R67-5).

## 3. The declared modulus

- **Read in full:** the five seeded arcs, against their claim lines and stored outputs, with their locks run. Two are
  main's arcs of this session (B1702, B1703), read here as a reviewer reads them.
- **Read in full by main at banking:** every arc of the window. The seven sealed arcs were read once, after their
  outputs were committed unread.
- **Certified mechanically:** the gates and the reproduction belt in a fresh clone; every seal's hashes and order; the
  full suite on the head.
- **Not certified:** the seats' results registered and not verified on main (W111–W118; the lepton test); the readings
  in B1703 and B1704 marked as readings; P-237's GENESIS sentences, which land after this review (R67-3).

## 4. The sample, and the premise audit on it

| arc | finding | kind | done |
|---|---|---|---|
| B1692 | "the line's real part never matters" was computed at Im τ = 14, deep in the cusp, where the real part's effect is exponentially small. At Im τ ≈ 2–3 the line's full twist matters (B1703: lines with α = 0 split d from e at every L) | scope | dated note |
| B1703 | "the δ-rule belongs to a coupling that sees only R₁ = θ₁(δw)" was an explanation, not a computation. One alternative was tested at this review and excluded (`verification/after_review67/deep_cusp.py`): the δ-rule is not B1656's deep-cusp limit either — lines with α ≠ 0 keep d and e apart by factors 2 and 4 at every Im τ to 10; only real-part-only lines converge, exponentially | reading marked | dated note; the question stays with the seat |
| B1685 | "every site" reads as every site the Review 66 census found | none | — |
| B1689, B1702 | every "at most", "never" and "no choice" is scoped to the frames, lines and τ tested | none | — |

**The premise audit on the sample.** Every "every", "only", "all", "cannot", "exactly", "never" and "no" in the five
claim lines was read against its premises and outputs. Two over-reach, B1692's (scope) and B1703's (an unverified
explanation). No number in a claim line disagrees with its output.

## 5. Protocol integrity

- **Seven seals in the window** (B1693, B1694, B1695, B1696, B1698, B1699, B1702). Every one is sealed before its
  results, its hashes unchanged, its outputs committed unread and then read once. "Not on every remote" is the stale
  mirror list (R67-1).
- **One sealed instrument failed at import** (B1699). It omitted the `sys.path` line another arc's module needs. The
  same sealed files were re-run with `PYTHONPATH` set, and the first run's logs are kept and disclosed. From B1702 on,
  main import-tests a sealed instrument before the seal, without computing (an E80-shaped instance: the instrument
  leaned on a path its drafts' environment supplied).
- **The window's main errors are main's own, and main found them the same day:**
  - B1691's m₁ statements and B1692's bound of four were the large-L limit applied where the record's end is of order
    one (E82). Corrected targeted (S164, S167), with RETRACTIONS rows 41 and 42.
  - "Nothing on record selects τ" was said without the sweep (E54). The owner asked; the sweep found B357's cusp shape
    and the scan's eight misses (B1696, B1697).
  - Two numerical zeros were compared relatively in B1698's criterion check (E85). The comparison was rewritten after
    the output was seen, and disclosed.
  - Four wording slips were caught before landing by locks and gates: a rounded floor, a sphere's resolution, a range
    reported from its maximum, and a spurious dependency that the representation sweep caught.
  - **A lock writes into the repository root.** The full suite left `step7_table.json` there: B1428's lock runs
    `step7_fixed_gluing.py` (B1428, B1431), which writes to the working directory. Deleted; the instrument should write
    beside itself (R67-8).
- **B186 re-graded (R66-4, B1705).**
  - At λ = 0 the operator is Hermitian. The lock's two-dimensional box count rescaled the general solver's 10⁻¹⁵
    imaginary parts to unit range, so the band's dimension partly counted noise, and the noise moved with the BLAS
    thread count.
  - Counted on the line, the band gives 0.939 (golden) and 0.883 (silver) at both settings, against the off-axis
    0.827 and 0.765. B186's ordering stands by 0.11–0.12, and the printed band values (1.10, 0.85) are corrected by a
    dated note.

## 6. Advancement, errors, provenance

- **Advancement:** LAW_MAP +11 rows (with S176's three), THEOREM_REGISTRY +4. Nothing moved down a class.
- **Errors:** no new class. Instances: E82 (the large-L scope, twice), E54 (the unswept absence), E85 (zeros compared
  relatively) and an E80-shaped import path.
- **Provenance:** 4450 added lines scanned, 0 hits; no vendor or model name in a tracked file.
- **Vocabulary:** eight terms added to TERMINOLOGY ("Added at Review 67"): H-cov and the covariant Higgs, the
  end-data Higgs and the unit-free Higgs, the calibration, a line's order, protection, the line-tied Higgs, the cusp
  coefficient, holds τ.

### Action items (Review 67)
- [x] R67-1: the review tools' mirror list — the LaCie backup in place of Codeberg (R66-1), so a seal's "on every remote" reads the mirror the owner chose (owner: cc; a separate arc) — **done 2026-10-22 (S181): B1709**
- [>] R67-2: the verifications by consequence, P-229's list in order (owner: cc; carried from R66-6) — P-229 itself DONE 2026-10-21 (B1689, B1690); its remainder is P-238 — **carried to R68-5 (Review 68), due at Review 69**
- [x] R67-3: GENESIS v1.52 through adoption/amend.py after this review's full suite — P-237's items and FK10's sentence (B1700) (owner: cc; P-237) — **done 2026-10-22 (S178): B1706**
- [x] R67-4: ledger currency (P-230) and the declined relays' asks (P-231) (owner: cc; carried from R66-7) — **found done 2026-10-21 (P-230, P-231 DONE in the register), ticked 2026-10-22**
- [x] R67-5: the web seat's lepton test — read its null when finished; verify any candidate on main before banking (owner: cc) — **done 2026-10-22 (S180): the null p_global = 0.125, no candidate (harvest row 1296)**
- [x] R67-6: P-211 — verify the SM seat's W111 proof on main (owner: cc) — **done 2026-10-22 (S179): B1707**
- [x] R67-8: B1428's and B1431's `step7_fixed_gluing.py` write `step7_table.json` to the working directory; write beside the script, in a dated repair (owner: cc) — **done 2026-10-22 (S179): B1428's lock runs the driver in a temporary directory (B1431's copy is run by no lock)**
- [x] R67-7: filed at this review: R66-2 and R66-3 declined with reasons; R66-4 resolved (B1705); the premise-audit notes on B1692 and B1703; P-253; eight terms in TERMINOLOGY

**anchor-commit: `b8df0d1ae`**

# Review 68 (2026-10-23) — the two ingredients, and the readings that carry them

35 merges since Review 67 (`b8df0d1ae..f1b7eb522`, all on the first-parent line) and 24 arcs with a verdict
(B1705–B1728, three of them landing with this review), written at the head. The review was due at thirty-three (the
block is at forty).

**What the window did:**
- **The completion map** (B1721, with GENESIS v1.54's corrections) named what stands between the frame and the data,
  and its first three items were sealed and failed:
  - C1, the thread fixes the point (B1720): the frame's closest approach, all six ratios within 1.80 with no continuous
    number free, but not specific;
  - C2, which thread (B1722): the record's own measures over threads fit no better than random hierarchies;
  - C3, the golden valley (B1723): the discriminant-5 locus sits too low for the frame's hierarchy (best 147).
- **The line census completed and the mixing sealed** (B1711, B1712, B1713, all NEGATIVE as sealed): no line of order
  ≤ 12 gives the masses specifically; the frame's first CKM within 14%, but generic.
- **The frame's structure derived:**
  - B1716 (the exact zeros: det M = ¼ Σ c_s R_s², B1701's 0 : 1 : 1 as a signed cross product, and the order-4 law that
    predicted B1713's massless lines before they were read);
  - B1724 (the readings' covariance: S and S̃ are SL(2, ℤ)-covariant, S* only under Γ⁰(2), index 3);
  - B1727 (with a flavour-blind Higgs every sector has m₂/m₃ ≥ 1/3, sharp, by Weyl's inequalities; the web seat's relay
    gives a second proof by another route).
  - B1728 (B1703's coincidence law derived: a charge shift by the line's order is a phase, the swap a transpose, the sign
    the torus's involution).
- **The two ingredients.** The web seat's sealed census (the Georgi–Jarlskog factor 3 on the leptons and one reading
  rule) was verified on main (B1725): the six ratios are specific under the seat's menu (0.29% of random hierarchies as
  good) and with the factor free (0.58%), at the bar under every covariant reading assignment (0.97%); the nine are not.
  **Main's sealed replication on 23 940 fresh points (B1726, PROVED as sealed for its question): the six within 1.20,
  specific under the seat's menu (0.12%), under every covariant reading assignment (0.41%) and, at the bar, with the
  factor free (0.92%); the nine specific under the seat's menu (0.58%), not under the covariant one (1.66%); J and
  P-094's D miss, as expected.** The good rows lie only on order-5 and order-10 lines (B1728's five-ality). A READING;
  the factor and the reading rule are now first (P-294, P-295); the seats' third opinion is asked (P-304).
- **A premise audit of the sealed mass tests** (B1718): the within-sector ratios run by at most 12% in log to 10¹⁶ GeV.
- **Foundations and the seats' work verified on main:** W111 (B1707), W120 and W121 (B1708), W121's index law (B1710),
  the rule's lifts (B1714), no relational record on the private modules (B1717), W122's closed universes (B1719);
  GENESIS v1.52, v1.53 and v1.54 (B1706, B1715, B1721); B186 re-graded (B1705); the review tools' mirror (B1709).
- **Corrections, targeted:** the math referee's audit (S188; RETRACTIONS row 44: B1716's converse scoped, B1718's
  coverage scale, B1716's clipping condition); the mixing bests on record, which were S* rows (B1724; dated addenda in
  B1712, B1713, B1720, B1723); S190's "0.50% with all readings", which used S* (S191).
- 0 of 19.

**fresh-clone: PASS @ f1b7eb522 (gates all PASS; belt ok)** · **sample seed: b8df0d1ae**; read in full: B1707, B1714, B1716, B1718, B1724 ·
**gate controls: 45 registered** failing-path tests; unregistered: none · **full suite: 7 596 passed, 2 failed, 68 skipped (24:43, -n 8) on 4f9a1c3de; both failures are B805's attachment locks (P-239). Every collected test ran (7 651 collected, plus 15 modules that skip at import); S191's 7 608 included 27 items collected only from that day's working tree**

## 1. The loop

- **R67-1, R67-3 to R67-8: done** in Review 67's block (B1709, B1706, P-230/P-231, the lepton null, B1707, B1428's lock).
- **R67-2 (the verifications by consequence): carried a second time** (from R66-6; due at Review 69 by the carry-age
  rule). P-229 itself is done (B1689, B1690); its remainder is P-238 (QUEUED, Q8): the SM seat's cube count and cut
  test, the cones and the apex rule, arc 1515's indices, the mirror on M₇–M₁₂, the covers' censuses, R40 and F01,
  Lemmas R and T, W64's K5, W81's placement. Not reached in this window, which went to the completion map.

## 1b. The lead-debt escalations

At midnight on 2026-10-23 ten leads registered on 2026-10-01 (L228–L237) passed 21 days together, and the lead-debt
ratchet failed the push of S191's register commit (53 stale against a baseline of 43). None had been discharged. Each
was escalated by name in OPEN_LEADS (what closed, what is owed, its owner) to this review. Adjudicated here:
- **L228 (C25's quantifier): resolved, CLOSED.** B892's theorem is about the wall point y* of the second charge (the
  perfect-square gate; λ₊(y*) = 0 by construction), and P3's text defines a measurement as passing to the centraliser at
  a wall. So the landing algebra (dimension 14) holds on the walls, and a generic point of the torus has 12 (B1433; the
  outside audit's two hyperplanes). C25 and the law map's row carry a dated quantifier note. The remainder is B893's
  "det₁₄ > 0 at all three roots" (the wall complex at every Galois branch). Its signs were taken at 30 digits from exact
  rational coefficients (values near 10⁹), but the script reads the polynomial from a session-scratchpad pickle and does
  not run from a clean checkout (E80-shaped). Regenerating it from the repository's exact tower and certifying the signs
  is P-301.
- **L230 (c), (d), (f), L231 and L232: carried, with owners and this review's items** (R68-4). They are bounded: a group
  count, two archive readings, a list of rows to pay, and five document reads still declared in `doc_currency.py`.
- **L229, L233, L234, L235, L236, L237: carried by name.** They are research questions of the slope frame of 2026-10-01
  (the own-level law, the arithmetic of s, several cusps, the Higgs values on the periodic curves, the branches). The mass
  work moved to the weave and B1656's frame after 2026-10-07, and none of these is on the completion map. Whether to
  retire them as questions of the slope frame, or keep them, is a priority call, put to the owner (R68-3); none is closed
  here.

## 2. The branch inventory and the lanes

- **Branches.** 12 unmerged leaves, all registered. On one remote only: `B1668_the_price_of_the_nineteen`,
  `fork-2026-09-20`, `kind-hypatia-uk0vv9`, `landing`, `outside-bench`, `paper-review-verification-kaz3f5`,
  `physical-bridge-2026-09-05`, and others the tool lists (the mirror holds main only).
- **Every live lane is read to its head** (harvest-debt --strict: NEW unrowed 0, backlog 0, stale 0, relays without a
  row 0, after this review's RELAY_LEDGER rows for the web seat's Higgs-arc relay and its W133 check). The SM seat is at
  `f22cad1b` (W134, W135; row 1314) and the web seat at `cb33cc47` (route (b), the W133 check, the zero-free census's
  scripts; rows 1315–1317), both read at this landing. The audit lane, its fork and the referee lanes are at their pins.
- **The harvest-debt tool still reads Codeberg as a seat mirror** (lag 514, 343 and 49 commits on three lanes). Codeberg
  is disabled (R66-1); the review tools were corrected (B1709) and this tool was not (R68-2).
- **The owner protected main** on 2026-10-22: a ruleset blocks deletion and non-fast-forward updates of the default
  branch. Normal pushes pass (S191 was the first).

## 3. The declared modulus

- **Read in full:** the five seeded arcs, against their claim lines and stored outputs, with their locks run. B1724 is
  main's arc of this session, read here as a reviewer reads it.
- **Read in full by main at banking:** every arc of the window. The six sealed arcs were read once, after their outputs
  were committed unread.
- **Certified mechanically:** the gates and the reproduction belt in a fresh clone; every seal's hashes and order; the
  full suite on the head.
- **Not certified:**
  - the seats' results registered and not verified on main: W131–W133 (P-300; checked by the web seat, which extends
    W133), W134–W135 (P-302), the B − L line exploration and route (b) (P-294; exploratory negatives), W130 (P-298;
    checked by the web seat, not yet by main);
  - B1726's positive by a second instrument (P-304: the seats' third opinion, asked in its FINDINGS §4);
  - the readings in B1725's FINDINGS marked as readings.

## 4. The sample, and the premise audit on it

| arc | finding | kind | done |
|---|---|---|---|
| B1716 | "at generic τ no other line-sector of order 1–12 vanishes" rests on two τ off the CP lines and B1713's census grid; on Re τ = 0 a second family exists (RETRACTIONS row 44, P-292) | scope | the claim line already scoped; no further note |
| B1718 | "every sealed cell compares within-sector ratios" was true when written (B1693–B1713). B1725's lepton factor stays within a sector, but B1726's R7 uses P-094's cross-sector double ratio (m_μm_d)/(m_s m_e), which B1718 does not cover; P-094 states it is scale-independent at one loop | scope (later arcs) | dated note |
| B1724 | the covariance under S is tested numerically (1.5 × 10⁻⁹ for S, 4 × 10⁻¹⁰ for S̃, with the end passed as L + log∣τ∣), not derived in closed form as ρ(T) is; "the mechanism exact" in the claim line is T's action | reading marked | dated note |
| B1707, B1714 | every "only", "every" and "exactly" is carried by the proof or the exact computation; B1707's numerical search is labelled evidence | none | — |

**The premise audit on the sample.** Every "every", "only", "all", "cannot", "exactly", "never" and "no" in the five
claim lines was read against its premises and outputs. None over-reaches beyond what its arc states. Two need a dated
note for what came after them (B1718) or for what was computed rather than derived (B1724). No number in a claim line
disagrees with its output.

## 5. Protocol integrity

- **Seven seals in the window** (B1711, B1712, B1713, B1720, B1722, B1723, B1726). Every one was sealed before its
  results, its hashes unchanged, its outputs committed unread and then read once. B1726 is the first whose specificity
  cells held.
  - The review tools report B1726 as "2/8 hashes, missing": its ARTIFACT_HASHES also pins the six files the instruments
    read in place, by paths relative to the repository's root, and the tool resolves every path against the arc's
    directory. All six match from the root (`shasum -c`). The tool should resolve root-relative paths (R68-1).
- **The window's main errors, and who found them:**
  - **A covariance control that covered one reading** (a new class, E91). B1720's and B1723's control C1 tested the T-
    and S-covariance of the reading S. The mixing bests on record (B1712, B1713, B1720, B1723) used S*, which is not
    covariant (B1724: exactly Γ⁰(2)-covariant). No sealed verdict turned on it; the quoted mixing numbers belonged to
    one sheet. Main found it while reading the web seat's census (P-297), and S190's "0.50% with all readings" was its
    consequence (corrected in S191). From B1726 on, a sealed control tests every reading the instrument uses.
  - **B1724's group named too early.** The first draft called S*'s covariance group Γ(2) or the theta group from the
    elements that passed. Testing TS and R before landing gave Γ⁰(2), index 3.
  - **A test point outside the frame's domain.** B1724's ST²S check from a high τ reached Im τ ≈ 0.09, where every
    reading fails numerically; moderate base points were used, disclosed.
  - **The math referee's audit** (S188; RETRACTIONS row 44) found three scope errors in main's B1716 and B1718: the
    converse of the zero law checked off the CP lines only; the running's coverage scale read off a five-point grid
    (10⁸ GeV; bisection gives 5.4 × 10¹⁰); the det law's unclipped-channel condition.
  - **A law registered as new that the record held** (E54-shaped). S190's P-296 restated, as read off B1723's stored
    rows, the coincidence law B1703 had computed (with the swap and the negation) and the law map already read as SU(5)'s
    five-ality, and it omitted u = e at N ∣ 2 or 7. The row deferred its topic sweep to banking; the sweep, run before
    B1728 derived the law, caught it. P-296 and the completion map carry dated corrections.
  - **B1726's disclosed run size** ("about two hours on 8 workers") was an estimate from the previous census; the run
    took 3 h 14 min on a machine shared with the owner's video work (workers at the lowest priority from the first
    hour). Disclosed in its FINDINGS.
  - **B1726's compare.py first launch did not start:** the shell's change of directory did not hold in the background
    shell, so python3 could not open the script (exit 2; nothing computed or read). Relaunched unchanged with absolute
    paths; disclosed in the outputs commit.
  - **The pre-push gates read the working tree, not the pushed commit.** Pushing B1726's outputs commit (a clean commit)
    failed atlas-fresh, views-generated and point-debt because the landing's uncommitted arcs and register rows sat in
    the tree. The commit was gated and pushed from a clean worktree at its own head, where every gate passed. A gate
    that reads the tree can block a correct push or pass a wrong one (R68-8).
- **The lead-debt ratchet** fired on a calendar edge, not on a commit (§1b). It worked as designed: a deferral aged and
  was written down.

## 6. Advancement, errors, provenance

- **Advancement:** LAW_MAP +14 rows, THEOREM_REGISTRY +1. Nothing moved down a class; the mixing rows were qualified
  (one sheet's numbers), not demoted.
- **Errors:** one new class, E91, the ONE-BRANCH CONTROL. Instances: the referee's three scope errors (E82-shaped: a
  check read beyond its grid), B1724's early group name and its out-of-domain test point (caught before landing), and
  P-296's restated law (E54).
- **Provenance:** 5 541 added lines scanned to the anchor, 0 hits (the landing's own lines by the pre-push gate); no vendor or model name in a tracked file.
- **Vocabulary:** four terms added to TERMINOLOGY ("Added at Review 68"): the completion map; the readings S, S̃ and
  S*; the two ingredients and the lepton factor; the menu (a calibration counted over the choices).

### Action items (Review 68)
- [x] R68-1: the review tools resolve repository-relative paths in a seal's ARTIFACT_HASHES (the dependencies section), with a failing-path test (owner: cc; a separate arc) — **resolved 2026-10-24 at Review 69:** `resolve_hashed` in the review tools (arc-relative, then repository-relative), with a failing-path test; the window's four seals now verify in full
- [x] R68-2: harvest_debt.py stops reading Codeberg as a seat mirror (disabled since R66-1), as B1709 did for the review tools (owner: cc) — **resolved 2026-10-24 at Review 69:** no seat lists Codeberg; `disabled_remotes_named` with a planted test
- [x] R68-3: L229 and L233–L237, the slope frame's research leads: keep or retire (owner: the owner; cc to state each lead's cost) — **resolved 2026-10-23 by the owner: keep all six and re-evaluate each in the light of the progress (P-309); the readers' verdicts and the probe queue in audit/drafts/leads_reeval/; the same for every parked lead (P-313)**
- [>] R68-4: L230 (c), (d), (f); L231's rows; L232's five reads (owner: cc; due at Review 70) — carried as R69-4
- [>] R68-5: P-238, the verifications by consequence (owner: cc; carried from R67-2, R66-6; due at Review 69) — carried as R69-5 (overdue)
- [>] R68-6: verify W131–W133 (P-300), W134–W135 (P-302) and W130 (P-298) on main; P-301 (B893's exactness); harvest the seats' third opinion on B1726 (P-304) (owner: cc) — partly resolved (W133 in B1730; P-302 and P-304 DONE); the rest carried as R69-6
- [x] R68-8: the pre-push hook runs the gates on the commit being pushed (a clean worktree at that commit), not on the working tree, with a failing-path test (owner: cc) — **done 2026-10-23: `scripts/gates/prepush.py` gates each pushed commit in a detached worktree at that commit; the local hook calls it and REPRODUCIBILITY.md documents it; `tests/test_prepush_clean_tree.py` (a failing gate fails the push; the worktree sits at the pushed commit, unmodified, and is removed; deletions skipped)**
- [x] R68-7: filed at this review: L228 resolved (C25's quantifier, dated notes on C25 and the law map's row; P-301); dated notes on B1718 and B1724; E91; four terms in TERMINOLOGY; the RELAY_LEDGER rows for the web seat's Higgs-arc relay and its W133 check

**anchor-commit: `f1b7eb522`**

# Review 69 (2026-10-24) — the Higgs's three regimes, and the target the mixing sets

26 merges since Review 68 (`f1b7eb522..108bf2792`, all on the first-parent line) and 20 arcs with a verdict
(B1726–B1745), written at the head. The review was due at twenty (the counter stood at twenty-five).

**What the window did:**
- **The six reached at value level, as readings with two ingredients by hand** (the lepton factor c = 3 and the reading
  rule): replicated specifically on fresh points (B1726); below the precision bar with τ fitted (B1735); with τ at a
  thread's apex and no continuous number fitted, χ²_six 14.93 (B1741, sealed; not PASSED under THE_BAR, the referee's
  true p 1–7%). τ meets the "which thread" wall (P-350).
- **The Higgs, in three regimes:** nearly null with the conjugate in one sector — hierarchy, misaligned light states
  (B1739); non-null — aligned, no hierarchy (B1740, sealed NEGATIVE); two nearly null directions read the same way —
  hierarchy, aligned, mixing too small (the web seat's sealed TWO_HIGGS, verified on main, B1742).
- **The nine's target** (B1743, post hoc): one Higgs read the same way in every sector reaches χ²_nine 17.3 at a nearly
  null direction with a fixed invariant ∣h·h∣/∣h∣² ≈ 0.017 and an e₁ admixture ≈ 0.3; no pencil of record forms, no
  rescaled form and not the Higgs's own twist (B1744) reaches it. det Y = (h₀² + h·h)(w² + u·u)(h₀w + u·h): the
  invariant sets the first generation (P-357).
- **The frame's structure, on two codes:** B1736 (the closed form; the family group is the frame's own), B1745 (the web
  seat's seven frame locks verified on main), B1728 (the line's order as a quotient of hypercharge).
- **Still 0 of 19.**

## 1. The loop (Review 68's block)

- **R68-1 RESOLVED (this review):** `scripts/review/review_tools.py` resolves an ARTIFACT_HASHES path relative to the arc
  and, failing that, to the repository (`resolve_hashed`), with a failing-path test (`tests/test_review_tools.py`,
  planted arc and dependency, a wrong hash caught). It was a real reporting bug: run before the fix, this review's
  mechanical draft showed all four of the window's seals "missing" their dependencies; after it, 9/9, 11/11, 10/10 and
  11/11 hashes verify.
- **R68-2 RESOLVED (this review):** `scripts/checks/harvest_debt.py` no longer lists Codeberg as a seat mirror (ten seat
  entries), with `disabled_remotes_named` and a planted test (`tests/test_harvest_debt_gate.py`).
- **R68-4 CARRIED** (L230 (c), (d), (f); L231's rows; L232's reads; due at Review 70) → R69-4.
- **R68-5 CARRIED, OVERDUE** (P-238, the verifications by consequence; due at this review, not done) → R69-5, escalated
  by name to the next landing that has no sealed test in flight.
- **R68-6 PARTLY RESOLVED:** W133 verified (B1730); W134–W135 (P-302 DONE, B1736); the third opinion on B1726 (P-304
  DONE, the SM seat's W138). Still owed: W131, W132 (P-300), W130 (P-298), P-301 (B893's exactness) → R69-6.

## 1b. The aged debts

At the date's turn nine relays (the codex lane's 2026-10-02 packets, two of main's, one held correction) and leads
L238–L240, L242, L243 passed 21 days; S205 escalated each by name to this review (P-359), and L241, standing at the
owner's word, was marked so. This review takes them as R69-7: each is read and closed or given a dated next action at
the next review; none is closed here unread.

## 2. The branch inventory and the lanes

Twelve unmerged leaves, all registered (B763's registry or the harvest ledger's pins); the seat branches live on
`origin` only, as since R66-1 (the owner's mirror `backup` holds main). The web seat (+354, tip 2026-10-24) and the SM
seat (+988, tip 2026-10-23) are live and harvested to their pins (`c2067c1b`, `efee1835`); the web seat's sealed
THE READING TEST is running (P-360). Harvest debt: 0 new unrowed, 0 backlog, 0 stale rows, 0 relays without a row.

## 3. The declared modulus

**fresh-clone: PASS @ 108bf2792 (gates all PASS; belt ok)** · **sample seed: f1b7eb522**; read in full: B1728, B1734, B1739, B1741, B1743 ·
**gate controls: 45 registered** failing-path tests; unregistered: none · **full suite: 7 697 passed, 2 failed, 68 skipped (24:03, -n 8) on 108bf2792; both failures are B805's attachment locks (P-239).**

- **Read in full:** the seeded sample (seed = the anchor): B1728, B1734, B1739, B1741, B1743; and main's own arcs of the
  window's last night, B1740, B1742, B1744, B1745.
- **Skimmed against their verdicts:** the other eleven arcs.
- **Re-run:** the full suite at every landing of the window (last: 7 697 passed, 2 failed — B805's attachment locks,
  P-239 — 68 skipped); the fresh clone at `108bf2792` (gates all PASS, the reproduction belt ok).
- **Not certified:** the seats' results beyond what main re-ran (each named in its harvest row); THE READING TEST
  (in flight).

## 4. The sample, read

- **B1728:** sound; its law (d = e iff N ∣ 4 or 5, Y_e = Y_dᵀ on order-5 lines) is used later in the window — and was
  re-derived without citation (below).
- **B1734:** sound and correctly graded (a reading carried by one thread pair on an order-5 line, D = 9 excluded).
- **B1739, B1741, B1743:** sound as corrected before their pushes (B1741's vacuous A² reading and its seeds' wording;
  B1743's R5 reading softened).
- **A finding on the window's last arcs:** B1742 §3 presented the order-5 case of the lepton–down identity (on
  (2/5, k/10), k even, the lepton spectrum is the down spectrum for every Higgs) as main's new mechanism; it is B1728's
  law at N = 5 (and B1698's observation). What B1742 adds is the order-10 case: there the identity holds only for a
  Higgs with no QI component, beyond B1728's Higgs-independent law. Dated corrections on B1742 and P-355; an E54
  instance (the sweep searched "lepton.down identity|D = 9" where the record says "d = e" and "Y_e = Y_dᵀ").

## 5. Protocol integrity

Four seals in the window (B1732, B1734, B1740, B1741): every hash verifies and each seal precedes its results. B1740's
census was paused for B1741 and resumed from its checkpoint (disclosed in both arcs); its run log's one runtime line
carried a local path and was redacted in the outputs' commit before any push (disclosed in that commit's message).
Post hoc work is labelled throughout (B1743, B1744 §3).

## 6. Advancement, errors, provenance

- **Advancement:** LAW_MAP +21 rows, THEOREM_REGISTRY +0. Nothing moved to DERIVED; no row's status exceeds its evidence
  after B1742's correction.
- **Errors:** E91 (the one-branch control) was new at Review 68; this window adds instances of E54 (B1742, above), E28
  (S200–S205's harvest rows 1329–1351 written in five cells, which `harvest_debt.py` skips — invisible to the gate until
  B1306's slice-D lock found an unrowed relay; all 23 rewritten in eight cells) and E2 (B1741's A² line rule, vacuous on
  its class). Two breaches of the 8-core rule, both caught by main the same night: one shell-backgrounded launch, and
  `scripts/run_suite.sh --changed` falling back to the full suite at its default `-n 12` (R69-3).
- **Provenance:** 2 927 added lines scanned, 0 hits.
- **Unglossed vocabulary:** "third opinion", "zero-free Higgs", "nearly null", "the Standard Model's reading",
  "χ²_six / χ²_nine", "best nine-row" — R69-2.

### Action items (Review 69)
- [x] R69-1: harvest and verify the web seat's THE READING TEST when it lands (P-360), and P-357 (what fixes the Higgs's invariant at about 0.018) (owner: cc) — **resolved at Review 70:** THE READING TEST harvested and verified on main (B1747; P-360 DONE); P-357 sharpened (P-366; B1746, NEGATIVE) and stays a physics row in the register (Q1), not a review item
- [x] R69-2: gloss in TERMINOLOGY.md the window's unglossed terms (third opinion, zero-free Higgs, nearly null, the Standard Model's reading, χ²_six and χ²_nine, the nine's target) (owner: cc) — **resolved 2026-10-24 (S208):** six glosses
- [x] R69-3: `scripts/run_suite.sh`'s parallel default (-n 12) and `--changed`'s full-suite fallback respect the 8-core rule, with a test (owner: cc) — **resolved 2026-10-24 (S208):** the default is -n 8, which the fallback inherits; `tests/test_suite_runner_cores.py` with a planted default
- [>] R69-4: L230 (c), (d), (f); L231's rows; L232's five reads (carried from R68-4; owner: cc; due at Review 70) — L230 closed by consequence at Review 70; L231 narrowed and L232 dated, carried as R70-4
- [x] R69-5: P-238, the verifications by consequence (carried from R68-5, itself carried from R67-2 and R66-6; overdue; owner: cc) — **resolved at Review 70, by consequence** (P-238 DONE; its one live residue is R70-2)
- [>] R69-6: verify W131, W132 (P-300), W130 (P-298) on main; P-301 (B893's exactness) (carried from R68-6; owner: cc) — W133 closed by consequence (B1730), W131 and W132 retired by consequence; P-301 carried as R70-1, P-298 as R70-3
- [>] R69-7: the aged relays and leads escalated to this review (P-359): each read and closed, or given a dated next action (owner: cc) — L238 and three relays closed at S209; the rest given dated next actions at Review 70, carried as R70-5
- [x] R69-8: filed at this review: R68-1 and R68-2 fixed with failing-path tests; B1742's and P-355's dated corrections; the E54, E28 and E2 instances

**anchor-commit: `d64dd547c`**

# Review 70 (2026-10-24) — the six on one strip, read twice, and the looks counted together

23 commits since Review 69 (`d64dd547c..0c9d60a5f`, all on the first-parent line) and 8 arcs with a verdict
(B1746–B1753), with this landing's B1754 (the owner's ruling on P-385). The owner asked for the review ("and run the
decadal").

**What the window did:**
- **The six charged-fermion ratios at fresh apexes, sealed twice:** B1749 (all 266 lines, 16 of 80 000 random
  hierarchies as low, 0.02%) and B1753 (the lines whose order is divisible by 5, 7 of 80 000, 0.009%). Both PROVED as
  sealed for their questions, both READINGS (c = 3 and the reading rule by hand), both ungraded. Their referees narrowed
  them to one strip (Im τ 2.96–3.11, Re τ loose) on the order-10 class (2/5, odd/10); B1753's line rule is mostly a pick
  (every rule or random subset containing those lines passes).
- **The heavy four from a null Higgs:** reachable, not specific (B1748, sealed NEGATIVE, 1.54%).
- **The nine:** the Standard Model's one-Higgs reading is excluded on every line of order ≤ 12 (the web seat's sealed
  THE READING TEST, verified on main, B1747); the frame's family group Γ₄ gives the record's nearly null Higgs as its own
  forms but no form or pencil reaches the nine's target (B1746). At the strip the mixing needs two nearly null doublets,
  and free doublets are not specific (post hoc, P-377); two lines instead of two doublets fail (P-383).
- **The foundations:** the observer re-typed — the closer retired, the identification ledger in its place (B1750, GENESIS
  v1.55); the looks counted jointly across seats and the ladder's rule R1 (B1751, v1.56); the ladder's clause corrected
  (B1752, v1.57); the merged ladder wording and the WEAVE qualifier (B1754, v1.58). No status cell changed.
- **The literature check (P-382):** the Im τ ≈ 3 region is prior art with 18–20 fitted coefficients; no mechanism fixes
  Im τ without a chosen ratio; the quantized order-5/10 shift with the five-ality law and the random-target calibration
  are possibly new on the record.
- **Still 0 of 19.**

## 1. The loop (Review 69's block)

- **R69-1 RESOLVED:** THE READING TEST harvested and verified (B1747). P-357 stays a physics row (sharpened as P-366).
- **R69-2, R69-3 RESOLVED at S208** (six glosses; the suite runner's -n 8 default with a planted lock).
- **R69-5 RESOLVED BY CONSEQUENCE (P-238 DONE).** P-238 asked for the verifications GENESIS §5's cells had not reached,
  ordered by consequence. Every sub-item is carried by GENESIS's v1.51 tag ("the seat's, unverified on main, except where a
  cell says otherwise"), which is the disclosure, and no live cell rests on one unconditionally: the cones and the SM seat's arc 1515 were
  dispositioned (rows 676, 690), the mirror verified on M₁–M₆ (B1462), Lemmas R and T read with their consequence verified
  (B1465), W81's branching verified. The one live conditional, THE WEAVE's "W74's CP-invariance holds given W64's dimension
  count", is already stated as a condition; its premise goes to R70-2.
- **R69-4:** L230 CLOSED by consequence ((c), (d), (f) are archive readings no live page cites); L231 narrowed (the windows
  were harvested since; its stale sentences sit in L232's documents; six named items remain) and L232 dated — R70-4.
- **R69-6:** W133 closed by consequence (its content is main's B1730); W131, W132 retired by consequence; **P-301 is live**
  (THEOREM_LEDGER C25 [THEOREM] rests on B893's det₁₄ > 0 at three roots) — first, as R70-1; P-298's main check — R70-3.
- **R69-7:** L238 and three relays were closed at S209. This review gave each remaining item a dated next action (by
  Review 71): L239 (a), (c); L240 (c), (f); L242's two open counts; L243 (c), (d) with R77's join — R70-5. The owner-held
  CC_TO_SM relays are the owner's, not main's debt.

## 1b. The look ledger's first full count (P-376; the owner's ruling of 2026-10-24)

Every arc from B1656 to B1753 read against its verdict; every seat's rows checked against its record — the SM seat's
(row 1389) and the web seat's, by the seat itself (row 1399, arriving during the review) (`docs/LOOK_LEDGER.md`). Missing
were main's seven earlier sealed searches (B1660, B1693–B1696, B1698, B1699) and the web seat's GJ_WALL and
RIGID_TAU_HOLOMORPHIC's second family; the web seat's zero-free layer run reads no data and is not a look. **36 sealed
decisive cells before B1753's seal (main 21, the web seat 10, the SM seat 5); 32 post hoc scans on record, each counting,
by the ledger's definition, only for the test it informed.**
- **B1753:** 36 + the three post hoc scans that informed it = **m = 39, which passes Bonferroni (m ≤ 55)**; the inclusive
  reading (every post hoc scan counted for every later test, 68) fails. THE_BAR's PASSED also needs a null in which each
  random target chooses its line class, since the class was chosen on the same data.
- **B1749:** at least 33 sealed cells precede its seal (m ≤ 30): Bonferroni fails.
- **Both stay ungraded.** The route to a grade is the exact joint law with a class-choosing null (R70-7). The SM seat's
  third opinion on B1749 (W156) arrived during the review: it reproduces in full and agrees with main's scope.
- This section's first draft lumped every post hoc scan into every grade (53, B1753 passing by two or three looks); the
  web seat's row check showed the definition's narrower reading, corrected before the review was pushed.

## 2. The branch inventory and the lanes

Twelve unmerged leaves, all registered; the seat branches live on `origin` only (since R66-1). Harvested to their heads:
the web seat (`cf454ef2`; THE UNIFICATION-SCALE TEST scanning, its grading under the ledger declared before any cell; e16–e19;
three relays during the review — its ledger rows and JUNO's second release, THE STEP BACK, P-327's cusps; rows 1398–1401),
the SM seat (`02c35e10`; W156, the third opinion on B1749, reproduced in full; §275's proposed test of the level-5 rung,
adopted as B1755; rows 1396–1397), and the audit lane (`f96c008c`, rows 1393–1395: 16 commits and 12 relays — the P210
execution package sealed for review with all ten science checks unrun, six unreviewed analytical successors, and its
reply on the ladder and the WEAVE sentence, adopted in part at P-385). Harvest debt: 0 new unrowed, 0 backlog, 0 stale
rows, 0 relays without a row. The audit lane asks main for a non-authoring review of its sealed P210 sources and a
structured acceptance before any execution — P-386, R70-6.

## 3. The declared modulus

**fresh-clone: PASS @ 0c9d60a5f (gates all PASS; belt ok)** · **sample seed: d64dd547c**; read in full: B1746, B1747, B1748, B1751, B1753 ·
**gate controls: 45 registered** failing-path tests; unregistered: none · **full suite: 7 738 passed, 2 failed, 68 skipped (27:39, -n 8) on 2a69ae2e8; both failures are B805's attachment locks (P-239).**

- **Read in full:** the seeded sample (seed = the anchor): B1746, B1747, B1748, B1751, B1753; and main's other arcs of the
  window, B1749, B1750, B1752, with this landing's B1754.
- **Re-run:** the full suite at every landing of the window; the fresh clone at `0c9d60a5f` (gates all PASS, the
  reproduction belt ok); the two missing topic sweeps (§4).
- **Not certified:** the seats' results beyond what main re-ran (each named in its harvest row); W156 and THE
  UNIFICATION-SCALE TEST (in flight); the audit lane's P210 package (unreviewed, P-386).

## 4. The sample, read

- **B1746:** sound in its mathematics (Γ₄'s forms solved and counted; ∂R its weight-6 twisted form to 2 × 10⁻¹⁶; no pencil
  below the bar, post hoc, labelled). **A finding:** its Seen-first line, and B1743's, carried the placeholder ⟦SWEEP⟧
  where the sweep's result belongs. The seen-first gate asked only for the words "sweep" and "literature", so it passed
  both (E82: a detector that could not fire). Both sweeps run and entered as dated corrections; the gate now names any
  ⟦…⟧ in the section, with the case planted in its registered control.
- **B1747:** sound (a verification on a sample of forty; main's lowest row reproduces the seat's to 10⁻⁶; four hopeless
  rows where main went lower, reported).
- **B1748:** sound and correctly graded (P1 holds, P2 fails at 1.54%; L₂'s best uses c = 1).
- **B1751:** sound; the look ledger it opened listed 28 looks — completed here (§1b).
- **B1753:** sound as corrected before its push (the referee's line-rule finding taken; P-362 (A), omitted at the seal,
  named in its FINDINGS).
- **Main's other arcs:** B1749's preregistration swept the arcs only and missed P-350, disclosed in its FINDINGS (E54;
  the sweep now covers the register and OPEN_LEADS). B1750, B1752 and B1754 are amendment arcs whose adoption scripts'
  `--check` hold.

## 5. Protocol integrity

Three seals in the window (B1748, B1749, B1753): every hash verifies and each seal precedes its results; outputs were
committed unread, then read once. The review tool reports "seal not on every remote" for each: the owner's mirror
(`backup`, the LaCie drive) has been unreachable since 2026-10-24, and the owner will reconnect it and say when. The
seals are on `origin`. Post hoc work is labelled (B1746 §2, B1748 §3, B1749's read, the audit-room scans S217–S220 in the
register). B1753's restriction was chosen after the data's good rows were seen and lacked a random-subset control before
sealing; disclosed, and the control is now a rule for any restriction test.

## 6. Advancement, errors, provenance

- **Advancement:** LAW_MAP +2 rows, THEOREM_REGISTRY +0. Nothing moved to DERIVED; GENESIS v1.55–v1.58 changed no status
  cell.
- **Errors:** no new class. Instances: E82 (the seen-first gate, §4) and E54 (B1749's sweep blind to the register), both
  in the error ledger.
- **Provenance:** 0 hits in the window's added lines.
- **Vocabulary:** "the look ledger", "five-ality" and "the strip" glossed in TERMINOLOGY.md at this review.

### Action items (Review 70)
- [x] R70-1: P-301 — regenerate B893's det₁₄ from the repository's exact tower and certify its sign at the three roots exactly; confirm THEOREM_LEDGER C25 or correct it with a dated note (carried from R69-6, itself from R68-6; owner: cc; first after this landing) — **resolved 2026-10-27 (S223, B1758):** C25 certified exactly (re-banked from the agy lane after main's audit)
- [>] R70-2: W64's dimension count on main — the premise of THE WEAVE's "W74's CP-invariance holds given W64's dimension count" (P-238's one live residue; owner: cc) — carried at Review 71 as R71-2
- [>] R70-3: P-298 — main's own check of W130 (the non-abelian Hodge criterion and the (3, 3, 3) non-unitarity) (carried from R69-6, itself from R68-6; owner: cc) — carried at Review 71 as R71-3
- [>] R70-4: L232's five reads (THE_FRAMEWORK and THE_SM_VERDICT first, carrying L231's stale sentences) and L231's six remaining items, each read and corrected or declined (carried from R69-4, itself from R68-4; owner: cc; due at Review 71) — carried at Review 71 as R71-4 (overdue; due at Review 72)
- [>] R70-5: L239 (a), (c); L240 (c), (f); L242's two open counts; L243 (c) R79 and (d) the boundary table, with R77's join (carried from R69-7; owner: cc; due at Review 71) — carried at Review 71 as R71-5 (overdue; due at Review 72)
- [x] R70-6: P-386 — review the audit lane's sealed P210 sources in its order, then accept with the structured records or refuse with a dated note (owner: cc) — **resolved 2026-10-28 (S225, S225b; B1787):** main reviewed P210 itself and accepted it for execution with named caveats; ACCEPTANCE.json binds the pushed review commit 54cfec661
- [>] R70-7: the joint-law grade of B1749 and B1753 with a class-choosing null (P-381, P-384), after B1753's third opinion; harvest THE UNIFICATION-SCALE TEST when it lands (W156 harvested at this review) (owner: cc) — partly resolved at Review 71: THE UNIFICATION-SCALE TEST harvested and verified (row 1424); the class-choosing null built (B1786's referee); B1749's and B1753's grade under it carried as R71-1
- [x] R70-8: push the owner's mirror when the owner reconnects the drive (owner: the owner, then cc) — the owner reconnected it during the review; pushed with this landing
- [x] R70-10: P-388 — grade JUNO's second release against P10 and P10′ in an arc (P10′'s falsifier fires at 5.83σ) (owner: cc) — **resolved 2026-10-27 (S223, B1756):** P10′ falsified at 5.82σ; P10 at 2.28σ
- [x] R70-11: P-389 — the web seat's step-back proposal, put to the owner with main's opinion (owner: the owner) — **resolved 2026-10-27 (S225):** the owner's ruling ("Adopt main's version") entered in PRACTICES and THE_BAR; P-389 DONE
- [x] R70-12: B1755 — the SM seat's test of the level-5 rung (P-387): seal, census, comparison (owner: cc) — **resolved 2026-10-27 (S223):** PROVED as sealed at the edge (78 of a limit of 80); every good line has slope 2/5, at selected offsets

**anchor-commit: `34a7a7da4`**
- [x] R70-9: filed at this review: the seen-first gate's placeholder check (B1743, B1746 corrected; E82); the look ledger's first full count (corrected by the web seat's row check before the push); the audit lane harvested (rows 1393–1395); P-385 adopted (B1754, GENESIS v1.58); P-238 closed by consequence; L230 closed; three glosses

# Review 71 (2026-10-28) — main's plan, steps 1–4: the six's inputs counted, none removed

21 commits since Review 70 (`34a7a7da4..e1adda488`, all on the first-parent line), with this landing, and 13 arcs with a
verdict (B1755–B1758, B1784–B1792). Run by main at the counter (20 merges; `review-due` DUE).

**What the window did:**
- **Main's own plan, at the owner's agreement:** counting inputs removed, not fits improved (P-392, P-393;
  docs/MAINS_PLAN.md). Its first four steps:
  - **step 1, the slope:**
    - B1785 and B1788 give the closed form of the exponents, ½ − (‖2q_Lα‖ + ‖2q_Rα‖)/2;
    - B1786 (sealed): the slope 2/5 alone carries the six at orders 25 and 30, but it is not PASSED under the
      class-choosing null — three computations agree (main's referee, the web seat's checking pass, the SM seat's W164);
    - B1792 (sealed): the offset recurrence at order 60 holds as a necessary condition, not a rule;
  - **step 2, the lepton factor c:** not derived (B1789);
  - **step 3, the reading:** not derived (B1790; the SM seat holds no slot that assigns it);
  - **step 4, Im τ:** not forced (B1791).
- **The six's inputs, honestly counted:** about three continuous (Im τ, Re τ, the line's position) and four discrete
  (the slope, c, the reading, the horocycle). That is a compression, not a derivation.
- **Also in the window:**
  - B1755, the SM seat's level-5 test, holds at the edge through the slope;
  - B1756: JUNO falsifies P10′;
  - B1758: C25 certified exactly;
  - B1784: the agy lane audited, its 19 of 19 typed tables;
  - B1787: P210 reviewed and accepted by main itself;
  - the web seat's THE UNIFICATION-SCALE TEST is NEGATIVE as sealed at arm Z, verified on main;
  - the audit lane's relative gauge-threshold route (P-396), its identities checked in main's code.
- **Still 0 of 19.**

## 1. The loop (Review 70's block)

- **R70-6 RESOLVED (S225, S225b):** B1787 — main reviewed P210 itself and accepted it for execution with named caveats,
  in the lane's prospective.py schema (ACCEPTANCE.json binding the pushed review commit 54cfec661).
- **R70-11 RESOLVED (S225):** the owner's ruling on P-389 ("Adopt main's version") is entered in PRACTICES and THE_BAR;
  P-389 is DONE.
- **R70-7 PARTLY RESOLVED:**
  - THE UNIFICATION-SCALE TEST is harvested and verified (row 1424, the look ledger's cell).
  - The class-choosing null now exists on main (B1786's referee: verification/referee/null_kd.py and analyse_kd.py).
  - **B1749's and B1753's own joint-law grade under it is still owed** → R71-1.
- **R70-2, R70-3 CARRIED** (W64's dimension count; P-298's W130 check) → R71-2, R71-3. Neither was touched; the window
  went to main's plan.
- **R70-4, R70-5 CARRIED, OVERDUE.** Both were due at this review and were not read (L232's five reads and L231's items;
  L239, L240, L242, L243 with R77's join). The window's priority was main's plan at the owner's word; that is the reason,
  not an excuse → R71-4, R71-5 (due at Review 72).
- **The window's escalations, decided here:**
  - **Declined by silence:** the relays CC_TO_CODEX_AND_SM_2026-10-06_B1477 and CC_TO_SM_AND_CODEX_2026-10-06_B1541. No
    addressee answered in 22 days, and nothing on main rests on them. Reopenable.
  - **Carried → R71-6:** main's two owed items on SM_TO_CC_AND_CODEX_2026-10-06_THE_FLOOR_AT_THE_CUP_KERNEL (whether
    Lemma F is known; the one reading recomputed), and the owed re-run on CHAT1_TO_CC_2026-10-06_FIRST_BACKGROUND.
  - **Carried → R71-7:** L249's six cells, each queued in the point register by name or closed with its reason.

## 2. The branch inventory and the lanes

- **Branches:** 13 unmerged leaves, every one registered (review_tools, matched on the leaf).
- **"On one remote only"** for all of them means the owner's mirror is not mounted. The LaCie has been unreachable since
  2026-10-27; every push in the window went to origin only. It is pushed when the owner reconnects the drive (R71-8).
- **Lanes active in the window:**
  - the SM seat (W157–W165);
  - the web seat (e20–e21, THE UNIFICATION-SCALE TEST, P-323's sealed rule);
  - the audit lane (P210, the gauge-threshold derivations);
  - the agy lane (registered at S223a, audited in B1784).
- **The silent listeners** (P-395) ran on main through the window.

## 3. The declared modulus

- **The sample.** The seeded draw (review_tools, seed `34a7a7da4`) names B1786, B1788, B1789, B1791 and B1792 for a full
  read. All five are main's, each refereed hostile and read-only before landing. This review re-read each FINDINGS
  against its verdict line, its lock and its referee's report, and checked that every correction the referee asked for
  is in the landed text.
- **Read at headline:** B1755–B1758 (S223) and B1784–B1785.
- **Locks:** the window's landing suites all ran full (S223–S228, -n 8). Their only standing failures are B805's
  attachment locks (P-239).
- **The fresh clone:** PASS at e1adda488 (every gate passes; the belt is OK).

fresh-clone: PASS @ e1adda488 (gates all PASS; belt ok)
sample seed: 34a7a7da4; read in full: B1786, B1788, B1789, B1791, B1792
gate controls: 45 registered failing-path tests; unregistered: none

- **What this review cannot certify:** the seats' own instruments (their third opinions are cited, not re-run); the
  audit lane's two analytic proofs (rows 1423, 1425; owed under P-396).

## 4. The sample, read

Every one of the five agrees with its referee's report as landed:
- **B1786:** not PASSED (three computations); the scale-free reading.
- **B1788:** leading order, conditional; the vanishing-theta lines excluded.
- **B1789:** D = 9 withdrawn; the curvature route kept.
- **B1791:** the ρ′ peak as a convention; P-396 not involving τ.
- **B1792:** R_a fails, R_b holds; the lepton/quark split.

B1790, not drawn, was read alongside B1789 and agrees with its referee's report as landed. This review found no
discrepancy.

## 5. Protocol integrity

- **The seals:** three in the window (B1755, B1786, B1792). Each was sealed before its results, with its hashes recorded.
- **"Not on every remote"** is the unmounted mirror (R71-8).
- **B1792's compare.py** differs from its sealed hash by one line, recorded under a dated note in its ARTIFACT_HASHES
  with the failed launch's log. It was committed and pushed before the rerun (E92).
- **Outputs:** every census and comparison was committed unread, then read once.
- **B1786's interrupted first run:** killed by a machine reboot, its partial log kept unread and disclosed.

## 6. Advancement, errors, provenance

- **Advancement:**
  - **LAW_MAP:** one new law row, B1788's closed form (PROVED at leading order, conditional). One updated row: the
    weave's TM1 row carries B1756's JUNO result (P10′ falsified, TM1 at 2.28σ).
  - **THEOREM_REGISTRY:** +0.
  - **No input removed:** the plan's ledger of inputs removed is still empty.
- **Errors:**
  - **New class E92:** the import-tested-only instrument (B1792's loader; the web seat's e21).
  - **Recurrences, each caught before landing by the arc's hostile referee:**
    - E84 (B1788's draft: a named check its script did not compute);
    - E58, twice (B1789's and B1791's drafts: a register row and another seat's object read from their gist);
    - E67 (B1790's draft: a flip column that re-measured the same point).
  - **The referee practice** is recorded as the standing rule's working evidence.
- **Provenance:** 2 597 added lines scanned, 0 hits.
- **New vocabulary glossed in TERMINOLOGY.md:** main's plan, a plan step, an input removed, data-free.

## 7. The promotion sweep

Nothing in the window meets the §5 bars. No arc is PASSED, and no input is removed.

### Action items (Review 71)
- [x] R71-1: the joint-law grade of B1749 and B1753 under the class-choosing null (B1786's referee's machinery adapted to their censuses) (carried from R70-7; owner: cc) — RESOLVED at Review 72: B1798 (S232)
- [x] R71-2: W64's dimension count on main (carried from R70-2; owner: cc) — RESOLVED at Review 72 for K5 (B1796's run; an E54 instance), K4 registered as P-430
- [x] R71-3: P-298 — main's own check of W130 (carried from R70-3, itself from R69-6 and R68-6; owner: cc) — RESOLVED at Review 72: B1796 (S231), P-298 DONE
- [x] R71-4: L232's five reads and L231's six items (carried from R70-4, itself from R69-4 and R68-4; overdue at Review 71; owner: cc; due at Review 72) — declined from the review loop at Review 72 with its reason (the carry limit): every cell registered (P-426, P-427; P-317 (b), P-318, P-330)
- [x] R71-5: L239 (a), (c); L240 (c), (f); L242's two counts; L243 (c), (d) with R77's join (carried from R70-5, itself from R69-7; overdue at Review 71; owner: cc; due at Review 72) — declined from the review loop at Review 72 with its reason (the carry limit): every cell registered (P-428; P-321)
- [x] R71-6: main's owed items on SM_TO_CC_AND_CODEX_2026-10-06_THE_FLOOR_AT_THE_CUP_KERNEL (Lemma F known?; the one reading recomputed) and the owed re-run on CHAT1_TO_CC_2026-10-06_FIRST_BACKGROUND (owner: cc) — RESOLVED at Review 72: (i) paid at S101 by B1623 before Review 71 carried it (E54); (ii) the 59 cells banked, the control declined
- [x] R71-7: L249's six cells — each queued in the point register by name or closed with its reason (owner: cc) — RESOLVED at Review 72 by registering: P-429
- [>] R71-8: push the owner's mirror when the owner reconnects the drive (owner: the owner, then cc) — carried to Review 72 as R72-3
- [>] R71-9: harvest the SM seat's W165 (B1792's blind third opinion) and the web seat's P-323 result; main's review of the audit lane's two analytic proofs when P-396 yields a value (owner: cc) — the harvests RESOLVED (rows 1437–1444); the review of the two analytic proofs carried to Review 72 as R72-4
- [>] R71-10: main's plan, next: P-397 (a one-leg hypercharge insertion for c), the reading's odd-in-3w coupling (P-394), P-398 (owner: cc) — carried to Review 72 as R72-5

**anchor-commit: `3e57c3e8d`**

**Dated correction to Review 71 (2026-10-28, S230), at the SM seat's §303.** § 1 declined by silence the relays
CC_TO_CODEX_AND_SM_2026-10-06_B1477 and CC_TO_SM_AND_CODEX_2026-10-06_B1541 as "unanswered by every addressee". That was
wrong: the SM seat had answered its asks in both on 2026-10-06, in SM_TO_CC_AND_CODEX_2026-10-06_THE_FLOOR_AT_THE_CUP_KERNEL.md
§4–§5, a relay the ledger already recorded as "Answered by B1483". Both relays are now BANKED, with the retired codex
lanes' parts declined. The review asserted an absence without sweeping the inbound relays that answered them (E54; ERROR_LEDGER).

# Review 72 (2026-10-29) — why nothing is derived, and the answers tested

20 commits since Review 71 (`3e57c3e8d..`, all on the first-parent line), with this landing, and 13 arcs with a verdict
(B1793–B1805). Run by main at the counter (20 merges; `review-due` DUE).

**What the window did:**
- **The diagnosis:** THE_PATTERN_MEDITATION_3, at the owner's ask.
  - On the record's own counts no continuous value has been derived, and 90% of the physics positives are discrete.
  - Its cause: the frames add moduli the object does not fix.
  - The SM seat (THE RIDDLE, W171–W176) and the web seat reached the same diagnosis independently.
- **The rigid route** (m004's fillings as a G₂ 3-cycle):
  - B1801: the order-3 torsion is 4/3, and it fixes no coupling;
  - B1802: Witten's doublet–triplet topology;
  - B1803: four fixed points, with 4–7 coincident fields needed.
- **The owner's towers question** (docs/THE_TOWERS.md). Its first test, B1805, is NEGATIVE in Witten's frame: SO(10)'s
  centre is matter parity, but it does not reach the Standard Model, and the doublet–triplet mechanism dies.
- **Selection by inversion** (B1804): curves, or integer-chosen CM points.
- **Also in the window:**
  - B1793–B1800 (S230–S233): the flat frame's doublet–triplet split, the cusp unit, GENESIS v1.59, the class-choosing
    grade, the neutrinos' self-pairing, the flux overlaps;
  - the six's L_max fits found to rest on an approximation (the web seat's THE EXACT END, reproduced on main);
  - the web seat's audit of B1739, B1740 and B1790, verified on main and applied;
  - P-277 closed on main's rerun of W175;
  - the first document gate (doc-facts);
  - the workdesk research (P-420).
- **Still 0 of 19.**

## 1. The loop (Review 71's block)

- **R71-1 RESOLVED (S232, B1798):** neither B1749 nor B1753 is PASSED once c is chosen in the null. P-381 is DONE.
- **R71-2 RESOLVED for K5, the rest registered.** B1796's run computed W64's K5 (`w123_check_run.txt`: d(1,0,0),
  d(0,1,0), d(0,0,1) = 1 1 1), and it was never recorded (an E54 instance).
  - Dated notes added on THE_WEAVE and B1690.
  - K4 (weight −½) is P-430.
- **R71-3 RESOLVED (S231, B1796):** P-298 is DONE.
- **R71-4: declined from the review loop with its reason** (its fourth carry; the carry limit).
  - Every cell now has a point-register row, where the owner's rule of 2026-10-13 puts open points.
  - The five living documents are P-426. THE_FRAMEWORK's "no canonical arrow" gets a dated note: B1083 and B1662 make the
    arrow forced.
  - L231's three unrowed items are P-427; its other three are already P-317 (b), P-318 and P-330.
- **R71-5: declined from the review loop with its reason** (its third carry). Every cell is registered as P-428, with
  L239 (a) as P-321. Main's drafts of 2026-10-23 are recorded as proposals to confirm, not accepted closures.
- **R71-6.** (i) Resolved at S101 by B1623, before Review 71 carried it (an E54 instance; the relay row is now updated).
  (ii) The 59 cells were cross-checked on B1439's census (harvest row 899's S129 note): banked; the seat's control
  declined, since nothing rests on it.
- **R71-7: resolved by registering** as P-429: L249's six cells, with the drafts' dispositions to confirm.
- **R71-8 OPEN:** the owner's mirror. The LaCie is still unmounted.
- **R71-9.** The harvests are RESOLVED (rows 1437–1444, S232). Main's review of the audit lane's two analytic proofs,
  owed when P-396 yields a value, is carried.
- **R71-10 OPEN:** P-394, P-397 and P-398 are queued. P-397 moved once (B1793). The meditation put P-406 before the owner,
  which may retire the plan's next steps.
- **The eight relays escalated at S240** (the 21-day line), each now settled by topic:
  - **BANKED** (the SM seat's parts answered, the audit lane's attack requests declined by silence):
    - N45 UNDER THEOREM A (THE_PUNCTURE_ROOM § 4);
    - YOUR SILVER MEMBERS (the same, B1486, B1489);
    - THE GENERATION LANE AUDITED (THE_ENDS_AGREED §§ 2–3);
    - THE COMPANIONS REGISTERED (THE_LINES_ROOM § 3).
  - **DECLINED:**
    - THREE GENERATIONS RESEARCHED, ROOM NEEDS GENUS and THE COMMON POINT MOD 3, declined by the addressee by name in its
      § 50.2 (2026-10-09). The rows were never updated (an E54 instance).
    - LP01, the LP seat dormant since 2026-10-06.
  - **A wording correction:** the "retired codex lanes" phrase in two relay rows and Review 71 is wrong. The audit lane
    is active; only `codex/seat-r001` was retired. The right reason is Review 71 § 1's: no answer, nothing rests on them,
    reopenable.

## 2. The branch inventory and the lanes

- **Branches:** 13 unmerged leaves, every one registered.
- **"On one remote only"** is the unmounted mirror (R71-8).
- **Lanes active in the window:**
  - the SM seat (W166–W176, THE RIDDLE and its closing page);
  - the web seat (P-323's result, THE HOROCYCLE AND THE HEIGHT, THE CLASS AND THE END, THE EXACT END, THE SELECTOR, its
    audit, THE TWO W's);
  - the audit lane (the chiral kernels, the unification intake).
- **Two of main's relays await the seats:** the four decisions (D1–D4) and the workdesk.

## 3. The declared modulus

- **The sample.** The seeded draw (review_tools, seed `3e57c3e8d`) names B1795, B1799, B1800, B1801 and B1803. Each was
  re-read against its verdict line, its lock and its referee's report.
- **Locks:** every landing suite in the window ran in full (S230–S243). The only standing failures are B805's
  attachment locks (P-239).
  - S235's first suite was killed at 94% by a session restart; its log is kept and it was rerun in full, disclosed.
  - S239 was amended in text after its suite, disclosed.
- **The fresh clone:** PASS at 3352c18e1 (every gate passes; the belt is OK).

fresh-clone: PASS @ 3352c18e1 (gates all PASS; belt ok)
sample seed: 3e57c3e8d; read in full: B1795, B1799, B1800, B1801, B1803
gate controls: 46 registered failing-path tests; unregistered: none

- **What this review cannot certify:** the seats' own instruments beyond the three re-run on main this window (W175,
  THE EXACT END, the audit checks), and the audit lane's analytic proofs.

## 4. The sample, read

Every one of the five agrees with its referee's report as landed. Each lock passes, and each keeps its referee's scripts.
- **B1795 (NEGATIVE):** its pre-seal peek's disclosure was corrected (14 lines).
- **B1799 (PROVED):** carries the dated note from B1800's referee (the ruled-branch phrase).
- **B1800 (PROVED):** L251's stale status corrected.
- **B1801 (PROVED for the torsion, NEGATIVE for a coupling):** the doublet–triplet claim withdrawn.
- **B1803 (PROVED for the topology and the census):** the draft's NEGATIVE overturned.

This review found no discrepancy.

## 5. Protocol integrity

- **The seals:** one in the window (B1795), sealed before its results, 11 of 11 hashes. It is not on every remote
  because of the unmounted mirror (R71-8).
- **Outputs:** committed unread, then read once.
- **Reruns of seat instruments on main** (W175, THE EXACT END, the audit checks): each from a detached worktree or an
  extracted folder, its outputs compared, its differences reported (optimiser-level for W175).

## 6. Advancement, errors, provenance

- **Advancement:**
  - LAW_MAP +2 rows; THEOREM_REGISTRY +0.
  - No input removed.
  - New living document: docs/THE_TOWERS.md.
  - New gate: doc-facts, with its failing-path test.
- **Errors:** no new class.
  - Instances in the window: E54 (twice), E84, E76, E75, E2 (B1740's C1(iii), a control that compares an expression with
    itself).
  - Three more E54 instances found by this review: R71-6 carried though paid; three declines never entered; W64's K5 marked
    unverified.
  - The hostile referees caught five blocking findings before landing, each overturning or scoping main's draft: B1801,
    B1802, B1803, B1804 and B1805.
- **Provenance:** 4 070 added lines scanned, 0 hits.
- **New vocabulary** not in TERMINOLOGY.md: none.

## 7. The promotion sweep

Nothing in the window meets the § 5 bars. No arc is PASSED, and no input is removed.

### Action items (Review 72)
- [x] R72-1: the owner's decisions — P-406 or a selection principle (with P-419's first test, B1804, in hand); P-407 (the style rules); P-417's WORKING_RULES line; P-420's go (owner: the owner)
- [x] R72-2: the seats' answers to main's two relays (the four decisions; the workdesk), rowed and put to the owner (owner: cc)
- [>] R72-3: push the owner's mirror when the drive is reconnected (carried from R71-8; owner: the owner, then cc) — carried to Review 73 as R73-1
- [>] R72-4: main's review of the audit lane's two analytic proofs when P-396 yields a value (carried from R71-9; owner: cc) — carried to Review 73 as R73-2
- [>] R72-5: main's plan's next steps P-394, P-397, P-398, or their retirement if the owner takes reading 2 (carried from R71-10; owner: cc) — carried to Review 73 as R73-3
- [>] R72-6: the cells registered by this review (P-426–P-430) worked in the queue's order (owner: cc) — carried to Review 73 as R73-4
- [>] R72-7: P-417's remaining steps (classification, banners, surfaces, the retraction grep) and P-421 (name the end) (owner: cc) — carried to Review 73 as R73-5

**anchor-commit: `5e439a0ce`**

# Review 73 (2026-10-30) — the clock decided as CHOSEN, the final attack proposed and approved, the seats checked to their heads

27 commits since Review 72 (`5e439a0ce..5e5e75ac4`, all on the first-parent line), with this landing, and 12 arcs with a
verdict (B1806–B1817). Run by main at the counter (26 merges; `review-due` DUE), first in the owner's approved order for
THE FINAL ATTACK (P-495: Review 73 → Step A → the rigid-direction census → the generator → the seal → the run).

**What the window did:**
- **Selection by symmetry and inversion failed to pick a world** (B1806–B1812).
  - The special points' first generation.
  - Three generations cut a curve, not a point (B1808).
  - What four frames leave free (B1809).
  - The symmetry-selected values miss the six, sealed (B1810, B1811).
  - In F-theory's 7-brane frame the towers do not meet at loci as the nested E₃ and E₄ pieces (B1812). This review
    narrows it: as stacks of A-branes, SU(5) ⊂ SO(10) ⊂ E₆ can meet at a point inside the object's class. The object
    allows the meeting and does not select it.
- **The clock:**
  - the weave's measure depends on how threads are counted (B1813);
  - the measured world does not decide the clock, sealed (B1814; its floor reading census-dependent, the web seat's blind
    rerun);
  - the walk's exit law is Minkowski's (B1815);
  - B1667's accessory parameter is a Weil–Petersson primitive (B1816), so WP joins area as a frame-native clock;
  - the web seat's critical line and limits verified;
  - the clock stays CHOSEN.
- **The owner's final act** (P-485–P-488) and **THE FINAL ATTACK** (P-495, approved).
  - Strand A's first leg is NEGATIVE as scoped (B1817): the frame's own cusp lepton factor is 1, 4 or ¼, not the colour
    count.
  - Strand B: W150 verified on main.
  - The data-free CM tables: rigid τ buys one or two bits.
- **The seats, harvested to their heads and verified:**
  - the web seat's bar and map adopted, and the owner's two tiers;
  - the audit lane's P210 executed (ten of ten) and reproduced;
  - the SM seat's W177–W180 reproduced bit for bit, consistent with B1817.
- **The desk:**
  - phase 1 (docs/workdesk/);
  - the context-recovery card;
  - the tools adopted and calibrated;
  - phase 2's panel built and previewed locally.
- **Still 0 of 19.**

## 1. The loop (Review 72's block)

- **R72-1 RESOLVED:** the owner's decisions were made.
  - P-406 and P-407 are DONE.
  - P-417's WORKING_RULES line was adopted (the 2026-10-29 rule, item 5).
  - P-420 got its go (S254); phase 1 landed at S262.
- **R72-2 RESOLVED:** the seats' answers to main's two relays were rowed (harvest rows 1468, 1471) and put to the owner,
  who ruled at S254.
- **R72-3 (from R71-8) carried as R73-1:** the mirror. The drive is still unmounted, which is also why § 7's two seals read "not on
  every remote".
- **R72-4 (from R71-9) carried as R73-2:** P-396's review. It grew this window: the audit lane's two heat responses and its geodesic
  product are unreviewed proofs stacked on the same rows.
- **R72-5 (from R71-10) carried as R73-3:** main's plan's steps.
  - P-397 advanced: B1817 closed the twist-charge route on the slopes tested.
  - P-394 and P-398 are still queued.
- **R72-6 carried as R73-4:** P-426–P-430, all still queued.
- **R72-7 carried as R73-5:** P-417's remaining steps (the classification gate, banners, declared surfaces, the retraction
  grep) and P-421.

## 1b. The branch inventory

13 unmerged leaves, every one registered. Every one is on one remote only, because the owner's mirror (the second remote
the tool reads) is unmounted. The owner's ruling on P-508 (2026-10-30): vendor-prefixed branch names may be mentioned; no
renaming.

## 2. The declared modulus

- **The window:** 27 commits, S244–S263.
- **Read in full:**
  - drawn by the anchor's seed: B1811, B1812 and B1814, by a reader (`audit/review73/reader/READ_IN_FULL.md`). All three
    HOLD WITH NOTES. Main checked each correction with its own code (`audit/review73/main_verify/`) before applying it in
    this landing:
    - **B1811:** "156 of the 208" is 164 (52 + 52 + 48 + 12), recounted by the reader from census.jsonl and by main
      without reading data. No verdict impact. Its referee-stage numbers have no committed output (P-517).
    - **B1812:** the NEGATIVE's reason was wider than the computation (E9). Inside the same twelve-brane configuration
      A⁹BCC, the stacks A⁵ ⊂ A⁵BC ⊂ A⁵BCC are Kodaira fibres with matching brane numbers, I₅ ⊂ I₁* ⊂ IV*. So
      SU(5) ⊂ SO(10) ⊂ E₆ can meet at a point, and A³ and A² give su(3) and su(2) at points. What stays NEGATIVE: the
      nested E₃ and E₄ pieces, and the object's fixing of any meeting. Main's check is committed in the arc with a lock.
      Its identification is labelled UNEARNED and is not declared in the verdict, like every arc of the window (P-516).
    - **B1814:** the title's and the claim line's "D1 fails at the floor 10⁻⁸" and "11σ" belong to the first census. On
      the second census D1 holds there (0.0889), the nearest unforced world is 7.9σ, and the L₂ read-out crosses 0.05
      (0.0269 → 0.0556). All three were checked on main's own runs of S261. "Regenerated byte-identically" was a
      60-row recompute (E11). The sealed verdict is unchanged.
    - **Reruns:** two committed checks byte-identical, B1812's `e_n_monodromy.py` and B1814's `referee/r3_independent.py`.
  - B1815 and B1816, by main (their author; both refereed hostile before landing, their checks regenerated on main).
    B1815 carried "ten-brane" for B1812's twelve branes; corrected.
- **The locks:** the full suite ran at every landing (S256–S263). A full suite on a fresh clone of S263 ran for P-511:
  - 7 891 passed, 6 failed, 70 skipped, against main's 7 896, 2 and 69.
  - Two failures are E94 again: B1602's census and B1671's three verification logs, force-added here.
  - One lock rewrote its tracked evidence from the machine's git remotes (B1426). It now writes to a temporary path.
  - One needs the seat branches a clone of the local repository does not carry (B1306). With them fetched it passes.
  - B805's two attachment locks fail on main too (P-239).
  - Not certified: the seats' own trees beyond the commits each harvest row names.
- **The review tool's fresh clone:** PASS at 5e5e75ac4 (every gate passes; the belt is OK).

fresh-clone: PASS @ 5e5e75ac4 (gates all PASS; belt ok)
sample seed: 5e439a0ce; read in full: B1811, B1812, B1814, B1815, B1816
gate controls: 47 registered failing-path tests; unregistered: none

## 3. Advancement

- **The tables:** LAW_MAP +4 rows; THEOREM_REGISTRY +6 rows.
  - The six include T-WALK-EXIT-LAW and T-ACCESSORY-WP-PRIMITIVE.
  - Two rows of the 2026-10-20 integration were stated PROVED against NEGATIVE arcs (B1672, B1673). They were corrected in
    place (P-484), and a lock now compares every registry row with its own arc's verdict (one more row scoped).
- **Nothing moved a physics row:** the structure positives of the window are identifications (B1815, B1816), and the
  negatives are kills.

## 4. Error-class recurrence

- **New class E93,** a proxy read as the quantity: main's B1807 draft, caught by its referee.
- **Instances:**
  - **E54 twice.** One is main's absence claim that "the record does not yet have a dynamics for τ", challenged by the
    owner and retracted (P-486: four τ-holding routes were on record).
  - **E37 once.**
  - **E9 once,** found by this review's reader: B1812 stated a closure wider than its computation.
  - **E11 twice:**
    - B1814 wrote "regenerated byte-identically" for a 60-row recompute;
    - B1811's "156" is a figure no committed script computes.
  - **E53 once:** THE_TOWERS, a living record, did not carry B1812. It does now.
- **A new class this review registers, E94: a lock that reads an output the repository ignores.** B1817's map and B1816's
  reader file matched `.gitignore`'s `*.jsonl` and were never committed. B1817's lock passed on main's machine only. Both
  were force-added at S263. The standing rule that would have caught it: a suite run on a fresh clone at every review
  (P-511, run here). The run found two more instances (B1602, B1671), and one of the same family: a lock that rewrote
  its tracked evidence from the machine's git remotes (B1426).
- **Two near-misses of the same family:**
  - a dated note that named an identification row's id in its earning cell, which B1266's union-find reads as a reduction
    (caught by the suite at S261);
  - harvest pins written with nine characters where the locks expect eight (caught at S263).

  Both were caught by locks; neither is a new class.

## 5. The provenance spot-sweep

- **Pretense:** 7 745 added lines scanned, 0 hits, 0 in public-facing files.
- **The window's new vocabulary** without a gloss: "refereed hostile", "data-free refereed", "hostile pass". All three are
  glossed in TERMINOLOGY.md by this landing.

## 6. The promotion sweep

None promoted. 0 of 19. B1816's identification of the accessory parameter is structure, not a value. THE FINAL ATTACK's
Step B is the window's only route to a promotion, and it is sealed first.

## 7. Protocol integrity

- **The window's two seals** (B1811, B1814): 13 of 13 hashes, sealed before results.
  - The reader checked each chain at its seal commit and at the head; ancestry holds.
  - The instruments are unchanged from seal to head.
  - B1814's later edits touch only FINDINGS.md.
- **"Not on every remote"** only because the mirror is unmounted (R73-1). The mirror's main is 2d6681208 (2026-10-24),
  67 commits behind.
- **Seals elsewhere:** the web seat's THE FINAL ACT'S BAR was checked against its seal's sha-256 at harvest. The unread
  rigid census is pinned by its hash in THE FINAL ATTACK § 5.

### Action items (Review 73)
- [x] R73-1: push the owner's mirror when the drive is reconnected (carried from R72-3, before it R71-8; owner: the owner, then cc) — declined from the review loop at Review 74, its third carry: the step is the owner's (P-547, the drive's access); main pushes the mirror the day it mounts, by standing rule
- [x] R73-2: main's review of the audit lane's analytic proofs, now four notes on P-396's rows (carried from R72-4, before it R71-9; owner: cc) — declined from the review loop at Review 74, its third carry: nothing on main rests on the proofs, and the review fires when the route yields a value (P-396, [PROCESS]); P-592's six packages decided at this review
- [x] R73-3: P-394 and P-398, main's plan's remaining steps (carried from R72-5, before it R71-10; P-397 advanced by B1817; owner: cc) — declined from the review loop at Review 74, its third carry: both are [LEAD] rows since S296 (ideas nothing rests on), read with every lead at this review (P-617)
- [>] R73-4: P-426–P-430 worked in the queue's order (carried from R72-6; owner: cc) — carried to Review 74 as R74-1
- [>] R73-5: P-417's remaining steps and P-421 (carried from R72-7; owner: cc) — carried to Review 74 as R74-2
- [x] R73-6: THE FINAL ATTACK in the owner's approved order — Step A's design note next; P-510's KIND_TABLE ruling before the seal (owner: cc) — RESOLVED: Step A NEGATIVE as a compression (B1823), Step B NOT FOUND under THE_FINAL_ACTS_BAR (B1825, S298), P-510 DONE
- [x] R73-7: the full suite on a fresh clone made a standing step of every review, carried by the review tool (P-511's run; owner: cc) — RESOLVED at Review 74: `review_tools.py --fresh-clone-suite <log>` (eight workers, the seat branches fetched), run at eb130f01f
- [>] R73-8: P-507 (the completeness lists classified) and P-512 (the quarter relation) (owner: cc) — P-512 DONE; P-507 carried to Review 74 as R74-3
- [>] R73-9: P-516 — the window's identifications declared in its verdict files, with a lock (owner: cc) — carried to Review 74 as R74-4
- [>] R73-10: P-517 — B1811's referee-stage numbers committed and locked (owner: cc) — carried to Review 74 as R74-5

**anchor-commit: `99d90d515`**

# Review 74 (2026-11-04) — the backlog read for leads, the candidate's confirmation one target short, the carry rule made to fire

38 commits since Review 73 (`99d90d515..eb130f01f`, all on the first-parent line, S264b–S298), two short of the block at
forty, and 12 arcs with a verdict (B1819–B1830). Run by main at the owner's "do the decadal". Mid-review the owner asked
whether relays and old rows handed to the review were being taken seriously — "they could contain game changing leads" — so
the review read every open relay, every SCHEDULED harvest row and every open lead in full, for load on main and for leads
nobody followed. The process arc is B1831; its readers' reports, scrubbed of local paths, are in its `verification/readers/`.

**What the window did:**
- **THE FINAL ATTACK ran to its end.** Step A is NEGATIVE as a compression (B1823). Step B's census was refined and
  certified (B1819–B1821, B1824), sealed and run: NOT FOUND under THE_FINAL_ACTS_BAR, NEGATIVE as the kill graph's category
  (B1825; its grade corrected at S298 from the web seat's review).
- **The frame's matter metric is CHOSEN** (B1822: H = I; the outputs move with H).
- **Foundations:** GENESIS v1.60 (a dictionary may be earned by prediction, B1828) and v1.61 (the two-level bar: a fixed
  screen makes a CANDIDATE, a held-out confirmation a result, B1829).
- **The record audited itself:** the framing ledger (B1827); the 53 looks re-graded into one candidate family, THE SIX ON
  THE STRIP, which fails the lepton–down relation D at about 3σ and rests on the small-cut end (S294–S297); the register
  typed and its debts ranked (B1830); 20 stale law-map rows corrected (S297); every seat harvested to its head (S298).
- **Still 0 of 19.**

## 1. The loop (Review 73's block)

- **The carry rule could not fire (E84, found by this review).** `carry-age` counted only the keys before an item's colon;
  since about Review 62 each carry is re-keyed with its lineage after the colon, so R71-8 → R72-3 → R73-1 read as carried
  once at every review. The counter now follows the lineage (`review_tools.action_loop`, a planted re-keyed control). R73-1,
  R73-2 and R73-3 were at their true third carry:
  - **R73-1 declined from the loop:** the step is the owner's (P-547); the mirror is pushed the day the drive mounts.
  - **R73-2 declined:** nothing on main rests on the audit lane's proofs; it fires when P-396 yields a value.
  - **R73-3 declined:** P-394 and P-398 are [LEAD] rows, read with every lead below.
- **R73-4 and R73-5 carried a second time** as R74-1 and R74-2 (P-421 is now debt 4).
- **R73-6 RESOLVED** (Step A, Step B, P-510). **R73-7 RESOLVED** (`--fresh-clone-suite`, run here). **R73-8:** P-512 DONE,
  P-507 carried as R74-3. **R73-9, R73-10** carried as R74-4, R74-5.

## 1b. The branch inventory and the seats

- 15 unmerged leaves, every one registered; every one on one remote only, because the owner's mirror is unmounted (P-547).
- **Three seats moved after S298's harvest** and were harvested here (rows 1544–1547; pins chat1 8ed19bbd, sm 886dc3a3,
  agyaudit d9a04edd), by a reader under P-585's firewall; main did not open the agy commit's subject, its relay's § 6.2–7 or
  the reader's sealed part.
  - **The web seat's THE STRONG ANGLE NEEDS A RULE** (re-run on main's tree): θ_Y moves under the frame's own relabellings,
    so it is defined only modulo 2π/N (N = 100 on slope 2/5); an invariant CP-odd rule pins θ̄ only on the mirror's fixed
    set, where J = 0. **Main's ruling: θ̄ is off P-585's held-out list** (an input of FR-FIB as typed; its θ_Y already
    stands at seven of the family's addresses on main's record). **Consequence (P-597): the candidate's level-2 card has
    one clean held-out target, one short of GAP1 v1.60's two.**
  - **The web seat's THE RELATIONS THE FRAME FORCES:** τ the only continuous input on a branch, f(d) = 2 (eight relations
    among the ten), reproduced with the seat's code; B1809's "m₂ ≡ 0 only at L = ∞" corrected by main's own check.
  - **The SM seat's W183,** sealed by commit order: RI-1 tested at τ = i, not earned (LOOK_LEDGER).
  - **The agy lane's d9a04edd7:** a second unsealed seat computation of a P-585 target, counted in m_V; P-524, P-233, P-384
    not paid.
- **Relays: all 84 OPEN rows read** (two readers; main checked every cited row and read the load-bearing ones at source):
  72 BANKED and 7 DECLINED with their evidence, 5 open with dated next actions. Five of main's relays of 2026-10-13 had
  been answered the next day (the SM seat's §74, row 1116) and sat OPEN 22 days (E53); a request to cc3 of 2026-08-10 had
  been answered in the relay file itself (`4ff7fc234`). P-549 DONE.
- **P-592 decided: the physical-bridge lane's six control packages are declined for admission.** None tests a result main
  relies on; main verified at source that three are vacuous or circular (a scalar Z; counts that encode their premises;
  "three" as one state under three fixed references).

## 2. The declared modulus

- **The window:** 38 commits, S264b–S298.
- **Read in full, drawn by the anchor's seed:** B1821, B1822, B1823, B1824, B1828, by a reader
  (`B1831/verification/readers/reader_READ_IN_FULL.md`); all hold, four with notes. Every re-run reproduced. Main
  verified each correction at source before applying it as a dated note:
  - **B1823:** "every computed n = 3 and n = 4 vacuum lies on a line" is false — four converged, isolated vacua at λv = 1.0
    sit off every mirror line (summary.txt); the NEGATIVE stands.
  - **B1821:** "confirmed on every direction and line" ran on 154 of 266 lines; two earlier rows recorded 22 of 26 groups,
    undisclosed.
  - **B1822:** "8 real parameters per field (2 under the diagonal SU(2))" mixes counts before and after the scale (1 after).
  - **B1824:** "three values of τ" matches no committed output (five and six are committed). **B1828** holds.
- **P-086's checklist, items (b)–(d), by a reader:** 13 of 18 verification claims confirmed, 36 of 36 DONE rows. Flagged and
  corrected: **two of main's own S298 claims had no instrument** — σ_b on the four order-8 lines and the LL pair. Both
  instruments are now committed (B1826 `verification/review74/`; main's runs identical to the reader's). The LL pair's
  "differs by order 10" was the wrong shape: 14–30 on three lines, a channel permutation on (1/3, 1/6). LAW_MAP's six rows
  grading the candidate through the exact-end failure now say it is the web seat's sealed look, not re-run on main (P-595).
- **The H = I scope** the web seat flagged on 2026-10-30 had no row and reached no arc: thirteen FR-FIB arcs and eleven
  law-map rows now carry it (P-594).
- **The locks:** a full suite on a fresh clone of eb130f01f, eight workers: 8 008 passed, 7 failed, 70 skipped.
  - Four fail on today's date: the stale relays and leads this review closes (B1626's lock, B1172's runner, two gate tests).
  - B805's two attachment locks (P-239, standing).
  - **One is S298's own: B1425's retraction-count lock** — S298 took RETRACTIONS from 64 to 67 rows and ran only the
    touched arcs' tests. Fixed: the paper's count and its generator (an erratum, S258's precedent), the lock's words.
  - Not certified: the seats' trees beyond the commits their rows name.

fresh-clone: PASS @ 41420ae14 (gates all PASS; belt ok) (the review's landing, before its anchor line)
fresh-clone suite: FAIL @ eb130f01f (8008 passed, 7 failed, 70 skipped; diagnosed above); and at the review's first landing 5ad939055: 8019 passed, 5 failed — B805's two (standing), the path-refs gate twice over (a reader's copy cited a file never created) and B1461's planted carry test, which showed this review's first lineage counter undercounting an item whose origin review is absent; both fixed in 41420ae14, whose gates and belt pass in a fresh clone
sample seed: 99d90d515; read in full: B1821, B1822, B1823, B1824, B1828
gate controls: 47 registered failing-path tests; unregistered: none

## 3. Advancement, and the leads read

- **The tables:** LAW_MAP +1 row (B1827's adjugate reading); the other 21 rows the tool counts were sharpened in place
  (S297) or scoped here. THEOREM_REGISTRY +0. Nothing moved up a strength class; several narrowed.
- **The backlog read in full (the owner's concern).** Three readers read all 276 SCHEDULED harvest rows from September;
  two read all 142 [LEAD] rows of the register and the 77 other open leads of OPEN_LEADS.
  - **No row derives an SM parameter or hides a suppressed positive.** About 146 of the 276 were handled by later arcs the
    rows never point to (the slice-D generator matched strings the harvest arcs did not write); about 94 bear no load and
    hold no lead. 39 register leads are stale — the work on record, the row never moved (L251/B1800 the named case).
  - **New rows:** debts P-602–P-610 (among them B298's "never 3" false as an implication, cited by B1496; B1195 PROVED with
    four failing cells; B1225's reproduction that only greps; W134 against C8), leads P-611–P-615; every proposed closure
    is listed for main to confirm one by one (P-616, P-617) — no lead was closed on a reader's word.
- **The leads that could change the direction, ranked by main from the readers' independent tops** (data-free first steps
  unless stated; none run yet):
  1. **What forces the corner-lifting reading** — the adjugate (L241, P-566, P-583, RI-1): both lead readers' first. W183
     tested RI-1 at τ = i only; the cell P-583 owes comes first.
  2. **A rule for the line class** — P-411/P-422 (gauging −I selects (2/5, odd/10)) and L233 (the channel norms as
     Kronecker-limit logs); either pays debt P-384, on which the candidate rests.
  3. **Re τ as a CP bit** — L151/P-328: at Re τ ∈ {0, ½} J vanishes exactly when CP fixes the line, leaving Im τ the one
     licensed anchor; never re-derived on main.
  4. **Can the candidate be confirmed at all?** P-611, the per-target information budget (cc3's B8072): from each held-out
     target's precision alone, the best p_V an exact hit could reach — before any target is spent; with P-597.
  5. **The honest count of free inputs** — P-612 (count the image of each choice, not the rows; codex's R031D) and L253's
     untried first computation (P-038).
  6. **The lepton factor behind D** — P-460: twist only the doublet legs, hours.
  7. **Where the towers meet** — P-613 (on the object's real data both routes into E₆ reach SO(10) and skip SU(5)) with
     P-614 (the discrete symmetry surviving 27 → SM; Dirac against Majorana).
  8. **P-487, the exclusion half** — never run; the only test that could falsify the frame on structure rather than fit.
  9. **P-058** — the audit lane's charged three on a double cover, unverified on main for three weeks.
  10. **P-373** — what fixes Im τ, after P-421.

## 4. Error-class recurrence

- **New class E95, exploration graded by seen data:** the S289–S290 scans kept points by functions of the graded four.
- **Instances:** E53 (S297's 20 law-map rows; five relays answered and left OPEN; L251's heading); E54 (S289–S295's
  seen-first misses); E9 ×4 (B1825's grade, P-555's "closed", B1826's finite-τ scope, main's S297 bracket); E14 (P-355's
  first ratio metric); **E84** (the carry rule that could not fire); **E52** ×2 (the review tool's seal and provenance
  misreadings, caught before any finding was written); E85 and E82 (Step B's duplicate check and void calibration legs,
  S279–S284); **E11** (main's own S298 "verified on main" without an instrument; P-619).
- **Near-misses again, caught by locks:** nine-character harvest pins (S298, a third time), raw pipes in harvest rows.
- **An operations incident without a class:** the machine panicked under the pre-seal jobs (S281); heavy jobs now run one
  at a time, sized against free disk (P-550).
- **The rules that would have caught them** are adopted in PRACTICES' "Review 74's practices" (identities before a census,
  P-563; the framing ledger kept, P-565; a filter is a look; carries by lineage; an answer reaches the relay ledger the day
  it is harvested; the pin moves with the rows, P-541, now a gate).

## 5. The provenance spot-sweep

- **Pretense:** 9 747 added lines, 0 hits. The tool's first run reported three — disclaimers ("Nothing here is externally
  verified") — because its scan lacked the gate's negation window; fixed (E52).
- **Vocabulary:** the tool named "step b's"; main swept the window's load-bearing words and glossed eight in TERMINOLOGY.md.

## 6. The promotion sweep

None promoted. 0 of 19. THE SIX ON THE STRIP is a CANDIDATE (level 1), and its confirmation is one held-out target short.

## 7. Protocol integrity

- **The window's two seals:** B1825, 57 of 57 hashes, sealed before results. B1823's table is staged (plan, disclosed
  changes, crash fix, final); every path's last hash matches but two, both accounted for (a rename, a path-redacted crash
  log); its plan and results landed in one commit — order by the table's timestamps only, data-free. The tool's first
  reading of both was wrong in three ways and is fixed (E52).
- **P-535 adjudicated** (the Lab's seal-order findings, main verifying every diff): no criterion, threshold or target
  changed after a seal in B496, B742, B749, B1486 or B1490 (its five lines lie outside C1–C4); dated notes on each and on
  the prose seals B1409, B1455; `# sealed at` lines on B742 and B749; B1670 removed from the "order unshown" class (its order
  shows on the kept referee branch). The class of 79 and the tools' defects are P-601.
- **"Not on every remote"** because the mirror is unmounted.

### Action items (Review 74)
- [x] R74-1: P-426–P-430 worked in the queue's order (carried from R73-4, before it R72-6; owner: cc) — declined from the review loop at its third carry: the five rows stay on the register, P-426, P-427 and P-430 as ranked debts, P-428 and P-429 as process rows
- [x] R74-2: P-417's remaining steps and P-421, now debt 4 (carried from R73-5, before it R72-7; owner: cc) — RESOLVED for P-421 (B1839 NEGATIVE, B1841 PROVED as sealed, a READING; P-421 DONE); P-417's remaining steps declined from the review loop at their third carry, carried by the row
- [>] R74-3: P-507, the completeness lists classified (carried from R73-8; owner: cc) — carried to Review 75 as R75-1
- [>] R74-4: P-516, the identifications declared, with a lock — three more instances in this sample (carried from R73-9; owner: cc) — carried to Review 75 as R75-2
- [>] R74-5: P-517, B1811's referee-stage numbers committed and locked (carried from R73-10; owner: cc) — carried to Review 75 as R75-3
- [x] R74-6: P-597 and P-611 — whether a second clean held-out target exists, and the per-target information budget, before any level-2 card is sealed (owner: cc; reported to the owner) — RESOLVED: the budget computed and adopted in GENESIS v1.62 with its power valve (B1843; P-611 DONE); r taken as the second target (P-665); the owner held both unspent (P-709); y_τ/y_b's cleanliness routes to P-574
- [x] R74-7: P-595 — main's rerun of the web seat's sealed exact-norm look (owner: cc) — RESOLVED: B1838 § 1 re-ran it on main's tree, every row identical, and B1839's C0 reproduces its E2 rows through main's own path to 8.2 × 10⁻¹²
- [>] R74-8: P-616 and P-617 — the backlog's and the leads' proposed closures, merges and retypes confirmed one by one (owner: cc) — carried to Review 75 as R75-4
- [>] R74-9: P-601 — the 79 'order unshown' as a list that may only shrink; the tools' order and ledger defects (owner: cc) — carried to Review 75 as R75-5
- [x] R74-10: the owner's choice among the ranked leads of § 3 for the next work (owner: the owner) — RESOLVED: the owner chose the end card (lead 10's P-421 first, B1839 and B1841), then the bang programme (P-694) and, on 2026-11-06, the goal of a process that places τ, the line and an energy scale

**anchor-commit: `41420ae14`**

# Review 75 (2026-11-06) — the end cards read and decomposed, the targets held, the bang programme opened, a process sought

60 commits since Review 74 (`41420ae14..f84f2bc88`, all on the first-parent line, S298–S305o), at the block: the owner
had waived it through 60 merges ("yes record the waiver until tomorrow"). The window has 10 arcs with a verdict
(B1832–B1843). Run by main at the owner's "Run it now". The process arc is B1844; its reader's report is in its
`verification/readers/`.

**What the window did:**
- **The end cards.**
  - B1839 is NEGATIVE: a free cut level fails the six's screen, r97.5 2.46 %.
  - B1841 is PROVED as sealed at the area-4 horocycle E4: r97.5 0.885 %; best row apex 162, (2/5, 4/5), (S̃, S, S),
    c 3.77.
  - Main's third opinion makes B1841 a READING (P-706). On the row's order-5 line the lepton spectrum is the down
    spectrum (B1728). The frame's quark four alone are not specific (9.2 % at E4). D_frame = c² = 14.23, against
    P-094's 10.58 ± 0.11.
  - **The owner held both held-out targets unspent (P-709).**
- **Foundations:**
  - GENESIS v1.62, the joint confirmation with its power valve (B1843), adopted before either look was read;
  - B1840, the principled ends;
  - B1842, the closure instruments (C-T a tautology, to fix).
- **The seats, harvested to their heads.**
  - SM §§ 351–353, each re-run identically. §353's bit balance: the menu must be reduced by principle.
  - The agy lane's Stages 12–20, through the mask. A determinant identity and B1728's converse were verified on main.
  - The owner moved cooperation toward the agy lane.
- **The bang programme opened** (P-694; docs/THE_BANG_PROGRAMME.md), and on 2026-11-06 the owner's goal: a process that
  places τ, the line and an energy scale.
  - B867's S3 is sharpened (B295: its cubic has no double well).
  - The Farey transition places nothing (P-713).
  - P-718: the line is the object's own level-5 eigenline. RL fixes exactly (1/5, 2/5) and (2/5, 4/5), and B1841's best
    line is one of them (post hoc).
  - P-717: a firewalled candidate excursion inherits it, rising toward τ* = ½ + (2 + √5/2)i.
- **THE COUNT adopted** (docs/THE_COUNT_2026-11-06.md).
- **Still 0 of 19.**

## 1. The loop (Review 74's block)

- **Two items at their third carry.**
  - R74-1 (P-426–P-430) is declined from the loop. The five rows stay on the register, ranked by type.
  - R74-2: its P-421 half is RESOLVED by B1839 and B1841; its P-417 half is declined to its row.
- **Three items resolved by the window.**
  - R74-6: the budget is in v1.62; r is the second target; both are held.
  - R74-7: B1838 § 1 re-ran the sealed look on main, and B1839's C0 reproduces it to 8.2 × 10⁻¹².
  - R74-10: the owner chose the end card, then the bang programme and the goal.
- **Five items carried a second time:** R74-3, R74-4, R74-5, R74-8 and R74-9, as R75-1 to R75-5. None was worked in a
  window spent on the end cards.

## 1b. The branch inventory and the seats

- **15 unmerged leaves, every one registered.** All are on one remote only, because the owner's mirror is unmounted (the
  backup push is owed when it mounts).
- **Every seat harvested to its head at S305k:** rows 1576–1582; pins sm 3ef85d83, audit bda89f04, agyaudit c5a584cd,
  chat1 006b6497.
- **Relays open:** outbound 13 (AUDIT_LANE 1, ALL_SEATS 1, SM 3, AGY 5, CHAT1 3), inbound 2 (CODEX 2).
- **The owner's seat rule (2026-11-05):** relays to the web and SM seats only for their expertise; cooperate with the agy
  lane more.
- **The Stage 16–18 held-out-class ranges** the S305f–S305i readers listed are now sealed by hash (145 → 160 ranges;
  none printed).

## 2. The declared modulus

- **The window:** 60 commits, S298–S305o.
- **Read in full, drawn by the anchor's seed.**
  - B1834, B1836 and B1838, by a reader (`B1844/verification/readers/reader_READ_IN_FULL.md`). All HOLD WITH NOTES, and
    no number was wrong when written. Main verified each note at source and applied it as a dated note:
    - **B1836's § 2** (the web seat's doublet index) was an unfilled placeholder while its verdict line said "verified".
      It is filled from harvest row 1557, and the re-run's uncommitted output is disclosed (E53).
    - **B1834's counts** moved after it was written; it now points to the live scoreboard.
    - **B1838's verdict line** named two "next" steps that are done.
  - B1839 and B1841, by main: every cell, control and read-out checked against look_run.txt and look.json. They hold;
    main's third opinion is in B1841's `verification/referee/`.
- **B1839's promised landing check, done here** (its PRE_RUN_NOTE: "the landing re-checks" the measured inputs'
  hashes): both data files equal compare.py's constants and are unchanged since B1637.
- **The locks:** a full suite on a fresh clone of f84f2bc88 at eight workers: 8 048 passed, 9 failed, 70 skipped.
  - **Four fail only because the review fires:** the two all-gates suites and B1461's two governance locks. They clear
    with this landing.
  - **Two are standing:** B805's two attachment locks (P-239).
  - **Three are the window's own, fixed here.**
    - B1834's two locks: S305j had written decimals into the scoreboard's text and moved its headline counts. The
      decimals are removed; the headline lock is updated with a dated comment.
    - The input-completeness lock: B1839 and B1841 were sealed without P-436's ledger. The ledger is filled by dated
      ADDENDUM_*_INPUT_COMPLETENESS.md files, and the lock reads a dated addendum only when it carries the heading (a
      planted control).
  - **A defect found by B1461's waiver lock:** a waiver line never expired, so "through 60 merges" would have covered
    every later window below 60. A waiver now covers only the window it was granted in: it is read only if dated on or
    after the last anchor (gates.py; a planted control).

fresh-clone: PASS @ 47d35d27e (gates all PASS; belt ok) (after the anchor line, the view refresh and the views; the review's landing is 264fa6d98)
fresh-clone suite: FAIL @ f84f2bc88 (8048 passed, 9 failed, 70 skipped; diagnosed above: four clear with this landing, two standing, three fixed here)
sample seed: 41420ae14; read in full: B1834, B1836, B1838, B1839, B1841
gate controls: 48 registered failing-path tests; unregistered: none

## 3. Advancement, and the leads

- **The tables:** LAW_MAP +13 rows, THEOREM_REGISTRY +5 (the window's arcs, the agy lane's verified identities, the
  web seat's Higgs-twist law). Nothing moved up a strength class.
- **The rulings, by the math:**
  - **P-707:** A06 merged into A07. Once the norm is exact the end is one choice, so frame A goes from 14 to 13 borrowed
    joints: a double count removed, not a choice earned.
  - **P-708:** the plan's order is adopted as revised by the window, and the six are retired as a decisive cell.
  - **P-611:** DONE.
  - **THE COUNT:** adopted.
- **The leads that could change the direction, ranked** (data-free first steps):
  1. **P-717's two remaining choices:** one excursion, and the read-out. P-455's period average, run on L⁵R(LR)^{5m}, comes
     first; it may wash the hierarchy toward the golden loop's.
  2. **The dimensionful no-go (B151, B660), re-audited at the owner's "Test the wall".** An absolute energy is impossible
     by units. Whether a dimensionless ratio of scales is also excluded is B151's scope, to be checked.
  3. **P-718's binary choice** (the eigenline's two points, after the hand), by a compatibility condition.
  4. **P-711:** the line stabilizers' S₄ images (the agy lane asked).
  5. **P-575:** a computed σ_th.
  6. **P-716:** the CP-odd source.

## 4. Error-class recurrence

- **E54, four times: seen-first misses in chat, a new shape.** Main told the owner that facts on record were new:
  - the level-4 covariance (B1736);
  - the order-5 lepton = down identity (B1728);
  - a structurally fixed y_τ/y_b (P-597);
  - B867's transition (B295).
  Each was corrected in the register and the relays the same evening. A practice now extends the sweep to chat.
- **E95: exploration graded by seen data.** Main compared P-717's τ* with the six's strip while reasoning. It is
  disclosed, and the candidate cannot be validated on the six.
- **E52: a control instrument wrong, self-caught.** P-717's approximant search over cyclic shifts omitted the
  S-conjugates and returned the golden apex. The continued-fraction formula caught it.
- **E53:** B1836's § 2 placeholder, and B1839's promised landing check skipped at S305j.
- **E84's shape again: a rule whose lifetime was never bounded.** The review waiver never expired. It is fixed in the gate
  with a planted control.
- **E11 / a gated rule not met:**
  - B1839 and B1841 were sealed without P-436's input-completeness ledger;
  - S305j wrote decimals into a no-value scoreboard.
  Both were caught only by the full suite, because the push gates do not run it.
- **No new class.** The rules are in PRACTICES, "Review 75's practices":
  - novelty swept in chat too;
  - the six retired as a decisive cell;
  - a pass decomposed before it is read as value evidence;
  - an orbit covered and checked twice;
  - a pre-run note's promise is a landing line.

## 5. The provenance spot-sweep

- **Pretense:** 4 657 added lines, 0 hits.
- **Vocabulary:** the tool named "ranges sealed", now glossed in TERMINOLOGY.md.

## 6. The promotion sweep

None promoted. 0 of 19.
- B1841 is a level-1 READING, and its confirmation is held by the owner.
- THE SIX ON THE STRIP stopped being a candidate (B1839's reading); the record's candidate is the six at B1841's row.
- Frame A borrows 13 joints.

## 7. Protocol integrity

- **The window's two seals:**
  - B1839: 16 of 17 hashes, sealed before results. The 17th is the web seat's E2 pin, whose provenance was corrected in
    the PRE_RUN_NOTE before the look. The sealed file's own hash, f4cb6a98…, was re-confirmed here from
    `git show 4aa66ca45`, and no cell is affected.
  - B1841: 21 of 21 hashes, sealed before results. Its PRE_RUN_NOTE fixed the joint reading before either look.
- **Both looks were committed unread before they were read.** Main's two paste exposures (P-679, P-703) and its
  post-hoc looks (B1841's quark four; P-717's strip comparison; P-347's 5-run apexes) are counted and disclosed.
- **"Not on every remote"** because the mirror is unmounted.

### Action items (Review 75)
- [x] R75-1: P-507, the completeness lists classified (carried from R74-3, before it R73-8; owner: cc) — declined from the review loop at its third carry: P-507 stays on the register as a [PROCESS] row with its first step (classify both lists against arc_data.py's classes); no window since Review 73 touched it
- [x] R75-2: P-516, the identifications declared, with a lock (carried from R74-4, before it R73-9; owner: cc) — declined from the review loop at its third carry: P-516 stays on the register for the older windows (B1806–B1823); Review 76's three arcs identify nothing, so declare none, correctly
- [x] R75-3: P-517, B1811's referee-stage numbers committed and locked (carried from R74-5, before it R73-10; owner: cc) — declined from the review loop at its third carry: P-517 stays on the register as a [DEBT] row with its decode-script step; B1811 was not built on in the window
- [>] R75-4: P-616 and P-617, the backlog's and the leads' proposed closures confirmed one by one (carried from R74-8; owner: cc) — carried to Review 76 as R76-1
- [>] R75-5: P-601, the 79 'order unshown' as a list that may only shrink (carried from R74-9; owner: cc) — carried to Review 76 as R76-2
- [x] R75-6: P-717's remaining choices — P-455's period average on L⁵R(LR)^{5m} first, data-free; then 'one excursion' derived or refuted (owner: cc) — RESOLVED: the period average was run (B1845 § 4: it washes the hierarchy out); 'one excursion' has a rationale, least action among rung-invisible departures (S305v), not a derivation; the read-out premise was narrowed by S306a, B1846 (no point is forced by the metric; its weight ranks the apex) and harvest row 1601
- [x] R75-7: the dimensionful no-go (B151, B660) re-audited at the owner's 'Test the wall' — its scope for dimensionless ratios of scales (owner: cc) — RESOLVED: P-719 (S305p) — an absolute energy cannot come from the object; B151 SHARPENED (a ratio needs a level), B660 SCOPED
- [>] R75-8: B1842's C-T tautology fixed before B1842 is used (owner: cc) — carried to Review 76 as R76-3 (not triggered in the window: B1847 uses B1842's module only for B1667's accessory parameter, not the Yukawa path C-T tests)
- [>] R75-9: P-718's binary choice and P-711's stabilizer images (the agy lane asked; main verifies) (owner: cc) — the P-718 half RESOLVED (both points occupied, by the 10 and the 5̄, P-725; a chiral pair, S305y); the P-711 half carried to Review 76 as R76-4

**anchor-commit: `264fa6d98`**

# Review 76 (2026-11-06) — the read-out and the metric: a clock without a point, the fibre's own shape, the scale's formula ruled

36 commits since Review 75 (`264fa6d98..d10b05652`, all on the first-parent line, S305p–S306d), past the due notice (30).
The window has 3 arcs with a verdict (B1845–B1847). Run by main at the owner's "lets do the decadal first right
moment", at a clean stop of P-727's tube. The process arc is B1848; its reader's report is in its
`verification/readers/`.

**What the window did:**
- **The scale wall tested** (S305p, P-719, R75-7).
  - An absolute energy cannot come from the object: its invariants carry no unit.
  - B151 is SHARPENED: a ratio needs a level. B660 is SCOPED.
- **The excursion and the line** (B1845; P-717, P-718).
  - Level 5 is the object's own.
  - RL fixes exactly the order-5 lines (1/5, 2/5) and (2/5, 4/5).
  - P-455's period average washes the hierarchy out, so the apex read-out is load-bearing.
- **The read-out, the level and the scale card.**
  - **P-720 negative:** the coupling's modular weight is exactly 1, so minimal Kähler localises nothing.
  - **P-721:** level 5 by minimality, and by the web seat's criterion K.
  - **P-722:** the scale card designed. R1 is derived given minimality; R3 merged into R2; R2 and R4 chosen; not sealable.
- **The pleated layers** (P-723, the S305u–S305z builds): each layer's τ. Three object-native readings at the run's
  middle disagree: apex 3.65, pleated 2.87, tetrahedron 2.58.
- **The owner's questions, each rowed:**
  - P-724, every choice at once;
  - P-725, both twins;
  - P-728, declared choices: the argument needs compression;
  - P-729, the bang: only its initial law, door C.
- **B1846, the metric's read-out.** Harmonic time is the metric's own clock.
  - **T1:** the energy is uniform in it.
  - **T2:** the volume weight has no atom.
  - So neither metric weight is a point. The metric's systole is a canonical point, at the tube; that is Review 76's
    reader's correction of B1846's "no point is forced".
  - The volume weight's hump sits exactly on the excursion's tube, the closed thread's apex. Two methods agree; m004 is
    flat; the hump dilutes like 1/k.
- **B1847, the level surface's own modulus, a fourth reading.**
  - m004's loop is forced and closes, 0.57 % above the golden Teichmüller apex.
  - The excursion's anti-apex reads ½ + 1.5904i, 16 % above the Teichmüller ½ + √(15/8)i.
  - The tube is owed.
- **Main's ruling on B1012** (the owner: "Main rules on B1012 first"). The single block and the full complex theory are
  pieces of one theory, and a premise chooses between them. R2's leading exponential is not the level-5 block: the
  Kashaev invariant is 46 + 2√5 against 5.03. **R2 stays CHOSEN.**
- **The seats harvested to their heads,** six times in the window: rows 1583–1604.
  - The web seat's scripts re-run identically.
  - The agy lane's Stages 21–29 read through the mask. Its identities were checked by hand or by SnapPy, and its
    overclaims typed.
- **Still 0 of 19.**

## 1. The loop (Review 75's block)

- **Three items at their third carry, declined from the review loop with their reasons.** Their rows stay on the
  register, typed [PROCESS] or [DEBT]:
  - **R75-1 (P-507), the completeness lists:** process debt that no physics in the window touched. The row keeps its
    first step.
  - **R75-2 (P-516), the identifications declared:** the window's three arcs declare none, correctly: they identify
    nothing. The row stays for the older windows.
  - **R75-3 (P-517), B1811's referee numbers locked:** a debt on an arc not built on in this window. The row keeps its
    decode-script step.
- **Three resolved.**
  - **R75-6:** P-455's period average was run (B1845 § 4: it washes out). "One excursion" now has a rationale, not a
    derivation: least action among rung-invisible departures (S305v). The read-out premise was narrowed by S306a, B1846
    and row 1601.
  - **R75-7:** the scale wall was tested (P-719, S305p).
  - **R75-9's P-718 half:** the line's binary choice dissolved. Both points are occupied, by the 10 and the 5̄ (P-725,
    S305z), and they form a chiral pair (S305y).
- **Carried:**
  - **R75-4** (P-616, P-617) and **R75-5** (P-601), each for the third time; the next review resolves or declines them.
  - **R75-8**, the C-T tautology. It is untouched, and not triggered by B1847: B1847 uses B1842's module only for B1667's
    accessory parameter, not for the Yukawa path the C-T control tests.
  - **R75-9's P-711 half.**

## 1b. The branch inventory and the seats

- **15 unmerged leaves, every one registered.** All are on one remote only, because the owner's mirror is unmounted
  (the backup push is owed).
- **Every seat harvested to its head at S306d:** rows 1597–1604; pins chat1 c609cf9a, agyaudit 4bbaa659. Every other
  live seat is at its pin; the 4 retired seats are archived by tag; the lane survey finds no unwatched branch.
- **Relays open:** outbound 15 (AUDIT_LANE 1, ALL_SEATS 1, SM 3, AGY 6, CHAT1 4), inbound 2 (CODEX 2).

## 2. The declared modulus

- **The window:** 36 commits, S305p–S306d.
- **Read in full, drawn by the anchor's seed:** B1845, B1846 and B1847, by a reader
  (`B1848/verification/readers/reader_READ_IN_FULL.md`). All three HOLD WITH NOTES. B1846 and B1847 are main's own arcs
  of this session, so the reader's independence is the point. Main verified every must-fix note at source and applied
  it as a dated note.
  - **B1846's T2 consequence was overstated, and this is the substantive one.**
    - The arc said "no point read-out is forced by the metric". T1 and T2 cover only volume-type measures.
    - The metric's systole, aaBa, is unique, and θ is constant along it to 1.7 × 10⁻¹¹. So its length measure is an
      atom at the tube's θ.
    - **Corrected:** the metric supplies both a canonical point (the systole) and a canonical weight (ρ), and on L⁶RLR
      both sit at the tube. Which one the read-out uses is the remaining choice; the location is not.
    - P-726, B1846's verdict, the LAW_MAP row and main's memory are corrected with dated notes.
  - **B1846's other slips:**
    - its verdict quoted the Rcut-10 hump (1.74 / 0.78) against the body's Rcut 12 (1.75 / 0.81);
    - "2.21 and then 2.07 per period" and "the tube stays at 0.185" cited a file without them. `tube_lengths.py` is now
      committed: steps 2.209, 2.065, 2.037, 2.031, 2.030; the tube 0.1852 from k = 2;
    - its "two collocation heights" lock compared two identical arrays. It now reads the run's |φ_Y − φ_0.9Y|.
  - **B1847's gaps:**
    - two deep-grid logs, a third m004 grid, `sphere_complete.py`'s output and the floor values were uncommitted;
    - a floor sentence contradicted itself.
    - All are committed or fixed now. The scripts that read a cache rebuild it from a clean checkout.
  - **B1845's arclength fraction:** 17 % (a 41-point sample) corrected to the exact 14.9 %.
- **The locks:** a full suite on a fresh clone of d10b05652 at six workers (two tube runs held the other two of the
  eight cores): 8 076 passed, 6 failed, 70 skipped.
  - **Two are standing:** B805's two attachment locks (P-239).
  - **Four are the window's own, fixed here.** In each, a gated rule was met only when the full suite ran (E11):
    - **B1847's verdict** carried `reach: member`, outside GENESIS § 6's schema. It is now `class`.
    - **B1846, a law-creating arc, was absent from P3's claim pool.** The pool is regenerated with B1213's script, its
      generator; B1210's older generator was tried first and reverted.
    - **B1264's census lock read Review 75's reader file,** whose "8 measured" counts the agy lane's measured-input
      joints. A dated note is added on that line.
    - **The early-record index page was stale** after R75-7 sharpened B151. It is regenerated.

fresh-clone: PASS @ d10b05652 (gates all PASS; belt ok); again PASS @ ec2f97a3d after the anchor line, the view refresh and the views (the review's landing is 1eb535ecd)
fresh-clone suite: FAIL @ d10b05652 (8076 passed, 6 failed, 70 skipped; diagnosed above: two standing, four fixed here)
sample seed: 264fa6d98; read in full: B1845, B1846, B1847
gate controls: 48 registered failing-path tests; unregistered: none

## 3. Advancement, and the leads

- **The tables.**
  - THEOREM_REGISTRY gained 2 rows in the window (B1846's T1 and T2).
  - LAW_MAP gained 0 in the window; the review adds B1846's two laws. T1 is a THEOREM. T2's atom part is a THEOREM, and
    its hump is a LAW on three members.
  - Nothing moved up a strength class.
- **The rulings, by the math:** B1012 (above). P-722's chosen steps itemise to five, six with the coupling's level.
- **The leads that could change the direction, ranked** (data-free first steps):
  1. **P-727's tube value, still open.**
     - On one grid (80 × 120 × 80) with the full group's χ = 0 faces, a preliminary Im τ ≈ 6.15 passed every check.
     - The convergence run (120 × 180 × 120) failed them: det E − 1 = −2.0 %, and Re τ = −0.06 against the forced 0.
     - **The preliminary is withdrawn.** The robust route is to mesh inside the full group's own Ford domain, whose face
       set is complete and volume-validated, with the sheets glued by its face pairings.
  2. **P-729, door C:** the initial law, the premise B1846 and the web seat's row 1597 leave missing. The design is
     drafted (audit/drafts/doorC/DESIGN.md); C5, the metric's own weight lifted to histories, comes first.
  3. **R2's form under the chiral premise:** the exact block or the asymptotic, decided by a rule written first (the
     ruling's open step).
  4. **P-716:** the agy lane's two-flank CP claim (Theorem 155), checked on main.
  5. **P-711:** the line stabilizers' images.

## 4. Error-class recurrence

- **E52, a control instrument wrong but self-caught, many times; every one caught by a check before any reading.**
  - In B1846: a loxodromic test that rejected complex traces with |tr| < 2; a Monte Carlo floor taken from about ten
    points; a generator check waiting on points that cannot exist; a shadowed variable that recorded the wrong tube θ
    while printing the right one.
  - In B1847: a circle-translate sign; a mesh with holes; a table reaching below the domain; a scan window on the wrong
    sheet; a fold met with a graph parametrization; incomplete faces at low heights.
- **E82's shape:** the loxodromic test is a criterion valid for real traces, applied to complex ones. It returned a
  wrong answer silently, and only the comparison with SnapPy's spectrum caught it.
- **E29, disclosed:** B1846's symmetry test's tolerance was replaced after a 0.0002 miss. The replacement is a χ² from
  the stated errors; it passes at 19.4 on 20 degrees of freedom on both members.
- **E93, found by the ruling:** P-722's R2 reads the leading asymptotic exp(N·Vol/2π) as the level-5 block's value,
  where it is off by a factor of 10.
- **E11, a gated rule not met, caught only by the full suite:** B1847 landed with `reach: member`, which GENESIS § 6's
  schema does not allow. The push gates do not run the schema test. It is fixed here: B1847's reach is now `class`.
- **No new class.** The rules are in PRACTICES, "Review 76's practices":
  - an instrument runs on a known answer before any reading;
  - a level surface is scanned for folds before it is read as a graph;
  - a grid that reaches below a domain's floor is checked on a control at the same settings;
  - an asymptotic used at small N is checked against the exact value there.

## 5. The provenance spot-sweep

- **Pretense:** 938 added lines, 0 hits.
- **Vocabulary:** no unglossed pairs.

## 6. The promotion sweep

None promoted. 0 of 19.

## 7. Protocol integrity

No seals in the window, so there is no hash to check. Held-out targets: none computed or compared, and the owner's hold
(P-709) stands.

### Action items (Review 76)
- [x] R76-1: P-616 and P-617, the backlog's and the leads' proposed closures confirmed one by one (carried from R75-4, before it R74-8; owner: cc) — RESOLVED: every proposal checked at its pointer with a quote (B1849, B1850); 24 of 73 lead closures and 216 of 240 backlog closures held, and the rest stay open with dated notes
- [x] R76-2: P-601, the 79 'order unshown' as a list that may only shrink (carried from R75-5, before it R74-9; owner: cc) — RESOLVED: the list frozen in docs/SEAL_ORDER_UNSHOWN.md and gated (`seal-order-unshown`, with a planted failing-path test)
- [x] R76-3: B1842's C-T tautology fixed before B1842's Yukawa path is used (carried from R75-8; owner: cc) — RESOLVED: the first C-T compared two calls the instrument reduces to identical inputs, and its claim was false; corrected, and every control holds on its first run (S306h)
- [x] R76-4: P-711, the line stabilizers' images (carried from R75-9's second half; owner: cc) — RESOLVED: the order-5 lines' level-4 stabilizer image is all of S₄, the order-10 lines' a D₄; locked by a B1845 test (S306h)
- [x] R76-5: P-727's tube value — the mesher inside the full group's own Ford domain (complete faces, sheets glued by its pairings, periods via the monodromy on H_1); the 80-grid's 6.15 withdrawn after the 120-grid failed its checks (owner: cc) — RESOLVED: Im τ(Σ₀) = 6.15 ± 0.15 at L⁶RLR (B1847 § 8), Re τ = 0 given a numerical identification (B1852), about 6.07 at k = 2 on main (B1854, its error corrected at Review 77)
- [x] R76-6: P-729, door C — the candidate initial laws stated in object terms, C5 first (owner: cc) — RESOLVED for its first step: C5 is a weight within one history, not a law; door C stays one declared choice, and P-729 stays on the register as a lead
- [x] R76-7: R2's form under the chiral premise — the exact level-5 block or the asymptotic, by a rule written first (the B1012 ruling's open step; owner: cc) — RESOLVED: the exact block, never the asymptotic (the design's note of 2026-11-06); three steps of the card stay chosen, and the first way of removing one failed (the web seat, row 1619)
- [x] R76-8: P-716 — the agy lane's Theorem 155 CP claim checked with main's own code (owner: cc) — RESOLVED: the claim fails on its own code, by the web seat's two readings (harvest row 1606); P-716 stays on the register as a lead

**anchor-commit: `1eb535ecd`**


# Review 77 (2026-11-10) — every lane harvested, one graph of the spine, and the mistake named: a thread taken for the weave

41 commits since Review 76 (`1eb535ecd..cf0c56079`, all on the first-parent line, S306f–S306n), past the firing count
(40): the push gate blocked, and the review ran before anything further was pushed. The window has 11 arcs with a
verdict (B1849–B1859). Run by main. The process arc is B1860; its reader's report is in its `verification/readers/`.

**What the window did:**
- **Review 76's eight items, all worked** (the owner: "lets do them"; § 1).
- **The tube's τ** (P-727; B1847 § 8, B1852, B1854).
  - Im τ(Σ₀) = 6.15 ± 0.15 at L⁶RLR, the limit of τ(s), from a mesh inside the full group's own Ford domain.
  - Re τ = 0 exactly, by topology: σ's two fixed fibres carry involutions of opposite class (B1852).
  - On main at k = 2: 6.070, with an error of about 0.02 (B1854, as corrected in § 2). The web seat's sealed limit,
    6.0653049 ± 0.0000574, has its arithmetic reproduced; its members beyond k = 2 are not recomputed (P-739).
- **The τ read-out rule** (S306m), ruled further at S306n: the reading and its framing are one counted choice, and four
  choices remain.
- **The explore seat registered, and its four tests verified on main's code** (B1853, B1855, B1856, B1857): the
  departure's depth under the charge premise; the charge law refuted where lcm(S) ≥ 12 and proved below; charge or
  symmetry at five, conditionally; the read-out by a state, on a chosen clock.
- **The chiral premise relocated** (B1851; the web seat): the knot reading's S³ is the object's own open-book closing;
  the scale card is not sealable (P-732).
- **The refetch** (S306n): three lanes harvested to their heads (rows 1618–1628; 107 relay names rowed).
  - **Main's apex error corrected** (P-751; the web seat's catch): L⁶RLR's Teichmüller apex is at Re 0, not Re ½.
  - **B1221's addendum corrected** (P-604): the kernel under rescaled charges is cyclic of order 6k. The agy lane's
    Theorem B, verified.
- **The owner's directive** (P-748): every seat's work is the project's; harvest all of it; then map exactly what is
  there, what is conditional, and where the bugs are.
- **The closure map** (B1858): one graph of the spine, every node pinned by a checked quote; eleven missing
  dependencies; every branch meets the hand.
- **The door set is {1, 4}** (B1859; GENESIS v1.63): a front-page claim corrected on every living page.
- **Weave or thread** (P-755): the owner names the thread taken for the weave as the programme's most repeated mistake.
  The map now labels every node and refuses a weave result that rests on a thread.
- **Still 0 of 19.**

## 1. The loop (Review 76's block)

- **All eight items resolved in the window.**
  - **R76-1** (P-616, P-617): every proposed closure checked at its pointer with a quote (B1849, B1850). Of the
    readers' proposals 24 of 73 lead closures held, and 216 of 240 backlog closures.
  - **R76-2** (P-601): the 79 sealed tests whose order git cannot show are a frozen list that may only shrink, gated
    (`seal-order-unshown`).
  - **R76-3:** B1842's C-T was a tautology and its claim false; it is corrected and every control now holds on its
    first run.
  - **R76-4** (P-711): the order-5 lines' level-4 stabilizer image is all of S₄; the order-10 lines' a D₄. Locked.
  - **R76-5** (P-727): the tube's value, above.
  - **R76-6** (P-729): door C's C5 is a weight within one history, not a law. Door C stays one declared choice; the row
    stays on the register as a lead.
  - **R76-7:** R2's form is the exact level-5 block, never the asymptotic. Three steps of the card stay chosen.
  - **R76-8** (P-716): the agy lane's Theorem 155 CP claim fails on its own code, by the web seat's two readings.
- **Nothing is carried.** Review 77's items are new (below).

## 1b. The branch inventory and the seats

- **16 unmerged leaves, every one registered.** All are on one remote only: the owner's mirror is unmounted, so the
  backup push is owed for the whole window.
- **Every seat harvested to its head at S306n:** rows 1618–1628; pins chat1 `195e8f1b`, agyaudit `5242c938`, audit
  `521e6f24`; the explore seat at `af81fb6e` and the SM seat at `47228ae8` had not moved.
- **The harvest's depth is uneven, and the register says so:** the web seat's items are verified; one of the agy lane's
  five theorems is verified in full and one in part (P-747); the physical lane's hand proofs are read at headline
  level and none is re-derived (P-749); its two sealed packets wait for main's review (P-746).
- **Relays open:** outbound 18 (AUDIT_LANE 1, ALL_SEATS 1, SM 3, AGY 6, CHAT1 5, PHYSICAL 2), inbound 2 (CODEX 2).


## 2. The declared modulus

- **The window:** 41 commits, S306f–S306n.
- **Read in full, drawn by the anchor's seed:** B1849, B1852, B1853, B1854 and B1858, by a reader
  (`B1860/verification/readers/reader_READ_IN_FULL.md`). All five HOLD WITH NOTES. Three are main's own arcs of the
  last four days and B1858 was written the day of the review, so the reader's independence is the point. Main verified
  every must-fix note at its source and applied it as a dated correction.
  - **B1854's error bar was not derived, and this is the substantive one for the tube.**
    - The arc wrote Im τ(Σ₀) = 6.070 ± 0.010 at k = 2. No computation in it gives 0.010.
    - Its own mirror pairs differ by 0.006 at k = 2 and 0.023 at k = 1, and the fit has one single-sided point.
    - **Corrected:** 6.070 with an error of about 0.02. Main's value is consistent with the seat's 6.08186; it does not
      "confirm it to ± 0.01".
  - **B1854's diagnosis of the k = 3 stop was wrong.** It named the mesher's χ(T₂) condition. The logs show an
    assertion with no message, and that condition's assertion carries one. The failing check is one of two unlabelled
    translation checks. The next worker is now pointed at the right place.
  - **B1858's "proved" mixed two things, and this is the substantive one for the map.**
    - Nine edges made a node graded DERIVED require a postulate or a choice.
    - **Corrected:** DERIVED means proved outright, and the builder refuses a DERIVED node that requires anything
      else. A theorem that the programme uses under a premise carries an `applies-under` edge.
    - The tube's real part is regraded CONDITIONAL: which fibre is the tube is fixed by numerics.
    - The Chern–Simons node is scoped to m004, as its own source scopes it.
    - Three weave labels were wrong by THE WEAVE's own test, and two hand-copied live counts were already stale.
  - **B1853's correction did not reach the lines it corrects.** B1855's note sat at the end; the ladder, the charge law
    and the verdict line now carry it where they stand.
  - **B1849 and B1852 hold.** The reader re-derived the apex's real part with its own code and agrees with the
    correction of P-751.
- **The locks:** a full suite on a fresh clone of cf0c56079 at eight workers: 8 125 passed, 7 failed, 70 skipped.
  - **Three are this review firing:** three locks read the `review-fires` gate, which blocks at 41 merges. They clear
    with the anchor line.
  - **Two are standing:** B805's two attachment locks (P-239).
  - **Two are the window's own, fixed here:**
    - **B1854's lock read three driver logs that the repository ignores** (`*.log`). It passed at home and failed on
      the fresh clone. This is E94 for the third time; B1671's three logs were the same at Review 73.
      - The logs are sealed as `*_run.txt`, and the lock now also counts the six stopped k = 3 points.
      - **The gate that should have caught it could not see it.** `tracked-deps` read only `tests/` and `scripts/`,
        and only paths from the repository's root. It now also reads every lock's paths relative to its own file,
        with a planted control (`tests/test_tracked_deps_locks.py`). Generators are left out on purpose: a script
        may keep an ignored cache, and a lock may not depend on one.
    - **P3's package manifest was one lock behind** (`tests/test_harvest_scheduled_counter.py`, which names B1303).
      Rebuilt.
- **The fresh-clone gates found a fault in the review tool itself.** `seal-order-unshown`, a gate added in this window
  (R76-2), reads B1670's order on its kept referee branch. The tool's fresh clone for the gates did not carry the
  published branches; its clone for the suite did. So the gate failed in that clone only. Both clones now carry them,
  as a clone of the published repository does.
- **Found the same day, building the closure programme on the map (B1861):** eight nodes of B1858 were graded
  CONDITIONAL and named no premise (six of the value frame's forced joints, the Z′ statement and one framing row).
  Each now carries an edge to what it is conditional on, taken from the scoreboard's own basis cell, and the map's
  builder refuses a conditional result with none.

fresh-clone: PASS @ adbd28ddc (gates all PASS; belt ok) (after the anchor line, the view refresh and the views; the review's landing is 10641a1b2). The review had fired, so no commit before the anchor line could pass `review-fires`, and this line was written in the commit after the run. A first run at adbd28ddc FAILED on one gate, `seal-order-unshown`: the tool's clone did not carry the published branches, where B1670's order is shown; the suite's clone already did. The tool now fetches them in both
fresh-clone suite: FAIL @ cf0c56079 (8125 passed, 7 failed, 70 skipped; diagnosed above: three clear with the anchor line, two standing, two fixed here)
sample seed: 1eb535ecd; read in full: B1849, B1852, B1853, B1854, B1858
gate controls: 49 registered failing-path tests; unregistered: none

## 3. Advancement, and the leads

- **The tables.** No law and no theorem was added in the window. Four LAW_MAP rows and one THEOREM_REGISTRY row were
  corrected (B1859). GENESIS moved to v1.63, a correction of fact with no status change.
- **Nothing moved up a strength class. One thing moved down:** the golden grammar's uniqueness, from "unique" to
  "unique among primitive grammars, and for the door together with a 2T quotient".
- **The rulings, by the math:**
  - the τ read-out rule's framing is the one counted choice, and four choices remain;
  - the door set is {1, 4};
  - put to the owner, not ruled: whether "upon its execution" (the move count) is the reading of the law (P-755).
- **What the window was, by its own labels.** Its seven science arcs (B1851–B1857) are thread results, each labelled
  so in its verdict file. They were worked under a weave question, what places τ (P-714). Not one weave result was
  banked in the window. The map shows the same at the scale of the record: what is banked about the weave is structure
  and negatives, and the root, the whole structural theorem and the value frame are read on one thread.
- **The leads that could change the direction, ranked** (data-free first steps):
  1. **P-756, what the executed weave makes deterministic.** Much of it is on the record already: under the move
     count the height's law is fixed, with a power-law tail (B1813), and the six read as a draw from it are consistent
     and not specific (B1814). What is not on the record is whether anything concentrates.
  2. **P-753, the register-to-field join.** A prediction is written before computing: the lanes' three modes are a
     doublet and a singlet under the moves, and the weave's triplet is the doublet's symmetric square.
  3. **P-749 (e), the paired current pole:** the lanes' sharpest statement of the hand, to be re-derived on main.
  4. **P-746:** main's review of the physical lane's two sealed packets.
  5. **P-747:** the agy lane's Theorems C, D and E, and the rest of P-318.

## 4. Error-class recurrence

- **A new class, named at the owner's word: E96, a thread taken for the weave.** Its mirror form is the flat average.
  Both supply the weight that "everything allowed happens" leaves open, without deriving it.
  - The window's seven science arcs are instances by their own labels.
  - The map's first build made a weave negative rest on the root's orientation; its new check refused the edge.
  - The τ read-out rule was written without the label.
- **E93, a proxy read as the quantity, twice:** B997 bounded the ambient group, not the one the grammar generates;
  B1221's addendum tabulated a grid of 72 points, not the circle.
- **E58, graded from a headline:** B1852 wrote the apex's real part from B1845's headline, which is about another
  family (P-751).
- **E53, a correction that did not reach the pages:** the m = 4 counterexample sat on the register for eighteen days.
  And, found by the reader in this review, B1855's correction did not reach B1853's own lines.
- **E94, a lock that reads an output the repository ignores, for the third time:** B1854's three driver logs, found
  by this review's fresh-clone suite. The gate is widened so that the class is caught at push and not at the next
  review (§ 2).
- **E52, instruments self-caught:** B1854's first driver; B1858's first count of borrowed joints; B1859's first grid.
- **Two found by the reader that fit no class exactly, each with its rule:**
  - an error bar with no derivation (B1854's ± 0.010; the nearest class is E31);
  - live counts copied by hand from a generated file, wrong within hours (B1858's page).
- **The rules are in PRACTICES, "Review 77's practices"** (eight items).

## 5. The provenance spot-sweep

- **Pretense:** 3 986 added lines, 0 hits in the tool's sweep. One hit was caught by the push gate during the window
  ("an external audit", in a new register row) and reworded before it was pushed.
- **Vocabulary:** the tool lists two word pairs new to the window's claims, "nothing compared" and "explore seat's".
  Neither is a term.

## 6. The promotion sweep

None promoted. 0 of 19.

## 7. Protocol integrity

- **No seals in the window,** so there is no hash to check.
- **Held-out targets:** none computed or compared; the owner's hold (P-709) stands.
- **The masked reading.** The agy lanes were read only through the sealed mask. For the physical lane's own hand
  proofs, which compute no measured value, main wrote a second mask at exactly the binding minimum (every decimal
  hidden everywhere; every digit hidden near a held-out target's name), and read one proof through it. The sealed
  mask's general trigger words had hidden the degrees and weights that the next derivation needs. The tool refuses
  the agy lanes' files. Disclosed here, on P-753, and to the owner.
- **A paste from the owner** carried the agy lane's unmasked text, with value-level statements about mixing
  magnitudes. They are not on the held-out lists. Main adopted none of them and compared none with anything.

### Action items (Review 77)
- [x] R77-1: P-756 with P-439 — whether anything concentrates under the executed weave: state first what would count (an atom, a stationary point of a function the moves fix, a unique maximiser of a rate function), then compute under the move count (owner: cc) — RESOLVED: under the move count no value of the modulus holds weight; the density only sharpens, holding no mass, at one symmetric point (B1868, the web seat's sealed card verified by main's own quadrature); P-756 answered
- [x] R77-2: P-753 — the register-to-field join banked as an arc: the weave's triplet as the symmetric square of the level-2 theta doublet, exactly, and which of the lanes' two coherent lifts the moves keep; the physical lane's review asked (owner: cc) — RESOLVED: the join banked as an arc (B1866): the weave's triplet is a character times the symmetric square of the level-2 doublet; the physical lane's review asked, received and reconciled (§ 6). Which sign, and whether that character is physical, stay open on P-753
- [>] R77-3: P-749 (e) — the lanes' paired current pole re-derived on main with main's own algebra (owner: cc) — carried to Review 78 as R78-6 (not worked in the window, which went to the audit and to the seats' sealed runs)
- [>] R77-4: P-746 — main's own review of the physical lane's two sealed packets: acceptance by the schema or a dated refusal (owner: cc) — carried to Review 78 as R78-7 (not worked in the window, which went to the audit and to the seats' sealed runs)
- [>] R77-5: P-747 and P-318's next item — the agy lane's Theorems C, D and E and its P-321 note verified on main or declined with a reason (owner: cc) — carried to Review 78 as R78-8 (not worked in the window, which went to the audit and to the seats' sealed runs)
- [>] R77-6: P-745 — the seven process arcs escalated at S306n, each resolved or declared open by design (owner: cc) — carried to Review 78 as R78-9 (not worked in the window, which went to the audit and to the seats' sealed runs)
- [x] R77-7: P-754 — the closure map rebuilt in the views step of every landing, with a lock that fails when the generated files lag their sources (owner: cc) — RESOLVED at Review 78: the gate `closure-generated` runs both builders at every push and compares each generated file with the committed one (`tests/test_closure_generated.py`); P-754 closed
- [>] R77-8: P-739 — the tube at k = 3: the mesher's two unlabelled translation checks given messages first, then the stop diagnosed (owner: cc) — carried to Review 78 as R78-10 (not worked in the window, which went to the audit and to the seats' sealed runs)

**anchor-commit: `10641a1b2`**

# Review 78 (2026-11-11) — the plan of all remaining work, an outside audit taken up finding by finding, and ten faults in main's own arcs found by two readers

33 commits since Review 77 (`10641a1b2..b28dceea8`, all on the first-parent line, S306o–S306p). The review fell due at the
twentieth commit and ran at the thirty-third; the push gate fires at 40. The window has 16 arcs with a verdict (B1861–B1876). Run by main. The process arc is B1877; its readers'
report is in its `verification/readers/`.

**What the window did:**
- **The closure programme (B1861).** One generated page holds all the remaining work: the 131 nodes of the closure map
  that still need a path, each in one of 43 packages, in an order the map's own edges check. The 38 inputs are typed,
  and each says how it could leave the budget: a route is named for 8, and none is built or proved.
- **An outside audit, taken up finding by finding** (the advisor seat; B1862–B1865, B1870, B1873, B1874).
  - Its 73 findings stand at 8 fixed, 14 partly fixed, 46 reproduced by main, 4 by a reader only and 1 open.
  - Three gates now read history, not the working tree: the log is append-only, a sealed file does not change, and a
    script that a seal hashed does not change.
  - Its planted violations, run on main: 6 of 21 are caught and 15 still pass (P-757).
- **The owner's rulings.**
  - Eleven relayed rulings confirmed to main, with main's opinion on each as the owner asked (P-758). Two were not
    confirmed. Four are asked once (P-771).
  - The law's reading is ruled (P-755): the law is what takes part; the move count is not adopted as the weight; the
    weight stays open as the object of the closed loop.
  - None of the eleven is yet carried into a governing document (P-767).
- **Eight results of the seats verified on main,** each data-free, with main's own code and none of the seat's:
  the register-to-field join (B1866); a bundle's symmetries read off its word, and the forcing ledger's facts (B1867);
  nothing holds weight under the move count (B1868); the principle as a selection rule picks the run of 6 only when
  level 5 is put in (B1869); one tick or two acts (B1871); "all allowed histories together" defined (B1872); a
  single state is not kept under composition (B1875); the four attacks on the principle's draft (B1876).
- **Still 0 of 19.**

## 1. The loop (Review 77's block)

- **Three of the eight items are resolved.**
  - **R77-1** (P-756): under the move count no value of the modulus holds weight (B1868). The density only sharpens,
    holding no mass, at one symmetric point.
  - **R77-2** (P-753): the join is banked as an arc (B1866). The weave's triplet is a character times the symmetric
    square of the level-2 doublet; the physical lane's review was asked, received and reconciled. Which sign, and
    whether that character is physical, stay open on the row.
  - **R77-7** (P-754): the closure map and the closure programme are compared with their builders at every push
    (`closure-generated`, added at this review). The gate caught a stale programme within minutes of landing in the
    working tree.
- **Five are carried, each for the first time:** R77-3 (the lanes' paired current pole), R77-4 (the physical lane's
  two sealed packets), R77-5 (the agy lane's Theorems C, D, E), R77-6 (the seven process arcs), R77-8 (the tube at
  k = 3). The window went to the audit and to the seats' sealed runs instead. They are restated below with new keys.

## 1b. The branch inventory and the seats

- **17 unmerged leaves, every one registered.** All are on one remote only: the owner's mirror is unmounted, so the
  backup push is owed for this window too.
- **Every seat is harvested to its head:** rows 1629–1670; pins chat1 `8718d467`, advisor `459dd72f`, audit
  `6ababf23`, agyaudit `da5c7125`. Harvest debt is zero on every seat.
- **The harvest's depth is still uneven.** The web seat's and the advisor seat's items are verified on main. Of the
  physical lane's hand proofs one is read in full and none is re-derived (P-749); its two sealed packets wait (P-746).
- **Relays open:** outbound 30 (AUDIT_LANE 1, ALL_SEATS 1, SM 3, AGY 8, CHAT1 8, PHYSICAL 4, ADVISOR 5), inbound 5
  (CODEX 2, CHAT1 2, ADVISOR 1). The two from the web seat are read at headline only and are owed a full reading
  (the weave's own action on the modulus; the content in weave form). They bear on the first lead below.

## 2. The declared modulus

- **The window:** 33 commits, S306o–S306p.
- **Read in full, drawn by the anchor's seed:** B1861, B1862, B1863, B1865 and B1872, by two readers
  (`B1877/verification/readers/reader_READ_IN_FULL.md`). All five are main's own arcs of the two days before the
  review. The readers ran no suite and returned the commands that decide each finding; main ran them.
  - **Verdicts:** B1862 FAILS. B1872 FAILS on one claim and one vacuous check. B1861, B1863 and B1865 HOLD WITH NOTES.
  - **Ten must-fix findings. Main checked each at its source and all ten are right.** Each is applied as a dated
    correction where the corrected line stands.
  - **B1862, the substantive one for the record.** The arc corrected eight faults an audit had found, most of them
    corrections that had not reached every page. Three of its own corrections did the same.
    - The lemma's "commuting" was put in B952's findings, and B1862 wrote that the sentence "stands in B952's findings
      only". It stood uncorrected in B952's verdict line, its results file and the requirements ledger.
    - B1856's verdict line still opened with the old form of the premise; the correction was a bracket at its end.
    - B854's scope was put in § 6 and not in the verdict block at the top of the same file.
    - All are carried. The premise's two cases are also carried to the four places the advisor seat's second re-audit
      had named, and to the register's row P-738, which main's own sweep found.
    - **The lock now checks the other half.** It reads the whole record for each old form and fails wherever one
      stands without its correction beside it, with a planted control.
  - **B1872, the substantive one for the mathematics.** Main had printed "every one of the 694 keeps the twin line as
    well: True" and banked it as a fact. The twin is twice the mark, so the statement holds by linearity and the
    check could not fail.
    - The count that can fail: of the positive words to 12 letters, 1 376 keep the eigenline as a set; 694 keep the
      mark and 682 carry it to its twin.
    - **That changes an answer.** Main had told the web seat that "one twin or both as the mark" is a convention.
      Which twin is a convention. One twin or both is not: the allowed subweave has index 12 or 6.
    - "Four histories that the charge reading allows" said more than the arc computed. Two are of that reading's
      word form and two are its mirror image. The index 12 stands.
  - **B1861:** four hand-copied counts in its findings were stale within a day (the bits, the items, the exits'
    split, the rulings), and one sentence presented six kinds as if they summed to 38. This is Review 77's practice 8,
    broken by the arc written on the day that practice was adopted. The findings now hold one line of live counts,
    and the lock compares it with the builder.
  - **B1865:** the title said seven violations caught where the arc's own note says six.
- **From the readers' optional notes, applied:**
  - The reader listed fourteen refusals of the programme's builder that no planted control could make fire. Main
    measured it on the commit before the review: of the builder's 72 refusals, 24 had never been issued by any test
    of its lock. All 77 fire now, and a new test runs every planting test with the builder recorded and fails if a
    refusal in the builder's source is never issued.
  - The stabiliser's index in B1872 was a printed constant. It is computed.
- **Recorded and carried to P-772:** two untested branches of the append-only gate, and a roll-up exception that
  checks less than its description says.
- **The locks:** a full suite on a fresh clone of b28dceea8 at eight workers: 8 266 passed, 2 failed, 70 skipped.
  - **Both failures are standing:** B805's two attachment locks (P-239). None is the window's.
  - **The suite did not find the window's faults; the readers did.** A lock that checks that a new wording is present
    passes while the old wording stands elsewhere, and a check that cannot fail passes by construction. Both kinds
    are now covered by locks that can fail (§ 4).

fresh-clone: PASS @ cc01f56b9 (gates all PASS; belt ok) (after the anchor line, the view refresh and the views; the review's landing is 38d2a36dc)
fresh-clone suite, the review's own commits: FAIL @ cc01f56b9 (4 failed, 8280 passed, 70 skipped): the two standing ones, and two that are this review's -- its own lock carried a literal local path prefix, which the suite's guard forbids in every script; spelt in pieces in the next commit
fresh-clone suite, the tip pushed with the review: FAIL @ 015be0cc7 (4 failed, 8296 passed, 70 skipped): the two standing ones, and two of the goal landing's (B1878) -- a lock that pins the claims page's line count, which its dated notes moved, and the paper manifest, rebuilt before its commit was published; both mended in the landing after (B1879's)
fresh-clone suite: FAIL @ b28dceea8 (2 failed, 8266 passed, 70 skipped, 7 warnings); failing: tests/test_b805_forcing.py::test_gaps_are_reported_not_hidden, tests/test_b805_forcing.py::test_graph_builds_and_separates_authored_edges_from_attachment (both standing, P-239; none from the window)
sample seed: 10641a1b2; read in full: B1861, B1862, B1863, B1865, B1872
gate controls: 52 registered failing-path tests; unregistered: none

## 3. Advancement, and the leads

- **The tables.** No law and no theorem was added. One LAW_MAP row was corrected in place (B952's lemma needs
  "commuting"). GENESIS moved to v1.64, a correction of a count in its own rule, with no status change.
- **Nothing moved up a strength class, and nothing moved down.**
- **Ruled by the owner in the window:** the law's reading (P-755).
- **Ruled by the owner at the review** (2026-11-11, to main, in a dialog; each question was put with main's
  recommendation and the owner chose it; the questions and answers are verbatim in the register):
  - the tick is an act (P-771);
  - the three sentences on the principle's wording are the owner's for main (P-771);
  - a ground is the act itself (P-774);
  - "the ledger must close" means that the whole agrees with itself (P-774).
  - **How the first stands with an earlier ruling is open, at the owner's word.** The foundation already holds the
    owner's ruling of 2026-10-08, "even ticks observed": the swap is part of the act and is not a symmetry of what
    is observed, so the observed weave is the two-act one, and there the three is chiral. Main did not put that
    ruling beside its question. It then wrote here that the mark is both twins and the allowed subweave the
    eigenline's stabiliser, which holds only if today's ruling replaces the earlier one. *Corrected the same day,
    before the push.* Asked how the two stand together, the owner answered: "After the computation". Both rulings
    stand side by side until main has computed the weave's theorems for the group with the exchange (P-769).
  - None is carried into a governing document by this review. That is the first action item.
- **Also decided by the owner at the review:** the outreach stays paused and the paper stays frozen (P-081, P-082,
  P-253). A second compliance note to the agy lane was approved (P-697), and was then not needed: read through the
  mask at the lane's head, the lane had already mended all three points. A short acknowledgement went instead.
- **What the window was, by its own labels.** Of its sixteen arcs seven are process (the programme, the audit's
  corrections, three gates, the planted violations, the backlog) and nine are verifications of seats' results. Main
  originated no science arc in the window. What was learned about the weave is mostly negative, and it narrows the
  field:
  - under the move count nothing holds weight (B1868);
  - the principle, read as a selection rule, selects what is put in (B1869);
  - "single" is one history's property and cannot define what is allowed (B1875);
  - the principle's draft fixes the acts and selects nothing after that (B1876).
  - **What is left standing as the open object is one thing: the weight,** or equivalently a read-out on the whole
    that the joint action itself defines.
- **The leads that could change the direction, ranked** (data-free first steps):
  1. **P-776, the read-out on the whole, stated before anything is computed.** At level 5 the allowed subweave is a
     classical congruence group, and its quotient is a curve the record already holds. A state of the whole is a
     function on that curve. The first step is a design: the operator, its ingredients, what symmetry alone forces,
     and what would count as failure. Which curve it is depends on how the two rulings on the tick stand together,
     which waits on a computation (P-769).
  2. **P-767:** the owner's rulings written into the foundation: the tick as an act, the ground as a postulate with
     its own number, the closed loop as a postulate with its falsifier, and "one outcome" as one orbit of the whole.
  3. **P-769's third debt:** the weave's theorems restated for the group with the exchange, at the levels where it
     doubles.
  4. **P-775:** prove that a departure's invariants settle by (5 + √21)/2 per golden period.
  5. **P-753's open half, P-749 (e), P-746, P-747:** carried from Review 77.

## 4. Error-class recurrence

- **No new class.** Three known classes recurred, each on main's own work.
- **E53, a correction that does not reach every page: three instances (#39–#41),** all in corrections made in answer
  to an audit of that very fault. One was found by the advisor seat's re-audit and two by this review's reader.
- **E27, a check that cannot fail: four instances and a runner.** Three were caught by main while writing. The
  fourth, B1872's twins, was banked and found by the reader. The gate runner itself printed a bare "ok" for every
  pass, so no gate's sentence reached the reader (found and mended in B1874).
- **E52, an instrument wrong while its verdict stood:** B1870 tested a script the audit's finding did not mean and
  wrote that the finding was partly wrong. Three more were self-caught before a reading.
- **Review 77's practice 8** (no hand-copied live counts) was broken by B1861 on the day it was adopted.
- **The pattern.** Every one of these was found by someone who had not written the arc: a seat's re-audit, a reader,
  or a lock that reads the whole record. Main's own re-reading found none of the four that were banked.
- **One more, at the review itself.** Main put a question to the owner on the tick without the owner's standing
  ruling on the same item beside it, and then over-read the answer (§ 3). The sweep that precedes any claim of
  absence precedes a question to the owner too.
- **The rules are in PRACTICES, "Review 78's practices"** (nine items; five are gated).

## 5. The provenance spot-sweep

- **Pretense:** 5 283 added lines scanned at the window's last landing, 0 hits in the tool's sweep.
- **Vocabulary:** the tool lists six word pairs new to the window's claims; none is a term. Main's own sweep of the
  window's arcs added thirteen glosses to TERMINOLOGY (history, ground, departure, the two readings, line and twin
  and eigenline, allowed subweave, apex and single, back-edge and closed loop, the tick as an act, planted violation,
  relayed sentence, settling rate).

## 6. The promotion sweep

None promoted. 0 of 19.

## 7. Protocol integrity

- **No seals by main in the window.** The seats sealed six cards. Main verified each after reading its result, with
  an independent method, and says so in each arc: the reading was not blind.
- **Held-out targets:** none computed or compared. The owner's hold (P-709) stands.
- **The masked reading.** The agy lanes were read only through the sealed mask. The physical lane's own review of the
  join was read through the second mask at the binding minimum (B1866 § 6).
- **Relayed sentences.** Seventeen sentences of the owner reached main through a seat. Main acts on those the owner
  has confirmed to main, eleven on 2026-11-10 and four at this review, and on no other (P-768).
- **Readers.** One multi-agent run, approved by the owner for the audit's backlog (B1870): eight readers returned
  commands and main ran every one before a state changed. This review's two readers worked the same way.
- **A harness fault that cost the owner two answers:** prompts typed during a long turn were not delivered until
  the turn ended. Main now reads the transcript's queue at every landing.
- **The mirror** is unmounted; the backup push is owed.

### Action items (Review 78)
- [x] R78-1: P-767 — the owner's rulings carried into the governing documents: the eleven of 2026-11-10 (the goal and the attribution gate first), the four confirmed and the two given directly on 2026-11-11 (the tick as an act; the wording; the ground as a postulate with its own number; the closed loop as a postulate with its falsifier and one outcome as one orbit), and the budget re-typed by what replaces the orientation and the selection criterion (owner: cc) — RESOLVED at Review 79: the goal and the attribution gates are in the governing documents (B1878) and the owner's statements of the two days are in the foundation, typed under the rule of 2026-11-11 (B1886, version 1.65; corrected in four sentences at 1.66, B1891). What the register row still owes, the count computed from each value's ancestry and the five untagged suppositions, is carried by the package for the count (WP-0.12) and by P-780
- [>] R78-2: P-772 — the rest of the second re-audit: the six arcs whose sealed scripts changed, read one by one; the seal's order; the seal patterns at any depth; the log's archives, with the append-only gate's untested branches (owner: cc) — carried to Review 79 as R79-1 (not worked in the window, which went to the sessions' pages, the digest and the audit's corrections)
- [>] R78-3: P-773 — the debts and the unearned identifications joined to the map, an alternative written for every bit and discrete choice, and one price: the certificate script the foundation cites repaired or retired (owner: cc) — carried to Review 79 as R79-2 (not worked in the window)
- [>] R78-4: P-757 — the planted violations that still pass, each closed by a committed planted test or declared open by design (owner: cc) — carried to Review 79 as R79-3 (the first patch series is landed, B1890; the second, third and fourth are delivered and not yet verified by main)
- [>] R78-5: P-776 — the read-out on the whole stated before anything is computed: the quotient for each reading of the mark, the operator and its ingredients, what symmetry forces, what would count as failure; the web seat's two relays on the weave's own action read in full first (owner: cc) — carried to Review 79 as R79-4 (the web seat's two relays are verified, B1881, and its sealed card on the golden state is delivered; the read-out is not yet stated)
- [>] R78-6: P-749 (e) — the lanes' paired current pole re-derived on main with main's own algebra (carried from R77-3; owner: cc) — carried to Review 79 as R79-5 (not worked in the window)
- [>] R78-7: P-746 — main's own review of the physical lane's two sealed packets: acceptance by the schema or a dated refusal (carried from R77-4; owner: cc) — carried to Review 79 as R79-6 (not worked in the window)
- [>] R78-8: P-747 and P-318's next item — the agy lane's Theorems C, D and E and its P-321 note verified on main or declined with a reason; the retraction row for 'the unique metallic grammar' (carried from R77-5; owner: cc) — carried to Review 79 as R79-7 (the web seat checked the agy lane's four theorems, by its account; not yet on main)
- [>] R78-9: P-745 — the seven process arcs escalated at S306n, each resolved or declared open by design (carried from R77-6; owner: cc) — carried to Review 79 as R79-8 (not worked in the window)
- [>] R78-10: P-739 — the tube at k = 3: the mesher's two unlabelled translation checks given messages first, then the stop diagnosed (carried from R77-8; owner: cc) — carried to Review 79 as R79-9 (not worked in the window)
- [>] R78-11: P-769 — the computation the owner asked for before deciding how 'the tick is an act' stands with 'even ticks observed': the weave's theorems restated for the group with the exchange, and the record's structures at the levels where the group doubles (owner: cc) — carried to Review 79 as R79-10 (the weave's theorems are restated for the group with the exchange, B1879, with ten faults found in that arc at this review and mended; the record's structures at the levels where the group doubles are still owed)

**anchor-commit: `38d2a36dc`**

# Review 79 (2026-11-12) — read in full by sessions that built none of it: 99 findings, all held; one reading misses most of what is there

*Main, with four readers. The window is `38d2a36dc` to `0dda7b472`, 49 commits. The evidence is the arc B1892
(`frontier/B1892_review_79_read_by_those_who_did_not_build_it/`): the table of every finding, the quotation check, the
planted suite's output. This review was run under the owner's ruling that its choices are settled by what best
protects the project's integrity (register row P-805): everything is read in full, by sessions that did not build
it; main answers every finding and closes nothing on a reader's word; the block was not waived further.*

## In one minute

- **99 findings on main's work of two days. Main reproduced each one, and all 99 held.** They are 88 distinct faults.
  Ten were found by two readers. In one arc one reader found ten faults and the other none.
- **Mended:** every fault that was main's to mend, with the old words kept. Eleven are in the enforcement package's
  files and go to its builder.
- **Main's gates catch 14 of 32 planted faults** on the reviewed commit. The full suite on a fresh clone failed 15
  tests, 12 of them main's own of this window.
- **Not done:** no reader was tested against planted faults; the review's block can still be switched off in two
  ways; what main mended in answer has been read by nobody but main.

## 1. The loop

Review 78's eleven items: one resolved, ten carried, each with its reason in that block.

- **Resolved:** R78-1. The owner's rulings are in the governing documents (B1878) and in the foundation (B1886).
- **Carried:** R78-2 to R78-11, as R79-1 to R79-10. Five of them were carried into Review 78 as well; this is their
  second carry.

## 1b. The branches

20 branches not merged, every one registered as a lane. Four moved in the window: the web seat's, the SM seat's, the
advisor seat's, and a new one, agy-002's, registered when it appeared. *[CORRECTED 2026-11-12 (Review 80; found by a reading on another family of model and reproduced by main): six, of five sessions. By the ledger's
pin rows at both ends of the window three lanes moved (the web seat's, the SM seat's, the advisor seat's) and three were
newly registered: two branches of agy-002 and one of agy-exp.]*

## 2. What this review read, and what it can certify

- **Read in full, by a session that did not build it:** the 13 arcs added in the window (B1878 to B1890); the
  window's difference on the 11 arcs whose verdict file changed and the 14 whose findings changed; the governing
  pages; main's own changes to its checkers, its gates' file and the listener. *[CORRECTED 2026-11-12 (Review 80; the
  web seat's note, main's recount by git; register row P-830): the readers' cards named fifteen of these 25. Ten were
  on no card (B731, B732, B733, B734, B942, B1028, B1030, B1067, B1222, B1643), and six more arcs changed in other files
  only and were looked at by nobody (B736, B779, B1858, B1867, B1870, B1873). The ten are read at Review 80.]*
- **By two sessions:** twelve of the thirteen added arcs (B1878 to B1888 and B1890), the two corrections main made
  on 2026-11-11, the governing pages and the instruments. The fourth reader delivered last, on the commit the others
  read; nothing of their findings had been pushed or written on a page.
- **By one only:** B1889. It describes every reader's work: two left it, and one read it but for the part on its own
  family's sessions, which no reader has read. And two of the fifteen changed arcs, whose notes concern the nulls of a
  comparison with measured values: their second reader left them under the firewall.
- **Recomputed by main:** every finding that rests on a number, from the arc's own outputs or by main's own code.
- **Not certified:** that nothing else is wrong in what was read. Two readers of one arc found, between them, eleven
  faults and none in common; two readers of another found ten and none.
- **Not read by anyone but main:** what main changed in answer to this review. It is the next window.
- **Locks:** every lock main touched was run; the long lock of the programme was run on the tree that is landed.
  The full suite on a fresh clone was run at `323f92327`.

fresh-clone: PASS @ 79509fa5a (gates all PASS; belt ok) (run after the entry and its views were committed; the review's landing is 84baf38fb. The tool clones a commit, so this line was written in the commit after the run, as at Review 78; the landing itself carried a line saying the run was not yet made)
fresh-clone suite: FAIL @ 323f92327 (15 failed, 8422 passed, 72 skipped): twelve were main's own of this window, eleven verdict files whose scope broke the schema and one ledger row, mended at f8b5e6769; one fails by construction while a waiver is live; two are standing (tests/test_b805_forcing.py, P-239). Run again at the head that carries this entry (R79-13)
fresh-clone suite, the head that carries this entry: FAIL @ 896cae025 (2 failed, 8454 passed, 73 skipped, 6 warnings); failing: tests/test_b805_forcing.py::test_gaps_are_reported_not_hidden, tests/test_b805_forcing.py::test_graph_builds_and_separates_authored_edges_from_attachment (both standing, P-239; none from the window). Written at the landing after the entry's
sample seed: none drawn. Every arc of the window was read in full, under register row P-805; the tool's draw from the anchor 38d2a36dc would have been B1880, B1881, B1885, B1887, B1890
gate controls: 53 registered failing-path tests; unregistered: none. A control is counted by its name: sixteen of the 53 do not depend on their gate's answer (register row P-808)

## 3. What moved

- **The law map gained three rows and the theorem registry one.** *[CORRECTED 2026-11-12 (Review 80; found by a reading on another family of model and reproduced by main): neither gained a row. The law map has 329 rows and the theorem registry 229 at both ends of the window; three rows of the one and one of the other were edited in place. The count came from a tool that counts added table lines and does not subtract removed ones.]* Two rows were scoped at this review: the index of
  the chiral three is stated for a unit that is uniform on the cusp's three lines.
- **The foundation is at version 1.66:** four sentences corrected, no item added, no status changed.
- **Nothing moved towards the goal.** 0 of 19; 1 of 43 packages done. The window went to how the record is kept and
  checked.
- **Not assessed here:** which row has been longest in one class. The readers' time went to the arcs.

## 4. Errors, by class

No new class entered the ledger in the window; two instances of known classes did. *[CORRECTED 2026-11-12 (Review 80; found by a reading on another family of model and reproduced by main): two rows of the ledger's table were edited in place, and twelve instances were added as a list at its end.]* The 88 faults of this review fall
into five kinds, which the arc's § 6 lists with examples:

| kind | the standing rule that should have caught it |
|---|---|
| a check that could not fail, or a lock weaker than its sentence | a lock is tested against a planted error before it is trusted. It was not done for main's own locks; three sessions did it this week and each lock caught about half |
| a statement wider than what was computed | the scope tag. It was written from memory in eleven verdict files with the wrong keys, and the test for it was not run |
| a number that differs from its source | quote numbers from the output. Where a lock now computes the page's numbers from the run, six such errors would have failed it |
| a label stronger than its evidence | the labels are four days old; the order of commits was not checked against a label before it was written |
| a correction that did not travel | sweep for the old form before a correction lands. Main skipped the sweep twice in this window, once within hours of being told of the first |

Two are candidates for a class of their own and are carried (R79-17): a reader of rows that drops what it cannot
parse, and a label stronger than its evidence.

## 5. Provenance

- **Phrases that pretend outside verification:** none in 6,647 added lines.
- **Papers:** not touched in the window, beyond a rebuilt manifest. *[CORRECTED 2026-11-12 (Review 80; found by a reading on another family of model and reproduced by main): three pages under the papers' folder changed in the window besides the manifest: the paper's list of claim candidates, and two pages of one candidate paper.]*
- **New words:** none that the terminology page lacks. The page gained the words for a session and for how a check is
  named.
- **The owner is not quoted:** checked by machine against main's private log. Of the lines added since his ruling,
  more than four thousand with this landing's, two share a run of five words with a message of his: a register row written before the ruling, and a sentence of
  the terminology page made of common words. No commit message shares any. Three quotations that stood in the working
  rules and one in the foundation, written the same day before the ruling, are now in plain words; the arcs keep
  theirs.

## 6. Promotions

None processed. The blocker is this review's own result: 88 faults in two days' work are being mended, and nothing
is promoted from a window in that state.

## 7. Protocol integrity

- **Seals:** one in the window, the card of B1882. Three hashes of three verify, and it was sealed before its
  results. Its seal is not on the mirror, which is unmounted; the backup push is owed.
- **Held-out targets:** none computed or compared. The owner's hold stands.
- **The masked reading:** the two agy sessions' files were read through the mask. Their quotations were checked by a
  script that reads the files; main did not.
- **The environment:** no variable of the project was set in any run. This matters because one of them makes the
  blocking gate read no landings (register row P-806).
- **This entry's anchor** is the commit the readers read. A sentence on this page naming another commit would move
  the count; no gate yet ties an anchor to an entry.
- **The instruments, tested against planted errors:** 14 of 32, by the advisor seat's suite, run by main.
- **The full suite on a fresh clone:** 15 failed, 8,422 passed, 72 skipped, at `323f92327`. It is run again at the
  head that carries this entry.
- **The block:** it fired at 40 landings. The owner waived it through 50 so that his rulings could reach the
  sessions. Main asked for no more, and landed nothing between its last message to the readers and this entry.

### Action items (Review 79)
- [>] R79-1: P-772 — the rest of the second re-audit: the six arcs whose sealed scripts changed, read one by one; the seal's order; the seal patterns at any depth; the log's archives, with the append-only gate's untested branches (carried from R78-2; owner: cc) — carried to Review 80 as R80-1 (its register row P-772 is QUEUED and carries no note of this window)
- [>] R79-2: P-773 — the debts and the unearned identifications joined to the map, an alternative written for every bit and discrete choice, and one price: the certificate script the foundation cites repaired or retired (carried from R78-3; owner: cc) — carried to Review 80 as R80-2 (its register row P-773 is QUEUED and carries no note of this window)
- [>] R79-3: P-757 with P-806 — the planted violations that still pass, 18 of 32 at this review, and the two ways to switch the review's block off: the second, third and fourth patch series of the enforcement package verified with main's unseen cases, read line by line and landed, with the eleven faults this review sent to its builder (carried from R78-4; owner: cc) — carried to Review 80 as R80-3 (the second and the third series are verified with main's unseen cases and landed, B1893 and B1896; the fourth is rehearsed and its landing waits for this entry; with the third the gates catch 24 of 32 planted cases (register row P-806))
- [>] R79-4: P-776 — the read-out on the whole stated before anything is computed: the quotient for each reading of the mark, the operator and its ingredients, what symmetry forces, what would count as failure; with main's own computation of the golden state's rank (P-783) (carried from R78-5; owner: cc) — carried to Review 80 as R80-4 (its register row P-776 is QUEUED and carries no note of this window)
- [>] R79-5: P-749 (e) — the lanes' paired current pole re-derived on main with main's own algebra (carried from R78-6, before it R77-3; owner: cc) — carried to Review 80 as R80-5 (its register row P-749 is QUEUED and carries no note of this window. This is its third carry)
- [>] R79-6: P-746 — main's own review of the physical lane's two sealed packets: acceptance by the schema or a dated refusal (carried from R78-7, before it R77-4; owner: cc) — carried to Review 80 as R80-6 (its register row P-746 is QUEUED and carries no note of this window. This is its third carry)
- [>] R79-7: P-747 and P-318's next item — the agy lane's Theorems C, D and E and its P-321 note verified on main or declined with a reason; the retraction row for 'the unique metallic grammar' (carried from R78-8, before it R77-5; owner: cc) — carried to Review 80 as R80-7 (the lane's builder has answered the web seat's two questions on Theorems A and C (harvest row 1719); nothing of it is verified on main yet (register row P-747). This is its third carry)
- [>] R79-8: P-745 — the seven process arcs escalated at S306n, each resolved or declared open by design (carried from R78-9, before it R77-6; owner: cc) — carried to Review 80 as R80-8 (its register row P-745 is QUEUED and carries no note of this window. This is its third carry)
- [>] R79-9: P-739 — the tube at k = 3: the mesher's two unlabelled translation checks given messages first, then the stop diagnosed (carried from R78-10, before it R77-8; owner: cc) — carried to Review 80 as R80-9 (its register row P-739 is QUEUED and carries no note of this window. This is its third carry)
- [>] R79-10: P-769 — the record's structures at the levels where the group doubles, and the table of the eight walls, for the group with the exchange (carried from R78-11; owner: cc) — carried to Review 80 as R80-10 (its register row P-769 is QUEUED and carries no note of this window: the table of the eight walls and three debts are still owed)
- [>] R79-11: P-814 — what main changed in answer to this review, read by sessions that did not make the changes; B1889's part on the agy family's sessions, read by a session of another family; the two changed arcs their second reader left under the firewall (owner: cc; source: B1892 § 5) — carried to Review 80 as R80-11 (what main changed in answer to Review 79 was read at its second round (B1894) and at this review; what main changed in answer to those two has been read by nobody but main; the changes in B1885 and B1887 were read only by the sessions that had found their faults (register row P-814))
- [>] R79-12: P-801 — the review's template, tools and trigger changed in an arc of their own: every arc of the window in the pool, the changed ones with it; reading by sessions that did not build it as the rule; findings as quotations checked by machine; catches and false alarms counted; the trigger counting work and not commits (owner: cc, with the advisor seat's read; source: docs/progress/THE_REVIEW_REVIEWED_2026-11-11.md) — carried to Review 80 as R80-12 (not done: the template, the tools and the trigger are as they were, and no reader was tested against planted faults at this review either (register rows P-801 and P-824))
- [>] R79-13: P-810 — the schema's test of the verdict files made a gate; the full suite on a fresh clone run at the head that carries this entry, and its result entered (owner: cc; source: B1892 § 7) — carried to Review 80 as R80-13 (the full suite was run on a fresh clone of the head that carried Review 79's entry: 2 failed, 8,454 passed, 73 skipped, both failures standing; the schema's test is still not a gate (register row P-810))
- [>] R79-14: P-804 — the lock on the knot group's level asks for the correction beside each statement (twenty units in twelve files), and reads the programme's page as a live one (owner: cc; source: the web seat's check) — carried to Review 80 as R80-14 (its register row P-804 is QUEUED and carries no note of this window)
- [>] R79-15: P-808 — what the advisor seat saw on main's pages: B1632's claim line leading with its correction; three tests that cannot fail; sixteen controls that do not depend on their gate (owner: cc) — carried to Review 80 as R80-15 (B1632's claim line leads with its correction since the third series' landing (B1896); the three tests go with register row P-820; the sixteen controls stand as they were (register row P-808))
- [>] R79-16: harvest rows 1707 to 1710, with P-803 — the sessions' deliveries of 2026-11-11 banked with main's own recomputation of what decides: the SM seat's thirty items, the web seat's checks of two bodies of work, agy-exp's three derivations, agy-002's fifteen unsaid inputs judged for the count (P-803) (owner: cc; source: harvest rows 1707 to 1710) — carried to Review 80 as R80-16 (its register row P-803 is QUEUED and carries no note of this window)
- [>] R79-17: P-811 — the error ledger: two candidate classes entered or declined with a reason, a reader of rows that drops what it cannot parse (B1889) and a label stronger than its evidence; and the locks of the window's arcs tested against planted errors, as the five corrections' were (owner: cc; source: B1892 § 6) — carried to Review 80 as R80-17 (the SM seat ran its planted errors again, 40 of 43 against the locks as mended, and the tripwire was made stricter (harvest row 1726; register row P-817); the locks of the window's own arcs and the two candidate classes are still owed (register row P-811))
- [>] R79-18: P-813 — what this review left unmended: a lock that reads manifold facts from a committed file (B1887); the status page's milestone rows, which overlap; the other quotations of the owner in the foundation, not counted (owner: cc; source: B1892's table) — carried to Review 80 as R80-18 (the owner's quotations on governing pages are put in plain words by his word of 2026-11-12 (register row P-825); one more thing not mended was added, the lookup of an arc whose number several folders share; the rest stands (register row P-813))

**anchor-commit: `0dda7b472`**

# Review 80 (2026-11-12) — the window after Review 79, read by four sessions that built none of it: 100 findings; main checked 80 in full and all 80 held; 17 were looked at by their reader alone; 41 wait to be built

*Main's review, with four readers. This entry was put together as a patch by the building session, from main's
answers, its table and its checks (register rows P-832 and P-833), and main lands it after its own check. The window
is `0dda7b472` to `c40446392`, 26 commits, read at `c40446392`. The evidence is the arc B1898
(`frontier/B1898_review_80_one_hundred_findings_and_what_main_checked/`): main's two tables of every finding, word
for word; its checks; a recount of every number in this entry; the planted suite's output. As at Review 79 (register
row P-805), everything was given to sessions that did not build it, and the block was not waived (P-824).*

*Where this entry says "not assessed", the form asks for a judgement that is main's and that main's folder does not
give. The session that put the entry together did not make it.*

## In one minute

- **100 findings** on main's work since Review 79, in four readers' files and one dated addition. Every quotation but
  the addition's two was found by machine at the commit read.
- **Main checked 80 of them in full, and all 80 held.** It checked 3 more in part. **17 have been looked at by nobody
  but their reader.** "Checked" is main's own check of a finding; it is not the protocol's "reproduced".
- **Mended:** main's mends for the first 43 are on main. 16 of the 43 are in the enforcement package's files and went
  whole to its builder. Of the other 57, 16 are mended or noted on main.
- **41 of the 57 wait to be built,** with five things owed from the first 43. They are the next series (R80-19).
- **Main's gates catch 24 of 37 planted faults** on the commit read.
- **Not done:** no reader was tested against planted faults. What main mended in answer to this review has been read
  by nobody but main. Five carried items are at their third carry and have no disposition (R80-21).

## 1. The loop

Review 79's eighteen items: none resolved, eighteen carried, each with its reason in that block. On main's register
every row they name is QUEUED.

- **Carried:** R79-1 to R79-18, as R80-1 to R80-18. For R79-1 to R79-4 and R79-10 this is the second carry. R79-11 to
  R79-18 were raised at Review 79.
- **At their third carry: R79-5 to R79-9,** raised at Review 77. By the rule of 2026-10-03 an item at its third carry
  is resolved, declined with its reason, or waived by the owner. None of the three is done here: each is main's or
  the owner's, and is left for the landing (R80-21). The gate on a carried item's age does not see these five. It
  reads the lines of the latest block that are marked as carried, and this block, like Review 79's, restates a
  carried item as an open one.

## 1b. The branches

21 branches not merged, every one registered as a lane (the review's tool, on the commit read). [CORRECTED 2026-11-12 at the landing, by main; found by a cold reading of this series on another family of model, and checked by main: 20. The tool was run on the commit read while main stood 12 commits ahead of it, and its 21 leaves count main itself (the tool's kept output, the line "main +12").] By the ledger's pin
rows at the two ends of the window, six lanes moved: the web seat's, the SM seat's, the advisor seat's, agy-002's,
agy-exp's and the physical lane's. None was newly registered.

## 2. What this review read, and what it can certify

- **What the four cards asked** (register row P-824; the cards SM-R80, W-R80, A2-R80 and X-R80 on the readers'
  pages): the 7 arcs added in the window (B1891 to B1897), each for two sessions that built none of it, one of main's
  family of model and one of another; the arcs main changed after the head the second round read, each for two
  sessions whose finding the change does not answer; the governing pages and ledgers; main's changes to its
  instruments; the two enforcement series as they landed. No session was given an arc that judges its own work.
- **What came back:** four files and one dated addition, 100 findings, each an exact quotation.
- **Not assessed in this entry:** which pieces were in fact read by two sessions, by one, or by none. The cards say
  what was asked. Main's folder holds no table of what each reader reports having read.
- **Checked by main:** 80 findings in full and 3 in part, by a recount from git or from the file, by a planted error
  of its own, by a computation of its own, or by reading the line. All held.
- **Not certified:** that nothing else is wrong in what was read. And 17 findings stand on their reader's word alone:
  eleven of the SM seat's, four of agy-exp's, and the web seat's two of its addition.
- **Not read by anyone but main:** what main changed in answer to this review. It is the next window (register row
  P-814).
- **Made again for this entry:** every check main kept. Most give the same bytes; what differs is in the arc's § 6.
  One plant of main's own passes the lock it was written against.
  [CORRECTED 2026-11-12 at the landing, by main; found first by a reading on another family of model, in its check of main's answers: THAT PLANT CHANGED NOTHING.
  Its pattern was written for the verdict line as it read before main's mend of the same day,
  so nothing was taken out and the lock was run on an unchanged arc. With the note in fact taken out, the lock fails.
  Row A14 stands; what was wrong is main's script, which does not ask that a plant change its file]

fresh-clone: PASS @ c40446392 (gates all PASS; belt ok) (the commit the readers read, run by the session that put this entry together, in a clone that holds every session's branch and no second remote. The tool clones a commit, so it cannot be run on the commit that carries this entry before that commit exists: that run is main's, at the landing, as at Reviews 78 and 79)
fresh-clone suite: NOT RUN by the review's tool on the commit that carries this entry: that commit does not exist until main lands the patch. What was run on the patch is in the builder's note with it; the run on the landed head is main's (R80-22)
sample seed: none drawn. Every arc of the window was given to two readers (register row P-824); the tool's draw from the anchor 0dda7b472 would have been B1891, B1893, B1894, B1895, B1896
gate controls: 53 registered failing-path tests; unregistered: none. A control is counted by its name: sixteen of the 53 do not depend on their gate's answer (register row P-808, which stands as it was)

## 3. What moved

- **The law map and the theorem registry have the rows they had:** 329 and 229 lines of their tables at both ends of
  the window, less the rules. In the law map 21 lines were added and 2 removed; in the registry one line was changed.
  The review's tool reports two rows and one "added": it counts added table lines.
- **The foundation:** 6 lines added and 4 removed. Its version 1.66 (B1891) landed in this window, with Review 79's
  entry.
- **Nothing moved towards the goal.** 0 of 19; 1 of 43 packages done, at both ends of the window.
- **Not assessed here:** which row has been longest in one class; whether any row's stated status exceeds its
  evidence.

## 4. Errors, by class

The error ledger was not changed in the window: no class and no instance entered it.

**Not assessed here:** the kinds the 100 findings fall into, and which standing rule should have caught each. The
two tables give each finding's place and what was found; a sorting is a judgement. Review 79's two candidates for a
class of their own are carried (R80-17).

## 5. Provenance

- **Phrases that pretend outside verification:** none in 2,704 added lines (the review's tool, on the window).
- **Papers:** three files changed in the window: the paper's list of claim candidates, and the two files of its
  verification package's manifest.
- **New words:** the terminology page was not changed in the window. The tool names one pair of words that stands
  in three of the window's claim lines and not on that page, the words of "found by machine". Not assessed: whether
  it needs an entry.
- **The owner is not quoted:** not checked by machine for this entry. Review 79's was checked against main's private
  log, which the session that put this entry together does not have. Nothing of his is quoted in this entry or in
  the arc's page. One of main's checks holds passages of the foundation that it is written to put into plain words;
  it stands in the arc as main wrote it.

## 6. Promotions

None processed. Not assessed: whether anything is to be promoted. At Review 79 the blocker was the state of the
window; 41 findings of this one wait to be mended.

## 7. Protocol integrity

- **Seals:** no list of hashed files was added in the window. The seal ledger gained eleven empty lines and no
  entry.
- **Held-out targets:** none computed or compared for this entry. Not assessed for the window.
- **The masked reading:** the two agy sessions' files were read through the mask. Their quotations were checked by
  scripts that read the files and print counts. The session that put this entry together opened neither file.
- **The environment:** no variable of the project was set in any run made for this entry.
- **This entry's anchor** is the commit the readers read. The 12 commits main made after it, up to its head at the
  handing over, and this entry's own landing are counted for the next review.
- **The instruments, tested against planted errors:** 24 of 37, by the enforcement package's suite, run by its
  builder on the commit read; its five controls are caught. A 38th case, written for the move of the old front
  pages, is not read there: its twin does not pass. At Review 79 it was 14 of 32; the suite has grown since.
- **The full suite on a fresh clone:** not run on the head that carries this entry, which is main's to run at the
  landing (R80-22). What was run on the patch is in the builder's note with it.
- **The block:** the count stood at 38 of 40 when the record-keeping was handed over (register row P-833). It was
  not waived. Main landed nothing in the meantime but what the review itself needed and the owner's word of the day
  (P-824).

### Action items (Review 80)
- [x] R80-1: P-772 — the rest of the second re-audit: the six arcs whose sealed scripts changed, read one by one; the seal's order; the seal patterns at any depth; the log's archives, with the append-only gate's untested branches (carried from R79-1, before it R78-2; owner: cc) [DECLINED at its third carry, with its reason: the work is P-772's, carried in the closure programme's package WP-0.7, where it is ordered; the review loop stops carrying it (Review 81)]
- [x] R80-2: P-773 — the debts and the unearned identifications joined to the map, an alternative written for every bit and discrete choice, and one price: the certificate script the foundation cites repaired or retired (carried from R79-2, before it R78-3; owner: cc) [DECLINED at its third carry, with its reason: P-773's, carried in the programme's WP-0.12 (Review 81)]
- [x] R80-3: P-757 with P-806 — the planted violations that still pass, 18 of 32 at Review 79, and the two ways to switch the review's block off: the second, third and fourth patch series of the enforcement package verified with main's unseen cases, read line by line and landed, with the eleven faults Review 79 sent to its builder (carried from R79-3, before it R78-4; owner: cc) [DECLINED at its third carry, with its reason: P-757 and P-806, carried in the programme's WP-0.7 (Review 81)]
- [x] R80-4: P-776 — the read-out on the whole stated before anything is computed: the quotient for each reading of the mark, the operator and its ingredients, what symmetry forces, what would count as failure; with main's own computation of the golden state's rank (P-783) (carried from R79-4, before it R78-5; owner: cc) [DECLINED at its third carry, with its reason: P-776 is on the closure map's read-out node and moved on 2026-11-13 (B1912: R3 met; B1913: the measure forced; its remaining reading is the weight's condition, by the owner's ruling of 2026-11-11, corrected the same day); the review loop stops carrying it (Review 81)]
- [x] R80-5: P-749 (e) — the lanes' paired current pole re-derived on main with main's own algebra (carried from R79-5, before it R78-6, before it R77-3; owner: cc) [RESOLVED by B1909 (the paired current pole, five steps on main's algebra) (Review 81)]
- [x] R80-6: P-746 — main's own review of the physical lane's two sealed packets: acceptance by the schema or a dated refusal (carried from R79-6, before it R78-7, before it R77-4; owner: cc) [RESOLVED by B1907 (the two packets refused as sealed, with what a reseal needs; P-746 DONE) (Review 81)]
- [x] R80-7: P-747 and P-318's next item — the agy lane's Theorems C, D and E and its P-321 note verified on main or declined with a reason; the retraction row for 'the unique metallic grammar' (carried from R79-7, before it R78-8, before it R77-5; owner: cc) [RESOLVED by B1910 with B1906 and B1859 (Theorems A, C and E and the P-321 note verified; D not computed while the hold stood; P-747 DONE); the retraction row for 'the unique metallic grammar' is in the index (Review 81)]
- [x] R80-8: P-745 — the seven process arcs escalated at S306n, each resolved or declared open by design (carried from R79-8, before it R78-9, before it R77-6; owner: cc) [DECLINED at its fourth carry, with its reason: P-745's remaining arcs are in the builder's card C11, which lands in the next window; the review loop stops carrying it (Review 81)]
- [x] R80-9: P-739 — the tube at k = 3: the mesher's two unlabelled translation checks given messages first, then the stop diagnosed (carried from R79-9, before it R78-10, before it R77-8; owner: cc) [RESOLVED by B1908 (the stop at k = 3 diagnosed; the value stays open under P-739) (Review 81)]
- [x] R80-10: P-769 — the record's structures at the levels where the group doubles, and the table of the eight walls, for the group with the exchange (carried from R79-10, before it R78-11; owner: cc) [DECLINED at its third carry, with its reason: P-769's remaining debts are in the programme's WP-1.4; its question on the tick was ruled on 2026-11-11 (P-771) (Review 81)]
- [>] R80-11: P-814 — what main changed in answer to Review 79, read by sessions that did not make the changes; B1889's part on the agy family's sessions, read by a session of another family; the two changed arcs their second reader left under the firewall (carried from R79-11; owner: cc; source: B1892 § 5) [carried to Review 81 as R81-1]
- [>] R80-12: P-801 — the review's template, tools and trigger changed in an arc of their own: every arc of the window in the pool, the changed ones with it; reading by sessions that did not build it as the rule; findings as quotations checked by machine; catches and false alarms counted; the trigger counting work and not commits (carried from R79-12; owner: cc, with the advisor seat's read; source: docs/progress/THE_REVIEW_REVIEWED_2026-11-11.md) [carried to Review 81 as R81-2]
- [>] R80-13: P-810 — the schema's test of the verdict files made a gate; the full suite on a fresh clone run at the head that carries the entry, and its result entered (carried from R79-13; owner: cc; source: B1892 § 7) [carried to Review 81 as R81-3]
- [>] R80-14: P-804 — the lock on the knot group's level asks for the correction beside each statement (twenty units in twelve files), and reads the programme's page as a live one (carried from R79-14; owner: cc; source: the web seat's check) [carried to Review 81 as R81-4]
- [>] R80-15: P-808 — what the advisor seat saw on main's pages: B1632's claim line leading with its correction; three tests that cannot fail; sixteen controls that do not depend on their gate (carried from R79-15; owner: cc) [carried to Review 81 as R81-5]
- [>] R80-16: harvest rows 1707 to 1710, with P-803 — the sessions' deliveries of 2026-11-11 banked with main's own recomputation of what decides: the SM seat's thirty items, the web seat's checks of two bodies of work, agy-exp's three derivations, agy-002's fifteen unsaid inputs judged for the count (P-803) (carried from R79-16; owner: cc; source: harvest rows 1707 to 1710) [carried to Review 81 as R81-6]
- [>] R80-17: P-811 — the error ledger: two candidate classes entered or declined with a reason, a reader of rows that drops what it cannot parse (B1889) and a label stronger than its evidence; and the locks of the window's arcs tested against planted errors, as the five corrections' were (carried from R79-17; owner: cc; source: B1892 § 6) [carried to Review 81 as R81-7]
- [>] R80-18: P-813 — what Review 79 left unmended: a lock that reads manifold facts from a committed file (B1887); the status page's milestone rows, which overlap; the other quotations of the owner in the foundation, not counted (carried from R79-18; owner: cc; source: B1892's table) [carried to Review 81 as R81-8]
- [>] R80-19: P-833 — the mends of Review 80 that are not made: the 41 findings that the table of the 57 gives as to build, 17 of which nobody but their reader has looked at and 3 of which main checked in part; and the five things owed from the first 43: the tripwire of B1862, nine asserts in scripts that end in a constant, 68 tests that read nothing outside themselves, eighteen rows in the enforcement package's own files, and the foundation's seven passages in plain words. Built as a patch series, read cold by a session that did not build it, and landed by main after its own check (owner: the builder, then cc; source: B1898, its two tables) [carried to Review 81 as R81-9]
- [x] R80-20: what was sent back to main with this entry: one plant of main's own that passes B1885's lock, where the answer to agy-002's finding 14 says the lock holds the note [ANSWERED 2026-11-12 at the landing: the plant changed nothing, and made properly it is caught; the answer stands; the script is to stop on a plant that changes nothing, in R80b]; a check that ends in an error, and a kept output whose script is not in the folder (the builder's rows); a recount whose output changes with the machine's zone and with what main's own repository holds (owner: cc; source: B1898 § 6) [ANSWERED at Review 80's landing (Review 81)]
- [x] R80-21: the five items at their third carry, R80-5 to R80-9: each resolved, declined with its reason, or waived by the owner, as the rule of 2026-10-03 asks; and the gate on a carried item's age made to read a carried item in the form this block and Review 79's write one (owner: cc and the owner; source: this entry, § 1) [RESOLVED: four of the five by the arcs above, R80-8 declined with its reason (Review 81)]
- [>] R80-22: P-824 — the full suite on a fresh clone of the head that carries this entry, run by the review's tool, and its result entered; the gates and the belt on a fresh clone of that head (owner: cc; source: this entry's core lines) [carried to Review 81 as R81-10]

**anchor-commit: `c40446392`**

# Review 81 (2026-11-13) — two readers, six planted faults: each caught the two numbers and missed every wording fault; twelve findings reproduced and mended

*Main's review. The window is `c40446392` to `0e637ea9e` (39 landings), read at `7d7ab1dfa` (the branch `review-81/read`:
the window's head with the waiver's line and six faults main planted, R80-12, P-824). The evidence is the arc B1916
(`frontier/B1916_review_81_two_readers_six_planted_faults_and_twelve_mends/`): the plants file, whose hash was published
at the opening; main's machine check of the readers' quotations; the recount behind one finding; its lock. The block was
waived by the owner through 60 merges (P-837, P-838).*

## In one minute

- **Two readers** that built none of it: the web seat (5 findings) and the SM seat (11). The other family of model did
  not read: first at the owner's word on their sessions' use, then at his word to move on; their reading goes to Review
  82 (R81-11).
- **The planted faults:** each reader caught 2 of 6, the same two, both numbers off their source. **Every wording fault
  was missed** (a stronger label, a wider claim, a check that cannot fail, a session as an authority). Lesson: R81-12.
- **Twelve real findings, every one reproduced by main and mended on main**, each marked in place (B1916 § 3). One
  found a fault in main's instrument, not only its words: B1873's check ran the foundation's price certificate from the
  wrong directory and lost its failure line; the lock now asks for the line.
- **The loop:** of Review 80's 22 items, 6 resolved (four by this window's arcs B1907 to B1910), 6 declined with their
  reasons at their third or fourth carry, 10 carried.

## 1. The loop

Resolved: R80-5 (B1909), R80-6 (B1907), R80-7 (B1910), R80-9 (B1908), R80-20, R80-21. Declined with their reasons, each
named on its line in Review 80's block: R80-1, R80-2, R80-3, R80-10 (each carried in a package of the closure
programme), R80-4 (P-776, which moved this window on its own node) and R80-8 (the builder's card). Carried: R80-11 to
R80-19 and R80-22, as R81-1 to R81-10.

## 2. What was read, and what it can certify

- **Read:** the window's arcs as the cards SM-R81 and W-R81 gave them (B1898 in full; the eighteen older arcs that
  changed, as differences; the governing pages and ledgers; main's instruments).
- **Quotations:** main's machine, at `7d7ab1dfa`: the web seat's 12 of 12 (one by hand, a quotation nested in a quoted
  table row), the SM seat's 23 of 24 (the miss a paraphrase in quotation marks in its reading notes, not a finding).
- **Not certified:** that nothing else is wrong; what main changed in answer has been read by nobody but main (Review
  82's window).

fresh-clone: PASS @ 017682bbe (gates all PASS; belt ok) (the review's tool, on main's head before this entry)
fresh-clone suite: NOT RUN on a fresh clone of the head that carries this entry (carried as R81-10); the full suite ran on main's working tree on 2026-11-13 at B1914's landing (8,231 passed, 71 skipped, 13 failed): four were the generated pages not yet folded in, which pass once they are; seven were main's own of 2026-11-12 and 2026-11-13, mended at 52e316645 with an eighth found by an earlier run; B805's two are older (P-239)
sample seed: c40446392; to be read in full (seeded by the anchor): B1898, B1907, B1909, B1911, B1914 (B1898 was read in full; the other four landed after the window and are Review 82's)
gate controls: 53 registered failing-path tests; unregistered: none

## 3. What moved in the window

The window's 39 landings carried Review 80's entry (B1898), its mends and the builder's series parts 1 and 2; the
mathematics of this window's later days (B1906 to B1916) landed after the window's head and is Review 82's.

### Action items (Review 81)
- [>] R81-1: P-814 — what main changed in answer to Review 79, read by sessions that did not make the changes; B1889's part on the agy family's sessions, read by a session of another family; the two changed arcs their second reader left under the firewall (carried from R80-11, before it R79-11; owner: cc; source: B1892 § 5)
- [>] R81-2: P-801 — the review's template, tools and trigger changed in an arc of their own: every arc of the window in the pool, the changed ones with it; reading by sessions that did not build it as the rule; findings as quotations checked by machine; catches and false alarms counted; the trigger counting work and not commits (carried from R80-12, before it R79-12; owner: cc, with the advisor seat's read; source: docs/progress/THE_REVIEW_REVIEWED_2026-11-11.md)
- [>] R81-3: P-810 — the schema's test of the verdict files made a gate; the full suite on a fresh clone run at the head that carries the entry, and its result entered (carried from R80-13, before it R79-13; owner: cc; source: B1892 § 7)
- [>] R81-4: P-804 — the lock on the knot group's level asks for the correction beside each statement (twenty units in twelve files), and reads the programme's page as a live one (carried from R80-14, before it R79-14; owner: cc; source: the web seat's check)
- [>] R81-5: P-808 — what the advisor seat saw on main's pages: B1632's claim line leading with its correction; three tests that cannot fail; sixteen controls that do not depend on their gate (carried from R80-15, before it R79-15; owner: cc)
- [>] R81-6: harvest rows 1707 to 1710, with P-803 — the sessions' deliveries of 2026-11-11 banked with main's own recomputation of what decides: the SM seat's thirty items, the web seat's checks of two bodies of work, agy-exp's three derivations, agy-002's fifteen unsaid inputs judged for the count (P-803) (carried from R80-16, before it R79-16; owner: cc; source: harvest rows 1707 to 1710)
- [>] R81-7: P-811 — the error ledger: two candidate classes entered or declined with a reason, a reader of rows that drops what it cannot parse (B1889) and a label stronger than its evidence; and the locks of the window's arcs tested against planted errors, as the five corrections' were (carried from R80-17, before it R79-17; owner: cc; source: B1892 § 6)
- [>] R81-8: P-813 — what Review 79 left unmended: a lock that reads manifold facts from a committed file (B1887); the status page's milestone rows, which overlap; the other quotations of the owner in the foundation, not counted (carried from R80-18, before it R79-18; owner: cc; source: B1892's table)
- [>] R81-9: P-833 — the mends of Review 80 that are not made: the 41 findings that the table of the 57 gives as to build, 17 of which nobody but their reader has looked at and 3 of which main checked in part; and the five things owed from the first 43: the tripwire of B1862, nine asserts in scripts that end in a constant, 68 tests that read nothing outside themselves, eighteen rows in the enforcement package's own files, and the foundation's seven passages in plain words. Built as a patch series, read cold by a session that did not build it, and landed by main after its own check (owner: the builder, then cc; source: B1898, its two tables) (carried from R80-19)
- [>] R81-10: P-824 — the full suite on a fresh clone of the head that carries this entry, run by the review's tool, and its result entered; the gates and the belt on a fresh clone of that head (owner: cc; source: this entry's core lines) (carried from R80-22)
- [x] R81-11: the other family's reading of Review 81's window (agy-002, agy-exp), moved by the owner's word to Review 82's window, with the wording plants that both readers here missed set again (owner: cc)
- [x] R81-12: the cards ask every changed sentence to be held against its evidence and a lock's new tests to be read line by line (both readers caught only the numbers among six plants) (owner: cc)
- [x] R81-13: the owner's word of 2026-11-13 carried out: his hold on the targets is lifted; every value once held is computed and committed before it is set beside a measured number, and nothing is adjusted after (owner: cc)
- [x] R81-14: the branch review-81/read removed once Review 82's reading commit replaces it (owner: cc)

**anchor-commit: `0e637ea9e`**

## Review 82 (entered 2026-11-14; B1931)

## In one minute
- **The readers:** two (agy-exp, agy-002). Each caught 5 of the 5 plants it could reach. The sixth sat in lines both
  were bound to skip, which was main's placement error.
- **The findings:** 15 and 28. The first reader's are mended in this entry; the second's new ones are R82-1.
- **The quotations:** every one main's check could parse is exact.

### Action items (Review 82)
- [>] R82-1: agy-002's new findings, as B1931 lists them, built by the building session and checked by main (owner: cld-advisor, main)
- [>] R82-2: the 21 older verdict lines (B1814 to B1908) that name a session in their claim, re-worded with the credit in cites_seat (owner: cld-advisor)
- [>] R82-3: the full suite on a fresh clone of the head that carries this entry, and its result entered (owner: cc)
- [>] R82-4: a plant is never placed inside a reader's recused lines (owner: cc)
- [>] R82-5: review-82/read removed once Review 83's reading commit replaces it (owner: cc)
- [>] R81-1: P-814 — what main changed in answer to Review 79, read by sessions that did not make the changes; B1889's part on the agy family's sessions, read by a session of another family; the two changed arcs their second reader left under the firewall (carried from R80-11, before it R79-11; owner: cc; source: B1892 § 5) [carried a second time, 2026-11-14]
- [>] R81-2: P-801 — the review's template, tools and trigger changed in an arc of their own: every arc of the window in the pool, the changed ones with it; reading by sessions that did not build it as the rule; findings as quotations checked by machine; catches and false alarms counted; the trigger counting work and not commits (carried from R80-12, before it R79-12; owner: cc, with the advisor seat's read; source: docs/progress/THE_REVIEW_REVIEWED_2026-11-11.md) [carried a second time, 2026-11-14]
- [>] R81-3: P-810 — the schema's test of the verdict files made a gate; the full suite on a fresh clone run at the head that carries the entry, and its result entered (carried from R80-13, before it R79-13; owner: cc; source: B1892 § 7) [carried a second time, 2026-11-14]
- [>] R81-4: P-804 — the lock on the knot group's level asks for the correction beside each statement (twenty units in twelve files), and reads the programme's page as a live one (carried from R80-14, before it R79-14; owner: cc; source: the web seat's check) [carried a second time, 2026-11-14]
- [>] R81-5: P-808 — what the advisor seat saw on main's pages: B1632's claim line leading with its correction; three tests that cannot fail; sixteen controls that do not depend on their gate (carried from R80-15, before it R79-15; owner: cc) [carried a second time, 2026-11-14]
- [>] R81-6: harvest rows 1707 to 1710, with P-803 — the sessions' deliveries of 2026-11-11 banked with main's own recomputation of what decides: the SM seat's thirty items, the web seat's checks of two bodies of work, agy-exp's three derivations, agy-002's fifteen unsaid inputs judged for the count (P-803) (carried from R80-16, before it R79-16; owner: cc; source: harvest rows 1707 to 1710) [carried a second time, 2026-11-14]
- [>] R81-7: P-811 — the error ledger: two candidate classes entered or declined with a reason, a reader of rows that drops what it cannot parse (B1889) and a label stronger than its evidence; and the locks of the window's arcs tested against planted errors, as the five corrections' were (carried from R80-17, before it R79-17; owner: cc; source: B1892 § 6) [carried a second time, 2026-11-14]
- [>] R81-8: P-813 — what Review 79 left unmended: a lock that reads manifold facts from a committed file (B1887); the status page's milestone rows, which overlap; the other quotations of the owner in the foundation, not counted (carried from R80-18, before it R79-18; owner: cc; source: B1892's table) [carried a second time, 2026-11-14]
- [>] R81-9: P-833 — the mends of Review 80 that are not made: the 41 findings that the table of the 57 gives as to build, 17 of which nobody but their reader has looked at and 3 of which main checked in part; and the five things owed from the first 43: the tripwire of B1862, nine asserts in scripts that end in a constant, 68 tests that read nothing outside themselves, eighteen rows in the enforcement package's own files, and the foundation's seven passages in plain words. Built as a patch series, read cold by a session that did not build it, and landed by main after its own check (owner: the builder, then cc; source: B1898, its two tables) (carried from R80-19) [carried a second time, 2026-11-14]
- [>] R81-10: P-824 — the full suite on a fresh clone of the head that carries this entry, run by the review's tool, and its result entered; the gates and the belt on a fresh clone of that head (owner: cc; source: this entry's core lines) (carried from R80-22) [carried a second time, 2026-11-14]

**anchor-commit: `73e71e277`**

## Review 83 (entered 2026-11-17; B1950)

## In one minute
- **The readers:** two sessions of the other model family, agy-exp and agy-002. Each caught 6 of the 6 plants.
- **The findings:** 20 and 31. Eight groups are mended in this entry on main's own recomputation, among them four errors
  in main's mathematics (RL's fixed line; SE1 and m003; B1941's reversal near τ = i; B1935's signed action). The rest
  are R83-1.
- **The quotations:** every one main's check could parse is exact (20 of 20 and 28 of 28).

### Action items (Review 83)
- [>] R83-1: the readers' other findings, as B1950 lists them (numbers off their source; locks that cannot fail or that omit claims; stale statuses and travel), built and each checked by main (owner: cld-advisor when resumed, else cc)
- [>] R83-2: a print or a sample in a verifying script never hides a case: every case enumerated is printed and held, and a sampler reports what it rejected (owner: cc; from B1943's gated print and B1941's rejected draws)
- [>] R83-3: the full suite on a fresh clone of the head that carries this entry, and its result entered (owner: cc)
- [>] R83-4: review-83/read and review-82/read removed once Review 84's reading commit replaces them (owner: cc)
- [>] R82-1: agy-002's new findings, as B1931 lists them, built by the building session and checked by main (owner: cld-advisor, main) [carried at Review 83, 2026-11-17]
- [>] R82-2: the 21 older verdict lines (B1814 to B1908) that name a session in their claim, re-worded with the credit in cites_seat (owner: cld-advisor) [carried at Review 83, 2026-11-17]
- [>] R82-3: the full suite on a fresh clone of the head that carries this entry, and its result entered (owner: cc) [carried at Review 83, 2026-11-17]
- [x] R82-4: a plant is never placed inside a reader's recused lines (owner: cc) [carried at Review 83, 2026-11-17] [resolved at Review 84, 2026-11-18: its seven plants sat in lines every reader had to read, and no reader had recused lines (B1958)]
- [>] R82-5: review-82/read removed once Review 83's reading commit replaces it (owner: cc) [carried at Review 83, 2026-11-17]
- [>] R81-1: P-814 — what main changed in answer to Review 79, read by sessions that did not make the changes; B1889's part on the agy family's sessions, read by a session of another family; the two changed arcs their second reader left under the firewall (carried from R80-11, before it R79-11; owner: cc; source: B1892 § 5) [carried a second time, 2026-11-14] [carried at Review 83, 2026-11-17]
- [>] R81-2: P-801 — the review's template, tools and trigger changed in an arc of their own: every arc of the window in the pool, the changed ones with it; reading by sessions that did not build it as the rule; findings as quotations checked by machine; catches and false alarms counted; the trigger counting work and not commits (carried from R80-12, before it R79-12; owner: cc, with the advisor seat's read; source: docs/progress/THE_REVIEW_REVIEWED_2026-11-11.md) [carried a second time, 2026-11-14] [carried at Review 83, 2026-11-17]
- [>] R81-3: P-810 — the schema's test of the verdict files made a gate; the full suite on a fresh clone run at the head that carries the entry, and its result entered (carried from R80-13, before it R79-13; owner: cc; source: B1892 § 7) [carried a second time, 2026-11-14] [carried at Review 83, 2026-11-17]
- [>] R81-4: P-804 — the lock on the knot group's level asks for the correction beside each statement (twenty units in twelve files), and reads the programme's page as a live one (carried from R80-14, before it R79-14; owner: cc; source: the web seat's check) [carried a second time, 2026-11-14] [carried at Review 83, 2026-11-17]
- [>] R81-5: P-808 — what the advisor seat saw on main's pages: B1632's claim line leading with its correction; three tests that cannot fail; sixteen controls that do not depend on their gate (carried from R80-15, before it R79-15; owner: cc) [carried a second time, 2026-11-14] [carried at Review 83, 2026-11-17]
- [>] R81-6: harvest rows 1707 to 1710, with P-803 — the sessions' deliveries of 2026-11-11 banked with main's own recomputation of what decides: the SM seat's thirty items, the web seat's checks of two bodies of work, agy-exp's three derivations, agy-002's fifteen unsaid inputs judged for the count (P-803) (carried from R80-16, before it R79-16; owner: cc; source: harvest rows 1707 to 1710) [carried a second time, 2026-11-14] [carried at Review 83, 2026-11-17]
- [>] R81-7: P-811 — the error ledger: two candidate classes entered or declined with a reason, a reader of rows that drops what it cannot parse (B1889) and a label stronger than its evidence; and the locks of the window's arcs tested against planted errors, as the five corrections' were (carried from R80-17, before it R79-17; owner: cc; source: B1892 § 6) [carried a second time, 2026-11-14] [carried at Review 83, 2026-11-17]
- [>] R81-8: P-813 — what Review 79 left unmended: a lock that reads manifold facts from a committed file (B1887); the status page's milestone rows, which overlap; the other quotations of the owner in the foundation, not counted (carried from R80-18, before it R79-18; owner: cc; source: B1892's table) [carried a second time, 2026-11-14] [carried at Review 83, 2026-11-17]
- [>] R81-9: P-833 — the mends of Review 80 that are not made: the 41 findings that the table of the 57 gives as to build, 17 of which nobody but their reader has looked at and 3 of which main checked in part; and the five things owed from the first 43: the tripwire of B1862, nine asserts in scripts that end in a constant, 68 tests that read nothing outside themselves, eighteen rows in the enforcement package's own files, and the foundation's seven passages in plain words. Built as a patch series, read cold by a session that did not build it, and landed by main after its own check (owner: the builder, then cc; source: B1898, its two tables) (carried from R80-19) [carried a second time, 2026-11-14] [carried at Review 83, 2026-11-17]
- [>] R81-10: P-824 — the full suite on a fresh clone of the head that carries this entry, run by the review's tool, and its result entered; the gates and the belt on a fresh clone of that head (owner: cc; source: this entry's core lines) (carried from R80-22) [carried a second time, 2026-11-14] [carried at Review 83, 2026-11-17]

**anchor-commit: `c8cece9be`**


## Review 84 (entered 2026-11-18; B1958)

## In one minute
- **Why now:** the review gate fired. Main's landing of 2026-11-18 was the fortieth commit since Review 83's anchor and
  its push was refused. Main had not counted the commits before landing, which is its own rule. No waiver was asked;
  main ran the review.
- **The readers:** three sessions of main's own model family that built none of the window, each on a copy of the
  head with seven planted faults. **All seven plants were caught.** This is weaker than Reviews 82 and 83, whose
  readers were of the other family; that reading of this window is owed (R84-2).
- **The findings:** 27, seven of them the plants. Main checked the other twenty on its own tree: **each is right, and
  each is mended in this entry** but one, whose full mend is R84-1.
- **The quotations:** 27 of 27 are in the file their finding cites. *[2026-11-19, Review 85, finding A5: 23 of the 27 are within two lines of the line cited.]*
- **The loop:** nineteen items were open. One is closed. Ten are past their third carry with no disposition: the rule
  is unmet on them, and the lines below say so.

**The core, from `scripts/review/review_tools.py` at 1fc1e224e:**
- **The window:** c8cece9be to 1fc1e224e, 40 commits on the first-parent line, 13 arcs with a verdict (B1945 to
  B1957).
- **The modulus:** the seeded sample B1945, B1950, B1955, B1956 and B1957 was read in full by the three readers; in
  B1957 the reader sampled the records and the check scripts and read both locks. The other eight arcs of the window
  were read by nobody but their author (R84-5). Locks rerun by main after the mends: B1945 (12 pass), B1955 (5),
  B1956 (2), B1957 (53). The full suite on a fresh clone is running as this is written and is not part of this
  entry's evidence.
- **The branches:** 23 unmerged leaves, none unregistered. The reading branches of Reviews 82 and 83 are still on the
  remote (R82-5, R83-4).
- **Advancement:** 8 rows added to the law map and 6 to the theorem registry in the window. In the sample no row's
  status was found above its evidence; three verdict lines said more than their arcs computed and are narrowed
  (B1945, B1955, B1957).
- **Error classes:** the tool finds no new class. One candidate class recurred in eleven of the twenty findings and in
  the web seat's ten items of the same day: a page or a verdict that says more than the committed output behind it.
  It is R81-7's candidate, still not entered in the ledger. A second class recurred once: a lock line that cannot
  fail (B1957's register lock).
- **Provenance:** 4,447 added lines scanned, no hit. The tool's two new word pairs are card names, not terms.
- **Promotion sweep:** nothing in the window meets the bars; deferred, the window being the harvest.
- **Protocol:** no seal in the window.

### Action items (Review 84)
- [>] R84-1: every VERIFIED record of B1957 held against its own text, record by record (a reader's scan finds a caveat word in 92 of 238), and a field in the record for what main did not compute, so that a lock can read it (owner: cc; source: B1958, finding C4) [2026-11-18, later: DONE FOR THE WEB SEAT'S LANE (136 verified records, 1,897 statements): two filters over every statement and every record's own ground and note (258 hits), each hit read against its record; nine records narrowed, 22 statements moved to partial or noted (five of the records were named by the seat itself the same day, its section 12.2). The pass is by filter and reading of hits, not a second reading of every statement. STILL OWED: the other lanes' 114 verified records, and the field for what main did not compute] [2026-11-19, Review 85, finding A4: the counts are of three moments: the reader's 238 are the VERIFIED records at the anchor 1fc1e224e; this item's 136 and 114 were counted during the pass; at the commit that landed it, 34d71a24e, the register held 264 VERIFIED records, 138 of them the web seat's lane]
- [>] R84-2: this window read by sessions of the other model family, as Reviews 82 and 83 were, with plants (owner: cc; source: this entry's first lines)
- [>] R84-3: the carry-age gate reads only the `[>]` lines of the latest block, where the last three entries wrote their carried items as `[ ]`; it has not been able to fire since Review 82. The gate or the form mended (owner: the builder, then cc; source: this entry's loop)
- [>] R84-4: main counts the commits since the anchor before every landing, and the next review opens by the thirty-fourth; its landing tool says the count at each landing (owner: cc; source: this entry's first lines)
- [>] R84-5: the eight arcs of the window outside the sample (B1946 to B1949, B1951 to B1954) read by sessions that did not write them (owner: cc; source: this entry's modulus)
- [>] R83-1: the readers' other findings, as B1950 lists them (numbers off their source; locks that cannot fail or that omit claims; stale statuses and travel), built and each checked by main (owner: cld-advisor when resumed, else cc) [carried, 2026-11-18]
- [>] R83-2: a print or a sample in a verifying script never hides a case: every case enumerated is printed and held, and a sampler reports what it rejected (owner: cc; from B1943's gated print and B1941's rejected draws) [carried, 2026-11-18: three more cases of it in this review's sample (a figure with no committed output), mended one by one; the rule itself is not yet in a governing page]
- [>] R83-3: the full suite on a fresh clone of the head that carries this entry, and its result entered (owner: cc) [carried, 2026-11-18: being done, as R81-10] [2026-11-18, the result entered: the review's tool ran the full suite on a fresh clone of 1fc1e224e, this review's anchor and the commit before the entry: 29 failed, 8,998 passed, 73 skipped (1 h 41 min, six workers). Seven failures are the review gate firing at that very commit and pass at any later head. The other 22 are six faults, each real, none seen by the landing's own set of tests, each mended at B1959's landing: (1) B1932's script replaced B1924's channel norm for the whole process when imported, so 17 tests of other arcs died after it in one worker (now inert outside its function, with a regression lock; 82 of the 83 tests concerned pass in one process); (2) the register's floor stood at 858 with 867 rows; (3) five law-creating arcs were absent from the paper's claim pool; (4) a decimal stood in the scoreboard's data file since 2026-11-15; (5) the ranked list of debts skipped two numbers; (6) two NEGATIVE arcs, B1944 and B1947, were not in the kill graph. NOT YET DONE: the same run on a head that carries this entry and these mends; it is started after that landing]
- [>] R83-4: review-83/read and review-82/read removed once Review 84's reading commit replaces them (owner: cc) [carried, 2026-11-18: as R82-5]
- [>] R82-1: agy-002's new findings, as B1931 lists them, built by the building session and checked by main (owner: cld-advisor, main) [carried at Review 83, 2026-11-17] [carried a second time, 2026-11-18; the builder's session is paused at the author's word]
- [>] R82-2: the 21 older verdict lines (B1814 to B1908) that name a session in their claim, re-worded with the credit in cites_seat (owner: cld-advisor) [carried at Review 83, 2026-11-17] [carried a second time, 2026-11-18; the builder's session is paused at the author's word]
- [>] R82-3: the full suite on a fresh clone of the head that carries this entry, and its result entered (owner: cc) [carried at Review 83, 2026-11-17] [carried a second time, 2026-11-18: being done, as R81-10] [2026-11-18, the result entered: the review's tool ran the full suite on a fresh clone of 1fc1e224e, this review's anchor and the commit before the entry: 29 failed, 8,998 passed, 73 skipped (1 h 41 min, six workers). Seven failures are the review gate firing at that very commit and pass at any later head. The other 22 are six faults, each real, none seen by the landing's own set of tests, each mended at B1959's landing: (1) B1932's script replaced B1924's channel norm for the whole process when imported, so 17 tests of other arcs died after it in one worker (now inert outside its function, with a regression lock; 82 of the 83 tests concerned pass in one process); (2) the register's floor stood at 858 with 867 rows; (3) five law-creating arcs were absent from the paper's claim pool; (4) a decimal stood in the scoreboard's data file since 2026-11-15; (5) the ranked list of debts skipped two numbers; (6) two NEGATIVE arcs, B1944 and B1947, were not in the kill graph. NOT YET DONE: the same run on a head that carries this entry and these mends; it is started after that landing]
- [>] R82-5: review-82/read removed once Review 83's reading commit replaces it (owner: cc) [carried at Review 83, 2026-11-17] [carried a second time, 2026-11-18: Review 84's reading copy was a local folder, so no branch replaces this one; it is removed with review-83/read once this entry has landed]
- [>] R81-1: P-814 — what main changed in answer to Review 79, read by sessions that did not make the changes; B1889's part on the agy family's sessions, read by a session of another family; the two changed arcs their second reader left under the firewall (carried from R80-11, before it R79-11; owner: cc; source: B1892 § 5) [carried a second time, 2026-11-14] [carried at Review 83, 2026-11-17] [carried a fifth time, 2026-11-18, with no disposition: not resolved, not declined; GOVERNANCE §15's rule for a third carry is unmet on this line, and it needs main's taking it up or the author's word]
- [>] R81-2: P-801 — the review's template, tools and trigger changed in an arc of their own: every arc of the window in the pool, the changed ones with it; reading by sessions that did not build it as the rule; findings as quotations checked by machine; catches and false alarms counted; the trigger counting work and not commits (carried from R80-12, before it R79-12; owner: cc, with the advisor seat's read; source: docs/progress/THE_REVIEW_REVIEWED_2026-11-11.md) [carried a second time, 2026-11-14] [carried at Review 83, 2026-11-17] [carried a fifth time, 2026-11-18, with no disposition: not resolved, not declined; GOVERNANCE §15's rule for a third carry is unmet on this line, and it needs main's taking it up or the author's word]
- [>] R81-3: P-810 — the schema's test of the verdict files made a gate; the full suite on a fresh clone run at the head that carries the entry, and its result entered (carried from R80-13, before it R79-13; owner: cc; source: B1892 § 7) [carried a second time, 2026-11-14] [carried at Review 83, 2026-11-17] [carried a fifth time, 2026-11-18, with no disposition: not resolved, not declined; GOVERNANCE §15's rule for a third carry is unmet on this line, and it needs main's taking it up or the author's word]
- [>] R81-4: P-804 — the lock on the knot group's level asks for the correction beside each statement (twenty units in twelve files), and reads the programme's page as a live one (carried from R80-14, before it R79-14; owner: cc; source: the web seat's check) [carried a second time, 2026-11-14] [carried at Review 83, 2026-11-17] [carried a fifth time, 2026-11-18, with no disposition: not resolved, not declined; GOVERNANCE §15's rule for a third carry is unmet on this line, and it needs main's taking it up or the author's word]
- [>] R81-5: P-808 — what the advisor seat saw on main's pages: B1632's claim line leading with its correction; three tests that cannot fail; sixteen controls that do not depend on their gate (carried from R80-15, before it R79-15; owner: cc) [carried a second time, 2026-11-14] [carried at Review 83, 2026-11-17] [carried a fifth time, 2026-11-18, with no disposition: not resolved, not declined; GOVERNANCE §15's rule for a third carry is unmet on this line, and it needs main's taking it up or the author's word]
- [>] R81-6: harvest rows 1707 to 1710, with P-803 — the sessions' deliveries of 2026-11-11 banked with main's own recomputation of what decides: the SM seat's thirty items, the web seat's checks of two bodies of work, agy-exp's three derivations, agy-002's fifteen unsaid inputs judged for the count (P-803) (carried from R80-16, before it R79-16; owner: cc; source: harvest rows 1707 to 1710) [carried a second time, 2026-11-14] [carried at Review 83, 2026-11-17] [carried a fifth time, 2026-11-18, with no disposition: not resolved, not declined; GOVERNANCE §15's rule for a third carry is unmet on this line, and it needs main's taking it up or the author's word]
- [>] R81-7: P-811 — the error ledger: two candidate classes entered or declined with a reason, a reader of rows that drops what it cannot parse (B1889) and a label stronger than its evidence; and the locks of the window's arcs tested against planted errors, as the five corrections' were (carried from R80-17, before it R79-17; owner: cc; source: B1892 § 6) [carried a second time, 2026-11-14] [carried at Review 83, 2026-11-17] [carried a fifth time, 2026-11-18, with no disposition: not resolved, not declined; GOVERNANCE §15's rule for a third carry is unmet on this line, and it needs main's taking it up or the author's word]
- [>] R81-8: P-813 — what Review 79 left unmended: a lock that reads manifold facts from a committed file (B1887); the status page's milestone rows, which overlap; the other quotations of the owner in the foundation, not counted (carried from R80-18, before it R79-18; owner: cc; source: B1892's table) [carried a second time, 2026-11-14] [carried at Review 83, 2026-11-17] [carried a fifth time, 2026-11-18, with no disposition: not resolved, not declined; GOVERNANCE §15's rule for a third carry is unmet on this line, and it needs main's taking it up or the author's word]
- [>] R81-9: P-833 — the mends of Review 80 that are not made: the 41 findings that the table of the 57 gives as to build, 17 of which nobody but their reader has looked at and 3 of which main checked in part; and the five things owed from the first 43: the tripwire of B1862, nine asserts in scripts that end in a constant, 68 tests that read nothing outside themselves, eighteen rows in the enforcement package's own files, and the foundation's seven passages in plain words. Built as a patch series, read cold by a session that did not build it, and landed by main after its own check (owner: the builder, then cc; source: B1898, its two tables) (carried from R80-19) [carried a second time, 2026-11-14] [carried at Review 83, 2026-11-17] [carried a fifth time, 2026-11-18, with no disposition: not resolved, not declined; GOVERNANCE §15's rule for a third carry is unmet on this line, and it needs main's taking it up or the author's word]
- [>] R81-10: P-824 — the full suite on a fresh clone of the head that carries this entry, run by the review's tool, and its result entered; the gates and the belt on a fresh clone of that head (owner: cc; source: this entry's core lines) (carried from R80-22) [carried a second time, 2026-11-14] [carried at Review 83, 2026-11-17] [carried a fifth time, 2026-11-18: being done; the full suite is running on a fresh clone of the window's head 1fc1e224e as this entry is written, and its result is entered at the next landing] [2026-11-18, the result entered: the review's tool ran the full suite on a fresh clone of 1fc1e224e, this review's anchor and the commit before the entry: 29 failed, 8,998 passed, 73 skipped (1 h 41 min, six workers). Seven failures are the review gate firing at that very commit and pass at any later head. The other 22 are six faults, each real, none seen by the landing's own set of tests, each mended at B1959's landing: (1) B1932's script replaced B1924's channel norm for the whole process when imported, so 17 tests of other arcs died after it in one worker (now inert outside its function, with a regression lock; 82 of the 83 tests concerned pass in one process); (2) the register's floor stood at 858 with 867 rows; (3) five law-creating arcs were absent from the paper's claim pool; (4) a decimal stood in the scoreboard's data file since 2026-11-15; (5) the ranked list of debts skipped two numbers; (6) two NEGATIVE arcs, B1944 and B1947, were not in the kill graph. NOT YET DONE: the same run on a head that carries this entry and these mends; it is started after that landing]

**anchor-commit: `1fc1e224e`**

## Review 85 (entered 2026-11-19; B1960)

## In one minute
- **Why now:** the review gate fired a fourth time. Main's landing of 2026-11-19 (three debts) was the fortieth commit
  since Review 84's anchor, and its push was refused. Main had not counted; a summary of its context had dropped the
  count, and the count was not in its pre-landing commands. No waiver was asked; main ran the review.
- **The readers:** three sessions of main's own model family that built none of the window, each on a copy of the
  held head with seven planted faults. **Six of the seven plants were caught;** the miss was a wording plant (P2).
  The other family's reading is owed (R85-4).
- **The findings:** 19, six of them plants. Main checked the other thirteen on its own tree: **each is right, and each
  is mended in this entry**; two are mended in words and owe a lock (R85-3).
- **The quotations:** all 19 are in the file their finding cites; 17 are within two lines of the line cited.
- **The loop:** 23 items were open. None is closed. R84-4 failed again. The ten items of the R81 lineage are past their
  fourth carry with no disposition, and the lines below say so.

**The core, from `scripts/review/review_tools.py` at 49c7bdf08:**
- **The window:** 1fc1e224e to 49c7bdf08, 40 commits on the first-parent line, two arcs with a verdict (B1958, B1959).
  The rest is the claims register's landings (B1957, harvest rows 1904 to 1974), two computations on frame D1 (P-871,
  P-873), P-528's note on I-26 and the three debts (P-517, P-540, P-542).
- **The modulus:** the seeded sample B1958 and B1959 was read in full, by readers A and B; main added a third part,
  the window's checks of 2026-11-19, read by reader C. The two computations on frame D1 and the register's landings
  outside B1957's FINDINGS block were read by nobody but their author (R85-5). Locks rerun by main after the mends:
  B1959 (4), B933 and B940 (the pairing source, the J test, the sealed run's), B1957 (the register's and its checks').
- **The branches:** 24 unmerged leaves, none unregistered.
- **Advancement:** no row added to the law map or the theorem registry in the window.
- **Error classes:** the tool finds no new class. The recurring one is R81-7's candidate again: a page that says more
  than its output (a frame that does not fit, controls not there, "as a theorem" over a derivation, a note in one file
  and not the other). A proof read cold had a gap at infinity (B1959, B4), now closed.
- **Provenance:** 3,938 added lines scanned, no hit. No new vocabulary.
- **Promotion sweep:** nothing in the window meets the bars.
- **Protocol:** no seal in the window.

### Action items (Review 85)
- [>] R85-1: the count of commits since the anchor printed by main's pre-landing command block itself, beside the queue line, at every landing; the next review opened by the thirty-fourth commit since 49c7bdf08 (owner: cc; source: this entry's first lines; it is R84-4's next step)
- [>] R85-2: a lock that holds the counts in B1957's FINDINGS bullets against the harvest rows they summarise, so that a count left out (finding C6's kind) fails (owner: cc; source: B1960, finding C6)
- [>] R85-3: B1959's K5 and K6, and K2's eigenvalue count, put in its lock, each with the change that breaks it (owner: cc; source: B1960, findings B6 and B8)
- [>] R85-4: this window read by sessions of the other model family, with plants (owner: cc; source: this entry's first lines; with R84-2)
- [>] R85-5: the window's work outside the sample (P-871's and P-873's computations on frame D1, f1efc59dd and 57cc5d5fe; the register's landings) read by sessions that did not write it (owner: cc; source: this entry's modulus; with R84-5)
- [>] R84-1: every VERIFIED record of B1957 held against its own text, record by record (a reader's scan finds a caveat word in 92 of 238), and a field in the record for what main did not compute, so that a lock can read it (owner: cc; source: B1958, finding C4) [2026-11-18, later: DONE FOR THE WEB SEAT'S LANE (136 verified records, 1,897 statements): two filters over every statement and every record's own ground and note (258 hits), each hit read against its record; nine records narrowed, 22 statements moved to partial or noted (five of the records were named by the seat itself the same day, its section 12.2). The pass is by filter and reading of hits, not a second reading of every statement. STILL OWED: the other lanes' 114 verified records, and the field for what main did not compute] [2026-11-19, Review 85, finding A4: the counts are of three moments: the reader's 238 are the VERIFIED records at the anchor 1fc1e224e; this item's 136 and 114 were counted during the pass; at the commit that landed it, 34d71a24e, the register held 264 VERIFIED records, 138 of them the web seat's lane] [carried, 2026-11-19 (Review 85): the second reading of every verified statement against its record's ground was done for six of seven lanes (harvest row 1918) and by the physical lane of its own records (row 1915); the field for what main did not compute is still owed]
- [>] R84-2: this window read by sessions of the other model family, as Reviews 82 and 83 were, with plants (owner: cc; source: this entry's first lines) [carried, 2026-11-19 (Review 85): not done; this window too (R85-4)]
- [>] R84-3: the carry-age gate reads only the `[>]` lines of the latest block, where the last three entries wrote their carried items as `[ ]`; it has not been able to fire since Review 82. The gate or the form mended (owner: the builder, then cc; source: this entry's loop) [carried, 2026-11-19 (Review 85): not done; the builder's session is paused]
- [>] R84-4: main counts the commits since the anchor before every landing, and the next review opens by the thirty-fourth; its landing tool says the count at each landing (owner: cc; source: this entry's first lines) [carried, 2026-11-19 (Review 85): FAILED AGAIN: the fortieth landing since 1fc1e224e was refused uncounted; the next step is R85-1]
- [>] R84-5: the eight arcs of the window outside the sample (B1946 to B1949, B1951 to B1954) read by sessions that did not write them (owner: cc; source: this entry's modulus) [carried, 2026-11-19 (Review 85): not done; with R85-5]
- [>] R83-1: the readers' other findings, as B1950 lists them (numbers off their source; locks that cannot fail or that omit claims; stale statuses and travel), built and each checked by main (owner: cld-advisor when resumed, else cc) [carried, 2026-11-18] [carried, 2026-11-19 (Review 85): not done]
- [>] R83-2: a print or a sample in a verifying script never hides a case: every case enumerated is printed and held, and a sampler reports what it rejected (owner: cc; from B1943's gated print and B1941's rejected draws) [carried, 2026-11-18: three more cases of it in this review's sample (a figure with no committed output), mended one by one; the rule itself is not yet in a governing page] [carried, 2026-11-19 (Review 85): not done]
- [>] R83-3: the full suite on a fresh clone of the head that carries this entry, and its result entered (owner: cc) [carried, 2026-11-18: being done, as R81-10] [2026-11-18, the result entered: the review's tool ran the full suite on a fresh clone of 1fc1e224e, this review's anchor and the commit before the entry: 29 failed, 8,998 passed, 73 skipped (1 h 41 min, six workers). Seven failures are the review gate firing at that very commit and pass at any later head. The other 22 are six faults, each real, none seen by the landing's own set of tests, each mended at B1959's landing: (1) B1932's script replaced B1924's channel norm for the whole process when imported, so 17 tests of other arcs died after it in one worker (now inert outside its function, with a regression lock; 82 of the 83 tests concerned pass in one process); (2) the register's floor stood at 858 with 867 rows; (3) five law-creating arcs were absent from the paper's claim pool; (4) a decimal stood in the scoreboard's data file since 2026-11-15; (5) the ranked list of debts skipped two numbers; (6) two NEGATIVE arcs, B1944 and B1947, were not in the kill graph. NOT YET DONE: the same run on a head that carries this entry and these mends; it is started after that landing] [carried, 2026-11-19 (Review 85): not run at 49c7bdf08 (the tool: NOT RUN); with R81-10]
- [>] R83-4: review-83/read and review-82/read removed once Review 84's reading commit replaces them (owner: cc) [carried, 2026-11-18: as R82-5] [carried, 2026-11-19 (Review 85): Review 85's reading copy was a local folder too, so no branch replaces these]
- [>] R82-1: agy-002's new findings, as B1931 lists them, built by the building session and checked by main (owner: cld-advisor, main) [carried at Review 83, 2026-11-17] [carried a second time, 2026-11-18; the builder's session is paused at the author's word] [carried, 2026-11-19 (Review 85): not done; the builder's session is paused]
- [>] R82-2: the 21 older verdict lines (B1814 to B1908) that name a session in their claim, re-worded with the credit in cites_seat (owner: cld-advisor) [carried at Review 83, 2026-11-17] [carried a second time, 2026-11-18; the builder's session is paused at the author's word] [carried, 2026-11-19 (Review 85): not done; the builder's session is paused]
- [>] R82-3: the full suite on a fresh clone of the head that carries this entry, and its result entered (owner: cc) [carried at Review 83, 2026-11-17] [carried a second time, 2026-11-18: being done, as R81-10] [2026-11-18, the result entered: the review's tool ran the full suite on a fresh clone of 1fc1e224e, this review's anchor and the commit before the entry: 29 failed, 8,998 passed, 73 skipped (1 h 41 min, six workers). Seven failures are the review gate firing at that very commit and pass at any later head. The other 22 are six faults, each real, none seen by the landing's own set of tests, each mended at B1959's landing: (1) B1932's script replaced B1924's channel norm for the whole process when imported, so 17 tests of other arcs died after it in one worker (now inert outside its function, with a regression lock; 82 of the 83 tests concerned pass in one process); (2) the register's floor stood at 858 with 867 rows; (3) five law-creating arcs were absent from the paper's claim pool; (4) a decimal stood in the scoreboard's data file since 2026-11-15; (5) the ranked list of debts skipped two numbers; (6) two NEGATIVE arcs, B1944 and B1947, were not in the kill graph. NOT YET DONE: the same run on a head that carries this entry and these mends; it is started after that landing] [carried, 2026-11-19 (Review 85): as R83-3]
- [>] R82-5: review-82/read removed once Review 83's reading commit replaces it (owner: cc) [carried at Review 83, 2026-11-17] [carried a second time, 2026-11-18: Review 84's reading copy was a local folder, so no branch replaces this one; it is removed with review-83/read once this entry has landed] [carried, 2026-11-19 (Review 85): as R83-4]
- [>] R81-1: P-814 — what main changed in answer to Review 79, read by sessions that did not make the changes; B1889's part on the agy family's sessions, read by a session of another family; the two changed arcs their second reader left under the firewall (carried from R80-11, before it R79-11; owner: cc; source: B1892 § 5) [carried a second time, 2026-11-14] [carried at Review 83, 2026-11-17] [carried a fifth time, 2026-11-18, with no disposition: not resolved, not declined; GOVERNANCE §15's rule for a third carry is unmet on this line, and it needs main's taking it up or the author's word] [carried, 2026-11-19 (Review 85): not done; past its fourth carry with no disposition, which the rule does not allow; stated here, not met]
- [>] R81-2: P-801 — the review's template, tools and trigger changed in an arc of their own: every arc of the window in the pool, the changed ones with it; reading by sessions that did not build it as the rule; findings as quotations checked by machine; catches and false alarms counted; the trigger counting work and not commits (carried from R80-12, before it R79-12; owner: cc, with the advisor seat's read; source: docs/progress/THE_REVIEW_REVIEWED_2026-11-11.md) [carried a second time, 2026-11-14] [carried at Review 83, 2026-11-17] [carried a fifth time, 2026-11-18, with no disposition: not resolved, not declined; GOVERNANCE §15's rule for a third carry is unmet on this line, and it needs main's taking it up or the author's word] [carried, 2026-11-19 (Review 85): not done; past its fourth carry with no disposition, which the rule does not allow; stated here, not met]
- [>] R81-3: P-810 — the schema's test of the verdict files made a gate; the full suite on a fresh clone run at the head that carries the entry, and its result entered (carried from R80-13, before it R79-13; owner: cc; source: B1892 § 7) [carried a second time, 2026-11-14] [carried at Review 83, 2026-11-17] [carried a fifth time, 2026-11-18, with no disposition: not resolved, not declined; GOVERNANCE §15's rule for a third carry is unmet on this line, and it needs main's taking it up or the author's word] [carried, 2026-11-19 (Review 85): not done; past its fourth carry with no disposition, which the rule does not allow; stated here, not met]
- [>] R81-4: P-804 — the lock on the knot group's level asks for the correction beside each statement (twenty units in twelve files), and reads the programme's page as a live one (carried from R80-14, before it R79-14; owner: cc; source: the web seat's check) [carried a second time, 2026-11-14] [carried at Review 83, 2026-11-17] [carried a fifth time, 2026-11-18, with no disposition: not resolved, not declined; GOVERNANCE §15's rule for a third carry is unmet on this line, and it needs main's taking it up or the author's word] [carried, 2026-11-19 (Review 85): not done; past its fourth carry with no disposition, which the rule does not allow; stated here, not met]
- [>] R81-5: P-808 — what the advisor seat saw on main's pages: B1632's claim line leading with its correction; three tests that cannot fail; sixteen controls that do not depend on their gate (carried from R80-15, before it R79-15; owner: cc) [carried a second time, 2026-11-14] [carried at Review 83, 2026-11-17] [carried a fifth time, 2026-11-18, with no disposition: not resolved, not declined; GOVERNANCE §15's rule for a third carry is unmet on this line, and it needs main's taking it up or the author's word] [carried, 2026-11-19 (Review 85): not done; past its fourth carry with no disposition, which the rule does not allow; stated here, not met]
- [>] R81-6: harvest rows 1707 to 1710, with P-803 — the sessions' deliveries of 2026-11-11 banked with main's own recomputation of what decides: the SM seat's thirty items, the web seat's checks of two bodies of work, agy-exp's three derivations, agy-002's fifteen unsaid inputs judged for the count (P-803) (carried from R80-16, before it R79-16; owner: cc; source: harvest rows 1707 to 1710) [carried a second time, 2026-11-14] [carried at Review 83, 2026-11-17] [carried a fifth time, 2026-11-18, with no disposition: not resolved, not declined; GOVERNANCE §15's rule for a third carry is unmet on this line, and it needs main's taking it up or the author's word] [carried, 2026-11-19 (Review 85): not done; past its fourth carry with no disposition, which the rule does not allow; stated here, not met]
- [>] R81-7: P-811 — the error ledger: two candidate classes entered or declined with a reason, a reader of rows that drops what it cannot parse (B1889) and a label stronger than its evidence; and the locks of the window's arcs tested against planted errors, as the five corrections' were (carried from R80-17, before it R79-17; owner: cc; source: B1892 § 6) [carried a second time, 2026-11-14] [carried at Review 83, 2026-11-17] [carried a fifth time, 2026-11-18, with no disposition: not resolved, not declined; GOVERNANCE §15's rule for a third carry is unmet on this line, and it needs main's taking it up or the author's word] [carried, 2026-11-19 (Review 85): not done; past its fourth carry with no disposition, which the rule does not allow; stated here, not met]
- [>] R81-8: P-813 — what Review 79 left unmended: a lock that reads manifold facts from a committed file (B1887); the status page's milestone rows, which overlap; the other quotations of the owner in the foundation, not counted (carried from R80-18, before it R79-18; owner: cc; source: B1892's table) [carried a second time, 2026-11-14] [carried at Review 83, 2026-11-17] [carried a fifth time, 2026-11-18, with no disposition: not resolved, not declined; GOVERNANCE §15's rule for a third carry is unmet on this line, and it needs main's taking it up or the author's word] [carried, 2026-11-19 (Review 85): not done; past its fourth carry with no disposition, which the rule does not allow; stated here, not met]
- [>] R81-9: P-833 — the mends of Review 80 that are not made: the 41 findings that the table of the 57 gives as to build, 17 of which nobody but their reader has looked at and 3 of which main checked in part; and the five things owed from the first 43: the tripwire of B1862, nine asserts in scripts that end in a constant, 68 tests that read nothing outside themselves, eighteen rows in the enforcement package's own files, and the foundation's seven passages in plain words. Built as a patch series, read cold by a session that did not build it, and landed by main after its own check (owner: the builder, then cc; source: B1898, its two tables) (carried from R80-19) [carried a second time, 2026-11-14] [carried at Review 83, 2026-11-17] [carried a fifth time, 2026-11-18, with no disposition: not resolved, not declined; GOVERNANCE §15's rule for a third carry is unmet on this line, and it needs main's taking it up or the author's word] [carried, 2026-11-19 (Review 85): not done; past its fourth carry with no disposition, which the rule does not allow; stated here, not met]
- [>] R81-10: P-824 — the full suite on a fresh clone of the head that carries this entry, run by the review's tool, and its result entered; the gates and the belt on a fresh clone of that head (owner: cc; source: this entry's core lines) (carried from R80-22) [carried a second time, 2026-11-14] [carried at Review 83, 2026-11-17] [carried a fifth time, 2026-11-18: being done; the full suite is running on a fresh clone of the window's head 1fc1e224e as this entry is written, and its result is entered at the next landing] [2026-11-18, the result entered: the review's tool ran the full suite on a fresh clone of 1fc1e224e, this review's anchor and the commit before the entry: 29 failed, 8,998 passed, 73 skipped (1 h 41 min, six workers). Seven failures are the review gate firing at that very commit and pass at any later head. The other 22 are six faults, each real, none seen by the landing's own set of tests, each mended at B1959's landing: (1) B1932's script replaced B1924's channel norm for the whole process when imported, so 17 tests of other arcs died after it in one worker (now inert outside its function, with a regression lock; 82 of the 83 tests concerned pass in one process); (2) the register's floor stood at 858 with 867 rows; (3) five law-creating arcs were absent from the paper's claim pool; (4) a decimal stood in the scoreboard's data file since 2026-11-15; (5) the ranked list of debts skipped two numbers; (6) two NEGATIVE arcs, B1944 and B1947, were not in the kill graph. NOT YET DONE: the same run on a head that carries this entry and these mends; it is started after that landing] [carried, 2026-11-19 (Review 85): not done; past its fourth carry with no disposition, which the rule does not allow; stated here, not met]

**anchor-commit: `49c7bdf08`**

## Review 86 (entered 2026-11-24; B1975)

## In one minute
- **Why now:** opened at the 25th landing since Review 85's anchor, before 34 (R84-4 met); the day's work (B1962 to B1974) was main's own and needed a cold read.
- **The readers:** three sessions of main's own model family that wrote none of the eight arcs, on a git-archive copy of f4a0ab61f with seven planted faults (sha256 b448cab25ac73ae6f70d910bd503a1d9c0011e719a9f99674e84ce4b2d5dd232, fixed before reading). **Six of seven were caught;** the miss was a number inside a later dated note (R86-5).
- **The findings:** every arc read had real faults; main checked each on the live tree and mended it (B1975 lists them). Two change a result's wording and were recomputed: B1971's census at the true orders (120 points of orders 8 and 10, 108 aligned, every failure on a = 1/2, B1963's 12), and B1970's holomorphy on the coupling itself.
- **The loop:** written as carried `[>]` this time, so the age rule sees it (R84-3's gap): five items resolved, two declined, thirteen long-carried ones moved whole to register row P-881, nine carried.

**The core, from `scripts/review/review_tools.py`:** the window 49c7bdf08 to f4a0ab61f, 25 merges; the seeded sample B1962, B1964, B1969, B1970, B1973, with B1971, B1972, B1974 added by main; provenance 3,204 lines, 0 hits; LAW_MAP +14 rows; no new error class (the recurring one is R81-7's: a page that says more than its checks).

### Action items (Review 86)
- [x] R85-1: the count of commits since the anchor printed by main's pre-landing command block itself, beside the queue line, at every landing; the next review opened by the thirty-fourth commit since 49c7bdf08 (owner: cc; source: this entry's first lines; it is R84-4's next step) [met: the landing tool prints 'review-due: N merges since last review' at every landing (each landing of 2026-11-24), Review 86]
- [>] R85-2: a lock that holds the counts in B1957's FINDINGS bullets against the harvest rows they summarise, so that a count left out (finding C6's kind) fails (owner: cc; source: B1960, finding C6) [carried at Review 86, 2026-11-24]
- [>] R85-3: B1959's K5 and K6, and K2's eigenvalue count, put in its lock, each with the change that breaks it (owner: cc; source: B1960, findings B6 and B8) [carried at Review 86, 2026-11-24]
- [>] R85-4: this window read by sessions of the other model family, with plants (owner: cc; source: this entry's first lines; with R84-2) [carried at Review 86, 2026-11-24]
- [>] R85-5: the window's work outside the sample (P-871's and P-873's computations on frame D1, f1efc59dd and 57cc5d5fe; the register's landings) read by sessions that did not write it (owner: cc; source: this entry's modulus; with R84-5) [carried at Review 86, 2026-11-24]
- [>] R84-1: every VERIFIED record of B1957 held against its own text, record by record (a reader's scan finds a caveat word in 92 of 238), and a field in the record for what main did not compute, so that a lock can read it (owner: cc; source: B1958, finding C4) [2026-11-18, later: DONE FOR THE WEB SEAT'S LANE (136 verified records, 1,897 statements): two filters over every statement and every record's own ground and note (258 hits), each hit read against its record; nine records narrowed, 22 statements moved to partial or noted (five of the records were named by the seat itself the same day, its section 12.2). The pass is by filter and reading of hits, not a second reading of every statement. STILL OWED: the other lanes' 114 verified records, and the field for what main did not compute] [2026-11-19, Review 85, finding A4: the counts are of three moments: the reader's 238 are the VERIFIED records at the anchor 1fc1e224e; this item's 136 and 114 were counted during the pass; at the commit that landed it, 34d71a24e, the register held 264 VERIFIED records, 138 of them the web seat's lane] [carried, 2026-11-19 (Review 85): the second reading of every verified statement against its record's ground was done for six of seven lanes (harvest row 1918) and by the physical lane of its own records (row 1915); the field for what main did not compute is still owed] [carried at Review 86, 2026-11-24]
- [>] R84-2: this window read by sessions of the other model family, as Reviews 82 and 83 were, with plants (owner: cc; source: this entry's first lines) [carried, 2026-11-19 (Review 85): not done; this window too (R85-4)] [carried at Review 86, 2026-11-24]
- [>] R84-3: the carry-age gate reads only the `[>]` lines of the latest block, where the last three entries wrote their carried items as `[ ]`; it has not been able to fire since Review 82. The gate or the form mended (owner: the builder, then cc; source: this entry's loop) [carried, 2026-11-19 (Review 85): not done; the builder's session is paused] [carried at Review 86, 2026-11-24]
- [x] R84-4: main counts the commits since the anchor before every landing, and the next review opens by the thirty-fourth; its landing tool says the count at each landing (owner: cc; source: this entry's first lines) [carried, 2026-11-19 (Review 85): FAILED AGAIN: the fortieth landing since 1fc1e224e was refused uncounted; the next step is R85-1] [met this window: main counted, and the review opened at the 25th landing since the anchor, before 34, Review 86]
- [>] R84-5: the eight arcs of the window outside the sample (B1946 to B1949, B1951 to B1954) read by sessions that did not write them (owner: cc; source: this entry's modulus) [carried, 2026-11-19 (Review 85): not done; with R85-5] [carried at Review 86, 2026-11-24]
- [x] R83-1: the readers' other findings, as B1950 lists them (numbers off their source; locks that cannot fail or that omit claims; stale statuses and travel), built and each checked by main (owner: cld-advisor when resumed, else cc) [carried, 2026-11-18] [carried, 2026-11-19 (Review 85): not done] [declined in the loop at Review 86 (2026-11-24): moved whole to register row P-881, a debt escalated to the advisor seat, where it ages under the register's rule; not dropped]
- [x] R83-2: a print or a sample in a verifying script never hides a case: every case enumerated is printed and held, and a sampler reports what it rejected (owner: cc; from B1943's gated print and B1941's rejected draws) [carried, 2026-11-18: three more cases of it in this review's sample (a figure with no committed output), mended one by one; the rule itself is not yet in a governing page] [carried, 2026-11-19 (Review 85): not done] [declined in the loop at Review 86 (2026-11-24): moved whole to register row P-881, a debt escalated to the advisor seat, where it ages under the register's rule; not dropped]
- [x] R83-3: the full suite on a fresh clone of the head that carries this entry, and its result entered (owner: cc) [carried, 2026-11-18: being done, as R81-10] [2026-11-18, the result entered: the review's tool ran the full suite on a fresh clone of 1fc1e224e, this review's anchor and the commit before the entry: 29 failed, 8,998 passed, 73 skipped (1 h 41 min, six workers). Seven failures are the review gate firing at that very commit and pass at any later head. The other 22 are six faults, each real, none seen by the landing's own set of tests, each mended at B1959's landing: (1) B1932's script replaced B1924's channel norm for the whole process when imported, so 17 tests of other arcs died after it in one worker (now inert outside its function, with a regression lock; 82 of the 83 tests concerned pass in one process); (2) the register's floor stood at 858 with 867 rows; (3) five law-creating arcs were absent from the paper's claim pool; (4) a decimal stood in the scoreboard's data file since 2026-11-15; (5) the ranked list of debts skipped two numbers; (6) two NEGATIVE arcs, B1944 and B1947, were not in the kill graph. NOT YET DONE: the same run on a head that carries this entry and these mends; it is started after that landing] [carried, 2026-11-19 (Review 85): not run at 49c7bdf08 (the tool: NOT RUN); with R81-10] [resolved: its result was entered on 2026-11-18 (fresh clone of 1fc1e224e: 29 failed, 8,998 passed, 73 skipped); a run at this entry's head is R86-6, Review 86]
- [x] R83-4: review-83/read and review-82/read removed once Review 84's reading commit replaces them (owner: cc) [carried, 2026-11-18: as R82-5] [carried, 2026-11-19 (Review 85): Review 85's reading copy was a local folder too, so no branch replaces these] [declined (Review 86): reviews since 84 read git-archive copies, so nothing replaces the two reading branches; removing published branches is irreversible and serves no check]
- [x] R82-1: agy-002's new findings, as B1931 lists them, built by the building session and checked by main (owner: cld-advisor, main) [carried at Review 83, 2026-11-17] [carried a second time, 2026-11-18; the builder's session is paused at the author's word] [carried, 2026-11-19 (Review 85): not done; the builder's session is paused] [declined in the loop at Review 86 (2026-11-24): moved whole to register row P-881, a debt escalated to the advisor seat, where it ages under the register's rule; not dropped]
- [x] R82-2: the 21 older verdict lines (B1814 to B1908) that name a session in their claim, re-worded with the credit in cites_seat (owner: cld-advisor) [carried at Review 83, 2026-11-17] [carried a second time, 2026-11-18; the builder's session is paused at the author's word] [carried, 2026-11-19 (Review 85): not done; the builder's session is paused] [declined in the loop at Review 86 (2026-11-24): moved whole to register row P-881, a debt escalated to the advisor seat, where it ages under the register's rule; not dropped]
- [x] R82-3: the full suite on a fresh clone of the head that carries this entry, and its result entered (owner: cc) [carried at Review 83, 2026-11-17] [carried a second time, 2026-11-18: being done, as R81-10] [2026-11-18, the result entered: the review's tool ran the full suite on a fresh clone of 1fc1e224e, this review's anchor and the commit before the entry: 29 failed, 8,998 passed, 73 skipped (1 h 41 min, six workers). Seven failures are the review gate firing at that very commit and pass at any later head. The other 22 are six faults, each real, none seen by the landing's own set of tests, each mended at B1959's landing: (1) B1932's script replaced B1924's channel norm for the whole process when imported, so 17 tests of other arcs died after it in one worker (now inert outside its function, with a regression lock; 82 of the 83 tests concerned pass in one process); (2) the register's floor stood at 858 with 867 rows; (3) five law-creating arcs were absent from the paper's claim pool; (4) a decimal stood in the scoreboard's data file since 2026-11-15; (5) the ranked list of debts skipped two numbers; (6) two NEGATIVE arcs, B1944 and B1947, were not in the kill graph. NOT YET DONE: the same run on a head that carries this entry and these mends; it is started after that landing] [carried, 2026-11-19 (Review 85): as R83-3] [resolved, as R83-3, Review 86]
- [x] R82-5: review-82/read removed once Review 83's reading commit replaces it (owner: cc) [carried at Review 83, 2026-11-17] [carried a second time, 2026-11-18: Review 84's reading copy was a local folder, so no branch replaces this one; it is removed with review-83/read once this entry has landed] [carried, 2026-11-19 (Review 85): as R83-4] [declined, as R83-4]
- [x] R81-1: P-814 — what main changed in answer to Review 79, read by sessions that did not make the changes; B1889's part on the agy family's sessions, read by a session of another family; the two changed arcs their second reader left under the firewall (carried from R80-11, before it R79-11; owner: cc; source: B1892 § 5) [carried a second time, 2026-11-14] [carried at Review 83, 2026-11-17] [carried a fifth time, 2026-11-18, with no disposition: not resolved, not declined; GOVERNANCE §15's rule for a third carry is unmet on this line, and it needs main's taking it up or the author's word] [carried, 2026-11-19 (Review 85): not done; past its fourth carry with no disposition, which the rule does not allow; stated here, not met] [declined in the loop at Review 86 (2026-11-24): moved whole to register row P-881, a debt escalated to the advisor seat, where it ages under the register's rule; not dropped]
- [x] R81-2: P-801 — the review's template, tools and trigger changed in an arc of their own: every arc of the window in the pool, the changed ones with it; reading by sessions that did not build it as the rule; findings as quotations checked by machine; catches and false alarms counted; the trigger counting work and not commits (carried from R80-12, before it R79-12; owner: cc, with the advisor seat's read; source: docs/progress/THE_REVIEW_REVIEWED_2026-11-11.md) [carried a second time, 2026-11-14] [carried at Review 83, 2026-11-17] [carried a fifth time, 2026-11-18, with no disposition: not resolved, not declined; GOVERNANCE §15's rule for a third carry is unmet on this line, and it needs main's taking it up or the author's word] [carried, 2026-11-19 (Review 85): not done; past its fourth carry with no disposition, which the rule does not allow; stated here, not met] [declined in the loop at Review 86 (2026-11-24): moved whole to register row P-881, a debt escalated to the advisor seat, where it ages under the register's rule; not dropped]
- [x] R81-3: P-810 — the schema's test of the verdict files made a gate; the full suite on a fresh clone run at the head that carries the entry, and its result entered (carried from R80-13, before it R79-13; owner: cc; source: B1892 § 7) [carried a second time, 2026-11-14] [carried at Review 83, 2026-11-17] [carried a fifth time, 2026-11-18, with no disposition: not resolved, not declined; GOVERNANCE §15's rule for a third carry is unmet on this line, and it needs main's taking it up or the author's word] [carried, 2026-11-19 (Review 85): not done; past its fourth carry with no disposition, which the rule does not allow; stated here, not met] [declined in the loop at Review 86 (2026-11-24): moved whole to register row P-881, a debt escalated to the advisor seat, where it ages under the register's rule; not dropped]
- [x] R81-4: P-804 — the lock on the knot group's level asks for the correction beside each statement (twenty units in twelve files), and reads the programme's page as a live one (carried from R80-14, before it R79-14; owner: cc; source: the web seat's check) [carried a second time, 2026-11-14] [carried at Review 83, 2026-11-17] [carried a fifth time, 2026-11-18, with no disposition: not resolved, not declined; GOVERNANCE §15's rule for a third carry is unmet on this line, and it needs main's taking it up or the author's word] [carried, 2026-11-19 (Review 85): not done; past its fourth carry with no disposition, which the rule does not allow; stated here, not met] [declined in the loop at Review 86 (2026-11-24): moved whole to register row P-881, a debt escalated to the advisor seat, where it ages under the register's rule; not dropped]
- [x] R81-5: P-808 — what the advisor seat saw on main's pages: B1632's claim line leading with its correction; three tests that cannot fail; sixteen controls that do not depend on their gate (carried from R80-15, before it R79-15; owner: cc) [carried a second time, 2026-11-14] [carried at Review 83, 2026-11-17] [carried a fifth time, 2026-11-18, with no disposition: not resolved, not declined; GOVERNANCE §15's rule for a third carry is unmet on this line, and it needs main's taking it up or the author's word] [carried, 2026-11-19 (Review 85): not done; past its fourth carry with no disposition, which the rule does not allow; stated here, not met] [declined in the loop at Review 86 (2026-11-24): moved whole to register row P-881, a debt escalated to the advisor seat, where it ages under the register's rule; not dropped]
- [x] R81-6: harvest rows 1707 to 1710, with P-803 — the sessions' deliveries of 2026-11-11 banked with main's own recomputation of what decides: the SM seat's thirty items, the web seat's checks of two bodies of work, agy-exp's three derivations, agy-002's fifteen unsaid inputs judged for the count (P-803) (carried from R80-16, before it R79-16; owner: cc; source: harvest rows 1707 to 1710) [carried a second time, 2026-11-14] [carried at Review 83, 2026-11-17] [carried a fifth time, 2026-11-18, with no disposition: not resolved, not declined; GOVERNANCE §15's rule for a third carry is unmet on this line, and it needs main's taking it up or the author's word] [carried, 2026-11-19 (Review 85): not done; past its fourth carry with no disposition, which the rule does not allow; stated here, not met] [declined in the loop at Review 86 (2026-11-24): moved whole to register row P-881, a debt escalated to the advisor seat, where it ages under the register's rule; not dropped]
- [x] R81-7: P-811 — the error ledger: two candidate classes entered or declined with a reason, a reader of rows that drops what it cannot parse (B1889) and a label stronger than its evidence; and the locks of the window's arcs tested against planted errors, as the five corrections' were (carried from R80-17, before it R79-17; owner: cc; source: B1892 § 6) [carried a second time, 2026-11-14] [carried at Review 83, 2026-11-17] [carried a fifth time, 2026-11-18, with no disposition: not resolved, not declined; GOVERNANCE §15's rule for a third carry is unmet on this line, and it needs main's taking it up or the author's word] [carried, 2026-11-19 (Review 85): not done; past its fourth carry with no disposition, which the rule does not allow; stated here, not met] [declined in the loop at Review 86 (2026-11-24): moved whole to register row P-881, a debt escalated to the advisor seat, where it ages under the register's rule; not dropped]
- [x] R81-8: P-813 — what Review 79 left unmended: a lock that reads manifold facts from a committed file (B1887); the status page's milestone rows, which overlap; the other quotations of the owner in the foundation, not counted (carried from R80-18, before it R79-18; owner: cc; source: B1892's table) [carried a second time, 2026-11-14] [carried at Review 83, 2026-11-17] [carried a fifth time, 2026-11-18, with no disposition: not resolved, not declined; GOVERNANCE §15's rule for a third carry is unmet on this line, and it needs main's taking it up or the author's word] [carried, 2026-11-19 (Review 85): not done; past its fourth carry with no disposition, which the rule does not allow; stated here, not met] [declined in the loop at Review 86 (2026-11-24): moved whole to register row P-881, a debt escalated to the advisor seat, where it ages under the register's rule; not dropped]
- [x] R81-9: P-833 — the mends of Review 80 that are not made: the 41 findings that the table of the 57 gives as to build, 17 of which nobody but their reader has looked at and 3 of which main checked in part; and the five things owed from the first 43: the tripwire of B1862, nine asserts in scripts that end in a constant, 68 tests that read nothing outside themselves, eighteen rows in the enforcement package's own files, and the foundation's seven passages in plain words. Built as a patch series, read cold by a session that did not build it, and landed by main after its own check (owner: the builder, then cc; source: B1898, its two tables) (carried from R80-19) [carried a second time, 2026-11-14] [carried at Review 83, 2026-11-17] [carried a fifth time, 2026-11-18, with no disposition: not resolved, not declined; GOVERNANCE §15's rule for a third carry is unmet on this line, and it needs main's taking it up or the author's word] [carried, 2026-11-19 (Review 85): not done; past its fourth carry with no disposition, which the rule does not allow; stated here, not met] [declined in the loop at Review 86 (2026-11-24): moved whole to register row P-881, a debt escalated to the advisor seat, where it ages under the register's rule; not dropped]
- [x] R81-10: P-824 — the full suite on a fresh clone of the head that carries this entry, run by the review's tool, and its result entered; the gates and the belt on a fresh clone of that head (owner: cc; source: this entry's core lines) (carried from R80-22) [carried a second time, 2026-11-14] [carried at Review 83, 2026-11-17] [carried a fifth time, 2026-11-18: being done; the full suite is running on a fresh clone of the window's head 1fc1e224e as this entry is written, and its result is entered at the next landing] [2026-11-18, the result entered: the review's tool ran the full suite on a fresh clone of 1fc1e224e, this review's anchor and the commit before the entry: 29 failed, 8,998 passed, 73 skipped (1 h 41 min, six workers). Seven failures are the review gate firing at that very commit and pass at any later head. The other 22 are six faults, each real, none seen by the landing's own set of tests, each mended at B1959's landing: (1) B1932's script replaced B1924's channel norm for the whole process when imported, so 17 tests of other arcs died after it in one worker (now inert outside its function, with a regression lock; 82 of the 83 tests concerned pass in one process); (2) the register's floor stood at 858 with 867 rows; (3) five law-creating arcs were absent from the paper's claim pool; (4) a decimal stood in the scoreboard's data file since 2026-11-15; (5) the ranked list of debts skipped two numbers; (6) two NEGATIVE arcs, B1944 and B1947, were not in the kill graph. NOT YET DONE: the same run on a head that carries this entry and these mends; it is started after that landing] [carried, 2026-11-19 (Review 85): not done; past its fourth carry with no disposition, which the rule does not allow; stated here, not met] [resolved, as R83-3 (the gates and the belt on a fresh clone go to R86-6), Review 86]
- [>] R86-1: the counterfactual for B1971's cancellation: a sector-dependent Higgs (the down sector's triplet rotated by a small angle) shows whether V13's rate falls to the naive 1/2 (owner: cc; source: B1975) [carried at Review 87, 2026-11-26]
- [>] R86-2: B1964 at order 9, and a uniform cusp limit for its lemma or the verdict re-graded to the lemma plus its height-30 check (owner: cc; source: B1975, reader A) [carried at Review 87, 2026-11-26]
- [>] R86-3: agy-002's reduction behind B1973's cap (the heavy states from the dominant left spinors of a channel matrix not of rank one) re-derived on main (owner: cc; source: B1975, reader C) [carried at Review 87, 2026-11-26]
- [>] R86-4: this window read by sessions of the other model family, with plants (owner: cc; with R84-2 and R85-4) [carried at Review 87, 2026-11-26]
- [x] R86-5: readers check the numbers inside dated notes as closely as the body (the one plant missed); the next review plants one there again (owner: cc; source: B1975) [Review 87, 2026-11-26: planted again, in B2009's dated note, and missed again; superseded by R87-4]
- [>] R86-6: the full suite, the gates and the belt on a fresh clone of the head that carries this entry, and the results entered (owner: cc) [carried at Review 87, 2026-11-26]

**anchor-commit: `f4a0ab61f`**


## Review 87 (entered 2026-11-26; B2013)

## In one minute
- **Why now, and late:** the review opened when the push gate refused at the 40th landing since Review 86's anchor f4a0ab61f. R84-4 and R85-1 ask that it open by the 34th. The gates printed "review-due: 37" at B2011's landing, and main, in the author's /loop on the listening line, landed twice more. The miss is main's (R87-1).
- **The readers:** three sessions of main's own model family that wrote none of the ten arcs, on a git-archive copy of 36f9cc5c2 with eight planted faults (sha256 85455f2cc650a0638d9b086119f663d54083e37c2d8a72e50ff9ddfe421c4018, fixed before reading). **Seven of eight were caught;** the miss was again a number inside a dated note, which its reader quoted but could not check without the arc the note cites (R87-4).
- **The findings:** eight of the ten arcs had real faults of their own; main checked each on the live tree and mended it (B2013 lists them). The heaviest: B1980's verdict line, body and lock labels still carried the S-failure B1982 withdrew; B1983's split and connectivity counts were wrong at their edges; B1995 printed a basis-dependent overlap; B2009 matched its three exceptions to the modes 6, -6, 0 by count only; B2004, B2011 and B2012 wrote patterns over the cases run as laws.
- **The loop:** R86-5 resolved (planted again, missed again, superseded by R87-4); five R86 items and four R85 items carried; R84-1, R84-2, R84-3 and R84-5 reached their third carry and moved whole to register row P-881.

**The core, from `scripts/review/review_tools.py`:** the window f4a0ab61f to 36f9cc5c2, 40 merges, 38 arcs with a verdict (B1975 to B2012); the seeded sample B1980, B1983, B1993, B1995, B1996, B2004, with B2008, B2009, B2011, B2012 added by main; 26 unmerged leaves, all registered; 0 seals in the window; provenance 5,440 lines, 0 hits; LAW_MAP +41 rows; no new error class (the window's faults are instances of E1, E4, E11, E13 and E22); 56 gates, each named by a test; the window's unglossed vocabulary (neutral sector, charged pair, cusp's leaf, whole's prime, cube group, halving holds and six ordinary pairs) to TERMINOLOGY.md (R87-5); the fresh-clone suite not run at this head (R86-6, carried)

### Action items (Review 87)
- [>] R86-1: the counterfactual for B1971's cancellation: a sector-dependent Higgs (the down sector's triplet rotated by a small angle) shows whether V13's rate falls to the naive 1/2 (owner: cc; source: B1975) [carried at Review 87, 2026-11-26]
- [>] R86-2: B1964 at order 9, and a uniform cusp limit for its lemma or the verdict re-graded to the lemma plus its height-30 check (owner: cc; source: B1975, reader A) [carried at Review 87, 2026-11-26]
- [>] R86-3: agy-002's reduction behind B1973's cap (the heavy states from the dominant left spinors of a channel matrix not of rank one) re-derived on main (owner: cc; source: B1975, reader C) [Review 87: agy-002's M60 relay (harvest row 2005) answers it with its interior card; main's re-derivation still owed] [carried at Review 87, 2026-11-26]
- [>] R86-4: this window read by sessions of the other model family, with plants (owner: cc; with R84-2 and R85-4) [carried at Review 87, 2026-11-26]
- [x] R86-6: the full suite, the gates and the belt on a fresh clone of the head that carries this entry, and the results entered (owner: cc) [carried at Review 87, 2026-11-26] [result entered 2026-11-26: the fresh clone of 8ab4c9275 ran 9,355 tests, 10 failed; see R87-6]
- [>] R85-2: a lock that holds the counts in B1957's FINDINGS bullets against the harvest rows they summarise, so that a count left out (finding C6's kind) fails (owner: cc; source: B1960, finding C6) [carried at Review 86, 2026-11-24] [carried at Review 87, 2026-11-26]
- [>] R85-3: B1959's K5 and K6, and K2's eigenvalue count, put in its lock, each with the change that breaks it (owner: cc; source: B1960, findings B6 and B8) [carried at Review 86, 2026-11-24] [carried at Review 87, 2026-11-26]
- [>] R85-4: this window read by sessions of the other model family, with plants (owner: cc; source: this entry's first lines; with R84-2) [carried at Review 86, 2026-11-24] [carried at Review 87, 2026-11-26]
- [>] R85-5: the window's work outside the sample (P-871's and P-873's computations on frame D1, f1efc59dd and 57cc5d5fe; the register's landings) read by sessions that did not write it (owner: cc; source: this entry's modulus; with R84-5) [carried at Review 86, 2026-11-24] [carried at Review 87, 2026-11-26]
- [x] R84-1: every VERIFIED record of B1957 held against its own text, record by record (a reader's scan finds a caveat word in 92 of 238), and a field in the record for what main did not compute, so that a lock can read it (owner: cc; source: B1958, finding C4) [2026-11-18, later: DONE FOR THE WEB SEAT'S LANE (136 verified records, 1,897 statements): two filters over every statement and every record's own ground and note (258 hits), each hit read against its record; nine records narrowed, 22 statements moved to partial or noted (five of the records were named by the seat itself the same day, its section 12.2). The pass is by filter and reading of hits, not a second reading of every statement. STILL OWED: the other lanes' 114 verified records, and the field for what main did not compute] [2026-11-19, Review 85, finding A4: the counts are of three moments: the reader's 238 are the VERIFIED records at the anchor 1fc1e224e; this item's 136 and 114 were counted during the pass; at the commit that landed it, 34d71a24e, the register held 264 VERIFIED records, 138 of them the web seat's lane] [carried, 2026-11-19 (Review 85): the second reading of every verified statement against its record's ground was done for six of seven lanes (harvest row 1918) and by the physical lane of its own records (row 1915); the field for what main did not compute is still owed] [carried at Review 86, 2026-11-24] [declined in the loop at Review 87 (2026-11-26) at its third carry: moved whole to register row P-881, where it ages under the register's rule; not dropped]
- [x] R84-2: this window read by sessions of the other model family, as Reviews 82 and 83 were, with plants (owner: cc; source: this entry's first lines) [carried, 2026-11-19 (Review 85): not done; this window too (R85-4)] [carried at Review 86, 2026-11-24] [declined in the loop at Review 87 (2026-11-26) at its third carry: moved whole to register row P-881, where it ages under the register's rule; not dropped]
- [x] R84-3: the carry-age gate reads only the `[>]` lines of the latest block, where the last three entries wrote their carried items as `[ ]`; it has not been able to fire since Review 82. The gate or the form mended (owner: the builder, then cc; source: this entry's loop) [carried, 2026-11-19 (Review 85): not done; the builder's session is paused] [carried at Review 86, 2026-11-24] [declined in the loop at Review 87 (2026-11-26) at its third carry: moved whole to register row P-881, where it ages under the register's rule; not dropped]
- [x] R84-5: the eight arcs of the window outside the sample (B1946 to B1949, B1951 to B1954) read by sessions that did not write them (owner: cc; source: this entry's modulus) [carried, 2026-11-19 (Review 85): not done; with R85-5] [carried at Review 86, 2026-11-24] [declined in the loop at Review 87 (2026-11-26) at its third carry: moved whole to register row P-881, where it ages under the register's rule; not dropped]
- [x] R87-1: in a /loop, main reads the review-due line at every landing and opens the review by the 34th landing since the anchor, before the next landing (owner: cc; source: this entry's first lines, B2013) [met 2026-11-27: Review 88 opened at the 28th landing since 36f9cc5c2, read at every landing]
- [x] R87-2: B2009's three neutral exceptions given their eigenvalues on main (6, -6, 0 computed on each representation's neutral line, and rho^3 checked as S4's sign), with the agy lane's C61 (harvest row 2013), which claims the assignment, checked against it (owner: cc; source: B2013, reader B's finding 3) [met 2026-11-26, B2014: 6, -6, 0 by GAP's explicit representations of G3; rho^3 is S4's sign; both seats agree]
- [>] R87-3: why the halving fails when a factor 5 or 7 joins the 3-tower and survives the 2-part (B2012), by B2009's stabiliser condition or another route (owner: cc; source: B2011, B2012) [carried at Review 88, 2026-11-27: the listening line is stopped behind the framework (P-885); B2011 and B2012 are among the trial's cards]
- [>] R87-4: a plant inside a dated note is given to a reader together with the arc the note cites, so that its number can be checked (owner: cc; source: B2013's plants, R86-5) [carried at Review 88, 2026-11-27: this review's sample held no dated note]
- [x] R87-5: the window's load-bearing vocabulary (the neutral sector, the charged pair, the cusp's leaf, the whole's prime, the cube group, the halving) glossed in TERMINOLOGY.md (owner: cc; source: the tool's vocabulary line) [met 2026-11-27, Review 88: the six words glossed in TERMINOLOGY.md, each with its source]
- [>] R87-6: the full suite on a fresh clone of 8ab4c9275 (R86-6, run 2026-11-26): 10 failed of 9,355. Five broke in this window and are mended (B1425's count of the retractions index in the paper and its generator, 100 -> 103; B1981 routed into the kill graph; B1867's and B1873's kept census runs remade after the map and the debts grew); B1968's failed only in the full run and passes alone (an order dependence, E12 suspected, to find). Five failed already at Review 86's anchor f4a0ab61f: B1421 and B1266 (a 21st unearned identification row, I-37, and a regrouped source) and B1957's three (its harvest-row counts); each mended after reading how its rows changed, then the suite rerun on a fresh clone (owner: cc; source: this block, R86-6) [lead 2026-11-26: 17 banked scripts in seven arcs (B1035, B1306, B1400, B1426, B1898, B1954, B1957) read a moving branch (origin/main, a seat's branch) rather than a pinned commit; B1832's one such script was found rewriting its committed output after its branch moved, and was pinned. B1426 and B1957 are among the failures here; whether a moving branch is their cause is to be read, script by script, not assumed. Some of the 17 may read the live state on purpose] [carried at Review 88, 2026-11-27: the fresh clone of ed9660a9d (a3494f066) failed 9 of 9,402; run alone, seven still fail (B1306's slice D, B1421, B1266, B1462, B1957's three) and become the first known failures of T10 (P-810, M63); B618 and B1968 pass alone, flakes, debts of their own]
- [>] R87-7: the harvest-debt checker counts only a seat's index items as debt; the SM seat's fifteen commits of 2026-11-20 to 25 (ten relays, nine claim cards) stood as 'changed paths not mapped to an item' and no push was refused. The checker made to count a seat's new relay and claim files as debt, with a planted case (owner: cc, then the builder; source: harvest rows 2016, 2017) [carried at Review 88, 2026-11-27: the claim-card half passes to the queue's discovery (T3 landed; the runner owed); the relay half stands]

**anchor-commit: `36f9cc5c2`**


## Review 88 (entered 2026-11-27; B2018)

## In one minute
- **Why now, and in time:** opened at the 28th landing since Review 87's anchor 36f9cc5c2, before the 34th (R87-1 met).
- **What was read, and why not the arcs:** the window's five arcs, B2013 to B2017, are among main's seven trial cards, held with sealed natural plants for the framework's two blind banking seats; a review's reading would mend them before the trial and spoil it, so their reading is the trial (R88-2). Read instead: the window's process work, which no reader had read and on which the trial rests: the queue's code T1 to T6 and T1b as landed, its tests, the card's template, the three role pages, the seats' protocol page and the day's gate change.
- **The readers:** three sessions of main's own model family that wrote none of it, on a git-archive copy of 64cc951b3 cut into three folders, with eight planted faults (sha256 440211cdfc9192435a6665c482d4e2ecf74bdd872e6150c1b2d94b68f3d9f54c, fixed before reading). **Eight of eight were caught,** seven by reading and one by a test.
- **The findings:** real faults in the queue's code that main's line-by-line verification and its mutations had missed: a symlinked or attribute-rewritten decisive script runs other text than custody hashed; the failing control's imports are unguarded; a slow control or a heavy import skips the checks; a card's seat code is not tied to its branch; main's alias moves main's own card; a card can skip the peer offer; an effect need not name a code it touches; the firewall and the 19 miss common forms; a deleted card is not reported. Main reproduced each on the live tree with probes of its own (B2018's `probe_live.py`) and sent them to the builder (M64) as a patch the runner waits on (R88-1). On the pages, the failing control, custody, the premise rule, the firewall and the checks named for D6 to D8 differed from the code; mended in B2018.
- **The lesson:** a gate or a runner is verified by probing what it admits, with inputs made to pass it wrongly, not only by mutating its own tests (E52, the verifier defect; no new class).
- **The loop:** R87-1 and R87-5 met; R87-3, R87-4, R87-6, R87-7 and R86-1 to R86-4 carried; R85-2, R85-3, R85-4 and R85-5 reached their third carry and moved whole to register row P-881.

**The core, from `scripts/review/review_tools.py`:** the window 36f9cc5c2 to 64cc951b3, 28 merges, 5 arcs with a verdict (B2013 to B2017), the seeded sample all five; 27 unmerged leaves, all registered; 0 seals in the window; provenance 3,386 lines, 0 hits; LAW_MAP +6 rows; no new error class; no new unglossed word pair; 58 gates, each named by a test and each with a failing control; relays open 30 outbound and 207 inbound.

### Action items (Review 88)
- [>] R86-1: the counterfactual for B1971's cancellation: a sector-dependent Higgs (the down sector's triplet rotated by a small angle) shows whether V13's rate falls to the naive 1/2 (owner: cc; source: B1975) [carried at Review 87, 2026-11-26] [carried at Review 88, 2026-11-27: behind the framework, P-885]
- [>] R86-2: B1964 at order 9, and a uniform cusp limit for its lemma or the verdict re-graded to the lemma plus its height-30 check (owner: cc; source: B1975, reader A) [carried at Review 87, 2026-11-26] [carried at Review 88, 2026-11-27: behind the framework, P-885]
- [>] R86-3: agy-002's reduction behind B1973's cap re-derived on main (owner: cc; source: B1975, reader C) [carried at Review 87, 2026-11-26] [carried at Review 88, 2026-11-27: to enter as agy-002's card through the queue]
- [>] R86-4: this window read by sessions of the other model family, with plants (owner: cc; with R84-2 and R85-4) [carried at Review 87, 2026-11-26] [carried at Review 88, 2026-11-27: the trial's other-family peer, physical, reads main's seven cards]
- [x] R85-2: a lock that holds the counts in B1957's FINDINGS bullets against the harvest rows they summarise (owner: cc; source: B1960, finding C6) [carried at Review 86 and 87] [moved whole to register row P-881 at its third carry, Review 88, 2026-11-27]
- [x] R85-3: B1959's K5 and K6, and K2's eigenvalue count, put in its lock (owner: cc; source: B1960, findings B6 and B8) [carried at Review 86 and 87] [moved whole to register row P-881 at its third carry, Review 88, 2026-11-27]
- [x] R85-4: this window read by sessions of the other model family, with plants (owner: cc; with R84-2) [carried at Review 86 and 87] [moved whole to register row P-881 at its third carry, Review 88, 2026-11-27]
- [x] R85-5: the window's work outside the sample read by sessions that did not write it (owner: cc; with R84-5) [carried at Review 86 and 87] [moved whole to register row P-881 at its third carry, Review 88, 2026-11-27]
- [>] R87-3: why the halving fails when a factor 5 or 7 joins the 3-tower and survives the 2-part (B2012) (owner: cc; source: B2011, B2012) [carried at Review 88, 2026-11-27]
- [>] R87-4: a plant inside a dated note is given to a reader together with the arc the note cites (owner: cc; source: B2013's plants, R86-5) [carried at Review 88, 2026-11-27]
- [>] R87-6: the seven known failures of the fresh clone (B1306's slice D, B1421, B1266, B1462, B1957's three) mended, and the flakes B618 and B1968 settled; until then they are T10's first entries (owner: cc; source: R86-6, a3494f066) [carried at Review 88, 2026-11-27]
- [>] R87-7: the harvest-debt checker counts a seat's new relay files as debt, with a planted case; the claim-card half is the queue's discovery (owner: cc, then the builder; source: harvest rows 2016, 2017) [carried at Review 88, 2026-11-27]
- [x] R88-1: the builder's patch of Review 88's code findings (M64), with T7b, built, verified by main with probes of what each rule admits (B2018's and more of the kind), and landed before the intake runner (T7) lands (owner: the builder, then cc; source: B2018) [met 2026-11-27: T7b part 1, every item of M64 among them items 1 to 13, verified by Review 88's live probes and main's own and landed before the runner; the runner, part 2, held for the sandbox's /tmp and its probe (M68)]
- [>] R88-2: the window's five arcs, B2013 to B2017, read by the trial's two banking seats; if the trial has not run by Review 89, read by Review 89's readers (owner: cc; source: B2018) [carried at Review 89, 2026-11-27: the trial has not run, only because the runner's sandbox is with the builder; the arcs hold sealed natural plants, so a reading now would spoil the trial; to Review 90]
- [x] R88-3: main's seven trial cards filed on main before the runner's first round, so that they precede the seats' cards in the queue (owner: cc; source: B2018; discovery run without writing on 2026-11-27 would have made the agy lane's C64 Q0001) [met 2026-11-27: the seven cards at relays/claims/CLAIM_2026-11-27_B20nn_main_trial.md on main, naming ff85df4c7; the six light ones REPRODUCED under the queue's rerun, B2016 HEAVY; filed before any runner round]
- [x] R88-4: the seats' codes in a tracked table by branch, written by main from the seats' pages, for discovery to tie a card's code to the branch it is on (owner: cc, then the builder; source: B2018, reader A's 15th) [met 2026-11-27: queue/SEAT_CODES.json, landed at ff85df4c7, from the seats' pages; M65 to the builder]

**anchor-commit: `64cc951b3`**

## Review 89 (entered 2026-11-27; B2019)

## In one minute
- **Why now, and in time:** opened at the 20th landing since Review 88's anchor 64cc951b3, the threshold, before the 34th.
- **What was read, and why not the trial's arcs:** R88-2 sent B2013 to B2017 here if the trial had not run. It has not, only
  because the runner's sandbox is still with the builder, and those arcs and main's trial tools hold sealed natural plants,
  so a reading now would spoil the trial; R88-2 is carried to Review 90. Read instead: B2018 and the window's process work,
  the queue's code as landed after Review 88, T10's known-failures list and its gate, the two law-map screens and the eight
  rows mended in the window, B1957's convention check, the role pages and the register's 34 changed rows.
- **The readers:** three sessions of main's own model family that wrote none of it, on a git-archive copy of 47ece044b cut
  into three folders, with eight planted faults (sha256 5c5427cd44717178e642c3c97dbacc6081fba468328214490e5e5a813ed33d47,
  fixed before reading). **Six of eight were caught;** missed were a one-word flip in a dated law-map mend, given with the arc
  it cites (R87-4's case), and a test helper's "and" made "or".
- **The findings:** eleven held on the live tree.
  - Sent to the builder (M74): the rerun's `-E`, which defeats its pinned hash seed; two missing tests (a real
    non-ancestor, a swap along the list's history); a stale docstring.
  - Mended here: the stale screen never read its correction markers and skipped arcs without a verdict file; the
    dated-notes screen hid hits on any date; a law-map mend missing its arc's second clause; two register escalations that
    misstated their rows; an unclear decline; a miscount in B2018.
  - Main's own, found while checking: two point-debt tests failing unseen since the day's register work, mended, and now
    run by the landing (R89-3).
- **The lesson:** a dated mend is read clause by clause beside the sentence of its arc; being given the arc is not enough
  (R89-4; class E52, no new class).
- **The loop:** R87-4 and R89-3 met; R88-2, R87-3, R87-6 and R87-7 carried; R86-1 to R86-4 reached their third carry and
  moved whole to register row P-881.

**The core, from `scripts/review/review_tools.py`:** the window 64cc951b3 to 47ece044b, 20 merges, 1 arc with a verdict
(B2018), the seeded sample B2018; 28 unmerged leaves, all registered; 0 seals in the window; provenance 1,607 lines, 0 hits;
LAW_MAP +8 rows; no new error class; no new unglossed word pair; 59 gates, each named by a test and each with a failing
control.

### Action items (Review 89)
- [x] R86-1: the counterfactual for B1971's cancellation: a sector-dependent Higgs (the down sector's triplet rotated by a small angle) shows whether V13's rate falls to the naive 1/2 (owner: cc; source: B1975) [carried at Review 87 and 88] [moved whole to register row P-881 at its third carry, Review 89, 2026-11-27]
- [x] R86-2: B1964 at order 9, and a uniform cusp limit for its lemma or the verdict re-graded to the lemma plus its height-30 check (owner: cc; source: B1975, reader A) [carried at Review 87 and 88] [moved whole to register row P-881 at its third carry, Review 89, 2026-11-27]
- [x] R86-3: agy-002's reduction behind B1973's cap re-derived on main (owner: cc; source: B1975, reader C) [carried at Review 87 and 88] [moved whole to register row P-881 at its third carry, Review 89, 2026-11-27]
- [x] R86-4: this window read by sessions of the other model family, with plants (owner: cc; with R84-2 and R85-4) [carried at Review 87 and 88] [moved whole to register row P-881 at its third carry, Review 89, 2026-11-27]
- [>] R87-3: why the halving fails when a factor 5 or 7 joins the 3-tower and survives the 2-part (B2012) (owner: cc; source: B2011, B2012) [carried at Review 88, 2026-11-27] [carried at Review 89, 2026-11-27: behind the framework, P-885]
- [x] R87-4: a plant inside a dated note is given to a reader together with the arc the note cites (owner: cc; source: B2013's plants, R86-5) [carried at Review 88, 2026-11-27] [met at Review 89, 2026-11-27: plant B2 was given with B1658's FINDINGS, and missed; R89-4]
- [>] R87-6: the seven known failures of the fresh clone (B1306's slice D, B1421, B1266, B1462, B1957's three) mended, and the flakes B618 and B1968 settled; until then they are T10's first entries (owner: cc; source: R86-6, a3494f066) [carried at Review 88, 2026-11-27] [carried at Review 89, 2026-11-27]
- [>] R87-7: the harvest-debt checker counts a seat's new relay files as debt, with a planted case; the claim-card half is the queue's discovery (owner: cc, then the builder; source: harvest rows 2016, 2017) [carried at Review 88, 2026-11-27] [carried at Review 89, 2026-11-27]
- [>] R88-2: the window's five arcs, B2013 to B2017, read by the trial's two banking seats; if the trial has not run by Review 89, read by Review 89's readers (owner: cc; source: B2018) [carried at Review 89, 2026-11-27: the trial has not run, only because the runner's sandbox is with the builder; the arcs hold sealed natural plants; to Review 90]
- [x] R89-1: the builder's four from Review 89 (M74): the rerun without `-E`, so its hash seed holds, tested on a script that prints a set of strings; a test of discovery's ancestor rule with a real non-ancestor; a test of a swap along the known-failures list's history; `baseline.py`'s docstring (owner: the builder, then cc; source: B2019) [met 2026-11-28: the builder's patch 0005, verified and landed; harvest row 2062]
- [x] R89-2: the 51 law-map rows the mended screens now name, outside the trial's arcs, judged at source as the day's 69 were (owner: cc; source: B2019, P-589) [met 2026-11-28: 9 mended in place with their dated notes, 42 current, none unsure; P-589's note]
- [x] R89-3: the point-debt gate's tests run at every landing that touches the register, its gate or the test (owner: cc; source: B2019) [met 2026-11-27: the landing tool runs `tests/test_point_debt_gate.py` then, and both tests that had failed unseen are mended]
- [x] R89-4: a reader of a dated mend sets each of its clauses beside the arc's sentence, and says so in its report; the next review's brief asks it (owner: cc; source: B2019's plant B2, R87-4) [met at Review 90, 2026-11-29: reader C set each clause beside its arc for all ten rows changed in the window, said so row by row, and caught plant C4, a clause swapped in a dated mend]

**anchor-commit: `47ece044b`**

## Review 90 (entered 2026-11-29; B2020)

## In one minute
- **Why now, and late:** opened only when the gate refused the push of the 41st landing since Review 89's anchor
  `47ece044b`; the count was not read at the landings before it, a fifth time (R90-5).
- **What was read, and why not the trial's arcs:** the framework's landings of the window (T7b to T12, main's M76 to M87),
  the law map's ten rows changed in the window with the arcs they cite, main's two frontier cards with their scripts, and
  B2019. The trial's arcs B2013 to B2017, main's trial tools and the plant ledger's files hold the trial's sealed plants and
  its round 1 has not ended; R88-2 is carried to Review 91.
- **The readers:** three sessions of main's own model family that wrote none of it, on a git-archive copy of `a2229a93f` cut
  into three folders, with nine planted faults (sha256 ffe5493aeb1b619abe21309991222d47fe60974fb1f379f449aea5dfb8fa6317,
  fixed before reading). **Eight of nine were caught;** the one missed was main's fault: a planted sentence in the hand
  card's effect with a true reading (R90-4). Reader C met R89-4 and caught a clause swapped in a dated mend, the shape
  Review 89 missed.
- **The findings, held on the live tree:**
  - Mended here: main's hand card checked its product only to the nearest integer (now within 1e-9) and named "each double
    tick" where three were run; the B1953 row's "every test fails" (the up sector's pointwise law holds); the lane survey
    counting the queue's branch; B1457's test asking an eight-digit pin.
  - Held and owed: main's card Q0052 (the whole's chiral blindness), in the queue, asserts less than it claims (the triple's
    modes and sector printed, not asserted; the ninth roots on one bundle); said here in the open, since the queue has no
    path for a seat to withdraw its card (R90-2).
  - Sent to the builder (M88): the queue's code findings of readers A and B, among them a card settled twice still moving
    by its first entry where the README says it moves nothing, the relay-debt receipt reading a record on any branch, a
    landing's folder taken from its first file, `./` escaping the reach check, a note's fields pasted unchecked into a card
    text; and a withdrawal path (R90-1).
- **The fresh clone:** the landing of Q0008 ran the full suite on a fresh clone of `344e75de9`: 17 failing and refused; the
  new ones were main's landing folder (no seen-first section, no triage), the queue's lane and the nine-digit pin (mended),
  and three that pass on the live tree. It lands again with its folder mended (P-869).
- **The loop:** R89-4 met; R88-2 carried; R87-3, R87-6 and R87-7 reached their third carry and moved whole to register row
  P-881.

**The core, from `scripts/review/review_tools.py`:** the window 47ece044b to a2229a93f, 41 merges, 1 arc with a verdict
(B2019), the seeded sample B2019; 29 unmerged leaves, all registered; 0 seals in the window; provenance 2,158 lines, 0 hits;
LAW_MAP +10 rows; no new error class; no new unglossed word pair; 60 gates, each named by a test and each with a failing
control.

### Action items (Review 90)
- [x] R87-3: why the halving fails when a factor 5 or 7 joins the 3-tower and survives the 2-part (B2012) (owner: cc; source: B2011, B2012) [carried at Review 88 and 89] [moved whole to register row P-881 at its third carry, Review 90, 2026-11-29]
- [x] R87-6: the seven known failures of the fresh clone (B1306's slice D, B1421, B1266, B1462, B1957's three) mended, and the flakes B618 and B1968 settled; until then they are T10's first entries (owner: cc; source: R86-6, a3494f066) [carried at Review 88 and 89] [moved whole to register row P-881 at its third carry, Review 90, 2026-11-29]
- [x] R87-7: the harvest-debt checker counts a seat's new relay files as debt, with a planted case; the claim-card half is the queue's discovery (owner: cc, then the builder; source: harvest rows 2016, 2017) [carried at Review 88 and 89] [moved whole to register row P-881 at its third carry, Review 90, 2026-11-29]
- [>] R88-2: the window's five arcs, B2013 to B2017, read by the trial's two banking seats; if the trial has not run by Review 89, read by Review 89's readers (owner: cc; source: B2018) [carried at Review 89, 2026-11-27: the trial has not run, only because the runner's sandbox is with the builder; the arcs hold sealed natural plants; to Review 90] [carried at Review 90, 2026-11-29: the trial's round 1 runs and has not ended; to Review 91]
- [x] R90-1: the builder's batch from Review 90 (M88): readers A's and B's findings in the queue's code, each confirmed by a failing test before it is mended, and a path for a seat to withdraw its own card (owner: the builder, then cc; source: B2020) [met at Review 91, 2026-11-29: the builder's M88 to M92 landed, Review 90's findings in the queue's code each planted red first, and the withdrawal path; B2021]
- [x] R90-2: main's card Q0052 mended: its script asserts what its card claims (the exceptional triple's modes and its sector on each bundle; the ninth-root cosines on every bundle, with their signs, to four decimals), withdrawn and refiled when the path exists, or filed as a second card that names it (owner: cc; source: B2020, reader C) [met 2026-11-29: Q0052 withdrawn by WITHDRAW_Q0052.json; its place taken by the card asserting each clause, VERIFIED as Q0075]
- [>] R90-3: B533's FINDINGS § 2, headed "all five matrices are GL(4, Z)-conjugate", checked against its conjugators, which name four types (owner: cc; source: B2020, reader C) [carried at Review 91, 2026-11-29: not yet read]
- [x] R90-4: each planted fault is checked, before the list is sealed, to be false under every reading of its sentence (owner: cc; source: B2020's plant C2) [met at Review 91, 2026-11-29: each of its nine plants checked false under every reading before the seal; all nine caught]
- [x] R90-5: main's push to main prints the review's count in the same command, and a review is opened at 34 (owner: cc; source: B2020, the fifth late opening) [met 2026-11-29: the review-opened gate (M93) refuses a push from the 34th merge without an opened block; Review 91 opened at the 28th]

**anchor-commit: `a2229a93f`**

## Review 91 (entered 2026-11-29; B2021)

Opened 2026-11-29 at the 28th merge:

- **held head:** `c2cedf651`
- **plants, SHA-256:** `ae11e92713855ccb245bf945d2ff0c0fe8fe0127d4c8fbd8daceb3924588eef9`

Opened at the 28th merge since Review 90's anchor `a2229a93f`, before the gate's 34 (R90-5 met in its first window). The
window: the framework's landings of M88 to M97 (a seat's withdrawal, a premise ended unbanked, the landing's LATEST line,
a re-offer, a settled split's landing, a heavy rerun's limit, Review 90's findings in the queue's code, the review-opened
gate), main's settlements of five splits, main's two refiled cards and its two withdrawals, and B2020. Three cold readers
read a git-archive copy of the held head with nine sealed plants; the trial's arcs and the plant ledger are not read.

## In one minute
- **In time:** opened at the 28th merge since Review 90's anchor `a2229a93f`, before the review-opened gate's 34 (R90-5).
- **The readers:** three sessions of main's own model family that wrote none of it, on a git-archive copy of `c2cedf651`
  cut into three folders, with nine planted faults, each checked false under every reading before the seal (R90-4).
  **Nine of nine were caught.**
- **Main's own faults, mended or corrected:** P-882's note on Q0072, cited by the card that replaced it, was never
  written (main's edit set the cell that held it to the date; written now); three of main's five settlement reasons say
  more than their verdicts (Q0025: one seat did recompute the bundled parts; Q0069: one seat rebuilt two of the three
  objects; Q0059: the grading's 48 counts the 8 Cartan directions), the outcomes standing by the file's rule; the chiral
  cards' misquote of LISTENING 28.
- **Held for the trial's ledger:** P-882's note for B2015 against B2011's corrected note (R91-3).
- **To the builder (M98):** a card settled twice still moving by its second entry when its first is invalid;
  `plants.measure` ignoring a plant's stage (before the trial's ledger opens); a rebased landing rechecking neither its
  settlement nor "landed already"; and the rest of readers A's and B's findings (R91-1).
- **The fresh clone:** the C8 landing's two runs found two locks, B1965's and B1968's, failing only inside the full suite;
  they pass alone; the builder bisects (M96, R91-2).
- **The loop:** R90-1, R90-2, R90-4 and R90-5 met; R90-3 carried; R88-2 reached its third carry and moved whole to P-881.

**The core, from `scripts/review/review_tools.py`:** the window a2229a93f to c2cedf651, 27 merges on the first-parent line
(28 with the opening), 1 arc with a verdict (B2020), the seeded sample B2020; 0 seals in the window; provenance 949 lines,
0 hits; LAW_MAP +1 row; no new error class; no new unglossed word pair; 61 gates, each named by a test and each with a
failing control.

### Action items (Review 91)
- [x] R88-2: the window's five arcs, B2013 to B2017, read by the trial's two banking seats; if the trial has not run by Review 89, read by Review 89's readers (owner: cc; source: B2018) [carried at Review 89, 2026-11-27: the trial has not run, only because the runner's sandbox is with the builder; the arcs hold sealed natural plants; to Review 90] [carried at Review 90, 2026-11-29: the trial's round 1 runs and has not ended; to Review 91] [moved whole to register row P-881 at its third carry, Review 91, 2026-11-29]
- [>] R90-3: B533's FINDINGS § 2, headed "all five matrices are GL(4, Z)-conjugate", checked against its conjugators, which name four types (owner: cc; source: B2020, reader C) [carried at Review 91, 2026-11-29: not yet read] [carried at Review 92, 2026-12-01: not yet read; its second carry]
- [x] R91-1: the builder's batch from Review 91 (M98): readers A's and B's findings in the queue's code, each confirmed by a failing test before it is mended; plants.measure's stage first, before the trial's ledger opens (owner: the builder, then cc; source: B2021)
- [x] R91-2: the locks of B1965 and B1968, which fail only inside the full suite, mended at their cause, so that a landing's fresh clone passes (owner: the builder, then cc; source: M96, B2021)
- [>] R91-3: P-882's note for B2015 (the rate exact at 625) set beside B2011's corrected note (625 modulo three primes) when the trial's plant ledger opens (owner: cc; source: B2021, reader C) [carried at Review 92, 2026-12-01: the trial's ledger has not opened]

**anchor-commit: `c2cedf651`**

## Review 92 (entered 2026-12-01; B2022)

Opened 2026-12-01 at the 34th merge:

- **held head:** `aee35ccb3`
- **plants, SHA-256:** `7ebfa2ee702495351c01a594ebcc24faf53f5c2fe30359b10621948532246929`

Opened at the 34th merge since Review 91's anchor `c2cedf651`, when the review-opened gate refused a push: main did not
open it by the 30th merge, as its own practice says (R90-5's gate held). The window: the framework's landings M98 to M102
(a plant counted against its stages; Review 91's findings in the queue's code; a banking seat's script exits 0 when it
ran; a correction of a sealed verdict's script and a substitute banking seat; each card's text on the queue's branch; a
refiled premise read through its refile), main's settlements of sixteen splits, the third banking seat's page and routes,
the census frozen on main, the heavy reruns of Q0049 and Q0121, the roadmap round and the roadmap the author locked
(P-887), and the corrections of P-886. Three cold readers read a git-archive copy of the held head in three folders with
nine sealed plants; the trial's arcs and the plant ledger are not read.

## In one minute
- **Late, at the gate:** opened at the 34th merge since Review 91's anchor `c2cedf651`, when the review-opened gate refused
  a push; main's practice of opening by the 30th was not kept in a day of about thirty landings.
- **The readers:** three sessions of main's own model family that wrote none of it, on a git-archive copy of `aee35ccb3`
  cut into three folders, with nine planted faults, each checked to apply exactly once before the seal.
  **Nine of nine were caught**, no clean part reported as planted.
- **To the builder (M104):** the listener keys its routes by card, so a card routed twice goes to its last substitute
  where the round routes it to neither, and a refused route's substitute is still asked; a refile test accepts either
  card for a loop and cannot fail (R92-1).
- **Main's own, corrected:** its roadmap plan quoted the count of 2026-11-14 (eleven borrowed, nine chosen) where the
  locked roadmap holds twelve borrowed, eleven chosen.
- **The loop:** R91-1 and R91-2 met; R90-3 (its second carry) and R91-3 carried.

**The core, from `scripts/review/review_tools.py`:** the window c2cedf651 to the opening's 71b7b1475, 36 commits on the
first-parent line, 1 arc with a verdict (B2021), the seeded sample B2021; 0 seals in the window; provenance 2,020 lines,
0 hits; LAW_MAP +0 rows; no new unglossed word pair; 62 gates, each named by a test.

### Action items (Review 92)
- [x] R90-3: B533's FINDINGS § 2, headed "all five matrices are GL(4, Z)-conjugate", checked against its conjugators, which name four types (owner: cc; source: B2020, reader C) [carried at Review 92, 2026-12-01: not yet read; its second carry] [resolved at Review 93, 2026-12-01: type 4's matrix is 5 x 5, so 'all five' overstated; a dated correction in B533 says the four 4 x 4 types are conjugate (B2023)]
- [>] R91-3: P-882's note for B2015 (the rate exact at 625) set beside B2011's corrected note (625 modulo three primes) when the trial's plant ledger opens (owner: cc; source: B2021, reader C) [carried at Review 92, 2026-12-01: the trial's ledger has not opened] [carried at Review 93, 2026-12-01: the trial's ledger has not opened; its second carry]
- [x] R92-1: the builder's batch from Review 92 (M104): the listener's routes read through the round's reader and refusals; the refile test's loop case made to fail on a wrong answer; each confirmed by a failing test before it is mended (owner: the builder, then cc; source: B2022, reader A) [met at 42dbed62b, 2026-12-01: both mended, each confirmed by a failing test]

**anchor-commit: `aee35ccb3`**

## Review 93 (entered 2026-12-01; B2023)

- **held head:** `d10e0bd11`
- **plants, SHA-256:** `ad0b9a07c26a4a9548b1d8c95720617d3e19a68ca6e9dbadc312d6a52b4b994c`

Opened at the 26th merge since Review 92's anchor `aee35ccb3`, before the gate, with room for its own landings (the
lesson of Reviews 81 to 92). The window holds:
- the framework's landings M103 to M108: the roadmap's rule 4 in the queue and the effects count; B618's whole scan to the
  slow lane; the banking worklist and the residual-bound correction, with its two more cases; a post hoc peer grade; a
  refile offered by the round's rule; Review 92's two mends;
- main's settlements of Q0068, Q0116, Q0122, Q0128, Q0146 and Q0081;
- main's own Q0121 and Q0006 withdrawn and refiled as Q0166, and the heavy reruns of Q0050, Q0118 and Q0166;
- row 1's census data frozen on main with main's spot-check;
- the routes to the third banking seat (eleven, then nineteen), the hand offers;
- the count's draft brought up to date, and main's messages to the seats, step 3's hand-over among them.

Three cold readers read a git-archive copy of the held head in three folders, with nine sealed plants: A, the queue's code
changed in the window with its tests; B, the frozen data, the routes, the offers, the heavy reruns and the withdrawals; C,
main's prose: the settlements' reasons, the count's draft, the roadmap and main's messages. The trial's arcs and the plant
ledger are not read.

## In one minute
- **Before the gate:** opened at the 26th merge since Review 92's anchor `aee35ccb3`, with room for its own landings.
- **The readers:** three sessions of main's own model family that wrote none of it read a git-archive copy of
  `d10e0bd11`, cut into three folders, with nine planted faults, each checked to apply exactly once before the seal.
  **Eight of nine were caught,** and no clean part was reported as planted.
- **The miss is a finding:** with plant A2 (the path-keyed offer read before the card's own) applied to a copy, all 16
  offers tests pass. The refile-offer test cannot see the fault it was written for (R93-1, to the builder, M111).
- **Main's own, corrected:** the count draft's root cell cited Q0119 as REPRODUCED after it was returned and refiled
  (now Q0168). B533's "all five matrices are GL(4, Z)-conjugate" now says the four 4 × 4 types (R90-3, resolved).
- **The loop:** R92-1 met; R90-3 resolved; R91-3 carried (its second carry).

**The core, from `scripts/review/review_tools.py`:**
- the window aee35ccb3 to the opening's 18cbd7853, 27 commits on the first-parent line;
- 1 arc with a verdict (B2022), which is the seeded sample;
- 0 seals in the window; provenance 1,618 lines, 0 hits; LAW_MAP +0 rows; no new unglossed word pair;
- 62 gates, each named by a test.

### Action items (Review 93)
- [x] R91-3: P-882's note for B2015 (the rate exact at 625) set beside B2011's corrected note (625 modulo three primes) when the trial's plant ledger opens (owner: cc; source: B2021, reader C) [carried at Review 92, 2026-12-01: the trial's ledger has not opened] [carried at Review 93, 2026-12-01: the trial's ledger has not opened; its second carry] [moved whole to P-882 at Review 94, 2026-12-02: its third carry; it waits on the trial's plant ledger opening, an event, not work (B2024)]
- [x] R93-1: the builder's batch from Review 93 (M111): an offers test with a card holding both its own offer and a path-keyed offer at the same branch and path, naming another peer, which fails when the path-keyed offer is read first; confirmed failing with the fault before it is mended (owner: the builder, then cc to land; source: B2023, plant A2's miss) [met at 798dc26a4, 2026-12-02: the new case fails with the reversed line and passes with M108's]

**anchor-commit: `d10e0bd11`**

## Review 94 (entered 2026-12-02; B2024)

- **held head:** `21df78ab3`
- **plants, SHA-256:** `ddfb8fe10ff4a855e3fa6c25a0fc99406094f576b77c348cac10ea65de3828e6`

Opened at the 29th merge since Review 93's anchor `d10e0bd11`, before the gate. The window holds:
- Review 93's opening and entry (B2023);
- the framework's landings M110 to M114: the depth's code C10 at one point only; the effects count as a file; the
  runner's decisive lines kept; the offers test that sees its own fault; an offer binding one card; a card offered out of
  the rotation drafted again; an abstention that routes itself;
- the relay ledger's 92 coming rows, 76 settled by the builder's evidence and two by main, with main's own stale relays
  escalated;
- the routes to sm3 at V1's word, the re-pointed offers, and the dated note on B1932's four edge points;
- B533's correction and the SM ledger's currency note;
- the count's draft brought up to date with the banked census (Q0168, Q0169), the dimension gate, step 3's Schur
  complement and the restored effects section;
- main's messages to the seats.

Three cold readers read a git-archive copy of the held head in three folders, with nine sealed plants: A, the queue's code
and the scoreboard check changed in the window, with their tests; B, the routes, the offers, the banking seats, the relay
ledger and B1932's edge-point evidence; C, main's prose: the count's draft with the cards it cites, B2023, B533's
correction, the SM ledger's note and main's messages. The trial's arcs and the plant ledger are not read.

## In one minute
- **Before the gate:** opened at the 29th merge since Review 93's anchor `d10e0bd11`.
- **The readers:** three sessions of main's own model family that wrote none of it read a git-archive copy of
  `21df78ab3`, cut into three folders, with nine planted faults, all checked before any was written. **Nine of nine were
  caught**, and no clean part was reported as planted.
- **Main's own, corrected:**
  - the SM ledger's "no value committed", carried into main's own note of the day;
  - step 6's co-signed floor, missing from the count;
  - a banked relay still listed as open.
- **To the builder (M115):** a docstring of `custody.py` behind its code (R94-1).
- **The loop:** R93-1 met; R91-3 moved whole to P-882 at its third carry, since it waits on an event.

**The core, from `scripts/review/review_tools.py`:**
- the window d10e0bd11 to the opening's 52291a101, 30 commits on the first-parent line;
- 1 arc with a verdict (B2023), the seeded sample;
- 0 seals in the window; provenance 1,232 lines, 0 hits; LAW_MAP +0 rows; no new unglossed word pair;
- 62 gates, each named by a test.

### Action items (Review 94)
- [x] R94-1: the builder's M115: `scripts/queue/custody.py`'s opening docstring names every kind `WHATS` admits (owner: the builder, then cc to land; source: B2024, reader A)

**anchor-commit: `21df78ab3`**

## Review 95 (opened 2026-12-02)

- **held head:** `ad85611a8`
- **plants, SHA-256:** `870ef893133ca8dc070d43dd1414d8c5621b3758c4c29afbb5772aaaeaa6bd0c`

Opened at the 27th landing since Review 94's anchor `21df78ab3`, before the gate. The window holds:
- Review 94's opening and entry (B2024);
- the framework's landings M115 to M118: custody's eight kinds, the banked cards by joint, a split that settles itself
  after six hours, a seen-first advisory for a numbered line;
- the settlements Q0155, Q0178, Q0017 and Q0187, and the mended signatures;
- the roadmap's rule 4 amended by the author's word (listening ends in silence);
- Listening 32 (B2025) with its dated notes, the seats' blind checks and cards entered in it;
- main's messages to the seats.

Three cold readers read a git-archive copy of the held head in three folders, with sealed plants:
- A: the queue's code and the gates changed in the window, with their tests;
- B: the queue's files, the seats' pages, the roadmap and the relay ledger;
- C: B2025, with B2003 and B2009 that it rests on, and B2024 as the seeded sample.

The plant ledger is not read.

## Review 95 (entered 2026-12-02; B2026)

- **held head:** `ad85611a8`
- **plants, SHA-256:** `870ef893133ca8dc070d43dd1414d8c5621b3758c4c29afbb5772aaaeaa6bd0c`

## In one minute
- **Before the gate:** opened at the 27th landing since Review 94's anchor `21df78ab3`.
- **The readers:** three sessions of main's own model family that wrote none of it read a git-archive copy of
  `ad85611a8`, cut into three folders, with nine planted faults, all checked before any was written. **Nine of nine were
  caught**, and no clean part was reported as planted.
- **Main's own, corrected:**
  - B2025's count of failed predictions (three, not two);
  - B2025's one-line claim, wider than its table;
  - eleven relay escalations that stated a coming date as past.
- **To the builder (M120):** the pinned view's fallback to the moving queue (R95-1); the schema's blindness to the six
  hours (R95-2).
- **The loop:** R94-1 met (M115, 6df699387).

**The core, from `scripts/review/review_tools.py`:**
- the window 21df78ab3 to the opening's 71e0686f7, 28 commits on the first-parent line;
- 2 arcs with a verdict (B2024, the seeded sample; B2025);
- 0 seals in the window; provenance 1,952 lines, 0 hits; LAW_MAP +1 row; no new unglossed word pair;
- 62 gates, each named by a test.

### Action items (Review 95)
- [x] R94-1: custody's docstring (M115, landed at 6df699387)
- [x] R95-1: the builder's M120: under `--as-pinned`, a pinned commit that cannot be read keeps the view as it stands, never a build from the moving queue (owner: the builder, then cc to land; source: B2026, reader A)
- [x] R95-2: the builder's M120: the schema checks that a runner-made RETURNED on a seat's split comes at least SPLIT_HOURS after the split and names no settlement (owner: the builder, then cc to land; source: B2026, reader A)

**anchor-commit: `ad85611a8`**

## Review 96 (opened 2026-12-03)

- **held head:** `b74683c31`
- **plants, SHA-256:** `637a728a65a06cef16864de8fdc2ff97f2e041be34d54b68d80bd5a3d4fcda9f`

Opened when the gate refused the 34th landing since Review 95's anchor `ad85611a8`; main should have opened it some
landings earlier. The window holds:
- Review 95's entry (B2026);
- the framework's landings M120 to M126:
  - the pinned view that keeps itself;
  - the schema's six hours;
  - the count's three edits;
  - the heard ledger's advisory;
  - the figures module (style, plate, advisory, the seats' data form, the kinds);
  - the gallery page;
  - B844's mended test;
  - named plates that keep the manifest;
- the ledger of heard behaviour, its three cold wall readings, and the listening cards and withdrawals;
- Listening 33 and its plates;
- sm3's lane registered;
- the figures rule in WORKING_RULES;
- main's messages to the seats.

Three cold readers read the held head in three folders, built by the review-opening kit (M119), every plant checked
before any was written:
- A: the code and tests changed in the window;
- B: the heard ledger, WORKING_RULES, the seats' pages, the count's draft and the ledger of walls;
- C: the figures (specs, plates, data, manifest), B2025 with its dated notes, and B2026 as the seeded sample.

The plant ledger is not read.

## Review 96 (entered 2026-12-03; B2027)

- **held head:** `b74683c31`
- **plants, SHA-256:** `637a728a65a06cef16864de8fdc2ff97f2e041be34d54b68d80bd5a3d4fcda9f`

## In one minute
- **At the gate:** opened when the gate refused the 34th landing since Review 95's anchor `ad85611a8`; it should have
  been opened earlier.
- **The readers:** three sessions of main's own model family that wrote none of it read a git-archive copy of
  `b74683c31`, cut into three folders by the review-opening kit, with nine planted faults, all checked before any was
  written. **Nine of nine were caught**, and no clean part was reported as planted.
- **Main's own, corrected:**
  - four plate captions that misread their data;
  - S_4 "at every odd N" in three places;
  - M110 repeating M103 with different words;
  - a stale count and a missing citation in B2025;
  - the first wall reading's "all conditional";
  - plate data asked of only one seat.
- **Withdrawn:** one reader's item, already settled by Review 95 (the orbit has 8 points at mod 9).
- **To the builder (M128):** R96-1 to R96-6, on the figures module and the count's draft.
- **The loop:** R95-1 and R95-2 met (M120, f571a6953).
- **Entered with it:** the fourth wall reading of H46 to H51. None opens or moves a wall, and H8's conditional move falls.

**The core, from `scripts/review/review_tools.py`:**
- the window ad85611a8 to the opening's 87eef6b54, 35 commits on the first-parent line (34 to the held head);
- 1 arc with a verdict (B2026, the seeded sample);
- 0 seals in the window; provenance 1,375 lines, 0 hits; LAW_MAP +0 rows; no new unglossed word pair;
- 62 gates, each named by a test.

### Action items (Review 96)
- [x] R95-1: the pinned view keeps itself (M120, landed at f571a6953)
- [x] R95-2: the schema holds the six hours (M120, landed at f571a6953)
- [x] R96-1: the builder's M128: `plate.py` with no names keeps the manifest whole when a spec is refused (owner: the builder, then cc to land; source: B2027, reader A)
- [x] R96-2: the builder's M128: `plate.py` refuses, never a traceback, on errors that are not ValueError; `heard` and seat data checked for type and NaN (owner: the builder, then cc to land; source: B2027, reader A)
- [x] R96-3: the builder's M128: `named_in_record` keeps paths inside the repository (owner: the builder, then cc to land; source: B2027, reader A)
- [x] R96-4: the builder's M128: `style.py`'s digits, tiny ticks, docstring and log-axis bars (owner: the builder, then cc to land; source: B2027, reader A)
- [x] R96-5: the builder's M128: the two drawing tests fail on a stale plate whose source is readable on main (owner: the builder, then cc to land; source: B2027, reader A)
- [x] R96-6: the builder's M128: the count's draft reconciles its Higgs-bit rows against Q0088 and states Q0148's bits against its switches (owner: the builder, then cc to land; source: B2027, reader B)
- R96-1 to R96-6 met: M128, landed at 280561bec (2026-12-03).

**anchor-commit: `b74683c31`**

## Review 97 (opened 2026-12-03)

- **held head:** `9731bb07e`
- **plants, SHA-256:** `c8c732fd8ca0c739c2efe99545db6b9ecc559af5c5c9882b805d98c4744ec279`

Opened when the gate refused the 38th landing since Review 96's anchor `b74683c31`. Main missed the count again, and
should have opened it by the 34th.

**The window holds:**
- Review 96's entry (B2027);
- the framework's landings:
  - M127, the gallery's page contract;
  - M128, Review 96's items;
  - M129, stated dependencies read stripped;
  - M130, a verified card's scope beside it;
- the fourth, fifth and sixth cold wall readings;
- Listenings 34 to 37, with their plates and post hocs;
- Q0120 settled VERIFIED by main's own recomputation;
- sm3's questions answered;
- the physical seat's Q0125 scope carried;
- chat1's CH-V3b, CH-V3c and A129 entered;
- main's messages to the seats.

**The readers.** Three cold readers read the held head in three folders, built by the review-opening kit, with every
plant checked before any was written:
- A: the code, the queue files and the tests changed in the window;
- B: the heard ledger, the seats' pages, the settlements, the count's draft and the ledger of walls;
- C: Listenings 34 to 37, and B2027 as the seeded sample.

The plant ledger is not read.

## Review 97 (entered 2026-12-03; B2028)

- **held head:** `9731bb07e`
- **plants, SHA-256:** `c8c732fd8ca0c739c2efe99545db6b9ecc559af5c5c9882b805d98c4744ec279`

## In one minute
- **At the gate:** opened when the gate refused the 38th landing since Review 96's anchor `b74683c31`; main missed the
  count again.
- **The readers:** three sessions of main's own model family that wrote none of it read a git-archive copy of
  `9731bb07e`, cut into three folders by the review-opening kit, with nine planted faults, all checked before any was
  written. **Nine of nine were caught**, and no clean part was reported as planted.
- **Main's own, corrected:**
  - an isospectral-class congruence written as if it held for all classes;
  - counts that did not say what they leave out;
  - Listening 34's loose wording;
  - the Pisano reading at n = 2;
  - three older ledger lines (H3, H36, H37's convention);
  - M116's pointer;
  - Q0059's settlement counting the algebra's 248 as roots.
- **To the builder (M131):** R97-1 to R97-4, in the gallery, the style module and the scope schema.
- **The loop:** R96-1 to R96-6 met at Review 96's entry (M128).

**The core, from `scripts/review/review_tools.py`:**
- the window `b74683c31` to the held head, 38 commits on the first-parent line;
- arcs with a verdict: B2027 (the seeded sample);
- 62 gates, each named by a test.

### Action items (Review 97)
- [x] R97-1: the builder's M131: `gallery.build` refuses, never a traceback, on a malformed manifest entry (owner: the builder, then cc to land; source: B2028, reader A)
- [x] R97-2: the builder's M131: `gallery.slug` gives distinct lines distinct anchors (owner: the builder, then cc to land; source: B2028, reader A)
- [x] R97-3: the builder's M131: `style.fmt`'s docstring says where exponents begin (owner: the builder, then cc to land; source: B2028, reader A)
- [x] R97-4: the builder's M131: a scope entry for a card hidden by a refile is refused or shown on the refile, never silent (owner: the builder, then cc to land; source: B2028, reader A)
- R97-1 to R97-4 met: M131, landed at a090f603f (2026-12-03).

**anchor-commit: `9731bb07e`**

## Review 98 (opened 2026-12-23)

- **held head:** `850bc8eab`
- **plants, SHA-256:** `3b1da7f3082a6c211cf6d098bf88bd5b839da0bb592cf26b5e4921914f6f9e3f`

Opened at the 30th landing since Review 97's anchor `9731bb07e`, before the gate's limit of 34. A first plant list was
discarded before any reader reported: main's first briefs gave examples that resembled some of its plants. The readers
were stopped, the folders built again from a new list, and the briefs made neutral.

**The window holds:**
- Review 97's entry (B2028), and its items landed by the builder (M131, M132);
- main's return on 2026-12-22, with the harvest of the seats' work from 2026-12-03 to 2026-12-22;
- B2029 to B2034, the dictionary line, now on hold;
- B2035 to B2042, the wave: its symmetry group, its sixteen kin and their reading, its flow, the bundles at levels 2 and 4,
  the second wave's closed form, the waves of sqrt2 and sqrt6, and four waves from no Hecke character;
- GENESIS v1.70's two forks, FK17 and FK18;
- the banking seats' five questions answered, two of their refusals main's doing, and the routes' rule mended;
- two tests red since November brought to the record's present;
- main's messages to the seats.

**The readers.** Three cold readers read the held head in three folders built by the review-opening kit, with every
plant checked before any was written:
- A: the code, the queue files and the tests changed in the window;
- B: the heard ledger, the path page, GENESIS, the seats' pages and the count's draft;
- C: B2029 to B2042, the window's arcs, as the seeded sample.

The plant ledger is not read.

## Review 98 (entered 2026-12-23; B2043)

- **held head:** `850bc8eab`
- **plants, SHA-256:** `3b1da7f3082a6c211cf6d098bf88bd5b839da0bb592cf26b5e4921914f6f9e3f`

## In one minute
- **In time:** opened at the 30th landing since Review 97's anchor, before the gate's limit. A first plant list was
  discarded before any reader reported (main's first briefs resembled some of its plants).
- **The readers:** three sessions of main's own model family that wrote none of it read a git-archive copy of `850bc8eab`
  in three folders, with nine planted faults. **Nine of nine were caught.** One clean part was reported (FK18, not a fault).
- **Main's own, corrected (twenty):** a lock clause main's own mend had put inside a comment; the path page's stale and
  overstated lines; the heard ledger's stale line; M48's count and M101's; B2039's swapped cells; B2041's overstated
  agreement, incomplete list and dropped "prime"; B2042's misstated thresholds, a citation, a count of extensions and a
  count of waves; B2033's height range and stale verdict; B2032's verdict and B2031's note after B2034; B2037's lock.
- **To the builder (M134):** R98-1 to R98-3.

**The core, from `scripts/review/review_tools.py`:**
- the window `9731bb07e` to the held head, 30 commits on the first-parent line;
- arcs with a verdict: 15 (B2028 to B2042); the seeded sample, B2030, B2032, B2034, B2037 and B2040, read in full by reader C
  among the fourteen it read;
- 62 gates, each named by a test; three new word pairs not in TERMINOLOGY.md ("zero point's", "numerical data-free", "checks
  numerical"), left as found.

### Action items (Review 98)
- [x] R98-1: [done: the builder's M134, landed at S307g, 2026-12-23; CHANGELOG, "R98-1"; closed at Review 99] harvest_debt's check of disabled remotes is run by its test, not by the gate's own run: wire it in, or say it is the test's only (owner: the builder, then cc to land; source: B2043, reader A)
- [x] R98-2: [done with it; CHANGELOG, "R98-2"; closed at Review 99] style.log_ticks gives 9 ticks over 14 decades against LOG_TICKS = 8 (owner: the builder, then cc to land; source: B2043, reader A)
- [x] R98-3: [done with it; CHANGELOG, "R98-3"; closed at Review 99] test_review97_m131's last assertion's comment says it reads an entry from the file, and it does not (owner: the builder, then cc to land; source: B2043, reader A)
- [x] R98-4: main's corrections to its own record, twenty, each dated (owner: cc; source: B2043, readers A, B and C)
- [x] R98-5: [decided at Review 99: it stays as found. The card was withdrawn, so the entry moves nothing; the file's own note keeps the rule that main does not settle its own cards] queue/SETTLEMENTS.json keeps an entry that names main as the settler of its own card Q0006, withdrawn at 0722beb49; it moves nothing and stays as found unless the file's rule says otherwise (owner: cc; source: B2043, reader A)

**anchor-commit: `850bc8eab`**

## Review 99 (opened 2026-12-24)

- **held head:** `9eab2b95f`
- **plants, SHA-256:** `76f019885c72c9432c9dc4506ac4333cced187343b110dbc185818def6b71eaf`

Opened at the gate's refusal, the 34th landing since Review 98's anchor `850bc8eab`: main did not read the count in a night of many small landings, which has happened before (Reviews 96 and 97).

**The window holds:**
- Review 98's entry (B2043) and its items;
- B2044 to B2048, the waves of one knot, their count that grows with the level, and the reading of them as particles that fell;
- B2049, the first comparison with data, sealed before the look, which failed;
- B2050 to B2052, the mirror's index, the anomaly test on the quotient, and that the waves have no last level;
- the author's direction of 2026-12-24, that no knot is chosen (P-893), and B2053 to B2057 on it;
- the trial's round 1, opened;
- the queue's late routes, the flow tool, and the seats' pages.

**The readers.** Three cold readers read the held head in three folders built by the review-opening kit, with every plant checked before any was written:
- A: the code, the queue files and the tests changed in the window;
- B: the path page, the heard ledger, the ledgers of the specification, the laws and the theorems, GENESIS, the seats' pages and the count's draft, with the window's pages beside them;
- C: B2044 to B2057, the window's arcs, with the seeded sample to be read in full.

The plant ledger is not read.

## Review 99 (entered 2026-12-24; B2060)

- **held head:** `9eab2b95f`
- **plants, SHA-256:** `76f019885c72c9432c9dc4506ac4333cced187343b110dbc185818def6b71eaf`

## In one minute
- **Late:** opened when the gate refused a push, at the 34th landing since Review 98's anchor.
- **The readers:** three sessions of main's own model family that wrote none of it read a git-archive copy of `9eab2b95f` in three folders, with nine planted faults. **Eight of nine were caught.** The one missed is a ratio in the specification ledger, in a note its reader had named among the parts compared and found right.
- **Main's own, corrected (eighteen):** the path page's stale steps on one knot; the specification ledger's newest note; the count's draft against its own bracket; B2053's theorem without its restriction, B2051's without its range, and B2042's precision in the registry and the law map; B2049's "at any level"; B2056's title, verdict and one sum; B2057's "every shape" and "every weight"; B2048's
  range and a reading called out that was in; B2044's title; B2051's "not yet checked", twice; the premise in the verdicts of B2053 to B2055, and two pages with the old sentence beside the new; an output of main's that was not kept.
- **What they are:** mostly one fault, a correction that did not travel to the pages that quote it. Four of them are titles or one-line claims that outlived their correction.
- **To the builder (M154):** R99-1 to R99-8.

**The core, from `scripts/review/review_tools.py`:**
- the window `850bc8eab` to the held head, 33 commits on the first-parent line;
- arcs with a verdict: 15 (B2043 to B2057); the seeded sample, B2047, B2048, B2052, B2056 and B2057, read in full by reader C among the fourteen it read;
- 62 gates, each named by a test; no seal of the window with a defect; no hit for a claim of outside verification in 4427 added lines.

### Action items (Review 99)
- [x] R99-1: [done: the builder's M154, landed at S308f, 2026-12-24] banking.py keeps a verdict whose rerun could not happen (HEAVY) and never runs it again (owner: the builder, then cc to land; source: B2060, reader A)
- [x] R99-2: [done: the builder's M154, landed at S308f, 2026-12-24] plants.py's pattern for a peer note misses "extended, post hoc" (owner: the builder, then cc to land; source: B2060, reader A)
- [x] R99-3: [done: the builder's M154, landed at S308f, 2026-12-24] banking.py lets "below" stand before a number that is not a bound (owner: the builder, then cc to land; source: B2060, reader A)
- [x] R99-4: [done: the builder's M154, landed at S308f, 2026-12-24] a correction that only rounds is accepted; the README asks for one bound at least, main means it to be allowed (owner: the builder, then cc to land; source: B2060, reader A)
- [x] R99-5: [done: the builder's M154, landed at S308f, 2026-12-24] test_queue_settlements' last test never checks the note once the list has an entry (owner: the builder, then cc to land; source: B2060, reader A)
- [x] R99-6: [done: the builder's M154, landed at S308f, 2026-12-24] listen.py's reminder falls on fixed marks and not after it was last shown (owner: the builder, then cc to land; source: B2060, reader A)
- [x] R99-7: [done: the builder's M154, landed at S308f, 2026-12-24] four queue tools take a following flag as a flag's value (owner: the builder, then cc to land; source: B2060, reader A)
- [x] R99-8: [done: the builder's M154, landed at S308f, 2026-12-24] plants.py's docstring gives the round's old interval (owner: the builder, then cc to land; source: B2060, reader A)
- [x] R99-9: main's corrections to its own record, eighteen, each dated (owner: cc; source: B2060, readers B and C)

**anchor-commit: `9eab2b95f`**

## Review 100 (opened 2026-12-25)

- **held head:** `90764171f`
- **plants, SHA-256:** `277e4374cd73a5a502f9aaafe68518f43b41d5fd6cd384741306cba98d637b49`

Opened in time, at the 28th landing since Review 99's anchor `9eab2b95f`.

**The window holds:**
- the hand that comes with the swap, carried on: the split on the fibre (B2058), matter not the forces' own (B2059), a three in a ring and its wall (B2061), the list of all finite states (B2062), the quarter (B2063);
- the histories that close: how they close and that the hand is an Euler number (B2064), what is left to choose on them (B2065), what they do not give by themselves (B2066), their versions (B2067), the two flat ones (B2068), the one case of the forces' own matter (B2069);
- matter as the forms (B2071), the law that needs nothing (B2072), no dial but the size (B2073), the half-turn (B2074), the four that comes with the five (B2075), one wave for eight numbers (B2076);
- the foundation's version 1.70 with its lock (B2070), Review 99's entry (B2060), and the count of what is put in on the board as frame E.

**The readers.** Four cold readers read the held head in four folders built by the review-opening kit, with every planted change checked before any was written, and a fifth read the third folder again:
- A: the code, the queue's rules and the tests changed in the window, and the board of what is put in;
- B: the path page, the ledgers, the laws and the theorems, GENESIS, the seats' pages, with the window's pages beside them;
- C: B2058, B2059, B2061 to B2067; D: B2068, B2069, B2071 to B2076.

*The readers were back within a quarter of an hour, so this block and the next are published in one landing.*

## Review 100 (entered 2026-12-25; B2077)

- **held head:** `90764171f`
- **plants, SHA-256:** `277e4374cd73a5a502f9aaafe68518f43b41d5fd6cd384741306cba98d637b49`

## In one minute
- **In time.** 28 landings since Review 99's anchor.
- **The plants:** thirteen changes, of which one turned out to be no fault, and its reader said so. **Of the twelve faults the four readers caught ten, and a second reading of folder C the other two.**
- **Main's own, corrected (forty-four):** a condition left out, in the path page (five times), the law map (four), the specification ledger, B2059, B2062, B2063, B2065, B2067 and B2073; lines that were right when they were written, in the path page, the goal page, the law map (four rows that asked for readings that were in), B2064 and B2067; a reason that holds for one root of five, a history left out, two braids named by a program that does not name them and a verdict file, in B2074; two tests that could not fail; a run told of and not kept, made again. No theorem falls.
- **Main's own, found by main while the readers read:** B2075 used, to find the number four, a theorem proved in four dimensions. Section 1a goes through both together: two and four are left, and that matter has a spin shuts two out.
- **To the builder (M169):** R100-1 to R100-8.

**The core, from `scripts/review/review_tools.py`:**
- the window `9eab2b95f` to the held head, 28 commits on the first-parent line;
- arcs with a verdict: 19 (B2058 to B2076); the seeded sample, B2060, B2071, B2072, B2073 and B2074: read in full by reader D but for B2060, which is Review 99's own entry, and B2072, read more quickly;
- 62 gates, each named by a test; no seal of the window with a defect; no hit for a claim of outside verification in 5170 added lines.

### Action items (Review 100)
- [x] R100-1: [done: the builder's M169, landed at S309w, 2026-12-25] absence_sweep.py and harvest_debt._blobs list a tree without core.quotepath=off, so a file name with other letters is not found (owner: the builder, then cc to land; source: B2077, reader A)
- [x] R100-2: [done: the builder's M169, landed at S309w, 2026-12-25] absence_sweep.py's control "finds a filename hit" passes on the script's own text (owner: the builder, then cc to land; source: B2077, reader A)
- [x] R100-3: [done: the builder's M169, landed at S309w, 2026-12-25] zero_modes.py gives the unit of the turns as three times the level where bundles.py has the level itself, when three divides it (owner: the builder, then cc to land; source: B2077, reader A)
- [x] R100-4: [done: the builder's M169, landed at S309w, 2026-12-25] inputs_scoreboard.py: nine defects told of and eight planted; same_as looked up in the wrong frame; a basis found by a part of its name; and a line of the scoreboard's source that F7 overtook (owner: the builder, then cc to land; source: B2077, reader A)
- [x] R100-5: [done: the builder's M169, landed at S309w, 2026-12-25] queue/README.md and card_form.py's refusal do not name frame E's codes (owner: the builder, then cc to land; source: B2077, reader A)
- [x] R100-6: [done: the builder's M169, landed at S309w, 2026-12-25] landing_tests.py leaves out .github with .git (owner: the builder, then cc to land; source: B2077, reader A)
- [x] R100-7: [done: the builder's M169, landed at S309w, 2026-12-25] the board's page says of a trade what its code does not; the code is right (owner: the builder, then cc to land; source: B2077, reader A)
- [x] R100-8: [done: the builder's M169, landed at S309w, 2026-12-25] a gate for a line that says a reading is asked when the harvest has a row for that card (owner: the builder, then cc to land; source: B2077, reader B)
- [x] R100-9: main's corrections to its own record, forty-four, each at its place (owner: cc; source: B2077, readers A to D and the second reader of C)

**anchor-commit: `90764171f`**

## Review 101 (opened 2026-12-26)

- **held head:** `12339a4ec`
- **plants, SHA-256:** `dff08d9ad0f70ad80af24c5ada37a930075602d70f70628a3fecb1754b52f20f`

**Opened early,** at the 27th landing since Review 100's anchor `90764171f`: main had promised the author that fresh eyes go over all that the argument rests on before the pause. *The hash of the plants stands here a landing before the entry,* as an outside reader of the method asks (the rooms read, 6).

**The window holds:**
- what is put in, counted for the plain theory by the same rules, and the four and the five that come from it alone (B2082); the one hand that need not be put in (B2083); six further dimensions (B2078); a history's lengths and three numbers (B2079 to B2081, B2084);
- the one algebra and its changes, matter three times (B2085); the ceiling (B2086); a sign on the records (B2087); all that can stand (B2088); how many numbers stay free (B2089); the counts without a space (B2090);
- the turn and the letters: all five turned (B2091), what stands if nothing is chosen (B2092), something threefold (B2093), one turn for both (B2094), five, two and four by one line (B2095), what costs something (B2096), and why the turn acts on the letters (B2097);
- `docs/THE_ARGUMENT.md`, attacked whole twice; the documents read for Review 100, and the builder's gates.

**The readers.** Five cold readers read the held head in five folders built by the review-opening kit, with every planted change checked before any was written:
- A: the code, the queue's rules and the tests changed in the window;
- B: the argument, the path, the laws and the theorems, the registers and the seats' pages, with the window's pages beside them;
- C: B2078 to B2084; D: B2085 to B2090; E: B2091 to B2097.

*And a sixth, who gets the argument whole, with the pages on which it rests and no planted change, and is asked to break it.*

The plant ledger is not read.

## Review 101 (entered 2026-12-26; B2099)

- **held head:** `12339a4ec`
- **plants, SHA-256:** `dff08d9ad0f70ad80af24c5ada37a930075602d70f70628a3fecb1754b52f20f`

## In one minute
- **Early,** at the 27th landing since Review 100's anchor, so that fresh eyes went over all that the argument rests on before the pause.
- **A sixth reader, who was given `docs/THE_ARGUMENT.md` whole and asked to break it, broke it.** The way that it had taken, two of five letters turned, has no field behind it (B2098). The page is written new, around the way that has one, and in that form nobody has attacked it yet (M52).
- **The plants:** seventeen changes, each a fault. **The five readers caught sixteen.** The seventeenth, in the code, was passed; a second reader of that folder found it, and had been pointed at it, so it is not counted.
- **Main's own, corrected (thirty-eight):** titles and verdict lines that a later note on the same page had overtaken (B2078, B2080, B2082, B2087, B2094, B2095); conditions left out (B2086, B2088, B2089, B2091, B2092, B2094, the path, the law map); lines that were right when they were written; counts and names; two numbers without a program beside them. Besides the sixth reader's no theorem falls.
- **To the builder (M184):** twenty-two faults in the tools, R101-1 to R101-8, and the template, R101-9.

**The core, from `scripts/review/review_tools.py`:**
- the window `90764171f` to the held head, 27 commits on the first-parent line;
- arcs with a verdict: 21 (B2077 to B2097); law map 54 rows more, theorem registry 42;
- 67 gates, each named by a test; no seal of the window with a defect; no hit for a claim of outside verification in 6080 added lines.

fresh-clone: PASS @ 35dafd82b (gates all PASS; belt ok) (the landing before this entry, the one that holds B2098; the tool clones a commit, so it cannot be run on the commit that carries this entry)
sample seed: 90764171f; read in full: B2078, B2092, B2093, B2094, B2095
gate controls: 67 registered failing-path tests; unregistered: none
slow-lane: OWED, last run 2026-09-08 (begun at Review 56, on `eb9db7fa`; R101-11)
looks: 0 new, 106 entries in all (every arc of the window is data-free; some of the entries are no new look by their own words; the last full count is Review 70's)

### Action items (Review 101)
- [x] R101-1: [done: the builder's patch, landed at b1969f257, 2026-12-26] harvest_debt.py: what changes on a lane that has no index grammar and no bank, nine of them, is told of as unmapped, never grows old and enters no total, so that "every seat branch is READ within 21 days of a push" does not hold there (owner: the builder, then cc to land; source: B2099, reader A)
- [x] R101-2: [done: the builder's patch, landed at b1969f257, 2026-12-26] documents.py: a review that is entered is another thing there than in gates.py, where a heading with a dash counts too; and any mention of the frozen mark takes a page off the list of those in no room (owner: the builder, then cc to land; source: B2099, reader A and its second)
- [x] R101-3: [done: the builder's patch, landed at b1969f257, 2026-12-26] absence_sweep.py says that a term is in no deleted file and on no ref, and looks at the names of deleted files only, and at no tag (owner: the builder, then cc to land; source: B2099, reader A)
- [x] R101-4: [done: the builder's patch, landed at b1969f257, 2026-12-26] zero_modes.py counts six zero modes where there are more, and promises values beside the walls for bundles for which it makes none (owner: the builder, then cc to land; source: B2099, reader A and its second)
- [x] R101-5: [done: the builder's patch, landed at b1969f257, 2026-12-26] inputs_scoreboard.py: the basis of a shared joint, and of one at one point, is not looked up; and a line on which two go out and one comes in is not marked, though the page says that one of them is a trade (owner: the builder, then cc to land; source: B2099, reader A and its second)
- [x] R101-6: [done: the builder's patch, landed at b1969f257, 2026-12-26] point_debt.py reads no row from P-1000 on, and leads from Review 80 on never grow old (owner: the builder, then cc to land; source: B2099, reader A)
- [x] R101-7: [done: the builder's patch, landed at b1969f257, 2026-12-26] asked_and_in.py cuts a card's number at the ninetieth character and reads another card, and takes any title with the word expected for no answer (owner: the builder, then cc to land; source: B2099, reader A's second)
- [x] R101-8: [done: the builder's patch, landed at b1969f257, 2026-12-26] small ones: landing_tests.py picks no test that names a changed file that is no Python; card_form.py lets an effect pass that names no code; two loops of test_doc_currency_gate.py run over an empty table; the gate doc-currency shows no declared debt when it is green; 41 for 35 in a comment of gates.py; the rooms' table of BANKING_PROTOCOL; the template's both remotes, its three missing core lines, and that the tenth review itself brings its reading (owner: the builder, then cc to land; source: B2099, reader A and its second)
- [x] R101-9: [done: the builder's patch, landed at b1969f257, 2026-12-26] the template: every review has a reader who gets the argument whole, with no plant and no hint, and is asked to break it; and the code is read by two who do not know of each other (owner: the builder, then cc to land; source: B2099)
- [x] R101-10: main's corrections to its own record, thirty-eight, each at its place, and B2098 (owner: cc; source: B2099, readers B to E and the sixth)
- [>] R101-11: the slow tests, whole, in a clone of their own (owner: cc; source: B2099)

**anchor-commit: `12339a4ec`**

## Review 102 (opened 2026-12-26)

- **held head:** `75530d053`
- **plants, SHA-256:** `30653ea31855fed0710ba1414620a13a01976cdf21d65d5dfc6ea36aec03cf48`

**Opened early,** at the 25th landing since Review 101's anchor `12339a4ec`. Nearly everything in the window was asked in plain words after the pause, and made in one day. *The hash of the plants is public here before any reader starts.*

**The window holds:**
- the argument broken, written again and shortened (B2098, the entry of Review 101, `docs/THE_ARGUMENT.md`); the foundation at version 1.71 (B2100); what has room in matter's own law (B2101);
- the questions put in other words: what a history does (B2102), all paths at once (B2103), like keeps away from like (B2104), three that have to fit (B2105), two that meet (B2106);
- the sizes: a size is how often one is met (B2107), four kinds of size (B2108), what a stroke comes back as (B2109), a push that stays (B2110), a crowd in which a meeting counts (B2111), and going round in the place of crossing (B2112);
- the tools mended after Review 101 (R101-1 to R101-9), the documents read for Review 100, and the builder's debts and plates.

**The readers.** Five cold readers read the held head in five folders built by the review-opening kit, with every planted change checked before any was written:
- A: the code and the tests changed in the window, *read by two who do not know of each other* (R101-9);
- B: the argument, the path, the laws and the theorems, the registers and the seats' pages, with the window's pages beside them;
- C: B2101 to B2104; D: B2105 to B2108; E: B2109 to B2112.

*And two who get no planted change and no hint, and are asked to break what they are given:* one the argument whole, with the pages on which it rests; one the road to sizes whole, B2106 to B2112.

The plant ledger is not read.

## Review 102 (entered 2026-12-26; B2115)

- **held head:** `75530d053`
- **plants, SHA-256:** `30653ea31855fed0710ba1414620a13a01976cdf21d65d5dfc6ea36aec03cf48`

## In one minute
- **Early,** at the 25th landing since Review 101's anchor. The hash of the planted changes was public before any reader started.
- **A reader who was given `docs/THE_ARGUMENT.md` whole and asked to break it, broke it again.** *The only answer is five letters and four dimensions* does not follow from the lines as they stood: four letters and two dimensions pass as well, and six and six (B2116). One line is said otherwise since, and with it five and four are alone. For five letters nothing changes. In that form nobody has attacked the page yet (M68, M176).
- **A mathematician's eye on the road to sizes whole did not break it.** The main formula rebuilt in two ways and tried by counting on a closed surface, which nobody had done; and more than the road had: on a closed surface no other sizes at all agree with themselves (B2107, B2109). Nineteen sentences and one column of a table corrected.
- **The plants:** nineteen changes, each a fault. **Six readers caught seventeen.** The two that passed stood where a page contradicts itself: in the argument's own summary, and in the middle of a proof.
- **Main's own, corrected:** some forty by the six readers (S311o), twelve in the argument and nineteen on the road to sizes (this landing).
- **To the builder (M197):** fifteen faults in the tools, R102-1 to R102-7.

**The core, from `scripts/review/review_tools.py`:**
- the window `12339a4ec` to `309add600`, the landing before this entry: 26 commits on the first-parent line, 24 of them up to the held head;
- arcs with a verdict: 17 (B2098 to B2114), 15 of them up to the held head; law map 22 rows more, theorem registry 6;
- 67 gates, each named by a test; no seal of the window with a defect; no hit for a claim of outside verification in 4383 added lines.

fresh-clone: PASS @ 309add600 (gates all PASS; belt ok) (the landing before this entry; the tool clones a commit, so it cannot be run on the commit that carries this entry)
sample seed: 12339a4ec; read in full: B2098, B2099, B2101, B2102, B2110, drawn from the arcs up to the held head, and B2100, B2105, B2112, which the tool draws with the two arcs landed since in the pool (by main: one sum without its parts, B2101, mended; nothing else)
gate controls: 67 registered failing-path tests; unregistered: none
slow-lane: run whole at `45df94c1e` (2026-12-26, 10,605 passed, 13 failed), each of the 13 repeated by itself since, the last on 2026-12-27; two true faults, mended (R101-11, done)
looks: 0 new, 106 entries in all (every arc of the window is data-free). *Beside it, after the window, a disclosure: the SM seat has caught itself laying remembered sizes beside the one relation among masses, in its head, with nothing computed and nothing written (row 2420); it counts among those who have looked*

### Action items (Review 102)
- [x] R102-1: harvest_debt.py: its own example of a range is not expanded; on a banking seat's branch a relay without a row never grows old; a stale row cannot be found for seven seats; a branch grows old by its commits even where every card is filed (owner: the builder, then cc to land; source: B2115, both readers of the code) [done 2026-12-26, S311s: the builder, a test for each]
- [x] R102-2: absence_sweep.py: in the working tree files are not looked for by name, and ignored files not at all, while the verdict speaks of the working tree (owner: the builder, then cc to land; source: B2115, both readers of the code) [done 2026-12-26, S311s: the builder, a test for each]
- [x] R102-3: paper_provenance.py: the paper's table says that all claims carry a lock and never looks at the defects found; no run ends with a fault; and what is asked of each arc is said in four points and checked in three (owner: the builder, then cc to land; source: B2115, reader A) [done 2026-12-26, S311s: the builder, a test for each]
- [x] R102-4: gates.py: a denial that runs over two lines of a quotation does not excuse (owner: the builder, then cc to land; source: B2115, reader A) [done 2026-12-26, S311s: the builder, a test for each]
- [x] R102-5: point_debt.py: a stamp dated in the future counts as fresh; rows that wait for the author and cite a draft never grow old; leads from Review 80 on still do not, the second half of R101-6 (owner: the builder, then cc to land; source: B2115, both readers of the code) [done 2026-12-26, S311s: the builder, a test for each]
- [x] R102-6: asked_and_in.py: a card's number before the word of asking is not seen (owner: the builder, then cc to land; source: B2115, reader A) [done 2026-12-26, S311s: the builder, a test for each]
- [x] R102-7: small ones: the template on the tenth review's reading; a trade that the scoreboard's table does not mark (owner: the builder, then cc to land; source: B2115, both readers of the code) [done 2026-12-26, S311s: the builder, a test for each]
- [x] R102-8: main's corrections to its own record, each at its place, and B2116 (owner: cc; source: B2115)
- [x] R102-9: [done 2026-12-28, S312v: each reader is started in its reading folder and not in the repository, with reading tools alone; all eight of Review 103 say that they had nothing of main's] a cold reader's session comes with the index of main's notes and the subjects of the last commits; a way to start one without them, before Review 103 (owner: cc; source: B2115, the last two readers)
- [x] R101-11: the slow tests, whole, in a clone of their own (owner: cc; source: B2099) (carried from R101-11) [2026-12-26, S311q: the run at `45df94c1e` has ended, 10,605 passed, 13 failed: eight by time alone, three by two true faults, mended (B2078's `six.py`, B1440's test), one by the clone, one not understood yet; they are being repeated one at a time] [2026-12-26, S311r: B1137's whole grid by itself, 216 of 216 cells the same as kept] [2026-12-26, S311s: repeated one at a time. Of the thirteen three were the two true faults; one is the clone's, which sees two old branches of this machine; of the nine that had stopped for time seven pass now (the run of all gates as at every landing), and two have limits of their own that are shorter than their work, B1139's cross-check (350 s needed, 300 allowed) and the paper's whole set of locks (an hour): both limits raised; to be run once more under them, and then this is done] [2026-12-27, S311x: **done.** The paper's locks by themselves, 163 files, four at a time in a clone at `0f6a0ef4b`: 162 pass, and the one that does not, `tests/test_b1306_the_older_debt.py`, looks for the seats' branches, which a clone of this machine does not have; on main it passes at every landing. So of the 13 that had failed at `45df94c1e` two true faults are mended, and nothing is left]

**anchor-commit: `75530d053`**

## Review 103 (opened 2026-12-28)

- **held head:** `78d2ad7fc`
- **plants, SHA-256:** `8b3cb4c0c41a354a2bc84a18d68e0f4539e3d05f07e8b38a28fdf2bf4a7b5633`

**Opened late,** at the 34th landing since Review 102's anchor `75530d053`, when the gate asked for it. Main had not read the count. *The hash of the plants is public here before any reader starts.*

**The window holds:**
- what parts the force and the families (B2113, B2116, B2118 to B2120), when one's own kind is met (B2117), how two stand to each other (B2121), cost and the history (B2114, B2122);
- the wall, and what came after it: which letter comes next (B2123), every closed history at once (B2124), that a history closes is put in (B2125);
- the masses in letters (B2126), with the reason why the light ones are light (P-979), and the plan on one page (`docs/THE_PLAN.md`);
- the entry of Review 102 (B2115), its faults in the tools mended (R102-1 to R102-7), and the builder's corrections of older arcs.

**The readers.** Cold readers read the held head in five folders built by the review-opening kit, with every planted change checked before any was written:
- A: the code and the tests changed in the window, *read by two who do not know of each other;*
- B: the argument, the plan, the path, the laws, the registers, the seats' pages, B2123 and B2125;
- C: B2113, B2114 and B2116 to B2119; D: B2120 to B2122; E: B2124 and B2126.

*Each in a session of its own that does not begin in the repository, so that neither main's notes nor its last commits come with it (R102-9).*

The plant ledger is not read.

## Review 103 (entered 2026-12-28; B2127)

- **held head:** `78d2ad7fc`
- **plants, SHA-256:** `8b3cb4c0c41a354a2bc84a18d68e0f4539e3d05f07e8b38a28fdf2bf4a7b5633`

## In one minute
- **Late,** at the 34th landing, when the gate refused a push. The hash of the planted changes was public before any reader started.
- **The plants:** twenty changes; six readers caught eighteen. **For the first time none of them had main's notes** (R102-9).
- **Two were asked to break what they were given, and broke neither.** The argument's waves, sums and points came out by hand as the page says. *The reason why the light ones are light (P-979) stands, and costs two lines and not one:* that the law turns space and label each by itself had not been counted.
- **Main's own, corrected:** some twenty, two of them numbers in a table; no theorem falls.
- **To the builder:** R103-1 to R103-7.

**The core, from `scripts/review/review_tools.py`:**
- the window `75530d053` to `e9a463449`: 34 commits on the first-parent line, 33 of them up to the held head;
- arcs with a verdict: 14 (B2113 to B2126); law map 23 rows more, theorem registry 10;
- 67 gates, each named by a test; no seal of the window with a defect; no hit for a claim of outside verification in 7735 added lines.

fresh-clone: PASS @ e9a463449 (gates all PASS; belt ok) (the landing before this entry)
sample seed: 75530d053; drawn: B1653, B1825, B1927, B2087, B2098 (read by main in the greater part of each page and not whole; nothing to mend)
gate controls: 67 registered failing-path tests; unregistered: none
slow-lane: OWED, last run whole at `45df94c1e` (2026-12-26)
looks: 0 new, one entered after the fact for an older arc (B1724, P-757), 107 entries in all (every arc of the window is data-free). *That main, the SM seat, sm2 and sm3 know from books how some sentences of B2126 come out has been said by each of them, and nobody has said how*

### Action items (Review 103)
- [x] R103-1: *[2026-12-29, S313d, the builder's patch of M213]* check_test_vacuity.py run by hand neither prints nor counts what is SWITCHED-OFF and ends green on what the gate refuses; its comment says that two classes gate (owner: the builder, then cc to land; source: B2127, both readers of the code)
- [x] R103-2: *[2026-12-29, S313d, the builder's patch of M213]* lead_debt.py: two different open leads with one number and one date are no collision (owner: the builder, then cc to land; source: B2127, reader A)
- [x] R103-3: *[2026-12-29, S313d, the builder's patch of M213]* views/generate.py: 2, 5 and 5 are typed beside a count that is computed, and *nothing here is hand-kept* above a typed 0; a blank inside the bold of the rows that wait for the author (owner: the builder, then cc to land; source: B2127, both readers of the code)
- [x] R103-4: *[2026-12-29, S313d, the builder's patch of M213]* paper_provenance.py: the table names no record, no lock and no command, and its text says that it does; it counts pairs as claims; --selftest lists faults of the live map and ends green (owner: the builder, then cc to land; source: B2127, both readers of the code)
- [x] R103-5: *[2026-12-29, S313d, the builder's patch of M213]* views/spine.py: the birth of a lock that was added twice, or moved (owner: the builder, then cc to land; source: B2127, reader A's second)
- [x] R103-6: *[2026-12-29, S313d, the builder's patch of M213]* harvest_debt.py: the age of a commit by the machine's own time zone, at four places (owner: the builder, then cc to land; source: B2127, reader A's second)
- [x] R103-7: *[2026-12-29, S313d: the test near midnight is mended by the builder (M213), the others by main, since the review had them in too few words for anybody to find the lines; the readers' own pages had them]* small ones: nine for ten and five for six in two comments, one of retraction_sweep.py and one of gates.py; relay_debt.py on its day; a name in test_b734; test_gates_are_a_function_of_the_commit.py near midnight (owner: the builder, then cc to land; source: B2127, both readers of the code)
- [>] R103-8: a kept run for the last column of B2123's table; sm3's two numbers in B2114; what seven of ten counts in B2113 (owner: cc; source: B2127, readers B and C)
- [>] R103-9: the slow tests, whole, in a clone of their own (owner: cc; source: B2127)

**anchor-commit: `78d2ad7fc`**

## Review 104 (opened 2026-12-30)

- **held head:** `25a97edc8`
- **plants, SHA-256:** `614b4bcdfd4e0d74c63ef3a57dc395942e26eacc1e8ee1826133e7eb02d0382f`

**Opened at the 31st landing since Review 103's anchor `78d2ad7fc`.** *The hash of the plants is public here before any reader starts.*

**The window holds:**
- each line of the argument asked again, and by which principle (B2128 to B2130); the negatives under it asked again (B2131);
- what can be a no (B2132), one field for directions and letters (B2133);
- the wall (B2134), and what never decays (B2135);
- the goal of 31 January and its tools (docs/READY_TO_LOOK.md, docs/look, scripts/look), who said what (docs/WHO_SAID_IT.md), the opposite (docs/THE_OPPOSITE.md), and the history in time (B2136).

**The readers.** Cold readers read the held head in four folders built by the review-opening kit, every planted change checked before any was written: A, the code and the tests changed in the window, read by two who do not know of each other; B, the argument, the plan and the pages of the goal; C, B2128 to B2131; D, B2132 to B2136. *Each in a session of its own that does not begin in the repository.* **One reading is in already:** the builder's audit of what main has filed and not used (row 2681).

The plant ledger is not read.

## Review 104 (entered 2026-12-30; B2140)

- **held head:** `25a97edc8`
- **plants, SHA-256:** `614b4bcdfd4e0d74c63ef3a57dc395942e26eacc1e8ee1826133e7eb02d0382f`

## In one minute
- **Opened before the gate asked,** at the 31st landing. The hash of the planted changes was public before any reader started.
- **The plants:** fifteen changes; five readers caught eleven, all five in the code and six of ten on the pages. *What passed are two counts, the number of a line, and a scope left out: nothing on the page stood against them.*
- **One was given the argument whole and asked to break it:** no false step in the count. Two sentences said more than their ground, and one thing was assumed and not listed; all three are mended on the page.
- **The worst found:** the empty form for a look, with nothing on it, was READY. Mended.
- **Main's own, corrected:** some twenty, in B2128 to B2134 and three pages; no theorem falls.
- **To the builder:** R104-1 to R104-6 (M237).

**The core, from `scripts/review/review_tools.py`:**
- the window `78d2ad7fc` to `a9f04f804`: 33 commits on the first-parent line, 30 of them up to the held head;
- arcs with a verdict: 13 (B2127 to B2139), 10 of them up to the held head; law map 6 rows more, theorem registry none;
- 67 gates, each named by a test; no seal of the window with a defect; no hit for a claim of outside verification in the added lines.

fresh-clone: PASS @ a9f04f804 (gates all PASS; belt ok) (the landing before this entry)
sample seed: 78d2ad7fc; drawn: B1099, B1156, B1873, B2129, B2138 (the last two read whole; the others by main in the greater part of each page and not whole; nothing to mend there)
gate controls: 67 registered failing-path tests; unregistered: none
slow-lane: OWED, last run whole at `45df94c1e` (2026-12-26)
looks: 0 new, 107 entries in all (every arc of the window is data-free)

### Action items (Review 104)
- [x] R104-1: views/generate.py: a field that is not set is counted as *not computed;* the closed-door map is said to show classified closures only; an arc with a VERDICT.md alone is counted under FINDINGS.md (owner: the builder, then cc to land; source: B2140, both readers of the code) **[2026-12-31, S314l: in, the builder's patch of M237 and M240, its tests with it; row 2737]**
- [x] R104-2: views/spine.py: helpers under tests/ are listed and counted as locks (owner: the builder, then cc to land; source: B2140, both readers of the code) **[2026-12-31, S314l: in, the builder's patch of M237 and M240, its tests with it; row 2737]**
- [x] R104-3: queue/land.py: a view generator that crashes is not heard; a clone that fails and a count that takes too long end in a traceback; *only files outside its writes moved* (owner: the builder, then cc to land; source: B2140, both readers of the code) **[2026-12-31, S314l: in, the builder's patch of M237 and M240, its tests with it; row 2737]**
- [x] R104-4: measured.json: where V_tb is measured (owner: the builder, then cc to land; source: B2140, both readers of the code) **[2026-12-31, S314l: in, the builder's patch of M237 and M240, its tests with it; row 2737]**
- [x] R104-5: tests that do not hold what they name: test_look_measured.py (whole numbers and fractions pass as no value; a key of one letter is found anywhere), test_review_103_tools.py (four of them) (owner: the builder, then cc to land; source: B2140, both readers of the code) **[2026-12-31, S314l: in, the builder's patch of M237 and M240, its tests with it; row 2737]**
- [x] R104-6: the empty form asks three more: a change of basis, a benchmark for whatever carries a value, one size with a unit at the most; and sm2's rule for any statement beside it (owner: the builder, then cc to land; source: row 2693, row 2691) **[2026-12-31, S314l: in, the builder's patch of M237 and M240, its tests with it; row 2737]**
- [x] R104-7: *nothing is asked of the whole* rests on two rows, 2337 and 2339, and on no page of main's: read both at source, and make one of them again or say that it is the seats' (owner: cc; source: B2140, the reader of the whole) **[2026-12-31, S314s: made again by main, both sources read: `relays/main_2026-12-31_together/`]**
- [x] R104-8: tests that read arithmetic written out or a kept output only: B2130, B2131, B2133, B2134 (`stands_still.py` takes 23 seconds) (owner: cc; source: B2140, both readers of the code) **[2026-12-31, S314s: `stands_still.py` is run by its test now; B2130 and B2133 run their programs already; B2131's lists are two hands' beside each other]**
- [x] R104-9: a kept run for the last column of B2123's table; sm3's two numbers in B2114; what seven of ten counts in B2113 (owner: cc; source: B2127, readers B and C) (carried from R103-8) **[2026-12-31, S314s: the first of the three is done, a run is kept and gives the same; the two others are asked of sm3 (M134)]** **[2026-12-31, S314t: the two others are answered by sm3 (row 2761) and stand on B2113 and B2114]**
- [x] R104-10: the slow tests, whole, in a clone of their own (owner: cc; source: B2127) (carried from R103-9) **[2026-12-31, S315a: run whole at `c1f48eb06`, 11,273 passed, 2 failed, 21 skipped, in 3 hours 49 minutes. One true fault, mended here: a program of a seat in B2144 had functions named like tests, which the suite does not collect and which nothing ran; they are run now. The other failure is of the clone and not of the record: a clone made from a folder shows that folder's own branches as lanes, and the same test passes in the folder. Five kept outputs were written again by their tests, with other running times and another order and no other value.]**

**anchor-commit: `25a97edc8`**

## Review 105 (opened 2026-12-31)

- **held head:** `def9459fb`
- **plants, SHA-256:** `61afd32576c4b1e923de9a5730b87f6144c5174542bcb31651181e3e31825bcd`

**Opened at the 28th landing since Review 104's anchor `25a97edc8`.** *The hash of the plants is public here before any reader starts.*

**The window holds:**
- near a beginning (B2137 to B2139), and the rhythm's ten answers (docs/THE_RHYTHM.md);
- what we had separately, side by side (B2141 to B2144);
- the wall with more directions, and what a history may lie in at rest (B2145 to B2148);
- curved and clean (B2149), a pair that gives weight (B2150), and matter as a part of the force (B2059, the last sections);
- the program that compares one statement with one number (scripts/look), and the two checks that read the syntax of our programs for a claim that is typed and not computed, and for a test that only runs what it should check (scripts/checks/math_checks.py).

**The readers.** Cold readers read the held head in four folders built by the review-opening kit, every planted change checked before any was written: A, the code and the tests changed in the window, read by two who do not know of each other; B, the argument, the plan and the pages of the goal; C, B2137 to B2139 and B2141 to B2144; D, B2145 to B2150 and B2059. One more gets the argument whole, with no plant, and is asked to break it. *Each in a session of its own that does not begin in the repository.*

**The slow tests were run whole before it was opened** (R104-10): 11,273 passed and 2 failed at `c1f48eb06`.

The plant ledger is not read.

## Review 105 (entered 2026-12-31; B2151)

- **held head:** `def9459fb`
- **plants, SHA-256:** `61afd32576c4b1e923de9a5730b87f6144c5174542bcb31651181e3e31825bcd`

## In one minute
- **Opened at the 28th landing.** The hash of the planted changes was public before any reader started.
- **The plants:** eighteen changes; five readers caught fourteen, all of the code, all of the newest arcs, four of five on the older ones, **and none of the three on the pages of the plan.**
- **One was given the argument whole and asked to break it:** the count stands. *A sentence that main had in bold does not:* that no history holds all lines at once took one premise for the curved histories and its opposite for the flat one. Mended at every living place; the SM seat is asked to attack the new one.
- **The worst found in the tools:** the program that is to compare a statement with a number does not compare all neighbours of its walk, so that a false NO is possible. *Nothing has been compared with it.* To the builder, first of all.
- **Main's own, corrected:** some twenty-five, in twelve arcs and six pages; no theorem falls.

**The core, from `scripts/review/review_tools.py`:**
- the window `25a97edc8` to `def9459fb`: 27 commits on the first-parent line, 28 up to this entry's parent;
- arcs with a verdict: 14 (B2137 to B2150); law map 16 rows more, theorem registry none;
- 69 gates, each named by a test; no seal in the window; no hit for a claim of outside verification in the added lines;
- 33 branches not merged, each registered.

fresh-clone: PASS @ 1985cfcb7 (gates all PASS; belt ok) (the landing that opened the review)
sample seed: 25a97edc8; drawn: B1883, B2123, B2137, B2139, B2144 (read whole by main; nothing to mend there beyond what the readers found)
gate controls: 69 registered failing-path tests; unregistered: none
slow-lane: 11,273 passed, 2 failed @ `c1f48eb06` (2026-12-31; one true fault, mended in S315a, and one of the clone)
looks: 0 new, 107 entries in all (every arc of the window is data-free)

### Action items (Review 105)
- [x] R105-1: compare_one_look.py: neighbours of the walk are looked for by a sum of broken numbers and not all found, at two places; and a test that knows how many pairs there are (owner: the builder, then cc to land; source: B2151, both readers of the code) **[2026-12-31, S315f: in, the builder's four patches of M246, their tests with them, each new test red on the code as it stood; row 2787]**
- [x] R105-2: form.py, form_template.json, measured.json: what the form still lets through, six things, and two words of the template (owner: the builder, then cc to land; source: B2151, both readers of the code; M246) **[2026-12-31, S315f: in, the builder's four patches of M246, their tests with them, each new test red on the code as it stood; row 2787]**
- [x] R105-3: math_checks.py: seven ways round it (owner: the builder, then cc to land; source: B2151, both readers of the code; M246) **[2026-12-31, S315f: in, the builder's four patches of M246, their tests with them, each new test red on the code as it stood; row 2787]**
- [x] R105-4: tests of the look's tools that do not hold what they name (owner: the builder, then cc to land; source: B2151, both readers of the code; M246) **[2026-12-31, S315f: in, the builder's four patches of M246, their tests with them, each new test red on the code as it stood; row 2787]**
- [x] R105-5: views/generate.py, four lines, and the list of writes in queue/land.py (owner: the builder, then cc to land; source: B2151, both readers of the code; M246) **[2026-12-31, S315f: in, the builder's four patches of M246, their tests with them, each new test red on the code as it stood; row 2787]**
- [x] R105-6: the mended sentence of B2134, section 7, attacked by somebody who did not write it (owner: the SM seat; source: B2151, the reader of the whole; M207) **[2026-12-31, S315d: attacked by the SM seat, M207, row 2781: right as it stands, and not all; B2134, section 7]**
- [x] R105-7: the rules of docs/READY_TO_LOOK.md and docs/THE_PLAN.md, section 5b, held by a test, and those pages read by two at the next review (owner: cc; source: B2151, the three plants that were missed) **[2026-12-31, S315d: the test is in, tests/test_the_rules_before_a_look.py; that two read those pages is for the next review to keep]**

**anchor-commit: `def9459fb`**
