# The method pages against today's practice: an outside reading

Copy read: the scratch folder/tr/wt1 at 1a9ef2a74 (2026-12-25). Nothing in it was changed. Snippets used: seals.py, cards.py, order.py, fields.py, rev.py beside this file.
"certain" = seen in the file or in a command's output. The two examples given in the card (step 7; review-core's heading) are not counted.

## A. Binding rules not kept, and gates that no longer see their object

**1. The seal gates see no seal later than B1841 (2026-11-06). [weights 1 and 2; certain]**
- Text: PRACTICES.md:39 "A sealed-style file does not change after its seal ... **GATED** `seal-immutable`"; :1121 "must list every preregistration-style file on disk"; :1123 "every seal from B995 on carries the two halves"; :1381 seal-order.
- Pattern: gates.py:1657 `SEAL_PATTERNS = ("PREREG*", "*DESIGN*.md", "SEALED*.md", "DECLARATION.md")`, only directly in `frontier/B*/`; gates.py:1617 (`sealed_files`) narrower still.
- Today seals have other names and places: `CARD.md` (43 arcs, B1947 to B2025), `EXPECTATIONS_HASHED.md`, `verification/sealed/*.md` (36 files, 23 arcs), rules such as `verification/window2_rule.md` (B2045), `card/PREREGISTRATION.md` (B1882, one folder too deep). From B1850 on, 0 of 234 arcs hold a file of the pattern.
- The gate's own sentence proves it: `seal-immutable => ok (0 commit(s) since 76a4ff388 touch a sealed-style file ...)`; seal-ledger-current "432 sealed files"; seal-digests "46"; seal-order "109 listed". All five say ok of a closed set. Also blind: `artifact-hashes` does not read `.md`, and PRACTICES.md:1538 tells seats to keep hash records in markdown for that reason.
- What it hides: (a) none of the 43 CARD.md and none of the 36 sealed texts carries both provenance halves in either form the gate accepts; (b) cards changed after they were committed: B1947 CARD.md (9ed3ebdf5), B2025 CARD.md (fe0e311a3), B2025 EXPECTATIONS_HASHED.md and EXPECTATIONS.md (3548542ad), B1932 EXPECTATIONS_t90.md (95f44b35d), B1937 BIG_RUN_RULE_v2.md (four commits). I did not judge whether each change was disclosed; (c) finding 2.

**2. "Seal the rule in its own commit before the results" is not kept by the CARD arcs. [1; certain for the commits]**
- Text: gates.py:2200 (the gate's refusal): "seal the rule in its own commit before the results"; PRACTICES.md:99 "Prereg sealed, hashed into `SEAL_LEDGER.md`, and **committed before** any computation"; COMPUTE_THE_PROGRAM.md:101 (P5); WORKING_RULES.md:68 (rule 3).
- For 51 arcs from B1947 to B2033 (order.py) the card or the hash table and FINDINGS.md first appear in ONE commit; only B1949 is apart. Example: B2010, 87ba37576: a hand-typed "2026-11-26 01:14" in EXPECTATIONS_HASHED.md, commit at 01:19:59 with the results. The order rests on main's word: exactly the class `docs/SEAL_ORDER_UNSHOWN.md` froze at 109 and said may only shrink.
- Since B2045 the practice is better, and real: the SHA-256 goes into the point register before the text is published (27 of the hashes listed there from P-867 on match a tracked file). No gate reads that register for seals, and no method page but PRACTICES.md:1637-1663 describes it. Open: P-930 is DONE and its sealed text (e4d3ae10...) is in no tracked file; three hashes in P-904 and one in P-910 also have none (those rows are still open).

**3. The full suite has not certified landings since 2026-10-30, and the rule that replaced it is on no method page. [1 and 3; certain]**
- Text: BANKING_PROTOCOL.md:55 "Full `pytest` — green *before* commit"; COMPUTE_THE_PROGRAM.md:170 "the push gates on the suite's exit code for the exact committed tree — never on gates alone"; GOVERNANCE.md:278 "`tests/test_repo_gates.py` runs them with the suite, so every merge enforces them"; TOOLBOX_LIVE.md:11.
- True rule: the author's of 2026-10-15, only in POINT_REGISTER row P-143: a landing suite of about 15 minutes "labelled as such in the logs"; the full suite "at reviews, before outside sends, and on shared-code changes". `grep -i "landing suite"` over the seven method pages: no hit.
- Even that rule lapsed. Last "Landing suite (S...)" line of the log: S277, 2026-10-30. After it the full suite ran on a few days only (2026-11-13, 11-18, 11-26, 11-27, 11-29). Main then used a hand list of 33 jobs, and "Ten tests stood red, and not two", later "Nineteen red of 4001" (ERROR_LEDGER.md:326). CHANGELOG (S309l, 2026-12-25): "the whole suite could not be collected". Reviews 92 to 100 record no full suite; the last entry with one is Review 91 (2026-11-29).
- `scripts/landing_tests.py` (2026-12-25) is today's instrument; of these pages only TOOLBOX_LIVE.md:368 names it.

**4. Overdue debts are held by one stamp, and its promised date has passed. [1; certain]**
- Text: PRACTICES.md:723 "A QUEUED or LEAD row unmoved for 21 days fails unless it carries `ESCALATED(YYYY-MM-DD: next action)`"; WORKING_RULES.md:500 (M1).
- Of 326 open rows, 132 carry one identical last escalation: "2026-12-22: unmoved through main's absence ...; next: triaged at Review 98, its first step run, a dated decline, or put to the author". In the relay ledger 80 rows say "read at source and banked, declined or closed at Review 98".
- Review 98 was entered 2026-12-23, then 99 and 100. None of the three entries mentions the triage, the rows or the relays. `point-debt`: ok; `relay-debt`: ok (149 OPEN). ERROR_LEDGER.md:328 admits "a pile of 55 relay rows that a review was to close and did not".
- For relays and leads the stamp never expires (relay_debt.py and lead_debt.py test only that it exists); for points it lasts 21 days more. "Next action" is read by nothing.

**5. The review's REQUIRED core is not done since Review 82 or so. [1; certain that no entry records it]**
- Text: REVIEW_TEMPLATE.md:3 "Every decadal review follows this template"; GOVERNANCE.md:336-342.
- Counts per entry (rev.py): the promotion sweep (item 6; GOVERNANCE § 5.1, § 11) was last answered at Review 85; error-class recurrence (item 4) is at most one line to Review 91 and absent from Reviews 92 to 100; the declared modulus absent from 88; the branch inventory (1b, "an unclassified unmerged branch is a review blocker") absent from 91; the premise audit (PRACTICES.md:1250 "Every review runs the premise audit") last at Review 68; the suite, the atlas and the promotion sweep of REVIEWS.md:3-12 absent from 92.
- The law-harvest (WORKING_RULES.md:111 "runs at every review (see the review template)") is not in the template at all (no hit for "harvest") and is last named in a review around Review 37.
- Only the loop and the action items have a gate.

**6. "Every arc of the window is read in full, nothing sampled, two readers for each arc" lapsed. [1; certain]**
- Text: P-805 (the author's ruling, 2026-11-11): "nothing is sampled ... two for each arc"; docs/seats/README.md § 13: "Two sessions read each arc."
- Today: one cold reader per folder (Reviews 92 to 100); Review 100: "B2072, read more quickly". Folder C got a second reader only after a plant was missed, and that reading caught the two missed. PRACTICES and the template name neither standard; GOVERNANCE.md:357 still has the drawn sample.

**7. The plants' seal of Reviews 98 and 100 was published together with the result. [1; certain]**
- Text: PRACTICES.md:1050-1064: a review's block is opened with "plants, SHA-256" before its entry.
- "opened" and "entered" of Review 98 are both in c08c0aed9, of Review 100 both in b33d39dd3 (REVIEWS.md:10030 says so for 100). For 97 and 99 they are apart. A seal first published with the count of what was caught shows no order. No gate looks: `review-opened` speaks only from the 34th merge.

**8. `seat-positive-verified` has had no declaration to read since B1707. [1 and 2; certain on the data]**
- Text: WORKING_RULES.md:415 "A main arc that rests on another seat's result declares it (`rests_on_seat`)"; GATED at PRACTICES.md:1196.
- The gate's "ok (32 declared seat dependencies)" all come from 21 arcs, the last B1707. In later arcs `rests_on_seat` is empty, also where the arc says the theorem is a seat's: B2062 ("the builder's page ... both theorems with their proofs"), B2068 and B2081 (the SM seat's), B2073 and B2079 (the closed line's).
- The check for undeclared names (gates.py:3804) knows only `sm:B....`, `xB...`, `LP..`, `W..`. Today's results are called M124, K7, Q0241, A132 or "harvest row 2257". From B1950 on it matches two verdicts (B1961, B1991).
- Main says it went through these proofs, so the content may be sound; the declaration and its check are not there.

**9. `doc-facts` compares nothing. [2; certain]**
- Text: PRACTICES.md:601 "A front page states no current fact its source contradicts — GATED"; WORKING_RULES.md:490.
- It knows one fact in one wording, "GENESIS(.md) is at vX.Y" (doc_facts.py, STATEMENT). None of its six front pages holds that sentence today (grep: 0 hits), so it says ok of nothing. The README had meanwhile named the wrong last review for six weeks (ERROR_LEDGER, 2026-12-25). P-417's steps 1, 2, 4 and 5 are owed since 2026-10-29, so "every document is LIVING, RECORD or GENERATED" is held by nothing.

**10. WIDEN and QUESTION, "standing ... so they cannot lapse", lapsed. [1; certain]**
- Text: METHOD.md:74 "Fire **per ~10 banked results**"; ROADMAP.md:280-291; ROADMAP.md:304 "The WIDEN / QUESTION cadences remain standing".
- HINT_LEDGER's last new hints are of B1324 (2026-09-09), more than 700 arcs ago; it was last touched 2026-11-14; no WIDEN in the present PROGRESS_LOG or CHANGELOG. By METHOD.md:66 "zero new NOTICED hints" is itself the rut alarm; nothing rings it. The points register, the heard ledger and "time to think" (docs/seats/README.md § 10) do this work now, and METHOD names none of them.

**11. Declared debts and frozen pages are not printed. [2 and 3; certain]**
- Text: BANKING_PROTOCOL.md:97 "it prints on every run"; PRACTICES.md:587-588 "**Reported on every run.**" / "**Printed on every run**"; :583 "neither may be silent".
- `gate_doc_currency` throws the tool's text away and returns "ok" (gates.py:2666-2674); it is not in PRINTS_ITS_SENTENCE. The nine debts it hides, by arcs behind: TOOLBOX 1464, CLAIMS 795, COMPUTE_THE_PROGRAM 724, THE_SM_VERDICT 405, THE_LADDER 349, THEOREM_LEDGER 299, THE_FRAMEWORK 224, GUT ledger 221, WORKING_RULES 165.

**12. GOVERNANCE § 13's required fields were never used. [1; certain]**
- Text: GOVERNANCE.md:319-324 "every arc FINDINGS carries a **lifecycle** field ... and a **uses:** field".
- Of the arcs on main ONE FINDINGS has a lifecycle field (B811), none a `uses:` line. No gate, no test.

**13. FORCED / ADMITTED / CHOSEN / FITTED on every claim. [1; certain]**
- Text: WORKING_RULES.md:466-472 "A verdict file's claim ... carries one".
- Verdict files from B1950 on: 0 of 139 hold any of the four words; their FINDINGS: 4 of 139. The labels live on the inputs scoreboard only. MANUAL in PRACTICES.md:80, "a verdict-file field to gate later".

**14. `tracked-forbidden` misses today's loose relays. [2; certain]**
- Text: PRACTICES.md:44 "No forbidden artifacts tracked (archives, CI config, surname-bearing files, loose relays)".
- gates.py `_SEAT = (?:CC|CC2|CC3|CLOUD|CODEX|FC|OWNER)`: tried on names, `docs/SM_TO_CC_2026-12-25_X.md`, `CHAT1_TO_CC_...`, `AGY002_TO_CC_...` all pass; PHYSICAL, AGY, ADVISOR and SM are among the commonest senders in the relay ledger. It is the fault the comment above it says was widened once (B1290). None stands loose today. "CI config" is out of date: `.github/workflows/intake.yml` is allowed since 2026-11-26.

**15. The rows "GATED" that name no gate. [2; certain]**
- Text: PRACTICES.md:558 "every row marked **GATED** names a gate that actually exists".
- PRACTICES.md:92 (`Gates **fail closed**` | GATED | "verified by deletion in a fresh clone") names none; `gate_practices_register` skips a GATED line without a backticked name (`if cited and not any(...)`), and never reads the section headings "— GATED (`x`)". All headings' gates do exist today.

**16. `queue-schema` on main reads an empty folder. [2; certain; mild]**
- Text: PRACTICES.md:1591 "Every card of the queue holds the queue's schema — GATED".
- Gate: "ok (0 card(s) in the queue hold its schema)". The cards are on the queue's branch (`git ls-tree origin/queue queue/cards`: 280). The page does say "every card in the checkout"; the runner checks the branch. The gate's ok on main says nothing of the cards.

**17. The design seal: "practised by every arc". [1 and 3; certain]**
- Text: BANKING_PROTOCOL.md:61-63 "Every arc opens with a `DESIGN.md` ... sealed by `shasum -a 256 DESIGN.md > DESIGN.sha256`".
- 13 arcs ever have DESIGN.sha256, the last B1418; DESIGN.md last at B1798.

**18. The banking pass by an agent that did not write the arc. [1; likely]**
- Text: BANKING_PROTOCOL.md:70 "A banking pass is not complete until an agent that did not write the arc confirms the checklist"; "Any FAIL blocks the merge".
- I found no such report in the logs or reviews by "Part II", "independent verif", "checklist". Blind seconds and hostile readings check the mathematics and the words, not the surfaces. No gate.

**19. The slow lane once per review. [1; likely]**
- Text: WORKING_RULES.md:233 "Run the slow lane quiescent, once per review (B1207)".
- Last mention of a full `OA_SLOW=1` run: Review 56 (REVIEWS.md:5239, 2026-09-09), 44 reviews ago. 86 files read the variable, so they are otherwise never run in full.

**20. The serial certificate and the arbiter rule. [3; certain]**
- Text: PRACTICES.md:532-534 "runs ... under xdist (`-n 12`) by default"; "Serial (`--serial`) remains the certificate of record".
- The runner is `-n 8` (run_suite.sh; PRACTICES.md:1300 says so itself). The last full serial certificate on record is of 2026-08-12, 3,967 tests (on 2026-10-15 a serial run of the 148-file landing set); the suite is about 9,400 now.

**21. The load-bearing negatives: the pointer and the work. [1 and 4; certain for the pointer, likely for the work]**
- Text: WORKING_RULES.md:376 "by the ledger `audit/negatives/2026-11-13/` until it lands as an arc"; PRACTICES.md:1496.
- `audit/` is ignored by git and is not in a clone; the ledger landed as B1923. docs/THE_SWEEP_OF_2026-11-14.md, S66, said so on 2026-11-14 and it is not mended. S67 there: B1923's D1 to D9 were never sent out; P-852, which holds the remainder, carries the bulk stamp of finding 4.

**22. A figure for a result that varies. [1; unsure]** WORKING_RULES.md:629. 18 of 39 arcs from B2050 on hold a figure file; I did not judge which of the others vary. MANUAL, with no row in PRACTICES (WORKING_RULES.md:138: "A practice not in that table is not an agreed practice").

Kept, checked by me: every NEGATIVE verdict is in the kill graph; weave_or_thread, scope, identifications and creates_law stand in every verdict file from B1600 on; the two forks of GENESIS 1.70 have their lock.

## B. Present-tense descriptions that are false, and instructions to retired things

**23. WORKING_RULES still states as binding what docs/roles/THE_RULES_SORTED.md ("Retired or replaced", 2026-11-26) and docs/seats/README.md § 6 retired. [3, 4; certain; the sort calls itself a draft]**
- :584 "A card before a piece of work" (retired 2026-11-27); :589 "Four seats verify"; :598-611 claim cards with Tiers A, B, C and "One intake a day, by `scripts/checks/seat_intake.py`" (seat_intake.py last touched 2026-11-24; the runner makes rounds by itself, at least five on 12-25); :116 "`git push codeberg main`" (sorted: "out of date; the mirror is `git push backup main`"; Reviews 76 to 78: the mirror is unmounted). Also at BANKING_PROTOCOL.md:57, PRACTICES.md:100, TOOLBOX_LIVE.md:26, REVIEW_TEMPLATE.md:23 ("both remotes").
- Nor do the arcs of December come by that door: 0 folders hold the landing tool's BANKING_RECORD.json; B2050 to B2088 rest on main's sealed answer, a blind second and a hostile reading, by M-numbers and harvest rows. WORKING_RULES does not describe that way; PRACTICES does (:1637-1693).

**24. WORKING_RULES § 0 (":20 **Binding.**") sends every seat first to a frozen page and three stale ones. [4; certain]**
- COMPUTE_THE_PROGRAM.md is "FROZEN 2026-11-04 ... now lives in docs/THE_WEAVE.md" (its line 3). THE_LADDER.md: last touched 2026-10-22, newest arc B1708. THE_CAMPAIGN.md ("A rung is not worked out of order"): last touched 2026-08-10. THE_FRAMEWORK.md: 2026-11-11. The sort calls the step "advice". THE_PATH, THE_ROADMAP_2026-12-01 and TOOLBOX_LIVE, in use now, are not named.

**25. WORKING_RULES, numbers in the present tense. [3; certain]** :152 "731 arcs" (1,785 verdict files); :168 LAW_MAP "113 rows, only ~4 % cite a test lock, and no gate enforces it" (439 rows, 94 locked, three gates: `law-map-provenance`, `lawmap-scope`, `representation-sweep`); :171 "E1–E33" (E96 is in use); :141 "~70 minutes"; :1-15 the head's "Currency" of 2026-08-25, "SP-2 ... is the live frontier cell".

**26. PRACTICES.md:98 "Decadal review every ~10 merges | SCHEDULED | ... advisory by design and does not fail the suite". [3; certain]** Period 20 (gates.py:690), refused from the 34th landing (`review-opened`) and at the 40th (`review-fires`); the same page says so at :1038 and :1050.

**27. PRACTICES.md:76 "physics readings wait on L91". [3; certain]** WORKING_RULES.md:86-93 withdrew that anchor on 2026-08-10 (L91's functor "is DISCHARGED").

**28. PRACTICES.md:594 "the highest-priority debt on the board" (TOOLBOX.md); four debts named. [3; certain]** TOOLBOX is frozen, its live half is TOOLBOX_LIVE; there are nine debts. PRACTICES.md:250-265 repeats three rules of :220-248 in the wording that :239 withdrew ("which swept in the representation theory and was wrong"): the withdrawn form of the commensurability rule stands unmarked below its correction.

**29. REVIEW_TEMPLATE.md does not know today's review. [3; certain]** No word of the opened block, the held head, the plants, the cold readers, `open_review.py`, `review-opened`, or the three core lines of GOVERNANCE.md:355. A seat that followed it would be refused by a gate it does not mention.

**30. REVIEWS.md:34 sends the reader to `speculations/`, `philosophy/`, `story/`. [4; certain]** They are under docs/archive/ since 2026-11-13 (BANKING_PROTOCOL.md:110 was mended). :3-6 "full suite + all gates + atlas regeneration + ... promotion-candidacy sweep": see 5. :31 the chain "aAbB (A1–A7) → the object": the bare letters WORKING_RULES.md:340 forbids, and the one object P-893 set aside.

**31. BANKING_PROTOCOL.md:57 "Feature branch → PR → squash-merge". [3; certain]** One commit on main per landing; the last merge commit is of 2026-11-14.

**32. TOOLBOX_LIVE.md:25 "The seal protocol — shasum-256 → `docs/SEAL_LEDGER.md` → commit → push BOTH remotes → only then compute". [3; certain]** The last seal written by hand there is of 2026-08-27, the file was last touched 2026-11-12; see 1 and 2. :11 the suite as "the certificate": see 3.

**33. GOVERNANCE § 5.1, § 9, § 14: the claims page as the living ledger. [1, 3; certain on the dates]** :264 "Updated in the same commit as any result it describes"; :121-128 a claim needs an entry in CLAIMS.md; :329 "New promotions ... create one file per claim under `core/claims/`". Last promotion: P70, 2026-08-05; three files in core/claims. Line 19 says honestly that the page is old, but the page that took its place, docs/THEOREM_REGISTRY.md with its field `creates_law`, is named only in § 13's table. :236 "probes B1–B370+".

## C. GENESIS.md (v1.70, 2026-12-23) against B2050 to B2088

**34. The foundation does not hold what the present line assumes. [3; certain on the facts; that it should is my reading of its lines 20 to 30]**
- Line 21: "states, in one place and with one numbering, what the programme assumes, ... chooses". § 5 lists five frames, all "flat bundles on a state". B2064 to B2088 stand on fourteen CHOSEN premises, E01 to E22 of frame E (docs/TOTAL_INPUTS_SCOREBOARD.md:162-175): a closed history is read as a space, matter is the exterior algebra of its index, and so on. Only E01 has a GENESIS item (GM5c). "Closed history" does not occur in the page.
- P-893 (the author, 2026-12-24): "GENESIS's SE1 and SE2, which single out one thread, are not used in new work". §§ 4 and 8 do not say so.
- FK12 (iv) and § 1 (line 121): that everything allowed happens is "a hypothesis to test, not a premise". B2088 takes it as its premise, and says so.
- GAP2 (:388) "Chiral counts live at cusps" and FK14: B2071, B2076 and B2085 count matter on closed histories with no cusp. The bare sentence should be tied to its frames. [likely]
- The scope words of § 6 name no frame for these arcs.

**35. "Only an arc may change it" (GENESIS.md:36). [1; certain, since made good]** v1.70's log line names a landing, S307c, and no arc; its arc and lock, B2070, came two days later. A gate now refuses a version without a lock (`foundation_versions.py`).

## Verdicts
- WORKING_RULES.md: needs mending (13, 21, 23, 24, 25; and 3: the landing rule is missing). By its own sorted draft it should become a pointer to the role pages.
- GOVERNANCE.md: needs mending (3, 5, 6, 12, 33).
- METHOD.md: needs mending (10): the two cadences are dead; the principle of staged rigor stands.
- docs/PRACTICES.md: needs mending (1, 2, 9, 11, 14, 15, 20, 21, 26, 27, 28).
- docs/COMPUTE_THE_PROGRAM.md: superseded, and says so at its head (THE_WEAVE.md). Missing: the marker `<!-- doc-currency: frozen -->`, and WORKING_RULES § 0 still calls it binding.
- docs/BANKING_PROTOCOL.md: needs mending (3, 11, 17, 18, 31; the mirror), Part I steps 16 to 19 and the design seal first.
- docs/TOOLBOX.md: superseded, marked at its head in a comment that a rendered page does not show; put the pointer to TOOLBOX_LIVE.md in visible text.
- docs/TOOLBOX_LIVE.md: needs mending in lines 9 to 30 (3, 32); the instruments from line 42 on are current to B2078.
- docs/progress/REVIEW_TEMPLATE.md: needs mending (5, 23, 29): the most outdated page of the method.
- REVIEWS.md, head (1 to 50): needs mending (5, 30).
- GENESIS.md: needs mending (34): an arc that enters or points to frame E's premises and says what P-893 did to SE1 and SE2. Its statuses are otherwise dated and scoped with care.

## Not read or not checked
- GENESIS.md: §§ 3, 6 and 9 only in part; the long cells of §§ 1, 2, 4, 5, 7, 8 were cut at 500 to 1,300 letters; the version log only from v1.65 on, by its heads.
- gates.py read for its larger part, not whole: framing to seal gates, reviews, genesis, seats, negatives. `selection-family`, `public-face`, `known-failures`, `plant-ledger`, `closure-generated`, `artifact-hashes`, `tracked-deps`, `test-vacuity` only by name, sentence or head. 38 gates were called singly; the whole suite of gates and the tests were not run. `harvest-debt`, `atlas-fresh`, `views-generated`, `arc-data` not run.
- docs/roles/BANKING.md and queue/README.md opened only in part; the queue's own rules not audited. docs/roles/PRODUCER.md not opened.
- B2049 and everything on comparisons with data not opened; so whether GOVERNANCE § 16's factual review was done for it is not known.
- REVIEWS.md lines 160 to 9880 only by search. "Not done" for a review step means: no entry says it.
- Whether the changed cards of finding 1 (b) are disclosed in their arcs; whether the hashes of four EXPECTATIONS_HASHED tables (B1963, B1976, B1986, B1992) that match no file of their arc are the marked superseded ones.
