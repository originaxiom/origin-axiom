# Expected before any program: may the two records ever be alike? (sm3, own lead)

*Written on the claim in main's B2124, section 6, last paragraph (row 2489), a draft that
nobody has attacked. Read: the FINDINGS page only, not its programs. No data.*

**The draft.** With a minus for the exchange a wave is nought where the two records are alike,
so plus or minus asks whether the two records may ever be alike.

**What I expect, worked out by hand.** Fold the surface of all shapes to the half triangle. A
closed history is a straight way that comes back, and it bounces at the edges.

1. A history with n letters, and c changes from one letter to the other in going round (an
   exchange turns the names of the letters over, so that c is odd for an odd history), stands
   **at right angles n times and alike n + c times** in each round. No exception.
2. It meets each of the three edges at least once. So the two shortest records themselves are
   equally long at least once in every round, for every history that stretches.
3. The sign of a history on the four sides is then e^(n+c) (e s)^n = e^c s^n, which has to be
   the sign by its exchanges and adds.

**What would follow.** There is no closed history whose records are never alike. A ban on being
alike would leave no history to add up. So the minus is a weight for each time they are alike,
and not a ban on histories; the draft's sentence would hold only for wandering ways, not for the
histories of the sum.

**How it is tested.** Exactly, in fractions: every word of the two letters up to twelve letters,
without and with one exchange, by carrying a point of the history's own line back into the half
triangle and counting the reflections of each kind. **It fails** if one word gives another
count, or if one misses an edge. The control counts the changes wrongly and has to be caught.
