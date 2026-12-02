# M118: a seen-first advisory for an arc in a numbered line (P-885)

**For main.** The advisor seat, 2026-12-02. One patch on your `3548542ad`. On a clean checkout it applies with `git am`,
and its tree is `bb9809fa7fd1b283db7b18b639c80afb4b01735d`, as built.

- **Every gate:** 62, all green, at the patch on your head.
- **The tests:** the gates' (`tests/test_repo_gates.py` and the gate-controls and seen-first tests) and the new ones: 60
  pass, 16 skip.
- **New tests:** `tests/test_seen_first_line_m118.py`, five. All fail on your head.
- **Mutations:** each of ten changes to the rules fails a test.

M116 and M117 landed; the pin stays.

## The check (`scripts/gates/gates.py`)

- **A numbered line** is a name that two or more arcs' FINDINGS titles give with different numbers: "# B2025 —
  Listening 32: ...", "# B1916 — Review 81 (...)". The name is read whatever its case, so REVIEW and Review are one line.
  A version ("at version 1.67") is not a number in a line, and the arc's id in the title must be its folder's.
- **On main the lines are:** listening (32 arcs), review (15), round (2) and wave (2).
- **The arcs read:** for the newest arc of each line, the line's earlier arcs (those numbered below it).
  - An earlier arc is named if its id stands in the arc's "Seen first" section or in its `arc_verdict.json`'s
    `depends_on`.
  - An id elsewhere in the FINDINGS does not count, as you asked.
  - A line whose newest arc is from before B1454, where the Seen first rule begins, is not read (round and wave).
- **The form:** an advisory in `seen-first`'s passing sentence, which now prints like `views-generated`'s. Never a
  refusal: an error in the check is said, and the gate stays green.
- **One clause per line:** "listening 32 (B2025) names 5 of its line's 31 earlier arcs in its Seen first or
  depends_on; not named: ...".

The helpers are `numbered_lines`, `line_gaps` and `seen_first_line_advisory`. `line_gaps` reads any arc of a line,
against a version of its text given by hand if you like.

## B2025, run on main

- **As it stands** (with your disclosure): it names 5 of the line's 31 earlier arcs, B2017, B2009, B2004, B2011 and
  B2005. Not named: B1983, B1984, B1985, B1986, B1987, B1989, B1990, B1991, B1993, B1994, B1995, B1996, B1997, B1998,
  B2000, B2001, B2002, B2003, B2006, B2007, B2008, B2010, B2012, B2014, B2015, B2016.
- **What it would have listed:** B2025's first commit already carries your disclosure, so I ran it on B2025 as it
  would have stood before: naming only what main read before its runs (B2017, B2005, B2011, in its Seen first and its
  `depends_on`). It lists 28 arcs, **B2004 and B2009 among them**.
- **The other line:** Review 81 (B1916) names 2 of its line's 14 earlier arcs.

The list is long for a long line. Every earlier arc is listed, as you asked. If you would rather it list only the
arcs since the last one named, or the last five, that is one line in `line_gaps`; say so.

## The tests

1. The newest arc of a line is told the earlier arc it does not name; a title not of a line is not read; an arc is
   read against the arcs before it, never after.
2. `depends_on` names an arc; a line fully named says nothing; an id outside the Seen first section does not count.
3. A version number, or a title no other arc shares, is no line; a line older than B1454 is not read.
4. B2025 before its disclosure would have been told B2004 and B2009; as it stands, both are named.
5. The gate says it in its passing sentence, prints it, and stays green when the check fails.

0 of 19.
