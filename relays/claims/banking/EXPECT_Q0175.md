# Expectation, Q0175 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0175.md on the queue's branch (fam3-v1-high-02, agy/self-consistent-loop-2026-11-11, 4c3c3adc167c;
refiles Q0081, which this seat returned and main settled RETURNED), read alone as M71 allows: the claim card only, with
its queue record. D8: it rests on B1983 to B2000 and touches P-629, P-630, P-882, A01, A03; none is this seat's work.

This seat will compute, with its own code (relays/claims/banking/q0175_own.py), from the card's definitions:
- O_81 (648 points), |G_81| (expected 1944), T_18 = <L^2, R^2> abelian, of order 324 and isomorphic to (Z/18)^2; the
  Klein group <L^18, R^18> and L^18(3, 3, 3) = (3, -3, -3) mod 81; the honeycomb map (par, a, b) -> L^(2a) R^(2b) r_par
  a bijection onto O_81 obeying the card's four formulas for L and R;
- W_+^2(phi_M) = M_01(phi_M) M_10 on the six-wavevector shell as written; det(mu I - W_+^2) against (mu - 1)^2 (mu^2 -
  (1 + 4 cos phi_M) mu + 4)^2 for M = 3..12 (35 digits); max sqrt|mu| at M = 9 (expected 1.915298165);
- V_3 == 0 mod 3 on {1, 2}^3; the normal closure of <(LR)^3, (R^-1 L)^3> in G_243 and its orbits on O_243 (expected
  648);
- the mod-243 rate, read here as the top singular value of P_L + P_R on the omega-eigenspace of the dilation v -> 28 v
  on O_243 (after checking that the dilation commutes with L and R there); expected 1.5218737, below 1.915298. If this
  reading does not give the card's number, the card leaves the operator undefined, and this seat will say so;
- S_cov averaged over the three rotations of a Markoff node, its neutral and charged eigenvalues, and the ratio (4s +
  6)/(s + 6) along nodes from (3, 3, 3) (symbolically where sympy closes it), with limit 4; the real circulant's equal
  moduli; H_chiral's eigenvalues at (3, 3, 3) (expected 66 and 30 +- 7 sqrt3).
Not recomputed: the "unifying mod 27, 81, 125, 625 and 343" clause, which the card states without a construction.
Failing control: L^2 in place of L in the honeycomb map, which must break the bijection, exit 1.
Expected verdict: ACCEPT if these reproduce; RETURN if the mod-243 rate's operator cannot be read from the card.
