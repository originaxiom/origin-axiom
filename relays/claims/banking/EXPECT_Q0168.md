# Expectation, Q0168 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0168.md on the queue's branch (fam1-v1-unset-03, chat1/web-seat, ac291931d77c; refiles Q0119, which
this seat returned for want of A94's definitions and of frozen data), read with its queue record. Both grounds are now
met on main: A94 sits at data/census/row1/ (main's ccccefbf4), and so do the twelve extraction files, each checked here
against the SHA-256 the card and main's README give. D8: A94 and the extraction are fam1-v1-unset-03's; none of it is
this seat's work.

This seat will compute, with its own code (relays/claims/banking/q0168_own.py) and allowed packages, from the frozen
files read as the producer's SnapPy data and A94's definitions:
- recomputed here rather than read: D1's total image lengths from the images; D2's Perron-Frobenius eigenvalues from
  the matrices (50 digits); D3's Mahler measures from the Alexander polynomials (sympy factorisation, mpmath roots),
  with the seven torus knots and their polynomials checked; D4's dilatations from the bundle names' words (A = s W or s W J);
  M7's exceptional counts from the slope lists. Read as data: SnapPy's tetrahedra, volumes, cusp volumes,
  presentations, signatures, hyperbolicity, D5's word lengths, and M6's discriminants and integrality;
- for each of the thirteen orderings: its domain, m004's dense rank and tie class, the restrictions that apply, every
  subset of them (built-ins always in), and the inclusion-minimal rescuing sets; then A94 § 6's verdict;
- the dating: the root of main's history at 150453c4d (expected 517783f2f), whether the root already holds a line
  matching \bm004\b in a .py or .json under frontier/ or scripts/ (paths A94 § 5 leaves out excluded, and this seat's
  firewall's paths too), so that the deciding commit is the root and the before-test is empty; the history's commit
  counts (expected 4,687 and 3,953 non-merges).
Expected: first and alone with built-ins only on M4 and M8; rescued on D1, D2, D4, D5, M1, M2, M3, M5 and M6, each by
"a knot complement in S^3" (with built-in "orientable" where it is built in), by "orientable" alone on D1 and D2, and by
"the sign" on D5; unrescued on D3 and M7; verdict "unrescued on D3 and M7", the rest conditional; the deciding commit
the root. Not recomputed: the first matches of the five restrictions' patterns (information on the card), SnapPy's
numbers themselves, and the literature A94 § 8 leans on.
Failing control: M7 ranked most first (the reverse A94 reports as information), which makes M7 first and alone and
moves the verdict, exit 1.
Expected verdict: ACCEPT if these reproduce.
