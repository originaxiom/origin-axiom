# Expectation, Q0056 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0056.md on the queue's branch (fam3-v1-high-02, agy/self-consistent-loop-2026-11-11, 7e40848f9e35),
read alone as M71 allows: the claim card only, with its queue record.

This seat will compute, with its own code (relays/claims/banking/q0056_own.py), exactly over Z:
- the primitive order-6 shell of (Z/6)^2 = E_tau[6]: its size (expected 24), that every element of GL(2, Z) (its generators
  S, T and the reflection diag(1, -1), reduced mod 6) maps it to itself (expected True), and that GL(2, Z) is transitive on it;
- the cyclic subgroups of order 6 (expected 12), GL(2, Z)'s action on them (expected one orbit of 12), and how many remain
  distinguished once the swap (x, y) -> (y, x) and the sign -I act (the card's "swap and odd-spin anchoring"), so whether
  choosing one needs a selection bit (expected: at least one, as the card states);
- B1943's 4-point shell K_5^* = ker(L R + I_2)_prim with L = [[1, 0], [1, 1]], R = [[1, 1], [0, 1]], as far as the card
  defines it (its modulus is not stated on the card; this seat reads it at 5, as its name says, and says so).
It will then try to build W_d and W_e from the card's definitions. Expected: it cannot. The card defines them as "uniform
unweighted averages of Frame C's holomorphic Szego Yukawa matrix" in the channels (1, 2) and (-3, 6), and gives frame C's
Szego Yukawa matrix only by reference: what indexes its three rows and columns, which Szego kernel (characteristics,
normalisation) enters each channel, at which "rational points in H" it is evaluated and at which "test modulus"
det_nonzero is asserted are not stated. The tie it breaks is B1839's, a premise this seat may not open. That is the defect
main's settlement at 223abc58d returned in Q0020, Q0038 and Q0041 (frame C by reference).
Failing control: the shell replaced by all non-zero 6-torsion points (35), which is GL(2, Z)-invariant but not primitive, so
the size check must fail (exit 1).
Expected verdict: RETURN (the decisive objects W_d, W_e and the evaluation points are not defined on the card), with the
shell's combinatorics reported as reproduced.
