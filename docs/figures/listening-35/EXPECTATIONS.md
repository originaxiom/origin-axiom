# Listening 35 — expectations, committed before the run (main, 2026-12-03)

**The question.** H9's voice one rank further up. On F_2's SU(4) characters the commutator's central values are the
fourth roots of unity:
- 1 (commuting pairs);
- i and -i: a chiral pair of Heisenberg points;
- -1: an achiral central value whose pairs are not one point. A pair of quaternion pairs is one of them.

What does R o L do at each of these? At SU(5), which has two chiral pairs, only the linear maps are read.

**The instrument.** Listening 34's, unchanged and written for any rank:
- the finite-time Lyapunov exponent of M(A, B) = (A^2 B, A B), over 3000 iterations, "regular" below 0.02;
- the linear map at a fixed Heisenberg point on the tangent of the character variety, of dimension n^2 - 1;
- pairs moved a distance eps from each special point, and Haar-random pairs.

## Controls

- **C1:** c = tr[A, B] is conserved along every orbit to 1e-9.
- **C2:** at n = 3 the code gives Listening 34's values: order 4 at the Heisenberg points, and near 0- at eps = 0.2 a
  mean exponent within 0.01 of 0.055.
- **C3:** at n = 2 it gives order 3 at the quaternion point, Listening 33's signed 3-cycle.

## Predictions (each can fail)

- **P1:** at every Heisenberg point of SU(n), whose commutator is a primitive n-th root of unity times I, M's linear map
  has the order of [[2, 1], [1, 1]] mod n:
  - 3 at n = 4;
  - 10 at n = 5, at both of its chiral pairs.

  At n = 4 its eigenvalues are 1, w and w^2, five times each.
  - **The ground:** ranks 1 and 2 gave 3 and 4, which are the orders mod 2 and mod 3 (main's reading). The tangent is
    spanned by the clock-and-shift words labelled by (Z/n)^2 minus 0, and M permutes the labels by its matrix mod n.
  - **If it fails:** if the action carries phases as well, the order is a multiple, and the prediction fails.
- **P2:** near the chiral pair at n = 4 the motion is chaotic as at n = 3. At eps = 0.1, at least half of the orbits
  are above 0.02.

## Not predicted (to be heard)

- what M does near the -1 leaf;
- how the exponent spreads over the Haar-random pairs, by distance from each special value;
- whether the n = 4 chiral pair's exponent is proportional to eps, as at n = 3.

Data-free: nothing is compared with data. 0 of 19.
