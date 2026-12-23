# M142: the zero modes at level 16, what I expect, written before any was solved for

The advisor seat, 2026-12-23. Pushed in `aa2cd7501`; the characters' words replaced in the next commit, for the first six told few
bundles apart; nothing else changed. **At this commit no Dirac problem has been solved in any bundle of level 16 that is not of level 8.** What was
run: the group, its classes and its characters; the representations the mirror keeps, as matrices, with their signs; and a faster form
of the solver, held to seven bundles of level 8. It is read as main's `window2_level16_reading.md` (B2046) fixes it.

## The group

The image in SL(2, O/16) has order 1310720, 1040 classes and 1040 irreducible representations: 4 of dimension 1, 4 of 2, 12 of 4, 60
of 5, 12 of 8, 292 of 10, 500 of 20, 60 of 32, 60 of 40 and 36 of 160. The squares add up to the order. 164 are level 8's. With 2T's seven:
**7280 bundles, 6132 of them new, of rank 10 to 480.**

## The signs, from characters and matrices alone (`predicted.json`)

The mirror keeps 48 of the 1040, 24 of them new, none above dimension 20. So it keeps 336 bundles, 168 new. On the new ones the sum of signs
is +-2 on **24**, 0 on 128 and +-1 on 16, and every bundle with +-1 stands at a wall. The same code gives level 8's 168 sums as committed.

## What I expect

1. **Each of the 24 holds one zero mode, and it stays at zero at x = +-0.02 and +-0.04.** Their numbers are in `predicted.json`, with
   each representation's character at 18 words, which tell all 1040 apart, since the numbers depend on this machine's rounding. Ten are of rank 10, two of 30, twelve of 40; ten in
   2T's singlets, two in its triplet, twelve in its doublets.
2. **So the count is at least 48:** 1, 6, 24, 48. **By the sealed rule and main's reading of it, window 2 falls.** The argument of
   `THE_MIRRORS_INDEX.md` forces these 24, and an odd number in each. One that holds none breaks that argument.
3. **The walls:** none of the 24 has one nearer than 1/12, so none lies inside the turns asked for.
4. **Families, by a turn:** six new ones. Two of rank 10 and two of rank 40 with five and six members each, two of rank 30 with one each.
   None of the older eight gains a member, so there are 14.
5. **The control sample: no counted mode in it.** Single waves that leave zero at once I do expect, as 44 of level 8's bundles held one. I
   have no way to say which. **I expect their flows to push main's other reading up as well.**

## The control sample

Main's rule: one in twenty of the other new bundles, by `random.Random(20261223)`, from the census's list in the order it writes it, which is
by rank, family and number. There are 6108, so 305.4. I took it as `random.Random(20261223).sample(list, 306)`. It is in `predicted.json` in
the order drawn. By rank: 45 of 10, 113 of 20, 6 of 30, 8 of 32, 73 of 40, 23 of 60, 10 of 64, 9 of 80, 4 of 96, 5 of 120, 3 of 160, 6 of
320 and 1 of 480.

**What may be out of reach:** the one of rank 480 needs a matrix of about 29000 rows. If it does not fit this machine I shall say so, and put no other
in its place.

## What would show me wrong

- One of the 24 with no zero mode, with an even number, or with one that leaves within +-0.04.
- A counted mode in the control sample: then the sign rule, as I stated it, is false.

0 of 19.
