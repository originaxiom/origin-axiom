# Before producer execution, 2026-12-13

Plan b90b278ea, internal response and dynamics. Work only with the
determinant-one shear image. Test the orbit of quaternion subgroups
at 5 and 25. No physical parameters or data. All counts below are
consequences predicted by the algebra, before running this script.

* At 25 expect group size 15000, orbit size 625, stabilizer size 24,
  five parent supports and 125 children each. Test the fifth power of
  every lift of the upper shear. They must all give I+5E12.
* Each of 125 translations acts freely on each fibre. Check the
  displacement on all six noncentral roots of every child. Require
  first-order decoding to separate translations for every parent.
* Expect 15 orbits of relative displacement including zero, every
  nonzero orbit spanning the full additive space. Check this for
  each stabilizer by enumerating additive spans.
* For a uniform first child, test the final marginal and coincidences
  after the fifth shear power against both an identical reference
  and an independent reference. Predictions per parent are uniform
  marginals in both cases, paired coincidences 125 then 0 out of 125,
  independent coincidences 125 then 125 out of 15625.
* With --keep-coarse project to the parent before counting distinct
  children. This must fail explicitly at one instead of 125, exit 1.

The finite check cannot certify the all-depth proof or choose an
actual preparation, modulus, clock or readout.
