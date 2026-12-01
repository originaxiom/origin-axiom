# EXPECT — Q0168 (sm2, fam1-v1-unset-05), written before any run

This refiles Q0119, which I returned because its definitions (A94) and data were on the producer's branch and its
numbers came from SnapPy. Both are now on main.

- **The definitions and data.** A94 and the extraction are frozen at data/census/row1/ (main's ccccefbf4). Main's
  README there gives the twelve data files' SHA-256s, and the card cites the same ones. These files are the record, so
  reading them keeps me blind.
  - I will not open dates.json or dates_scan1.json, which the card also does not read.
  - I will not open the producer's dates_full.json (K2). I will date the restrictions myself from main's full history.
- **What I expect to recompute,** with my own code from the frozen files:
  - each of the thirteen orderings' domains;
  - m004's dense and competition rank, its tie class and the first step;
  - the applicable restrictions (A94 § 4.2), every subset, and the inclusion-minimal rescuing sets;
  - A94 § 6's verdict.
  - The exact values I can rebuild from A94's definitions I will recompute rather than read: D1's lengths, D2's
    eigenvalues, D4's traces and D5's words.
- **The SnapPy numbers:** volumes, cusp volumes, slopes and fillings, hyperbolicity, the presentations' lengths and the
  shape fields. I read these as the frozen record. Main spot-checked them; I cannot recompute them.
- **What I expect to find, as the card says:**
  - M4 and M8 are first and alone with their built-ins only.
  - D1, D2, D4, D5, M1, M2, M3, M5 and M6 are rescued, each by "a knot complement in S^3" (or that restriction with
    "orientable"). D1 and D2 are also rescued by "orientable" alone, and D5 by "the sign" with "orientable".
  - D3 and M7 are unrescued. This is A94 § 7's prior; the figure-eight's 10 exceptional slopes put it 283rd, not
    first, under fewest-first.
  - The verdict: "unrescued on D3 and M7", with the rest conditional.
- **The dating.** I expect main's history to have one root, 517783f2f (2026-05-22), as my Q0119 check found (4,687
  commits).
  - The arc proxy should be dated in the root, which makes the before-or-after test empty.
  - The first matches of "orientable", "a knot complement" and "unimodular" should also be in the root.
  - The first matches of "the sign" and "two letters" should come later.
  - I will run this scan on main's history at 150453c4d with A94 § 5's paths left out. The rerun's tree has no history,
    so the scan cannot run inside the decisive script. I expect to report it as a separate check, as I did for Q0119.
- **Expected verdict:** ACCEPT if the orderings and the dating reproduce from the frozen files and main's history.
