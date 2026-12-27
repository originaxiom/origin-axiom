# The document map — what is living, what is reference, what is history

*Currency: 2026-12-26 (after Review 100); before it 2026-10-30 (Review 73), not re-stamped by Reviews 74 to 100. **Re-stamp this line at every decadal review** (it is read for every tenth, `scripts/review/documents.py`) — a
router that does not carry its own date is how this file went five weeks stale while
looking authoritative. (Nothing in this repo is deleted — records are the credibility
model, GOVERNANCE §1/§9; this map says what to read for the current state.)*

## ⚠ ENTRY PROTOCOL — read BEFORE working, not after

| if you are about to… | read FIRST |
|---|---|
| **anything at all, first session** | `docs/MAIN_GOAL.md`, then `docs/THE_ARGUMENT.md` (what the line in work has, on one page) and `docs/THE_PATH.md` (**find your question there before you compute**; it says where each step of `docs/THE_ROADMAP_2026-12-01.md` stands); `GENESIS.md` for the foundations (amended only by `adoption/amend.py`); `docs/CAMPAIGN_STATUS.md` for the newest entries. *Since 2026-12-24 no knot and no history is chosen.* Older entries, kept: `docs/THE_PATTERN_MEDITATION_3.md` (why no value had been derived by 2026-10-28), `docs/THE_END_TO_END_CHAIN.md` |
| **question the framework's foundations** | `docs/archive/philosophy/P000_what_is_not_nothing.md` — the framework does not start from a 3-manifold; and `GENESIS.md` § 4: m004 is what is left given SE1, POSTULATED, and SE2, CHOSEN, and new work uses neither (P-893) |
| **ask "is this novel / is this ours?"** | `THE_END_TO_END_CHAIN.md` **PART 0** (+ §0.1's corrected attribution) — the claim is a COST claim, not a priority claim; the cost itself is counted in `docs/TOTAL_INPUTS_SCOREBOARD.md` (PART 0's own count is marked stale there); `docs/NOVELTY_SWEEP_LEDGER.md` for what is already known outside |
| **call something a choice / say "E₆ is chosen"** | `THE_END_TO_END_CHAIN.md` **PART 0.5** — the forcedness census: 53 of 57 links forced (it was 39 of 43 when it was made), the stretch C6→C17 axiom-free, **E₆ handed over at the object's hyperbolic ℚ(√−3) end** (2T→E₆, McKay; B981/B248 — the "level 15 factors" CRT reading withdrawn, cc3 1a0b5a90); gate `scripts/checks/forcedness_census.py` (B1123) |
| **touch a gate or a firewall** | `WORKING_RULES.md` §6 (**Gate 5 = no SM quantities into CLAIMS.md — an OUTPUT firewall; zero-dials is guarded by construction, not by Gate 5**) · `docs/archive/philosophy/GATE5Q_PHENOMENOLOGY_FIREWALL.md` |
| **compare anything to measured physics** | `docs/INPUT_COMPLETENESS_LEDGER.md` — twelve items **plus the crossing lane's R1–R11, BOTH filled in the prereg as rows** (THE RECONCILIATION), before sealing; fetches state their release and check the mirror |
| **claim something is absent / unprecedented** | **check the aliases first**: `docs/CLOUD_ALIAS_TABLE.md` (the qB/qL resolver) and `TERMINOLOGY.md`'s multi-referent registers — one object wears many names here (one field `K` appears as `13³`, `√77`, `953`, "the S₃ cubic", "the weight field"). **A search result you do not open is not a search result.** |
| **reuse machinery** | `docs/TOOLBOX_LIVE.md` — the live one-pager (the historical body is frozen at `docs/TOOLBOX.md`) |

## Living (the current state — always start here)

| file | role |
|---|---|
| `README.md` | the front door |
| `docs/MAIN_GOAL.md` | the goal, and the author's order: structure and count first |
| `docs/CAMPAIGN_STATUS.md` | **the live board** — what is computing now, last banked |
| `CLAIMS.md` | the ledger of claims, to P70; theorems since are in `docs/THEOREM_REGISTRY.md` and laws in `docs/LAW_MAP.md` |
| `GOVERNANCE.md` · `WORKING_RULES.md` | the constitution, and the working rules (**Gate 5 lives in §6**) |
| `docs/THE_PATH.md` · `docs/THE_ROADMAP_2026-12-01.md` | one row per question, where it stands and what not to repeat · the plan, locked by the author |
| `docs/TOTAL_INPUTS_SCOREBOARD.md` | everything that is put in, frame by frame, beside the plain theory |
| `docs/THE_ARGUMENT.md` | the argument on structure, and on how many numbers stay free, whole and on one page: what it rests on, what follows, where it is weak |
| `docs/OPEN_LEADS.md` | the leads; the questions are in `docs/THE_PATH.md` (`docs/OPEN_PROBLEMS.md` is retired) |
| `docs/progress/REVIEWS.md` | the decadal-review ledger |
| `GENESIS.md` | **the foundation document** (since 2026-10-02): the principle, its forks and their status; cite its IDs |
| `docs/POINT_REGISTER.md` | every point raised, one disposition each, the queue worked in order (since 2026-10-13) |
| `docs/THE_WEAVE.md` | the weave of threads and field, the owner's rule (2026-10-07): never freeze it |
| `docs/THE_PATTERN_MEDITATION_3.md` | why no continuous value has been derived (2026-10-28), and the two readings left |
| `docs/THE_TOWERS.md` | the owner's towers question (2026-10-28): the gauge chain's meeting places, probed in order |
| `CHANGELOG.md` · `PROGRESS_LOG.md` | recent history · append-only working log |

## The registers (permanent, load-bearing — consult by question, not by browsing)

| question | register |
|---|---|
| is there a theorem for this? | `docs/THEOREM_REGISTRY.md` · `docs/THEOREM_LEDGER.md` |
| what law governs this? | `docs/LAW_MAP.md` (§G = the programme's own method-laws) |
| was this sealed, and when? | `docs/SEAL_LEDGER.md` |
| has this failed before? | `docs/ERROR_LEDGER.md` · `docs/ARCHIVE.md` (dead ideas, with causes) |
| is this comparison legitimate? | `docs/KIND_TABLE.md` (kinds) · `docs/INPUT_COMPLETENESS_LEDGER.md` (method) |
| is this already known outside? | `docs/NOVELTY_SWEEP_LEDGER.md` · `docs/PRIOR_ART_DOSSIER_ENTRANCE_AND_EXIT.md` (the entrance-and-exit test per author; Entry 5 the nearest neighbour) |
| has this recurred? | `docs/RECURRENCE_ATLAS.md` + `scripts/atlas/query.py card` |
| what would count, and what would kill it? | `docs/WHAT_WOULD_COUNT.md` · `docs/FALSIFIER_REGISTER.md` · the kill graph (`frontier/B738_pathfinder_compiler/kill_graph.json`) |
| what machinery exists? | `docs/TOOLBOX_LIVE.md` |
| what does main owe the other seats? | `docs/HARVEST_LEDGER.md` (pins + one row per seat item; `python3 scripts/checks/harvest_debt.py`) · `docs/SM_SEAT_ALIAS_TABLE.md` (which bare arc-ID means what) |
| what would a theory of everything need that the object has not supplied? | `docs/TOE_REQUIREMENTS_LEDGER.md` (§E: the inputs every 4d model so far declares) |
| what is the programme not asking? | `docs/FRESH_EYES_2026-09.md` (Q1–Q14; a question leaves only by computation or citation) · `docs/FALSIFIER_REGISTER.md` (P1–P9) |

## Reference (permanent, load-bearing)

| file | role |
|---|---|
| `docs/UNIQUENESS_THEOREM.md` · `docs/TRACE_SELECTOR_THEOREM.md` | formalized evidence for C1 / C5 |
| `docs/ARCHIVE.md` | the dead-ideas register (why each died — permanent) |
| `docs/HINT_LEDGER.md` · `docs/NOVELTY_AUDIT.md` | the staged-rigor registers (METHOD.md governs) |
| `docs/RECURRENCE_ATLAS.md` + `scripts/atlas/` | the re-runnable probe atlas (420 probes) |
| `METHOD.md` · `ARCHITECTURE.md` · `PROVENANCE.md` · `REPRODUCIBILITY.md` | protocol, rooms, lineage, repro |
| `frontier/B*/FINDINGS.md` | the probe corpus — every result, refutation, and tombstone, each with locks |

## Historical snapshots (dated; bannered; never a source of claims)

`docs/archive/AUDIT_REPORT.md` (2026-05-22 consolidation) · `docs/SESSION3_SYNTHESIS.md` ·
`docs/CROSS_SESSION_2026-06-11_disposition.md` · `docs/STRATEGIC_SYNTHESIS.md` (2026-06) ·
`docs/UNIFIED_STATE.md` · `docs/RECONTEXT_AUDIT_AND_MASTERPLAN_2026-07.md` (2026-07-01) ·
`docs/archive/legacy/` (frozen prior history, GOVERNANCE §9) · `docs/TOOLBOX.md` (2026-08) ·
`ROADMAP.md`, `docs/ROADMAP.md` and `docs/MASTERPLAN.md` (the plans to 2026-11; the plan is `docs/THE_ROADMAP_2026-12-01.md`) ·
`docs/THE_END_TO_END_CHAIN.md`, `docs/THE_CLAIM.md`, `docs/THE_FRAMEWORK.md`, `docs/THE_SM_VERDICT.md` and `docs/THE_LADDER.md` (the one-knot
picture as of 2026-08) · `docs/COMPUTE_THE_PROGRAM.md` (frozen 2026-11-04) · `docs/THE_FINAL_ATTACK_2026-10-29.md` (run, no support)

## The governed rooms (one-way firewall; never promote to CLAIMS)

`docs/archive/speculations/` · `docs/archive/philosophy/` · `docs/archive/story/` · `knowledge/` — each with its own GOVERNANCE file; see
`ARCHITECTURE.md` for the rules. Surveyed 2026-07-03: no room makes ledger-state assertions — their
content is self-describing and unaffected by the promotion audit.

## Papers (`papers/`)

The write-up room: the flagship manuscript + `metallic_one_object/SYNTHESIS.md` (the four-faces map),
`VALIDATION_LEDGER.md` (V1…), `REVIEWABILITY_INDEX.md`, `FALSIFIABILITY_MATRIX.md`, `CANDIDATES.md`.
Paper claims cite probes and locks directly; the ledger is the arbiter where they overlap.
