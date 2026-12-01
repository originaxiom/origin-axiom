# Expectation, Q0058 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0058.md on the queue's branch (fam3-v1-high-02, agy/self-consistent-loop-2026-11-11, 7e40848f9e35),
read alone as M71 allows: the claim card only, with its queue record.

This seat will compute, with its own code (relays/claims/banking/q0058_own.py), exactly over Z, from the card's presentation
pi_1(m004) = <a, b | a b^-1 a^-1 b a = b^-1 a b a^-1 b^-1>:
- every surjection phi onto D_5 (order 10), up to D_5's automorphisms; expected one class;
- the regular 10-fold cover K_10 = ker(phi), the irregular 5-fold cover H_5 = phi^-1(Z_2) and the cyclic 5-fold cover C_5,
  each as a permutation representation; H_1 of each from the lifted presentation 2-complex (rank and torsion by Smith
  normal form). Expected: b_1(K_10) = 5, b_1(H_5) = 3, H_1(C_5) = Z + (Z/11)^2;
- the cusp partitions. The card does not name m004's peripheral words; this seat takes a as a meridian (the presentation's
  generators are conjugate) and uses that the peripheral image commutes with phi(a), and says so. Expected [2, 2, 2, 2, 2] for
  K_10 and [1, 2, 2] for H_5.
Not computed: the Mirror+CPT invariance of J_CKM / Y_B. The card does not define J_CKM's matrices, Y_B_proxy or the
"two-flavor thermal leptogenesis sign convention" ("Frame C flavored leptogenesis": frame C by reference), and its selection
"Y_B > 0 selecting -conj(tau_8^+)" uses the measured sign of the baryon asymmetry, which this seat does not evaluate (data-free).
Failing control: the relator with one letter changed (a b^-1 a^-1 b a = b^-1 a b a^-1 b), so the cover homology must differ.
Expected verdict: RETURN for the undefined second part (J_CKM / Y_B), with the cover homology reported as reproduced if it is.
