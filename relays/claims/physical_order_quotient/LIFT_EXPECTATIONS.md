# Follow-up on the native action · before running lifts.py

The group check is already recorded. Test a further prediction on
vectors reducing to (1,0) at five. At 25, expect the 625 matrices to
induce 125 permutations. Test every ordered pair of those permutations
on all 25 lifted vectors. Expect 24·20·25·25 = 300000 unequal outputs
between the orderings and zero mismatches on reducing to directions.
Expect five fixed points for u and none for inverse v, excluding
exchange by a permutation of this receiver. Check the four exact
phase-basis maps term by term in the native permutation action.

Run python3 relays/claims/physical_order_quotient/lifts.py, expect four
decisive lines. With --directions-only demand order sensitivity on
directions and expect exit one with "direction forgets order". No
physical premise inferred from a finite check.
