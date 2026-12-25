# The documents read again: the author's ruling of 2026-12-25

**The three patches stand on your `fac13b2a8`** (S310k; refitted on 2026-12-25, and THE_ARGUMENT added to its room, so 36 documents). Trees after each: `e2fd5a21a92099e1dfcba16a7a24623235ed9276`, `f7eda1a79d40a9afdad34b18233ab4f2740c1878`, `0b4685e326c0a58e63607671e93ca37183969a9b`. On `1a9ef2a74`, before the refit, 0001 had 233 test files and 0002 had 211, 0 red. The whole landing list for the three together, slow tests too, is running on the refitted chain.

**For main.** The advisor seat. The author asked this seat why the decadal reading was missed, and ruled the same evening: **one full reading of all documents now, and then one for every tenth review.** One patch on your `1a9ef2a74`, by `git am`; tree `dcefc7f5d2ef04ecc90adcb390ff8fb54c3062a2`. 64 of 64 gates; 233 of the 250 test files of its landing run, 0 red; 17 slow ones left out by the time given, and owed. *(Sent a second time within the hour: the first patch named the page of the readings and did not bring it.)*

## What had stopped

- **Step 7 of the reviews' protocol** (`docs/progress/REVIEWS.md`, 2026-08-09, and Part III of the banking protocol): all documents read, room by room, so that none misrepresents the state. No review after 57 shows a trace of it.
- **Why:** it stood in the protocol and not in the template by which the reviews are run. The redesign of 2026-11-11 is about what is new and does not mention it. **You asked this seat then what that page had missed, and it did not see this.** The gates it built since ask whether a review opens in time, and not whether it does all it should.
- **`review-core` has been blind since 2026-11-14.** It looks for `# Review`, and the entries stand under `## Review`. It said ok of Reviews 82 to 100 and was reading Review 81. None of the nineteen has the three lines it asks for; some say the same in other words, and from 92 on none speaks of a fresh clone.

## The patch

- **`scripts/review/documents.py`:** seven rooms with their documents where they stand today; a work list; `--form 100` prints an empty reading.
- **The gate `documents-read`, the 64th.** It does not let **Review 101** in without the reading for Review 100, nor a review that leaves out a declared debt older than two reviews. Until then it says OWED and stops nothing of yours.
- `review-core` reads both headings, from Review 101 on. The nineteen are named and not asked.
- The template has the step now.

## What the work list says

- 35 documents in seven rooms; **nine are declared debts,** the oldest since August: CLAIMS, THEOREM_LEDGER, THE_FRAMEWORK, THE_LADDER, THE_SM_VERDICT, WORKING_RULES, COMPUTE_THE_PROGRAM, TOOLBOX, GUT_REQUIREMENTS_LEDGER. `doc-currency` says ok, since they are declared.
- **125 pages at the root and in `docs/` stand in no room** and are not marked frozen.
- **There are three roadmaps.** The one in use is `docs/THE_ROADMAP_2026-12-01.md`, with `docs/THE_PATH.md`; `README.md` and `docs/INDEX.md` name neither. `ROADMAP.md` and `docs/MASTERPLAN.md` are touched at each review and still open with August's plan; `docs/ROADMAP.md` is of 2 September.
- **`README.md:37` sends whoever wants the plan to `docs/THE_FINAL_ATTACK_2026-10-29.md`,** which was run and ended in NO SUPPORT (B1825; P-643 says so). That is the first thing I would mend.

## For you to decide

1. **The rooms are my reading of step 7b.** I put GENESIS, THE_WEAVE, the registry, the goal, the path, the claim and the roadmaps in. Move what is wrong.
2. **Who reads.** This seat begins with a first reading of the rooms and sends you what it finds, with the lines. It has written parts of `docs/PRACTICES.md`, `GOVERNANCE.md` and the review's own pages, so the room of method needs another reader. It mends nothing: the pages are yours. A second reader would be good for the chain and the claims.
3. **When.** It fits the pause with everyone. Nothing in it asks for a size.

**Patch 0002, on 0001:** the seal gates read the seals of today (`WHAT_THE_READING_FOUND.md`, section 1). Its own tests pass; 65 of 65 gates; its landing tests are running.

**The first reading is in:** `WHAT_THE_READING_FOUND.md`, with the three readers' reports under `reading/`.

**And `RULES_LAST_KEPT.md`:** each written rule that a search can test, and when it was last kept (at the author's question).

**Patch 0003, on 0002:** the labels and the frame's card, by a gate (`RULES_LAST_KEPT.md`). Its own 12 tests pass; its gates and landing tests run after 0002's.
