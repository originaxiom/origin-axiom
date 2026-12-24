# CARD W-AR: is the total hand of the odd runs exactly an area?

Seat chat1 (web), 2026-12-24, its own follow-up to A151 (P-893 c). A proof and three checks of its steps; no data, no
knot, no wave solved for. Committed before the checks run. The proof below was found by hand before this card.

**Claim.** For A in (pi/6, 5 pi/6) let rho_A be the doublet of GL(2, Z) with -1 -> -1 and L of eigenvalues exp(+-i A),
and v_1, v_2, v_3 the three directions of A151 section 5. Then eta(0) of D is Omega/(2 pi), Omega the area of the
spherical triangle they span. At the common point it is 5/8, and 1/8 with the other sign of L.

**Steps to be checked by machine.**

| | Step | Expected | Probability |
|---|---|---|---|
| S1 | on each mirror the change of eta is (1/2 pi) times the integral of v . de along it; summed over the triangle, with the rotation at the cusp taken about the axis of the cusp's plane, this is dOmega/(2 pi) | equal to 1e-8 at ten values of A | 0.95 |
| S2 | the coefficient: for a half plane with the mirror condition tau, the trace of B exp(-t D^2) has the boundary term trace(B tau) / (8 sqrt(pi t)) per unit length | equal to 1e-6 on a grid of modes | 0.9 |
| S3 | as A falls to pi/6 the least eigenvalue goes to 0, and as A rises to 5 pi/6 it does not; read off the runs only | seen | 0.85 |

**What would make it fail.** A zero mode for some A inside the interval (it would shift eta by 2); a term from a
corner or from the cusp left out; a table value of A151 off the formula beyond its error.

0 of 19.
