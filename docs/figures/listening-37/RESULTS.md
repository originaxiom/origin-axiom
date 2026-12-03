# Listening 37 — what was heard (main, 2026-12-03)

**Files:**
- **Outputs:** `listen37_run.json` (9 s), `p1_value_space.json` (`p1_value_space.py`, run after the run; see P1), and
  `listen37_summary.json` (`summarize.py`, where every count below is computed).
- **Expectations:** `EXPECTATIONS.md`, committed at e60a5f89e before the run.

## Against the expectations

| | expected | outcome |
|---|---|---|
| C0 | each orbit's search finds exactly the census's size | held: 112 orbits at mod 27, 420 at mod 81 |
| C1 | W symmetric, 6-regular, 6 simple on every orbit | held |
| C2 | the (3,3,3) orbit: 2 sqrt 7 at mod 27, 2 sqrt(5 + 4 cos(pi/9)) at mod 81 | held, to 9e-16 and 4e-15 |
| P1 | on every orbit, the largest eigenvalue below 6 is 2 sqrt(5 + 4 cos theta), theta a rational multiple of pi with denominator dividing 2N | **failed**, see below |

**P1, as tested, then retested.** As written it was tested on theta recovered by arccos. That is ill-conditioned at
theta near pi, where lambda2 = 2: an error of 1e-10 in lambda2 becomes about 1e-5 in theta, so it "failed" orbits whose
lambda2 is exactly 2. After the run, `p1_value_space.py` tested the same guess in value space, against
2 sqrt(5 + 4 cos(pi a / b)) with b dividing 2N.
- It still fails: 34 of 94 orbits fit at mod 27, and 180 of 402 at mod 81.
- The orbits that fit have theta = pi, pi/3 or pi/9.
- Fifteen orbits at each level have lambda2 = 4 exactly, which would need cos theta = -1/4, not the cosine of a rational
  angle (Niven).
- **So B2015's rate form belongs to particular orbits, not to every orbit.**

## What it does here

- **The spectra are shared widely, across leaves.**
  - At mod 27, 112 orbits have 38 distinct spectra (21 shared, the largest by 13 orbits); 7 classes cross leaves.
  - At mod 81, 420 orbits have 64 distinct spectra (52 shared, the largest by 44); 21 classes cross leaves.
- **Every 48-point orbit has the same spectrum,** with lambda2 = 1 + sqrt 17 (to 8e-15): 9 orbits on 9 leaves at mod 27,
  and 27 on 27 leaves at mod 81 (all leaves k = 1 mod 3).
- **Up the tower, the small orbits recur unchanged:** 15 orbits with lambda2 = 4 and 16 with lambda2 below 2 at both
  levels.
- **The eigenvalue -6** (a bipartite orbit) occurs only on leaves k = 0 mod 3: 13 orbits at mod 27 and 102 at mod 81,
  and none elsewhere. The converse does not hold: 9 and 27 orbits on those leaves lack it.
- **The spectrum is not fixed by size and leaf mod 9 in general** (7 of 29 such groups at mod 27 hold more than one).
  The 432-point orbits at mod 27 do share spectra exactly by leaf mod 9.
- **Ramanujan bound:** 45 of 110 orbits at mod 27, and 75 of 418 at mod 81, have every non-trivial |eigenvalue| within
  the 6-regular bound 2 sqrt 5. The two one-point orbits at each level have no non-trivial eigenvalue and are not
  counted [said at Review 97].

## Limits

- Double precision. Orbits above 1200 points are left out: 6 at mod 27 and 69 at mod 81, among them the largest.
- The isospectral classes are by a hash of the spectrum rounded to 1e-8, not by graph isomorphism.

Data-free: nothing is compared with data. 0 of 19.

## Post hoc 1: the shared spectra are the same action (2026-12-03)

**Files:**
- **Expectations:** `POSTHOC.md`, committed at 3aa26da84 before it ran. The method was amended at 5d3fd682d before any
  output: the first version's unlabelled VF2 ran 30 minutes on large regular graphs without a line.
- **Output:** `posthoc1_run.json` (`posthoc1.py`).

**What it found:**
- **PH1 held:** every class that crosses leaves (7 at mod 27, 21 at mod 81) consists of isomorphic graphs.
- **PH2 held in the strong sense,** which was not predicted: every orbit in each such class is isomorphic to the class's
  first with each of the six moves carried to itself. So the leaves of a class carry one and the same permutation action
  of the moves, and a map between those leaves commutes with every move.
- **Some classes' leaves are congruent, not all** [corrected at Review 97: it said all were, mod 27, 9 or 3]. Those that are:
  - the 48-point class, every leaf 1 mod 3;
  - the 432-point classes, one residue mod 9 each;
  - several classes at mod 81 within one residue mod 27 (4, 31 and 58, for example).

  The 6-point and one-point classes span leaves of every residue.

**A reading of one case, not a finding.** The forced bijection between the 48-point orbits on leaves 1 and 4 at mod 27
fixes the coordinates divisible by 3 and multiplies the unit coordinates by 25 = -2. What the map is in general is not
computed.
