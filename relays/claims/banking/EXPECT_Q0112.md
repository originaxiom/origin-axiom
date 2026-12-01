# Expectation, Q0112 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0112.md on the queue's branch (fam3-v1-high-03, agy-002/verify, d374cd4bd964), read alone as M71
allows: the claim card only, with its queue record.

This seat will compute, with its own code (relays/claims/banking/q0112_own.py), from the card's definitions:
- exactly in Q[[q^(1/15)]] through q^4: ser[j] for L_15, A, B, C, D and T_{A2,0}, T_{A2,1}; every coefficient of A D + B C,
  B T_{A2,0} - D T_{A2,1} and A T_{A2,0} + C T_{A2,1}; expected all zero;
- at 50 digits, at tau_0 = 0.23 + 1.37 i: the CRT 3 x 5 matrices of Th^even and Th^odd for both lattices and sv_2/sv_0;
  expected L_15: even 0.5684718084, odd < 1e-18; L'_15: odd 0.5971020071, even < 1e-18;
- the swap: Th'^even_{-4j mod 15} = Th'^even_j for L'_15 to 1e-35, and j -> -4j acting on the CRT grid as P_flip (x) I_5;
- invariance of the singular-value ratios and of |V| (V = U_even^H U_odd) under tau -> tau + 1 and tau -> -1/tau (to 1e-35)
  and under three fixed U(3) x U(5) x U(5) scramblings (to 1e-32); J = Im(V_00 V_11 conj(V_01) conj(V_10)), expected
  |J| < 1e-40 on both lattices.
Failing control: D = ser[7] - ser[2] in place of ser[7] + ser[2], which must leave a non-zero coefficient, exit 1.
Expected verdict: ACCEPT if all reproduce.
