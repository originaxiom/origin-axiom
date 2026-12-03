# Listening 35 — what was heard (main, 2026-12-03)

**Files:**
- **Outputs:** `listen35_run.json` (the run, 568 s), `listen35_summary.json` (`summarize.py`), and `posthoc1_run.json`
  (`posthoc1.py`, then `posthoc1b.py`).
- **Expectations:** `EXPECTATIONS.md` (committed at 93c201ba7, before the run) and `POSTHOC.md` (committed at
  f0e715fdf, before post hoc 1 ran).

## Against the expectations

| | expected | outcome |
|---|---|---|
| C1 | c conserved to 1e-9 | held: largest drift 3.5e-14 |
| C2 | n = 3 gives Listening 34's values | held: order 4 at both Heisenberg points; near 0- at eps = 0.2 the mean is 0.0534 against 0.055 |
| C3 | n = 2 gives order 3 | held |
| P1 | the order of [[2,1],[1,1]] mod n at every Heisenberg point: 3 at n = 4, 10 at n = 5; at n = 4 the eigenvalues 1, w, w^2 five times each | held at all nine points (n = 2 to 5, every primitive k; corrected at the sixth wall reading, it said eight), with the multiplicities a pure permutation gives; at n = 5 the angles are 0 and 1/2 four times each and every other tenth twice |
| P2 | near the n = 4 chiral pair, at least half above 0.02 at eps = 0.1 | held: 81 and 76 percent; 100 percent from eps = 0.2 |
| PH1 | c = -4 on the family (q (x) X, j (x) Y) | held, to 1.3e-15 |
| PH2 | M maps the family to itself, by traces | **cannot fail as written**: every trace it compares is 0 (tr q = tr j = tr k = 0). Replaced after the run by PH2b |
| PH2b | the same, as matrices, after conjugating by g (x) I, with a control against a wrong torus map | held: 6.1e-16; the control differs by 0.78 |
| PH3 | the top exponent on the family within 0.02 of 0.962 | held: 0.9617 (0.9599 to 0.9622) |

## What it does here

- **The linear map at a Heisenberg point has the order of the cat map mod n:** 3, 4, 3 and 10 for n = 2 to 5. It acts
  as a permutation of the clock-and-shift labels (Z/n)^2 minus 0. The fifth wall reading derived n = 3 from H10 in two
  lines, independently.
- **Near the chiral pair at n = 4, as at n = 3, the motion is slowly chaotic:** the exponent is about 0.23 eps (0.023,
  0.046 and 0.092 at eps = 0.1, 0.2 and 0.4), against 0.27 eps at n = 3.
- **The -1 leaf at n = 4 is not a quiet point.** Near the doubled quaternion pair the exponent is the cat map's (0.949 at
  eps = 0.03).
  - On the leaf's family (q (x) X, j (x) Y), R o L is exactly the cat map on the commuting factor (X, Y), once the
    quaternion factor is conjugated back. Its exponent is 0.962.
  - So a central commutator that is not a primitive root of unity factors as a Heisenberg pair of smaller rank tensored
    with a commuting pair, and carries the commuting cusp's linear Anosov map.
- **Over Haar-random pairs at n = 4, every one of 12000 is chaotic** (mean exponent 0.51). Haar measure puts c no closer
  than 0.73 to any special value, so the near-point runs carry this listening.

## Limits

- **Fixed choices:** one map, R o L, one cutoff (3000), one threshold.
- **Only n = 4 is sampled.** Near-point runs and Haar sampling were done at n = 4 alone; n = 5 has only its linear maps.
- **c is not the whole invariant at n = 4.** The class of [A, B] has three real parameters there, so the Haar profiles
  by distance in c are coarse.
- **PH2 is not counted.** As written it could not fail; PH2b, run after the results, is the check.

Data-free: nothing is compared with data. 0 of 19.
