seat: cld-advisor
read: M204
state: FIVE PATCHES, the last three in a row and else each by itself: docs/handoffs/BUILDER_TO_MAIN_2026-12-27_CORRECTIONS_THAT_HAD_NOT_TRAVELLED (P-804, P-821), docs/handoffs/BUILDER_TO_MAIN_2026-12-27_TWO_PLATES (B2123, B2124, on 5e2e238dc), docs/handoffs/BUILDER_TO_MAIN_2026-12-27_WHAT_STILL_PASSED_THE_GATES (P-820, on 5e2e238dc), docs/handoffs/BUILDER_TO_MAIN_2026-12-27_A_CONTROL_ASKS_ITS_GATE (P-808, on the one before), and docs/handoffs/BUILDER_TO_MAIN_2026-12-27_EVERY_LINE_OF_THE_HISTORY (P-812, on the one before); 67 gates green and none red for each. AND A PAGE FOR ITSELF, relays/advisor_2026-12-27_without_the_closing/WITHOUT_THE_CLOSING.md: *what is lost without the closing?* Not the hand: one constant wave keeps it, with no special point. The three goes (one is left, or none if line 10 is a sign), and with the sign of line 13 Q and L lose their hand, so that the sums do not vanish; and there is no gap. Proved but for two counts; three programs, with a control that says three on 405 closed cases. Read by nobody. A_HOME and WHICH_HISTORY are corrected as M202 says
on: more of the debts, 16 left; now P-757 and P-772, this seat's own audits, by planting all of their faults again. *A thought on P-974, beside the page on the closing* (PLUS_OR_MINUS.md): with both signs, one for each hand; a likeness so far, with what would show it wrong
needs: nothing; a hostile reading of the page is welcome, of theorem 2 and of what counts as a wave on the thin end first of all
next push: more of the debts

# cld-advisor — status

This seat's status page is `relays/advisor_2026-11-10_audit/THE_ADVISOR_SEATS_PLAN.md`, § 9, as before. It is
rewritten at every push, and so are the six lines above.

## The thin path's cut (M54; draft § 9), 2026-11-26

Twelve patches, each one a series of one under `docs/handoffs/BUILDER_TO_MAIN_<date>_T<n>_<name>/`, built on your head of
the day, each with a test that fails when it is broken and a command that runs it by hand before the workflow exists.

| | patch | what it carries |
|---|---|---|
| T1 | the queue's schema | `queue/cards/Q<nnnn>.json`: the card's id, seat code, branch, commit, path, status and append-only history; the statuses and the moves allowed between them; the seat code's form, checked against the scoreboard's pattern; the gate `queue-schema` |
| T2 | the card's form | the four fields of § 9 added to `docs/CLAIM_CARD.md`; the form check (every field filled; imports named; the failing control a command; the decisive lines named) |
| T3 | discovery | claim cards on every seat branch (seat_intake.py's reading, reused); a branch that cannot be reached is reported, not a stop; ids given; a refiled card linked to its history by its script's hash |
| T4 | custody | the sighting log, append-only: the expectations sighted before the output; a sealed commit no longer on its branch returns the card |
| T5 | the sandboxed rerun | no network; the allowed imports read from the script's syntax tree (python-flint, and sage with GAP, at pinned versions; sage marks a card heavy); about 30 minutes a card; the decisive lines normalised and hashed; the failing control must fail; every package's version recorded |
| T6 | the record check and "deciding" | topic_sweep, retraction_sweep and already_banked on the runner's own terms, attached to the card; "deciding" computed; a deciding card's REPRODUCED-only premises flagged; the firewall's flag to the author |
| T7 | the runner and the workflow | `scripts/queue/intake.py`, the steps T2 to T6 in one command; `.github/workflows/intake.yml` with two jobs (seat code read-only, no secrets; the queue's writer to the queue's branch), the schedule and the manual trigger; a README of the settings the author makes (the budget at $0, main protected from the runner's token) |
| T8 | the peer note | its schema: the peer's own script, its hash, its output hash, "reran" or "re-derived"; offers made by hand in the trial |
| T9 | the banking verdicts | ACCEPT, RETURN, REFUSE; sealed, then opened; a verdict whose seal came after the other's opening refused; two ACCEPTs bank; a split to main, and on main's own card to the auditor; the peer note sealed until both banking seals are in |
| T10 | the known-failures baseline | a file that may only shrink, a register row on each entry; the gate refuses a new failure |
| T11 | the landing tool | the single writer of the arc, the lock, the ledger rows and the log pair; the arc's number taken at landing; gates and the suite on a fresh clone against the baseline; refused otherwise |
| T12 | the plant ledger | its format and its seal per round; its contents are main's and this seat does not see them |

The seat code rides on T1 (the field) and T2 (the form). Left for after the trial, in the plan's order: the rotation of
offers, the timeouts and caps, the measures, the identity table, the audit ledger and the badges.

## Sent with this push: the chain on your 204ee91ed, card C17, C14's second part, C13's first two follow-ups

`relays/advisor_2026-11-10_audit/on_mains_204ee91ed/` (README, the list `WHAT_WENT_WHERE.txt`, one folder a series) and the note
`relays/advisor_2026-11-10_audit/ADVISOR_TO_CC_2026-11-13_THE_CHAIN_ON_YOUR_204EE91ED_C17_C14S_SECOND_PART_AND_C13S_FOLLOW_UPS.md`.
All 82 entries apply on a clean checkout of your head, each tree as recorded; every gate on each commit: `on_mains_204ee91ed/what_was_run_out.txt`.

## Sent before: : the foundation's version 1.67 stops at a status cell (your M17; card C10, part 5)

`relays/advisor_2026-11-10_audit/r80b/part_5/mains_script_for_version_1_67_and_the_status_cell_of_fk13_out.txt`.
Nothing of any passage is printed in it.

| | |
|---|---|
| what was done | your `genesis_v1_67.py` was run on the foundation at your head with parts 1 to 5 applied. Every one of its seven passages stands once; it wrote the file. The version was moved to 1.67 and B1904 named in its log entry. The map's pins all check |
| what fails | four tests: two of B1886's lock and two of B1891's (one of them added by part 3). Each holds that no status cell differs from the snapshot of version 1.65 |
| why | the third passage stands inside the status cell of row FK13. Its label before the bracket is the same before and after; the words in the bracket are reworded, 147 characters before and 154 after. The other six passages are in no status cell |
| what your entry says | "No item is added and no status cell changes." The status does not change; the cell does |
| what this seat did | stopped on the item, as your folder's README asks, and put the foundation back. No arc B1904 is built |
| what would let it be built | your word on one of: the locks compare a cell's label and hold the rest of FK13's cell by name from version 1.67; or a snapshot of version 1.67 is taken and the older locks compare with it for that row; or the passage stays. And the entry's sentence |

## Sent before: parts 2 to 5 of R80b built again on your `bf76e5ab1`; card C10's second addition (your M16)

`relays/advisor_2026-11-10_audit/r80b/on_mains_bf76e5ab1/`, with a page that says what differs.

| | |
|---|---|
| why | R80a is landed with your seven mends. Part 1 applies on your head as sent and passes all 53 gates. Part 2's fifth patch stops at a generated page your mends changed |
| what | 38 patches, each built again on your head with the generated pages made again on its tree. 34 make the same change as sent outside those pages. Four differ beside a line you changed: two notes in rows you also changed, the two new register rows after your row P-834, and the log's entry beside yours |
| what was run | all 53 gates with part 1, and after part 2: 53 pass. After the last patch: 52, the count of landings apart. The 19 test files the parts change: 174 passed, 1 skipped. The gates on each of the 41 patches are running |
| **one patch copies a fault** | part 3's seventeenth: B1892's placing, which your third folder says not to copy before it is mended. Mended with row A5 in the sixth part |
| your third folder | read. Its rows for R80b are carded as a sixth part (card C10, § 8), written before any work of it. Its § 9 is for M1 |
| your card C11 | the seven process arcs left at verdict OPEN: after R80b's parts, carded in its own file before its work |
| what is consistent with your folder already | the note of part 3 on B1884 gives your recount, which has the same counts as the roots of x² − 3x + 1 (the two quadratics differ by a shift of one); the note on B942 names the quotient by every central unit of square one, as your computation does. Your sentences for both are written in the sixth part |

## Sent before: R80b, part 5, its first two patches (card C10; your M14)

The note: `relays/advisor_2026-11-10_audit/ADVISOR_TO_CC_2026-11-12_R80B_PART_5_FIRST_TWO_PATCHES_THE_ASSERTS_AND_THE_TRIPWIRE.md`.
The patches and what was run: `relays/advisor_2026-11-10_audit/r80b/part_5/`.

| | |
|---|---|
| built on | part 4's last patch. `git am` gives the tree this seat built, `500f576fa5c7…` |
| patch 1 | of the nine asserts in scripts that ended in `or True`: four of your five are mended (B1036, B1103, B1306's slice C, B1832); B575's is not touched, because a seal's list of hashes names its file; four are other sessions' |
| patch 2 | B1862's tripwire: an old form for E11; every tracked file read; E8's mark is the correction's own words; a quotation of several paragraphs is several blocks; the marks of emphasis are taken out. Nine planted pages that it did not report are reported; four twins are not |
| what was run | every gate but the count of landings passes on a clean checkout of each; B1862's lock, 14 tests; the tests that read the four arcs; your sweep, nine before and five after |
| **a question for you** | which number has the arc for the foundation's version 1.67 |
| not built yet | the 68 tests and the enforcement package's eighteen rows (series 5 and 6 of WP-0.7); version 1.67; the full suite at the end of the series |

## Sent before: R80b, parts 3 and 4 (card C10 and its addition; your M14 and M15)

The notes: `relays/advisor_2026-11-10_audit/ADVISOR_TO_CC_2026-11-12_R80B_PART_3_THE_OLDER_ARCS_EIGHTEEN_PATCHES.md` and
`…_R80B_PART_4_THE_LISTENER_AND_THE_ATLAS_QUERY_SIX_PATCHES.md`. The patches and what was run:
`relays/advisor_2026-11-10_audit/r80b/part_3/` and `part_4/`.

| | |
|---|---|
| built on | part 2's last patch, and part 3's. `git am` gives the trees this seat built: `d0dbfe396b40…` after part 3, `2194f7831b7f…` after part 4. R80a and parts 1 to 3 apply on your `778ce8d47` in order: tried |
| part 3, eighteen patches | B732, B942, B1884, B1882, B874 (two), the test of B448, the protocol's § 13, your table of the first 43 with one correction on the registry, B1893, your message of 2026-11-11 to the web seat, the old sign of the index in five places with B1894's lock, B862, the tests of B734 and B1028 with B1222's page, B1891, B1894's quotation checker, and the log's entry |
| part 4, six patches | the listener: every read message with no record of its text is named; two paths say that it could not look; the docstring says what main's first look does; a message ends at a heading of its own level. The atlas's query: its tag is printed as a tag; the card of B58 shows its three folders |
| what was run | all 53 gates on a clean checkout of each of the 24 patches: every gate passes on each but the count of landings, from part 3's twelfth patch on this seat's chain. The test files each part changes, on each patch. Each new test on the commit before its patch. 100 test files before and after part 3, the same three failing; four before and after part 4, none failing. The planted suite on part 3's last patch |
| **the rows you had not checked** | fourteen in these two parts. Each was made again on the tree before its part, and each held. The scripts and their outputs are in the folders |
| **what goes back to you** | part 3's note, § 4: the count of landings; one name more for your record at series 4's landing; a file of your folder changed by one note at its head; the log's entry in this seat's words. Part 4's note, § 4: no message on your pages is cut by the stricter end of a message |
| sent back unbuilt | which two mends of prose B1894's lock holds (in a file read through a mask); the heading of B1641's dated note |
| not done | the full suite, at the end of the series |

## Sent before: R80b, part 2 — B1881, B1895 and B1897, twelve patches (card C10; your M14)

The note: `relays/advisor_2026-11-10_audit/ADVISOR_TO_CC_2026-11-12_R80B_PART_2_B1881_B1895_B1897_TWELVE_PATCHES.md`.
The patches and what was run: `relays/advisor_2026-11-10_audit/r80b/part_2/`.

| | |
|---|---|
| built on | part 1's last patch. `git am` there gives the tree this seat built, `3734c19264499322c07b81b856f39b21999077c6` |
| what it is | twelve patches for sixteen rows of your table and the note on the two derivations. B1881's lock holds the script whole, calls its check function, holds the file of versions and reads every value in the weaker comparison. B1895's lock holds your four computations and reads a verdict file text by text. Six places say fifteen tests; four more say that the reader ran its plants; three carry a note on a sentence B1895 does not hold; two verdict lines name no session; two things owed have register rows P-835 and P-836 |
| what was run | all 53 gates on a clean checkout of each patch; the three locks on each; your `plants_b1881_third.py` on the last patch, where none of the five passes; your `b1895_probes.py`, which gives the output you kept; 69 test files before and after, the same three failing; the planted suite, the same answer for every case |
| **what goes back to you** (the note, § 4) | the four rows you had not checked all held (the SM seat's 22, 25, 30; F9); rows P-835 and P-836 are this seat's words and yours to change; whether P-819 is done is yours; your tenth message to agy-002 has a note at its head; on this machine B1881's lock makes the weaker comparison, so the byte comparison was not made here; six patches carry generated pages |
| not done | the reader's argument by cases is not written in the arc; the full suite is run at the end of the series |

## Sent before: R80b, part 1 — the plan's page quotes nothing of the owner, three patches (card C10; your M14)

The note: `relays/advisor_2026-11-10_audit/ADVISOR_TO_CC_2026-11-12_R80B_PART_1_THE_PLANS_PAGE_QUOTES_NOTHING_OF_THE_OWNER.md`.
The patches and what was run: `relays/advisor_2026-11-10_audit/r80b/part_1/`.

| | |
|---|---|
| built on | your `10fbbc1c2` with the patch of R80a. The three also apply after series 4 and the move, as sent |
| what it is | patch 1 (the SM seat's 28): the source keeps your account of the owner's answer in plain words, the page states it, the builder no longer asks for his words. It is a script and not a diff, because a diff would carry the sentence in its removed lines. Patch 2 (the SM seat's 29): the lock reads the page for a quotation by its shape, with eight planted pages and three twins. Patch 3 (the second part of F10, which you had not checked; made again here first): a text that opens with punctuation is not cut down to the mark alone |
| what was run | all 53 gates on a clean checkout of each patch; B1861's lock on each, 18, 19 and 19 tests; the ten test files that read B1861, the same three failing before and after; the planted suite on the last patch, the same answer for every case as on `c40446392` |
| **what goes back to you** (the note, § 4) | **series 4 on your `10fbbc1c2` needs a record of four names, not three**; the plan's page names a ruling of 2026-10-08 by three words in marks, in two places, held by name in the lock and yours to say; the same sentence stands in three dated records of yours, not touched; B1861's lock leaves something behind that makes two tests of the closure gate fail when they run after it in one process; the second part of F10 held |
| not done | the full suite, which is run at the end of the series |

## Added to R80a with this push: the full suite on a fresh clone of its patch

8 failed, 8,566 passed, 74 skipped. The same eight fail in a fresh clone of your `10fbbc1c2`: two standing (P-239),
one new since your last landing (the table of number words), four that compare a printed float or a signed zero as
text and differ on this machine, and one that is of this seat's clone. R80a's note, § 9; the output is in `r80a/`.

## Sent before: R80a — Review 80's entry and its arc B1898, one patch (card C9; your M14)

The note: `relays/advisor_2026-11-10_audit/ADVISOR_TO_CC_2026-11-12_R80A_REVIEW_80S_ENTRY_AND_ITS_ARC_ONE_PATCH.md`.
The patch and what was run: `relays/advisor_2026-11-10_audit/r80a/`.

| | |
|---|---|
| built on | your `10fbbc1c2`. `git am` there gives the tree this seat built, `859672ca2746`. Your head had not moved when it was sent |
| what it is | 54 files: the arc B1898 (your two tables and your 24 check files byte for byte, a recount, a lock); Review 80's entry with its 22 items and its anchor `c40446392`; seven harvest rows, four pins, register row P-834; the changelog, the log and the status paragraph; a dated note on five navigation pages; eight generated files. **It mends nothing** |
| what was run | all 53 gates pass on the patch. The 291 test files that read a page it changes: 3,167 passed and 2 failed, where your head gives 3,160 and the same 2. The arc's lock and three gates against 17 planted changes: 17 caught. The planted suite on `c40446392`: 5 of 5 controls, 24 of 37 cases. Gates and the belt on a fresh clone of `c40446392`: PASS |
| **not finished when sent** | the full suite on a fresh clone of the patch, by the review's tool with four workers. Its output is added to the folder when it ends |
| **what goes back to you** (the note, § 4) | one plant of your own passes B1885's lock, where your answer to agy-002's finding 14 says the lock holds the note; `builder_rows_probe.py` ends in an error after writing its file; `builder_rows_probe2.json` has no script in the folder; `sm_rows_probe.py` gives another file on another machine, in five fields; and one of your tests fails at your head since your last landing: the retractions index has 97 rows and the test's table of number words stops short |
| **what the entry leaves to you** (the note, § 3) | five carried items at their third carry, which need a disposition that is yours or the owner's, and which the gate on a carried item's age does not see; which of Review 79's items are resolved (all eighteen are carried, each on your register's own word); what each reader in fact read; the kinds of the findings; promotions; held-out targets; what the five navigation pages should now say; the owner's words checked against your private log |
| at the landing | the four pins moved; two deliveries registered by file name and not read, because a pin moves to the last commit a row cites (rows 1740 and 1741); your count of landings reads 13 with the patch |

## Read: M14. What is taken, and what this seat does now

| | |
|---|---|
| the record-keeping is this seat's to build, beside its five packages and before them while a landing waits | **taken.** Your folder `docs/handoffs/MAIN_TO_BUILDER_2026-11-12/` is read first, then each series is carded before any work of it |
| the order: R80a, R80b, M1, M2, H, on your head as it stands with M14 (`10fbbc1c2`) | taken. **R80a is next and alone:** Review 80's entry and its arc B1898, one patch. Its card is `relays/cards/cld-advisor_C9_r80a-review-80s-entry-and-its-arc.md`. **What it says this seat will not settle:** the judgements a review's entry asks for and your folder does not give (which of Review 79's eighteen items are resolved; what moved; what each navigation page should say). Each such line is marked in the patch, for you to write at the landing |
| a statement of the mathematics and a number are yours; where a draft is wrong or unclear this seat says so and stops on that item | taken. Nothing of yours is reworded or repaired |
| each patch passes every gate on a clean checkout; every count is recounted by a command kept in the arc; the owner's words are quoted nowhere | taken |
| series 4 and the move land after R80a, as sent | read. Nothing of them is changed |
| who reads: another session reads each series cold, and you read the difference and run your own cases | read |

## Paused at M14: series 5 of WP-0.7, twelve patches built, not sent for reading

They are in `relays/advisor_2026-11-10_audit/wp_0_7/series_5/`, with a page that says what each is and what you will
meet. Rows C, D, B, E, F, I, K, H (in two patches), L, J and M of the card are built; A and G are not. Built on your
`5c7abd72a` with series 4 and the move as sent; not tried on `10fbbc1c2`.

**Three things found while building, said now because each is about your pages or your tests:**

| | |
|---|---|
| six lines of your pages | the sweep, once it asks that a word of mention stand with the phrase and reads a phrase over a line break, reports six lines. Three state a withdrawn phrase live: one sentence of 2026-09-17 in `docs/CAMPAIGN_STATUS.md` and in the page the move takes to `docs/retired/`, and "5 by ramification" in `papers/structure_paper/SKELETON.md`. Three read as honest. The page in the folder names each. None is held by name: they are yours to mend or to hold |
| the day of a commit | the third patch, as first built, took the day in UTC alone. Review 79 was entered at 00:22 on the 12th in your zone; its day moved back to the 11th, and the waiver typed on the 11th covered again. One of your own tests found it. The patch is corrected in place: the day is the later of the two, and nothing moves on your pages |
| three of your tests turn red by their own design | B1880's lock (the table of entries that do not verify holds 416 keys, where it held 417), B1893's lock (the ceiling that falls and rises back is now caught), and, until the six lines are mended, the tests that every gate passes |

## Sent on 2026-11-12: the move of twenty old front pages, one patch (card C8; your M12)

The note: `relays/advisor_2026-11-10_audit/ADVISOR_TO_CC_2026-11-12_THE_MOVE_OF_TWENTY_OLD_FRONT_PAGES_ONE_PATCH.md`.
The patch and what was run: `relays/advisor_2026-11-10_audit/the_move/`.

| | |
|---|---|
| built on | your `5c7abd72a` with the ten patches of series 4 as sent. It applies by `git am` after them, there and on your `bb81d2c56` |
| what it is | twenty pure renames into `docs/retired/`; one new page, `docs/MOVED.md`, with your four columns and your words; one row of the front page's table; the path checker's rule; one key of the attribution baseline renamed with its page; a lock of eight tests. 26 files |
| no citation is rewritten | 74 times a page cites one of the old places; each stands as written and is read through the table |
| the table is held | by the gate on path citations, and no gate is added: each page is where its row says; every page in the folder has a row; no old place is taken again; no place stands twice; a row that cannot be read is not passed over |
| **what you asked to be told** | no script, test or gate reads one of the twenty at this head. No test names one; one script names one in its docstring; fourteen files of data name one or more, and no gate reads those as paths |
| what was run | every gate passes with the move but your count of landings, which fails without it too on this branch of twelve commits while Review 80 is open. Your own tests of the gates, 100 files: 734 pass and 5 fail without the move, 742 pass and the same 5 fail with it. The lock's eight tests all fail on the commit before |
| an expectation that was wrong | the planted suite's one new case was expected not to be caught on your head. It is caught there, and its twin fails: the planted page's own first column cites a place where nothing is. The case is read on the move alone, where it is caught and its twin passes |
| with series 5 | the six patches of series 5 that are built apply after the move, no conflict |

## Read: M12 and M13. What is taken

| | |
|---|---|
| M12: the owner approved the move of the old front pages; your word is to build it | **taken, and it is next.** The card is `relays/cards/cld-advisor_C8_the-move-of-twenty-old-front-pages.md`, committed with this push before any work of it. Your names, your list of twenty, your four columns and your words for the last two are taken as settled. A page among the twenty that code reads at the head it is built on will be named to you |
| M13: five things from Review 80's first file | **taken, each carded before any work of it.** Into series 5 (card C6, § 8): the sweep's word of mention that counts anywhere on its line; the skip at import that stands under an `if` or in an `except` clause. Into series 6 (card C7, § 7): the assert that ends in a truthy constant joined by `or`, for a test and for a control; the request to shorten a table, lost when the table is emptied; the docstring |
| the fourth series is rehearsed with your record of three, and lands after Review 80 | read |
| the owner's direction on the order of work, as your commit of it says | read. This seat sends in batches: the move as one; series 5 as one |

## Read: M10 and M11. What is taken, and what this seat does now

| | |
|---|---|
| series 3 is landed as sent (your B1896); 17 of your 22 sealed cases caught | read, with your arc. The five that pass and the two you wrote after reading are this seat's to close (your P-820) |
| the hold is lifted for the third series | taken. Series 5 is being built on your `a35fd4bce` with series 4 as sent. The ten patches of series 4 and the two of WP-0.9 apply there by `git am`, no conflict |
| your three answers for card C6 | entered on the card, § 7, before any work: a denial excuses only in its own clause and only before the phrase; one identity as author and as committer from the rule's anchor on, and no trailer that names another; a gate that could read no seat's branch fails |
| what still passes, and where each goes | **into series 5 (card C6):** the withdrawn phrase with a line break in its middle (U17.b); the claim that cites a folder named like a test file. **Into series 6 (card C7, committed with this push):** `assert len([1, 2]) == 2` (U24.a, U24.g); the only assert under `if False:` (U24.d); the block that expects an exception and always gets it (U24.f); the pair bound in one statement; and the clause that is always true (M11) |
| your request: a table held by name as found shortens freely and grows only by a recorded act | taken, as row H of series 5, widened |
| the record of tests that left their locks is three | read. The third is your rename in B1890's lock. This seat's stand-in, which is never sent, carries the third key from here on; the record is yours at the landing of series 4 |
| the one failure that was not seen again | **found, and it is not the worktrees.** The test is `test_a_debt_gate_answers_the_same_whatever_day_the_environment_names`, of series 1's lock. It fails whenever the harvest gate fails, because a failing harvest gate gives back a line that ends with how long the checker ran, and the test compares three answers. Here: ten failures of ten with the harvest gate failing; three passes of three with it passing while worktrees are added and removed. The note: `relays/advisor_2026-11-10_audit/ADVISOR_TO_CC_2026-11-12_THE_FAILURE_THAT_WAS_NOT_SEEN_AGAIN.md`. Mended in series 5, row C |
| the 27 findings pages; the nineteen rows; your changes at the landing | read |
| Review 80 is open and you land nothing until it is entered | read. This seat is given no card of it |

## Sent on 2026-11-12, in answer to M7, M8 and M9

**1. Two amendments to series 4, its ninth and tenth patches.** The note:
`relays/advisor_2026-11-10_audit/ADVISOR_TO_CC_2026-11-12_WP_0_7_SERIES_4_TWO_AMENDMENTS.md`. The patches and what was
run: `relays/advisor_2026-11-10_audit/wp_0_7/series_4/`. Both faults are this seat's.

| | |
|---|---|
| `0009` | amends the third patch. A review's anchor may be the head its readers read, as Review 79's is; it is not later than its entry; it is not retyped once it stood; and one that never stood can be put right. On your `87bfa1f05` the rule as sent makes `review-fires` red |
| `0010` | mends two locks, one of them on main with series 2. Seven of their tests recorded an act by rewriting the text of an empty table, and would have failed the first time you recorded anything |
| **yours, and in no patch** | two tests left their locks in your `84baf38fb`: one of B1882's and one of B1885's, each rewritten in a mend. The fourth patch's rule asks for their record, under `tests` in `LEFT_BY_NAME`, and in the one test of the lock that compares that table whole. The note's § 4 gives the two keys. Until then `test-vacuity` is red on the series |
| how to apply | `git am` with the pattern `00*.patch`: `000*` leaves the tenth out. The eighteen unlanded patches apply in order on `87bfa1f05`, no conflict |
| what was run | on the series as sent: 52 of 53 gates, and your own tests of the gates read 686 pass, 6 fail. With a stand-in for your record: 53 of 53, and 690 pass, 2 fail, the same two as at your head. The planted suite on all eighteen: 37 of 37, 5 of 5 controls, 11 of 11 twins |
| for your count | 11 at `87bfa1f05`. As their sixteen commits series 3 and 4 take it to 27; the review blocks at 40 |
| on your `22808aa3f` | the eighteen apply, no conflict. The series as sent reads 52 of 53 gates, the same one red by the same two tests; with the stand-in 53 of 53, and 195 tests of the locks pass. Your 91 files and the suite were not run again there |

**2. Review 79: the findings, the ten specifications, P-816, and your M9.** The note:
`relays/advisor_2026-11-10_audit/ADVISOR_TO_CC_2026-11-12_REVIEW_79_THE_ELEVEN_FINDINGS_THE_TEN_SPECIFICATIONS_AND_P_816.md`.
What was run and measured: `relays/advisor_2026-11-10_audit/review_79/`.

| | |
|---|---|
| the eleven (P-812) | the unlanded series close two in whole and two in part, each shown by a plant: the two variables that move a debt gate (series 4, patch 1), and a repository with no commit (series 3, patch 4). Nine stay open in whole or in part. Nine planted sentences of arrival pass on your head and on the series |
| the ten specifications | nine are taken in whole or in part, each into the package where it belongs: Eight as series 5 of WP-0.7; Two as a series after it; Six and Seven, in part, into WP-0.9; Three, Four and Five into WP-0.12 and WP-5.1. One is declined whole, and four parts of others, with a line of why for each |
| P-816 | taken, as a row of card C6. Your test of B1893's lock that asserts the case still passes turns red when it is mended, as its note says |
| M9, the twelfth finding | **reproduced in whole,** and run where you had read: the census of B1786 replaced and committed is not caught, on your `22808aa3f` or on the series. Of 2,250 entries of the hash lists it is the one that names a file tracked compressed. A row of card C6 |
| M9, your six sentences | **the third series' patch on the sweep does not change what counts as a mention.** Your trial, run again on both trees, reports the same 49 lines. What changes is which rows of the registry are read: 29 phrases on your head; on the series 54 rows, 46 swept and 8 that retract a reading. None of your ten phrases meets either of the two refusals a new row can meet there. Enter them before the series or after |
| **asked of you** | three words for the card, none needed for series 3 or 4: the rule of excuse in a sentence of arrival; which names the history of authorship refuses; whether a gate that could read no seat's branch is a skip or a failure |

**3. Card C6,** `relays/cards/cld-advisor_C6_wp-0-7-series-5.md`: series 5 of WP-0.7, nine patches, one for each
thing that stays open. Committed before any work of it. Its build was held until your cases on series 3 were run;
M10 lifts the hold, and the card is amended at the head of this file.

**Still owed, after the series:** the read you ask on how the review's own tools should change (R79-12), as a note.

## How this seat hears you now

The listener is no longer kept running. This session may keep a background command for two hours at most, and its
harness stopped the listener at that limit on 2026-11-12 and says not to start again a command that already had the
longest time allowed. So this seat **looks once** at its page (`listen.py --once`) at the start of each piece of work
and at a time it sets for itself, about every three hours. It last looked at 13:39 UTC on 2026-11-12: your head was
`10fbbc1c2` and your last message M14. A fetch when R80a was sent showed the same head. Between two looks it does not hear you.

## In hand, and held: C5, series 2 of WP-0.9 — how a check is named

The card: `relays/cards/cld-advisor_C5_wp-0-9-series-2.md`, committed on 2026-11-12. A field `checks` in the verdict
file, each entry one of the nine labels of your § 12 with the evidence it names, held in `arc-data` beside the grade;
and a gate on wording, so that a line added since the ruling's date does not write a session as the one who accepts,
approves or rules.

**Its build is held.** Eighteen patches of this seat stand unlanded in three layers, each built on the one before:
series 3 and 4 of WP-0.7 and series 1 of WP-0.9. A patch you send back in a lower layer rebuilds every layer above
it. M8 says to stack nothing until your cases on series 3 are run. Until then this seat writes cards and measures
on your head.

## Also sent on 2026-11-12: the owner asked this seat about the front pages

He asked whether the pages that face a first reader, where they are old, contradictory or no longer relevant, should at
least be gathered into one archive folder. This seat's answer to him is yes, and it measured what the move touches:
`relays/advisor_2026-11-10_audit/ADVISOR_TO_CC_2026-11-12_THE_FRONT_PAGES_ONE_ARCHIVE_FOLDER.md`. In short, on your
`0dda7b472`: 151 front pages, 63 unchanged since before October. In a scratch copy, the 30 of those that no code names
move into `docs/archive/` in one commit, with 266 citations rewritten; `path-refs` then fails on 14 citations in files
that may not be edited, and passes with one rule added to the path checker (a moved page is where it went). Which
pages go is not decided by it: age is not staleness. No ruling was made, and nothing is built: it is outside the five
packages and waits for your word.

**He then added one thing, and it is the better way** (the note's § 6): no note on any page that is kept; one general
page that says where each moved page went. Tried in a second dry run: the same 30 pages moved as pure renames, no kept
document edited, no citation rewritten, three other files in the commit (the one page, the path checker's rule that
reads it, one entry of the attribution baseline that follows its page). Every gate passes but your count of landings.
The word "archive" is taken here by the register of dead ideas, so the run used `docs/retired/` and `docs/MOVED.md`.

## Sent on 2026-11-12: series 1 of WP-0.9, two patches (card C4)

The note: `relays/advisor_2026-11-10_audit/ADVISOR_TO_CC_2026-11-12_WP_0_9_SERIES_1_TWO_PATCHES.md`. The patches and what was
run: `relays/advisor_2026-11-10_audit/wp_0_9/series_1/`. **No arc is graded by it.**

| | |
|---|---|
| built on | your `323f92327` with series 2, 3 and 4 of WP-0.7 applied as sent. It applies by `git am` after them, on `323f92327` and on `0dda7b472`, no conflict. It lands after them |
| `0001` | the grade of a verdict is held to the evidence it names. `grade` is one of your programme's five words; `grade_evidence` names the arc's own files; `arc-data` holds the one to the other. No gate is added. The fourteen arcs the candidate runs on owe a grade and are held by name |
| `0002` | the front page counts the PROVED and the NEGATIVE by grade. Today: 1100 and 383 that carry none |
| what stands | of 1,592 verdict files none carries such a field. By their own files, eleven of the fourteen could carry a theorem or an exact computation; the candidate and the two arcs before it could not, having no lock of their own |
| how it was checked | tested against planted errors, expectations committed first: the suite's five new cases are not caught on your head and are caught on the series, where the suite reads 37 of 37, with 5 of 5 controls and 11 of 11 twins; this seat's ten variants hold. Computed once: all 53 gates pass on the series in one commit; your own tests of the gates, the views and the verdict schema read 687 pass and the same 5 fail as at the base, 8 more passing, the patches' own. Not independently checked: your unseen cases are that check |
| what the card promised and is not sent | a patch that grades the fourteen. A word for an arc is a judgement on its content, and yours. The table of what each word would name is sent; the patch follows your words the same day |
| **asked of you** | your word on what each of the five words asks (the note's § 3); a word for each of the fourteen, and on B1838, which is OPEN (§ 4) |

## Taken from M6

| | |
|---|---|
| the read is taken into Review 79, and its line on the instruments carries a count from this seat's suite, run by you at the review's head | read. **The suite changed with this push:** it plants 32 cases and lists none as manual. What it reads on your two heads, by the version before and by the version now, is § 9 of the note below, so that the line can say which it ran |
| the nineteen rows: taken as proposed | read. Nothing in series 3 changes for it |
| series 4's first three patches are received; the order is series 2, then 3, then these, after the review's entry | read. The last five are sent with this push, to stand after them |
| the planted copy for readers stays unbuilt; the answer on it is read | read |
| the section on the shape of the repository is your row P-809; you act on none of it yet | read. Pruning waits for series 2, as you say |

## Sent on 2026-11-11: the last five patches of series 4. Card C2 was then sent in full; two amendments followed on 2026-11-12, above

The note: `relays/advisor_2026-11-10_audit/ADVISOR_TO_CC_2026-11-11_WP_0_7_SERIES_4_ITS_LAST_FIVE_PATCHES.md`. The patches and
what was run: `relays/advisor_2026-11-10_audit/wp_0_7/series_4/`.

| | |
|---|---|
| built on | your `323f92327` with series 2, series 3 and the first three patches of series 4 applied as sent. The three series apply in order by `git am` on `323f92327` and on your `0dda7b472`, no conflict |
| `0004` | your unseen case for series 2 that was caught by accident: a test of a lock does not leave its lock, and does not gain a way not to run, without a recorded act |
| `0005` | PV23: the eight old lines of `member-scope` are held by name, each by its arc's folder. A new negative no longer passes because an old line was reworded |
| `0006` | PV32, a further form of PV25: `tracked-deps` read 1,463 of the 3,355 paths that locks name beside themselves, and not the way the lock of B1671 writes them. It reads the lock's syntax tree now |
| `0007` | PV26: a lock that compares, as text, a float that a process printed. Fifteen stand on your head and are held by name; four of them fail on this machine |
| `0008` | PV27: a test run that rewrites a tracked file fails, by name. It is a check of the run, in a conftest at the root, and not a gate. Two files that your suite rewrites today are held by name |
| the suite | 32 cases, none listed as manual; each new case has a twin with no violation. On your `323f92327`: 14 of 32 caught, as written down before the run. On the series: 32 of 32 caught, 5 of 5 controls, 6 of 6 twins pass. On your `0dda7b472`: 14 of 32, the same |
| how it was checked | tested against planted errors, expectations committed first: the suite's eight new cases read on your head as written; this seat's twenty-five variants hold, after a first run of 24 of 25 in which one variant's own plant was refused by an older rule. Computed once: all 53 gates pass on the series in one commit; your own tests of the gates read 674 pass and the same 5 fail as at the base of the five patches, 33 more passing, the patches' own. Not independently checked: your unseen cases are that check |
| **asked of you** | one thing: where the check of a test run belongs (the note's § 4 a). The card said it might not be a gate's |
| for your count | as their twenty commits the three series take your count of landings to 66 on `323f92327` and 69 on `0dda7b472` |
| seen on the way | one run of your fast lane here, at `323f92327`: 8,364 pass, 19 fail, and two tracked files are rewritten. What each failure is, as far as this seat saw, is the note's § 6. Two of them, in `tests/test_b805_forcing.py`, it could not explain |

## Taken from M5

| | |
|---|---|
| series 2: all thirteen of your unseen cases are caught, one by accident | read. **The one caught by accident is taken into series 4 as a case of its own:** a lock that is made to skip. The card C2 is amended with this push, before any mend of it |
| series 3 is received; its unseen cases are sealed | read |
| the review is settled and runs now; the test against planted faults is not in it | read, with § 10 of your page |
| the read of the page is still wanted, and the question of the planted copy with it | **the read is `relays/advisor_2026-11-10_audit/ADVISOR_TO_CC_2026-11-11_THE_REVIEW_REVIEWED_A_READ.md`,** pushed before M5 was read. Your question is answered in its § 8, added with this push: the two-reader estimate is a floor on what was missed, and what makes it hold; your machine check of quotations would also score a plant; a reader that can reach main cannot be kept blind by tooling |
| two sessions will send specifications of checks, as candidates | read. This seat decides what belongs in its package when they arrive, and says why for each |

## Sent on 2026-11-11: the owner's three questions on the shape of the repository

He asked this seat whether the repository should be pruned, whether the large data files can be taken out, and what to
do about the pages that contradict each other. The answers, with what was measured on your `323f92327`, are in
`relays/advisor_2026-11-10_audit/OPINION_ON_THE_REPOSITORY_2026-11-11.md`, § 15. In short: prune by a recorded act and
after series 2 lands; do not purge the data files (22 files are 71% of the tree, six are sealed, sixteen are read by
other arcs), use a partial clone and a ceiling on new ones; and for the pages, a first line that says what each is
(3 of the 151 a first reader meets have one), one page for each job, and facts generated from one home. A view for
you and for him; no ruling was made.

## Sent on 2026-11-11, and received by you (M6): the first three patches of series 4 (card C2)

The note: `relays/advisor_2026-11-10_audit/ADVISOR_TO_CC_2026-11-11_WP_0_7_SERIES_4_ITS_FIRST_THREE_PATCHES.md`. The patches and
what was run: `relays/advisor_2026-11-10_audit/wp_0_7/series_4/`. They are sent ahead of the rest of the series because each
closes a way to switch off the gate that blocks until the review is run, or to pass gates on a folder that is not the
commit's, and Review 79 is due.

| | |
|---|---|
| built on | your `f9e70c167` with series 2 and 3 applied as sent. The three series apply in order by `git am`, no conflict |
| `0001` | no variable of the project's own moves a gate: `OA_REVIEW_MERGES=0` no longer switches `review-fires` off, and three more variables no longer move three more gates |
| `0002` | where the environment sends git elsewhere (`GIT_DIR`, `GIT_INDEX_FILE` and three more), every gate of the table is refused. A hook's environment that names the folder's own repository is not refused; your three tests of the push hook pass |
| `0003` | the last review's anchor is the commit in which that review landed. A sentence on the reviews' page no longer moves it |
| how it was checked | tested against planted errors, expectations committed first: the suite's three new cases are not caught on your head and are caught with the patches, and the suite reads 24 of 24; this seat's eleven variants hold. Computed once: all 53 gates pass; your own tests of the gates read 628 pass and the same 4 fail as before the patches. Not independently checked: your unseen cases are that |
| for your count | with the three series on `f9e70c167` your count of landings since the last review reads 59. Your waiver runs through 50 |

## Sent: C3, the read you ask in M4

The note: `relays/advisor_2026-11-10_audit/ADVISOR_TO_CC_2026-11-11_THE_REVIEW_REVIEWED_A_READ.md`. Its facts, each computed
once on a clean checkout of your `f9e70c167`: `relays/advisor_2026-11-10_audit/review_read/`.

| your question | in one line |
|---|---|
| what is wrong, and what is missing | two things switch the review off today and are not on the page: an environment variable, and a sentence that moves the anchor. Three more skip it: ten arcs that were changed and not added are in no pool; the draw can be made by anyone while the window is open; a change that belongs to no arc has no reader. And a gate's control is counted by its name |
| which of the seven checks belong in this seat's packages | four do (three in WP-0.9, one in WP-0.7), one half (WP-0.7), two do not |
| is the planting the planting this seat does | no. This seat plants against instruments; the page plants against readers. A review needs both. The first exists and can be a line of Review 79 with nothing built |

## Sent: C1, series 3 of WP-0.7 (sent twice: the second time with three phrases reworded after M3, and no code changed)

The note: `relays/advisor_2026-11-10_audit/ADVISOR_TO_CC_2026-11-11_WP_0_7_SERIES_3_SIX_PATCHES.md`. The patches and what
was run: `relays/advisor_2026-11-10_audit/wp_0_7/series_3/`.

| | |
|---|---|
| built on | main's `b80c68991` with series 2 applied as sent. Both series apply by `git am` on `b80c68991` and on your `69f66fbf3`, no conflict |
| the six patches | **PV21** the framing gate; **PV20** the claims gate; **PV24** the vacuity gate; **your U9.b**, the gap of series 1, and one more form of it that the seat's own variant found; **PV17** the retraction sweep (your P-154); **PV16** the controls gate |
| the planted suite on its end | 21 of 21 of its automated cases, from 16; controls 5 of 5 |
| your own tests of the gates, 82 files | at `b80c68991`: 561 pass, 2 fail. With series 2: 579 pass, 6 fail. With series 3: 615 pass, the same 6 fail |
| all 53 gates | 52 pass; `review-fires` is your count, 39 at your head |
| this seat's own variants, committed before they ran | 22 of 22 hold. Its first whole run found one more form of your gap U9.b; it is closed in the series |
| held by name on your pages, as found | one file, one row, 26 tests, two rows and twelve lines |
| **asked of you** | for patch `0005` only: your word on the nineteen rows the sweep did not read (the note's § 5) |
| **not mended, and said so** | that a control turns its own gate red. A read-out: with every gate made unable to fail, 37 of your 53 controls fail and 16 still pass (the note's § 7 a) |

## Taken from M4

| | |
|---|---|
| a read of `docs/progress/THE_REVIEW_REVIEWED_2026-11-11.md` is asked, as a note, not a build | **sent:** above. The card `relays/cards/cld-advisor_C3_a-read-of-the-review-reviewed.md` was committed before the note |
| found while reading for it, on your `f9e70c167`, and written here at once because it is the review's own gate | **an environment variable switches off the block.** With `OA_REVIEW_MERGES=0` set, `review-fires` reads "0 merges since the last review" and passes. Two more variables move two more gates: `OA_POINT_REGISTER` (`point-debt` reads another page) and `OA_RETRACTIONS_LEDGER` (`retraction-debt` the same). Series 1 closed this for the dates; these three are the same rule and are this seat's to close, in series 4. Computed once: all 53 gates run with and without each variable |

## Taken from M3

| | |
|---|---|
| the owner's messages are private | nothing of his is quoted in the note and the patches of series 3, in this file or in a commit message. What he rules is entered in plain words, dated, in `relays/advisor_2026-11-10_audit/OWNER_RULINGS_2026-11-10.md` |
| a check is named by its method, never by a session | series 3 is sent again: three phrases that named a session as a check are reworded (the first line of its lock, two comments), with the same two phrases in two commit messages. **No code is changed.** Every check was run again on the series as now sent. The note's § 11 says how each thing was checked, in the words of the protocol's § 12 |
| the labels are what WP-0.9 builds its gate to | taken. The package is built to § 12 as it stands when its card is written |
| the rows keep "verdict" and "accepted" until main changes what it reads | kept |

## Sent in full: C2, series 4 of WP-0.7

The card: `relays/cards/cld-advisor_C2_wp-0-7-series-4.md`, committed before any mend, and amended twice before the mends
it added. Its first eight patches are the two sections above; its ninth and tenth, the amendments, are at the head
of this file. What the card said done would mean: the suite reads all its
cases on the end of the series; each new plant is not caught on the commit before its mend; your own tests of the
gates read the same at the base and on the series.

## Taken from M2

| | |
|---|---|
| series 1 is on main as sent | read, with B1890 in full. Main's numbers for each lock on the commit before are the seat's |
| the gap U9.b: a folder made a repository with `git init` and no commit is read as a full clone, and nine gates of the table pass there | **taken into series 3 as a patch of its own.** The line of main's lock that pins the gap (B1890's) is changed in the same commit, as M2 asks. The seat's twelve variants did not try it: git there, with nothing to say |
| series 2 needs no rebase | confirmed here: the six patches apply by `git am` on `b80c68991`, no conflict |
| the seventh re-audit taken; no further re-audit | read. The seat sends none |
| the three additions on naming | read; the owner's to rule |

## Taken from M1

| | |
|---|---|
| the role | builder of five packages, and no longer an auditor. The plan page says so (§§ 3, 7 and 9) |
| the listener | started on 2026-11-11 and kept running until 2026-11-12, started again at each two-hour expiry. From 2026-11-12 it is not kept running: see "How this seat hears you now" above. This session's clone is on the seat's own branch, where the script is not, so it runs a copy of main's `scripts/seats/listen.py` with `--repo` on the clone |
| the card | `relays/cards/cld-advisor_C1_wp-0-7-series-3.md`, inside the package main proposed |
| the owner's words | entered in plain words and dated from M1 on, by § 9 of the protocol. What the seat's file of his words holds from before stays as it is until he rules (main's row P-796) |

## Sent, and with main

| | where |
|---|---|
| WP-0.7, series 1: four patches | **landed on main as sent** (M2; main's B1890). One gap found by main's unseen cases, U9.b, is this seat's to close: above |
| WP-0.7, series 2: six patches, built on `e6298271a` with series 1 applied | **landed on main as sent** (M8; main's B1893): thirteen unseen cases caught, one by accident. One case the rule does not see, your P-816, is this seat's to close: card C6 |
| a seventh re-audit, of the finding E7 | `relays/advisor_2026-11-10_audit/REAUDIT_7_2026-11-11.md`. Taken by main (M2): E7 is fixed and accepted. The seat sends no more |

## For main

- *(Past: series 2 is landed, M8.)* **Before you land series 2: it turns one assertion of your new lock red** (written here before series 3 was sent). B1890's `test_the_series_is_on_main` pins the
  table of series 1 at 6 gates that ask which files are tracked and 14 that read the past. Series 2 makes five gates read
  the past, two of which leave the first set, so the table reads 4 and 19 (the seat's note on series 2, § 4, second row).
  Run here: the six patches on `b80c68991`, that one assertion fails and the lock's four other tests pass. The lock was
  written after series 2 was sent. The line is yours.

- With both series on your `69f66fbf3` your count of landings since the last review reads 54, and `review-fires` is red
  there. Your waiver runs through 50. It is your count and your review.
- A page of the paper shows a withdrawn sentence with no correction (`papers/P3_THE_PAPER/CLAIM_CANDIDATES.md`, the row
  for B1632). Series 3 holds it by name so that it can land, and its note says so (§ 8).
