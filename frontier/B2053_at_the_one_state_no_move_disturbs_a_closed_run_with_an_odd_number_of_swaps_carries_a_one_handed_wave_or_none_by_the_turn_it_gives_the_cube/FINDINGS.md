# B2053 — At the one state no move disturbs, a closed run of moves with an odd number of swaps carries a one-handed wave or none, by the turn it gives the cube

**Verdict: PROVED** (a theorem about every closed run at once; the index part is the builder's; the rule was found blind by a second
seat; the wave equation is solved directly on the six runs of sizes 1 to 4; data-free). Main, 2026-12-24. A weave result: no thread is chosen. **0 of 19.**

## What is put in

The moves L, R and the swap P on two records, and for each closed run the space it makes. No knot, no level, no group, no extra
dimension, no weight. One phase is free, the turn of the meridian, and the whole circle of it is taken. One thing is assumed, and its
status in GENESIS is OPEN: the premise of the next paragraph. *[2026-12-24, Review 99: the older sentence, "whether the swap is a legal move", stood here beside its correction.]*

**The premise, put right 2026-12-24 (S308a).** No bare swap is used: in every run each swap follows an add, so the runs are words in L and the tick F = L P, add then exchange. That the tick is an act is carried in GENESIS since v1.65 (the author's word of 2026-11-11, P-771), and that an act may be undone is adopted there (GM5b, v1.48); together they give the swap itself, P = L^-1 F. So what is assumed is the tick as an act, which is the principle's own rule a -> ab, b -> a. *[Corrected the same day, agy-002's M117, harvest row 2161: this does not close GM5c. Its status there is OPEN and both branches are carried; this line stands on the branch in which the tick is an act. The seat also shows that every run of the family is, up to exchanging L with R, a positive word in L and F with an odd number of F.]*

**Corrected 2026-12-24 (agy-002's hostile reading, M115, harvest row 2157).** "Hand" is used here for the sign, +1 or -1, of the turn of orientation on the zero modes, and "one-handed" for a wave that has one sign: statements in three
dimensions, and for them nothing more is put in. **To read it as the hand of matter puts in three things more,** which this page did not count: four further dimensions with the product operator, the choice Pin+, and a charge that tells a bundle's two
lifts (E, X) and (E, -X) apart. They are B2051's premises. *[Added the same day, the SM seat's NOTE_3 of 2026-12-23, read by main only now: a fourth.]* **The cusp has to stay open:** on a closed space the index is 0, and whoever closes this one without a boundary gets the other hand back at the far end. *[2026-12-24, B2064: there is one other way. Closed along the turn done twice the space keeps two special points, and the hand; the phase must then be such that n (2 t +- 2 b) = 1/2 for an axis of order n, as at a quarter.]*

## Seen first

- **Swept:** `VERDICT topic-sweep /common point.{0,120}(wave|zero mode|hand|spin|doublet|dirac)|(sum|all).{0,30}(closed runs|hands)|sqrt\(?3\)?/2.{0,60}per move/: 2 of 1793 arcs on main match (PROVED 2); 2 register rows match (DONE 1, QUEUED 1)` — neither asks this.
- **What the record has and this uses:** the common point, the one state all moves fix but the trivial one (B1600, B1983); the moves act on it
  as the cube's 24 rotations, S4 (B1687, B1984); the index theorem T-MIRRORS-INDEX (B2050). The wave of B2045 on the figure-eight, 2 x 0, is
  the first case.
- **Literature** (a web search, 2026-12-24; extracts read): C. Baer, arXiv:math/0010233: with one cusp the Dirac spectrum is discrete for every
  spin structure. Nothing was found that asks which punctured-torus bundles carry such waves. From memory: Culler on lifts and spin structures.
  Atiyah, Patodi and Singer I, Theorem 3.10: checked on the paper by the builder (its note at ff51ecdf5): the inward coordinate and the sign are the ones used,
  and no orientation is asked for.

## The theorem

Let F be the free group on a, b of the shared fibre and l = [a, b]. The common point is the representation a -> i, b -> j in SU(2). A closed run
psi with an odd number of swaps gives a space N that cannot be oriented; its turn of orientation T satisfies T l T^-1 = l^-1 and carries the common
point to itself by an element U of the binary octahedral group and a free phase, X = e(t) U. Write tr U = 2 cos 2 pi b.

**For every such run of a hyperbolic class, the net hand of the square-integrable Dirac zero modes on N's oriented double cover, in the
common point's bundle, is -S/2 with S(t) = sgn sin 2 pi (t + b) + sgn sin 2 pi (t - b).** So a net one-handed wave stands on a share of the circle of t that
depends only on the rotation of the cube the run induces:

| the run turns the cube by | \|tr U\| | share of the circle | among the 24 |
|---|---|---|---|
| nothing | 2 | **1** | 1 |
| a quarter turn | sqrt2 | **1/2** | 6 |
| a third of a turn | 1 | **1/3** | 8 |
| a half turn | 0 | **0** | 9 |

**By size** (the number n of the L's, R = PLP): runs of odd size give only the first, third and fourth, runs of even size only the second and
fourth. In the limit of large size a wave stands on 3/4 of the odd runs and on 1/2 of the even ones, and the mean share is 11/36 and 1/4.

## Proof

1. **The index theorem holds for every closed run** (`verification/builder_m150/THE_INDEX_FOR_EVERY_CLOSED_RUN.md`): of B2050's seven steps two used the
   figure-eight. The first, a spin lift that T keeps, always exists: the lift whose traces are positive on Teichmueller space is carried to itself by
   every mapping class, and T T has trace +2. The second was the meridian's length. The rest holds word for word.
2. **The cusp.** At the common point l = [i, j] = -1, so the whole doublet lies where S is read. X has the eigenvalues e(t + b), e(t - b), and the
   sign of a line is the sign of the imaginary part (T-MIRRORS-INDEX). That is S(t). With b' the distance of b to the nearest of 0
   and 1/2, both sines are positive on one interval of length 1/2 - 2b' and both negative on another; elsewhere they cancel. So S is not 0 on a share 1 - 4b'.
3. **U.** The moves lift to elements of SU(2) that normalise the quaternion group: L to a quarter turn about one axis, P to a half turn about an edge.
   They generate the binary octahedral group, and the lift of a run is the product of the lifts of its moves, up to sign.
4. **By size.** A quarter turn and an edge half turn are both odd in S4. A run of size n with k swaps, k odd, has the sign (-1)^(n+k). The words of size n are
   walks of n steps, L or LP, on S4 x Z/2; the walk alternates between two halves and spreads evenly over each. QED

## The wave equation, solved

`verification/solve_run.py` is a solver of main's own, with no code of the record's: in upper half-space a zero mode in this bundle is a plain sum of
exponentials at the cusp, matched under the group at points carried upward. On every closed run of sizes 1 to 4, at 16 turns round half the circle each (S changes sign with t + 1/2, so the other half is the same):

| run | size | the rule's share | turns alike | least angle where the rule asks for a wave | where it asks for none | the next angle |
|---|---|---|---|---|---|---|
| L P | 1 | 1/3 | 16 of 16 | 7e-6 or less | 0.72 or more | 0.77 or more |
| L L P | 2 | 1/2 | 16 of 16 | 4e-6 or less | 0.67 or more | 0.77 or more |
| L P L P L P | 3 | 1 | 16 of 16 | 1e-5 or less | asked nowhere | 0.79 or more |
| L L L P | 3 | 1/3 | 16 of 16 | 5e-6 or less | 0.63 or more | 0.70 or more |
| L P L P L L P | 4 | 1/2 | 16 of 16 | 6e-6 or less | 0.59 or more | 0.66 or more |
| L L L L P | 4 | 0 | 16 of 16 | asked nowhere | 0.61 or more | 0.64 or more |

"Least angle" is 0 for a true solution. So the rule and the equation agree at every turn tried, and where the rule asks for at least one wave
there is exactly one. Sizes 5 and 6 were started and stopped for want of memory; nothing from them is used.

**The geometry each step needs** (`verification/members.py`): of the 42 closed runs up to size 8 the lift that T keeps, with T T of trace +2, is found on 40, to
1e-13 or better; on two the search found no geometric solution. The builder's own check of fifteen runs, run again here, calls one of them, L P L L P L P,
failed: two of its four lifts are kept, the script tests the first it lands on, and the other is the one with positive traces (the test says so; sent
back to the builder, who has since mended it). *[2026-12-24, Review 99: main's run is kept now, `verification/builder_check_run_again_by_main.txt`; on the builder's machine all fifteen pass.]*

## Blind

Main's answer was written first and sealed (SHA-256 ea45a92547ab0536cde554fa2db94f525698b8de26a07d73620972a6d78bfa17, named in S307x). agy-exp was asked without it
(M90; expectations at bb5ef2f96, before any code). Its answer (harvest row 2149) is the same: the four shares, the parity rule, both limits, and the counts at every
size up to 14, where main stopped. The sealed file is `verification/sealed/COMMON_POINT_ANSWER.md`, byte for byte.

**A third route, blind: agy's own solver** (M54, AGY-L6; its plan at 8821ab5f9, committed alone before any code and with this page unread; its answer at 78aa42d25, harvest row 2172). On the two-sided covers of the runs L P, L L P, L L L P and L P L P L P, at 72 angles round the circle and close to each wall, a zero-energy wave stands on 1/3, 1/2, 1/3 and all of the circle, exactly one,
between exactly the walls of the rule, with a gap of 0.67 or more to the next, and there is no accidental wave anywhere. A second program of its own, sharing nothing with the first, gives the same at 19 of 19 points.

**Found by the SM seat as well:** half of the index theorem, with a proof of its own, and that one tick gives each protected wave one hand (NOTE_3, 2026-12-23, 19:04 UTC; harvest row 2177). The builder had both a few hours before (its pages of 16:14 and 16:19). Neither main nor the builder had read the note.

## What it means

The hand does not belong to one knot. It comes with the swap, and it is read off a finite group of 24 rotations. The figure-eight's protected wave is the
first of them. B2014 ended on "an orientation is the ingredient the whole does not supply"; a run with an odd number of swaps does supply one, for itself.

## The hostile reading (agy-002, M115)

The theorem stands: with its own code the seat finds that one spin structure of the punctured torus, the odd one, is kept by L, R and the swap, and only that one; and the four shares. Its one objection is the word "hand", corrected above. A precision it asks for: the traces that
are positive are those of a hyperbolic metric on the fibre; on the run's own space they are complex, and the lift is the one that restricts to it.

## Not claimed

- That the swap is a legal move, or that spinors on such spaces are matter. No particle is named, no number compared.
- Which hand: S changes sign with the lift, one bit (B2054 compares runs with one another).
- Runs with an even number of swaps, and runs of trace 0, whose spaces are not hyperbolic (the builder's note, last section).
- The number of zero modes in general. The theorem gives a net hand; "exactly one" is what the solver found where it was run.

## What it leaves

A second solver on the next runs, blind (agy, M54); all runs at once (B2054); the trace formula (the web seat, M140).
