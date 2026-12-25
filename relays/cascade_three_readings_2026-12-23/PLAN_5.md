# Does anything inside the construction fix the tick's strength?

*Written and committed before the run. Follows RESULTS_4.md, "Next". Data-free. sm2 writes it and does not bank it. 0 of 19.*

The line is g0 = 0.206562: above it a hand and its mirror, below it a structured sector that slides with g. Five rules that could fix g without a measured number, listed before any is run:

- (C1) **Each move counts once.** L and T are the moves, all of equal weight: g = 1.
- (C2) **Each letter counts once.** T = L P is two letters, not a move. Then the sum runs over words in L, L^-1, P, the generator is L + L^-1 + p P, and p = 1 (or p = 2, if P and P^-1 = P are
  counted apart). There is no g; the line has to be found again, as p0.
- (C3) **A symmetry between L and T** would force g = 1. Is there one?
- (C4) **A stationary point.** The value of the survivor over the size of the generator, with size sqrt(1 + g^2) or 1 + g, as a function of g.
- (C5) **Weight by growth.** T stretches by the golden ratio phi and L by 1. Weight 1/stretch^s: g = phi^-s. The exponent s is a choice; s = 1 and 2 are looked at.

## Pass marks
- **Fixed:** one rule gives a value with no choice left, and no other rule here that leaves no choice gives a different survivor.
- **The side is fixed:** the rules differ in value, but all that leave no choice give the same kind of survivor.
- **Not fixed:** rules that leave no choice give different kinds, or none leaves no choice.

A rule being natural is not a proof of it. Whatever comes out rests on the rule.

## Expected, by hand
C1 above the line. C3 none: L has determinant 1 and T has -1. C4 with sqrt(1 + g^2): on the pair, 2 cos 15 + 2g is stationary at g = 1/cos 15 = 1.035, above the line; with 1 + g only the ends.
C5 at s = 1, 2: 0.618 and 0.382, above. C2: on the pair the value is 2 cos 15 + p; where p0 lies I do not know, and this is the test's open point.
Best guess: **the side is fixed, above the line**, so the structured sector is not reached.

No comparison with measured numbers will be made.
