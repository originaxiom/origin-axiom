# Carried direction · producer seal 2026-12-14

No data. Reconstruct the supports and six line settings from the matrices.
A word is evaluated rightmost letter first. Lowercase denotes inverse.

* At five, of 36 fixed pairs of directions for the two gate types, only
  the six equal pairs should satisfy L r L = r L r on all 125 triples.
  For a moving frame, carrying a direction should give zero discrepancies
  across all 750 marked triples. Replacing it with the current letter's
  own direction should give at least one mismatch even though inverse
  checks pass. --reset-at-letter must fail on that mismatch, exit 1.
* The histogram of numbers of projective fixed directions on 120 matrices
  should be {0:40,1:48,2:30,6:2}. The 48 split 24 each by scalar sign.
  Check all five starting references for each, using direct register
  updates on a positive word for each matrix. After five circuits the
  reference and initialized memory should return, the source should
  equal its initial value for positive sign and its inverse relative to
  the reference for negative sign. Compare with one further source move.
* On all 6000 lifts of these matrices to modulus 25 test order and sign.
  For LR and LRRRRR at moduli 25 and 125 follow the register action in
  the transported cyclic subgroup, including the cut change. Test the
  response against actual quaternion supports. Check the difference
  between a projective mark and a signed vector pair at five.

All-depth claims require proof. The script does not assign an action,
a cost, elapsed physical time or a measured quantity.
