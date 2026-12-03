# Listening 34 — what was heard (main, 2026-12-03)

Outputs: `listen34_run.json` (the run, 711 s), `listen34_summary.json` (`summarize.py`), and `posthoc1_run.json`.
Expectations: `EXPECTATIONS.md` (committed at 7622454d6, before the run) and `POSTHOC.md` (committed at c7c1dd107,
before post hoc 1 ran). The chiral labels in the script were set by H9's convention after the expectations' commit and
before the run; the computation is unchanged.

## Against the expectations

| | expected | outcome |
|---|---|---|
| C1 | c conserved to 1e-9 | held: largest drift 3.5e-14 over the 24000 Haar orbits, 6.6e-14 in C2's rank-1 runs [scoped at Review 97] |
| C2 | rank 1 matches Listening 33's code | held: the same call on 300 of 300 orbits; means within 0.0004 (0.0018 against 0.0022, 0.1801 against 0.1809, 0.6861 against 0.6850) |
| C3 | symmetric under c -> conj(c) | held: 48 mirror cell pairs, median difference 0.0009, largest 0.0105 |
| P1 | order 4 at 0+, eigenvalues 1, 1, -1, -1, i, i, -i, -i | held, at 0+ and at 0- |
| P2 | near the chiral pair every orbit below 0.02 | **failed**: at eps = 0.1 (leaf distance about 0.02), 73 to 80 percent are above it; from eps = 0.2, 98 to 100 percent |
| P3 | near the commuting cusp the mean above 0.8 | held: 0.960 at eps = 0.01 down to 0.923 at 0.2 |
| PH1 | at eps = 0.1, 0.2 the mean at 30000 within 25 percent of 3000 | held: 0.0262 -> 0.0252, 0.0516 -> 0.0509 |
| PH2 | at eps = 0.03 the mean at 30000 in [0.004, 0.012] | held: 0.0081 (every orbit at 0.00358 or above) |
| PH3 | at eps = 0.01 the mean at 30000 in [0.0015, 0.004] | held: 0.0028 |

## What it does here

- **At the chiral pair the linear map has order 4** (P1). The rank-1 achiral point's has order 3.
- **Near the chiral pair the motion is slowly chaotic, not regular** (P2 failed; post hoc 1).
  - The exponent of R o L is about 0.27 eps for a pair a distance eps from 0+-, from eps = 0.8 down to 0.01. Below
    eps = 0.1 that rests on the 30000-iteration runs (post hoc 1); at 3000 iterations the values there sit at the floor. That is
    about the square root of the leaf's distance in c, since the leaf's distance grows as eps^2.
  - Runs ten times longer do not lower it.
  - At rank 1 the same instrument finds regular orbits from kappa = -2 to about -1.2 (Listening 33).
- **Over the leaves, almost every orbit is chaotic.** Of 24000 Haar-random pairs, 99.99 percent are above the
  threshold. The mean exponent rises monotonically from 0.17 (0.875 from the chiral pair) to 0.83 (0.375 from the
  commuting cusp). No cell of the deltoid is regular or mixed, and no band stands out.
- **At the commuting cusp** the exponent tends to the cat map's 2 ln phi = 0.962, as at rank 1's pillowcase.

## Limits

- One map, R o L, one cutoff (3000; 30000 at four points near 0-), one threshold.
- Haar measure on SU(3)^2; the near-cusp points are perturbations of the cusp, not a leaf's own measure.
- The exponent is the top one only.
- The tangent is measured in su(3)^2 without removing the conjugation directions. These grow at most polynomially, so
  the top exponent is the quotient's. C2 checks this at rank 1.

Data-free: nothing is compared with data. 0 of 19.
