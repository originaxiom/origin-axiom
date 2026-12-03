# Listening 36 — expectations, committed before the run (main, 2026-12-03)

**The question.** Listening 35's reading at SU(6), the first rank where every kind of central commutator meets. With
z = e(1/6) the values are:
- z^0: commuting pairs;
- z^1 and z^5, primitive: a chiral pair of Heisenberg points;
- z^2 and z^4, of order 3: the leaf of an SU(3) Heisenberg pair tensored with a commuting SU(2) pair, and its mirror;
- z^3 = -1: the leaf of a quaternion pair tensored with a commuting SU(3) pair.

The linear maps are also read at n = 7 and 8.

**The instrument.** Listening 35's, unchanged (imported):
- R o L, M(A, B) = (A^2 B, A B);
- the finite-time exponent over 3000 iterations, "regular" below 0.02;
- eps as in H57;
- the linear map at a Heisenberg point.

## Controls

- **C1:** c = tr[A, B] is conserved to 1e-9.
- **C2:** at n = 4 the code gives Listening 35's order 3, and near the -1 leaf at eps = 0.03 a mean exponent within 0.02
  of 0.949.

## Predictions (each can fail)

- **P1:** at every Heisenberg point of SU(n), the linear map has the order of [[2, 1], [1, 1]] mod n: 12 at n = 6, 8 at
  n = 7, and 6 at n = 8.
- **P2:** near the SU(6) chiral pair (z^1 and z^5) the motion is slowly chaotic:
  - at least half of the orbits are above 0.02 at eps = 0.2;
  - the mean at eps = 0.4 is between 1.7 and 2.3 times the mean at eps = 0.2 (the proportional law).
- **P3:** near the z^2, z^4 and z^3 leaves, the mean exponent at eps = 0.03 is above 0.9, as at SU(4)'s -1 leaf.
- **P4:** on each of the tensor families at z^2 and z^3 (100 points each):
  - after conjugating the Heisenberg factor back, M acts as the cat map on the commuting factor, as matrices, to 1e-12.
    A wrong torus map, (X Y^2, X Y), must not match;
  - the top exponent is within 0.02 of 0.962.

## Not predicted

- the slow-chaos coefficient at n = 6 (0.27 at n = 3, 0.23 at n = 4);
- anything about Haar-random pairs (not sampled: at n = 4 they never came near the special values).

Data-free: nothing is compared with data. 0 of 19.
