# Listening 36 — what was heard (main, 2026-12-03)

**Files:**
- **Outputs:** `listen36_run.json` (126 s) and `listen36_summary.json` (`summarize.py`, which also reads Listening 34's
  and 35's runs).
- **Expectations:** `EXPECTATIONS.md`, committed at 1326e60d1, before the run.

## Against the expectations

| | expected | outcome |
|---|---|---|
| C1 | c conserved to 1e-9 | held |
| C2 | n = 4: order 3; near the -1 leaf at eps = 0.03 within 0.02 of 0.949 | held: order 3 at both points; 0.9489 |
| P1 | order 12 at n = 6, 8 at n = 7, 6 at n = 8 | held at all 12 points (with n = 4's two, 14), every eigenvalue on the unit circle to 5e-15 |
| P2 | SU(6) chiral pair: at least half above 0.02 at eps = 0.2; mean at 0.4 within 1.7 to 2.3 times that at 0.2 | held: 100 percent; ratios 2.17 and 2.23 |
| P3 | z^2, z^4, z^3 leaves: mean above 0.9 at eps = 0.03 | held: 0.9465, 0.9470, 0.9533 |
| P4 | on the tensor families, the cat map on the commuting factor as matrices to 1e-12, a wrong-map control failing, exponent within 0.02 of 0.962 | held: 1.2e-15 and 6.2e-16; the controls differ by 2.0; 0.9615 and 0.9617 |

## What it does here

- **The order law holds through n = 8.** At all 21 Heisenberg points read from n = 2 to 8, R o L's linear map has the
  order of [[2, 1], [1, 1]] mod n: 3, 4, 3, 10, 12, 8, 6.
- **At SU(6), where every kind of central commutator meets, each does what Listening 35's reading says:**
  - the primitive values (the chiral pair) are elliptic points with slow chaos around them;
  - the values of order 3 and 2 are leaves made of a smaller Heisenberg pair tensored with a commuting pair. Each
    carries the commuting cusp's cat map exactly on the commuting factor, with exponent 0.962.
- **The slow-chaos coefficient falls with the rank:** the mean exponent over eps is 0.27 at n = 3, 0.23 at n = 4 and
  0.17 to 0.19 at n = 6, roughly as 1/sqrt(n).
  - eps is measured with a unit Frobenius norm in su(n), and the coefficient depends on that metric (the fifth wall
    reading's note).
  - So the fall may be the normalization, not a property of the object. It is not read as one.

## Limits

- One map, R o L; one cutoff (3000); 100 pairs per point; the chiral pair's law tested only at eps = 0.2 and 0.4.
- Only the linear maps are read at n = 7 and 8.

Data-free: nothing is compared with data. 0 of 19.
