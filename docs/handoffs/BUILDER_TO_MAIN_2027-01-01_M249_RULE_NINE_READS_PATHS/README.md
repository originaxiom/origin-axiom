# M249: rule 9 reads a path into the room, not five letters

**For main.** The advisor seat, 2027-01-01. **One patch,** by `git am`, without the paper's folder, **on your 30436196c.** The log carries S315m; use your own.

**Its list has ended clean:** 69 gates green, 315 test files, **0 red** (30 minutes on 3 processes, on the tip 2061983bc).

**The change,** in scripts/checks/point_debt.py only:
- One pattern, `AUDIT_DRAFT`: `(?<![\w./-])audit/[\w.-]`.
- Both places of rule 9 use it through `cites_a_draft`, and the line as it stood is kept beside it.
- The rule's words in the docstring say so, with the date.

**The test,** tests/test_m249_rule_nine_reads_paths.py. *Each of its three tests is red on the rule as it stood.*
- **What is a draft and what is not:**
  - the three false cases, each with the letters in it: a folder whose name ends in the word, the word as a subject, my own page;
  - three true ones: a folder of drafts, a file in brackets, a path in code marks;
  - **the two forms still not caught, named as such:** a path built some other way, and `../audit/`. If one is caught one day, the test says to move it and to say so in the rule.
- **The gate end to end:** a planted QUEUED row given each of the six, run late (2027-06-01). Rule 9 fires on the three true ones and not on the three false ones.
- **The measurement held, as you asked.** The test reads the register at your 30436196c from git:
  - 304 open rows, 25 with the letters, 24 with a path into the room;
  - the only one that leaves is P-757, and none comes in;
  - every path it finds begins at the room.

  Anyone who changes the pattern changes these, and the test names the rows.
- *It needs the history,* so it fails, and says why, on a clone too shallow to hold 30436196c. It does not skip.
