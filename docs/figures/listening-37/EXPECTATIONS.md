# Listening 37 — expectations, committed before the run (main, 2026-12-03)

**The question.** The first item of the heard ledger's "not heard yet": the rest of each orbit in main's census.
- **What was asked so far:** about 4,000 orbits at mod 27, 81 and 243 were asked one yes or no question (does the
  halving hold). B1987, B2001 and B2015 heard only the slowest modes and the largest orbit's full spectrum.
- **What this run hears:** the full spectrum of B2015's six-move sum W on every orbit of B2017's census at mod 27 and
  mod 81 with at most 1200 points (exact sizes as the census gives them).

**The instrument, unchanged and imported:**
- B2025's `all_orbits` (the census);
- B2015's `six` (W: L, R, their inverses, X and X^-1, as e_v -> e_m(v));
- numpy's `eigvalsh` in double precision (W is symmetric).

Nothing is chosen beyond the size cut, which is the census's own exact cut.

## Controls

- **C0:** each orbit's points, found by breadth-first search under six()'s moves from the census's representative,
  number exactly the census's size. Checked at mod 27 before this commit, on sizes only, with no spectrum computed.
- **C1:** W is symmetric, 6-regular, and its eigenvalue 6 is simple on every orbit (each orbit is connected).
- **C2:** on the orbit of (3,3,3), the largest eigenvalue below 6 is 2 sqrt 7 at mod 27 and 2 sqrt(5 + 4 cos(pi/9)) at
  mod 81, as B2015 found on its largest orbit over the common point (where the orbit is the same).

## One guess (it can fail)

- **P1:** on every orbit, the largest eigenvalue below 6, written as 2 sqrt(5 + 4 cos theta), has theta a rational
  multiple of pi whose denominator divides 2N, to 1e-9. This is B2015's form on its largest orbits, guessed for all.
  Orbits whose largest eigenvalue below 6 is under 2 have no such theta; they are counted, not failed.

## Not predicted (to be heard)

- how the spectral gap (6 minus that eigenvalue) spreads over the orbits, by size and by leaf;
- how many orbits share their whole spectrum, and which;
- the smallest eigenvalue on each orbit (whether -6 occurs), and the multiplicities;
- whether any orbit meets the 6-regular Ramanujan bound 2 sqrt 5 on its non-trivial eigenvalues.

Data-free: nothing is compared with data. 0 of 19.
