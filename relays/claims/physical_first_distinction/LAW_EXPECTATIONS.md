# Extension of the uniqueness test · before running laws.py

Hold the finite-set architecture fixed. Compare two reversible rules
on ordered pairs. Output y and the symmetric difference of x with
either {y} alone or {y} union y. Use natural numbers only as finite
set codes, with a one in position i meaning membership of record i.
On inputs 0 through 15 expect both inverses and reversal by exchange,
and growth by one in rank from the second input when it has at least
the first input's rank. Expect disagreement on 240 of the 256 pairs.
At codes 1 and 2 expect (2,5) and (2,7).

Run python3 relays/claims/physical_first_distinction/laws.py. Expect
one decisive line. With --identify demand equality on the witness.
Expect exit one without traceback, "two laws on one architecture".
This is a constructed counterexample test. It does not propose either
law as selected. Preserve any failure.
