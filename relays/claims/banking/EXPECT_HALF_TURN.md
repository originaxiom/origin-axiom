# Expected before any program: even histories and the half turn (sm3, own lead)

*Closes what section 4 of TWO_SIDES.md left open: an even history has a partner on the other side of an
endless row "only up to a half turn", said there of the matrices alone. No data.*

The hole is kept in the reckoning: beside its matrix each history carries a whole number, + 1 for an L,
- 1 for an R, nought for an exchange P, which turns the sign of what comes after it. Two histories with
the same matrix and the same number are the same with the hole open. T is the half turn, Q Q with
Q = L R^-1 L: matrix - 1, number 6; T T is one whole turn round the hole, matrix 1, number 12.

**By hand.** Let G(v; k) = R v R L^k be an even history with one long row, v any word.
1. **G(v; k) backwards is T G(v'; - (k + 2)),** up to where one begins; v' is v read backwards with its
   letters exchanged. With the hole in the reckoning, no exception.
2. The odd theorem of that page holds with the hole in the reckoning as well, with nothing left over.
3. For every odd history M: (M T)(M T) = M M. For every even one: (M T)(M T) = M M T T.
4. With the hole closed the way the history itself says, G and T G are never one space for k > 0: the
   counts of their first homology are |2 - t| and |2 + t|, t the sum of the matrix's corners.

**Tested** on every v up to nine letters and k from - 12 to 12, in whole numbers. **It fails** with one
exception. Controls: the half turn left out, and the row counted wrongly by one; both have to fail always.
No sizes will be measured.
