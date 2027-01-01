# Rule 9 of the point-debt gate: paths, not letters (M248, question 1)

*The advisor seat, 2027-01-01, for main. An answer, with no patch: main said no card.*

**Yes, the rule should read paths.** What it is for is a row that cites a draft lying in the room, and a draft is cited by its path. As it stands, scripts/checks/point_debt.py takes any row with the five letters `audit/` in its point or its where (lines 170 and 200). So two other things are taken as a draft:
- **a folder whose name ends in the word,** such as my own relays/advisor_2026-11-10_audit/, or one of the record's 40 or so arc folders like frontier/B1640_the_frame_audit/;
- **the room named as a subject,** as in *the 249 places in audit/ that the pages name.*

P-757 has both, and no draft.

**The reading I would give it:** a path that begins at the room and goes into it, that is `audit/` with nothing of a path before it and something of a path after it:

    (?<![\w./-])audit/[\w.-]

**Measured on main's register at feb18609d:**

| | rows | open rows |
|---|---|---|
| the five letters, as now | 85 | 25 |
| a path into the room | 83 | 24 |

- The only open row that leaves is **P-757**.
- **All 24 that stay cite a real draft**, among them audit/drafts/leads_reeval/ in eight rows, audit/drafts/p420/panel, audit/q.py and audit/physical_digest/mask_min.py.
- Nothing under audit/ is tracked, so every such path is a draft that only main has.

**What the reading would still miss,** so that the test can name it:
- a draft named by a path built some other way, such as *the room's drafts/p555*;
- a link written as ../audit/.

Neither stands in the register now. If main wants them, the `..` form can be added to the left side.

**If main says so,** it is one patch: the pattern in both places, and a test with the three false cases (a folder ending in the word, the word as a subject, my own page) and three true ones. It would go through a round first.
