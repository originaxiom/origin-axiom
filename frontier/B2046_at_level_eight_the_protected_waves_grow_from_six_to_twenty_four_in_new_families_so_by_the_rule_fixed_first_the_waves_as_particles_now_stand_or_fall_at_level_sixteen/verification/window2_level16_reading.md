# Window 2 at level 16: how it is read (main, 2026-12-23; fixed before any bundle of level 16 is solved)

**The rule this reads** is the one sealed in S307k (`window2_rule.md`, SHA-256
26726533d3ffb3b8bbd8e3f78e01c5b977c9ef7299171c3366e3f7413ea9a0ea): the reading stands if the protected count at level 8
does not grow past level 4's, or grows and stops by level 16; it falls if it keeps growing with the level. At level 8 the
count grew, 6 to 24, by the builder's census (M141), at least 23 by main's own recomputation (B2046). So level 16
decides, and this file fixes how, before anyone solves a bundle of level 16. It changes nothing in the rule; it closes the two places where
level 16 could be read two ways.

**Seen before this was fixed (disclosed).** The builder's census of level 8 and its expectations (M141): 24 protected waves, one
in each of 24 bundles, in 8 families; 44 more lone waves, none of which stays (34 with flows, which come in pairs of
opposite sign over a bundle and its conjugate, and 10 that leave as x^2); the mirror's sign rule (the sum of signs is +-2
exactly on the bundles with a protected wave, fitted at level 4 and held at level 8, proved at neither); and the builder's
figures for level 16's group (order 1310720, 1040 classes), not yet main's. Nothing of level 16 has been solved. The file is committed with B2046, before the card that asks for level 16 (M142).

## What counts (the rule's lines, with one ambiguity closed)

- A zero mode counts if it stays an L2 eigenvalue at lambda = 0, within the solver's floor, at every turn |x| <= 0.04, and
  at x = +-0.02 and +-0.04 at least. One that leaves zero, linearly or as x^2, does not count.
- **The third line** ("a net spectral flow through zero counts as that many protected modes; opposite-hand pairs, flows +f
  and -f, give none") is read over a bundle and its conjugate together, the two hands of one wave: their flows cancel,
  and the pair gives none. At levels 4 and 8 every flow found is cancelled so, so the line adds nothing: level 8's count is
  24 under this reading.
- **The other reading** (each bundle's own net flow counted, 58 at level 8) is reported beside it at every level. It decides
  nothing unless the two readings disagree on whether the count grows. If they do, the reading under which window 2 falls
  decides.

## The comparison

count(N) is the number of counted zero modes over all bundles through SL(2, O/N), those through the lower levels included.
The count **stops by level 16** if count(16) = count(8), and **keeps growing** if count(16) > count(8).

## How level 16 is censused

1. From characters alone, every bundle of level 16 that the mirror keeps, and its sum of signs (the builder's rule).
2. Every such bundle new at level 16 whose sum is +-2 is solved, and every zero mode found is turned.
3. As the sign rule's control, a sample of the other bundles new at level 16 is solved too: one in twenty, drawn by
   Python's `random.Random(20261223)` from the list in the order the census writes it, before any is solved. A counted mode
   found there is counted, and shows that the sign rule as stated is false.
4. **Falls:** one counted zero mode in a bundle new at level 16 is enough, and window 2 falls as the sealed rule says. This
   needs no full census.
5. **Stands:** only if no bundle new at level 16 holds a counted mode. The sign rule is not proved, so it cannot stand in
   for a census: until every bundle new at level 16 is solved, or the sign rule is proved, the verdict is "not decided",
   never "stands".

## The routes

The builder's census and main's own solver on every bundle that decides; agy's blind run where it reaches. No verdict is
written before main has recomputed the bundles it rests on.

**Nothing from data enters.** No comparison with any measured particle content is made, at any level, without the author's
approval.
