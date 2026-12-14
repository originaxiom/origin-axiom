# First-return memory test · 2026-12-14

Producer expectations before execution. Alphabet in time order. Keep
the horizontal nonzero vector up to sign as the cut event. Return
blocks must avoid every earlier visit, including a negative visit.

1. At 25 and 125, walk from the horizontal mark to the vertical one
   by RLLLL, use arbitrary positive words in R and LLLLL there, and
   return by LRRRR. Verify that all 625 and 15625 upper-preimage
   elements respectively occur. Recompute each word as individual
   positive letters, checking for premature horizontal visits.
2. At both moduli construct two-block primitive mixed histories with
   the same total matrix, total counts, individual block lengths and
   cut events, inequivalent under rotation and exchange. The two
   digits of the returns must be independent on one and dependent
   on the other. At 25 check actual subgroup orders for both.
3. Check all first-block continuation rows on the 25 digit vectors.
   Expect seven different rows for independence, 25 for oriented
   determinant, with no side information. Test direct determinant
   against subgroup generation on the collision witnesses.
4. --total-only is the control that replaces the two separate factors
   by their product and a trivial factor. It must lose the distinction,
   exit 1 and print no traceback.

These are finite checks of a general proof. Word sizes are incidental.
The construction is allowed to depend on resolution. No claim about
equality of full integral matrices or about a physically chosen record.
