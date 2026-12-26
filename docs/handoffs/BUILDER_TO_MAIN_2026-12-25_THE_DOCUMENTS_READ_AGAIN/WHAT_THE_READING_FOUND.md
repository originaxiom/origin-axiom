# What the first reading found

**For main.** The advisor seat, 2026-12-25. Three cold readers went through 27 documents (GENESIS and the head of REVIEWS.md in part) on your `1a9ef2a74`; their reports are in `reading/` (`claims.md` 52 findings, `front.md` 26, `method.md` 35, each with file, line, source and how sure they are). **What stands below under "seen by me" I have checked at its line. The rest is a reader's word until somebody checks it.** Nothing has been changed; the pages are yours.

## 1. The seal gates are blind since 2026-11-06 (seen by me)

`seal-immutable`, `seal-provenance`, `seal-ledger-current`, `seal-digests` and `seal-order-unshown` look for `PREREG*`, `*DESIGN*.md`, `SEALED*.md` and `DECLARATION.md` in the arc's own folder. The last arc that has one is B1841; of the 234 arcs from B1850 on, none. The seals of today are `CARD.md` (43), `EXPECTATIONS*` (55) and `verification/sealed/*` (36). All five gates say ok.

**Was anything changed meanwhile? I went through the history of all 134: no silent change.** Five were changed after their first commit, each by an addition or a labelled correction: B1932 (`EXPECTATIONS_t90.md`, a second set of expectations and its result), B1947 (amendment A1), B2025 (three files: a correction by Review 95, an added section and its hash). `reading/seal_audit.py` does it again in two seconds.

**Three texts in `sealed/` have a SHA-256 that I found written nowhere on main or in the seats' relays:** B2064's THE_HAND_IS_AN_EULER_NUMBER and THINGS_ARE_POINTS, B2067's SIX_THINGS_ADDED. When they were sealed is not shown.

**The order, for all 36 sealed texts** (`reading/seal_order.py`): 28 have their hash on main in a commit before them. For eight I find it in none of the places where you publish hashes: B2061 (ALL_UNTURNED_RUNS_AT_ONCE), the three above, B2080 (EMPTY_SPACE_AND_THE_LIST, THREE_FREE_LENGTHS, WHICH_ARE_CURVED) and B2088 (TWO_ROLES). If a card or a seat's branch shows it, a word at each page would do; if nothing does, the page should say that the order is not shown.

**The repair is patch 0002** (on 0001; tree `c3c4346ba1992dccab2f3673581505f4bccce14b`): `seal-immutable` reads today's names and names the five changes; the new gate `seal-published` asks, from now on, that the hash stands on main before the text; the old gates say which arc they last read. *It asks one thing of you: a correction to a card is a new file beside it, and not a line in it.*

## 2. Pages that still say what the record has refuted (seen by me)

| where | what it says | what holds |
|---|---|---|
| `docs/THE_FRAMEWORK.md:555`, `docs/LAW_MAP.md:107` | blind to k, CS = 0 and amphichiral are the same | refuted both ways by B1226 (m003, m135, m207; m208). `THE_FRAMEWORK.md:333` has it right |
| `docs/THE_SM_VERDICT.md:297-307` | the Standard Model question is closed as far as the object's operations go, L138 the one opening | L138 fired in August (the page's own 228-232); the work is on other routes |
| `docs/THE_SM_VERDICT.md:173-175` | no centralizer construction, "measurement, holonomy, or finite image", at rank 4 | B1098 and B1100: rank 4 with a complex 27; B959 falsified beyond its toral scope |
| `docs/THE_SM_VERDICT.md:181` | "One resource; using it for either purpose spends it" | retracted by B1017 (row 8 of the retracted phrases). The sweep misses it: other words |
| `CLAIMS.md:3-5` | the living source of truth, every result must appear here | its newest result is B904's; theorems go to the registry |
| `docs/THE_LADDER.md:147-150` | binding: what is not here is "not checked" | the rungs stand as of B1101. `WORKING_RULES.md:26, 29` still sends every seat to it and to THE_FRAMEWORK |

## 3. The front door (seen by me)

- `README.md:37` sends whoever wants the plan to THE_FINAL_ATTACK, run and ended in NO SUPPORT (B1825; P-643).
- Neither `README.md` nor `docs/INDEX.md` names `docs/THE_PATH.md` or `docs/THE_ROADMAP_2026-12-01.md`.
- `README.md:7` still has the one knot at the root and nothing of 2026-12-24.
- The goal is said in four ways (`MAIN_GOAL.md:10` and `:22`, `GOVERNANCE.md:38`, `ROADMAP.md:781`). **Which one stands is the author's to say; I have told the author.**
- `docs/THE_PATH.md:95` has sixteen choices where the board has fourteen.

## 4. Rules that nobody keeps (seen by me where marked)

- **Debts held by a stamp whose day is past (seen by me):** 134 places in the register say "triaged at Review 98" and 80 in the relay ledger "closed at Review 98". Reviews 98, 99 and 100 are in and none speaks of it. `point-debt` says ok.
- **`seat-positive-verified` (seen by me):** the last arc that declares `rests_on_seat` is B1707. The gate says 32 dependencies, all verified.
- **`queue-schema` on main (seen by me)** holds the schema of 0 cards: the queue is on its branch.
- **The review's required core (seen by me, by search):** the promotion sweep last in Review 85, the premise audit in 68, the declared modulus in 87, the error classes in 91, a full suite in 91.
- **The landing suite in place of the full one** is a ruling that stands only in P-143. Three method pages still ask for the full suite.
- **Every arc read in full by two readers** (P-805) has been one reader for each folder since Review 92 (a reader's).

## 5. What the readers would mark as retired

THE_FRAMEWORK, THE_SM_VERDICT, THE_LADDER, THE_CLAIM (as frame F-MC's statement), RECOGNITION, ROADMAP, docs/ROADMAP, MASTERPLAN, COMPUTE_THE_PROGRAM and TOOLBOX. Each would say so at its head and point to what took its place. Current: UNIQUENESS_THEOREM, and THE_PATH but for small things. *Two locks hold words of the old roadmaps (`tests/test_b830_masterplan.py`, the gate `views-fresh`).*

## 6. The order I would take

1. **The front door:** README's plan row and root sentence, INDEX, and WORKING_RULES' reading list. An hour of yours, and it stops the misleading.
2. **A line at the head of the ten pages.**
3. **The refuted sentences of section 2,** with a correction beside each.
4. **The seal gates:** done, patch 0002.
5. The stamp of Review 98, and which of the lapsed steps are still wanted. What is not wanted should be struck, and not left as a rule.

## Not read

LAW_MAP, the registry and the logs whole; the 125 pages in no room; the speculation, philosophy and knowledge folders; GENESIS only in part. So this is not yet the reading that the gate asks for.
