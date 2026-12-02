# Listening 34 — expectations, committed before the run (main, 2026-12-03)

**The question.** What does R o L do on the SU(3) leaves of F_2's characters? This is where the rank-1 achiral point
splits into the chiral pair 0+- (H9, a voice nobody has followed; H10 for its tangent space).

**The instrument.** Listening 33's, unchanged, carried to rank 2: the finite-time Lyapunov exponent of
M(A, B) = (A^2 B, A B) over 3000 iterations, with "regular" below 0.02.
- A point is a pair in SU(3)^2, and its leaf is c = tr[A, B], a point of the deltoid.
- The deltoid has three cusps:
  - c = 3, the commuting pairs;
  - c = 3 w^-1 and 3 w, the chiral pair 0+ and 0-, each leaf a single point.
- Nothing is chosen beyond Listening 33's choices: the map, the cutoff and the threshold. The landscape's measure is
  Haar on SU(3)^2, binned by c.

## Controls (the instrument is wrong if one fails)

- **C1:** c is conserved along every orbit to 1e-9.
- **C2:** at rank 1 the same matrix code agrees with Listening 33's trace-coordinate code on shared starting points
  (kappa = -1.5, 0, 1.5; 100 each). The regular/chaotic call agrees on at least 95 percent, and the mean exponents agree
  within 0.02 at each kappa.
- **C3:** the landscape is symmetric under c -> conj(c) within sampling error, since complex conjugation commutes with M.

## Predictions (each can fail)

- **P1:** at 0+, the derivative of M on the 8-dimensional tangent of the character variety has eigenvalues
  1, 1, -1, -1, i, i, -i, -i, and order 4.
  - **The ground (H10):** the tangent is the permutation representation of SL(2, F_3) on F_3^2 minus 0. R o L reduces
    mod 3 to a matrix of trace 0, so it has order 4 and acts freely, as two 4-cycles.
  - **For comparison:** at rank 1, M's derivative at (0,0,0) is a signed 3-cycle, of order 3 (from Listening 33's
    Jacobians).
- **P2:** near the chiral cusps (|c - 3 w^-+1| < 0.1), every sampled orbit has an exponent below 0.02.
- **P3:** near the commuting cusp (|c - 3| < 0.1), the mean exponent is above 0.8, toward the cat map's 2 ln phi = 0.962.

## Not predicted (to be heard, and drawn)

- how the exponent and the chaotic share spread over the deltoid;
- where the regular zone around each chiral cusp ends, against rank 1's onset at about kappa = -1.2;
- whether anything stands out along the deltoid's edges (a repeated eigenvalue of [A, B]) or at its centre.

Data-free: nothing is compared with data. 0 of 19.
