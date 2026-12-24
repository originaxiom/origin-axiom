# B2052 — On the figure-eight the protected waves have no last level: along the powers of two new ones come at every step, so one knot fixes no finite number of them

**Verdict: PROVED** (a theorem of the builder, read line by line and its finite facts recomputed by main with its own code;
data-free). Main, 2026-12-24. A result on one thread. **0 of 19.**

**The theorem** (`verification/builder_m148/THE_COUNT_GROWS.md`). Let N = 2^k, N >= 8, G the image of the figure-eight's group in
SL(2, Z[w]/N), and 1' the character of 2T with 1'(a) = w. Over the irreducible representations rho of G that the mirror keeps,

  **the sum of S(1' x rho)^2 is exactly 2N,**

S the cusp's sign sum of T-MIRRORS-INDEX. A representation of level N is one of level 2N too, with the same S. So at every N >= 16 at
least one bundle with S not 0 is new, and it holds a zero mode that no small turn of the meridian removes. The number of protected
waves over the tower is infinite.

## Seen first

- B2046 and B2048 counted 6, 24, 48 at levels 4, 8, 16, by solvers and by characters; B2048 let the reading of the waves as the
  particles fall on that growth. That the growth never ends was not proved. The web seat found nothing on the record that selects a
  level (A148, harvest row 2139). Card M148 asked for a proof or a counterexample; the builder's expectations for level 32 were pushed
  first (c3dfbc161).
- **Swept:** `VERDICT topic-sweep /(protected|zero mode|waves?).{0,90}(without (end|bound|limit)|infinite|unbounded|last level)/: 0 of 1792 arcs on main match (none); 2 register rows match (DONE 1, QUEUED 1)` — none of them bounds the number of protected waves, or shows it unbounded.
- **Literature** (two web searches, 2026-12-24; abstracts and extracts read, not the papers): C. Baer, "The Dirac operator on hyperbolic
  manifolds of finite volume" (arXiv:math/0010233): with one cusp the spectrum is discrete for every spin structure, which this work uses
  throughout. Martelli and Reid (arXiv:2212.06811) on spin structures at cusps. Nothing was found that counts zero modes twisted by flat
  bundles along a tower. The proof itself uses only standard character theory.

## The proof, read

| step | what it says | main's reading |
|---|---|---|
| 1 | G holds every matrix that is right modulo 4 | holds: a count at N = 8, then squares push it up, since 2m >= m + 2 for m >= 2 |
| 2 | T^(c+8) l^i is conjugate to T^c l^i for odd c | holds: diag(d, 1/d) with d d = 1 + 8m, corrected by a translation that is a power of l up to sign |
| 3 | the eight elements T^c l^i, c = 1, 3, 5, 7, i = 0, 1, are not conjugate, each with a centraliser of order 8N in G and T | holds; the case c' = 5c, the one the builder says to attack, fails by 4 modulo 8, as it says |
| 4 | off the eighth roots of 1 the lift's eigenvalues on the cusp's -1 space come in pairs t, -t | holds: a geometric sum |
| 5 | S = n0 + n1 + n2 - n3 for turns in (-1/12, 1/6) | holds: the sign of a line is the sign of the imaginary part of its eigenvalue |
| 6 | the sum of S^2 is 4 times N/2 | holds: orthogonality of characters on the coset of T |
| 7 | so something is new at every step | holds; 1' keeps every line off frequency zero, so the index theorem applies |

## Checked

| check | result |
|---|---|
| main's own `verification/count_check.py`, no code of the builder's: the finite facts of steps 1 and 3; steps 2 and 3 over the whole group at N = 8 and at N = 16 (1,310,720 elements, one level above the builder's own check) | all hold; the sum is 16 and 32 |
| the builder's tables at levels 8, 16, 32, rerun by main (`verification/levels_8_16_32_rerun_out.txt`) | the same, line by line, but for the size of rounding errors |
| against the record | the four bundles 1' x 8, 14, 130, 146 of level 8 (B2046), S = +-2 each: 4 times 4 = 16 = 2N |

**At level 32** (computed by the builder, rerun): 96 kept representations, 80 bundles with S = +-2 and six with S = +-4. So the number of
bundles stops doubling there, and the sum of S^2 does not.

## What it means

One knot gives no finite list of protected waves. Nothing in the figure-eight says stop. This closes the question that window 2 and
card W-G5 had left open: a level is not something the knot was hiding.

Only something put in ends the tower. An example, proved in `verification/rank_bound.py`: a representation new at level 2^k has at least
as many dimensions as the least orbit of a certain finite action: 5 modulo 4, 40 modulo 8, and growing without end, since modulo 2^r the
group has 320 times 64^(r-2) elements and a stabiliser at most 4 times 16^r. So in any fixed compact group only finitely many levels fit. That is a price, not a way: the author's direction of the same day is to put in
less (P-893).

## Not claimed

Levels that are not powers of two; how fast the number of bundles grows; that |S| stays bounded; anything about other threads.

## What it leaves

Nothing on this thread. The question moves to what the moves leave standing on every closed run at once (P-893).
