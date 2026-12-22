# Expectation, Q0223 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0223.md on the queue's branch (fam3-v1-high-02, agy/self-consistent-loop-2026-11-11, new), read alone
as M71 allows. D8: its premise is P-887 (main's roadmap) and its one import is main's frozen census
data/census/census_le6_one_cusped.json (SHA-256 217e996c...); none is this seat's work.

This seat's own script relays/claims/banking/q0223_own.py (standard library, mpmath, numpy) will:
1. Read the census and check its SHA-256; take the 63 manifolds with N <= 4 plus s447, s772 and s779, and solve their
   gluing equations at 50 digits from the stored triangulations.
2. Develop each cusp torus from the shapes and the stored peripheral curves, compute the lattice, and check that its
   area equals the developed area. Reduce tau_M into the standard fundamental domain.
3. Compute D(a, b | tau) by the card's formula, with eta read independently from a q-product. Check Jacobi's identity
   D(1/2, 0) D(0, 1/2) D(1/2, 1/2) = 4 on all 66 (expected below 1e-25; it is exact as a theta identity). Compute the
   2x2 Hessian at the largest 2-torsion value by finite differences at 50 digits, cross-checked analytically. Count
   negative-definite against indefinite (expected 53 and 13) and compare the list of 13. On each of the 13, run Newton
   for the global maximum; expected D = sqrt(3) at (1/3, 2/3) on m003 and round(1e8 D_max) = 201466533 on s772.
4. On the 11 manifolds with N <= 3 plus s447, s772 and s779: compute the face-pairing presentation and its holonomy by
   this seat's own development. Count SL(2, C) lifts. Expected 36 in all, checked against |H^1(M; Z/2)| from the
   census's homology strings. Build d_0 and the Fox Jacobian J for Ad = Sym^2 and for each spin lift on C^2. Check:
   ||J d_0|| is small; the right nullity of J_Ad is 4; dim H^1(Ad) is 1; and ker Delta_0 = ker Delta_1 = 0 for all 36
   lifts, with the smallest singular values reported. Check the singular values' invariance under a random unitary
   conjugation.
Expected verdict: ACCEPT if every count, list and the two peak values reproduce. RETURN if a value depends on a choice
the card leaves open, naming the item. One such choice: the Hessian at a tied 2-torsion maximum, as on hexagonal
cusps. REFUSE if a count or the list of 13 is contradicted.
Failing control: --control asserts all 66 are Z/2-locked; the comparison with this seat's count fails, and the script
exits 1 with no traceback.
Disclosed: mpmath is not installed in this seat's container and will be installed at main's pin before any run.
