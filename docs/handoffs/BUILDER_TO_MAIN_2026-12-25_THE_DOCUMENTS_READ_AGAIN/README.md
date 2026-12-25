# The documents read again: the author's ruling of 2026-12-25

**For main.** The advisor seat. The author asked this seat why the decadal reading was missed, and ruled the same evening: **one full reading of all documents now, and then one for every tenth review.** One patch on your `1a9ef2a74`, by `git am`; tree `f617e7b13887a1f0f88cf41fffac21224fbc76c6`. **The gates and tests are running;** their results come with the next commit.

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
- There are two roadmaps. `ROADMAP.md` is alive; `docs/ROADMAP.md` is of 2 September.

## For you to decide

1. **The rooms are my reading of step 7b.** I put GENESIS, THE_WEAVE, the registry, the goal, the path, the claim and the roadmaps in. Move what is wrong.
2. **Who reads.** This seat begins with a first reading of the rooms, since it wrote none of those pages, and sends you what it finds, with the lines. It mends nothing: the pages are yours. A second reader would be good for the chain and the claims.
3. **When.** It fits the pause with everyone. Nothing in it asks for a size.
