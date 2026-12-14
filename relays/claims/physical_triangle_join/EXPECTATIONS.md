# Changing reference and joining records · producer seal 2026-12-14

Test a cyclic change of reference D(u,v)=(v u^(-1),u^(-1)) against the
active cycle C=ABAB, A(u,v)=(vu,v), B(u,v)=(u,u^(-1)v). Test the
three-cycle loop on the preimage of the upper unitriangular group
in SL(2,Z/25). Include both mixed and commuting pairs.

Predictions from the group argument, before execution:

1. L and R^5 generate all 625 elements at 25. Of 390625 ordered
   pairs, exactly 30625 have C=D with the relative frame held fixed.
   Up to the specified common conjugation they all agree.
2. The least equivalence imposed by C~D and stable under D has
   30625 singleton classes, 2400 of size 25 and 2400 of size 125.
   Build the equivalence by closing actual changes of presentation,
   without using these sizes or a preassigned group orbit partition.
3. The determinant of (upper entry mod 5, lower entry divided by 5
   mod 5) of the two controls is conserved. Exactly 300000 inputs
   have nonzero determinant. Those and only those move after C cubed
   at 25, with orbit length five. Their remaining 60000 noncommuting
   counterparts can disagree after one change yet return after three.
4. The witness (L,R^5) must have loop orders 1,5,25,125 at moduli
   5,25,125,625. Compare a shared difference held relative to a
   second register with a comparison moved with the first one.
   --move-both must fail to detect a change at 25 and exit 1 with
   no traceback.

This is a control of a specified rule, not a search over physical
dynamics or data. No generation prior or probability is assumed.
