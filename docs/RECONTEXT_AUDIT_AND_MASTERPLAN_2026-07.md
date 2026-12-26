# Recontextualization Audit + Masterplan (2026-07-01)

<!-- doc-currency: frozen -->
> **RETIRED 2026-12-26, and kept as written:** an audit and a plan of July 2026. Today: the plan is `docs/THE_ROADMAP_2026-12-01.md`, and `docs/THE_PATH.md` says where each step stands.

> 📌 **Historical snapshot — kept per GOVERNANCE §9; not the current state.** The living state: `CLAIMS.md` (the ledger) · `docs/OPEN_LEADS.md` + `docs/OPEN_PROBLEMS.md` (the frontier) · `CHANGELOG.md` (recent history) · `docs/INDEX.md` (the document map).

> A-to-Z repo audit (8 parallel region-agents) to recontextualize the program and surface forgotten pieces, plus the
> phased plan to act on it. The audit was read-only; this doc records its findings and sequences the response. Governed
> by `GOVERNANCE.md` (firewall: physics stays in `speculations/`, nothing promotes to `CLAIMS.md` proven core).

## I. Recontextualized map (where the program stands)

One object — the figure-eight `= m=1` metallic once-punctured-torus bundle — through four lenses, with a now-complete
spine: **not-nothing → the minimal self-referential substitution → `A=LR` → the figure-eight → `κ` → `ℚ(√−3)`
(Eisenstein/E₆) `+` `ℚ(√5)` (golden/E₈) → {the cascade, Face IV}.** Headline result: the **structural theorem** — the
object forces *form/structure* (E₆, the cascade, `κ`, both arithmetic ends) but never physical *values* — proven across
four faces of `κ` + the upstream member-selection, and **mechanized as a Galois theorem** (B285 classical end + B314
quantum end: every discrete invariant is a Galois orbit of the object's own arithmetic, so discreteness is a *labeling*,
never a forced value). Remaining: one open in-sandbox MATH target (**S032-A**, the all-invariants no-forced-choice
theorem) + three specialist gates (the `T[4₁;E₆]` CRUX, multiplicity→generations, the non-Hermitian
Damanik–Gorodetski theorem).

## II. The dominant finding: the documentation layer is systemically stale

Six of eight regions independently reported it. The *research* (frontier, B1–B314) is healthy and well-curated; every
*consolidation / framing / publication* layer has fallen 80–190 probes behind, and the current headline (the
firewall-as-Galois-theorem) has **no home outside frontier FINDINGS**:

| layer | frozen at | the gap |
|---|---|---|
| knowledge/ K-files | INDEX "complete as of B124" | no K-file for B238–B314; Galois theorem unwritten; K003↔K008 contradict |
| philosophy/ P-files | P000–P012 | B314/Galois & S032-A in no P-file; P000 premise-4 contradicted; P013–P016 unwritten |
| README/ROADMAP/story/CHANGELOG/CLAIMS | **B230** | entire B231–B314 arc absent; story ends ch.12/B167 |
| papers / ledgers | V-ledger B300, SYNTHESIS B297 | B309–B314 orphaned (no card/section/V-row); PC13 asserts a framing B153 refuted |
| speculations CATALOG index | S035 | S036–S041, S045 have live files, no index row |
| PROGRESS_LOG | B160 | ~150 probes unlogged |

Credibility bugs: `GOVERNANCE §7` says *"Phase B may not begin"* (we're at B314); counters claim "770 tests / 208 files"
(actual 293) and "V1–V234" (actual V238); an L18 contradiction (UNIFIED_STATE "never run" vs OPEN_LEADS "resolved
B158"). **Extending the README to the structural theorem is permitted within `GOVERNANCE §2`** — it is the firewall
*proven*, strengthening the lock, not breaching it.

## III. The forgotten-pieces master list (de-duplicated, ranked)

**A — genuinely-forgotten, in-sandbox-computable MATH leads** (parked specialist gates excluded; those are correct):
1. **L34 follow-on — the metallic m≥2 Weil zeta.** B211: the figure-eight char variety *is* elliptic curve **40a1**,
   `#X(𝔽_p)=p−1−a_p`. The silver/bronze (m=2,3) version was never run. Cheap point-counting over `𝔽_p`.
2. **S032-A / L7 — the all-invariants no-forced-choice theorem (the capstone).** B130+B314 sealed the two hard cases
   via one mechanism (Galois); the general statement is now attackable. Named by 4 of 8 agents.
3. **H14 — is `E₈+E₆−E₇` the same obstruction as heterotic's E₇-skip?** "Deepest framework-search question," never run;
   all three ingredients banked separately. Cheap rep-theory synthesis.
4. **The √−7 trace-1 ladder (S041 H32)** — does the arithmetic extend past `{√5,√−3}` to `ℚ(√−7)`? Existing `√−7` data
   (B147/B142) never cross-referenced — a free first step.
5. **P010's Hitchin / Painlevé-VI lens** — the one named route to genuine internal *dynamics*, via the 4-punctured-sphere
   isomonodromy partner. Flagged "unrun," never touched.
6. **The Lawvere `Fix(R)` foundation** — the unproven keystone under "self-reference → a *family*, not a point," resting
   on analogy since B95.
7. Cheap untouched scouts: **L11** (rank-2 covers), **B96** (|τ₃| torsion — its "needs Sage" block now stale), the
   **golden-privilege theorem**, the **metallic A-poly exponent `k=4−m(o−3)`** (not even flagged open in K004),
   **L25/L26** prior-art passes, **L24(c)** general-word WRT period law.

**B — buried legacy material:**
8. **The obstruction repo's actual files** (GitHub `0cd7e1ba`: `ASSUMPTIONS`, `QUESTION.md`). The "core = P008" verdict
   (B309) was from framing — the 7 commits were never re-read file-by-file.
9. **B1's Chern-Simons-level / Λ "open prize"** (handoff Step 6: *which figure-eight invariant sets Λ?*).
10. **Paths E15/E16/E18** (holographic, RG, bootstrap) — the program's own nominated best-next mechanisms, abandoned.

**C — cheap correctness/housekeeping bugs:** the L18 contradiction; GOVERNANCE §7 phase-table; PC13 "component→slice"
rewrite; the P15/P16-SSB back-pointer (B295 refuted it); CATALOG/GOVERNANCE/story stale index rows + counters;
PROGRESS_LOG hygiene; `legacy/.../novel findings honest.md` headlines a retracted result.

## IV. The masterplan (smart order)

Ordering logic: cheap foundational items first; then the two research leads that would change what the consolidation
says (so docs are written once, current); then the full consolidation sweep; then the remaining leads; then optional
legacy physics. No document written twice; the headline final before it is enshrined.

- **Phase 0 — Foundation.** (0a) bank this doc. (0b) examine the obstruction repo (fetch `0cd7e1ba`, re-read
  `ASSUMPTIONS`/`QUESTION.md`); verdict: confirm "core=P008" or surface an unmigrated thread → update the H96/B309
  judgment from framing-based to examined.
- **Phase 1 — Headline-critical research.** (1a) **S032-A**: attempt the all-invariants theorem; push the Galois
  mechanism toward the general statement; bank the status (likely "two classes sealed, general case advanced/open").
  (1b) **L34**: the metallic m≥2 Weil zeta (extend B211's 40a1 to silver/bronze) → a metallic family of newforms or an
  obstruction.
- **Phase 2 — Consolidation sweep.** (2a) `knowledge/` **K020** "the structural theorem as a Galois theorem"; refresh
  INDEX, reconcile K003↔K008, update K009/K013/K015. (2b) `philosophy/` **P013** (the Galois mechanism); rewrite P000
  premise-4 (most-selected, not metric-only); consolidate P011→P012. (2c) framing: README/ROADMAP/CLAIMS/CHANGELOG →
  B314 (structural-theorem headline, within §2); fix GOVERNANCE §7, counters, story chapter index; optional story ch.13.
  (2d) `papers/`: candidate card + ledger backfill for B298–B314; SYNTHESIS extension (κ-unification + Galois); PC13
  rewrite-to-slice note; PC19 sync note. (2e) cheap bug-fixes: L18, P15/P16 back-pointer, CATALOG index rows,
  PROGRESS_LOG note.
- **Phase 3 — Remaining leads.** H14; the √−7 ladder (+ cross-ref B147/B142); the cheap scouts (L11, B96,
  golden-privilege, the A-poly exponent, L25/L26); the bigger directions (P010 Hitchin/Painlevé-VI; Lawvere `Fix(R)`).
  Each banks as a B-probe and folds into the now-fresh docs.
- **Phase 4 — Optional legacy physics.** B1's CS-level/Λ prize; paths E15/E16/E18; paper1's φ-extremality numerics.

## Phase 0b verdict — the obstruction repo, examined file-by-file (2026-07-01)

The superseded `origin-axiom-obstruction` repo (GitHub `0cd7e1ba`, public/archived) was read directly (QUESTION.md, all
four `ASSUMPTIONS/`, README, NOTES/scratch). **Verdict: no buried math thread; the B309/H96 "core = P008" judgment is
confirmed by reading, not just framing.** The repo is a careful, scope-disciplined *physics-conceptual* argument that
"exact vacuum energy cancellation is an **ill-posed** physical operation" (it requires global coherence,
observer-independent subtraction, infinite precision, decoherence-suppression, zero variance — none physically
realizable). Its README explicitly disavows being a cosmology model, a TOE, or a parameter search; NOTES/scratch is
empty. **Refinement:** the obstruction repo is the *physics seed* of the founding principle — it asked "is exact
cancellation well-posed?" → "no" → and the program found the *mathematical realization*: `κ=tr[a,b]≠2` (non-cancellation
made structural, P008). Obstruction repo = the firewalled physics motivation; P008 = its math form. Nothing to migrate;
worth one provenance line (the "non-cancellation" theme's origin, connecting to S043/S044's 122-order Λ gap). Suspicion
**closed**.

## V. Tracking

| phase | item | status |
|---|---|---|
| 0a | bank this doc | ✅ done |
| 0b | examine obstruction repo | ✅ done — no buried math; core=P008 confirmed by reading |
| 1a | S032-A attempt | — |
| 1b | L34 metallic Weil zeta | — |
| 2a | K020 + knowledge refresh | — |
| 2b | P013 + philosophy refresh | — |
| 2c | README/ROADMAP/CLAIMS/CHANGELOG/GOVERNANCE | — |
| 2d | papers card + ledger + SYNTHESIS | — |
| 2e | bug-fixes | — |
| 3 | remaining leads (H14, √−7, scouts, Hitchin, Lawvere) | — |
| 4 | optional legacy physics | — |

*Source: the 8-agent A-to-Z audit, 2026-07-01. Verify-don't-trust on every banked result; firewall throughout.*
