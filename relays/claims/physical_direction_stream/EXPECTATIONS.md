# Fixed before the producer run · 2026-12-16

Use repeatable positive returns in the preimage of the upper
unitriangular group at five. Observe a single sequence of directions
over the horizontal line. Predict 78125 matrices at 125 giving 625
permutations on the 25 directions, reducing to five translations at 25.
Check every action pair from the horizontal start by direct matrix
tables, with a decoder given only the labels and observed slopes.
Expect both ggghhhghgh and the six-step rule (ghghgh for nonzero
combined shallow displacement, ghhhgg otherwise) to recover the
determinant. Predict 90625 zero values and 75000 per nonzero value.
Test the visit condition at every starting residue for both schedules,
reject all 1023 fixed words through length nine by that condition,
and all branches shorter than six at equal unit translations.

Run python3 relays/claims/physical_direction_stream/check.py and
expect four decisive lines. With --short expect exit one with
"nine returns hide the determinant" by a raw trace collision after
deleting the last h of the fixed schedule. No target comparison.
All results are for a chosen observation and reuse model.
