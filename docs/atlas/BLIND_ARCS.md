# Blind arcs — the triage registry

**Generated-adjacent but HAND-MAINTAINED. The `atlas-lexicon-current` gate reads this file.**

A *blind* arc is one whose `FINDINGS.md` matches none of the atlas lexicon's motifs. B821 showed
that a raw blind **count** conflates three unlike things, and B822 showed that capping it with a
threshold is self-referential — the arc documenting the gate incremented the very count it was
fixing. So there is **no ceiling**. Instead every substantial blind arc (`FINDINGS.md` ≥ 2000 bytes)
must appear below with a disposition, and the gate fails **only on untriaged arcs**.

Thin arcs (< 2000 bytes) are excluded from the metric entirely — an arc reading *"Logged
observation, not a claim."* cannot match any lexicon and none should try.

## Dispositions

- **`GAP`** — a real object topic the lexicon does not cover. **This is open instrument work.**
- **`INSTRUMENT`** — an arc about the programme's own machinery, with no object content. An
  **object** atlas is *correct* to miss it. Not a defect, and not to be closed by adding a motif:
  B821 proved that a motif for the meta-layer matches 46 % of the corpus, because self-audit
  vocabulary is the house method's ambient register, not a distinguishing topic.

**Adding a row is a judgement, and it is recorded here rather than absorbed into a number.** The
honest failure mode of this design is labelling everything `INSTRUMENT`; that is visible and
auditable in a way a passing threshold never was.

| arc | disposition | why |
|---|---|---|
| `B1018` | INSTRUMENT | The suite's parallel qualification (xdist, the arbiter rule) — about **our own test infrastructure**, not an object topic; an OBJECT atlas is correct to miss it. |
| `B966` | INSTRUMENT | The `lawmap-scope` gate — about **our own claim hygiene**, not an object topic. |
| `B961` | INSTRUMENT | The frame instrument (`frame.py`) — exact Killing form, centralizer, Killing-perp, derived algebra on e₆. About **our own machinery**, not an object topic; an OBJECT atlas is correct to miss it. |
| `B679` | INSTRUMENT | An `engine_v7` gate-report patch, prepared and verified but not deployed; explicitly about a seat conduit that is not a repo-tracked file. |
| `B793` | INSTRUMENT | Gate 8R2-A, blocked on an **architectural finding about the B788 solver**. About the apparatus, not the object. |
| `B798` | INSTRUMENT | The algebraicity falsifier's power box — discharges review actions R32-4/R32-5 by pricing a `(d, H)` test budget. It **governs** an object claim without making one. *(Borderline: the falsifier it prices is load-bearing for B796, so if the lexicon ever gains a motif for falsifier design, revisit.)* |
| `B818` | INSTRUMENT | The verdict-vocabulary errors and the `RETRACTED` disambiguation. |
| `B827` | INSTRUMENT | The shadow-progress-log recovery and the fail-open-by-drift gate fix. About the repository's own bookkeeping; an object atlas is correct to miss it. |
| `B837` | INSTRUMENT | The file-drawer audit of sealed-but-unreported preregs. About the repository's own reporting discipline; an object atlas is correct to miss it. |
| `B899` | GAP | The hierarchy-source check (an earned negative): the sealed cells' deviation magnitudes vs mu's root geometry. Object-level topic (root spacings, leakage magnitudes) the lexicon does not yet carry a motif for; the negative verdict does not make it instrumental. |
| `B935` | GAP | The composition hunt: forced compositions of the object's cascade classes and the rank-2 degeneracy of the register overlap. Object-level geometry (overlap matrices, singular structure) the lexicon carries no motif for; the negative verdict does not make it instrumental. |
| `B1065` | INSTRUMENT | the three amendment controls for B1024's SAME — equivariance/base-rate/joint-rank checks on the programme's own class-map machinery; an OBJECT atlas is correct to miss it |
| `B1076` | GAP | the coboundary/gauge layer of the Hermitian-frame structure (2026-08-19) — the lexicon has no term for the class-(0,0) coset, the per-gauge λ-family, or gauge-dependence-as-a-finding; a real object topic the vocabulary misses (the sweep's own theorem: the hierarchy is coboundary-carried) |
| `B1078` | GAP | the gauge-selection layer (2026-08-19) — the lexicon has no term for denominator-purity, the closed λ-spectrum, or class-level selection; a real object topic the vocabulary misses (the observation's own grammar: the value-prime shape as a selector) |
| `B1152` | INSTRUMENT | THE COST FAILURE CLASS + the fast lane (2026-08-26, harvest of cc3's B8139): the suite's own runnability — a lock never *reached* catches nothing, the changed-file test selector, the `slow` marker, the main-band drift audit. About the repository's own test machinery; an OBJECT atlas is correct to miss it. |

**Open `GAP` count: 2** (`B899`, `B935` — leakage/deviation magnitudes and root-spacing geometry await a lexicon motif). `B537` was closed by B825's `markov_cubic` motif.

> **Zero open gaps means "no known uncovered object topic among substantial blind arcs" — NOT "the
> lexicon is complete."** The 18+1 motifs remain grounded in K001–K022 and unrevisited since
> 2026-07-01; B806's call for a full re-grounding is untouched.

**Known false-positive mode of `markov_cubic` (B825):** B821/B822/B823 dropped off this registry not
because they are about the Markov cubic but because they **quote** it while discussing the gap. A
regex motif matches *mentions*, not *subjects*. Recorded rather than filtered, because filtering
would mean classifying by topic — the thing B822 refused.
| `B1213` | INSTRUMENT | The claim-base rebuild: a census of the `creates_law` field's absence (89% of settled arcs) and a union criterion for the paper's candidate pool. An arc about our own bookkeeping machinery — an OBJECT atlas is correct to miss it. |
| `B1437` | INSTRUMENT | The doc-currency gate's repair (2026-10-01): the lock it cited did not exist, its two lag metrics, and another seat's arc numbers pinning ten living documents at lag zero. About the repository's own watch on its surfaces; an OBJECT atlas is correct to miss it. |
| `B1460` | INSTRUMENT | GENESIS v1.5 (2026-10-03): an adoption arc — the owner's two decisions on the page (FK1 confirmed, FK12 framed as the register question) and one refinement at GAP3; about the record's own statement of its foundations, not an object computation; an OBJECT atlas is correct to miss it. The register question itself is L241's and the atlas sees it through B1455, B1456, B1459. |

## De-blinded by the question lexicon (B1247, 2026-09-05)

Twelve arcs left this registry at once, not by shrinking and not by being re-written: the atlas
lexicon's 18 motifs were authored 2026-07-01 and frozen (B806) while ~750 arcs banked, and they
indexed **the objects the programme studies**, never **the questions it asks**. B1247 added seven
question-motifs (`arrow, monoid, measurement, closing, naming, choice, coupling`). These arcs were
never blind in substance — the lexicon had no word for what they were about:

**B770, B819, B833, B836, B965, B977, B986, B998, B1080, B1092, B1205, B1218**

*A blind arc had meant 'matches no motif'. For twelve of them it meant 'the index cannot ask the
question this arc answers'. That is the distinction B821 warned the raw count conflates.*
| `B1616` | GAP | The neutrino masses on the weave (2026-10-08): Majorana mass matrices in Sym² T of the weave's flavour triplet, their Takagi spectra along residual-aligned vacua, and the oscillation splittings that exclude them — a real object topic (the mass spectra of the flavour triplet) the lexicon has no motif for. |
| `B1625` | GAP | The SM seat's corrections to B1620 taken (2026-10-09): which trimaximal mixing family (TM1, TM2) each mass tensor and frame allows on the weave's flavour group, and the triplet's index on the weave's own surface — a real object topic (mixing patterns by tensor and frame) the lexicon misses |
| `B1661` | INSTRUMENT | Review 64 (2026-10-16): a process arc — the review loop, the seeded sample read in full, the full suite, and the record's own repairs (B1654's seal record, B1660's read-out, B1421's stale lock); about the record's instruments, not an object topic. |
| `B1710` | GAP | W121's index law on main (2026-10-22): the record's triplet on the closed elliptic 4d vacua (12χ(O_S) strings), its count −15χ(O_S) and −18χ(O_S) by Riemann–Roch with the canonical extension — a real object topic (the step to four dimensions: elliptic surfaces, cosmic strings) the lexicon does not index |
| `B1722` | GAP | Which thread? (2026-10-22): the record's measures over threads (the weave's uniform word measure, the action weight at c = 6) and the pull-back walk's limit read against the six charged-fermion ratios — a real object topic (measures on closed geodesics of the modular surface, the selection of a thread) the lexicon does not index |
| `B1751` | INSTRUMENT | GENESIS v1.56 at the owner's rulings (2026-10-24): FK9's looks counted jointly across seats (the look ledger) and the ladder's rule R1 recorded — governance of the record's own rules, which an OBJECT atlas is correct to miss |
| `B1757` | INSTRUMENT | Step 2's free doublets at the strip (2026-10-27): an earlier post hoc fit rerun to write its vectors, at a seat's ask — data for the record's own comparison, which an OBJECT atlas is correct to miss |
| `B1828` | INSTRUMENT | GENESIS v1.60 at the owner's ruling (2026-11-03): a frame may earn its dictionary by held-out prediction — governance of the record's own rules, which an OBJECT atlas is correct to miss |
| `B1843` | INSTRUMENT | GENESIS v1.62 at the owner's ruling (2026-11-05): the held-out targets graded jointly, with a power valve before a target is spent — governance of the record's own rules, which an OBJECT atlas is correct to miss |
| `B1865` | INSTRUMENT | The advisor seat's planted-violation script run on main (2026-11-10): which deliberate violations the gates catch after the first enforcement fixes — a measurement of the record's own safeguards, which an OBJECT atlas is correct to miss |
| `B1890` | INSTRUMENT | The first patch series for enforcement, verified with main's unseen cases and landed (2026-11-11): which of nine sealed cases the gates catch once a gate is made a function of the commit — a test of the record's own safeguards, which an OBJECT atlas is correct to miss |
| `B1893` | INSTRUMENT | The second patch series for enforcement, verified with main's unseen cases and landed (2026-11-12): whether a gate still passes when its ledger is emptied or its ceiling raised, with thirteen sealed cases and one found by reading — a test of the record's own safeguards, which an OBJECT atlas is correct to miss |
| `B1894` | INSTRUMENT | Review 79's second round (2026-11-12): the four readers read main's answers to their findings, and 35 findings on those mends are answered — a reading of the record's own corrections, which an OBJECT atlas is correct to miss; the one statement of mathematics it corrects, a sign, is B1641's |
| `B1896` | INSTRUMENT | The third patch series for enforcement, verified with main's unseen cases and landed (2026-11-12): whether a gate reads all it is about, with 22 sealed cases and five written after reading — a test of the record's own safeguards, which an OBJECT atlas is correct to miss |
| `B1897` | INSTRUMENT | B1881's lock tested by a session that did not write it (2026-11-12): 23 planted errors against one of main's locks, six of which passed and are closed — a test of one of the record's own safeguards, which an OBJECT atlas is correct to miss |
| `B1916` | INSTRUMENT | Review 81 (2026-11-13): two readers tested with six planted faults, and twelve findings on main's work mended — a review of the record, not of the object |
| `B1937` | INSTRUMENT | The big run's rule amended before the look (2026-11-14): a cold read of version 1 acted on, a second version of the comparison's rule and script, and the first second computation of the committed values compared — a test procedure for the record's own values, which an OBJECT atlas is correct to miss |
| `B1944` | INSTRUMENT | The big run read (2026-11-15): frame C's seven claimed rows against the measured numbers under the sealed rule, FAIL in every option — a test of the record's own frame against data, which an OBJECT atlas is correct to miss |
| `B2019` | INSTRUMENT | Review 89 (2026-11-27): three readers tested with eight planted faults, six caught, and eleven findings on the record's process work held, mended or sent to the builder — a review of the record, not of the object |
| `B2044` | GAP | The meridian's own phases on the sixteen (2026-12-23): with them the knot's group does not act inside Spin(10) under the matching reading R uses, so B2036's Standard Model group needs one more choice — a real object topic, the knot's group acting on the theta characteristics, that the lexicon misses |
| `B2070` | INSTRUMENT | The lock of the foundation's version 1.70, made after it (2026-12-25), and the check that no version comes without one — about the record's own page and its locks, which an OBJECT atlas is correct to miss |
| `B2101` | GAP | What moves a letter, written down as a field (2026-12-26): in the law of matter on a closed history that is turned over, what leaves the hand and keeps a length is a force and what turns the hand is a scalar, one and sixty-five of 129 changes — a real object topic, the fields that can stand beside matter on a closed history, that the lexicon misses |
| `B2111` | GAP | What a crowd of rings does to a surface that can be bent, if one meeting counts for something (2026-12-26): the law of rest behind the rule of B2107, and the run to what cannot be bent — a real topic of the plain questions, sizes made by meeting, that the lexicon misses |
| `B2115` | INSTRUMENT | Review 102 (2026-12-26): what eight cold readers found in the record's own window — an arc about our own reading, which an object atlas is right to miss |
| `B2117` | GAP | Where one's own kind is met now and then (2026-12-26): kinds of things, numbers of directions, and what a meeting is worth from afar — a real topic of the plain questions that the lexicon misses |
| `B2119` | GAP | Which numbers of letters and of further dimensions go together (2026-12-26): five and four as one number — a real topic of the argument that the lexicon misses |
| `B2120` | GAP | How five letters share the phases that a history keeps, and which parting of the force comes cheapest then (2026-12-26) — a real topic of the argument that the lexicon misses |
| `B49` | GAP | When the quartic t⁴ − A t³ + C t² + A t + 1 of PC12's fixed lines splits into two quadratics with whole coefficients, and the step by which a gap between squares carries on — a real object topic that the lexicon misses; substantial only since its label of 2026-12-27 (P-334) |
| `B2127` | INSTRUMENT | Review 103 (2026-12-28): what eight cold readers found in the record's own window — an arc about our own reading, which an object atlas is right to miss |
| `B2130` | GAP | Whether several that are alike can be told apart at a place (2026-12-29): letters, families, directions — a real topic of the argument that the lexicon misses |
| `B2135` | GAP | What can never decay on three ticks, by shifts of the history that keep its two special points (2026-12-30) — a real topic of the argument that the lexicon misses |
| `B2140` | INSTRUMENT | Review 104 (2026-12-30): what six cold readers found in the record's own window — an arc about our own reading, which an object atlas is right to miss |
| `B2151` | INSTRUMENT | Review 105 (2026-12-31): what six cold readers found in the record's own window — an arc about our own reading, which an object atlas is right to miss |
