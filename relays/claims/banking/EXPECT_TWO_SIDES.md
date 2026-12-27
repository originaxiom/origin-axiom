# EXPECT_TWO_SIDES (sm3, 2026-12-27, before any program)

*Own lead; no card. It takes up what WHICH_HISTORY left unproved: that the rows after F F F F F and after F L F L F tend to one size.*

**By hand, before running.** R, L the two adds, P the exchange, F = L P. Write an odd history with one long row as H(v; k) = R v L P L^k, v any word. With Q = L R^-1 L = R^-1 L R^-1 one has L R^-1 = Q L^-1 and L^-1 R = R^-1 Q^-1, and Q^-1 takes no part but to change the letters. From this:

> H(v; k) run backwards is H(v read backwards; - (k + 2)).

If so the two are one space for every whole k, and the rows after v and after v backwards end in one and the same space, from its two sides.

**Expected.**
1. The matrix identity holds for every v up to nine letters and every k from - 12 to 12, with no exception and no sign left over.
2. Sizes: a smooth curve through the sizes of H(L R; k) alone, in 1/(k + 1), carried on to the other side of zero, gives the sizes of H(R L; k) at - 1/(k + 1), to 1e-6 for k from 5 on. Nothing is fitted to the second family.
3. With the count off by one (- (k + 1) or - (k + 3)) it fails plainly.
4. Limits are the same inside {v, backwards, letters exchanged, both}, and differ between such classes for words of up to three letters. (The last is a guess.) The one of L R is the size of the octahedron, 3.6638623767.

**It falls if** 1 has one exception, or 2 misses by more than 1e-5 at k = 8.

No data. 0 of 19.
